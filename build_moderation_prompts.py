from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

PROMPT_PLACEHOLDER = "{{UNO_FUTURE_RESULT_JSON}}"


def load_daily_result(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"Daily result must be a JSON object: {path}")
    if not isinstance(payload.get("date"), str) or not isinstance(payload.get("assignments"), dict):
        raise ValueError(f"Daily result is missing date or assignments: {path}")
    return payload


def render_prompt(template: str, payload: dict[str, Any]) -> str:
    if template.count(PROMPT_PLACEHOLDER) != 1:
        raise ValueError(f"Prompt template must contain {PROMPT_PLACEHOLDER} exactly once")
    result_json = json.dumps(payload, ensure_ascii=False, indent=2)
    return template.replace(PROMPT_PLACEHOLDER, f"```json\n{result_json}\n```")


def build_prompts(input_dir: Path, template_path: Path, output_dir: Path) -> list[Path]:
    template = template_path.read_text(encoding="utf-8")
    result_paths = sorted(
        path for path in input_dir.glob("*-UFDT.json") if not path.name.endswith("-history.json")
    )
    if not result_paths:
        raise ValueError(f"No daily Uno Future results found in {input_dir}")

    output_dir.mkdir(parents=True, exist_ok=True)
    written_paths: list[Path] = []
    for result_path in result_paths:
        payload = load_daily_result(result_path)
        output_path = output_dir / f"uno-future-prompt-{payload['date']}.md"
        output_path.write_text(render_prompt(template, payload), encoding="utf-8")
        written_paths.append(output_path)
    return written_paths


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Embed Uno Future results into AI prompts.")
    parser.add_argument("--input-dir", type=Path, default=Path("output/examples"))
    parser.add_argument("--template", type=Path, default=Path("UNO_FUTURE_PROMPT.md"))
    parser.add_argument("--output-dir", type=Path, default=Path("output/examples/prompts"))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    for path in build_prompts(args.input_dir, args.template, args.output_dir):
        print(f"Created prompt: {path}")


if __name__ == "__main__":
    main()