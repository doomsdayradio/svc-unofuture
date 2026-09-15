# svc-unofuture

Erzeugt die sendefertige Audiofassung für **Uno Future**. Das Skript mischt
Intro, Sprachinhalt, Hintergrundmusik und Outro zu einer MP3-Datei für das
Doomsday-Radio-Programm.

## Voraussetzungen

- Python 3
- `ffmpeg` im `PATH`, inklusive MP3-Unterstützung über `libmp3lame`

Die Installation lässt sich mit `ffmpeg -version` prüfen.

## Eingaben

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

## Ausführen

```bash
python mix_audio.py
```

Die Ausgabe wird als `<YYYYMMDD>_uno_future.mp3` im Repository-Root erzeugt.
Das Ergebnis hat 44,1 kHz und 192 kbit/s. Intro, Hauptteil und Outro werden
mit Crossfades verbunden; das Hintergrundbett läuft mit reduzierter Lautstärke
unter der Sprachspur.

Ein vorhandener Output desselben Tages wird von FFmpeg überschrieben. Die
Quelldateien in `audio_input/` bleiben unverändert.

## Projektstruktur

```text
audio_input/       Eingangs- und Produktionselemente
mix_audio.py       FFmpeg-Orchestrierung
*_uno_future.mp3   Erzeugte Tagesmischung
```