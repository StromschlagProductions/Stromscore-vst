# STROMSCORE 4.2 – Prüfung und Grenzen

Der Anwender hat **38851cb** hinsichtlich Musik, Performance, MIDI-Mitschnitt und RADIO in Studio One positiv abgenommen. Die Veröffentlichung erhält diesen Produktcode vollständig. Source, Daten, Werkzeuge, CMake und VERSION sind objektidentisch; die vorhandene Release-Konfiguration entfernt das DEV-Suffix. [Quellennachweis](releases/4.2-validation/FINAL_SOURCE_PROVENANCE.json).

## Vollständige reguläre Freigabe

Qualifikationscommit: **afef77ccd21ae537d2552ee79de70a8bebae0bb6**.

| Bereich | Ergebnis | Nachweis |
| --- | --- | --- |
| Windows x64, vollständige Regressionen | 160/160 bestanden | [Windows 49037191971](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/49037191971) |
| pluginval | Strictness 8, vollständiger SUCCESS, Exitcode 0 | [Rohprotokolle](releases/4.2-validation/final/pluginval.zip) |
| Windows-Paket | sichere Struktur, CRC, AMD64, VST3-/native Version 4.2, SHA256 bestanden | [Paketnachweis](releases/4.2-validation/final/WINDOWS_PACKAGE.json) |
| Linux, tatsächlicher Plugin-Prozessor Release | 55/55, keine Fehler oder ausgelassenen Fälle | [Linux 49037191792](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/49037191792) |
| Linux, tatsächlicher Prozessor ASan/UBSan | 55/55, keine Fehler oder ausgelassenen Fälle | [vollständige Rohdaten](releases/4.2-validation/final/Processor-results-ASan-UBSan.zip) |
| Kern-/Regressionstests ASan/UBSan | 127/127, acht disjunkte Gruppen, keine Fehler oder ausgelassenen Fälle | [vollständige Ausführungen](releases/4.2-validation/COMPLETE_CORE.json) |

Die 127 Kernfälle wurden vollständig im Lauf 49028910566 ausgeführt. Die letzte Gruppe benötigte rund eine Stunde. Nach reiner Desktop-Testpflege werden diese gültigen Ergebnisse wiederverwendet: exakt identische ENGINE_ONLY-Eingaben, gleicher Compiler und Flags, unveränderte Referenzdaten, bekannte SHA256 der Belege, aktuelle und ursprüngliche Zuweisung sowie alle tatsächlichen JUnit-Fälle deckungsgleich. In 49037191792 bestehen alle acht Gültigkeitsprüfungen; kein erneuter Kernlauf wird behauptet. [Belege je Gruppe](releases/4.2-validation/final/CORE_ARTIFACTS.json), [Linux-Freigabe](releases/4.2-validation/final/LINUX_APPROVAL.json), [geprüfte Eingabedifferenz](releases/4.2-validation/REVIEWED_CORE_INPUT_DIFF.json). Die einmalige Wiederverwendung ist auf die konkret geprüfte Revision begrenzt; spätere Stände führen die vollständigen Tests aus.

Beide 55er-Prozessorläufe und der 160er-Windows-Lauf wurden frisch vollständig ausgeführt. Kein registrierter Fall wurde abgeschwächt oder deaktiviert. Gültige Nachweise werden nicht nur wegen Release-Textänderungen wiederholt. Das qualifizierte Windows-ZIP wird unverändert veröffentlicht.

## Testpflege und Oberfläche

Die Tooltip-Desktopfixture stellte nach einem Persistenz-Hilfsprozess den erforderlichen Vordergrundzustand nicht zuverlässig her. Sie prüft nun zusätzlich echten Vordergrund-, Maus-, Modal- und nativen X11-Fokuszustand. Die ursprüngliche Tooltipfunktion, Assertions und Zeitgrenzen bleiben erhalten. Keine Runtime-/GUI-Korrektur. Alle endgültigen Tests bestehen in beiden Themes. Fehlversuche bleiben unverändert archiviert und zählen nicht als Erfolge. [Details](releases/4.2-validation/TOOLTIP_TEST.md).

Sieben tatsächliche Windows-Oberflächenbilder wurden mit Version 4.2 neu erzeugt; Hell und Dunkel visuell geprüft. Screenshot-Lauf 49025367713 erfolgreich, [Manifest](screenshots.json). Keine gestalterische Produktänderung.

## Wiederverwendete musikalische und funktionale Nachweise

- 157 geordnete tatsächliche Prozessor-MIDI-/CC-Vergleiche zu 68df0d9 und 36 Exportvergleiche bytegleich, 15 gezielte Windows-Tests und echter LIVE-Test: [RADIO-Bericht](development/4.2/radio/ABSCHLUSS.md).
- RADIO: 48-Minuten-Läufe für X-MAS/Morricone/Rotation, alle elf Stile, Paketprüfung und pluginval Strictness 8.
- [Stilwechselhäufigkeit](development/4.2/radio-frequency/BERICHT.md): sieben Frequenzen über je 10000 Takte, ASan/UBSan, drei achtstündige exakte XYZ-Vergleiche ohne Rotation, Projektzustand, GUI, 6/6 gezielte Windows-Tests. Windows 49023601265, Produktstand 38851cb, erfolgreich.

## Öffentliche Veröffentlichung geprüft

Der offizielle [Veröffentlichungslauf 49041810462](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/49041810462) hat das Paket aus denselben Produktquellen erneut erstellt und vollständig geprüft: 160/160 Windows-Tests, pluginval Strictness 8, Version, ZIP und Prüfsumme bestanden. Die erfolgreiche vollständige Linux-Freigabe wurde korrekt wiederverwendet. Release-Commit: **528dda4742e65e35566fd03a854530fd886af286**.

v4.2 ist öffentlich, stabil und als neuestes Release veröffentlicht. ZIP und Prüfsumme wurden anschließend ohne Anmeldung über ihre öffentlichen Downloadadressen geladen (je HTTP 200). Tatsächliche SHA256, API-Digests, sichere ZIP-Struktur/CRC, Windows AMD64 und VST3-Version 4.2 stimmen. Endgültige veröffentlichte ZIP-SHA256:

`3bddf81ee4ee7bde1069045431dfefd9555c5c4112eb82dfaa5510bc757622fb`

Alle 23 vorherigen Releases samt vorhandenen Asset-IDs und Digests bleiben erhalten. [Öffentlicher Abschlussnachweis](releases/4.2-validation/PUBLICATION.json), [vollständiges Veröffentlichungsprotokoll](releases/4.2-validation/final/official-publish.log.gz). Der frühere Paketnachweis in der Tabelle dokumentiert den Qualifikationsbau; maßgeblich für den veröffentlichten Download ist die oben genannte abschließend geprüfte Prüfsumme.

## Bekannte Grenzen

Bestehende seltene Kaltstartspitzen wurden nicht beseitigt oder verdeckt. RADIO plant außerhalb des Audiothreads und benötigt Host-Verarbeitung sowie einen arbeitenden Nachrichten-Thread. Kein allgemeiner Hardware-Echtzeitnachweis. [Messwerte und Grenzen](development/4.2/radio/ABSCHLUSS.md).

Mitschnitt im RAM mit begrenzter Kapazität; rechtzeitig exportieren. Keine Audioaufnahme. MIDI-Dateien bilden Samplezeit über Ticks/Tempo ab. Take-Wiedergabe im Stillstand bleibt hinsichtlich der MIDI-Weitergabe hostabhängig.

Vorherige Releases bleiben erhalten. Keine Homepage-Änderung, keine Aufnahme ins Gesamtbundle.
