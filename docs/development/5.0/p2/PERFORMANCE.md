# P2 – Echtzeit- und Vergleichsnachweise

9. Dezember 2026. Aktueller musikalischer Kern: `97f5f0f` (gegenüber `c98c4ee` nur GUI-Schalter/GUI-Test korrigiert). P1-Referenz: `852703c`. Die Zahlen beziehen sich auf STROMSCORE selbst, nicht auf den CPU-/Streamingbedarf der externen Abbey-Road-One-Sampler.

## Musikalische Neutralität und technische Sicherheit

192 direkte P1/AUS-Kontrollen: elf Stile und CUSTOM, statisch und schnelle weite XY-Bewegung, Palette AUS bzw. vier Farben AN, 64/128 Samples, 44,1/48 kHz, 100 BPM, UNRUHE 0, Seed 23, je acht Takte. **Alle ungefilterten MIDI-/CC-CSV-Dateien sind bytegleich.** Zeitpunkte und Reihenfolge sind darin enthalten. Vollständige komprimierte Eingaben/Ausgaben, SHA-256 und Laufparameter liegen unter `validation/runtime/p1-controls/`.

Die neue Kernprüfung umfasst zwölf Transpositionen der vorbereiteten Quellen, 0/10/50 ms Vorlauf, Swing 0/27 %, Blöcke 64/511, 44,1/48 kHz, Mapping-/Kanal-/Register-/Oktav-/Mutewechsel sowie Rücksprünge. 328 tatsächliche technische Anschläge, keine kaputte Besitzbilanz und keine Callback-C++-Allokation im Test. Der negative Fall einer abgewiesenen Vorwahl unter gehaltenen Stimmen wird ausdrücklich geprüft. ASan/UBSan des neuen Kerns inklusive Leakerkennung blieb fehlerfrei.

18 tatsächliche Release-Prozessorprüfungen bestanden; nach dem isolierten GUI-Schalter-Fix wurde der neue Prozessor-/Export-/GUI-Test erneut bestanden. Er prüft acht vollständige Live-/Exportpaare einschließlich Drums, Swing, CC und Keyswitches, musikalische/technische Offs, Lernen von MIDI 0 im Stillstand, Projekt-/Profil-Roundtrip und unabhängige Instanzen. C++- und C-Heap-Wächter liegen um die Callback-Aufrufe. Die Zusatzregression bewahrt extern geladene Einstellungen anderer Instrumente beim Abschalten von Auto. Beide Themes wurden tatsächlich gerendert; Screenshots unter `screenshots/`. Derselbe neue tatsächliche Prozessor-/Export-/Lern-/GUI-Test bestand zusätzlich unter ASan/UBSan mit Leakerkennung (`-O1 -g1`, ohne Release-LTO); keine Sanitizer-Befunde.

Vier weitere natürliche 32-Takt-A/B-Verläufe in `listening/` behalten sämtliche musikalischen und CC-Ereignisse einschließlich ihrer Zeitstempel. Technische Umschalttasten kommen hinzu; die vorgeschriebene Off/KS/On-Reihenfolge kann gleichzeitig fällige Bytes umordnen. Dies ist kein Anspruch auf bytegleiche Auto-AN-Ausgabe.

## Linux: 64/128 Samples

192 getrennte Messläufe: dieselben zwölf Stil-/CUSTOM-Kontexte, statisch und schnelle XY-Bewegung, 44,1/48 kHz, Palette mit allen vier Farben, Auto mit 0 bzw. 20 ms Vorlauf. Die eigentliche Messreihe lief ohne parallelen lokalen Build. Rohdaten enthalten pro Lauf Mittelwert, Median, p95, p99, p99,9, Maximum, Budgetüberschreitungen und die 128 höchsten Blöcke mit musikalischem Kontext. CPU-Zeit ist `CLOCK_THREAD_CPUTIME_ID`; Wandzeit wird separat gemessen. Keine musikalische Drosselung und kein neues Wartefenster.

Die folgende kompakte Tabelle zeigt den **Median der jeweiligen Kennzahl über 96 Läufe**; sie ist ausdrücklich kein aus allen Blöcken gepooltes Perzentil. Einheiten: Mikrosekunden.

| Auto | CPU-Mittel | CPU-Median | CPU-p95 | CPU-p99 | CPU-p99,9 | Höchster CPU-Block | Höchste Wandzeit | CPU-Budgetüberschreitungen |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 ms | 7,484 | 4,632 | 8,393 | 46,529 | 153,999 | 5.524,502 | 9.621,945 | 79 |
| 20 ms | 6,873 | 4,657 | 8,503 | 45,763 | 157,438 | 9.208,230 | 9.209,307 | 39 |

Das Blockbudget beträgt 1.333–1.451 µs bei 64 bzw. 2.667–2.902 µs bei 128 Samples. Somit wird **keine lückenlose Einhaltung jedes Budgets behauptet**. Seltene Linux-Spitzen bleiben ein offener, bereits aus P1 bekannter Prüfpunkt. Einzelne CPU-Spitzen können nicht allein als externe Scheduling-Verzögerung erklärt werden.

## Spitzen gezielt wiederholt

Sieben auffällige Fälle wurden jeweils dreimal mit P1, P2 AUS und P2 Auto 20 ms wiederholt, insgesamt 63 Läufe ohne parallelen lokalen Build. Tabelle: Median der drei jeweiligen CPU-Maxima, in Mikrosekunden.

| Stil / Fahrt / Block / Hz | P1 | P2 AUS | P2 Auto 20 ms |
|---|---:|---:|---:|
| Herrmann / statisch / 128 / 44100 | 1.098,72 | 1.246,61 | 1.194,59 |
| Herrmann / weit / 64 / 48000 | 1.705,85 | 1.662,83 | 1.949,86 |
| Williams / weit / 64 / 48000 | 1.667,43 | 1.765,54 | 2.232,25 |
| Morricone / weit / 64 / 48000 | 380,57 | 921,57 | 954,65 |
| Goldsmith / weit / 128 / 44100 | 521,20 | 1.903,79 | 942,24 |
| X-MAS / statisch / 128 / 48000 | 1.399,70 | 1.331,41 | 1.299,02 |
| Americana / weit / 128 / 48000 | 1.823,20 | 2.002,04 | 1.936,88 |

Auch diese Maxima sind keine statistisch stabile harte Obergrenze. Einzelne Wiederholungen erreichten 20,66 ms CPU bereits bei P1 (Americana) bzw. 19,19 ms bei P2 Auto (Herrmann); diese seltenen Fälle sind nicht abschließend kausal zugeordnet. Die ursprüngliche Ereignis-Kontrollreihe enthielt zusätzlich einen einzelnen P2-AUS-Wert von 52,16 ms; ein Teil der Kontrollreihe fiel in eine lokale Linkphase. Die drei Wiederholungen desselben Morricone-Falls lagen bei P2 AUS höchstens bei 1,37 ms. Kontroll-Laufzeiten werden deshalb nicht als belastbarer Leistungsgewinn oder als Beweis einer systematischen Regression verwendet. Sämtliche Originaldaten bleiben erhalten.

Die zusätzlichen technischen Abfragen haben einen messbaren, begrenzten Aufwand. Eine pauschal schnellere P2-Ausführung wird nicht behauptet. Keine unbegrenzte Suche, keine Vollvalidierung im Callback und keine Instrumenten-/Musikreduktion wurde dafür eingeführt. Platzierungsprüfungen werden für den vollständigen vorbereiteten Satz mit vollständigem Gültigkeitsschlüssel wiederverwendet; zukünftige Anschläge werden binär im vorhandenen Satz gesucht. Neue Zuordnungen werden außerhalb des Audiothreads validiert und atomar veröffentlicht.

## Grenzen

Die virtuelle Linux-Maschine ersetzt keinen späteren Laptop-/Studio-One-Praxistest. Positiver Vorlauf kann bei kaltem Einstieg physikalisch fehlen; der dokumentierte feste Fallback verhindert eine künstliche Musikpause, beweist aber keine korrekte erste Sample-Artikulation. Akustische Umschalteigenschaften, Sampleausklänge und Swell-Dauern sind nicht allein aus MIDI ableitbar.

## Finaler Windows-Nachweis

[Workflow 48309526461](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48309526461), Runtime `97f5f0f`: **91/91 CTest-Gruppen**, **9/9 echte LIVE-Gruppen**, **pluginval Strictness 8 SUCCESS**, sieben Paketprüfer-Tests, AMD64-/VST3-/Versions-/CRC-Prüfung bestanden. Die abschließende Paketprüfung wurde lokal am unveränderten heruntergeladenen ZIP wiederholt.

Die 192 direkten P1/AUS-Kontrollen sind auch auf Windows ungefiltert bytegleich. Weitere 192 Läufe erfassen Auto 0/20 ms. Nachfolgend wiederum Median der Fallkennzahlen über je 96 Läufe, Einheiten µs; Rohdaten vollständig im archivierten Performance-Artefakt.

| Auto | Wandzeit-Mittel | Median | p95 | p99 | p99,9 | Höchster Block | Budgetüberschreitungen |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 ms | 7,705 | 6,450 | 11,250 | 34,750 | 71,050 | 2.111,6 | 13 |
| 20 ms | 7,712 | 6,450 | 10,350 | 33,700 | 73,650 | 1.825,1 | 13 |

Alle 26 Überschreitungen liegen ausschließlich im ersten Block bei q=0 und 64 Samples. Bei 128 Samples und nach dem Startblock gab es in dieser Messreihe keine Überschreitung. Die P1-Referenz und P2 AUS haben jeweils ebenfalls 13 Startüberschreitungen. Die Mediane der Fallmittel mit kompletter Palette betragen dort 7,839 bzw. 8,024 µs. Daraus wird keine allgemeine Leistungsverbesserung behauptet.

`GetThreadTimes` liefert hier quantisierte CPU-Werte bis 15.625 µs und eignet sich nicht als hochauflösender Einzelblockmesser. Deshalb sind die tatsächlich hochauflösende Wandzeit und die zusätzlich gespeicherten `QueryThreadCycleTime`-Zyklen maßgeblich; Scheduling-Anteile werden nicht pauschal als kompositorischer CPU-Aufwand bezeichnet. Der Start bleibt ein späterer Performance-Prüfpunkt.

Kuratiert: `windows/results.xml`, `windows/LastTest.log`, `windows/live-results.json`, `windows/pluginval/`, `windows/VERIFICATION.json`, `windows/performance-summary.json`. Die vollständigen originalen CI-Artefakte stehen unter `validation/runtime/windows-checks-artifact.zip` und `windows-performance-artifact.zip`. Das Prüfartefakt enthält außerdem ausdrücklich historisch abgelegte P1-Unterverzeichnisse; deren damalige Ergebnisse sind keine heutigen P2-Fehler. Für die aktuelle Abnahme gilt die oberste `dev-validation/results.xml` mit 91 bestandenen Gruppen. Frühere P2-CI-Versuche wurden vor Auslieferung abgebrochen und durch diesen vollständig grünen Lauf ersetzt.
