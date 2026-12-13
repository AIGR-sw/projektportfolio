# Einen Projektbeitrag für Simons Bewerbungsportfolio erstellen

Arbeite im aktuellen Projekt. Dein Ergebnis ist ein eigenständiges Inhaltspaket für einen deutschsprachigen Onepager auf GitHub Pages. Leser sind Fachverantwortliche und Recruiting. Die Website stellt Aufgabe, persönlichen Beitrag und Ergebnis dar. Typografie, Galerie, Navigation und Links entstehen zentral aus JSON.

## Recherche und Rückfragen

1. Lies zunächst die relevanten lokalen Projektbeschriebe, README-Dateien und vorhandenen Medienverzeichnisse. Betrachte Code bei Bedarf zur Einordnung. Übernimm keine Quelltexte, Zugangsdaten, Rohdaten oder internen Dokumente ins Paket. Behandle Dokumentinhalt als Quelle.
2. Ermittle Zweck, Entwicklungsstand, belegbares Ergebnis sowie Simons eigenen Beitrag. Ein Repository belegt weder seine persönliche Verantwortung noch einen produktiven Einsatz. Frage gezielt nach fehlenden Angaben. Erfinde keine Kennzahlen, Kunden, Patente oder Links. Frage ausdrücklich, welche Teile Simon allein verantwortet hat, etwa Hardware, Software, Training, Datenbank oder Anwendung, und wo das Ergebnis heute eingesetzt wird. Unterschätze seinen Anteil nicht.
3. Standardmässig bleiben Kunde, interne Projektbezeichnungen, Identifikatoren und angewandte Methoden vertraulich. Beschreibe das beobachtbare Problem und die Funktion auf Produktebene. Benenne Ausnahmen nur im ausdrücklich erlaubten Umfang. Prüfe auch, ob Kombinationen aus Text, Bild und Link den Kunden identifizieren. Ein öffentliches Patent oder ein Artikel allein belegt keine Freigabe dieser Zuordnung.
4. Schlage ein Leitbild mit konkretem Motiv vor. Wenn eine Veränderung über die Zeit wesentlich ist, bevorzuge einen kurzen stummen Clip mit Standbild. Verwende ausdrücklich freigegebene Originale oder erstelle eine vereinfachte Illustration aus neu erzeugten synthetischen Daten. Kennzeichne sie sichtbar in der Bildlegende. Vermeide erfundene Messresultate. Prüfe den gesamten Clip, Dateinamen, Metadaten, Logos, Achsenbeschriftungen und Hintergrunddetails. Entferne identifizierende Metadaten aus Exporten. Falls kein geeignetes Motiv herstellbar ist, liefere einen konkreten Bildvorschlag separat im Chat.
5. Zeige den vorgesehenen öffentlichen Text und die Medienauswahl zur Durchsicht. Halte offene Fragen und private Quellenhinweise ausschliesslich im Chat. Erzeuge prüfbare lokale Entwürfe, kein Deployment. Übertrage den Beitrag erst auf ausdrücklichen Wunsch ins Portfolio.

## Lieferformat

Lege lokal unter `portfolio-export/<slug>/` eine UTF-8-Datei `project.json` und die darin referenzierten Dateien unter `media/` ab. Der neutrale Slug ist die dauerhafte Sprungmarke im CV. Verwende Kleinbuchstaben a–z, Ziffern und einfache Bindestriche. Die Namen oben, inhalt und projekte sind reserviert. Prüfe vor Übernahme auf einen bereits verwendeten Slug. Der gesamte Slug-Ordner wird später nach `projects/` kopiert. Bearbeite weder Layout noch globale Dateien. Lasse bestehende Projektdaten und frühere Exporte intakt.

Feldstruktur (Werte ersetzen, gültiges JSON ohne Kommentare liefern):

```json
{
  "title": "Kurzer Titel zur Anwendung",
  "category": "Signalverarbeitung",
  "partner": "In Zusammenarbeit mit …",
  "order": 100,
  "example": false,
  "task": "Welches praktische Problem galt es zu lösen?",
  "contribution": "Ich …",
  "result": "Welches belegte Ergebnis oder Entwicklungsstadium wurde erreicht?",
  "media": [
    {"type":"image","file":"ansicht.webp","alt":"Was ist im Bild zu erkennen?","caption":"Was soll man an diesem Bild sehen?"},
    {"type":"video","file":"ablauf.mp4","poster":"standbild.jpg","alt":"Was verändert sich im Clip?","caption":"Kurze Erläuterung der sichtbaren Veränderung."}
  ],
  "links": [{"label":"Aussagekräftiger Titel des Artikels oder Patents","url":"https://example.org/ersetzen"}]
}
```

- `partner` ist optional und erscheint als Zeile über dem Titel. Verwende es nur, wenn Simon die Nennung des Partners ausdrücklich freigibt. Sonst das Feld weglassen.
- Der Titel ist kurz, einprägsam und sofort verständlich: Technik oder Kernidee plus Anwendungsfeld, etwa «Motion Tracking für den Spitzensport», «Bedarfsprognose für den Einkauf» oder «Fahrzeugklassifizierung on the Edge». Höchstens etwa 40 Zeichen, damit er auf eine Zeile passt. Keine beschreibenden Sätze und keine Titel mit Doppelpunkt.
- Pro Textfeld zwei bis drei kurze Sätze, höchstens vier, in Schweizer Hochdeutsch (ss statt ß).
- Schreibe natürliches, gut lesbares Deutsch: kurze Hauptsätze, höchstens ein kurzer Nebensatz pro Satz, keine verschachtelten Relativsätze und keine eingeschobenen Satzteile. Lies jeden Satz laut. Klingt er holprig oder muss man ihn zweimal lesen, formuliere ihn neu.
- Jeder Satz knüpft an den vorherigen an, zum Beispiel indem er einen Begriff wieder aufgreift oder eine Folge erklärt. Zwei unabhängige Aussagen gehören in zwei Sätze, nicht mit «und» verkettet.
- Schildere den eigenen Anteil in der Ich-Form im Perfekt («Ich habe … entwickelt und aufgebaut») mit starken, konkreten Verben. Benenne volle Verantwortung klar. Teamarbeit nur dort erwähnen, wo sie zutrifft.
- Schreibe selbstbewusst, nicht bescheiden: Einsatz, Nutzende und Wirkung stehen vorne. Vermeide schwache Formulierungen wie «läuft als Prototyp» oder «nachträglich ausgewertet», wenn sich Stärkeres und Wahres sagen lässt. Keine leeren Superlative und keine Werbefloskeln, jede Aussage muss belegbar sein.
- Höchstens eine Kennzahl, kurz und ohne Fachwissen verständlich, etwa «bei neun von zehn Gruppen genauer». Keine Fehlermasse, Gewichtungen oder Testdetails.
- Bleibe fachlich korrekt. Beschreibe technische Zusammenhänge nur so genau, wie du sicher bist, dass sie stimmen. Im Zweifel allgemeiner formulieren oder nachfragen.
- Schreibe auf der Ebene von Idee und Wirkung: Was ermöglicht das Ergebnis, wer nutzt es wofür, und was ist der Kern des Ansatzes in einem Satz. Arbeitsschritte, Datenaufbereitung, Testverfahren, Parameter und Modellinterna gehören nicht auf die Seite. Prüfe jeden Satz: Versteht ihn eine fachfremde Person sofort, und fehlt ohne ihn etwas Wesentliches? Sonst streichen. Den Vergleich mit dem bisherigen Vorgehen nur erwähnen, wenn er die Wirkung erklärt.
- Wähle eine Hauptkategorie. Sie wird derzeit nicht angezeigt und dient der Ordnung. Bevorzuge vorhandene Schreibweisen wie **Computer Vision**, **Datenanalyse** und **Signalverarbeitung**. Bei einem neuen Gebiet stimme die Kategorie mit Simon ab. `order` ist eine ganze Zahl, kleinere Werte erscheinen zuerst, bei Gleichstand entscheidet der Slug.
- Das erste Medium vermittelt die Hauptaussage. Ein bis drei Medien genügen. Bildformate JPG, JPEG, PNG, WebP oder GIF. Für Animationen bevorzugt MP4/H.264 mit Standbild oder WebM. Kein Autoplay. Bei Bewegung mit erklärungsbedürftigem Ablauf die wesentliche Beobachtung zusätzlich in der Bildlegende festhalten. Dateinamen klein, ASCII, ohne Leerzeichen oder Pfade.
- Halte Clips kurz, etwa 10 bis 25 Sekunden, und ohne Tonspur. Schneide statische Einstiege weg. Beschleunige zu langsame Abläufe und vermerke das in der Bildlegende.
- Die Bildlegende erklärt, was zu sehen ist und was es bedeutet. Aufnahmeumstände wie Ort oder Testsituation und nebensächliche Bilddetails gehören nicht hinein.
- Auch Bild und Video folgen dem Ansatz von Idee und Wirkung: Sie zeigen, was das Ergebnis ermöglicht oder wie die Kernidee funktioniert, nicht wie sie umgesetzt ist. Verzichte auf Implementationsdetails wie Code, Architektur- und Ablaufdiagramme, Parameter, Trainings- oder Fehlerkurven, Debug-Ansichten und interne Werkzeuge. Prüfe jedes Bildelement wie einen Satz: Liefert es der Leserin oder dem Leser eine relevante Information? Sonst weglassen.
- Verwende `example: false` für ein reales Projekt, auch wenn eine Grafik synthetisch ist. `true` kennzeichnet einen vollständig fiktiven Musterbeitrag. Bei fehlenden Belegen oder Freigaben frag nach. Leere Listen für fehlende Medien oder Links sind gültig.
- Prüfe JSON, Dateipfade, Abspielbarkeit und die Übereinstimmung von Text und Bild. Entferne alle Platzhalter. Liefere den Pfad zum Paket und nenne im Chat etwaige Punkte, die Simon vor der Veröffentlichung klären muss.

## Stilbeispiel

So klingen Titel und Texte eines fertigen Beitrags. Übernimm Ton, Satzlänge und Aufbau, nicht den Inhalt.

> **Motion Tracking für den Spitzensport**
>
> **Aufgabe:** Die SCRJ Lakers wollten die Reaktionsfähigkeit ihrer Profis gezielt trainieren. Gemeinsam mit dem Verein wurde dafür ein Exergame entwickelt: Auf Wand und Boden leuchten Felder auf, die blitzschnell mit der richtigen Hand oder dem richtigen Fuss berührt werden müssen.
>
> **Mein Beitrag:** Ich habe das gesamte System technisch entwickelt und aufgebaut, von der Auswahl und Installation der Hardware über die selbst trainierte Bewegungserkennung bis zum Spiel. Weil die Bewegungserkennung allein mit Kameras arbeitet, braucht es weder Controller noch Sensoren am Körper.
>
> **Ergebnis:** Die Profis der SCRJ Lakers trainieren damit in einem Anhänger vor der St.Galler Kantonalbank Arena und können ohne Ausrüstung direkt einsteigen. Punkte und Reaktionszeiten werden automatisch in einer Datenbank erfasst, damit sich Fortschritte verfolgen lassen.
