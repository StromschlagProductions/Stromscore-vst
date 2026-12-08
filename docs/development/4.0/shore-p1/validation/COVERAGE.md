# Tatsächliche Feldabdeckung

Reproduzierbar: `tools/shore_coverage.cpp`, danach `python3 scripts/shore/report.py`. Der aktuelle unveränderte `Generator::candidates/bestWeight/pick` entscheidet; Seed 23, vollständiger Shore-Pool. Kein Gauß-Modell aus dem Paket.

3969 Abfragen einschließlich sämtlicher Ränder, 51 verschiedene ausgewählte Harmonie-IDs. Alle 51 Modelle sind in diesem Raster bei mindestens einer getesteten internen Breite erreichbar. Maximale Entfernung zum nächsten XY-Anker: 0.272 in normierten XY-Einheiten.

| Interne Auswahlbreite | Kandidaten min–max | Mittel | Punkte mit nur einem Kandidaten | Ausgewählte IDs |
|---|---:|---:|---:|---:|
| 0 | 1–2 | 1.00 | 1319/1323 | 51 |
| 0.5 | 1–17 | 5.62 | 165/1323 | 44 |
| 1 | 1–33 | 15.12 | 9/1323 | 45 |

Die interne Breite ist eine Diagnosegröße, kein zurückgekehrter GUI-Regler. Bei Breite 0 ist ein Kandidat erwartungsgemäß nahezu immer der nächste Anker. Bei 0,5 verbleiben 165 von 1323 Punkten mit nur einem Kandidaten; Auswahl ist dort vorhanden, aber keine Auswahlvielfalt nachgewiesen. Eine neue automatische Sperre wurde dafür nicht eingeführt.

Die 51 Modelle besitzen denselben Z-Anker. Absolute gewichtete XYZ-Entfernungen in der CSV enthalten deshalb bei UNRUHE 100 einen gemeinsamen Z-Anteil; dieser ist keine XY-Abdeckungslücke. Die Auswahlrangfolge bleibt unabhängig, die musikalischen UNRUHE-Verfahren bleiben wirksam. Die oberen dunklen Bereiche sind durch 29 noch nicht darstellbare Modelle weniger vielfältig als der kanonische Gesamtentwurf. HS-H62 verbessert diesen Bereich ohne Tonmengenersatz.

`COVERAGE.json` nennt für jedes der 25 XY-Teilfelder die tatsächlich ausgewählten IDs und Kandidatenminima. Katalogabdeckung ist keine Hörabnahme. Zusätzlicher tatsächlicher Produktionsnachweis: 126 natürliche acht-taktige Fälle, alle hörbar einschließlich aller 18 Fälle bei Y=0.
