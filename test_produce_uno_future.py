from __future__ import annotations

import json
import unittest
from datetime import date, datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock, patch

from build_uno_future_of_the_day import generate_daily_payload
from produce_uno_future import (
    SEGMENT_FILENAMES,
    build_spoken_segments,
    load_moderation_input,
    select_jingle,
    synthesize_speech,
)


class UnoFutureProductionTests(unittest.TestCase):
    def test_spoken_segments_cover_dialogue_and_complete_draw(self) -> None:
        import random

        payload = generate_daily_payload(
            date(2026, 9, 15),
            datetime.fromisoformat("2026-09-15T12:00:00"),
            random.Random(2222),
        )
        segments = build_spoken_segments(payload)

        self.assertEqual(set(segments), {"caller", "answer", "reading"})
        self.assertIn("Uno-Future-Lesung", segments["caller"])
        self.assertTrue(segments["answer"].startswith("Ja."))
        for assignment in payload["assignments"].values():
            self.assertIn(assignment["card"]["label"], segments["reading"])
        self.assertIn("Gesamtschau", segments["reading"])

    def test_segment_filenames_match_programme_contract(self) -> None:
        self.assertEqual(
            set(SEGMENT_FILENAMES.values()),
            {
                "anrufen-meldet-sich-und-will-eine-unofuture-lesung.mp3",
                "lustige-sehr-komische-antwort-die-ein-ja-ist.mp3",
                "uno-future-des-tages.mp3",
            },
        )

    def test_load_moderation_input_maps_approved_fields_to_segments(self) -> None:
        with TemporaryDirectory() as temporary_directory:
            path = Path(temporary_directory) / "moderation.json"
            path.write_text(
                """{
  "anrufen-meldet-sich-und-will-eine-unofuture-lesung": "Anruftext",
  "lustige-sehr-komische-antwort-die-ein-ja-ist": "Ja-Text",
  "uno-future-des-tages": "Lesungstext"
}\n""",
                encoding="utf-8",
            )

            self.assertEqual(
                load_moderation_input(path),
                {"caller": "Anruftext", "answer": "Ja-Text", "reading": "Lesungstext"},
            )

    def test_select_jingle_uses_all_matching_mp3_files(self) -> None:
        import random

        with TemporaryDirectory() as temporary_directory:
            audio_input_dir = Path(temporary_directory)
            for filename in ("intro1.mp3", "intro2.mp3", "intro-special.mp3", "outro1.mp3"):
                (audio_input_dir / filename).touch()

            selections = {
                select_jingle(audio_input_dir, "intro", random.Random(seed)).name
                for seed in range(20)
            }

            self.assertEqual(selections, {"intro1.mp3", "intro2.mp3", "intro-special.mp3"})

    def test_select_jingle_requires_a_matching_file(self) -> None:
        import random

        with TemporaryDirectory() as temporary_directory:
            with self.assertRaisesRegex(FileNotFoundError, "No outro MP3 files"):
                select_jingle(Path(temporary_directory), "outro", random.Random(1))

    def test_synthesize_speech_sends_v3_request_and_preserves_audio_tags(self) -> None:
        with TemporaryDirectory() as temporary_directory:
            output = Path(temporary_directory) / "segment.mp3"
            response = MagicMock()
            response.read.return_value = b"audio"
            urlopen_result = MagicMock()
            urlopen_result.__enter__.return_value = response

            with patch("produce_uno_future.urllib.request.urlopen", return_value=urlopen_result) as urlopen:
                synthesize_speech("[inhales deeply] Die Karten liegen bereit.", output, "voice-id", "api-key")

            request = urlopen.call_args.args[0]
            request_body = json.loads(request.data.decode("utf-8"))
            self.assertEqual(request_body["model_id"], "eleven_v3")
            self.assertEqual(request_body["language_code"], "de")
            self.assertEqual(request_body["text"], "[inhales deeply] Die Karten liegen bereit.")
            self.assertEqual(request_body["voice_settings"], {"stability": 0.45, "similarity_boost": 0.72})
            self.assertEqual(output.read_bytes(), b"audio")


if __name__ == "__main__":
    unittest.main()