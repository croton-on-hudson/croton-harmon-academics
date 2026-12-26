"""Search saved YouTube captions of board meetings for talk about test scores and results.

Usage: python3 -I search_captions.py CAPTIONS_DIR [VIDEO_ID ...]

CAPTIONS_DIR holds one file per video, named VIDEO_ID.txt, with lines like "[1261] caption text" (seconds, text).
The caption files are not in the repository (they may name teachers). ../meetings/scripts/download_captions.py
downloads them from YouTube in this format.
"""
import re
import sys
from pathlib import Path

VIDEO_LIST = Path(__file__).resolve().parent.parent / "claims" / "board_videos_list.txt"
MIN_GAP = 220  # characters between printed matches, so one passage prints once

# YouTube often hears "Regents" as "region" or "regions", and "annual report" as "animal report".
TERMS = re.compile(
    r"\b(?:region'?s?|regents?) (?:exam|test|score|result|diploma|and ap|level|class|course)\w*"
    r"|pass(?:ing)? rate|test (?:score|result|data)s?|testing data"
    r"|state (?:tests?|exams?|assessments?|testing|average|scores?|data)\b"
    r"|(?:3|three) (?:to|through) (?:8|eight)"
    r"|(?:ela|math|reading|english|ap|sat|act) (?:scores?|results|proficiency|data)"
    r"|proficien(?:cy|t)|(?:below|at|above) grade level|learning loss|graduation rates?"
    r"|u\.?s\.? news|niche|ranking|high(?:est)?[- ]perform\w*"
    r"|academic (?:rigor|performance|excellence|achievement|outcomes?|results)"
    r"|student (?:achievement|performance|outcomes?)|(?:annual|animal) reports?|blue ribbon"
    r"|year over year|achievement gap|star (?:test|assess|data|read|math)\w*|benchmark (?:data|assess)\w*",
    re.I,
)


def load(path):
    """Join a caption file into one string, keeping the time at which each line starts."""
    text, starts = "", []
    for line in path.read_text().splitlines():
        m = re.match(r"\[(\d+)\] (.*)", line)
        if m:
            starts.append((len(text), int(m[1])))
            text += re.sub(r"\s+", " ", m[2]).strip() + " "
    return text, starts


def main():
    folder, wanted = Path(sys.argv[1]), set(sys.argv[2:])
    for row in VIDEO_LIST.read_text().splitlines():
        video, title = row.split("|")[:2]
        path = folder / f"{video}.txt"
        if not path.exists() or (wanted and video not in wanted):
            continue
        text, starts = load(path)
        print(f"\n## {title} https://www.youtube.com/watch?v={video}")
        last = -MIN_GAP
        for m in TERMS.finditer(text):
            if m.start() - last < MIN_GAP:
                continue
            last = m.start()
            seconds = [s for pos, s in starts if pos <= m.start()][-1]
            print(f"{seconds}s | {text[max(0, m.start() - 110):m.end() + 110]}")


if __name__ == "__main__":
    main()
