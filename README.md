# svc-unofuture

## Die Doomsday-Welt

**Doomsday Radio ist eine Sendestation aus dem Jahr 2222** — Radio, Geschichten
und Signale aus einer Zukunft, die noch verhindert werden kann. Ein unabhängiges
Online-Radio als zusammenhängende Welt: automatisierte Sendungen, Musik,
Hörspiele, Spiele und Werkzeuge. Jede Komponente ist ein eigener Sender im
Netzwerk — dieser Service ist einer davon.

```text
SOURCE MATERIAL  --->  PRODUCTION  --->  TRANSMISSION  --->  YOU
      lore            services          radio/CDN         [::]
```

`NO SIGNAL IS EVER TRULY LOST // EST. 2222`

Erzeugt das tägliche **Uno-Future-Orakel** und die sendefertige Audiofassung
für das Doomsday-Radio-Programm. Für jeden Tag werden drei Karten gezogen und
zufällig den Positionen Vergangenheit, Gegenwart und Zukunft zugeordnet. Das
Ergebnis wird als datierte JSON-Datei einschließlich Historie abgelegt.

`produce_uno_future.py` spricht daraus drei Segmente mit ElevenLabs und mischt
Intro, Dialog, Lesung, Hintergrundmusik und Outro zur sendefertigen MP3.

## Voraussetzungen

- Python 3.9 oder neuer
- `ffmpeg` im `PATH`, inklusive MP3-Unterstützung über `libmp3lame`
- ElevenLabs-API-Key in `ELEVENLABS_API_KEY`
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

## Prompt

Der redaktionelle Prompt für die drei Teile liegt in
[`UNO_FUTURE_PROMPT.md`](UNO_FUTURE_PROMPT.md). Die automatisierte Produktion
verwendet derzeit bewusst feste kurze Dialogtexte und übernimmt die
Kartenlesung direkt aus dem Python-Generator. Dadurch benötigt der Tageslauf
keinen zusätzlichen Textgenerierungsdienst.

## Audio produzieren

### Eingaben

Die komplette Tagesproduktion benötigt nur die drei dauerhaften Audioelemente:

| Datei | Verwendung |
| --- | --- |
| `audio_input/intro*.mp3` | Ein zufällig gewählter Auftakt der Sendung |
| `audio_input/uno_bg.mp3` | Hintergrundbett unter dem Hauptinhalt |
| `audio_input/outro*.mp3` | Ein zufällig gewählter Abschluss der Sendung |

Die Produktion berücksichtigt automatisch jede MP3-Datei, deren Name mit
`intro` beziehungsweise `outro` beginnt. Weitere Varianten können deshalb
einfach in `audio_input/` abgelegt werden. Mit `--seed` bleibt die Auswahl für
einen reproduzierbaren Lauf deterministisch.

Der Aufruf erzeugt genau drei ElevenLabs-Sprachsegmente unter
`build/unofuture/` und anschließend die fertige Datei:

### Ausführen

```powershell
$env:ELEVENLABS_API_KEY = "..."
python produce_uno_future.py --date 2026-09-15 --seed 2222
```

Die Ausgabe heißt `output/unofuture-<YYYY-MM-DD>.mp3`, hat 44,1 kHz und
192 kbit/s. Das Hintergrundbett läuft dezent und ausschließlich unter der
eigentlichen Kartenlesung. Mit `--reuse-existing` lassen sich bereits erzeugte
Segmente bei einem erneuten lokalen Mix ohne weitere TTS-Kosten verwenden.

### Freigegebenen Moderationstext vertonen

Die Beispielziehungen unter `output/examples/` besitzen jeweils ein
`moderation-input-<datum>.json`. Diese Dateien sind die redaktionelle
Freigabegrenze: Bei `--moderation-input` spricht ElevenLabs exakt diese drei
Texte statt der eingebauten Standardfassung.

```powershell
$datum = "2026-09-16"
python produce_uno_future.py `
	--date $datum `
	--seed 1609 `
	--moderation-input "output/examples/moderation-input-$datum.json" `
	--work-dir "build/unofuture/$datum" `
	--output-dir "output/examples/audio"
```

Für jedes Datum muss ein eigenes `--work-dir` verwendet werden. Erst bei einem
erneuten Lauf desselben Datums darf zusätzlich `--reuse-existing` gesetzt
werden. Ein frischer Lauf erzeugt genau drei ElevenLabs-Anfragen.

## GitHub Action und S3

Die Action `Produce Uno Future` läuft täglich sowie manuell. Das Repository-
Secret heißt exakt `elevenlabs` und wird im Prozess als
`ELEVENLABS_API_KEY` bereitgestellt. Jeder Lauf veröffentlicht die fertige MP3
als GitHub-Artefakt.

Für die spätere S3-Veröffentlichung werden zusätzlich die Repository-Variable
`CONTENT_S3_BUCKET` und das Secret `AWS_ROLE_ARN` gesetzt, optional mit
`AWS_REGION`. Dann landet die Datei unter
`s3://<bucket>/unofuture/unofuture-<datum>.mp3`. Erst nach einem erfolgreichen
Upload löscht die Action die drei erzeugten Sprachsegmente. Die finale lokale
Datei bleibt bis zum Ende des Laufs für das GitHub-Artefakt erhalten.

## Tests

```bash
python -m unittest -v
```

## Projektstruktur

```text
build_uno_future_of_the_day.py       Direkter Einstiegspunkt des Generators
test_build_uno_future_of_the_day.py  Tests der Generatorlogik
audio_input/                        Eingangs- und Produktionselemente
produce_uno_future.py               Ziehung, TTS und Gesamtproduktion
mix_audio.py                        FFmpeg-Orchestrierung
output/unofuture-*.mp3              Erzeugte Tagesmischung
```

Das Repository wurde aus dem früheren Monorepo herausgelöst. Migrierte Spiel-
und Ausgabedaten lagen dort unter `docs/games/UnoFuture/`, redaktionelle
Produktionsartefakte unter `redaction/programm/UnoFuture/` und der migrierte
Service-Stand unter `tools/uno_future_service/`. Änderungen an noch
duplizierten Generatorständen sollten bewusst synchronisiert oder auf einen
kanonischen Einstiegspunkt konsolidiert werden.
