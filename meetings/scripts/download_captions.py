"""Download the YouTube automatic captions of board meeting videos and save them as caption text files.

Usage (from the repository root or anywhere):

    python meetings/scripts/download_captions.py VIDEO_LIST [--out DIR] [--yt-dlp PATH] [--pause SECONDS]

VIDEO_LIST is a text file with one video per line; the YouTube id is the first field, so
claims/board_videos_list.txt works as it is, as does a plain list of ids.

For each video the script asks yt-dlp (using node as its JavaScript runtime) for YouTube's automatic English
captions in json3 format, without downloading the video, and writes OUT/VIDEO_ID.txt with one caption event per
line as "[seconds] text" (seconds are the event start, rounded down). This is the format of the saved files in
meetings/text/captions/ and of the Whisper transcripts, and the one read by reappointment/search_captions.py,
vision-map/scripts/count_mentions.py and meetings/meeting_language.ipynb. A video whose file already exists is
skipped, so the script can be stopped and restarted. Output goes to meetings/text/captions by default, which is
not committed (the texts may name teachers).

The caption files of 2024-2026 in meetings/text/captions/ were saved earlier in December 2026, before this
script was written; those of the 41 meetings of 2022-2023 were downloaded with it on December 26, 2026. That
day it also downloaded three of the earlier files again (0B3e1RXr8S8, 53vV66enyG8,
J1-OB8UuQF8) and wrote files byte for byte identical to the saved ones, with the SHA-256 checksums in
meetings/data/input_manifest.csv. YouTube can regenerate captions, so a later download may differ; the notebook
reports any file whose checksum doesn't match the manifest.

Needs: yt-dlp and node on the PATH (or --yt-dlp). They are not in the project's Pipfile, because the analyses
only read the saved files. YouTube may refuse requests ("confirm you're not a bot"); such videos are reported
and skipped.
"""
import argparse
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

MEETINGS = Path(__file__).resolve().parent.parent


def video_ids(path):
    ids = []
    for line in Path(path).read_text().splitlines():
        vid = line.split("|")[0].strip()
        if vid and not vid.startswith("#"):
            ids.append(vid)
    return ids


def json3_lines(data):
    """Turn YouTube json3 captions into "[seconds] text" lines, one per event that holds words."""
    lines = []
    for ev in data.get("events", []):
        text = " ".join("".join(seg.get("utf8", "") for seg in ev.get("segs", [])).split())
        if text:
            lines.append(f"[{int(ev.get('tStartMs', 0)) // 1000}] {text}")
    return lines


def fetch(vid, ytdlp):
    """Return the caption lines of one video, or None if yt-dlp could not get them."""
    with tempfile.TemporaryDirectory() as tmp:
        r = subprocess.run([ytdlp, "--js-runtimes", "node", "-q", "--no-warnings", "--skip-download",
                            "--write-auto-subs", "--sub-langs", "en", "--sub-format", "json3",
                            "-o", str(Path(tmp) / "%(id)s"), f"https://www.youtube.com/watch?v={vid}"],
                           capture_output=True, text=True)
        found = sorted(Path(tmp).glob(f"{vid}*.json3"))
        if not found:
            print(vid, "no captions downloaded:", r.stderr.strip()[-300:], flush=True)
            return None
        return json3_lines(json.loads(found[0].read_text()))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("video_list", help="file with one YouTube id per line (first '|'-separated field)")
    ap.add_argument("--out", default=str(MEETINGS / "text" / "captions"), help="output folder (default: meetings/text/captions)")
    ap.add_argument("--yt-dlp", default="yt-dlp", dest="ytdlp", help="yt-dlp executable (default: yt-dlp on the PATH)")
    ap.add_argument("--pause", type=float, default=5, help="seconds to wait between videos (default: 5)")
    args = ap.parse_args()
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    done = failed = 0
    for vid in video_ids(args.video_list):
        out = out_dir / f"{vid}.txt"
        if out.exists():
            continue
        lines = fetch(vid, args.ytdlp)
        if not lines:
            failed += 1
        else:
            tmp = out.with_suffix(".part")   # written whole, then renamed, so a half-written file never looks finished
            tmp.write_text("\n".join(lines))   # no final newline, as in the saved files
            tmp.rename(out)
            done += 1
            print(vid, f"{len(lines)} caption lines", flush=True)
        time.sleep(args.pause)
    print(f"finished: {done} saved, {failed} without captions", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
