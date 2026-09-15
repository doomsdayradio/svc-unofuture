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
  "date": "2026-09-17",
  "date_2222": "2222-09-17",
  "calendar_year": "2222",
  "source_bot": "Uno Future",
  "generator_version": "1.0",
  "generated_at": "2026-09-15T23:37:00+02:00",
  "drawn_cards": [
    {
      "id": "green-0",
      "type": "number",
      "color": "green",
      "color_label": "Gruen",
      "label": "Gruen 0",
      "center_label": "Gruen 0",
      "glyph": "0",
      "subtitle": "Ursprung, Neubeginn und Leere.",
      "meaning": "Wachstum, Heilung, Harmonie und Natur. Ursprung, Neubeginn und Leere.",
      "position_meanings": {
        "past": "Ein leerer Ausgangspunkt oder radikaler Neubeginn praegt die heutige Lage.",
        "present": "Im Jetzt darf etwas auf null gesetzt und ohne Altlast neu begonnen werden.",
        "future": "Ein unbeschriebenes Feld entsteht; die erste Entscheidung bestimmt seine Richtung."
      },
      "temporal_rank": 0.04,
      "value": 0
    },
    {
      "id": "blue-3",
      "type": "number",
      "color": "blue",
      "color_label": "Blau",
      "label": "Blau 3",
      "center_label": "Blau 3",
      "glyph": "3",
      "subtitle": "Kreativitaet, Ausdruck und Expansion.",
      "meaning": "Ruhe, Intuition, Kommunikation und innere Stimme. Kreativitaet, Ausdruck und Expansion.",
      "position_meanings": {
        "past": "Eine Idee wuchs, weil sie ausgesprochen und mit anderen geteilt wurde.",
        "present": "Improvisation und sichtbarer Ausdruck bringen Bewegung in die Lage.",
        "future": "Das Vorhaben waechst, sobald mehrere Impulse zu einem Muster verbunden werden."
      },
      "temporal_rank": 3.01,
      "value": 3
    },
    {
      "id": "yellow-draw2",
      "type": "action",
      "color": "yellow",
      "color_label": "Gelb",
      "label": "Gelb Zieh 2",
      "center_label": "Zieh 2",
      "glyph": "+2",
      "subtitle": "Externe Last und auferlegte Belastung.",
      "meaning": "Freude, Intellekt, Chancen und Klarheit. Externe Last und auferlegte Belastung.",
      "position_meanings": {
        "past": "Zusaetzliche Pflichten aus der Vergangenheit liegen noch auf dem Tisch.",
        "present": "Eine fremde Last kommt hinzu; verteile sie, statt sie schweigend zu tragen.",
        "future": "Rechne mit Mehrarbeit oder Folgen einer fremden Entscheidung und plane Reserve ein."
      },
      "temporal_rank": 5.63,
      "action": "draw2"
    }
  ],
  "assignments": {
    "past": {
      "slot_label": "Vergangenheit",
      "card": {
        "id": "yellow-draw2",
        "type": "action",
        "color": "yellow",
        "color_label": "Gelb",
        "label": "Gelb Zieh 2",
        "center_label": "Zieh 2",
        "glyph": "+2",
        "subtitle": "Externe Last und auferlegte Belastung.",
        "meaning": "Freude, Intellekt, Chancen und Klarheit. Externe Last und auferlegte Belastung.",
        "position_meanings": {
          "past": "Zusaetzliche Pflichten aus der Vergangenheit liegen noch auf dem Tisch.",
          "present": "Eine fremde Last kommt hinzu; verteile sie, statt sie schweigend zu tragen.",
          "future": "Rechne mit Mehrarbeit oder Folgen einer fremden Entscheidung und plane Reserve ein."
        },
        "temporal_rank": 5.63,
        "action": "draw2"
      }
    },
    "present": {
      "slot_label": "Gegenwart",
      "card": {
        "id": "green-0",
        "type": "number",
        "color": "green",
        "color_label": "Gruen",
        "label": "Gruen 0",
        "center_label": "Gruen 0",
        "glyph": "0",
        "subtitle": "Ursprung, Neubeginn und Leere.",
        "meaning": "Wachstum, Heilung, Harmonie und Natur. Ursprung, Neubeginn und Leere.",
        "position_meanings": {
          "past": "Ein leerer Ausgangspunkt oder radikaler Neubeginn praegt die heutige Lage.",
          "present": "Im Jetzt darf etwas auf null gesetzt und ohne Altlast neu begonnen werden.",
          "future": "Ein unbeschriebenes Feld entsteht; die erste Entscheidung bestimmt seine Richtung."
        },
        "temporal_rank": 0.04,
        "value": 0
      }
    },
    "future": {
      "slot_label": "Zukunft",
      "card": {
        "id": "blue-3",
        "type": "number",
        "color": "blue",
        "color_label": "Blau",
        "label": "Blau 3",
        "center_label": "Blau 3",
        "glyph": "3",
        "subtitle": "Kreativitaet, Ausdruck und Expansion.",
        "meaning": "Ruhe, Intuition, Kommunikation und innere Stimme. Kreativitaet, Ausdruck und Expansion.",
        "position_meanings": {
          "past": "Eine Idee wuchs, weil sie ausgesprochen und mit anderen geteilt wurde.",
          "present": "Improvisation und sichtbarer Ausdruck bringen Bewegung in die Lage.",
          "future": "Das Vorhaben waechst, sobald mehrere Impulse zu einem Muster verbunden werden."
        },
        "temporal_rank": 3.01,
        "value": 3
      }
    }
  },
  "reading_sections": [
    {
      "slot": "past",
      "title": "Vergangenheit - Gelb Zieh 2",
      "paragraphs": [
        "Die erste Spur liegt hinter euch, dort, wo alte Entscheidungen noch warm im Staub liegen.",
        "Freude, Intellekt, Chancen und Klarheit. Externe Last und auferlegte Belastung. Das klingt unter grellem Licht und scharfer Erkenntnis.",
        "Tiefenlesung: Zieh 2 zeigt Zusatzlast: etwas kommt von aussen oben drauf. Schatten: Fremde Last wird als eigene Schuld missverstanden. Hebel: Last aufteilen und klare Grenzen gegenueber Forderungen setzen.",
        "Signalstufe: instabile Balance. Farbwarnung: Klarheit kippt in Uebermut und blinde Selbstsicherheit. Gegenmittel: Fokus halten und Chancen nacheinander nutzen.",
        "Zusaetzliche Pflichten aus der Vergangenheit liegen noch auf dem Tisch."
      ]
    },
    {
      "slot": "present",
      "title": "Gegenwart - Gruen 0",
      "paragraphs": [
        "Die zweite Karte brennt im Jetzt, mitten in der Lage, die gerade ueber euch zusammenklappt.",
        "Wachstum, Heilung, Harmonie und Natur. Ursprung, Neubeginn und Leere. Das klingt zwischen Moos, Reparatur und zaeher Heilung.",
        "Tiefenlesung: Ein frueher Kern meldet sich: Ursprung, Bindung und alte Praegung. Schatten: Was klein begann, kann heute noch unbemerkt die Richtung diktieren. Hebel: Anfang sauber benennen, bevor neue Schritte geplant werden.",
        "Signalstufe: niedrige Hitze mit Nachhall. Farbwarnung: Heilung wird traege, wenn Konflikt nur zugedeckt wird. Gegenmittel: Reparatur mit Konsequenz statt blossem Trost.",
        "Im Jetzt darf etwas auf null gesetzt und ohne Altlast neu begonnen werden."
      ]
    },
    {
      "slot": "future",
      "title": "Zukunft - Blau 3",
      "paragraphs": [
        "Die dritte Karte zieht nach vorne, dorthin, wo die naechste Bewegung schon im Rauschen lauert.",
        "Ruhe, Intuition, Kommunikation und innere Stimme. Kreativitaet, Ausdruck und Expansion. Das klingt unter kaltem Funk und stillen Wasserlinien.",
        "Tiefenlesung: Mittelfeld-Energie: Bewegung, Reibung und laufende Neuordnung. Schatten: Zu viele parallele Reize zerstreuen Kraft und Zeit. Hebel: Eine Prioritaet waehlen und den Rest nachziehen.",
        "Signalstufe: niedrige Hitze mit Nachhall. Farbwarnung: Zu viel Distanz kippt in Schweigen und Vermeidung. Gegenmittel: Praezise Sprache und ruhiger Takt schaffen Orientierung.",
        "Das Vorhaben waechst, sobald mehrere Impulse zu einem Muster verbunden werden."
      ]
    },
    {
      "slot": "summary",
      "title": "Gesamtschau",
      "paragraphs": [
        "Die Linie zieht aus alten Resten Kraft. Gelb / Gruen / Blau zeigen eher Nachwirkung als Schock. Der Verlauf zieht vorwaerts in eine schaerfere Phase, deshalb zaehlt saubere Stabilisierung mehr als dramatische Wende.",
        "Vergangenheit -> Gegenwart: Der Druck nimmt deutlich ab. Der Modus wechselt zwischen Struktur und Ereignis, daher braucht es Anpassung im Tempo.",
        "Gegenwart -> Zukunft: Der Druck nimmt deutlich zu.",
        "Farbbild breit gestreut: Mehrere Motive konkurrieren gleichzeitig um Prioritaet. Gemischtes Feld: Struktur und Ausloeser greifen gleichzeitig ineinander. Grosse Spannweite zwischen den Slots: Reibung entsteht vor allem durch Tempo- und Intensitaetswechsel.",
        "Uno Future meldet damit keinen Trost, sondern eine Richtung. Der Rest liegt wie immer bei denen, die trotzdem weitermachen."
      ]
    }
  ],
  "reading_text": "Vergangenheit - Gelb Zieh 2\nDie erste Spur liegt hinter euch, dort, wo alte Entscheidungen noch warm im Staub liegen.\nFreude, Intellekt, Chancen und Klarheit. Externe Last und auferlegte Belastung. Das klingt unter grellem Licht und scharfer Erkenntnis.\nTiefenlesung: Zieh 2 zeigt Zusatzlast: etwas kommt von aussen oben drauf. Schatten: Fremde Last wird als eigene Schuld missverstanden. Hebel: Last aufteilen und klare Grenzen gegenueber Forderungen setzen.\nSignalstufe: instabile Balance. Farbwarnung: Klarheit kippt in Uebermut und blinde Selbstsicherheit. Gegenmittel: Fokus halten und Chancen nacheinander nutzen.\nZusaetzliche Pflichten aus der Vergangenheit liegen noch auf dem Tisch.\n\nGegenwart - Gruen 0\nDie zweite Karte brennt im Jetzt, mitten in der Lage, die gerade ueber euch zusammenklappt.\nWachstum, Heilung, Harmonie und Natur. Ursprung, Neubeginn und Leere. Das klingt zwischen Moos, Reparatur und zaeher Heilung.\nTiefenlesung: Ein frueher Kern meldet sich: Ursprung, Bindung und alte Praegung. Schatten: Was klein begann, kann heute noch unbemerkt die Richtung diktieren. Hebel: Anfang sauber benennen, bevor neue Schritte geplant werden.\nSignalstufe: niedrige Hitze mit Nachhall. Farbwarnung: Heilung wird traege, wenn Konflikt nur zugedeckt wird. Gegenmittel: Reparatur mit Konsequenz statt blossem Trost.\nIm Jetzt darf etwas auf null gesetzt und ohne Altlast neu begonnen werden.\n\nZukunft - Blau 3\nDie dritte Karte zieht nach vorne, dorthin, wo die naechste Bewegung schon im Rauschen lauert.\nRuhe, Intuition, Kommunikation und innere Stimme. Kreativitaet, Ausdruck und Expansion. Das klingt unter kaltem Funk und stillen Wasserlinien.\nTiefenlesung: Mittelfeld-Energie: Bewegung, Reibung und laufende Neuordnung. Schatten: Zu viele parallele Reize zerstreuen Kraft und Zeit. Hebel: Eine Prioritaet waehlen und den Rest nachziehen.\nSignalstufe: niedrige Hitze mit Nachhall. Farbwarnung: Zu viel Distanz kippt in Schweigen und Vermeidung. Gegenmittel: Praezise Sprache und ruhiger Takt schaffen Orientierung.\nDas Vorhaben waechst, sobald mehrere Impulse zu einem Muster verbunden werden.\n\nGesamtschau\nDie Linie zieht aus alten Resten Kraft. Gelb / Gruen / Blau zeigen eher Nachwirkung als Schock. Der Verlauf zieht vorwaerts in eine schaerfere Phase, deshalb zaehlt saubere Stabilisierung mehr als dramatische Wende.\nVergangenheit -> Gegenwart: Der Druck nimmt deutlich ab. Der Modus wechselt zwischen Struktur und Ereignis, daher braucht es Anpassung im Tempo.\nGegenwart -> Zukunft: Der Druck nimmt deutlich zu.\nFarbbild breit gestreut: Mehrere Motive konkurrieren gleichzeitig um Prioritaet. Gemischtes Feld: Struktur und Ausloeser greifen gleichzeitig ineinander. Grosse Spannweite zwischen den Slots: Reibung entsteht vor allem durch Tempo- und Intensitaetswechsel.\nUno Future meldet damit keinen Trost, sondern eine Richtung. Der Rest liegt wie immer bei denen, die trotzdem weitermachen."
}
```