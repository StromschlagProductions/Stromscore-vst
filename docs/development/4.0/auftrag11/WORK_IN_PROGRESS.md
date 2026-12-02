# Auftrag 11 – gesicherte Zwischenstände; abgeschlossen

Vollständiger Auftrag liegt unter REQUEST.md; keine erneute Grundlagenforschung.
Basis74e7db5, Forschungscommit5fbb591. Nur develop/stromscore-4.0.

Umgesetzt, noch in gezielter Prüfung:
- CallOut-Timer behält modal gestapelten Eltern-Callout bei ComboBox-Popup.
- Custom-Dragentwurf wird während gedrückter Maus nicht vom Timer ersetzt;
  Drop schreibt nur den gewählten Punkt und prüft den Dokumentzustand.
- Scrollbare umgekehrt chronologische Merkliste mit Auswahl nach Material-ID,
  größere ZURÜCK-Schaltfläche, Namens-/Herkunftsanzeige, Raster und UTF-8-Texte.
- Neue getrennte Energie-/Phrasen-/Artikulationsziele, feste musikalische
  Hermite-Stützpunkte für sechs Gesten, stabile Pedal-/Kurzartikulationen.
  Geplante Motiv-/Linienfenster und harmonische Phrasengrenzen weiterverwendet;
  gebundene Fortsetzung ohne Phasenneunormierung. CC am tatsächlichen Einsatz.
- Ausgabeinitialisierung vor Note-on erst nach allen musikalischen Verbrauchern
  ordnen, damit Pop-Motivaufnahme keine verschobenen Ereignisindizes liest.

32/32 Vorher-/Nachher-Renderings: geordnete Noten, Notenenden, Velocity und
Ausgänge exakt gleich. Acht MIDI-A/B-Paare und 19 vollständige Rollenkurven
archiviert. Neue CC-Ausgabe tickgleich über 128/512 Samples; zwei bereits im
Referenzstand bestehende Sample-Rundungen von höchstens einem Sample dokumentiert.

Neuer Kerntest bestand bereits für acht Stile, Notenneutralität, Blockgrößen,
Transport und sechs Gestentypen. Aktueller abschließender Build läuft; danach
OS-Maus-GUItest (alle16 Kanäle/echte Popups/mehrere Timer während Drag), bestehende
gezielte Prozessor-/LIVE-Tests, vollständige A/B-Kurven und MIDI-Notenregressionen.
Tests/Revision11GuiTests.h verwendet echte OS-Mausereignisse (XTest/Windows user32).
Windows-Testbuild inklusive gezielter Tests und pluginval8 ausdrücklich beauftragt.
Keine komplette Linux-/Sanitizer-Abnahme. Kein Release/Tag.

Nachtrag: 17/17 lokale Funktionsprüfungen, kompletter OS-GUItest (alle16Kanäle,
zwei Themes/Skalierungen, mehrsekündiger Drag/Drop/ID-Stabilität) und9/9 echte
LIVE-Ende-zu-Ende-Gruppen bestanden. Die abschließende Bildkontrolle korrigiert
noch UTF-8 im Speicherstatustext und helle Checkboxfarbe. Windows-Abschluss offen.

Abschließender lokaler GUI-Lauf bestanden: Fokus explizit setzen, native Bewegung
50 ms vor Druck, 120-ms-Klickdauer und JUCE-250-ms-Menüschutz beachten. Ursprünglicher
Testlauf46962789380 deshalb vor Abschluss abgebrochen, kein Produktregressionsbefund.
Finale Screenshots zeigen korrekten UTF-8-Mittelpunkt und helle Checkboxen.
Alle8 gespeicherten A/B-Notenströme nochmals direkt aus ihren CSVs identisch geprüft.
Ausstehend: neuer gemeinsamer Windows-Lauf, Protokolle/Artefaktlink und Schlusscommit.

Gesicherter Tests-/Source-Stand0f1f580; Windows-Buildcommitf981bfa gepusht.
Abschließender Windows-Lauf46964661771 läuft (publish=false,dev_targeted).
Kein weiterer Runtime-Eingriff. Native-GUI-Prüfung mit finalem Treiber bestanden.

## Abschluss

Windows-Lauf46964661771 fürf981bfa vollständig erfolgreich:29/29 CTests,
9/9 LIVE-Gruppen, pluginval8,7/7 Paketprüfer und ZIP-Struktur/CRC/x64/Version.
Artefakt15654671372 vorhanden. Dauerhafte Originalprotokolle/Metadaten und
Ergebnis untervalidation/WINDOWS_*. Anleitung/Download in../TESTBUILD_11.md.
Zusätzlicher Cloud-Rückdownload: signierter Artefaktspeicher meldetForbidden;
keine zweite lokale Paketprüfung behauptet. CI-Paketprüfung und Upload bestätigt.
Keine weiteren musikalischen/GUI-Funktionen. Entwicklung beendet für Hörabnahme.
