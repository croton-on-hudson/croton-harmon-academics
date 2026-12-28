"""Calendar version for the write-ups: date and time (to the minute) plus the short commit hash.

    2026.12.24-1915+4f2f19c

The date and time are the commit's time in New York (the district's time zone). A commit can't
contain its own hash, so the GitHub Action `.github/workflows/stamp-version.yml` stamps the version
of each pushed commit into the main report in a follow-up commit marked [skip ci]; the stamped hash
is the commit whose content the report has (the follow-up changes only the version line).

    python3 scripts/stamp_version.py            # print the version of HEAD
    python3 scripts/stamp_version.py --stamp    # write it into the files in FILES
    python3 scripts/stamp_version.py --stamp --commit <sha>

The version line in a file is the text between the markers
    <!-- version -->...<!-- /version -->
Files without the markers are left alone. The PDF build (scripts/build_pdf.py) uses version().

Each write-up also carries a date line under its title ("December 24, 2026."): the date its text last
changed. stamp_dates() keeps those lines current, from git: the New York date of the last commit that
changed the file's text (version and date lines aside), or today if the file has uncommitted changes.
The PDF build runs it first, so the PDF and the website (which reads the files) show the same dates.

    python3 scripts/stamp_version.py --dates    # update the date lines of every write-up
"""
import argparse
import sys
import re
import subprocess
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
FILES = ['reports/academic-performance-report.md']
TZ = ZoneInfo('America/New_York')
MARKER = re.compile(r'<!-- version -->.*?<!-- /version -->', re.S)
MONTHS = 'January|February|March|April|May|June|July|August|September|October|November|December'
# The date line: the first line after the title that is only a date, within the first few lines.
DATE_LINE = re.compile(rf'\A((?:[^\n]*\n){{1,6}}?)((?:{MONTHS}) \d{{1,2}}, \d{{4}})\.[ \t]*$', re.M)


def _git(*args):
    return subprocess.run(['git', *args], cwd=ROOT, capture_output=True, text=True)


def text_of(md):
    """A write-up's text without its version line and date line, for telling real changes from stamps."""
    md = MARKER.sub('', md)
    return DATE_LINE.sub(r'\1', md, count=1)


def changed_since(path, commit='HEAD'):
    """True if the working copy of path differs from commit in more than its version and date lines."""
    old = _git('show', f'{commit}:{path}')
    if old.returncode:
        return True
    return text_of((ROOT / path).read_text()) != text_of(old.stdout)


def last_changed(path):
    """New York date of the last change to path's text: today if uncommitted, else the latest commit that changed it."""
    if changed_since(path):
        return datetime.now(TZ).date()
    for row in _git('log', '--format=%H %ct', '--', path).stdout.split('\n'):
        if not row:
            continue
        sha, ts = row.split()
        new, old = _git('show', f'{sha}:{path}'), _git('show', f'{sha}^:{path}')
        if old.returncode or text_of(new.stdout) != text_of(old.stdout):
            return datetime.fromtimestamp(int(ts), TZ).date()
    return datetime.now(TZ).date()


def write_ups():
    import build_pdf  # the reading order lives in site/hugo.toml; build_pdf reads it
    return [p for _, p in build_pdf.FRONT + build_pdf.CHAPTERS]


def stamp_dates(paths=None):
    """Set each write-up's date line to the date its text last changed. Returns the files changed."""
    changed = []
    for f in paths or write_ups():
        p = ROOT / f
        s = p.read_text()
        m = DATE_LINE.search(s)
        if not m:
            continue
        d = last_changed(f)
        new = f'{d:%B} {d.day}, {d:%Y}'
        if m.group(2) != new:
            p.write_text(s[:m.start(2)] + new + s[m.end(2):])
            changed.append(f'{f}: {m.group(2)} -> {new}')
    return changed


def version(commit='HEAD'):
    out = subprocess.run(['git', 'show', '-s', '--format=%ct %h', commit], cwd=ROOT,
                         capture_output=True, text=True, check=True).stdout.split()
    when = datetime.fromtimestamp(int(out[0]), TZ)
    return f"{when:%Y.%m.%d-%H%M}+{out[1]}", when


def line(commit='HEAD'):
    v, when = version(commit)
    return (f"<!-- version -->Version {v} ({when:%B} {when.day}, {when:%Y}, "
            f"{when:%-I:%M %p} New York time; commit {v.split('+')[1]})<!-- /version -->")


def stamp(commit='HEAD'):
    new = line(commit)
    changed = []
    for f in FILES:
        p = ROOT / f
        s = p.read_text()
        t, n = MARKER.subn(new, s, count=1)
        if n and t != s:
            p.write_text(t)
            changed.append(f)
    return changed


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--stamp', action='store_true', help='write the version into the files')
    ap.add_argument('--commit', default='HEAD')
    ap.add_argument('--dates', action='store_true', help="update each write-up's date line from git")
    a = ap.parse_args()
    if a.dates:
        print('\n'.join(stamp_dates()) or 'dates are current')
    elif a.stamp:
        print('\n'.join(stamp(a.commit)) or 'nothing to change')
    else:
        print(version(a.commit)[0])
