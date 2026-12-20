from __future__ import annotations

import argparse
import calendar
import json
import random
from copy import deepcopy
from datetime import date, datetime
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

APOCALYPSE_YEAR_OFFSET = 195
SLOT_ORDER = ["past", "present", "future"]
CARD_DATA_PATH = Path(__file__).resolve().parent / "UnoFuture" / "uno_cards.json"

def load_card_data(path: Path = CARD_DATA_PATH) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    required_sections = {"deck", "colors", "numbers", "actions", "slots", "interactions"}
    missing_sections = required_sections - payload.keys()
    if missing_sections:
        raise ValueError(f"Uno card data is missing sections: {sorted(missing_sections)}")
    return payload


CARD_DATA = load_card_data()
COLOR_META = CARD_DATA["colors"]
NUMBER_META = {int(value): metadata for value, metadata in CARD_DATA["numbers"].items()}
ACTION_META = CARD_DATA["actions"]
SLOT_COPY = CARD_DATA["slots"]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Generate one Uno Future oracle run (random draw + random slot assignment) "
            "and write dated UFDT JSON files."
        )
    )
    parser.add_argument(
        "--date",
        dest="override_date",
        help="Optional date override in YYYY-MM-DD format (real-world date).",
    )
    parser.add_argument(
        "--timezone",
        default="Europe/Berlin",
        help="Timezone for daily cutoff and generated timestamp.",
    )
    parser.add_argument(
        "--output-dir",
        default="docs/games/UnoFuture/api",
        help="Directory where <date>-UFDT.json and <date>-UFDT-history.json are written.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Optional RNG seed for reproducible generation.",
    )
    return parser.parse_args()


def _resolve_day(override: str | None, timezone_name: str) -> date:
    if override:
        return date.fromisoformat(override)
    return datetime.now(ZoneInfo(timezone_name)).date()


def _apocalypse_year_for_real_year(real_year: int) -> int:
    return real_year + APOCALYPSE_YEAR_OFFSET


def to_2222_date(real_day: date) -> str:
    target_year = _apocalypse_year_for_real_year(real_day.year)
    days_in_target_month = calendar.monthrange(target_year, real_day.month)[1]
    safe_day = min(real_day.day, days_in_target_month)
    return date(target_year, real_day.month, safe_day).isoformat()


def build_deck() -> list[dict[str, Any]]:
    deck: list[dict[str, Any]] = []
    deck_config = CARD_DATA["deck"]

    for color in deck_config["colors"]:
        for value in deck_config["numbers"]:
            deck.append(
                {
                    "id": f"{color}-{value}",
                    "type": "number",
                    "color": color,
                    "value": value,
                }
            )

        for action in deck_config["actions"]:
            deck.append(
                {
                    "id": f"{color}-{action}",
                    "type": "action",
                    "color": color,
                    "action": action,
                }
            )

    for action in deck_config["wild_actions"]:
        deck.append({"id": action, "type": "action", "color": "wild", "action": action})

    card_ids = [card["id"] for card in deck]
    if len(card_ids) != len(set(card_ids)):
        raise ValueError("Uno card data produced duplicate card IDs.")
    return deck


def get_card_label(card: dict[str, Any]) -> str:
    if card["type"] == "number":
        return f"{COLOR_META[card['color']]['label']} {card['value']}"
    if card["color"] == "wild":
        return str(ACTION_META[card["action"]]["label"])
    return f"{COLOR_META[card['color']]['label']} {ACTION_META[card['action']]['label']}"


def get_card_center_label(card: dict[str, Any]) -> str:
    if card["type"] == "action":
        return str(ACTION_META[card["action"]]["label"])
    return get_card_label(card)


def get_card_subtitle(card: dict[str, Any]) -> str:
    if card["type"] == "number":
        return str(NUMBER_META[int(card["value"])]["meaning"])
    return str(ACTION_META[card["action"]]["meaning"])


def get_card_glyph(card: dict[str, Any]) -> str:
    if card["type"] == "number":
        return str(NUMBER_META[int(card["value"])]["label"])
    return str(ACTION_META[card["action"]]["glyph"])


def get_temporal_rank(card: dict[str, Any]) -> float:
    color_bias = float(COLOR_META[card["color"]]["bias"])
    if card["type"] == "number":
        return float(card["value"]) + color_bias
    return float(ACTION_META[card["action"]]["rank"]) + color_bias


def get_rank_band(rank: float) -> str:
    if rank >= 8.2:
        return "kritischer Hochdruck"
    if rank >= 6.4:
        return "angespannte Verdichtung"
    if rank >= 4.6:
        return "instabile Balance"
    return "niedrige Hitze mit Nachhall"


def get_color_layer(color: str) -> dict[str, str]:
    metadata = COLOR_META[color]
    return {"shadow": str(metadata["shadow"]), "lever": str(metadata["lever"])}


def get_card_depth_layer(card: dict[str, Any]) -> dict[str, str]:
    if card["type"] == "number":
        value = int(card["value"])
        if value <= 2:
            return {
                "core": "Ein frueher Kern meldet sich: Ursprung, Bindung und alte Praegung.",
                "shadow": "Was klein begann, kann heute noch unbemerkt die Richtung diktieren.",
                "lever": "Anfang sauber benennen, bevor neue Schritte geplant werden.",
            }
        if value <= 5:
            return {
                "core": "Mittelfeld-Energie: Bewegung, Reibung und laufende Neuordnung.",
                "shadow": "Zu viele parallele Reize zerstreuen Kraft und Zeit.",
                "lever": "Eine Prioritaet waehlen und den Rest nachziehen.",
            }
        if value <= 7:
            return {
                "core": "Verdichtungszone: Verantwortung, Reife und Konsequenzdruck.",
                "shadow": "Pflichtgefuehl kann in starre Selbstkontrolle kippen.",
                "lever": "Verantwortung teilen, ohne die Richtung aus der Hand zu geben.",
            }
        return {
            "core": "Spaetphase: Abschlusskraft, Bilanz und irreversible Wirkung.",
            "shadow": "Der Wunsch nach Endpunkt kann unnoetig harte Schnitte erzwingen.",
            "lever": "Abschliessen, aber Restschaeden aktiv mitdenken.",
        }

    return {
        "skip": {
            "core": "Aussetzen markiert eine Blockade, die nicht mehr ignoriert werden kann.",
            "shadow": "Stillstand wird bequem und frisst Handlungsfaehigkeit.",
            "lever": "Blockade benennen und ein kleines Gegenritual starten.",
        },
        "draw2": {
            "core": "Zieh 2 zeigt Zusatzlast: etwas kommt von aussen oben drauf.",
            "shadow": "Fremde Last wird als eigene Schuld missverstanden.",
            "lever": "Last aufteilen und klare Grenzen gegenueber Forderungen setzen.",
        },
        "reverse": {
            "core": "Richtungswechsel fordert Perspektivtausch statt sturem Vorwaerts.",
            "shadow": "Panikhafte Kehrtwende zerstoert Vertrauen.",
            "lever": "Tempo rausnehmen und Kurskorrektur begruenden.",
        },
        "wild": {
            "core": "Joker oeffnet ein freies Fenster: Entscheidung erzeugt Realitaet.",
            "shadow": "Offenheit ohne Haltung zerfasert jeden Plan.",
            "lever": "Erst Linie festlegen, dann Farbe bekennen.",
        },
        "wild4": {
            "core": "Joker +4 zeigt Machtkampf mit hohen Folgekosten.",
            "shadow": "Durchsetzen um jeden Preis hinterlaesst verbrannte Erde.",
            "lever": "Kante zeigen, aber Eskalationsgrenzen bewusst definieren.",
        },
    }[card["action"]]


def get_slot_directive(slot: str, card: dict[str, Any], rank: float) -> str:
    metadata = (
        NUMBER_META[int(card["value"])]
        if card["type"] == "number"
        else ACTION_META[card["action"]]
    )
    return str(metadata[slot])


def get_transition_insight(
    from_card: dict[str, Any],
    to_card: dict[str, Any],
    from_slot: str,
    to_slot: str,
) -> str:
    from_rank = get_temporal_rank(from_card)
    to_rank = get_temporal_rank(to_card)
    delta = to_rank - from_rank

    if delta >= 1.5:
        movement = "Der Druck nimmt deutlich zu."
    elif delta <= -1.5:
        movement = "Der Druck nimmt deutlich ab."
    else:
        movement = "Die Spannung bleibt in etwa auf gleichem Niveau."

    same_color = ""
    if from_card["color"] == to_card["color"]:
        same_color = f" Die Farbe {COLOR_META[from_card['color']]['label']} bleibt der leitende Kanal."

    type_switch = ""
    if from_card["type"] != to_card["type"]:
        type_switch = (
            " Der Modus wechselt zwischen Struktur und Ereignis, daher braucht es Anpassung im Tempo."
        )

    return f"{SLOT_COPY[from_slot]['label']} -> {SLOT_COPY[to_slot]['label']}: {movement}{same_color}{type_switch}"


def get_pattern_insight(cards: list[dict[str, Any]]) -> str:
    interaction_copy = CARD_DATA["interactions"]
    color_counts: dict[str, int] = {}
    for card in cards:
        color_counts[card["color"]] = color_counts.get(card["color"], 0) + 1

    dominant_entry = sorted(color_counts.items(), key=lambda item: item[1], reverse=True)[0]
    action_count = len([card for card in cards if card["type"] == "action"])
    number_count = len(cards) - action_count
    ranks = [get_temporal_rank(card) for card in cards]
    spread = max(ranks) - min(ranks)
    has_wild = any(card["color"] == "wild" for card in cards)
    lines: list[str] = []

    if dominant_entry[1] >= 2:
        lines.append(
            "Dominanter Farbkanal: "
            f"{COLOR_META[dominant_entry[0]]['label']} liegt mehrfach auf der Zeitlinie und verstaerkt ein Hauptmotiv."
        )
        lines.append(str(interaction_copy["same_color"]))
    else:
        lines.append("Farbbild breit gestreut: Mehrere Motive konkurrieren gleichzeitig um Prioritaet.")

    if action_count >= 2:
        lines.append(str(interaction_copy["action_majority"]))
    elif number_count == 3:
        lines.append(str(interaction_copy["all_numbers"]))
    else:
        lines.append("Gemischtes Feld: Struktur und Ausloeser greifen gleichzeitig ineinander.")

    if spread >= 3.2:
        lines.append("Grosse Spannweite zwischen den Slots: Reibung entsteht vor allem durch Tempo- und Intensitaetswechsel.")
    else:
        lines.append("Kleine Spannweite: Das Thema bleibt konstant und fordert Ausdauer statt Adrenalin.")

    if has_wild:
        lines.append("Joker-Energie im Feld: Entscheidungskraft wird wichtiger als perfekte Vorhersage.")

    symbols = [card.get("value", card.get("action")) for card in cards]
    if len(symbols) != len(set(symbols)):
        lines.append(str(interaction_copy["same_symbol"]))

    number_values = [int(card["value"]) for card in cards if card["type"] == "number"]
    if len(number_values) == 3 and number_values == sorted(number_values) and len(set(number_values)) == 3:
        lines.append(str(interaction_copy["ascending_numbers"]))
    elif len(number_values) == 3 and number_values == sorted(number_values, reverse=True) and len(set(number_values)) == 3:
        lines.append(str(interaction_copy["descending_numbers"]))

    actions = {str(card.get("action")) for card in cards if card["type"] == "action"}
    if "reverse" in actions and len(actions) >= 2:
        lines.append(str(interaction_copy["reverse_pair"]))
    if {"skip", "draw2"}.issubset(actions):
        lines.append(str(interaction_copy["skip_draw2"]))
    if "wild4" in actions:
        lines.append(str(interaction_copy["wild4_any"]))
    if cards[1]["color"] == "wild":
        lines.append(str(interaction_copy["wild_present"]))
    if cards[2]["color"] == "wild":
        lines.append(str(interaction_copy["wild_future"]))

    return " ".join(lines)


def get_combined_omen(cards: list[dict[str, Any]]) -> str:
    past_card, present_card, future_card = cards
    colors = " / ".join(COLOR_META[card["color"]]["label"] for card in cards)
    weight = sum(get_temporal_rank(card) for card in cards) / len(cards)
    past_rank = get_temporal_rank(past_card)
    present_rank = get_temporal_rank(present_card)
    future_rank = get_temporal_rank(future_card)
    delta = future_rank - present_rank

    if delta > 1:
        trend = "vorwaerts in eine schaerfere Phase"
    elif delta < -1:
        trend = "in eine kontrollierbarere Phase"
    else:
        trend = "in eine Phase mit aehnlichem Druckniveau"

    if weight >= 7.4:
        return (
            "Die Zeitlinie steht unter hohem Druck. "
            f"{colors} wirken wie ein Signal fuer harte Entscheidungen. Der Verlauf zieht {trend}. "
            f"Vergangenheit ({get_rank_band(past_rank)}), Gegenwart ({get_rank_band(present_rank)}) "
            f"und Zukunft ({get_rank_band(future_rank)}) bilden eine Kette, die schnelle, klare Prioritaeten fordert."
        )
    if weight >= 5.1:
        return (
            "Die Karten halten eine gespannte Mitte. "
            f"{colors} lassen Spielraum, aber keine Bequemlichkeit. Der Verlauf zieht {trend}; "
            "entscheidend ist, ob du Reaktion oder Richtung priorisierst."
        )
    return (
        "Die Linie zieht aus alten Resten Kraft. "
        f"{colors} zeigen eher Nachwirkung als Schock. Der Verlauf zieht {trend}, "
        "deshalb zaehlt saubere Stabilisierung mehr als dramatische Wende."
    )


def serialize_card(card: dict[str, Any]) -> dict[str, Any]:
    symbol_meta = (
        NUMBER_META[int(card["value"])]
        if card["type"] == "number"
        else ACTION_META[card["action"]]
    )
    payload = {
        "id": card["id"],
        "type": card["type"],
        "color": card["color"],
        "color_label": COLOR_META[card["color"]]["label"],
        "label": get_card_label(card),
        "center_label": get_card_center_label(card),
        "glyph": get_card_glyph(card),
        "subtitle": get_card_subtitle(card),
        "meaning": f"{COLOR_META[card['color']]['meaning']} {symbol_meta['meaning']}",
        "position_meanings": {
            slot: str(symbol_meta[slot])
            for slot in SLOT_ORDER
        },
        "temporal_rank": round(get_temporal_rank(card), 3),
    }
    if card["type"] == "number":
        payload["value"] = int(card["value"])
    else:
        payload["action"] = card["action"]
    return payload


def build_reading_sections(assignments: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    ordered_cards = [assignments[slot] for slot in SLOT_ORDER]
    sections: list[dict[str, Any]] = []

    for slot in SLOT_ORDER:
        card = assignments[slot]
        rank = get_temporal_rank(card)
        temporal_text = (
            NUMBER_META[int(card["value"])]["meaning"]
            if card["type"] == "number"
            else ACTION_META[card["action"]]["meaning"]
        )
        color_layer = get_color_layer(card["color"])
        depth_layer = get_card_depth_layer(card)
        paragraphs = [
            SLOT_COPY[slot]["intro"],
            f"{COLOR_META[card['color']]['meaning']} {temporal_text} Das klingt {COLOR_META[card['color']]['omen']}.",
            (
                f"Tiefenlesung: {depth_layer['core']} "
                f"Schatten: {depth_layer['shadow']} "
                f"Hebel: {depth_layer['lever']}"
            ),
            (
                f"Signalstufe: {get_rank_band(rank)}. "
                f"Farbwarnung: {color_layer['shadow']} "
                f"Gegenmittel: {color_layer['lever']}"
            ),
            get_slot_directive(slot, card, rank),
        ]
        sections.append(
            {
                "slot": slot,
                "title": f"{SLOT_COPY[slot]['label']} - {get_card_label(card)}",
                "paragraphs": paragraphs,
            }
        )

    transition_past_to_present = get_transition_insight(
        assignments["past"], assignments["present"], "past", "present"
    )
    transition_present_to_future = get_transition_insight(
        assignments["present"], assignments["future"], "present", "future"
    )
    pattern_insight = get_pattern_insight(ordered_cards)

    sections.append(
        {
            "slot": "summary",
            "title": "Gesamtschau",
            "paragraphs": [
                get_combined_omen(ordered_cards),
                transition_past_to_present,
                transition_present_to_future,
                pattern_insight,
                (
                    "Uno Future meldet damit keinen Trost, sondern eine Richtung. "
                    "Der Rest liegt wie immer bei denen, die trotzdem weitermachen."
                ),
            ],
        }
    )

    return sections


def build_reading_text(sections: list[dict[str, Any]]) -> str:
    chunks: list[str] = []
    for section in sections:
        lines = [str(section["title"])]
        lines.extend(str(paragraph) for paragraph in section["paragraphs"])
        chunks.append("\n".join(lines))
    return "\n\n".join(chunks)


def generate_daily_payload(
    day: date,
    generated_at: datetime,
    rng: random.Random,
) -> dict[str, Any]:
    deck = build_deck()
    drawn_cards = rng.sample(deck, 3)
    assigned_cards = [deepcopy(card) for card in drawn_cards]
    rng.shuffle(assigned_cards)
    assignments = {slot: assigned_cards[index] for index, slot in enumerate(SLOT_ORDER)}

    reading_sections = build_reading_sections(assignments)
    reading_text = build_reading_text(reading_sections)
    date_2222 = to_2222_date(day)

    return {
        "service": {"name": "Uno Future Tagesdeutung", "version": "1.0"},
        "date": day.isoformat(),
        "date_2222": date_2222,
        "calendar_year": date_2222[:4],
        "source_bot": "Uno Future",
        "generator_version": "1.0",
        "generated_at": generated_at.isoformat(timespec="seconds"),
        "drawn_cards": [serialize_card(card) for card in drawn_cards],
        "assignments": {
            slot: {"slot_label": SLOT_COPY[slot]["label"], "card": serialize_card(assignments[slot])}
            for slot in SLOT_ORDER
        },
        "reading_sections": reading_sections,
        "reading_text": reading_text,
    }


def _default_history_document(calendar_year: str) -> dict[str, Any]:
    return {
        "service": {"name": "Uno Future Tagesdeutung Verlauf", "version": "1.0"},
        "calendar_year": int(calendar_year),
        "updated_at": "",
        "entries": [],
    }


def _find_latest_history_file(output_dir: Path) -> Path | None:
    candidates = sorted(output_dir.glob("*-UFDT-history.json"))
    if not candidates:
        return None
    return candidates[-1]


def _load_history_document(path: Path | None, calendar_year: str) -> dict[str, Any]:
    document = _default_history_document(calendar_year)
    if path is None or not path.exists():
        return document

    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return document

    if not isinstance(payload, dict):
        return document

    if isinstance(payload.get("service"), dict):
        document["service"] = payload["service"]
    raw_year = payload.get("calendar_year")
    if isinstance(raw_year, int):
        document["calendar_year"] = raw_year
    elif isinstance(raw_year, str) and raw_year.isdigit():
        document["calendar_year"] = int(raw_year)
    if isinstance(payload.get("updated_at"), str):
        document["updated_at"] = payload["updated_at"]
    if isinstance(payload.get("entries"), list):
        document["entries"] = [entry for entry in payload["entries"] if isinstance(entry, dict)]
    return document


def _build_history_entry(payload: dict[str, Any]) -> dict[str, Any]:
    return {
        "date": payload["date"],
        "date_2222": payload["date_2222"],
        "calendar_year": payload["calendar_year"],
        "source_bot": payload["source_bot"],
        "generator_version": payload["generator_version"],
        "generated_at": payload["generated_at"],
        "drawn_cards": payload["drawn_cards"],
        "assignments": payload["assignments"],
        "reading_sections": payload["reading_sections"],
        "reading_text": payload["reading_text"],
    }


def _upsert_history_entry(document: dict[str, Any], entry: dict[str, Any]) -> None:
    raw_entries = document.get("entries")
    entries: list[dict[str, Any]]
    if isinstance(raw_entries, list):
        entries = [item for item in raw_entries if isinstance(item, dict)]
    else:
        entries = []

    replaced = False
    for index, existing in enumerate(entries):
        if existing.get("date") == entry.get("date"):
            entries[index] = entry
            replaced = True
            break

    if not replaced:
        entries.append(entry)

    entries.sort(key=lambda item: str(item.get("date", "")))
    document["entries"] = entries
    document["updated_at"] = str(entry.get("generated_at", ""))
    raw_year = entry.get("calendar_year")
    if isinstance(raw_year, str) and raw_year.isdigit():
        document["calendar_year"] = int(raw_year)
    elif isinstance(raw_year, int):
        document["calendar_year"] = raw_year


def write_payload_and_history(payload: dict[str, Any], output_dir: Path) -> tuple[Path, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    date_2222 = str(payload["date_2222"])

    daily_path = output_dir / f"{date_2222}-UFDT.json"
    daily_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    latest_history_file = _find_latest_history_file(output_dir)
    history_document = _load_history_document(latest_history_file, str(payload["calendar_year"]))
    _upsert_history_entry(history_document, _build_history_entry(payload))

    history_path = output_dir / f"{date_2222}-UFDT-history.json"
    history_path.write_text(
        json.dumps(history_document, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    return daily_path, history_path


def main() -> None:
    args = parse_args()
    day = _resolve_day(args.override_date, args.timezone)
    now = datetime.now(ZoneInfo(args.timezone))
    rng: random.Random
    if args.seed is None:
        rng = random.SystemRandom()
    else:
        rng = random.Random(args.seed)

    payload = generate_daily_payload(day, now, rng)
    output_dir = Path(args.output_dir)
    daily_path, history_path = write_payload_and_history(payload, output_dir)

    print(f"Created Uno Future daily oracle: {daily_path}")
    print(f"Created Uno Future history snapshot: {history_path}")


if __name__ == "__main__":
    main()
