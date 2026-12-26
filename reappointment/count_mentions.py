"""Count how often "tiger" was said at board meetings before the reappointment vote, against mentions of results.

Usage: python3 -I count_mentions.py CAPTIONS_DIR

Reads the saved YouTube captions (see search_captions.py; the files are not in the repository) of every board
meeting up to the June 12, 2025 vote, and stops that meeting's captions at the vote (6,200 seconds in).
The May 2025 candidate forum is left out because it is not a board meeting. Only meetings from FIRST (January 1,
2024) are counted: the published count covers the 23 meetings from January 11, 2024, because the 2022-2023 captions
could not be downloaded when it was made. They were downloaded on December 26, 2026
(../meetings/scripts/download_captions.py) and are left out here until a wider count is reviewed.

"Results" are the score terms that search_captions.py uses to find talk about test scores and results
(proficiency, test scores, Regents exams, AP scores, graduation rates, rankings, Blue Ribbon and so on).
Every match is counted. "Tiger" counts "tiger" and "tigers", split into the names of school programs and
places (Tiger Day, Tiger Den, Tiger Tuesday, Tiger Sports Showcase, Tiger Tech, the Tiger welcome) and all
other uses (the mascot, "Tiger students", "good evening, Tigers").

Writes count_mentions.csv next to this script, one row per meeting.
"""
import csv
import datetime
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # python3 -I leaves the script folder off the path
from search_captions import TERMS, VIDEO_LIST, load  # noqa: E402

VOTE = datetime.date(2025, 6, 12)
FIRST = datetime.date(2024, 1, 1)  # see the docstring
VOTE_VIDEO, VOTE_SECONDS = "P-88M8ja7EA", 6200
LEFT_OUT = {"SK5Pj-lvmAs"}  # candidate forum, May 2025
# Videos whose titles carry no date. P-88M8ja7EA is the vote meeting. SaOauCiRia8 sits between the May 8 and
# June 12, 2025 videos in the district's list, so it is before the vote. Its
# date is May 20, 2025: BoardDocs lists a Work Session and Ceremony that day, and the captions open with a volunteer
# recognition and the results of the May 20, 2025 election.
DATES = {"P-88M8ja7EA": datetime.date(2025, 6, 12), "SaOauCiRia8": datetime.date(2025, 5, 20)}
MONTHS = {m: i for i, m in enumerate(
    "January February March April May June July August September October November December".split(), 1)}
TIGER = re.compile(r"\btiger'?s?\b", re.I)
PROGRAM = re.compile(r"\btiger'?s? ?(?:days?|d[ae]n|end|tuesdays?|sports showcase|tech|welcom\w*)\b", re.I)


def meeting_date(video, title):
    m = re.search(r"(\w+) (\d+), (\d{4})", title)
    if m and m[1] in MONTHS:
        return datetime.date(int(m[3]), MONTHS[m[1]], int(m[2]))
    m = re.search(r"(\d+)/(\d+)/(\d+)", title)
    if m:
        return datetime.date(2000 + int(m[3]) % 100, int(m[1]), int(m[2]))
    return DATES.get(video)


def main():
    folder = Path(sys.argv[1])
    rows = []
    for line in VIDEO_LIST.read_text().splitlines():
        video, title = line.split("|")[:2]
        path = folder / f"{video}.txt"
        when = meeting_date(video, title)
        if video in LEFT_OUT or not path.exists() or when is None or when > VOTE or when < FIRST:
            continue
        text, starts = load(path)
        if video == VOTE_VIDEO:
            text = text[: [pos for pos, s in starts if s <= VOTE_SECONDS][-1]]
        tiger = len(TIGER.findall(text))
        program = len(PROGRAM.findall(text))
        rows.append({"date": when.isoformat(), "video": video, "title": title, "tiger": tiger,
                     "tiger_program_names": program, "tiger_other": tiger - program,
                     "results_terms": len(TERMS.findall(text))})
    rows.sort(key=lambda r: r["date"])
    with open(HERE / "count_mentions.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    total = {k: sum(r[k] for r in rows) for k in ("tiger", "tiger_program_names", "tiger_other", "results_terms")}
    print(f"{len(rows)} meetings, {rows[0]['date']} to {rows[-1]['date']}: {total}")
    print("meetings with more tiger than results:", sum(r["tiger"] > r["results_terms"] for r in rows))


if __name__ == "__main__":
    main()
