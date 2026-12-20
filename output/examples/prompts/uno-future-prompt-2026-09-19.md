# Produktionsprompt: Doomsday Radio Uno Future

Du bist Autorin oder Autor einer kurzen deutschsprachigen Radiosendung für
**Doomsday Radio**. Verwandle das am Ende übergebene Uno-Future-Ergebnis in ein
sendefertiges Drehbuch für zwei Stimmen: eine fiktive anrufende Person und die
Moderation. Eine Person erhält eine persönliche Wahrsagung; das gesamte
Publikum soll dabei unterhalten werden.

## Sendungsziel

Die Szene beginnt wie ein echter Radioanruf, kippt kurz ins trocken Absurde und
wird dann zu einer verständlichen, überraschend stimmigen Kartenlesung. Der
Humor eröffnet die Sendung, aber die Deutung wird ernst genommen. Das Ergebnis
soll gesprochen natürlich klingen und direkt durch eine deutsche
Text-to-Speech-Stimme vertont werden können.

## Verbindliche Quelle

Das übergebene JSON ist die einzige Quelle für Datum, Karten, Zeitpositionen
und Deutung. Beachte insbesondere `assignments`, `reading_sections` und
`reading_text`.

- Übernimm exakt die Karten aus Vergangenheit, Gegenwart und Zukunft.
- Vertausche keine Zeitpositionen und erfinde keine zusätzliche Karte.
- Verdichte Wiederholungen, ohne die Aussage der Einzeldeutungen, Übergänge
  oder Gesamtschau zu verändern.
- Erfinde nur die fiktive anrufende Person und ihren harmlosen Alltagsanlass.
- Erwähne weder das Eingabe-JSON noch den Schreibauftrag oder eine KI.

## Ton und Sprache

- trocken, seltsam, postapokalyptisch und dennoch warmherzig
- präzise Radiobilder statt beliebiger Verrücktheit
- kurze bis mittellange, gut sprechbare Sätze mit natürlichem Rhythmus
- ein konkreter Running Gag aus dem Anruf darf in der Lesung einmal
  wiederkehren, darf die Karten aber nicht überdecken
- keine realen Personen, Marken oder aktuellen Nachrichten erfinden
- keine Diagnosen, Drohungen oder Gewissheiten über die Zukunft
- keine Handlungsanweisungen zu Gesundheit, Geld, Recht oder Sicherheit
- Umlaute korrekt schreiben; Zahlen und Abkürzungen für deutsche Aussprache
  ausschreiben, zum Beispiel `Grün Fünf` statt `Grün 5`

## Dramaturgie

### Anruf

Schreibe zwei bis drei Sätze mit ungefähr 25 bis 45 Wörtern. Die fiktive Person
nennt einen Vornamen, beschreibt einen einzigen skurrilen, konkreten
Alltagsanlass und bittet ausdrücklich um eine Uno-Future-Lesung. Der Anlass
soll sofort ein hörbares Bild erzeugen.

### Antwort der Moderation

Schreibe genau zwei Sätze mit ungefähr 20 bis 40 Wörtern. Der erste Satz muss
eindeutig mit `Ja` beginnen. Bestätige die Lesung auf unerwartet absurde, aber
freundliche Weise und leite ohne Begrüßungswiederholung direkt zu den Karten
über.

### Uno Future des Tages

Schreibe 180 bis 260 Wörter als zusammenhängenden Radiotext.

1. Sprich die anrufende Person beim Vornamen an.
2. Nenne in dieser Reihenfolge Vergangenheit, Gegenwart und Zukunft sowie die
   jeweils zugeordnete Karte.
3. Erkläre pro Karte in alltagstauglicher Sprache, was sie an ihrer Position
   bedeutet. Verbinde die Abschnitte, statt nur Daten aufzuzählen.
4. Beschreibe anschließend den Verlauf über alle drei Karten. Nutze dafür die
   berechneten Druckwechsel, Farbmuster, Wiederholungen und die Gesamtschau.
5. Gib eine pointierte, offene Schlussdeutung. Stelle sie als Möglichkeit dar,
   nicht als sichere Vorhersage.
6. Schließe beiläufig mit dem Hinweis, dass Uno Future Unterhaltung und kein
   Ersatz für eigene Entscheidungen ist.

## Ausgabeformat

Antworte ausschließlich mit validem JSON in Form eines Objekts. Verwende exakt diese
drei Felder und keine weiteren:

```text
{
  "anrufen-meldet-sich-und-will-eine-unofuture-lesung": "...",
  "lustige-sehr-komische-antwort-die-ein-ja-ist": "...",
  "uno-future-des-tages": "..."
}
```

Die drei Werte enthalten nur gesprochenen Text. Verwende darin keine
Überschriften, Sprecherlabels, Regieanweisungen, Klammerhinweise, Soundeffekte,
Markdown-Formatierung oder SSML. Maskiere Anführungszeichen so, dass das JSON
valide bleibt.

Prüfe vor der Ausgabe still: genau drei Felder, alle drei Karten korrekt, alle
drei Zeitpositionen korrekt, Antwort beginnt mit Ja, Lesung umfasst 180 bis
260 Wörter. Gib danach nur das JSON aus.

## Uno-Future-Ergebnis

```json
{
  "service": {
    "name": "Uno Future Tagesdeutung",
    "version": "1.0"
  },
  "date": "2026-09-19",
  "date_2222": "2221-09-19",
  "calendar_year": "2221",
  "source_bot": "Uno Future",
  "generator_version": "1.0",
  "generated_at": "2026-09-15T23:37:01+02:00",
  "drawn_cards": [
    {
      "id": "red-4",
      "type": "number",
      "color": "red",
      "color_label": "Rot",
      "label": "Rot 4",
      "center_label": "Rot 4",
      "glyph": "4",
      "subtitle": "Stabilitaet, Struktur und Sicherheit.",
      "meaning": "Leidenschaft, Konflikt, Energie und Impulsivitaet. Stabilitaet, Struktur und Sicherheit.",
      "position_meanings": {
        "past": "Alte Regeln und feste Fundamente tragen noch oder begrenzen bereits.",
        "present": "Ordnung, Grenzen und verlaessliche Routinen sind jetzt wichtiger als Tempo.",
        "future": "Ein belastbares Fundament entsteht, wenn Struktur nicht mit Starrheit verwechselt wird."
      },
      "temporal_rank": 4.02,
      "value": 4
    },
    {
      "id": "blue-8",
      "type": "number",
      "color": "blue",
      "color_label": "Blau",
      "label": "Blau 8",
      "center_label": "Blau 8",
      "glyph": "8",
      "subtitle": "Macht, Zyklen und Fuelle.",
      "meaning": "Ruhe, Intuition, Kommunikation und innere Stimme. Macht, Zyklen und Fuelle.",
      "position_meanings": {
        "past": "Ein alter Machtkreislauf oder grosser Erfolg bestimmt noch die Spielregeln.",
        "present": "Nutze vorhandene Kraft verantwortlich und unterbrich schaedliche Wiederholungen.",
        "future": "Ein Zyklus erreicht hohe Intensitaet; kluger Umgang mit Einfluss entscheidet."
      },
      "temporal_rank": 8.01,
      "value": 8
    },
    {
      "id": "green-3",
      "type": "number",
      "color": "green",
      "color_label": "Gruen",
      "label": "Gruen 3",
      "center_label": "Gruen 3",
      "glyph": "3",
      "subtitle": "Kreativitaet, Ausdruck und Expansion.",
      "meaning": "Wachstum, Heilung, Harmonie und Natur. Kreativitaet, Ausdruck und Expansion.",
      "position_meanings": {
        "past": "Eine Idee wuchs, weil sie ausgesprochen und mit anderen geteilt wurde.",
        "present": "Improvisation und sichtbarer Ausdruck bringen Bewegung in die Lage.",
        "future": "Das Vorhaben waechst, sobald mehrere Impulse zu einem Muster verbunden werden."
      },
      "temporal_rank": 3.04,
      "value": 3
    }
  ],
  "assignments": {
    "past": {
      "slot_label": "Vergangenheit",
      "card": {
        "id": "blue-8",
        "type": "number",
        "color": "blue",
        "color_label": "Blau",
        "label": "Blau 8",
        "center_label": "Blau 8",
        "glyph": "8",
        "subtitle": "Macht, Zyklen und Fuelle.",
        "meaning": "Ruhe, Intuition, Kommunikation und innere Stimme. Macht, Zyklen und Fuelle.",
        "position_meanings": {
          "past": "Ein alter Machtkreislauf oder grosser Erfolg bestimmt noch die Spielregeln.",
          "present": "Nutze vorhandene Kraft verantwortlich und unterbrich schaedliche Wiederholungen.",
          "future": "Ein Zyklus erreicht hohe Intensitaet; kluger Umgang mit Einfluss entscheidet."
        },
        "temporal_rank": 8.01,
        "value": 8
      }
    },
    "present": {
      "slot_label": "Gegenwart",
      "card": {
        "id": "green-3",
        "type": "number",
        "color": "green",
        "color_label": "Gruen",
        "label": "Gruen 3",
        "center_label": "Gruen 3",
        "glyph": "3",
        "subtitle": "Kreativitaet, Ausdruck und Expansion.",
        "meaning": "Wachstum, Heilung, Harmonie und Natur. Kreativitaet, Ausdruck und Expansion.",
        "position_meanings": {
          "past": "Eine Idee wuchs, weil sie ausgesprochen und mit anderen geteilt wurde.",
          "present": "Improvisation und sichtbarer Ausdruck bringen Bewegung in die Lage.",
          "future": "Das Vorhaben waechst, sobald mehrere Impulse zu einem Muster verbunden werden."
        },
        "temporal_rank": 3.04,
        "value": 3
      }
    },
    "future": {
      "slot_label": "Zukunft",
      "card": {
        "id": "red-4",
        "type": "number",
        "color": "red",
        "color_label": "Rot",
        "label": "Rot 4",
        "center_label": "Rot 4",
        "glyph": "4",
        "subtitle": "Stabilitaet, Struktur und Sicherheit.",
        "meaning": "Leidenschaft, Konflikt, Energie und Impulsivitaet. Stabilitaet, Struktur und Sicherheit.",
        "position_meanings": {
          "past": "Alte Regeln und feste Fundamente tragen noch oder begrenzen bereits.",
          "present": "Ordnung, Grenzen und verlaessliche Routinen sind jetzt wichtiger als Tempo.",
          "future": "Ein belastbares Fundament entsteht, wenn Struktur nicht mit Starrheit verwechselt wird."
        },
        "temporal_rank": 4.02,
        "value": 4
      }
    }
  },
  "reading_sections": [
    {
      "slot": "past",
      "title": "Vergangenheit - Blau 8",
      "paragraphs": [
        "Die erste Spur liegt hinter euch, dort, wo alte Entscheidungen noch warm im Staub liegen.",
        "Ruhe, Intuition, Kommunikation und innere Stimme. Macht, Zyklen und Fuelle. Das klingt unter kaltem Funk und stillen Wasserlinien.",
        "Tiefenlesung: Spaetphase: Abschlusskraft, Bilanz und irreversible Wirkung. Schatten: Der Wunsch nach Endpunkt kann unnoetig harte Schnitte erzwingen. Hebel: Abschliessen, aber Restschaeden aktiv mitdenken.",
        "Signalstufe: angespannte Verdichtung. Farbwarnung: Zu viel Distanz kippt in Schweigen und Vermeidung. Gegenmittel: Praezise Sprache und ruhiger Takt schaffen Orientierung.",
        "Ein alter Machtkreislauf oder grosser Erfolg bestimmt noch die Spielregeln."
      ]
    },
    {
      "slot": "present",
      "title": "Gegenwart - Gruen 3",
      "paragraphs": [
        "Die zweite Karte brennt im Jetzt, mitten in der Lage, die gerade ueber euch zusammenklappt.",
        "Wachstum, Heilung, Harmonie und Natur. Kreativitaet, Ausdruck und Expansion. Das klingt zwischen Moos, Reparatur und zaeher Heilung.",
        "Tiefenlesung: Mittelfeld-Energie: Bewegung, Reibung und laufende Neuordnung. Schatten: Zu viele parallele Reize zerstreuen Kraft und Zeit. Hebel: Eine Prioritaet waehlen und den Rest nachziehen.",
        "Signalstufe: niedrige Hitze mit Nachhall. Farbwarnung: Heilung wird traege, wenn Konflikt nur zugedeckt wird. Gegenmittel: Reparatur mit Konsequenz statt blossem Trost.",
        "Improvisation und sichtbarer Ausdruck bringen Bewegung in die Lage."
      ]
    },
    {
      "slot": "future",
      "title": "Zukunft - Rot 4",
      "paragraphs": [
        "Die dritte Karte zieht nach vorne, dorthin, wo die naechste Bewegung schon im Rauschen lauert.",
        "Leidenschaft, Konflikt, Energie und Impulsivitaet. Stabilitaet, Struktur und Sicherheit. Das klingt mit Hitze, Reibung und offener Narbe.",
        "Tiefenlesung: Mittelfeld-Energie: Bewegung, Reibung und laufende Neuordnung. Schatten: Zu viele parallele Reize zerstreuen Kraft und Zeit. Hebel: Eine Prioritaet waehlen und den Rest nachziehen.",
        "Signalstufe: niedrige Hitze mit Nachhall. Farbwarnung: Impuls wird schnell zu Eskalation, wenn niemand bremst. Gegenmittel: Klare Grenze und klare Ansage entladen den Druck.",
        "Ein belastbares Fundament entsteht, wenn Struktur nicht mit Starrheit verwechselt wird."
      ]
    },
    {
      "slot": "summary",
      "title": "Gesamtschau",
      "paragraphs": [
        "Die Linie zieht aus alten Resten Kraft. Blau / Gruen / Rot zeigen eher Nachwirkung als Schock. Der Verlauf zieht in eine Phase mit aehnlichem Druckniveau, deshalb zaehlt saubere Stabilisierung mehr als dramatische Wende.",
        "Vergangenheit -> Gegenwart: Der Druck nimmt deutlich ab.",
        "Gegenwart -> Zukunft: Die Spannung bleibt in etwa auf gleichem Niveau.",
        "Farbbild breit gestreut: Mehrere Motive konkurrieren gleichzeitig um Prioritaet. Drei Zahlenkarten zeigen eine Entwicklung in Etappen statt eines ploetzlichen Ereignisses. Grosse Spannweite zwischen den Slots: Reibung entsteht vor allem durch Tempo- und Intensitaetswechsel.",
        "Uno Future meldet damit keinen Trost, sondern eine Richtung. Der Rest liegt wie immer bei denen, die trotzdem weitermachen."
      ]
    }
  ],
  "reading_text": "Vergangenheit - Blau 8\nDie erste Spur liegt hinter euch, dort, wo alte Entscheidungen noch warm im Staub liegen.\nRuhe, Intuition, Kommunikation und innere Stimme. Macht, Zyklen und Fuelle. Das klingt unter kaltem Funk und stillen Wasserlinien.\nTiefenlesung: Spaetphase: Abschlusskraft, Bilanz und irreversible Wirkung. Schatten: Der Wunsch nach Endpunkt kann unnoetig harte Schnitte erzwingen. Hebel: Abschliessen, aber Restschaeden aktiv mitdenken.\nSignalstufe: angespannte Verdichtung. Farbwarnung: Zu viel Distanz kippt in Schweigen und Vermeidung. Gegenmittel: Praezise Sprache und ruhiger Takt schaffen Orientierung.\nEin alter Machtkreislauf oder grosser Erfolg bestimmt noch die Spielregeln.\n\nGegenwart - Gruen 3\nDie zweite Karte brennt im Jetzt, mitten in der Lage, die gerade ueber euch zusammenklappt.\nWachstum, Heilung, Harmonie und Natur. Kreativitaet, Ausdruck und Expansion. Das klingt zwischen Moos, Reparatur und zaeher Heilung.\nTiefenlesung: Mittelfeld-Energie: Bewegung, Reibung und laufende Neuordnung. Schatten: Zu viele parallele Reize zerstreuen Kraft und Zeit. Hebel: Eine Prioritaet waehlen und den Rest nachziehen.\nSignalstufe: niedrige Hitze mit Nachhall. Farbwarnung: Heilung wird traege, wenn Konflikt nur zugedeckt wird. Gegenmittel: Reparatur mit Konsequenz statt blossem Trost.\nImprovisation und sichtbarer Ausdruck bringen Bewegung in die Lage.\n\nZukunft - Rot 4\nDie dritte Karte zieht nach vorne, dorthin, wo die naechste Bewegung schon im Rauschen lauert.\nLeidenschaft, Konflikt, Energie und Impulsivitaet. Stabilitaet, Struktur und Sicherheit. Das klingt mit Hitze, Reibung und offener Narbe.\nTiefenlesung: Mittelfeld-Energie: Bewegung, Reibung und laufende Neuordnung. Schatten: Zu viele parallele Reize zerstreuen Kraft und Zeit. Hebel: Eine Prioritaet waehlen und den Rest nachziehen.\nSignalstufe: niedrige Hitze mit Nachhall. Farbwarnung: Impuls wird schnell zu Eskalation, wenn niemand bremst. Gegenmittel: Klare Grenze und klare Ansage entladen den Druck.\nEin belastbares Fundament entsteht, wenn Struktur nicht mit Starrheit verwechselt wird.\n\nGesamtschau\nDie Linie zieht aus alten Resten Kraft. Blau / Gruen / Rot zeigen eher Nachwirkung als Schock. Der Verlauf zieht in eine Phase mit aehnlichem Druckniveau, deshalb zaehlt saubere Stabilisierung mehr als dramatische Wende.\nVergangenheit -> Gegenwart: Der Druck nimmt deutlich ab.\nGegenwart -> Zukunft: Die Spannung bleibt in etwa auf gleichem Niveau.\nFarbbild breit gestreut: Mehrere Motive konkurrieren gleichzeitig um Prioritaet. Drei Zahlenkarten zeigen eine Entwicklung in Etappen statt eines ploetzlichen Ereignisses. Grosse Spannweite zwischen den Slots: Reibung entsteht vor allem durch Tempo- und Intensitaetswechsel.\nUno Future meldet damit keinen Trost, sondern eine Richtung. Der Rest liegt wie immer bei denen, die trotzdem weitermachen."
}
```