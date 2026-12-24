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
"""
import argparse
import re
import subprocess
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
FILES = ['reports/academic-performance-report.md']
TZ = ZoneInfo('America/New_York')
MARKER = re.compile(r'<!-- version -->.*?<!-- /version -->', re.S)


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
    a = ap.parse_args()
    if a.stamp:
        print('\n'.join(stamp(a.commit)) or 'nothing to change')
    else:
        print(version(a.commit)[0])
