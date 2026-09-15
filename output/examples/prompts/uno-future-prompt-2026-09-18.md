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
  "date": "2026-09-18",
  "date_2222": "2222-09-18",
  "calendar_year": "2222",
  "source_bot": "Uno Future",
  "generator_version": "1.0",
  "generated_at": "2026-09-15T23:37:00+02:00",
  "drawn_cards": [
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
    },
    {
      "id": "red-5",
      "type": "number",
      "color": "red",
      "color_label": "Rot",
      "label": "Rot 5",
      "center_label": "Rot 5",
      "glyph": "5",
      "subtitle": "Wandel, Freiheit und Unsicherheit.",
      "meaning": "Leidenschaft, Konflikt, Energie und Impulsivitaet. Wandel, Freiheit und Unsicherheit.",
      "position_meanings": {
        "past": "Ein Bruch mit Gewohnheiten hat die heutige Unruhe ausgeloest.",
        "present": "Veraenderung ist unvermeidbar; bewege dich bewusst statt nur getrieben.",
        "future": "Eine bewegliche Phase kommt, in der Anpassung mehr schuetzt als Kontrolle."
      },
      "temporal_rank": 5.02,
      "value": 5
    },
    {
      "id": "yellow-9",
      "type": "number",
      "color": "yellow",
      "color_label": "Gelb",
      "label": "Gelb 9",
      "center_label": "Gelb 9",
      "glyph": "9",
      "subtitle": "Vollendung, Weisheit und Abschluss.",
      "meaning": "Freude, Intellekt, Chancen und Klarheit. Vollendung, Weisheit und Abschluss.",
      "position_meanings": {
        "past": "Ein eigentlich abgeschlossener Abschnitt verlangt noch Anerkennung oder Abschied.",
        "present": "Bringe die Sache sauber zu Ende und sichere, was daraus gelernt wurde.",
        "future": "Ein Abschluss schafft Raum, sofern du nicht am letzten Rest festhaeltst."
      },
      "temporal_rank": 9.03,
      "value": 9
    }
  ],
  "assignments": {
    "past": {
      "slot_label": "Vergangenheit",
      "card": {
        "id": "red-5",
        "type": "number",
        "color": "red",
        "color_label": "Rot",
        "label": "Rot 5",
        "center_label": "Rot 5",
        "glyph": "5",
        "subtitle": "Wandel, Freiheit und Unsicherheit.",
        "meaning": "Leidenschaft, Konflikt, Energie und Impulsivitaet. Wandel, Freiheit und Unsicherheit.",
        "position_meanings": {
          "past": "Ein Bruch mit Gewohnheiten hat die heutige Unruhe ausgeloest.",
          "present": "Veraenderung ist unvermeidbar; bewege dich bewusst statt nur getrieben.",
          "future": "Eine bewegliche Phase kommt, in der Anpassung mehr schuetzt als Kontrolle."
        },
        "temporal_rank": 5.02,
        "value": 5
      }
    },
    "present": {
      "slot_label": "Gegenwart",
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
    },
    "future": {
      "slot_label": "Zukunft",
      "card": {
        "id": "yellow-9",
        "type": "number",
        "color": "yellow",
        "color_label": "Gelb",
        "label": "Gelb 9",
        "center_label": "Gelb 9",
        "glyph": "9",
        "subtitle": "Vollendung, Weisheit und Abschluss.",
        "meaning": "Freude, Intellekt, Chancen und Klarheit. Vollendung, Weisheit und Abschluss.",
        "position_meanings": {
          "past": "Ein eigentlich abgeschlossener Abschnitt verlangt noch Anerkennung oder Abschied.",
          "present": "Bringe die Sache sauber zu Ende und sichere, was daraus gelernt wurde.",
          "future": "Ein Abschluss schafft Raum, sofern du nicht am letzten Rest festhaeltst."
        },
        "temporal_rank": 9.03,
        "value": 9
      }
    }
  },
  "reading_sections": [
    {
      "slot": "past",
      "title": "Vergangenheit - Rot 5",
      "paragraphs": [
        "Die erste Spur liegt hinter euch, dort, wo alte Entscheidungen noch warm im Staub liegen.",
        "Leidenschaft, Konflikt, Energie und Impulsivitaet. Wandel, Freiheit und Unsicherheit. Das klingt mit Hitze, Reibung und offener Narbe.",
        "Tiefenlesung: Mittelfeld-Energie: Bewegung, Reibung und laufende Neuordnung. Schatten: Zu viele parallele Reize zerstreuen Kraft und Zeit. Hebel: Eine Prioritaet waehlen und den Rest nachziehen.",
        "Signalstufe: instabile Balance. Farbwarnung: Impuls wird schnell zu Eskalation, wenn niemand bremst. Gegenmittel: Klare Grenze und klare Ansage entladen den Druck.",
        "Ein Bruch mit Gewohnheiten hat die heutige Unruhe ausgeloest."
      ]
    },
    {
      "slot": "present",
      "title": "Gegenwart - Gruen 9",
      "paragraphs": [
        "Die zweite Karte brennt im Jetzt, mitten in der Lage, die gerade ueber euch zusammenklappt.",
        "Wachstum, Heilung, Harmonie und Natur. Vollendung, Weisheit und Abschluss. Das klingt zwischen Moos, Reparatur und zaeher Heilung.",
        "Tiefenlesung: Spaetphase: Abschlusskraft, Bilanz und irreversible Wirkung. Schatten: Der Wunsch nach Endpunkt kann unnoetig harte Schnitte erzwingen. Hebel: Abschliessen, aber Restschaeden aktiv mitdenken.",
        "Signalstufe: kritischer Hochdruck. Farbwarnung: Heilung wird traege, wenn Konflikt nur zugedeckt wird. Gegenmittel: Reparatur mit Konsequenz statt blossem Trost.",
        "Bringe die Sache sauber zu Ende und sichere, was daraus gelernt wurde."
      ]
    },
    {
      "slot": "future",
      "title": "Zukunft - Gelb 9",
      "paragraphs": [
        "Die dritte Karte zieht nach vorne, dorthin, wo die naechste Bewegung schon im Rauschen lauert.",
        "Freude, Intellekt, Chancen und Klarheit. Vollendung, Weisheit und Abschluss. Das klingt unter grellem Licht und scharfer Erkenntnis.",
        "Tiefenlesung: Spaetphase: Abschlusskraft, Bilanz und irreversible Wirkung. Schatten: Der Wunsch nach Endpunkt kann unnoetig harte Schnitte erzwingen. Hebel: Abschliessen, aber Restschaeden aktiv mitdenken.",
        "Signalstufe: kritischer Hochdruck. Farbwarnung: Klarheit kippt in Uebermut und blinde Selbstsicherheit. Gegenmittel: Fokus halten und Chancen nacheinander nutzen.",
        "Ein Abschluss schafft Raum, sofern du nicht am letzten Rest festhaeltst."
      ]
    },
    {
      "slot": "summary",
      "title": "Gesamtschau",
      "paragraphs": [
        "Die Zeitlinie steht unter hohem Druck. Rot / Gruen / Gelb wirken wie ein Signal fuer harte Entscheidungen. Der Verlauf zieht in eine Phase mit aehnlichem Druckniveau. Vergangenheit (instabile Balance), Gegenwart (kritischer Hochdruck) und Zukunft (kritischer Hochdruck) bilden eine Kette, die schnelle, klare Prioritaeten fordert.",
        "Vergangenheit -> Gegenwart: Der Druck nimmt deutlich zu.",
        "Gegenwart -> Zukunft: Die Spannung bleibt in etwa auf gleichem Niveau.",
        "Farbbild breit gestreut: Mehrere Motive konkurrieren gleichzeitig um Prioritaet. Drei Zahlenkarten zeigen eine Entwicklung in Etappen statt eines ploetzlichen Ereignisses. Grosse Spannweite zwischen den Slots: Reibung entsteht vor allem durch Tempo- und Intensitaetswechsel. Gleiche Zahlen oder Aktionen bilden ein Echo: Das Grundthema wiederholt sich in einem neuen Zeitabschnitt.",
        "Uno Future meldet damit keinen Trost, sondern eine Richtung. Der Rest liegt wie immer bei denen, die trotzdem weitermachen."
      ]
    }
  ],
  "reading_text": "Vergangenheit - Rot 5\nDie erste Spur liegt hinter euch, dort, wo alte Entscheidungen noch warm im Staub liegen.\nLeidenschaft, Konflikt, Energie und Impulsivitaet. Wandel, Freiheit und Unsicherheit. Das klingt mit Hitze, Reibung und offener Narbe.\nTiefenlesung: Mittelfeld-Energie: Bewegung, Reibung und laufende Neuordnung. Schatten: Zu viele parallele Reize zerstreuen Kraft und Zeit. Hebel: Eine Prioritaet waehlen und den Rest nachziehen.\nSignalstufe: instabile Balance. Farbwarnung: Impuls wird schnell zu Eskalation, wenn niemand bremst. Gegenmittel: Klare Grenze und klare Ansage entladen den Druck.\nEin Bruch mit Gewohnheiten hat die heutige Unruhe ausgeloest.\n\nGegenwart - Gruen 9\nDie zweite Karte brennt im Jetzt, mitten in der Lage, die gerade ueber euch zusammenklappt.\nWachstum, Heilung, Harmonie und Natur. Vollendung, Weisheit und Abschluss. Das klingt zwischen Moos, Reparatur und zaeher Heilung.\nTiefenlesung: Spaetphase: Abschlusskraft, Bilanz und irreversible Wirkung. Schatten: Der Wunsch nach Endpunkt kann unnoetig harte Schnitte erzwingen. Hebel: Abschliessen, aber Restschaeden aktiv mitdenken.\nSignalstufe: kritischer Hochdruck. Farbwarnung: Heilung wird traege, wenn Konflikt nur zugedeckt wird. Gegenmittel: Reparatur mit Konsequenz statt blossem Trost.\nBringe die Sache sauber zu Ende und sichere, was daraus gelernt wurde.\n\nZukunft - Gelb 9\nDie dritte Karte zieht nach vorne, dorthin, wo die naechste Bewegung schon im Rauschen lauert.\nFreude, Intellekt, Chancen und Klarheit. Vollendung, Weisheit und Abschluss. Das klingt unter grellem Licht und scharfer Erkenntnis.\nTiefenlesung: Spaetphase: Abschlusskraft, Bilanz und irreversible Wirkung. Schatten: Der Wunsch nach Endpunkt kann unnoetig harte Schnitte erzwingen. Hebel: Abschliessen, aber Restschaeden aktiv mitdenken.\nSignalstufe: kritischer Hochdruck. Farbwarnung: Klarheit kippt in Uebermut und blinde Selbstsicherheit. Gegenmittel: Fokus halten und Chancen nacheinander nutzen.\nEin Abschluss schafft Raum, sofern du nicht am letzten Rest festhaeltst.\n\nGesamtschau\nDie Zeitlinie steht unter hohem Druck. Rot / Gruen / Gelb wirken wie ein Signal fuer harte Entscheidungen. Der Verlauf zieht in eine Phase mit aehnlichem Druckniveau. Vergangenheit (instabile Balance), Gegenwart (kritischer Hochdruck) und Zukunft (kritischer Hochdruck) bilden eine Kette, die schnelle, klare Prioritaeten fordert.\nVergangenheit -> Gegenwart: Der Druck nimmt deutlich zu.\nGegenwart -> Zukunft: Die Spannung bleibt in etwa auf gleichem Niveau.\nFarbbild breit gestreut: Mehrere Motive konkurrieren gleichzeitig um Prioritaet. Drei Zahlenkarten zeigen eine Entwicklung in Etappen statt eines ploetzlichen Ereignisses. Grosse Spannweite zwischen den Slots: Reibung entsteht vor allem durch Tempo- und Intensitaetswechsel. Gleiche Zahlen oder Aktionen bilden ein Echo: Das Grundthema wiederholt sich in einem neuen Zeitabschnitt.\nUno Future meldet damit keinen Trost, sondern eine Richtung. Der Rest liegt wie immer bei denen, die trotzdem weitermachen."
}
```