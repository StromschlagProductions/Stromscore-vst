# STROMSCORE 4.1 – The Musical Painter: Entwicklungs- und Vergleichsbericht

## Grundlage und Produktgrenze

Der neue Branch `develop/musical-painter-4.1` beginnt unmittelbar bei **600748dc9e5523583a2e1b0a39c8902a7665eb14**. Kein Rückbau der Fünfer-Version und keine Übernahme ihrer vollständigen Commits. Die elf Stilprofile und CUSTOM, neun musikalischen MIDI-Ausgänge und Drums sind die ursprüngliche Vierer-Architektur. Piano, zusätzliches Blech, Palettensteuerung, Artikulations-/Keyswitch-Verwaltung und Instrumentenprofile sind nicht enthalten.

Die unveränderte Referenz ist zusätzlich unter `archive/base-orchestra-accepted-600748d` gesichert. Die eingestellte 5.0-Entwicklung bleibt vollständig auf `archive/oc-paused-20261209-056b185` erhalten; der direkte vorherige Bestandssicherungsnachweis einschließlich Diagnosewerkzeugen und Rohdaten auf `research/base-orchestra-preservation-5.0` bis 87fc2b33. Das offizielle Release 4.0, Homepage und Tags bleiben unberührt.

## Getrennte Umsetzung

| Commit | Inhalt und Prüfschranke |
|---|---|
| 7ccb98b9 | Unveränderter Auftrag und Abgrenzung, direkt auf 600748d. |
| 52374899 | Nur Version/Produkttext und kompakte ursprüngliche Oberfläche. Sämtliche 1.649 tatsächlichen Prozessorfälle vollständig MIDI-/CC-identisch, einschließlich der alten Fehler. |
| 92c75d9b | A01: RISS als zusätzliche musikalische Geste ersetzt keine gültige lange Fläche. |
| c0487113 | A02: Unabhängiger logischer Notenanspruch für RISS; physisch identische Töne bleiben bis zum Ende des letzten Besitzers bestehen. Getrennter voller RISS-Vergleich. |
| 1d73f5bd | Nur einzeln nachgewiesene lokale A03-Korrekturen. U01-verursachende Umordnung ausdrücklich ausgeschlossen. |
| a2358685 | Gesicherte RISS-Messdaten, gezielte Windows-Prüfinventur und integrierter DEV-Build. Laufzeitquellen unverändert gegenüber 1d73f5bd. |

Keine Kataloge, Auswahlgewichte, musikalischen Wahrscheinlichkeiten, Aktivierungsschwellen, Zeitbasis, Sequencer-Phasenmodelle oder Motivtransformationen geändert. LIVE verwendet denselben Kommunikationsvertrag; ausschließlich der angezeigte Produktversionstext ist 4.1 DEV. Die bestehende VST3-Identität, Parameterkennungen und Vierer-Zustandsformate bleiben erhalten. Neue 5.0-spezifische Zustände sind kein Importziel.

## Kompakte Oberfläche

Originale Vierer-Oberfläche mit tatsächlich kleinerer Grundhöhe: 600 logische Pixel eingeklappt, 660 ausgeklappt; Fensterbreite unverändert 1200, XY-Feld unverändert 208 × 208. Alle sechs Instrumentenfelder sind gleich hoch (220). SZENE / FAHRT ist standardmäßig eingeklappt; die persönliche Einstellung bleibt instanzübergreifend erhalten. Die vorhandenen Projektparameter für Aufbau, Fahrt und Szenenlänge werden dadurch nicht verändert. „Szene beenden“ bleibt auch eingeklappt direkt erreichbar. Instrumenten-Mute/Solo/Aktivität bleiben jeweils einmal am Instrument; Drums erhalten dieselbe kompakte Darstellung in der Szenenkopfzeile.

Drum- und CUSTOM-Ansicht sowie die integrierte Hilfe bleiben zugänglich. Es gibt keine zusätzliche Instrumentenseite. Beide Themes wurden tatsächlich in 1200, 960 und 600 Pixel Breite gerendert und visuell geprüft; Screenshots unter [screenshots](screenshots), Details unter [GUI.md](GUI.md). Die automatisierte GUI-Prüfung kontrolliert zusätzlich Parameterunveränderlichkeit beim Falten und Wiederherstellung der persönlichen Ansicht.

## Nachgewiesene musikalische Korrekturen

A01 verhindert, dass RISS über die kurze Fläche den allgemeinen Auto-Kurz/Lang-Ablöser auslöst. A02 trennt normale Akkordansprüche von unabhängigen Einwürfen. RISS-Töne werden nicht mehr sofort von der anschließenden Akkordbereinigung entfernt oder in das normale Akkordgedächtnis aufgenommen. Tonhöhen, Velocitykurve, Einsätze, Häufigkeit, Doppelstöße und geplante Gate-Dauern bleiben gleich. Hörbar werden längere Einwürfe und die bereits vorgesehene darunterliegende lange Fläche. Ein körperlich gemeinsamer MIDI-Ton erhält keinen zweiten widersprüchlichen Note-off.

Der isolierte A01/A02-Stand wurde aus seinen eigenen vollständigen Produktquellen gebaut, nicht aus der späteren Endbibliothek. Von 1.649 Fällen bleiben 1.271 vollständig bytegleich; 378 besitzen nachvollziehbare RISS-Folgen. Null-Längen-Gates sinken dabei von 3.515 auf 288. Alle 1.649 Harmonieverläufe bleiben identisch. [A01](A01.md), [A02](A02.md), [isolierte Rohaufnahmen](validation/riss/changed).

A03 wird nicht pauschal übertragen. Die 15 zuvor verbliebenen Null-Gates wurden in acht natürlichen Vierer-Verläufen diagnostiziert; die offline aufgezeichneten Noten-/Zeit-/Velocity-Multimengen entsprechen 8/8 den tatsächlichen 600748d-Prozessoraufnahmen. Drei konkrete Ursachen werden lokal behoben:

- Barry: Der zusätzliche kurze KB-Puls des vorhandenen BassPedal darf den ausdrücklich vorgesehenen liegenden LB nicht als vermeintlichen Auto-Spielweisenwechsel beenden. Keine neue Figur oder Aktivierungsschwelle. Hörbar bleibt der vorhandene Liegeton unter seinen Pulsen erhalten.
- Neutral: Der normale Vordergrund-Revoicer erzeugt am bereits geplanten Beginn einer freien Gegenstimmen-Atempause keinen sofort wieder gelöschten Ersatzanschlag.
- Herrmann: Bei einem bekannten Seek-/Loop-Ziel wird der vorhandene harmonische Schichtplan vor seiner Chase-Rekonstruktion aktualisiert. Ein Ton aus dem alten Zielplan wird nicht mehr unmittelbar angeschlagen und wieder entfernt. Kalte neue Aufführungen behalten ihre ursprüngliche Vorbereitung.

Zusätzlich bleibt eigenständiges Sequenz-/Ereignismaterial seinem eigenen Verbraucher zugeordnet, auch wenn keine harmonische Schichtstrategie aktiv ist. Es wird nicht zusätzlich vom regulären Morph-Vordergrundpfad umgeformt. Die eigentlichen Quellenprüfungen bleiben erhalten.

## U01 und bewusst zurückgestellte alte Fehler

Die breite A03-Umordnung der Vordergrundvorbereitung erzeugt auch ohne Orchestral Colours auf einer privaten 600748d-Kopie die unerwünschte Goldsmith-LF-Zwischenartikulation: bei q76 MIDI38/57/62 mit Velocity81, nach256 Samples neu mit Velocity88. Diese Umordnung und die daran gekoppelte spätere pauschale Dialogprüfung sind ausgeschlossen. **Der vollständige tatsächliche MIDI-/CC-Strom des U01-Kontrollfalls bleibt bytegleich zur Goldreferenz.** Der gezielte Test schützt zusätzlich den vollständigen ursprünglichen LF-Strom.

Nicht behauptet wird, dass die ursprüngliche Engine damit frei von Null-Gates ist: Im Endvergleich verbleiben **271 bereits in 600748d vorhandene Vordergrund-Null-Gates** (260 Gegenstimme, 11 Hauptmelodie). Sie sind einzeln in [REMAINING_NULL_GATES.json](REMAINING_NULL_GATES.json) aufgeführt und ausdrücklich zurückgestellt. Kein neuer Null-Gate-Fall entsteht. Eine spätere lokale Korrektur benötigt einen eigenen Nachweis ohne U01-Nebenwirkung. Keine allgemeine Mindestnotendauer, keine musikalische Nachfilterung und keine pauschale Ausführungsumordnung.

Nicht übertragen wurden auch Piano-/Blech-Übergaben und frühe Kurz-Schichtbass-Änderungen ohne eigenen Fehlernachweis im Vierer-Produktionspfad. Die ausführlichen Ursachen und isolierten Versuche stehen in [A03_SCOPE.md](A03_SCOPE.md).

## Direkte musikalische Bestandssicherung

Die vorhandenen 1.649 Eingaben wurden unverändert wiederverwendet; lediglich lokale Dateipfade zu drei byteidentischen gespeicherten CUSTOM-Feldern wurden angepasst. Gleiche Seeds, Parameter, Transportverläufe und tatsächliche Prozessoraufnahme, keine reine Auswahlstatistik. Elf Profile und CUSTOM, statische und bewegte XY-Pfade, UNRUHE, manuelle Vorgaben, eingeschränkte Register, Transport, Verfügbarkeit und reale Exporte sind enthalten. Die Quell- und Binärprüfsummen sowie Buildrezepte sind je Stufe archiviert.

| Messgröße | Ergebnis |
|---|---:|
| Nur GUI/Version: vollständiger MIDI-/CC-Strom gleich | 1.649 / 1.649 |
| Endstand: identischer vollständiger MIDI-/CC-Strom | 1.260 / 1.649 |
| Endstand: identische Notenzeit/Tonhöhe/Velocity | 1.276 / 1.649 |
| Identische beobachtete Harmonieverläufe | 1.649 / 1.649 |
| Identische dichte Materialauswahl | 84.150 / 84.150 |
| Fälle mit isolierten RISS-Folgen | 378 |
| Zusätzliche A03-Fälle gegenüber isoliertem RISS | 13 |
| Unerklärte Abweichungen | 0 |
| Unbalancierte physische Noten | 0 |
| Neue Null-Gates | 0 |
| Null-Gates vorher / nach RISS / Endstand | 3.515 / 288 / 271 |
| Tatsächliche MIDI-Exportdateien | 36; davon 30 bytegleich |

Die 389 veränderten Endfälle bestehen aus den 378 RISS-Fällen und 13 lokalen A03-Fällen mit zwei Überschneidungen. Jede Abweichung ist pro Fall in [CLASSIFICATION.json](CLASSIFICATION.json) zugeordnet. A03 gegenüber dem bereits korrigierten RISS-Stand betrifft ausschließlich sieben Barry-Bassfälle auf Kanal3, vier Dark-Synth-Quellenfälle auf Kanal5/8/9, einen Herrmann-Seek auf Kanal3 und die Neutral-Atempause auf Kanal8. [A03_ACTUAL_DELTAS.json](A03_ACTUAL_DELTAS.json) enthält die vollständigen zusätzlichen und entfallenen samplegenauen Ereignisse. Die Änderungen tatsächlich klingender Besitzer verändern gegebenenfalls auch deren regulär abgeleitete CC-Ausgabe; das CC-Modell selbst bleibt unverändert.

[PROFILE_COMPARISON.csv](PROFILE_COMPARISON.csv) weist jedes Profil separat aus. Das Materialauswahlraster ist nicht durch neue Anker oder Auswahlgewichte verändert: gleicher SHA256 `9314060bbc3d92e3db94499b7a332679992b1c7e76beffa110afb9efd56d7677`. [GRID_FINAL.json](validation/GRID_FINAL.json).

Die 36 Exportdateien stammen aus dem wirklichen Prozessor-Export; ihre individuellen Prüfsummen stehen in [EXPORT_COMPARISON.json](EXPORT_COMPARISON.json). Sieben zusätzliche zusammenhängende [MIDI-A/B-Paare](listening/README.md) erlauben das Anhören der kausalen Unterschiede. Die vollständigen finalen Rohaufnahmen stehen unter [validation/final/recordings](validation/final/recordings). Diese endliche Testmenge ersetzt keine akustische Anwenderabnahme, belegt aber die beschriebenen tatsächlichen Eingaben und Ausgaben direkt.

## Technische Abnahme

Die abgeschlossenen technischen Einzelresultate, Performance-Grenzen und der endgültige Windows-Paketnachweis werden in [VALIDATION.md](VALIDATION.md) festgehalten. Laufzeitquellen werden für diese Dokumentation nicht nachträglich verändert. Die vorherige technische Freigabe einzelner 5.0-Pfade wird nicht als Ersatz für den direkten Vierer-Vergleich verwendet.

## Bewusst verbleibende Grenzen

Die 271 oben dokumentierten alten Vordergrund-Null-Gates sind nicht beseitigt. Bekannte Grenzen eines kalten Seek ohne Aufführungshistorie bleiben bestehen. 5.0-Instrumentierung und automatische Artikulationsverwaltung werden nicht übernommen. Es gibt keine zusätzlichen Kompositionsregeln und keine neue musikalische Abnahme durch technische Kennzahlen. Nach Bereitstellung des integrierten DEV-Pakets folgt die praktische Hörabnahme des Anwenders und Entwicklungsstopp.
