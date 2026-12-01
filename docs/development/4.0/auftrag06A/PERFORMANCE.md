# Auftrag 06A – zusätzlicher Echtzeitaufwand

Produkt `110c378`, Referenz `aa93e9c` / `359f73c`. Beide Messprogramme mit `-std=c++17 -O2 -DNDEBUG -pthread`, 48 kHz, 100 BPM, D, 4/4, 10 % Abwechslung. Keine Alternative-Suche während der Messung. Gemessen wird die CPU-Zeit des Ausführungsthreads (`CLOCK_THREAD_CPUTIME_ID`), einschließlich des eigentlichen Generatoraufrufs, nicht die unbekannten externen Instrumente oder der vollständige DAW-Audiograph.

## Versuchsaufbau und Aussagegrenzen

320 Messläufe: acht Stile × zwei Wiederholungen × fünf Puffergrößen × statisches mittleres XYZ / schnelle XYZ-Fahrt × Referenz / Automatik. Hinzu kommen 32 Langläufe über 128 Takte bei 128 Samples und 16 Diagnosepfad-Vergleiche. Weitere acht A/B-Kontrollen verwenden manuelle Figuren ohne melodische Rollen/Akzente und 0 % Abwechslung; dort stimmen die vollständigen MIDI-Ereignisse exakt überein. Beide Versionen werden sequenziell ausgeführt, die Reihenfolge wechselt zwischen Wiederholungen.

Die statischen Tests verwenden volle nominelle Puffer. Schnelle Fahrten besitzen feste 10-ms-Kontrollzeitpunkte: Dadurch werden manche Aufrufe kürzer als der nominelle Puffer. Budgetüberschreitungen beziehen sich auf die **tatsächlich verarbeitete Samplezahl**, nicht pauschal auf den Nennpuffer. Die Offline-Messung liefert keine harte Echtzeitgarantie. Thread-CPU-Zeit entfernt die reine Descheduling-Wartezeit, erklärt aber weder Cache-/Hosteinflüsse noch nicht reproduzierbare Rechenzeitspitzen automatisch.

## Verteilung nach Puffergröße

A = Referenz, B = Automatik. Alle Zeiten in µs. Mittel/Median/p95/p99/p99.9 sind jeweils der **Median der 32 Einzelmesswerte** pro Version und Puffer (acht Stile, zwei Wiederholungen, zwei Verläufe), keine aus Rohblöcken gepoolten Quantile. Maximum und Budgetüberschreitungen sind das Maximum beziehungsweise die Summe dieser Läufe. Die vollständigen Einzelwerte sind in [PERFORMANCE_CPU.json](performance/PERFORMANCE_CPU.json) erhalten.

|Samples (Budget µs)|Modus|Mittel|Median|p95|p99|p99.9|Maximum|Überschreitungen|
|---|---|---:|---:|---:|---:|---:|---:|---:|
|64 (1333.3)|A|8.31|5.95|17.36|50.87|185.81|64016.70|100|
|64 (1333.3)|B|7.77|5.93|17.52|49.59|168.91|6163.52|64|
|128 (2666.7)|A|8.76|6.02|19.92|60.19|189.49|7729.89|12|
|128 (2666.7)|B|9.11|5.97|20.03|65.33|214.65|5617.92|11|
|256 (5333.3)|A|11.38|7.10|24.40|76.58|242.91|143460.00|45|
|256 (5333.3)|B|10.73|6.54|24.50|78.09|247.21|220936.00|6|
|512 (10666.7)|A|14.07|7.64|43.36|92.26|325.21|9941.82|0|
|512 (10666.7)|B|13.03|7.31|37.70|91.52|258.23|7722.46|0|
|1024 (21333.3)|A|16.61|7.82|44.75|104.84|359.30|4338.30|0|
|1024 (21333.3)|B|17.45|7.98|39.28|113.69|359.16|4204.07|0|

## Gleiche Musik als Infrastrukturkontrolle

Diese acht A/B-Paare sind vollständig MIDI-identisch. Sie isolieren einen Teil der zusätzlichen Auswahl-/Historienarbeit, repräsentieren aber bewusst keine maximale Schicht- oder Motivauslastung. Eine Einzelmessung ist kein belastbarer Mikrobenchmark für Unterschiede unter einer Mikrosekunde.

|Stil|Mittel A/B µs|p99.9 A/B µs|Maximum A/B µs|Überschreitungen A/B|
|---|---:|---:|---:|---:|
|Neutral|1.51/1.77|69.51/69.85|316.22/1156.63|0/0|
|Barry|1.00/1.05|23.20/23.40|203.68/183.25|0/0|
|Herrmann|1.59/1.56|43.56/61.01|362.74/357.42|0/0|
|Williams|1.54/1.30|57.99/47.16|391.26/377.92|0/0|
|Morricone|1.49/1.31|49.73/42.38|466.07/1267.50|0/0|
|Dark Synth|1.52/1.23|37.07/34.54|164.33/731.74|0/0|
|Goldsmith|1.97/1.92|80.85/45.14|319.78/620.10|0/0|
|80s Pop-Rock|2.10/1.19|142.68/36.87|1972.43/230.03|0/0|

## Langläufe und stilbezogene Belastung

128 Takte, 128 Samples, mittleres statisches XYZ, zwei Wiederholungen. Mittel = Median beider Laufmittel; Maximum = größter Einzelwert; Überschreitungen summiert. Unterschiede in der normalen Automatik enthalten auch andere tatsächlich erzeugte Musik und sind deshalb keine isolierte Performanceverbesserung.

|Stil|Mittel A/B µs|Maximum A/B µs|Überschreitungen A/B|
|---|---:|---:|---:|
|Neutral|7.91/8.48|12346.80/78770.30|2/2|
|Barry|10.12/8.48|57991.10/2907.21|11/1|
|Herrmann|9.61/9.63|6229.12/7365.73|8/6|
|Williams|8.96/9.35|61467.00/5186.11|10/17|
|Morricone|8.06/7.93|2412.36/981.62|0/0|
|Dark Synth|5.58/5.72|2965.71/2473.62|2/0|
|Goldsmith|8.11/7.97|2867.79/1756.44|1/0|
|80s Pop-Rock|7.36/6.69|2495.67/4895.59|0/2|

## Kritische Einordnung

Die größte Spitze der Hauptmatrix trat bei Neutral / statisch / 256 Samples auf: Referenz in Wiederholung 0 bis 143,46 ms (42 Überschreitungen), Automatik bis 220,94 ms (6 Überschreitungen). Bei der Wiederholung derselben Fälle lagen die Maxima bei rund 0,89 ms beziehungsweise 2,55 ms, jeweils ohne Überschreitung. Diese Ausreißer sind **nicht kausal geklärt**. Weder darf daraus eine neue konstante Suchlast behauptet noch der Ausreißer aus der Dokumentation entfernt werden. Bei 64 und 128 Samples gibt es in beiden Versionen weitere Budgetüberschreitungen; für diese Größen wird keine zuverlässige Deadline-Einhaltung versprochen.

Im normalen Ablauf gibt es keine periodische Probe-Render-Suche und keine neuen Hintergrundaufträge. Die Verwendungsgeschichte hat feste Kapazität; ihre Aktualisierung hängt an tatsächlichen Angriffen. Auswahl bleibt katalogbegrenzt und wird nur an vorhandenen musikalischen Entscheidungen ausgeführt. Die Auto-Arp-/Bassauswahl ist phrasenweise gecacht. Allocation- und Prozessorprüfungen decken den produktiven Pfad ab. Ein Hilfsthread wird weiterhin nur für ausdrücklich angeforderte Alternativen verwendet.

Die Messungen belegen keinen stetigen hohen Zusatzaufwand durch automatische Suche. Sie belegen jedoch auch **keine harte Echtzeitqualifikation bei kleinen Puffern** und keinen vollständig erklärten Worst Case. Eine allgemeine Performanceüberarbeitung wurde entsprechend Auftrag nicht begonnen. Für den Hörtest zunächst 512 oder 1024 Samples verwenden; bei tatsächlichen DAW-Aussetzern Hostdaten und konkrete Einstellung protokollieren.

Reproduktion: `scripts/benchmark_development.py --before /tmp/development-perf-05 --after /tmp/development-perf-06 --output <Verzeichnis>`, gebaut aus den jeweiligen Source-Ständen mit identischen Optimierungsoptionen. Messdaten enthalten sämtliche Einzelquantile, Callbackzahlen, Maximalpositionen und MIDI-SHA der identischen Kontrollen.
