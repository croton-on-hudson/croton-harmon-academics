"""Build one PDF of the main report and every sub-report, as chapters of a single report.

    python3 scripts/build_pdf.py                 # writes pdf/croton-harmon-academic-performance.pdf
    python3 scripts/build_pdf.py --html-only     # stop after the HTML (pdf/book.html), for checking
    python3 scripts/build_pdf.py --no-numbers    # don't number sections (once the markdown carries its own numbers)
    python3 scripts/build_pdf.py --check         # exit 1 if the committed PDF is older than its sources

Each build also writes pdf/croton-harmon-academic-performance.sources.json: a fingerprint of everything the PDF is
made from (the write-ups, without their version lines; the images they show; this script and pdf-style.css) and the
version it was built at. Both files are committed. --check compares the fingerprint with the current files, so the
git pre-push hook (.githooks/pre-push) and the Claude Code hook (.claude/hooks/require-current-pdf.sh) can refuse a
push whose write-ups changed without a rebuilt PDF.

Needs pandoc (3.x) and Google Chrome or Chromium (headless printing). Each write-up is converted
by pandoc to HTML with its own id prefix, so anchors can't collide. Links between write-ups (relative
paths or the absolute github.com/.../blob/main/... links the write-ups use) are rewritten to jump
within the PDF; links to other repository files go to GitHub. Chapters are numbered 1, 2, ...
with sections 1.1, 1.2, ...; a title page carries the calendar version from scripts/stamp_version.py
(date and time of the commit, to the minute, New York time, and the short hash; "+ uncommitted
changes" if the working tree differs from it), and every page footer repeats it.
"""
import argparse
import hashlib
import json
import html
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import stamp_version  # noqa: E402

REPO = 'https://github.com/croton-on-hudson/croton-harmon-academics'
AUTHOR = 'Amos Bloomberg'
TITLE = 'Croton-Harmon academic performance 2022-2026: what public data show'

# Chapter order: the overview, then results by level, by group, context and explanations, the district's account.
CHAPTERS = [
    ('report', 'reports/academic-performance-report.md'),
    ('howto', 'reports/how-to-read.md'),
    ('grades38', 'grades-3-8/grades-3-8-report.md'),
    ('algebra', 'algebra/algebra-report.md'),
    ('highschool', 'high-school/high-school-report.md'),
    ('ap', 'ap/ap-report.md'),
    ('courses', 'courses/README.md'),
    ('arts', 'arts/arts-report.md'),
    ('disadv', 'disadvantaged/economically-disadvantaged-report.md'),
    ('sex', 'sex/girls-and-boys-report.md'),
    ('national', 'national/README.md'),
    ('wealth', 'wealth/wealth-effect-report.md'),
    ('spending', 'spending/spending-report.md'),
    ('initiatives', 'initiatives/initiatives-report.md'),
    ('visionmap', 'vision-map/vision-map-report.md'),
    ('meetings', 'meetings/meeting-language-report.md'),
    ('staffing', 'staffing/staffing-report.md'),
    ('claims', 'claims/positive-claims/catalog.md'),
    ('reappt', 'reappointment/README.md'),
]
# Front matter: after the contents, before Chapter 1; unnumbered, with no chapter label.
FRONT = [
    ('preface', 'reports/preface.md'),
]
PREFIX = {path: key for key, path in FRONT + CHAPTERS}

CHROMES = ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
           '/Applications/Chromium.app/Contents/MacOS/Chromium',
           shutil.which('google-chrome') or '', shutil.which('chromium') or '']

CSS = (Path(__file__).with_name('pdf-style.css')).read_text()


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)


def version_text():
    v, when = stamp_version.version('HEAD')
    dirty = run(['git', 'status', '--porcelain', '--'] + [p for _, p in FRONT + CHAPTERS], cwd=ROOT).stdout.strip()
    label = v + (' + uncommitted changes' if dirty else '')
    return label, when


def target_for(href, src):
    """Map a link to another write-up (and optional anchor) to an in-PDF anchor, or return None."""
    m = re.match(re.escape(REPO) + r'/blob/main/([^#?]+)(#.*)?$', href)
    if m:
        path, frag = m.group(1), m.group(2) or ''
    elif not re.match(r'^[a-z]+:', href) and not href.startswith('#'):
        p, _, frag = href.partition('#')
        frag = '#' + frag if frag else ''
        path = (src.parent / p).resolve().relative_to(ROOT).as_posix() if p else None
        if path is None:
            return None
    else:
        return None
    if path not in PREFIX:
        return None
    key = PREFIX[path]
    return f'#{key}-{frag[1:]}' if frag else f'#{key}-top'


def is_repo_href(href, src):
    """True for links into the repository that aren't chapters: GitHub links, or relative paths to repo files."""
    if re.match(r'^https?://(www\.)?github\.com/', href):
        return True
    if re.match(r'^[a-z]+:', href) or href.startswith('#'):
        return False
    return True


# Sections about files, code and how to re-run the analysis are for readers of the repository. In the PDF they
# move out of each chapter into one appendix at the end, grouped by chapter. The markdown files keep them.
APPENDIX_SECTIONS = re.compile(r'(where the numbers come from|files|reproduce|files and reproduce|how the search was done)', re.I)
APPENDIX_TITLE = 'How the numbers were produced'
APPENDIX_INTRO = ('This appendix is for data scientists and others with access to the source code used to produce this report. '
                  'Each chapter’s figures are computed by notebooks and scripts from the public data files named in its '
                  'sources. It lists, chapter by chapter, which files produce which figures and how to run them again.')


def split_appendix(md):
    """Return (chapter markdown without the appendix sections, [section markdown]). Footnote definitions stay put."""
    keep, moved, cur, fence = [], [], None, False
    for line in md.splitlines(keepends=True):
        if line.lstrip().startswith(('```', '~~~')):
            fence = not fence
        if not fence and line.startswith('## '):
            cur = [] if APPENDIX_SECTIONS.fullmatch(line[3:].strip()) else None
            if cur is not None:
                moved.append(cur)
        if cur is not None and not re.match(r'\[\^[^\]]+\]:', line):
            cur.append(line)
        else:
            if cur is not None:
                cur = None  # a footnote definition ends the moved section
            keep.append(line)
    return ''.join(keep), [''.join(m) for m in moved]


SOURCES = ROOT / 'pdf' / 'croton-harmon-academic-performance.sources.json'
IMAGE = re.compile(r'!\[[^\]]*\]\(([^)\s]+)|<img[^>]*src="([^"]+)"')


def fingerprint():
    """SHA-256 of everything the PDF is made from, in a fixed order."""
    h = hashlib.sha256()
    files = [ROOT / p for _, p in FRONT + CHAPTERS if (ROOT / p).exists()]
    for f in files:
        h.update(f'{f.relative_to(ROOT)}\n'.encode())
        h.update(chapter_md(f.relative_to(ROOT)).encode())
        imgs = sorted({m[0] or m[1] for m in IMAGE.findall(f.read_text())})
        for src in imgs:
            img = (f.parent / src).resolve()
            if '://' not in src and img.is_file():
                h.update(f'{img.relative_to(ROOT)}\n'.encode())
                h.update(img.read_bytes())
    for f in (Path(__file__).resolve(), Path(__file__).with_name('pdf-style.css')):
        h.update(f.name.encode())
        h.update(f.read_bytes())
    return h.hexdigest()


def check():
    if not SOURCES.exists():
        print(f'No {SOURCES.relative_to(ROOT)}: build the PDF with python3 scripts/build_pdf.py')
        return 1
    built = json.loads(SOURCES.read_text())
    if built.get('fingerprint') == fingerprint():
        print(f"PDF is current (built at version {built.get('version')}).")
        return 0
    print(f"PDF is out of date: the write-ups, their images or the build files changed since version {built.get('version')}.\n"
          'Rebuild with python3 scripts/build_pdf.py and commit pdf/ before pushing.')
    return 1


def chapter_md(path):
    md = (ROOT / path).read_text()
    return re.sub(r'<!-- version -->.*?<!-- /version -->', '', md, flags=re.S)


def convert(key, path, n, numbers, front=False, md=None, wrap=True):
    src = ROOT / path
    if md is None:
        md = chapter_md(path)
    cmd = ['pandoc', '-f', 'gfm+footnotes', '-t', 'html5', '--id-prefix', f'{key}-', '--wrap=none']
    if numbers and not front:
        cmd += ['--number-sections', f'--number-offset={n - 1}']
    out = run(cmd, input=md, cwd=src.parent).stdout

    # Links to another chapter jump within the PDF. The PDF is shared outside GitHub, so any other
    # link into the repository (notebooks, data files, GitHub pages) becomes plain text.
    def fix_link(m):
        href = html.unescape(m.group(1))
        t = target_for(href, src)
        if t:
            return f'<a href="{html.escape(t)}"{m.group(2)}>{m.group(3)}</a>'
        if is_repo_href(href, src):
            return f'<span class="file">{m.group(3)}</span>'
        return m.group(0)
    out = re.sub(r'<a href="([^"]*)"([^>]*)>(.*?)</a>', fix_link, out, flags=re.S)

    def fix_src(m):
        s = html.unescape(m.group(1))
        if re.match(r'^[a-z]+:', s):
            return m.group(0)
        return f'src="{(src.parent / s).resolve().as_uri()}"'
    out = re.sub(r'src="([^"]*)"', fix_src, out)
    # Chart captions (paragraphs that open with a bold "Chart N.") get a class the stylesheet can target.
    out = re.sub(r'<p>(?=<strong>Chart \d+[a-z]?\.)', '<p class="caption">', out)
    if not wrap:
        return out
    if front:
        return f'<section class="front" id="{key}-top">\n{out}\n</section>'
    return f'<section class="chapter" id="{key}-top"><div class="chapter-label">Chapter {n}</div>\n{out}\n</section>'


def toc(chapters_html, pages=None):
    pages = pages or {}
    items = []
    for chunk in chapters_html:
        for m in re.finditer(r'<h([12])[^>]*id="([^"]+)"[^>]*>(.*?)</h\1>', chunk, re.S):
            level, hid, inner = m.groups()
            if level == '2' and chunk.startswith('<section class="front"'):
                continue  # front matter is listed by its title only
            num = re.search(r'<span class="header-section-number">([^<]*)</span>', inner)
            text = re.sub(r'<[^>]+>', '', re.sub(r'<span class="header-section-number">[^<]*</span>', '', inner)).strip()
            n = f'<span class="num">{num.group(1)}</span>' if num else ''
            cls = 'ch' if level == '1' else 'sec'
            pg = pages.get(hid, '')
            items.append(f'<li class="{cls}">{n}<a href="#{hid}">{text}</a><span class="pg">{pg}</span></li>')
    return '<nav class="toc"><h2>Contents</h2><ol>' + '\n'.join(items) + '</ol></nav>'



def short_ids(doc, limit=80):
    """Shorten long heading ids: Chrome turns each id into a PDF link destination, and PDF names over 127 bytes
    break links in some viewers. Keeps the readable start of the id and adds a short hash so ids stay unique."""
    new = {}
    for i in set(re.findall(r' id="([^"]+)"', doc)):
        if len(i.encode()) > limit:
            new[i] = i[:limit - 9].rstrip('-') + '-' + hashlib.sha1(i.encode()).hexdigest()[:8]
    if not new:
        return doc
    doc = re.sub(r' id="([^"]+)"', lambda m: f' id="{new.get(m[1], m[1])}"', doc)
    return re.sub(r'href="#([^"]+)"', lambda m: f'href="#{new.get(m[1], m[1])}"', doc)


def set_author(pdf_path):
    """Chrome leaves the Author out of the PDF's properties; add it with qpdf, if installed."""
    if not shutil.which('qpdf'):
        return
    trailer = subprocess.run(['qpdf', '--show-object=trailer', str(pdf_path)], check=True, stdout=subprocess.PIPE, text=True).stdout
    m = re.search(r'/Info (\d+) (\d+) R', trailer)
    if not m:
        return
    ref = f'obj:{m[1]} {m[2]} R'
    info = json.loads(subprocess.run(['qpdf', '--json=2', '--json-key=qpdf', f'--json-object={m[1]} {m[2]} R', str(pdf_path)],
                                     check=True, stdout=subprocess.PIPE, text=True).stdout)['qpdf'][1][ref]['value']
    info['/Author'] = 'u:' + AUTHOR
    upd = pdf_path.with_suffix('.info.json')
    upd.write_text(json.dumps({'qpdf': [{'jsonversion': 2}, {ref: {'value': info}}]}))
    tmp = pdf_path.with_suffix('.tmp.pdf')
    subprocess.run(['qpdf', str(pdf_path), f'--update-from-json={upd}', str(tmp)], check=True)
    tmp.replace(pdf_path)
    upd.unlink()

def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--out', default=str(ROOT / 'pdf' / 'croton-harmon-academic-performance.pdf'))
    ap.add_argument('--html-only', action='store_true')
    ap.add_argument('--no-numbers', action='store_true')
    ap.add_argument('--check', action='store_true', help='exit 1 if the PDF is older than its sources')
    a = ap.parse_args()
    if a.check:
        sys.exit(check())
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    label, when = version_text()
    front = [convert(k, p, 0, False, front=True) for k, p in FRONT if (ROOT / p).exists()]
    body, parts = [], []
    for i, (k, p) in enumerate(CHAPTERS):
        md, moved = split_appendix(chapter_md(p))
        body.append(convert(k, p, i + 1, not a.no_numbers, md=md))
        if moved:
            title = re.sub(r'[*_`]', '', re.search(r'^# (.+)$', md, re.M).group(1)).strip()
            part = f'## Chapter {i + 1}. {title}\n\n' + ''.join(re.sub(r'^(#{2,5}) ', r'#\1 ', m, flags=re.M) for m in moved)
            parts.append(convert(f'apx-{k}', p, 0, False, front=True, md=part, wrap=False))
    if parts:
        head = run(['pandoc', '-f', 'gfm', '-t', 'html5', '--id-prefix', 'apx-', '--wrap=none'],
                   input=f'# {APPENDIX_TITLE}\n\n{APPENDIX_INTRO}\n').stdout
        body.append(f'<section class="chapter appendix" id="apx-top"><div class="chapter-label">Appendix</div>\n{head}{"".join(parts)}\n</section>')
    chapters = front + body
    title = (f'<section class="title-page"><h1>{html.escape(TITLE)}</h1>'
             '<div class="sub">State test results compared with similar districts and the state; '
             '<span class="nobreak">fact-checking</span> the district\'s own claims about its results; and how the district\'s spending, staffing and community wealth influence academic outcomes. From public data.</div>'
             f'<div class="author">{AUTHOR}</div>'
             f'<div class="meta">Version {html.escape(label)}<br>'
             f'<strong>{when:%B} {when.day}, {when:%Y}, {when:%-I:%M %p} New York time</strong></div></section>')
    css = CSS % {'short': 'Croton-Harmon academic performance 2022-2026', 'version': label}
    page = out.parent / 'book.html'

    def write(pages):
        doc = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="author" content="{AUTHOR}"><title>{html.escape(TITLE)}</title>'
               f'<style>{css}</style></head><body>{title}{toc(chapters, pages)}{"".join(chapters)}</body></html>')
        ids = set(re.findall(r' id="([^"]+)"', doc))
        def relink(m):  # links into or out of the appendix's moved sections
            h = m[1]
            if h in ids:
                return m[0]
            for alt in (f'apx-{h}', h[4:] if h.startswith('apx-') else None):
                if alt and alt in ids:
                    return f'href="#{alt}"'
            return m[0]
        doc = re.sub(r'href="#([^"]+)"', relink, doc)
        page.write_text(short_ids(doc))

    # Pass 1 marks each contents entry with a placeholder page so the contents keep their length;
    # the printed PDF's text then gives each heading's page for pass 2 (Chrome has no target-counter()).
    heads = [(hid, re.sub(r'<[^>]+>', '', re.sub(r'<span class="header-section-number">[^<]*</span>', '', inner)).strip(),
              (re.search(r'<span class="header-section-number">([^<]*)</span>', inner) or [None, ''])[1])
             for c in chapters for _, hid, inner in re.findall(r'<h([12])[^>]*id="([^"]+)"[^>]*>(.*?)</h\1>', c, re.S)]
    write({h: '000' for h, _, _ in heads})
    print(f'HTML: {page}')
    if a.html_only:
        return
    chrome = next((c for c in CHROMES if c and Path(c).exists()), None)
    if not chrome:
        sys.exit('Chrome or Chromium not found; open the HTML and print it to PDF instead.')

    def pdf():
        run([chrome, '--headless=new', '--disable-gpu', '--allow-file-access-from-files', '--no-pdf-header-footer',
             f'--print-to-pdf={out}', page.as_uri()])
    pdf()
    if shutil.which('pdftotext'):
        texts = subprocess.run(['pdftotext', '-layout', str(out), '-'], check=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True).stdout.split('\f')
        # Compare without spaces or hyphens (line breaks split words), and drop each page's footer line.
        norm = lambda t: re.sub(r'[\s\-\u00ad]+', '', t)
        flat = [norm(t.rstrip().rsplit('\n', 1)[0]) for t in texts]
        toc_pages = [i for i, t in enumerate(flat) if 'Contents' in t[:20]]
        start = (toc_pages[-1] if toc_pages else 0) + 1
        firsts = [norm('Chapter')] + [norm(re.sub(r'<[^>]+>', '', m)) for f in front for m in re.findall(r'<h1[^>]*>(.*?)</h1>', f, re.S)[:1]]
        while start < len(flat) and not any(flat[start].startswith(x) for x in firsts) and 'CHAPTER' not in flat[start][:12]:
            start += 1
        pages = {}
        for hid, text, num in heads:
            key = norm(((num + ' ') if num else '') + text)[:40]
            for i in range(start, len(flat)):
                if key in flat[i]:
                    pages[hid] = i + 1
                    start = i
                    break
        write(pages)
        pdf()
        missing = [t for h, t, _ in heads if h not in pages]
        if missing:
            print(f'Contents: no page found for {len(missing)} headings, e.g. {missing[:3]}')
    else:
        print('pdftotext not found: the contents have no page numbers.')
    set_author(out)
    if out.resolve() == (ROOT / 'pdf' / 'croton-harmon-academic-performance.pdf').resolve():
        SOURCES.write_text(json.dumps({'version': label, 'fingerprint': fingerprint()}, indent=1) + '\n')
    print(f'PDF:  {out}  (version {label})')


if __name__ == '__main__':
    main()
