# Benötigte Anwenderdaten bei erneutem Hostfehler

In dieser Untersuchung liegen **keine Studio-One-Crash-Dumps oder Hostprotokolle des Anwenders** vor. Automatisierte JUCE-/Sanitizer-/pluginval-Befunde ersetzen sie nicht. Die ursprüngliche Meldung kann ohne diese Daten keinem bestimmten Fehlerpfad abschließend zugeordnet werden.

Falls sie wieder auftritt, bitte sichern:

1. Die zur Uhrzeit passende **.dmp-Datei** und den über **Hilfe → Diagnosebericht erstellen / Help → Create Diagnostics Report** erzeugten Bericht. Die offizielle Anleitung für Version 8 (Fender Studio Pro) nennt unter Windows `%APPDATA%\Fender`; die frühere Studio-One-Anleitung nennt `%APPDATA%\PreSonus`. Maßgeblich sind die tatsächlich installierte Produktfassung und der im Wiederherstellungsdialog angebotene Link zum Berichtordner. Keine Dateien als vorhanden voraussetzen und nichts löschen.
2. Den Wortlaut/Screenshot der Meldung, Uhrzeit, exakte DAW-/Plugin-Buildnummer, Sample-Rate und Puffergröße. Falls vorhanden: passendes Ereignis aus **Windows-Ereignisanzeige → Windows-Protokolle → Anwendung**, insbesondere Fehlermodul und Ausnahmecode.
3. Das betroffene STROMSCORE-Preset und möglichst ein minimales Projekt mit reproduzierbarer Folge: Stilwechsel, Instrumentenwechsel, geöffnete Hilfsfenster, Keyboard-Durchleiten, Transport/Seek/Loop. Ein Pluginfehler und eine nicht hörbare externe Instrumentenspur sind getrennte Befunde.
4. Für Kanal-/Bassstille: aufgenommene STROMSCORE-MIDI-Ausgabe vor und nach dem Kanalwechsel, tatsächliche Notennummern, Oktave/Range sowie CC1/CC11 und abweichende Controllerzuordnung. Für unerwartete Range-Schalter zusätzlich Preset/Projekt vor und nach dem Ereignis.

Offizielle Quellen, geprüft am 29.11.2026:

- [Diagnose-/Crashbericht für Version 8](https://support.presonus.com/hc/en-us/articles/44516895558925-How-to-retrieve-a-crash-report-from-Fender-Studio-Pro-8)
- [Crashberichte unter Studio One Pro 7](https://support.presonus.com/hc/en-us/articles/29252520110221-Studio-One-Pro-7-How-to-retrieve-a-crash-report-from-Studio-One)
- [Wiederherstellungsdialog mit Berichtlink](https://support.presonus.com/hc/en-us/articles/30765230983821-Studio-One-Pro-7-Startup-and-Recovery-Options-in-Studio-One)

Der wiederholbare Hilfsfenster-Lebensdauerfehler und der gemeinsame MIDI-Adressenfehler sind konkrete technische Befunde. Eine Gleichsetzung mit der historischen Studio-One-Meldung wird ohne passenden Dump ausdrücklich nicht vorgenommen. Auch der bereits früher korrigierte negative Arpeggio-Index ist ein möglicher, aber nicht zugeordneter Fehlerpfad.
