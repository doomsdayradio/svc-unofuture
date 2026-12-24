from __future__ import annotations

import argparse
import json
import os
import random
import urllib.error
import urllib.request
from datetime import date, datetime
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

from build_uno_future_of_the_day import generate_daily_payload, write_payload_and_history
from mix_audio import make_uno_future

DEFAULT_CALLER_VOICE_ID = "EXAVITQu4vr4xnSDxMaL"
DEFAULT_HOST_VOICE_ID = "pNInz6obpgDQGcFmaJgB"
ELEVEN_MODEL_ID = "eleven_v4"
MONTHS = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August",
          "September", "Oktober", "November", "Dezember"]


def spoken_date(iso: str) -> str:
    year, month, day = (int(part) for part in iso.split("-"))
    return f"{day}. {MONTHS[month - 1]} {year}"

SEGMENT_FILENAMES = {
    "caller": "anrufen-meldet-sich-und-will-eine-unofuture-lesung.mp3",
    "answer": "lustige-sehr-komische-antwort-die-ein-ja-ist.mp3",
    "reading": "uno-future-des-tages.mp3",
}
MODERATION_FIELDS = {
    "caller": "anrufen-meldet-sich-und-will-eine-unofuture-lesung",
    "answer": "lustige-sehr-komische-antwort-die-ein-ja-ist",
    "reading": "uno-future-des-tages",
}


def select_jingle(audio_input_dir: Path, kind: str, rng: random.Random) -> Path:
    candidates = sorted(path for path in audio_input_dir.glob(f"{kind}*.mp3") if path.is_file())
    if not candidates:
        raise FileNotFoundError(f"No {kind} MP3 files found in {audio_input_dir}")
    return rng.choice(candidates)


def build_spoken_segments(payload: dict[str, Any]) -> dict[str, str]:
    assignments = payload["assignments"]
    sections = {section["slot"]: section for section in payload["reading_sections"]}
    caller = (
        "[nervously]Hallo Doomsday Radio. Hier ist Robin aus dem Bunker neben der alten "
        "Autobahnausfahrt. Die Kaffeemaschine macht seit heute [dryly]prophetische Geräusche. "
        "[hesitantly]Könnt ihr mir bitte eine Uno-Future-Lesung legen?"
    )
    answer = (
        "[slowly] [mysteriously] Ja. [softly] Das Orakel hat kurz den Hörer aufgelegt, sich dann aber "
        "von selbst zurückgerufen. [whispering] Das gilt nach Paragraph plus vier eindeutig als "
        "Zustimmung. [pause] Wir legen die Karten."
    )

    reading_parts = [
        f"[mysteriously] [slowly] Uno Future für den {spoken_date(payload['date'])}. "
        "Robin, diese drei Karten gelten heute dir.",
    ]
    for slot in ("past", "present", "future"):
        section = sections[slot]
        card_label = assignments[slot]["card"]["label"]
        reading_parts.append(
            f"[pause] [slowly] {assignments[slot]['slot_label']}: {card_label}. "
            f"[softly] {section['paragraphs'][1]} [whispering] {section['paragraphs'][4]}"
        )
    reading_parts.append("[pause] [reverently] Gesamtschau. " + " ".join(sections["summary"]["paragraphs"]))
    reading_parts.append(
        "[pause] [softly] Robin, das war deine Uno-Future-Lesung. Sie ist ein Spiel mit Möglichkeiten, "
        "kein Ersatz für eigene Entscheidungen."
    )
    return {"caller": caller, "answer": answer, "reading": " ".join(reading_parts)}


def load_moderation_input(path: Path) -> dict[str, str]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("Moderation input must be a JSON object")

    segments: dict[str, str] = {}
    for segment, field in MODERATION_FIELDS.items():
        value = payload.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Moderation input is missing non-empty field: {field}")
        segments[segment] = value.strip()
    return segments


def synthesize_speech(text: str, output: Path, voice_id: str, api_key: str) -> Path:
    output.parent.mkdir(parents=True, exist_ok=True)
    request_body = json.dumps(
        {
            "text": text,
            "model_id": ELEVEN_MODEL_ID,
        }
    ).encode("utf-8")
    request = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}?output_format=mp3_44100_128",
        data=request_body,
        headers={"Content-Type": "application/json", "xi-api-key": api_key},
        method="POST",
    )
    temporary_output = output.with_suffix(output.suffix + ".part")
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            temporary_output.write_bytes(response.read())
    except urllib.error.HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"ElevenLabs returned HTTP {error.code}: {details}") from error
    temporary_output.replace(output)
    return output


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Produce the daily Uno Future radio MP3.")
    parser.add_argument("--date", dest="date_override", help="Real date in YYYY-MM-DD format.")
    parser.add_argument("--timezone", default="Europe/Berlin")
    parser.add_argument("--seed", type=int)
    parser.add_argument("--work-dir", type=Path, default=Path("build/unofuture"))
    parser.add_argument("--output-dir", type=Path, default=Path("output"))
    parser.add_argument("--audio-input-dir", type=Path, default=Path("audio_input"))
    parser.add_argument("--caller-voice-id", default=DEFAULT_CALLER_VOICE_ID)
    parser.add_argument("--host-voice-id", default=DEFAULT_HOST_VOICE_ID)
    parser.add_argument("--moderation-input", type=Path)
    parser.add_argument("--reuse-existing", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    timezone = ZoneInfo(args.timezone)
    day = date.fromisoformat(args.date_override) if args.date_override else datetime.now(timezone).date()
    rng = random.Random(args.seed) if args.seed is not None else random.SystemRandom()
    payload = generate_daily_payload(day, datetime.now(timezone), rng)
    write_payload_and_history(payload, args.work_dir)
    segments = (
        load_moderation_input(args.moderation_input)
        if args.moderation_input
        else build_spoken_segments(payload)
    )

    api_key = os.environ.get("ELEVENLABS_API_KEY")
    if not api_key:
        raise RuntimeError("ELEVENLABS_API_KEY is required")

    audio_paths: dict[str, Path] = {}
    for segment, text in segments.items():
        path = args.work_dir / SEGMENT_FILENAMES[segment]
        audio_paths[segment] = path
        if args.reuse_existing and path.exists():
            continue
        voice_id = args.caller_voice_id if segment == "caller" else args.host_voice_id
        synthesize_speech(text, path, voice_id, api_key)
        print(f"Created segment: {path}")

    output = args.output_dir / f"unofuture-{day.isoformat()}.mp3"
    intro = select_jingle(args.audio_input_dir, "intro", rng)
    outro = select_jingle(args.audio_input_dir, "outro", rng)
    print(f"Selected intro: {intro}")
    print(f"Selected outro: {outro}")
    make_uno_future(
        caller=audio_paths["caller"],
        answer=audio_paths["answer"],
        reading=audio_paths["reading"],
        output=output,
        intro=intro,
        background=args.audio_input_dir / "uno_bg.mp3",
        outro=outro,
    )
    print(f"Created Uno Future broadcast: {output}")


if __name__ == "__main__":
    main()