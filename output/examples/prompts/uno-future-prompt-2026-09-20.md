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
  "date": "2026-09-20",
  "date_2222": "2222-09-20",
  "calendar_year": "2222",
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
      "id": "green-1",
      "type": "number",
      "color": "green",
      "color_label": "Gruen",
      "label": "Gruen 1",
      "center_label": "Gruen 1",
      "glyph": "1",
      "subtitle": "Fokus, Individualitaet und Beginn.",
      "meaning": "Wachstum, Heilung, Harmonie und Natur. Fokus, Individualitaet und Beginn.",
      "position_meanings": {
        "past": "Eine einzelne Entscheidung oder Person setzte die Entwicklung in Gang.",
        "present": "Buendele Aufmerksamkeit auf einen klaren ersten Schritt.",
        "future": "Eigeninitiative oeffnet einen neuen Weg, wenn der Fokus gehalten wird."
      },
      "temporal_rank": 1.04,
      "value": 1
    },
    {
      "id": "green-9",
      "type": "number",
      "color": "green",
      "color_label": "Gruen",
      "label": "Gruen 9",
      "center_label": "Gruen 9",
      "glyph": "9",
      "subtitle": "Vollendung, Weisheit und Abschluss.",
      "meaning": "Wachstum, Heilung, Harmonie und Natur. Vollendung, Weisheit und Abschluss.",
      "position_meanings": {
        "past": "Ein eigentlich abgeschlossener Abschnitt verlangt noch Anerkennung oder Abschied.",
        "present": "Bringe die Sache sauber zu Ende und sichere, was daraus gelernt wurde.",
        "future": "Ein Abschluss schafft Raum, sofern du nicht am letzten Rest festhaeltst."
      },
      "temporal_rank": 9.04,
      "value": 9
    }
  ],
  "assignments": {
    "past": {
      "slot_label": "Vergangenheit",
      "card": {
        "id": "green-1",
        "type": "number",
        "color": "green",
        "color_label": "Gruen",
        "label": "Gruen 1",
        "center_label": "Gruen 1",
        "glyph": "1",
        "subtitle": "Fokus, Individualitaet und Beginn.",
        "meaning": "Wachstum, Heilung, Harmonie und Natur. Fokus, Individualitaet und Beginn.",
        "position_meanings": {
          "past": "Eine einzelne Entscheidung oder Person setzte die Entwicklung in Gang.",
          "present": "Buendele Aufmerksamkeit auf einen klaren ersten Schritt.",
          "future": "Eigeninitiative oeffnet einen neuen Weg, wenn der Fokus gehalten wird."
        },
        "temporal_rank": 1.04,
        "value": 1
      }
    },
    "present": {
      "slot_label": "Gegenwart",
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
    },
    "future": {
      "slot_label": "Zukunft",
      "card": {
        "id": "green-9",
        "type": "number",
        "color": "green",
        "color_label": "Gruen",
        "label": "Gruen 9",
        "center_label": "Gruen 9",
        "glyph": "9",
        "subtitle": "Vollendung, Weisheit und Abschluss.",
        "meaning": "Wachstum, Heilung, Harmonie und Natur. Vollendung, Weisheit und Abschluss.",
        "position_meanings": {
          "past": "Ein eigentlich abgeschlossener Abschnitt verlangt noch Anerkennung oder Abschied.",
          "present": "Bringe die Sache sauber zu Ende und sichere, was daraus gelernt wurde.",
          "future": "Ein Abschluss schafft Raum, sofern du nicht am letzten Rest festhaeltst."
        },
        "temporal_rank": 9.04,
        "value": 9
      }
    }
  },
  "reading_sections": [
    {
      "slot": "past",
      "title": "Vergangenheit - Gruen 1",
      "paragraphs": [
        "Die erste Spur liegt hinter euch, dort, wo alte Entscheidungen noch warm im Staub liegen.",
        "Wachstum, Heilung, Harmonie und Natur. Fokus, Individualitaet und Beginn. Das klingt zwischen Moos, Reparatur und zaeher Heilung.",
        "Tiefenlesung: Ein frueher Kern meldet sich: Ursprung, Bindung und alte Praegung. Schatten: Was klein begann, kann heute noch unbemerkt die Richtung diktieren. Hebel: Anfang sauber benennen, bevor neue Schritte geplant werden.",
        "Signalstufe: niedrige Hitze mit Nachhall. Farbwarnung: Heilung wird traege, wenn Konflikt nur zugedeckt wird. Gegenmittel: Reparatur mit Konsequenz statt blossem Trost.",
        "Eine einzelne Entscheidung oder Person setzte die Entwicklung in Gang."
      ]
    },
    {
      "slot": "present",
      "title": "Gegenwart - Rot 4",
      "paragraphs": [
        "Die zweite Karte brennt im Jetzt, mitten in der Lage, die gerade ueber euch zusammenklappt.",
        "Leidenschaft, Konflikt, Energie und Impulsivitaet. Stabilitaet, Struktur und Sicherheit. Das klingt mit Hitze, Reibung und offener Narbe.",
        "Tiefenlesung: Mittelfeld-Energie: Bewegung, Reibung und laufende Neuordnung. Schatten: Zu viele parallele Reize zerstreuen Kraft und Zeit. Hebel: Eine Prioritaet waehlen und den Rest nachziehen.",
        "Signalstufe: niedrige Hitze mit Nachhall. Farbwarnung: Impuls wird schnell zu Eskalation, wenn niemand bremst. Gegenmittel: Klare Grenze und klare Ansage entladen den Druck.",
        "Ordnung, Grenzen und verlaessliche Routinen sind jetzt wichtiger als Tempo."
      ]
    },
    {
      "slot": "future",
      "title": "Zukunft - Gruen 9",
      "paragraphs": [
        "Die dritte Karte zieht nach vorne, dorthin, wo die naechste Bewegung schon im Rauschen lauert.",
        "Wachstum, Heilung, Harmonie und Natur. Vollendung, Weisheit und Abschluss. Das klingt zwischen Moos, Reparatur und zaeher Heilung.",
        "Tiefenlesung: Spaetphase: Abschlusskraft, Bilanz und irreversible Wirkung. Schatten: Der Wunsch nach Endpunkt kann unnoetig harte Schnitte erzwingen. Hebel: Abschliessen, aber Restschaeden aktiv mitdenken.",
        "Signalstufe: kritischer Hochdruck. Farbwarnung: Heilung wird traege, wenn Konflikt nur zugedeckt wird. Gegenmittel: Reparatur mit Konsequenz statt blossem Trost.",
        "Ein Abschluss schafft Raum, sofern du nicht am letzten Rest festhaeltst."
      ]
    },
    {
      "slot": "summary",
      "title": "Gesamtschau",
      "paragraphs": [
        "Die Linie zieht aus alten Resten Kraft. Gruen / Rot / Gruen zeigen eher Nachwirkung als Schock. Der Verlauf zieht vorwaerts in eine schaerfere Phase, deshalb zaehlt saubere Stabilisierung mehr als dramatische Wende.",
        "Vergangenheit -> Gegenwart: Der Druck nimmt deutlich zu.",
        "Gegenwart -> Zukunft: Der Druck nimmt deutlich zu.",
        "Dominanter Farbkanal: Gruen liegt mehrfach auf der Zeitlinie und verstaerkt ein Hauptmotiv. Gleiche Farben verstaerken ihr gemeinsames Motiv und verlangen Konsequenz statt Themenwechsel. Drei Zahlenkarten zeigen eine Entwicklung in Etappen statt eines ploetzlichen Ereignisses. Grosse Spannweite zwischen den Slots: Reibung entsteht vor allem durch Tempo- und Intensitaetswechsel. Steigende Zahlen zeigen Aufbau, Verdichtung und zunehmende Tragweite.",
        "Uno Future meldet damit keinen Trost, sondern eine Richtung. Der Rest liegt wie immer bei denen, die trotzdem weitermachen."
      ]
    }
  ],
  "reading_text": "Vergangenheit - Gruen 1\nDie erste Spur liegt hinter euch, dort, wo alte Entscheidungen noch warm im Staub liegen.\nWachstum, Heilung, Harmonie und Natur. Fokus, Individualitaet und Beginn. Das klingt zwischen Moos, Reparatur und zaeher Heilung.\nTiefenlesung: Ein frueher Kern meldet sich: Ursprung, Bindung und alte Praegung. Schatten: Was klein begann, kann heute noch unbemerkt die Richtung diktieren. Hebel: Anfang sauber benennen, bevor neue Schritte geplant werden.\nSignalstufe: niedrige Hitze mit Nachhall. Farbwarnung: Heilung wird traege, wenn Konflikt nur zugedeckt wird. Gegenmittel: Reparatur mit Konsequenz statt blossem Trost.\nEine einzelne Entscheidung oder Person setzte die Entwicklung in Gang.\n\nGegenwart - Rot 4\nDie zweite Karte brennt im Jetzt, mitten in der Lage, die gerade ueber euch zusammenklappt.\nLeidenschaft, Konflikt, Energie und Impulsivitaet. Stabilitaet, Struktur und Sicherheit. Das klingt mit Hitze, Reibung und offener Narbe.\nTiefenlesung: Mittelfeld-Energie: Bewegung, Reibung und laufende Neuordnung. Schatten: Zu viele parallele Reize zerstreuen Kraft und Zeit. Hebel: Eine Prioritaet waehlen und den Rest nachziehen.\nSignalstufe: niedrige Hitze mit Nachhall. Farbwarnung: Impuls wird schnell zu Eskalation, wenn niemand bremst. Gegenmittel: Klare Grenze und klare Ansage entladen den Druck.\nOrdnung, Grenzen und verlaessliche Routinen sind jetzt wichtiger als Tempo.\n\nZukunft - Gruen 9\nDie dritte Karte zieht nach vorne, dorthin, wo die naechste Bewegung schon im Rauschen lauert.\nWachstum, Heilung, Harmonie und Natur. Vollendung, Weisheit und Abschluss. Das klingt zwischen Moos, Reparatur und zaeher Heilung.\nTiefenlesung: Spaetphase: Abschlusskraft, Bilanz und irreversible Wirkung. Schatten: Der Wunsch nach Endpunkt kann unnoetig harte Schnitte erzwingen. Hebel: Abschliessen, aber Restschaeden aktiv mitdenken.\nSignalstufe: kritischer Hochdruck. Farbwarnung: Heilung wird traege, wenn Konflikt nur zugedeckt wird. Gegenmittel: Reparatur mit Konsequenz statt blossem Trost.\nEin Abschluss schafft Raum, sofern du nicht am letzten Rest festhaeltst.\n\nGesamtschau\nDie Linie zieht aus alten Resten Kraft. Gruen / Rot / Gruen zeigen eher Nachwirkung als Schock. Der Verlauf zieht vorwaerts in eine schaerfere Phase, deshalb zaehlt saubere Stabilisierung mehr als dramatische Wende.\nVergangenheit -> Gegenwart: Der Druck nimmt deutlich zu.\nGegenwart -> Zukunft: Der Druck nimmt deutlich zu.\nDominanter Farbkanal: Gruen liegt mehrfach auf der Zeitlinie und verstaerkt ein Hauptmotiv. Gleiche Farben verstaerken ihr gemeinsames Motiv und verlangen Konsequenz statt Themenwechsel. Drei Zahlenkarten zeigen eine Entwicklung in Etappen statt eines ploetzlichen Ereignisses. Grosse Spannweite zwischen den Slots: Reibung entsteht vor allem durch Tempo- und Intensitaetswechsel. Steigende Zahlen zeigen Aufbau, Verdichtung und zunehmende Tragweite.\nUno Future meldet damit keinen Trost, sondern eine Richtung. Der Rest liegt wie immer bei denen, die trotzdem weitermachen."
}
```