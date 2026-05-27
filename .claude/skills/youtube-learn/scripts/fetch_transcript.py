#!/usr/bin/env python3
"""Fetch a YouTube video's transcript as plain text for study/notes.

Usage:
    python3 fetch_transcript.py <youtube-url-or-id> [--lang en,ru] [--timestamps]

Prints metadata followed by the transcript to stdout. On failure prints a
diagnostic to stderr and exits non-zero. Dependencies (youtube-transcript-api,
yt-dlp) are installed on first run if missing.
"""
import argparse
import re
import subprocess
import sys


def ensure_deps():
    missing = []
    try:
        import youtube_transcript_api  # noqa: F401
    except ImportError:
        missing.append("youtube-transcript-api")
    try:
        import yt_dlp  # noqa: F401
    except ImportError:
        missing.append("yt-dlp")
    if missing:
        print(f"[setup] installing: {', '.join(missing)}", file=sys.stderr)
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "-q", *missing], check=True
        )


def extract_video_id(value: str):
    value = value.strip()
    if re.fullmatch(r"[0-9A-Za-z_-]{11}", value):
        return value
    m = re.search(
        r"(?:v=|/shorts/|/embed/|youtu\.be/|/v/|/live/)([0-9A-Za-z_-]{11})", value
    )
    return m.group(1) if m else None


def fmt_ts(seconds: float) -> str:
    seconds = int(seconds)
    h, rem = divmod(seconds, 3600)
    m, s = divmod(rem, 60)
    return f"{h:d}:{m:02d}:{s:02d}" if h else f"{m:d}:{s:02d}"


def get_transcript(video_id: str, langs):
    from youtube_transcript_api import YouTubeTranscriptApi

    api = YouTubeTranscriptApi()
    used_lang = None
    try:
        fetched = api.fetch(video_id, languages=langs)
        used_lang = getattr(fetched, "language_code", langs[0])
    except Exception:
        # Preferred languages unavailable: fall back to any listed transcript.
        listing = api.list(video_id)
        transcript = next(iter(listing))
        fetched = transcript.fetch()
        used_lang = transcript.language_code
    snippets = [(s.start, s.text) for s in fetched]
    return used_lang, snippets


def get_metadata(url: str):
    try:
        import yt_dlp

        opts = {"quiet": True, "skip_download": True, "no_warnings": True}
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(url, download=False)
        return {
            "title": info.get("title"),
            "author": info.get("uploader") or info.get("channel"),
            "duration": info.get("duration"),
            "upload_date": info.get("upload_date"),
        }
    except Exception:
        return {}


def is_allowlist_block(err: BaseException) -> bool:
    text = f"{type(err).__name__} {err}".lower()
    return "host_not_allowed" in text or "host not in allowlist" in text or (
        "403" in text and "forbidden" in text
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", help="YouTube URL or 11-char video id")
    parser.add_argument(
        "--lang",
        default="en",
        help="comma-separated preferred languages, e.g. 'en,ru' (default: en)",
    )
    parser.add_argument(
        "--timestamps",
        action="store_true",
        help="prefix each line with [h:mm:ss] timestamps",
    )
    args = parser.parse_args()

    video_id = extract_video_id(args.video)
    if not video_id:
        print(f"error: could not parse a video id from {args.video!r}", file=sys.stderr)
        sys.exit(2)

    ensure_deps()
    url = f"https://www.youtube.com/watch?v={video_id}"
    langs = [s.strip() for s in args.lang.split(",") if s.strip()] or ["en"]

    try:
        used_lang, snippets = get_transcript(video_id, langs)
    except Exception as err:
        if is_allowlist_block(err):
            print(
                "error: outbound request to YouTube was blocked by this "
                "environment's network allowlist (host_not_allowed / 403).\n"
                "This skill needs egress to youtube.com. Enable it by choosing a "
                "network policy that allows YouTube when creating the environment, "
                "or run this skill where YouTube egress is permitted.\n"
                "Docs: https://code.claude.com/docs/en/claude-code-on-the-web",
                file=sys.stderr,
            )
            sys.exit(3)
        print(f"error: could not retrieve transcript: {type(err).__name__}: {err}",
              file=sys.stderr)
        sys.exit(1)

    meta = get_metadata(url)

    print(f"URL: {url}")
    if meta.get("title"):
        print(f"TITLE: {meta['title']}")
    if meta.get("author"):
        print(f"AUTHOR: {meta['author']}")
    if meta.get("duration"):
        print(f"DURATION: {fmt_ts(meta['duration'])}")
    if meta.get("upload_date"):
        d = meta["upload_date"]
        print(f"UPLOADED: {d[:4]}-{d[4:6]}-{d[6:]}")
    print(f"TRANSCRIPT_LANG: {used_lang}")
    print(f"SNIPPETS: {len(snippets)}")
    print("----TRANSCRIPT----")

    if args.timestamps:
        for start, text in snippets:
            clean = " ".join(text.split())
            if clean:
                print(f"[{fmt_ts(start)}] {clean}")
    else:
        text = " ".join(" ".join(t.split()) for _, t in snippets)
        print(text)


if __name__ == "__main__":
    main()
