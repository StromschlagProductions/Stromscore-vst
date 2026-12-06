# M6 – gezielte technische Prüfung

Keine vollständige Linux-/Sanitizer-Abnahme. Gezielte lokale Tests und ein gemeinsamer abschließender Windows-Meilenstein.

## Lokal bestanden

- CustomCaptureRecency: tatsächlich zuletzt gehörte Lang-/Kurzspielweise, gültige unveränderte Identität; Korrektur separat3b4011e.
- MusicalMorphM6: fünf tatsächlich gemerkte Profile, unveränderte Originale, wirklicher gemerkter Zwischenzustand sowie gebundene Rückkehr, zwölf Transpositionen, vier Wechselraster, Swing0/60, manuelle Eingriffe, Follow EIN/AUS, identische physische Ereignisse bei128/1024, NoAlloc und vollständige sichere Freigabe. Die kontrollierte Eingabefahrt enthält Umkehr und Sprünge, keine injizierten musikalischen Quellindizes.
- ProcessorMusicalMorphM6: tatsächliches MERKEN, fünf gemischte Profile, versionierte Vorbereitung, Projekt-/Felddateirundlauf, Namenserhalt, Bewegungs-/Entfernungs-/Materialinvalidierung, manipulierte Vorbereitungsdaten, zwei Themes/echter Builder-Button.
- Zwölf tatsächliche Plugin-/Dateiexportvergleiche einschließlich CC: Z0/50/100 × Swing0/60 × Fahrt12/16Takte. Keine Ersatzrenderfunktion. Prozessorausgabe512Samples und tatsächlicher Dateiexporter stimmen auf960PPQ überein. Prozessoraudio unter C++- und C-Heap-Wächtern.
- Rückfall: 7/8 und ausdrücklich eigene Akkordfolge erzeugen im tatsächlichen Export dieselben Bytes mit oder ohne vorbereitete CUSTOM-Beziehungen. Die bisherige Materialpunktfolge bleibt erhalten; nur die neue Übernahme ist deaktiviert.
- Tatsächlicher Prozessor: Stop/Resume, Rücksprung, Projektanfang und laufende Sprünge bei vorbereiteter Textur, Mute-Wiederaufnahme, keine doppelten oder hängenden physischen Noten.
- Gleichzeitiger Dokumentenschreiber:80 vorbereitete/bearbeitete Publikationen bei laufendem128-Sample-Prozessor, keine Audioallokation oder beschädigte Notenbilanz.
- Zwölf ergänzende CTest-Gruppen des aktuellen Prozessors und der betroffenen Schnittstellen: CUSTOM, JAM, Zustand, Ownership, Transport, HarmonyLock, Dichte, Alternatives, M4, M5 sowie neue Core-/Captureprüfungen. [JUnit und Log](local/).
- Vorbereitungsgrößen3/5/10/20/30/50/100, Graph≤3N, allocation-freie Abfrage. Lokale Einzelmessungen etwa1/2/5/17/33/115/400µs, abhängig von Rechner/Optimierung. Kein Echtzeitbudgetversprechen und kein musikalisches Qualitätsziel. Kein neuer fester Punktdeckel.

## Vergleich gegen M5

[EXACT_MIDI.json](regression/EXACT_MIDI.json):1215 Note-on/off-Ströme mit identischen Eingaben und tatsächlich von M5 gemerktem eingefrorenem CUSTOM-Material sind identisch zu c716dd9. Acht Profile und altes unvorbereitetes CUSTOM,15Feldwege, drei Wechselraster und Z0/50/100, insgesamt19440Takte pro Stand.

[EXACT_MIDI_CC.json](regression/EXACT_MIDI_CC.json): dieselbe1215-Fallmatrix zusätzlich mit aktivierter Dynamik-/Ausdrucksausgabe. Physische Note-on/off- und CC-Ereignisströme stimmen zwischen altem M5 und aktuellem M6 überein. Die neue Erfassungsmetadatenkorrektur wird dabei nicht durch ein anderes Testfeld mit veränderten Favoriten vermischt. Katalogdaten bleiben gegenüber M5 vollständig unverändert.

Reproduktion: `regression.py OLD_PROBE NEW_PROBE FROZEN_M5_FIELD [--cc]`. Das eingefrorene Feld entsteht durch `OLD_PROBE capture FILE`; diese interne POD-Testdatei ist ausdrücklich kein portables Produkt-/Importformat. Der verwendete Probequelltext wird mit dem alten Source-Baum einschließlich ausschließlich offline ergänztem ExecutionTestAccess-Friend und dem neuen Source-Baum gebaut. Ohne `STROMSCORE_AUDIT_CC` bleiben die ursprünglichen Übergabeprüfdaten reproduzierbar.

## Tatsächliche A/B-Dateien

Zwölf32-Takt-SMF aus dem tatsächlichen Pluginexport, sechs gleiche Kontrollfahrten jeweils regulär und mit Vorbereitung; importierbare Felddateien dabei. [Vollständige Ereignis-/CC-Spuren und Vergleich](listening/COMPARISON.json). Keine synthetisch ergänzten Noten. SMF-Rücklesen prüft960PPQ, positive Gates, eindeutige Anschläge und vollständige Freigabe. Die Ereignisse von AR/TU/ST/GS/HM sind in sämtlichen sechs A/B-Paaren identisch; das statische Paar ist einschließlich CC vollständig identisch. Nur die jeweiligen vorbereiteten Bass-/Flächentexturen entwickeln sich anders.

Ein notiertes Half-Bass-Muster kann bei einem neuen Materialeintritt auf seine nächste gültige Halbenposition warten. Beispiel vertikale Fahrt: alter Bass endetq25, nächster Halbenanschlagq26. Das ist ein konkret ausgewiesener Viertelnotenatemraum des vorhandenen Musters, keine verschwiegene Dauernverlängerung oder ständig erzwungene Füllnote. Die Protokolle enthalten sämtliche letzten/nächsten Artikulationen; die praktische musikalische Bewertung bleibt beim Hörtest.

## Windows

Der gemeinsame DEV-Workflow prüft67 ausgewählte native Gruppen (einschließlich neuer M6-/Capturetests), neun echte LIVE-Verbindungsgruppen, pluginval Strictness8 und sieben Paketprüfer-Tests. Diese Ergebnisse werden erst nach grünem Gesamtlauf und unabhängiger Kontrolle von JUnit, pluginval-Protokoll sowie heruntergeladenem ZIP unter `windows/` als bestanden dokumentiert. Ein lediglich hochgeladenes Artefakt oder ein übergangenes fehlgeschlagenes CTest ist kein Auslieferungsnachweis.
