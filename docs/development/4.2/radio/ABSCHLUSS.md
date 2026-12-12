# STROMSCORE RADIO – Abnahme und Auslieferung

## Umgesetzt

Eigenständiger ressourcenschonender RADIO-Spieler über den bestehenden XYZ-/Stilparametern: gewichtete vorhandene Material- und Morphing-Anker, exaktes Verweilen, lokale Erkundung, große gekrümmte Reisen und Rückkehr. Eigenständige langsame UNRUHE-Bögen mit Haltephasen und tatsächlich vollständig ruhigen Abschnitten. Begrenztes Erkundungsgedächtnis unterscheidet Ziele von ausgeführten Wendungen. Optionaler automatischer Wechsel zwischen allen elf integrierten Stilen; CUSTOM wird nie zufällig gewählt. Automatische musikalische Spielartentwicklung innerhalb eines Stils bleibt unabhängig davon erhalten.

Eingebetteter RADIO-Dialog mit vier Reglern, Checkbox **Automatische Stilwechsel erlauben** und Start/Stop. Grüner Aktivzustand. Projektbezogene Einstellungen, kein automatisches Wiederaktivieren beim Laden. Sofortige manuelle Übernahme ohne Positions- oder Musikreset. STOP pausiert, PLAY setzt fort; Seek/Loop und Tempo werden über den bestehenden Transport verarbeitet. FAHRT wird bei Konflikt nicht eigenmächtig verändert.

REC bereit/laufend orange, fertiger Take grün; kurzer Klick auf vorhandenen Take fragt nach, Abbruch erhält ihn. Drag-and-drop bleibt ohne Nachfrage. Bestehende Aufnahme- und Wiedergabeklassen unverändert.

## Musikalischer Bestandsschutz

Arbeitsgrundlage und verbindliche musikalische Referenz: **68df0d9**. Die musikalischen Datenbäume sind in Referenz und RADIO identisch: `6b82fea28c21f913ef27b4f8913b064efc9e0c93`. ScoreEngine.h ist identisch (SHA256 siehe IMPLEMENTIERUNG.md). Kein Eingriff in Spielarten, Motivplanung, Morphing, Instrumentenbereiche, Oktaven, Velocity, musikalische Dynamik oder die bisherige Transportsemantik.

Windows-Lauf [49014282682](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/49014282682), Code **84e77e675**: **157/157** geordnete tatsächliche Prozessor-MIDI-/CC-Vergleiche zu 68df0d9 bytegleich, einschließlich Mitschnitt; **36/36** musikalische Exportvergleiche bytegleich. Keine Sortierung, Filterung oder Toleranz. **15/15** gezielte Windows-Tests, echter bidirektionaler LIVE-Test mit zwei Plugininstanzen, pluginval Strictness 8 und Paketprüfung erfolgreich. Vollständige Prüfarbeitsdateien einschließlich ursprünglicher MIDI-Referenzzeilen sind in validation/windows-audio-84e77e6.zip erhalten; pluginval separat.

Nach diesem Lauf änderten sich ausschließlich die RADIO-Darstellung/Begrifflichkeit und der NRT-interne UNRUHE-Halteverlauf. PluginProcessor.cpp/.h, ScoreEngine.h und musikalische Daten blieben gegenüber dem geprüften 84e-Stand unverändert. Nach der letzten RADIO-Ergänzung zusätzlich **12/12** direkte lokale geordnete Prozessorvergleiche für alle elf Stile und CUSTOM zu 68df0d9 bytegleich: validation/FINAL_LOCAL_NEUTRALITY.json. Die lokale eingefrorene Vergleichsprobe wurde vor diesem Nachweis neu kompiliert; ein davor veraltetes Diagnoseobjekt lieferte keinen gültigen Vergleich und wird nicht als bestandener Test gezählt.

## Tatsächliche RADIO-Simulationen

Abschließende lokale Prozessorläufe bei 100 BPM, Seed 23, Standardgrenzen, je **1200 Takte / 48 Minuten**:

| Sitzung | Tatsächlich ausgeführte Materialzustände | Note-ons | Erreichte Stile |
|---|---:|---:|---:|
| X-MAS | 48 | 16853 | 1 |
| Morricone | 14 | 12144 | 1 |
| Rotation | 182 Stil-/Materialpaare | 21764 | 11 |

Die Erfassung erfolgt über alle Callbackzustände; die CSVs bilden zusätzlich einmal pro Takt ab und können dadurch weniger kurze Materialzustände enthalten. Nach zuvor nichtnulliger UNRUHE enthalten die Takttraces 62, 151 beziehungsweise 139 vollständig ruhige Takte. Das belegt eigenständige Ruhephasen, keine Kopplung an Intensität.

Ältere Messungen vor der abschließenden UNRUHE-Halteergänzung bleiben unter validation/ erhalten; die endgültigen lokalen Traces stehen getrennt unter validation/final-local/. Die niedrige Offline-Samplerate dient der beschleunigten Zeitabdeckung, nicht der CPU-Abnahme. Aus Notenzahlen wird keine akustische Qualitätsbewertung abgeleitet.

Achtstündige reine Performerprüfung und ASan/UBSan: Grenzen, alle Bewegungscharaktere, lange exakte Aufenthalte, Rückkehr zur exakten UNRUHE 0 nach vorausgegangener Aktivität, Rotation durch alle elf Stile ohne CUSTOM. Echte Prozessortests prüfen zusätzlich die bytegenaue Aufnahme der finalen Host-Ausgabe, CUSTOM, manuelle Eingriffe, Zustandsladen und Transport. Die gerenderten GUI-Bilder zeigen beide Themes, Radio-Start/Stop und REC-Zustände. Die native REC-Abbruchbestätigung ist im Windows-GUI-Test enthalten.

## Performance – gemessen statt garantiert

Der zusätzliche Audiopfad enthält ausschließlich eine Aktivprüfung und bei laufendem RADIO eine atomare Fortschreibung musikalischer Zeit. Zielplanung, Katalog-/Feldkopien und Erkundung liegen außerhalb des Audiothreads im vorhandenen 20-Hz-Prozessor-Timer. Keine zusätzlichen musikalischen Suchläufe, Audio-Allokationen, Locks oder Dateizugriffe. Der Controller verwendet einen getrennten Zufallsgenerator.

Gepaarter Windows-Release-Vergleich über 157 Fälle: Median des paarweisen Verhältnisses mittlerer Thread-Zyklen bei RADIO AUS zu 68df0d9 **1,0033**, also ungefähr **+0,33%**. Keine relevante systematische Zusatzlast nachgewiesen. Die alten JSON-Modusnamen „4.1“ bezeichnen in diesem Lauf ausdrücklich den Baseline-Platz mit68df0d9, nicht das offizielle 4.1.

Seltene Start-/Scheduling-Spitzen werden nicht verschwiegen: höchste gemessene Wall-Zeit Referenz 1790 µs, RADIO-AUS 2812,9 µs, mit REC 2050,9 µs; Budgetüberschreitungen 12/13/12 über die jeweiligen vollständigen Fallgruppen. Das sind keine Null-Ausreißer-Garantien. Der einzelne höchste RADIO-AUS-Wert stammt aus einem kalten Herrmann-Start; derselbe Fall mit REC liegt bei 1696,6 µs. Die gemessenen p99.9-Fallmaxima liegen bei 317,2/300/305,8 µs. Alle Rohdaten einschließlich Thread-Zyklen sind erhalten, keine erfundenen CPU-Zeitwerte aus den unter Windows nicht verfügbaren Mikrosekundenfeldern.

Die zusätzlichen 48 aktiven Windows-Startfenster des84e-Laufs (elf Stile und CUSTOM, 44,1/48 kHz, 64/128 Samples) haben keine Budgetüberschreitung; höchster erster Block und Gesamtmaximum 1135,9 µs. Einsekündige Startfenster sind ausdrücklich keine erschöpfende Langzeitmessung. Laufende Parameterbewegungen werden zusätzlich durch vorhandene dynamische Vergleichsfälle und die tatsächlichen langen RADIO-Läufe geprüft. Lokale Debug/O0-Zahlen mit zusätzlichen Ausreißern sind diagnostisch und werden nicht als Release-Leistung ausgegeben.

## Endgültiger Windows-Build

[Windows-Lauf 49015666311](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/49015666311), Build-Commit **e9429355985ef352301ecbf95bb551be10962b4c**, vollständig erfolgreich. **6/6** abschließende gezielte Tests, erneute tatsächliche RADIO-Langläufe, pluginval **Strictness 8**, Release-Prüfer und Installationspaketprüfung bestanden. Die endgültigen Windows-Langläufe liefern dieselben Material-/Note-on-Zahlen wie die oben genannten abschließenden lokalen Läufe.

Die abschließenden 48 aktiven Startfenster zeigen zwei Budgetüberschreitungen, ausschließlich im ersten kalten Herrmann-Block: 1539,9 µs bei 64/44,1 kHz und 1446,5 µs bei 64/48 kHz. Die Mittelwerte dieser Fälle liegen bei 5,90 beziehungsweise 5,58 µs; p99 bei 22,7 beziehungsweise 19,7 µs. Damit wird ausdrücklich keine Garantie ausreißerfreier Kaltstarts behauptet. Das bekannte musikalische Startlastthema bleibt erhalten; es wird im RADIO-Auftrag weder durch verzögerte Anfangsnoten verdeckt noch durch Änderungen der musikalischen Engine behandelt. Im übrigen aktiven Startfenster keine Budgetüberschreitungen. Die frühere 84e-Messung mit null Überschreitungen ist getrennt dokumentiert und wird nicht als Ergebnis des endgültigen Builds ausgegeben.

Installations-ZIP: `download/Stromscore-v4.2-DEV-e942935-Windows-VST3.zip`.

SHA256: `e35d526960ecf92877894fbf7445db427b61cdc5a9a6c54bc2fd57af702f7790`.

Das heruntergeladene GitHub-Artefakt wurde gegen seinen API-Digest und CRC geprüft, anschließend das enthaltene Installations-ZIP gegen seine mitgelieferte SHA256, Windows-AMD64-PE-Kennung, VST3-Version 4.2 und sichere Archivstruktur. Die native Binärdatei im finalen Paket ist byteidentisch mit dem in diesem Lauf von pluginval geprüften VST3. Native SHA256: `5b6a04ae5fd11486d1768c02ba31991f2557c363d60458133605f0eb743196fb`. Deutsche RADIO-Anleitung mit korrigierter Stil-Begrifflichkeit und sieben tatsächliche Windows-GUI-Screenshots liegen zusätzlich im Paket unter `Stromscore.vst3/Contents/Resources/RADIO/`.

Prüfprotokolle: validation/windows-final-e942935.zip, windows-pluginval-e942935.zip, windows-e942935.log.gz, FINAL_WINDOWS_SUMMARY.json. Die Dateien sind auf dem Entwicklungsbranch dauerhaft gesichert. Der direkte unveränderliche Download wurde nach Push anonym mit HTTP 200, identischer SHA256 und gültigem ZIP-CRC bestätigt: siehe validation/DOWNLOAD_VERIFICATION.json.

## Grenzen und Hörabnahme

RADIO gewichtet die Erkundung, erzwingt jedoch keine bestimmte Wendung und garantiert keine Vollständigkeit des Katalogs. Instrumentenverfügbarkeit, Mute/Solo, eigene Einstellungen und das Wechselraster gelten weiterhin. CUSTOM verwendet seine bestehende zusätzliche relative UNRUHE-Steuerung; eine RADIO-Grenze verändert nicht die im gemerkten Material bereits enthaltene Spannung. Erläuterung in BEDIENUNG.md.

Der Host muss Audio und Nachrichten-Thread verarbeiten. Bei blockiertem Nachrichten-Thread wartet der Audiothread nicht auf RADIO. Keine eigene Audioengine, keine Audioaufnahme, kein automatischer DAW-Start. Die akustische Erprobung erfolgt anschließend durch den Anwender in Studio One.

Das offizielle 4.1, main, Homepage und Gesamtbundle bleiben unberührt. Keine Tags und kein offizielles Release. Nach Auslieferung Entwicklungsstopp.
