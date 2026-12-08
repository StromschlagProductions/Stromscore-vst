# 64-Sample-Vergleich: tatsächlicher Plugin-Prozessor

Vergleich 397b6d1 gegen Runtime 600748d bei 44,1 und 48 kHz, 64 Samples, D/100 BPM, Seed 23, MIDI-CC und beide Motivrollen aktiv. Keine anderen lokalen Builds, Tests oder Renderprozesse liefen gleichzeitig. Normale Repository-/Berichtsarbeit und Windows-CI-Metadatenabfragen liefen weiter; keine isolierte Echtzeit-Testmaschine. Jede Prozessausführung wurde mit monotoner Wanduhr und Thread-CPU-Zeit gemessen. Ausreißer werden nicht entfernt.

32 MIDI-/CC-Digestpaare der bisherigen acht Profile stimmen exakt überein (zwei Wege × zwei Abtastraten). Vier vollständige CUSTOM/M6.2-MIDI-/CC-Ereignisströme sind bytegleich; Rohdateien und SHA256 sind gesichert. Die drei überarbeiteten Profile wurden in 18 Szenarien zu je 128 Takten geprüft, jeweils mit Nachher-Wiederholung und identischem MIDI-/CC-Digest. Diese Wiederholung ist ein Determinismusnachweis, keine Behauptung musikalischer Neutralität der absichtlich überarbeiteten Profile.

Werte in Mikrosekunden. „Mittel“ ist das Mittel der sechs Szenario-Mittel; p99.9 und Max sind die jeweils höchsten Einzelläufe einschließlich Nachher-Wiederholung. Summierte CPU-Budgetüberschreitungen beziehen sich auf die sechs ursprünglichen A/B-Paare, nicht auf die zusätzliche Nachher-Wiederholung. Budget 1451,25 µs bei 44,1 kHz bzw. 1333,33 µs bei 48 kHz.

| Profil | CPU Mittel A/B | höchstes CPU p99.9 A/B | CPU Maximum A/B einschließlich B-Wiederholung | Überschreitungen A/B |
|---|---:|---:|---:|---:|
| Shore | 18.56/18.78 | 507.41/427.18 | 68915.44/27853.24 | 110/70 |
| X-MAS | 23.69/19.20 | 417.98/1169.29 | 90190.43/92529.35 | 130/161 |
| Americana | 25.27/21.49 | 387.24/408.67 | 11491.77/44244.13 | 90/78 |

Die typischen Blockzeiten bleiben deutlich unter dem Budget. X-MAS und Americana benötigen in dieser Messmatrix im Mittel weniger Arbeit; Shore liegt auf ähnlichem Niveau. Seltene CPU- und Wall-Spitzen bleiben trotzdem vorhanden. Es ist nicht belastbar, sie pauschal nur externer Scheduler-Verzögerung zuzuschreiben: Die Rohprotokolle enthalten auch Thread-CPU-Überschreitungen. Die Rechenarbeit bei musikalischer Planung sowie die bereits bekannten Linux-Ausreißer bleiben offene Prüfpunkte.

Keine neue universelle Analyse, kein unbeschränkter Suchlauf und keine Heap-Allokation wurden für diese Revision eingeführt. Die große Offline-Quell- und Nachbarschaftsanalyse läuft in den Datenwerkzeugen. Dies ist eine begrenzte Performance-Regressionskontrolle, keine neue Performance-Entwicklungsphase oder Zusage aussetzerfreier Wiedergabe auf jedem Laptop.

Vollständige Mittel-/Median-/p95-/p99-/p99.9-/Maximumwerte, Budgetüberschreitungen, die 128 höchsten Blöcke mit musikalischer Position sowie die exakten Aufrufargumente stehen pro Lauf in RESULTS.json. Die COMMANDS und die beiden Binary-SHA256 sind über validation/PROVENANCE.json reproduzierbar.

## Begrenzte Nachprüfung der X-MAS-Spitzenstreuung

Der auffällige hohe p99.9-Wert bei X-MAS, breiter Fahrt/UNRUHE 100 und 44,1 kHz wurde in drei weiteren identischen A/B-Paaren gezielt nachgemessen, ohne parallele lokale Compiler oder Renderings. Vorher p99.9: 348,66 / 344,14 / 357,45 µs; nachher 334,31 / 324,86 / 314,31 µs. Die drei Nachher-Maxima liegen bei 4,41 / 2,88 / 2,92 ms. Auch diese Läufe überschreiten vereinzelt das Blockbudget. Der frühere 1,17-ms-p99.9-Ausreißer wiederholt sich damit nicht konsistent; er bleibt unverändert im ursprünglichen Ergebnis erhalten. Eine sichere neue systematische Regression ist daraus nicht belegt, aber eine universelle Echtzeitgarantie ebenso wenig. Alle Wiederholungen besitzen pro Runtime denselben MIDI-/CC-Digest. Rohdaten: XMAS_TAIL_REPEATS.json. Keine weitere Mikrooptimierung oder Änderung der musikalischen Regeln vorgenommen.
