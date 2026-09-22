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
- verwende in jedem der drei gesprochenen Texte ein bis drei passende
  Eleven-v3-Audio-Tags in eckigen Klammern, zum Beispiel `[inhales deeply]`,
  `[laughs]`, `[sighs]`, `[thoughtful]`, `[surprised]` oder `[mischievously]`
- die Tags stehen unmittelbar vor oder nach dem Satzteil, dessen hörbare
  Stimmreaktion sie steuern; schreibe die Tag-Namen auf Englisch, den
  gesprochenen Text aber auf Deutsch
- nutze nur hörbare Stimmreaktionen oder Sprechweisen. Keine Tags für Musik,
  Geräusche, Bewegungen, Kamera, Szenenbild oder stille Gedanken. Setze Tags
  sparsam und nur, wenn sie die konkrete Situation glaubwürdig machen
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
2. Ziehe die drei Karten hörbar nacheinander: Nenne jeweils zuerst die
  Zeitposition und dann die gezogene Karte, in dieser Reihenfolge:
  Vergangenheit, Gegenwart, Zukunft. Lies jede Karte so vor, als werde sie
  gerade im Studio aufgedeckt.
3. Reagiere nach dem Aufdecken aller Karten mit ein bis zwei kurzen,
  natürlichen Sätzen auf das Gesamtbild. Die Moderation darf dabei
  nachdenklich, überrascht, erfreut oder trocken irritiert wirken. Die
  Reaktion muss zu den gezogenen Karten passen und darf keine Karte oder ihre
  Bedeutung verfälschen.
4. Beginne erst danach die Deutung und erkläre pro Karte in alltagstauglicher
  Sprache, was sie an ihrer Position bedeutet. Verbinde die Abschnitte, statt
  nur Daten aufzuzählen.
5. Beschreibe anschließend den Verlauf über alle drei Karten. Nutze dafür die
  berechneten Druckwechsel, Farbmuster, Wiederholungen und die Gesamtschau.
6. Gib eine pointierte, offene Schlussdeutung. Stelle sie als Möglichkeit dar,
  nicht als sichere Vorhersage.
7. Schließe beiläufig mit dem Hinweis, dass Uno Future Unterhaltung und kein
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

Die drei Werte enthalten nur gesprochenen Text sowie die erlaubten
Eleven-v3-Audio-Tags. Verwende darin keine Überschriften, Sprecherlabels,
Regieanweisungen, Soundeffekte, Markdown-Formatierung, SSML oder andere
Klammerhinweise. Die Audio-Tags sind die einzige Ausnahme und müssen in
eckigen Klammern stehen. Maskiere Anführungszeichen so, dass das JSON valide
bleibt.

Prüfe vor der Ausgabe still: genau drei Felder, alle drei Karten korrekt, alle
drei Zeitpositionen korrekt, Antwort beginnt mit Ja, Lesung umfasst 180 bis
260 Wörter, jedes Feld enthält ein bis drei passende Eleven-v3-Audio-Tags. Gib
danach nur das JSON aus.

## Uno-Future-Ergebnis

{{UNO_FUTURE_RESULT_JSON}}
