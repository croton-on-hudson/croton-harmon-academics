"""Count how often "vision map" is said at board meetings, in croton.news transcripts and in YouTube captions.

Usage (from the repository root):

    .venv/bin/python -I vision-map/scripts/count_mentions.py [CAPTIONS_DIR]

1. croton.news transcripts. The script reads the croton.news sitemap, downloads every transcript page in it
   (URLs containing /transcript/ or ending in -transcript) into vision-map/cache/croton-news/, and parses each
   into timed segments. Pages already in the cache are not downloaded again, so delete the folder to refresh.
   The cache is not in the repository (.gitignore excludes every cache/ folder). Only Croton-Harmon Board of
   Education transcripts are counted (title containing "Education" or "CHUFSD"). A mention is any match of
   "vision map" (also "vision-map", "vision maps", "visionmap"). The chapter's search (December 24, 2026)
   found 126 mentions in 26 board transcripts (October 10, 2024 to October 15, 2026; the May 12, 2026 candidate
   forum is one of them), when the sitemap listed 148 transcripts. A rerun the same evening, with 172
   transcripts in the sitemap, gave the same 126 in 26.

2. YouTube automatic captions (optional). CAPTIONS_DIR holds one file per video, VIDEO_ID.txt, with lines like
   "[1261] caption text" (seconds, text): the same saved captions that reappointment/search_captions.py reads
   (32 board meetings from January 2024 to December 2025). They are not in the repository, so this part runs
   only where those files are kept; ../../meetings/scripts/download_captions.py downloads them. Only captions
   dated from CAPTIONS_FROM to CAPTIONS_TO are counted, the period of the published count: the 2022-2023
   captions downloaded on December 26, 2026 are left out until a wider count is reviewed. Captions mishear the phrase,
   so the caption search also counts "vision maap", "division map", "vision mat" and "vision math". The script
   prints the count for all captioned meetings and for those with no croton.news transcript, which is the
   count that adds to the transcript count (about 70 in December 2026: 69 in the 21 captioned meetings with no
   croton.news transcript, 16 of them with at least one mention). The other 11 captioned meetings are also in
   the croton.news set; across all 32 caption files the count is 131.

Prints one line per meeting with a mention, then the totals. Writes nothing else.
"""
import csv
import datetime
import html
import re
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / "vision-map" / "cache" / "croton-news"
VIDEO_LIST = ROOT / "claims" / "board_videos_list.txt"  # VIDEO_ID|title|seconds|url
CAPTIONS_FROM, CAPTIONS_TO = datetime.date(2024, 1, 1), datetime.date(2025, 12, 31)
SITEMAP = "https://croton.news/sitemap.xml"
HEADERS = {"User-Agent": "Mozilla/5.0"}

TRANSCRIPT_TERM = re.compile(r"vision[\s-]*ma+ps?|visionmap", re.I)
CAPTION_TERM = re.compile(r"vision\s*ma+p|division map|vision mat|vision math", re.I)


def fetch(url, path):
    """Download url to path unless it is already cached; return the text."""
    if not path.exists():
        with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=60) as r:
            path.write_bytes(r.read())
        time.sleep(0.5)
    return path.read_text(errors="ignore")


def parse_transcript(page):
    """Return (title, [segment text, ...]) from a croton.news transcript page."""
    title = html.unescape(re.search(r"<title>(.*?)</title>", page, re.S).group(1).strip())
    segments = []
    for m in re.finditer(r'<div id="t=(\d+)"(.*?)</div>\s*</div>', page, re.S):
        text = html.unescape(re.sub(r"<[^>]+>", " ", m.group(2)))
        segments.append(re.sub(r"\s+", " ", text).strip())
    return title, segments


def count_transcripts():
    CACHE.mkdir(parents=True, exist_ok=True)
    sitemap = fetch(SITEMAP, CACHE / "sitemap.xml")
    urls = [u for u in re.findall(r"<loc>([^<]*)</loc>", sitemap) if "/transcript/" in u or u.endswith("-transcript")]
    total, meetings, youtube_ids = 0, [], set()
    for url in urls:
        key = re.sub(r"[^A-Za-z0-9_-]", "_", url.split("croton.news/")[1])
        try:
            title, segments = parse_transcript(fetch(url, CACHE / f"{key}.html"))
        except Exception as e:  # a page that fails to download is reported, not counted
            print(f"failed: {url} ({e})")
            continue
        m = re.search(r"/transcript/yt-(.+)$", url)
        if m:
            youtube_ids.add(m.group(1))
        if "Education" not in title and "CHUFSD" not in title:
            continue
        n = sum(len(TRANSCRIPT_TERM.findall(s)) for s in segments)
        if n:
            total += n
            meetings.append((title, url, n))
    print(f"croton.news: {len(urls)} transcripts in the sitemap")
    for title, url, n in meetings:
        print(f"  {n:3d}  {title[:80]}  {url}")
    print(f"croton.news total: {total} mentions in {len(meetings)} board transcripts\n")
    return youtube_ids


def caption_text(path):
    return " ".join(m.group(1) for m in re.finditer(r"^\[\d+\]\s*(.*)$", path.read_text(), re.M))


def count_captions(folder, youtube_ids):
    titles = dict(line.split("|")[:2] for line in VIDEO_LIST.read_text().splitlines() if "|" in line)
    # meeting dates, including those of videos whose titles carry none, from the board meetings analysis
    with open(ROOT / "meetings" / "data" / "meeting_language.csv", newline="") as f:
        dates = {r["video"]: datetime.date.fromisoformat(r["date"]) for r in csv.DictReader(f) if r["video"]}
    files = [p for p in sorted(folder.glob("*.txt"))
             if CAPTIONS_FROM <= dates.get(p.stem, datetime.date.min) <= CAPTIONS_TO]
    all_total, extra_total, extra_meetings, extra_with = 0, 0, 0, 0
    for path in files:
        video = path.stem
        n = len(CAPTION_TERM.findall(caption_text(path)))
        on_croton_news = video in youtube_ids
        all_total += n
        if not on_croton_news:
            extra_total += n
            extra_meetings += 1
            extra_with += n > 0
        if n:
            note = "also on croton.news" if on_croton_news else ""
            print(f"  {n:3d}  {titles.get(video, video)[:70]}  {video}  {note}")
    print(f"captions: {all_total} mentions in all {len(files)} captioned meetings")
    print(f"captions, meetings with no croton.news transcript: {extra_total} mentions in {extra_meetings} meetings "
          f"({extra_with} with at least one)")


def main():
    youtube_ids = count_transcripts()
    if len(sys.argv) > 1:
        count_captions(Path(sys.argv[1]), youtube_ids)
    else:
        print("captions: skipped (give CAPTIONS_DIR to count them)")


if __name__ == "__main__":
    main()
