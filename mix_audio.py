#!/usr/bin/env python3
from __future__ import annotations

import argparse
import subprocess
from datetime import date
from pathlib import Path


def make_uno_future(
    caller: Path,
    answer: Path,
    reading: Path,
    output: Path,
    intro: Path = Path("audio_input/intro.mp3"),
    background: Path = Path("audio_input/uno_bg.mp3"),
    outro: Path = Path("audio_input/outro.mp3"),
) -> Path:
    output.parent.mkdir(parents=True, exist_ok=True)
    command = [
        "ffmpeg",
        "-hide_banner",
        "-y",
        "-i",
        str(intro),
        "-i",
        str(caller),
        "-i",
        str(answer),
        "-i",
        str(reading),
        "-stream_loop",
        "-1",
        "-i",
        str(background),
        "-i",
        str(outro),
        "-filter_complex",
        (
            "[0:a]asetpts=PTS-STARTPTS[intro];"
            "[1:a]asetpts=PTS-STARTPTS[caller];"
            "[2:a]asetpts=PTS-STARTPTS[answer];"
            "[3:a]asetpts=PTS-STARTPTS[reading];"
            "[4:a]volume=0.12,asetpts=PTS-STARTPTS[bgquiet];"
            "[reading][bgquiet]amix=inputs=2:duration=first:dropout_transition=0[readingmix];"
            "[5:a]asetpts=PTS-STARTPTS[outro];"
            "[intro][caller]acrossfade=d=0.4:c1=tri:c2=tri[x1];"
            "[x1][answer]acrossfade=d=0.25:c1=tri:c2=tri[x2];"
            "[x2][readingmix]acrossfade=d=0.4:c1=tri:c2=tri[x3];"
            "[x3][outro]acrossfade=d=0.8:c1=tri:c2=tri[final]"
        ),
        "-map",
        "[final]",
        "-ar",
        "44100",
        "-c:a",
        "libmp3lame",
        "-b:a",
        "192k",
        str(output),
    ]
    subprocess.run(command, check=True)
    return output


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Mix the daily Uno Future radio feature.")
    parser.add_argument("--caller", type=Path, required=True)
    parser.add_argument("--answer", type=Path, required=True)
    parser.add_argument("--reading", type=Path, required=True)
    parser.add_argument("--date", default=date.today().isoformat())
    parser.add_argument("--output-dir", type=Path, default=Path("output"))
    parser.add_argument("--intro", type=Path, default=Path("audio_input/intro.mp3"))
    parser.add_argument("--background", type=Path, default=Path("audio_input/uno_bg.mp3"))
    parser.add_argument("--outro", type=Path, default=Path("audio_input/outro.mp3"))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    output = args.output_dir / f"unofuture-{args.date}.mp3"
    make_uno_future(
        caller=args.caller,
        answer=args.answer,
        reading=args.reading,
        output=output,
        intro=args.intro,
        background=args.background,
        outro=args.outro,
    )
    print(f"Created: {output}")


if __name__ == "__main__":
    main()
