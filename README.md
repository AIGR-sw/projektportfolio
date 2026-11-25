# Persönliches Projektportfolio für GitHub Pages

Öffne für den ersten Eindruck **docs/index.html** direkt im Browser. Die Startfassung enthält zwei fiktive Musterprojekte mit einer synthetischen Bauteilansicht und einem kurzen Signalfilm. Alle Schriften werden lokal vom Gerät geladen. Die Seite benötigt weder JavaScript noch einen Server.

## Personalisieren

Bearbeite Name, Überschrift und Einleitung in `profile.json`. Für das CV-Foto lege zum Beispiel `portrait.jpg` neben diese Datei und setze `portrait` auf diesen Dateinamen sowie `portrait_alt` auf eine kurze Beschreibung. Bei leerem Portraitfeld verwendet der Kopf das erste verfügbare Leitbild eines Projekts. Farben, Typografie und Abstände stehen in `style.css`.

## Projekt ergänzen

1. Starte Claude Code im jeweiligen Projekt und übergib **PROJEKTAUFTRAG.md** mit dem Auftrag «Erstelle anhand dieser Datei einen Portfolio-Entwurf für dieses Projekt.»
2. Prüfe Text, Bilder, Clips und Quellenlinks. Kopiere nur den geprüften Slug-Ordner aus dem Export nach `projects/`. Der Slug muss eindeutig sein. Bewahre private Vorarbeiten ausserhalb des Portfolio-Repositories auf.
3. Entferne vor deiner Bewerbung die beiden Musterordner `projects/sichtpruefung` und `projects/messsignal`, sobald die echten Beiträge bereit sind.
4. Führe im Stammordner `python3 build.py` aus (Windows: `py -3 build.py`). Nur Python 3.8+ wird benötigt. Der Generator erstellt `docs/` vollständig neu. Änderungen direkt in diesem Ausgabeordner werden beim nächsten Lauf ersetzt.
5. Öffne `docs/index.html`. Prüfe Sprungmarken, Bildlegenden und Videos, auch in einem schmalen Fenster. Jeder Beitrag ist später unter `https://BENUTZER.github.io/REPOSITORY/#slug` direkt erreichbar.

## GitHub Pages einrichten

Übernimm das entpackte Grundgerüst in ein eigenes GitHub-Repository, einschliesslich des generierten Ordners `docs/` und der Datei `docs/.nojekyll`. Wähle unter **Settings → Pages → Build and deployment → Source → Deploy from a branch** den Branch `main` und den Ordner `/docs`. Speichere die Einstellung. Bei späteren Änderungen auch den aktualisierten Ausgabeordner committen und pushen.

Verwende für Bewerbungen die von GitHub Pages angezeigte Website-Adresse. Der Onepager ist für öffentlich freigegebene Inhalte konzipiert und hat kein Login. Auch die Quellen eines öffentlichen Repositorys sind einsehbar.
