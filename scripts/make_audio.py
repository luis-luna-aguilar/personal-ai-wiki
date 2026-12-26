#!/usr/bin/env python3
"""Turn a digest script (plain text or light Markdown) into one MP3.

Uses Kokoro, an open-weight (Apache 2.0) voice model, hosted by OpenRouter. In the cloud environment the OpenRouter key is
a network secret that the proxy adds to the request, so no key appears here. On a
computer, set OPENROUTER_API_KEY instead.

Usage:
    python3 scripts/make_audio.py digests/2026-12-25/digest.md
    python3 scripts/make_audio.py digest.md --out episode.mp3
    python3 scripts/make_audio.py digest.md --dry-run     # length and cost only

It first runs check_sources.py on the script's folder and stops if an email or link was missed.

Standard library only; ffmpeg is used to join long episodes cleanly.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path

import check_sources

URL = "https://openrouter.ai/api/v1/audio/speech"
MODEL = "hexgrad/kokoro-82m"
VOICE = "af_heart"               # the voice its authors grade highest
USD_PER_CHAR = 0.99 / 1_000_000   # list price read 2026-12-25; OpenRouter also has a host at $4
WORDS_PER_MINUTE = 150
MAX_MINUTES = 10


def to_speech(text: str) -> str:
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)      # links: keep the words
    text = re.sub(r"^#+\s*|^[-*]\s+", "", text, flags=re.M)
    text = re.sub(r"[*_`]{1,3}(\S.*?)[*_`]{1,3}", r"\1", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def chunks(text: str, limit: int) -> list[str]:
    out, cur = [], ""
    for para in text.split("\n\n"):
        pieces = [para] if len(para) <= limit else re.split(r"(?<=[.!?])\s+", para)
        for piece in pieces:
            if cur and len(cur) + len(piece) + 2 > limit:
                out.append(cur)
                cur = ""
            cur = f"{cur}\n\n{piece}" if cur else piece
    return out + ([cur] if cur else [])


def speak(text: str) -> bytes:
    headers = {"Content-Type": "application/json"}
    if os.environ.get("OPENROUTER_API_KEY"):
        headers["Authorization"] = "Bearer " + os.environ["OPENROUTER_API_KEY"]
    body = json.dumps({"model": MODEL, "input": text, "voice": VOICE, "response_format": "mp3"}).encode()
    with urllib.request.urlopen(urllib.request.Request(URL, body, headers), timeout=300) as r:
        data = r.read()
    if len(data) < 1000 or data[:1] == b"{":
        raise RuntimeError("the reply was not audio: " + data[:200].decode("utf-8", "replace"))
    return data


def join(pieces: list[bytes], out: Path) -> None:
    """Join MP3 pieces with ffmpeg: glued bytes leave a broken frame at each seam, and
    Kokoro's files make players show the wrong length until the header is rewritten."""
    if not shutil.which("ffmpeg"):
        if len(pieces) > 1:
            print("ffmpeg not found: pieces joined as is, a click is possible at the seams", file=sys.stderr)
        out.write_bytes(b"".join(pieces))
        return
    with tempfile.TemporaryDirectory() as tmp:
        names = []
        for n, data in enumerate(pieces):
            (Path(tmp) / f"{n}.mp3").write_bytes(data)
            names.append(f"file '{n}.mp3'")
        (Path(tmp) / "list.txt").write_text("\n".join(names))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0",
                        "-i", str(Path(tmp) / "list.txt"), "-c", "copy", str(out.resolve())], check=True)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("script", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--chunk-chars", type=int, default=1500,
                    help="Kokoro starts to rush in long passages, so keep the pieces short")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--max-minutes", type=float, default=MAX_MINUTES, help="only for a backlog chapter the user asked to be long")
    ap.add_argument("--sources-checked", action="store_true",
                    help="only for a backlog chapter: check_sources.py already passed where the sources are")
    args = ap.parse_args()

    text = to_speech(args.script.read_text(encoding="utf-8"))
    words, parts = len(text.split()), chunks(text, args.chunk_chars)
    minutes = words / WORDS_PER_MINUTE
    print(f"{words} words, about {minutes:.1f} min, {len(text)} characters, "
          f"{len(parts)} request(s), about ${len(text) * USD_PER_CHAR:.3f}")
    if minutes > args.max_minutes:
        print(f"Too long: the episode limit is {args.max_minutes:g} minutes. Shorten the script.", file=sys.stderr)
        return 2
    if args.dry_run:
        return 0
    problems = [] if args.sources_checked else check_sources.check(args.script.parent)
    if problems:
        print("No audio yet. Fix these first:\n- " + "\n- ".join(problems), file=sys.stderr)
        return 2
    out = args.out or args.script.with_suffix(".mp3")
    try:
        audio = [speak(p) for p in parts]
    except urllib.error.HTTPError as e:
        print(f"OpenRouter said {e.code}: {e.read()[:300].decode('utf-8', 'replace')}", file=sys.stderr)
        return 1
    join(audio, out)
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
