# svc-unofuture

Erzeugt das tägliche **Uno-Future-Orakel** und die sendefertige Audiofassung
für das Doomsday-Radio-Programm. Für jeden Tag werden drei Karten gezogen und
zufällig den Positionen Vergangenheit, Gegenwart und Zukunft zugeordnet. Das
Ergebnis wird als datierte JSON-Datei einschließlich Historie abgelegt.

Anschließend kann `mix_audio.py` Intro, Sprachinhalt, Hintergrundmusik und
Outro zu einer MP3-Datei mischen.

## Voraussetzungen

- Python 3.9 oder neuer
- `ffmpeg` im `PATH`, inklusive MP3-Unterstützung über `libmp3lame`
- keine externen Python-Pakete

Die Installation lässt sich mit `ffmpeg -version` prüfen.

## Tagesziehung erzeugen

```bash
python build_uno_future_of_the_day.py
```

Standardmäßig werden die Dateien unter `docs/games/UnoFuture/api/` erzeugt.
Für reproduzierbare oder abweichende Läufe stehen Parameter bereit:

```bash
python build_uno_future_of_the_day.py \
	--date 2026-09-15 \
	--seed 2222 \
	--output-dir build/uno-future
```

Ohne `--date` verwendet der Generator den aktuellen Tag in `Europe/Berlin`.
`--timezone` kann diese Zeitzone ändern.

## Audio produzieren

### Eingaben

`mix_audio.py` erwartet diese Dateien relativ zum Repository-Root:

| Datei | Verwendung |
| --- | --- |
| `audio_input/intro.mp3` | Auftakt der Sendung |
| `audio_input/content_example.mp3` | Gesprochener Hauptinhalt |
| `audio_input/uno_bg.mp3` | Hintergrundbett unter dem Hauptinhalt |
| `audio_input/outro.mp3` | Abschluss der Sendung |

Für eine neue Folge wird `content_example.mp3` durch die aktuelle Sprachspur
ersetzt. Die übrigen Dateien können als wiederverwendbare Produktionselemente
gepflegt werden.

### Ausführen

```bash
python mix_audio.py
```

Die Ausgabe wird als `<YYYYMMDD>_uno_future.mp3` im Repository-Root erzeugt.
Das Ergebnis hat 44,1 kHz und 192 kbit/s. Intro, Hauptteil und Outro werden
mit Crossfades verbunden; das Hintergrundbett läuft mit reduzierter Lautstärke
unter der Sprachspur.

Ein vorhandener Output desselben Tages wird von FFmpeg überschrieben. Die
Quelldateien in `audio_input/` bleiben unverändert.

## Tests

```bash
python -m unittest -v
```

## Projektstruktur

```text
build_uno_future_of_the_day.py       Direkter Einstiegspunkt des Generators
test_build_uno_future_of_the_day.py  Tests der Generatorlogik
audio_input/                        Eingangs- und Produktionselemente
mix_audio.py                        FFmpeg-Orchestrierung
*_uno_future.mp3                    Erzeugte Tagesmischung
```

Das Repository wurde aus dem früheren Monorepo herausgelöst. Migrierte Spiel-
und Ausgabedaten lagen dort unter `docs/games/UnoFuture/`, redaktionelle
Produktionsartefakte unter `redaction/programm/UnoFuture/` und der migrierte
Service-Stand unter `tools/uno_future_service/`. Änderungen an noch
duplizierten Generatorständen sollten bewusst synchronisiert oder auf einen
kanonischen Einstiegspunkt konsolidiert werden.
