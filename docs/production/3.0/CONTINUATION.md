# STROMSCORE 3.0 – Fortsetzung und dauerhafte Prüfhistorie

## Gesicherte Ausgangspunkte

- Musikalische Anwenderreferenz: `5ed30a1`; ursprüngliche Dokumentation `ce7ffeb`.
- Vollständiger geretteter Zwischenstand: `rescue/stromscore-3.0-20261129`, `ee9e09a` (bleibt unverändert).
- Parallel vorbereiteter Produktionsstand: `main` / `d593546`; Windows-Codeprüfung `24a9eb4`.
- Version bleibt 3.0, keine musikalischen Erweiterungen. Die fertiggestellten Screenshots und Release-/Installationsunterlagen werden erhalten.

## Bereits gültige Ergebnisse und ihr Geltungsbereich

Windows-Lauf 46289802989: 68/68 Tests, pluginval Strictness 8 und Paketprüfung bestanden. Linux-Lauf 46289802983: regulärer Prozessor-/Engine-Job mit 88/88 Tests erfolgreich. Der getrennte instrumentierte Engine-Job hatte 61/72 Tests bestanden und wurde im Test 62 durch das 60-Minuten-Joblimit beendet, ohne bis dahin einen Testfehler zu melden. Damit existiert noch keine vollständige ASan-Freigabe aus diesem Lauf.

Die zwei nachgewiesenen Rescue-Produktkorrekturen (zusätzliche MIDI-Notenbesitzer und Editor-/Callout-Lebensdauer) waren in diesem parallelen Release-Code nicht enthalten und werden gezielt übernommen. Deshalb sind die bisherigen Windows-Ergebnisse eine gültige Vorprüfung, aber keine abschließende Prüfung dieser zusätzlichen Korrekturen.

Unverändert wiederverwendbar bleiben die vollständigen 1.831 Generator-Ereignisvergleiche und 240 Prozessor-Ereignisstrom-Prüfsummenvergleiche gegen 5ed30a1, 72 reguläre lokale Kerntests, 19 lokale ASan/UBSan-Kernprüfungen und der vorhandene ThreadSanitizer-Belastungsnachweis. Musikalische Engine-/Katalogquellen bleiben unverändert. Host-/GUI-Anzeigenamen aus der Release-Vorbereitung werden beibehalten; ID `komponist` bleibt unverändert.

## Abgeschlossene Untersuchung des offenen lokalen Profilwechseltests

Der frühere ASan-Lauf scheiterte ausschließlich an `completed==8` nach rund 66,5 s, ohne Speicher-/UBSan-Meldung. Der vorhandene Test beendet seine Message-Loop nach pauschal 60 s Gesamtzeit. Mit demselben instrumentierten Binärprogramm, denselben acht Szenarien und allen 56 GUI-Zuständen besteht er isoliert in **23,916 s**. Beleg: `validation/PROFILE_SWITCH_ISOLATED.txt`.

Der Wächter berücksichtigt jetzt den tatsächlichen Fortschritt der bereits vorhandenen 56 Prüfstufen und meldet nach zwei Minuten ohne Stufenfortschritt einen Fehler. Die fachlichen Assertions, alle acht Szenarien und sämtliche MIDI-/GUI-Prüfungen bleiben erhalten. Zusätzlich gilt das äußere CTest-Zeitlimit. Dies ist eine Korrektur der Prüfhilfe, keine musikalische oder Laufzeitänderung.

## CI-Abschluss ohne ausgelassene Prüfungen

Der vollständige instrumentierte Engine-Build erfolgt einmal. Vier disjunkte CTest-Shards teilen sämtliche mindestens 72 Tests im Rundlauf auf; Inventar und genaue Zuordnung werden maschinenlesbar geprüft und gesichert. Es werden keine Tests entfernt. Jeder Test verwendet weiterhin ASan und UBSan. Reguläre und instrumentierte tatsächliche Prozessorprüfungen laufen zusätzlich und enthalten sowohl die 64 Produktionsmatrixfälle aus der Release-Vorbereitung als auch alle sechs Rescue-Prüfgruppen. GUI-Sanitizer prüfen Speicherzugriffe und UB, jedoch keine Leak-Freiheit externer Font-/Display-Caches; Engine-Shards behalten Leak-Erkennung aktiv.

## Noch abzuschließen

- Isolierte Performance-Matrix aller sieben Stile und POP/ROCK mit 44,1/48 kHz, fünf Puffergrößen, Kontext-/Transportwechseln, Drums/CC, Mehrinstanzen und GUI; Spitzen nachmessen, keine musikalische Optimierung erzwingen.
- Finale Windows- und aufgeteilte Linux-/Sanitizer-Gates auf dem konsolidierten Quellstand.
- Konkretes heruntergeladenes 3.0-Windows-ZIP mit Commit-/Versions-/Architektur-/Plugin-Identität, CRC, SHA-256 und Prüfprotokollen kontrollieren.
- Abschließende deutsche Berichte und geprüfte Produktionsversion bereitstellen; keine weitere kreative Entwicklung.

## Abgleich der Bedienhinweise

`ScoreEngine.h` verwendet `popMelodicRoles`, `popLeadWindow`, `leadHook` und den gemeinsamen Motivpfad auch für die optionale Hauptmelodie in POP/ROCK. README, Stil-Tooltip und die betreffenden Hilfetexte beschreiben deshalb beide Betriebsarten. Die veraltete Reduktion von Herrmann auf Harmoniegewichte, feste Neutral-Katalogzahlen im Stil-Tooltip und pauschale Aussagen zu immer spielendem Bass/Fläche wurden aus diesen Bedienhinweisen entfernt. Kein musikalischer Algorithmus wurde dafür geändert.

## Erster isolierter Performance-Durchlauf dauerhaft gesichert

664 vollständige Prozessorläufe (712 Einzelinstanz-Datensätze einschließlich Vierinstanzfällen) sind im ersten Durchgang abgeschlossen; eine zweite Wiederholung in umgekehrter Reihenfolge läuft. Es liefen keine lokalen Compiler, Sanitizer oder Regressionstests parallel. Die gesonderte Messhülle über 100.000 Wiederholungen hat 0,185 µs CPU-Median und einen einzelnen CPU-Maximalwert von 589,680 µs. Daraus wird keine universelle Obergrenze abgeleitet.

Messprogramm: vorhandener O3-/Release-/LTO-Prozessorprobe des geretteten und bereits validierten Runtime-Codes. Die konsolidierte Produktfassung unterscheidet sich danach ausschließlich in nichtmusikalischen Anzeige-/Hilfetexten; musikalische Quellen, `processBlock` und sämtliche Audiopfad-Verbraucher sind unverändert. Allokationswächter gehören zu den separaten funktionalen Prozessorprüfungen, nicht zur Taktmessung. Der Probe ergänzt sieben Profilidentitäten, 44,1/48 kHz, fünf Blockgrößen, CC/Drums, Mehrinstanzen, Transport und tatsächlichen GUI-Betrieb. Keine neuen Performance-Optimierungen wurden ohne Nachweis erzwungen.
