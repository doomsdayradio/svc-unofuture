from __future__ import annotations

import unittest
from datetime import date, datetime
from pathlib import Path
from tempfile import TemporaryDirectory

from build_uno_future_of_the_day import generate_daily_payload
from produce_uno_future import SEGMENT_FILENAMES, build_spoken_segments, load_moderation_input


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


if __name__ == "__main__":
    unittest.main()