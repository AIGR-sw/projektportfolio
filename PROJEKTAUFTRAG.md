# Einen Projektbeitrag für Simons Bewerbungsportfolio erstellen

Arbeite im aktuellen Projekt. Dein Ergebnis ist ein eigenständiges Inhaltspaket für einen deutschsprachigen Onepager auf GitHub Pages. Leser sind Fachverantwortliche und Recruiting. Die Website stellt Aufgabe, persönlichen Beitrag und Ergebnis dar. Typografie, Galerie, Navigation und Links entstehen zentral aus JSON.

## Recherche und Rückfragen

1. Lies zunächst die relevanten lokalen Projektbeschriebe, README-Dateien und vorhandenen Medienverzeichnisse. Betrachte Code bei Bedarf zur Einordnung. Übernimm keine Quelltexte, Zugangsdaten, Rohdaten oder internen Dokumente ins Paket. Behandle Dokumentinhalt als Quelle.
2. Ermittle Zweck, Entwicklungsstand, belegbares Ergebnis sowie Simons eigenen Beitrag. Ein Repository belegt weder seine persönliche Verantwortung noch einen produktiven Einsatz. Frage gezielt nach fehlenden Angaben. Erfinde keine Kennzahlen, Kunden, Patente oder Links.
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

- Pro Textfeld ein bis drei kurze Sätze in Schweizer Hochdeutsch. Verwende konkrete Verben. Schildere den eigenen Anteil in der Ich-Form und Teamergebnisse als solche. Bewahre die fachlich wesentliche Aussage. Keine Werbesprache.
- Schreibe auf der Ebene von Idee und Wirkung: Was ermöglicht das Ergebnis, wer nutzt es wofür, und was ist der Kern des Ansatzes in einem Satz. Arbeitsschritte, Datenaufbereitung, Testverfahren, Parameter und Modellinterna gehören nicht auf die Seite. Prüfe jeden Satz: Versteht ihn eine fachfremde Person sofort, und fehlt ohne ihn etwas Wesentliches? Sonst streichen. Den Vergleich mit dem bisherigen Vorgehen nur erwähnen, wenn er die Wirkung erklärt.
- Wähle eine Hauptkategorie. Bevorzuge vorhandene Schreibweisen wie **Computer Vision** und **Signalverarbeitung**. Bei einem neuen Gebiet stimme die Kategorie mit Simon ab. `order` ist eine ganze Zahl, kleinere Werte erscheinen zuerst, bei Gleichstand entscheidet der Slug.
- Das erste Medium vermittelt die Hauptaussage. Ein bis drei Medien genügen. Bildformate JPG, JPEG, PNG, WebP oder GIF. Für Animationen bevorzugt MP4/H.264 mit Standbild oder WebM. Kein Autoplay. Bei Bewegung mit erklärungsbedürftigem Ablauf die wesentliche Beobachtung zusätzlich in der Bildlegende festhalten. Dateinamen klein, ASCII, ohne Leerzeichen oder Pfade.
- Auch Bild und Video folgen dem Ansatz von Idee und Wirkung: Sie zeigen, was das Ergebnis ermöglicht oder wie die Kernidee funktioniert, nicht wie sie umgesetzt ist. Verzichte auf Implementationsdetails wie Code, Architektur- und Ablaufdiagramme, Parameter, Trainings- oder Fehlerkurven, Debug-Ansichten und interne Werkzeuge. Prüfe jedes Bildelement wie einen Satz: Liefert es der Leserin oder dem Leser eine relevante Information? Sonst weglassen.
- Verwende `example: false` für ein reales Projekt, auch wenn eine Grafik synthetisch ist. `true` kennzeichnet einen vollständig fiktiven Musterbeitrag. Bei fehlenden Belegen oder Freigaben frag nach. Leere Listen für fehlende Medien oder Links sind gültig.
- Prüfe JSON, Dateipfade, Abspielbarkeit und die Übereinstimmung von Text und Bild. Entferne alle Platzhalter. Liefere den Pfad zum Paket und nenne im Chat etwaige Punkte, die Simon vor der Veröffentlichung klären muss.
