from __future__ import annotations

import json
import unittest

from build_moderation_prompts import PROMPT_PLACEHOLDER, render_prompt


class ModerationPromptTests(unittest.TestCase):
    def test_render_prompt_embeds_complete_result_as_json(self) -> None:
        payload = {
            "date": "2026-09-16",
            "assignments": {"past": {}, "present": {}, "future": {}},
            "reading_text": "Vollständige Deutung",
        }

        rendered = render_prompt(f"Prompt\n\n{PROMPT_PLACEHOLDER}\n", payload)

        self.assertNotIn(PROMPT_PLACEHOLDER, rendered)
        self.assertIn("```json", rendered)
        embedded_json = rendered.split("```json\n", 1)[1].split("\n```", 1)[0]
        self.assertEqual(json.loads(embedded_json), payload)

    def test_render_prompt_requires_exactly_one_placeholder(self) -> None:
        with self.assertRaises(ValueError):
            render_prompt("Prompt ohne Platzhalter", {})


if __name__ == "__main__":
    unittest.main()