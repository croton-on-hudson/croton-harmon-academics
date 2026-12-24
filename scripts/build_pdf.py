"""Build one PDF of the main report and every sub-report, as chapters of a single report.

    python3 scripts/build_pdf.py                 # writes pdf/croton-harmon-academic-performance.pdf
    python3 scripts/build_pdf.py --html-only     # stop after the HTML (pdf/book.html), for checking
    python3 scripts/build_pdf.py --no-numbers    # don't number sections (once the markdown carries its own numbers)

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
    ('grades38', 'grades-3-8/grades-3-8-report.md'),
    ('algebra', 'algebra/algebra-report.md'),
    ('highschool', 'high-school/high-school-report.md'),
    ('ap', 'ap/ap-report.md'),
    ('courses', 'courses/README.md'),
    ('disadv', 'disadvantaged/economically-disadvantaged-report.md'),
    ('sex', 'sex/girls-and-boys-report.md'),
    ('national', 'national/README.md'),
    ('wealth', 'wealth/wealth-effect-report.md'),
    ('spending', 'spending/spending-report.md'),
    ('initiatives', 'initiatives/initiatives-report.md'),
    ('staffing', 'staffing/staffing-report.md'),
    ('claims', 'claims/positive-claims/catalog.md'),
    ('reappt', 'reappointment/README.md'),
]
PREFIX = {path: key for key, path in CHAPTERS}

CHROMES = ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
           '/Applications/Chromium.app/Contents/MacOS/Chromium',
           shutil.which('google-chrome') or '', shutil.which('chromium') or '']

CSS = r"""
@page { size: Letter; margin: 0.8in 0.75in 0.85in 0.75in;
  @bottom-left { content: "%(short)s  \00B7  Version %(version)s"; font: 7.5pt Georgia, serif; color: #666; white-space: nowrap; width: 85%%; }
  @bottom-right { content: counter(page); font: 8pt Georgia, serif; color: #444; width: 10%%; } }
@page :first { @bottom-left { content: none; } @bottom-right { content: none; } }
html { font: 10.5pt/1.45 Georgia, "Times New Roman", serif; color: #1a1a1a; }
body { margin: 0; }
h1, h2, h3, h4 { font-family: "Helvetica Neue", Arial, sans-serif; line-height: 1.25; break-after: avoid; }
h1 { font-size: 20pt; margin: 0 0 0.6em; }
h2 { font-size: 14pt; margin: 1.4em 0 0.4em; border-bottom: 1px solid #ccc; padding-bottom: 2px; }
h3 { font-size: 11.5pt; margin: 1.1em 0 0.3em; }
h4 { font-size: 10.5pt; margin: 1em 0 0.3em; }
.header-section-number { color: #555; margin-right: 0.45em; }
section.chapter > h1 > .header-section-number { display: none; }
section.chapter { break-before: page; }
.chapter-label { font: 600 9pt "Helvetica Neue", Arial, sans-serif; letter-spacing: 0.08em; text-transform: uppercase; color: #8a5a00; margin-bottom: 0.3em; }
p, li { orphans: 3; widows: 3; }
a { color: #1f4e8c; text-decoration: none; }
p:has(+ p > img) { break-after: avoid; }
p:has(> img) { break-inside: avoid; break-before: avoid; }
img { max-width: 100%%; max-height: 5.6in; display: block; margin: 0.6em auto; break-inside: avoid; }
table { border-collapse: collapse; width: 100%%; margin: 0.6em 0 0.9em; font-size: 8.6pt; line-height: 1.3; break-inside: auto; }
th, td { border-bottom: 1px solid #ddd; padding: 3px 5px; vertical-align: top; text-align: left; }
th { background: #f3f3f3; font-family: "Helvetica Neue", Arial, sans-serif; }
tr { break-inside: avoid; }
blockquote { margin: 0.6em 1.2em; color: #444; }
code { font-size: 8.5pt; word-break: break-all; }
section.footnotes, .footnotes { font-size: 8.5pt; border-top: 1px solid #ccc; margin-top: 1.5em; }
.title-page { height: 9in; display: flex; flex-direction: column; justify-content: center; }
.title-page h1 { font-size: 28pt; margin-bottom: 0.4em; border: none; }
.title-page .sub { font-size: 13pt; color: #444; }
.title-page .author { margin-top: 2em; font: 15pt "Helvetica Neue", Arial, sans-serif; color: #1a1a1a; }
.title-page .meta { margin-top: 2.5em; font-size: 10pt; color: #444; line-height: 1.6; }
nav.toc { break-before: page; }
nav.toc h2 { border: none; }
nav.toc ol { list-style: none; padding-left: 0; }
nav.toc li.ch { margin-top: 0.55em; font-weight: 600; }
nav.toc li.sec { padding-left: 2.2em; font-size: 9.5pt; }
nav.toc li { display: flex; align-items: baseline; }
nav.toc a { flex: 1; }
nav.toc .pg { margin-left: 1em; color: #444; min-width: 2em; text-align: right; }
nav.toc .num { display: inline-block; min-width: 3.2em; color: #555; }
"""


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)


def version_text():
    v, when = stamp_version.version('HEAD')
    dirty = run(['git', 'status', '--porcelain', '--'] + [p for _, p in CHAPTERS], cwd=ROOT).stdout.strip()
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


def convert(key, path, n, numbers):
    src = ROOT / path
    md = src.read_text()
    md = re.sub(r'<!-- version -->.*?<!-- /version -->', '', md, flags=re.S)
    cmd = ['pandoc', '-f', 'gfm+footnotes', '-t', 'html5', '--id-prefix', f'{key}-', '--wrap=none']
    if numbers:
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
    return f'<section class="chapter" id="{key}-top"><div class="chapter-label">Chapter {n}</div>\n{out}\n</section>'


def toc(chapters_html, pages=None):
    pages = pages or {}
    items = []
    for chunk in chapters_html:
        for m in re.finditer(r'<h([12])[^>]*id="([^"]+)"[^>]*>(.*?)</h\1>', chunk, re.S):
            level, hid, inner = m.groups()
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
    a = ap.parse_args()
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    label, when = version_text()
    chapters = [convert(k, p, i + 1, not a.no_numbers) for i, (k, p) in enumerate(CHAPTERS)]
    title = (f'<section class="title-page"><h1>{html.escape(TITLE)}</h1>'
             '<div class="sub">State tests in grades 3-8, Regents exams, AP, graduation and college, compared with similar districts and the state; '
             'the district\'s own claims about its results; and its spending, staffing and community wealth. From public data.</div>'
             f'<div class="author">{AUTHOR}</div>'
             f'<div class="meta">Version {html.escape(label)}<br>'
             f'<strong>{when:%B} {when.day}, {when:%Y}, {when:%-I:%M %p} New York time</strong></div></section>')
    css = CSS % {'short': 'Croton-Harmon academic performance 2022-2026', 'version': label}
    page = out.parent / 'book.html'

    def write(pages):
        doc = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="author" content="{AUTHOR}"><title>{html.escape(TITLE)}</title>'
               f'<style>{css}</style></head><body>{title}{toc(chapters, pages)}{"".join(chapters)}</body></html>')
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
        while start < len(flat) and not flat[start].startswith(norm('Chapter')) and 'CHAPTER' not in flat[start][:12]:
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
    print(f'PDF:  {out}  (version {label})')


if __name__ == '__main__':
    main()
