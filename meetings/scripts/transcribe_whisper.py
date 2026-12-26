"""Download board meeting audio from YouTube and transcribe it locally with Whisper.

Usage (from the repository root or anywhere):

    python meetings/scripts/transcribe_whisper.py VIDEO_LIST [--out DIR] [--audio DIR] [--yt-dlp PATH]

VIDEO_LIST is a text file with one video per line; the YouTube id is the first field, so
claims/board_videos_list.txt ("id|title|seconds|url") works as it is, as does a plain list of ids.

For each video the script downloads the best audio stream with yt-dlp (using node as its JavaScript runtime),
transcribes it with mlx-whisper and writes OUT/VIDEO_ID.txt, one segment per line as "[seconds] text" (the same
format as the saved YouTube captions; seconds are the segment start, rounded down). A video whose transcript
already exists is skipped, so the script can be stopped and restarted. Output goes to meetings/text/whisper by
default, which is not committed (the texts may name teachers); meetings/data/input_manifest.csv records the
files the notebook was run on.

Settings used for the files in the notebook:
    mlx-whisper 0.4.3, model mlx-community/whisper-large-v3-turbo, language "en",
    condition_on_previous_text=False, temperature left at its default (0.0, falling back to 0.2 ... 1.0).

Needs: mlx-whisper (Apple silicon), yt-dlp and node on the PATH (or --yt-dlp), ffmpeg for the audio extraction.
These are not in the project's Pipfile, because the notebook itself only reads the transcripts.
YouTube may refuse downloads ("confirm you're not a bot"); such videos are reported and skipped.
"""
import argparse
import subprocess
import sys
import time
from pathlib import Path

MEETINGS = Path(__file__).resolve().parent.parent
MODEL = "mlx-community/whisper-large-v3-turbo"


def video_ids(path):
    ids = []
    for line in Path(path).read_text().splitlines():
        vid = line.split("|")[0].strip()
        if vid and not vid.startswith("#"):
            ids.append(vid)
    return ids


def download(vid, audio_dir, ytdlp):
    """Download the best audio stream as m4a; return its path, or None if the download failed."""
    audio = audio_dir / f"{vid}.m4a"
    if audio.exists():
        return audio
    r = subprocess.run([ytdlp, "--js-runtimes", "node", "-q", "--no-warnings",
                        "-f", "bestaudio[ext=m4a]/bestaudio", "-x", "--audio-format", "m4a",
                        "-o", str(audio_dir / f"{vid}.%(ext)s"), f"https://www.youtube.com/watch?v={vid}"],
                       capture_output=True, text=True)
    if not audio.exists():
        print(vid, "download failed:", r.stderr.strip()[-300:], flush=True)
        return None
    return audio


def transcribe(audio):
    import mlx_whisper   # imported here so --help works without it
    res = mlx_whisper.transcribe(str(audio), path_or_hf_repo=MODEL, language="en",
                                 condition_on_previous_text=False, verbose=None)
    return [f"[{int(seg['start'])}] {seg['text'].strip()}" for seg in res["segments"] if seg["text"].strip()]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("video_list", help="file with one YouTube id per line (first '|'-separated field)")
    ap.add_argument("--out", default=str(MEETINGS / "text" / "whisper"), help="output folder (default: meetings/text/whisper)")
    ap.add_argument("--audio", default=str(MEETINGS / "text" / "audio"), help="temporary audio folder (default: meetings/text/audio)")
    ap.add_argument("--yt-dlp", default="yt-dlp", dest="ytdlp", help="yt-dlp executable (default: yt-dlp on the PATH)")
    args = ap.parse_args()
    out_dir, audio_dir = Path(args.out), Path(args.audio)
    out_dir.mkdir(parents=True, exist_ok=True)
    audio_dir.mkdir(parents=True, exist_ok=True)

    done = failed = 0
    for vid in video_ids(args.video_list):
        out = out_dir / f"{vid}.txt"
        if out.exists():
            continue
        t0 = time.time()
        audio = download(vid, audio_dir, args.ytdlp)
        if audio is None:
            failed += 1
            continue
        lines = transcribe(audio)
        tmp = out.with_suffix(".part")   # written whole, then renamed, so a half-written file never looks finished
        tmp.write_text("\n".join(lines) + "\n")
        tmp.rename(out)
        audio.unlink()
        done += 1
        print(vid, f"done in {time.time() - t0:.0f} s, {len(lines)} segments", flush=True)
    print(f"finished: {done} transcribed, {failed} failed downloads", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
