from __future__ import annotations

import json
import shutil
import unittest
from datetime import date, datetime
from pathlib import Path

from build_uno_future_of_the_day import (
    build_deck,
    generate_daily_payload,
    load_card_data,
    to_2222_date,
    write_payload_and_history,
)


class UnoFutureDailyGeneratorTests(unittest.TestCase):
    def test_shared_card_data_builds_54_unique_cards_with_complete_meanings(self) -> None:
        card_data = load_card_data()
        deck = build_deck()

        self.assertEqual(len(deck), 54)
        self.assertEqual(len({card["id"] for card in deck}), 54)
        self.assertEqual(set(card_data["slots"]), {"past", "present", "future"})

        payload = generate_daily_payload(
            date(2026, 9, 15),
            datetime.fromisoformat("2026-09-15T12:00:00"),
            random_seeded(2222),
        )
        drawn_ids = [card["id"] for card in payload["drawn_cards"]]
        self.assertEqual(len(drawn_ids), len(set(drawn_ids)))
        for card in payload["drawn_cards"]:
            self.assertTrue(card["meaning"])
            self.assertEqual(set(card["position_meanings"]), {"past", "present", "future"})
            self.assertTrue(all(card["position_meanings"].values()))

    def test_broadcast_date_tracks_year_boundaries(self) -> None:
        self.assertEqual(to_2222_date(date(2026, 12, 31)), "2221-12-31")
        self.assertEqual(to_2222_date(date(2027, 1, 1)), "2222-01-01")
        self.assertEqual(to_2222_date(date(2028, 1, 1)), "2223-01-01")
        self.assertEqual(to_2222_date(date(2028, 2, 29)), "2223-02-28")

    def test_write_payload_and_history_creates_dated_files_and_accumulates_entries(self) -> None:
        tmp_dir = Path.cwd() / ".tmp" / "uno_future_service_test"
        shutil.rmtree(tmp_dir, ignore_errors=True)
        tmp_dir.mkdir(parents=True, exist_ok=True)

        try:
            first_payload = generate_daily_payload(
                date(2026, 4, 21),
                datetime.fromisoformat("2026-04-21T12:00:00"),
                random_seeded(11),
            )
            first_daily_path, first_history_path = write_payload_and_history(first_payload, tmp_dir)
            self.assertEqual(first_daily_path.name, "2221-04-21-UFDT.json")
            self.assertEqual(first_history_path.name, "2221-04-21-UFDT-history.json")

            second_payload = generate_daily_payload(
                date(2026, 4, 22),
                datetime.fromisoformat("2026-04-22T12:00:00"),
                random_seeded(22),
            )
            second_daily_path, second_history_path = write_payload_and_history(second_payload, tmp_dir)
            self.assertEqual(second_daily_path.name, "2221-04-22-UFDT.json")
            self.assertEqual(second_history_path.name, "2221-04-22-UFDT-history.json")

            history_doc = json.loads(second_history_path.read_text(encoding="utf-8"))
            self.assertIsInstance(history_doc.get("entries"), list)
            self.assertEqual(len(history_doc["entries"]), 2)
            self.assertEqual(history_doc["entries"][0]["date"], "2026-04-21")
            self.assertEqual(history_doc["entries"][1]["date"], "2026-04-22")
        finally:
            shutil.rmtree(tmp_dir, ignore_errors=True)


def random_seeded(seed: int):
    import random

    return random.Random(seed)


if __name__ == "__main__":
    unittest.main()
