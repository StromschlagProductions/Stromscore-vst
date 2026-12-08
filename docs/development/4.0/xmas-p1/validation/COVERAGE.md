# Tatsächliche Feldabdeckung

Reproduzierbar: `tools/xmas_coverage.cpp`, danach `python3 scripts/xmas/report.py`. Der aktuelle unveränderte `Generator::candidates/bestWeight/pick` entscheidet; Seed 23, vollständiger X-MAS-Pool. Kein Gauß-Modell aus dem Paket.

7938 Abfragen einschließlich sämtlicher Ränder; 50 verschiedene ausgewählte Harmonie-IDs bei den diagnostischen Auswahlbreiten. Maximale Entfernung zum nächsten XY-Anker: 0.224.

| Interne Diagnosebreite | Kandidaten min–max | Mittel | Punkte mit nur einem Kandidaten | Ausgewählte IDs |
|---|---:|---:|---:|---:|
| 0 | 1–2 | 1.00 | 1320/1323 | 50 |
| 0.5 | 1–14 | 5.63 | 12/1323 | 47 |
| 1 | 3–28 | 14.92 | 0/1323 | 46 |

Tatsächlicher automatischer Plugin-Modus: 1323 unterschiedliche XYZ-Punkte, Kandidaten 1–20, Mittel 7.30; 5 Punkte mit nur einem Kandidaten. 50 ausgewählte IDs in dieser Seed-23-Stichprobe. Interne Variety ist dort wirkungslos; kein neuer GUI-Regler. Ein Kandidat ist keine vielfältige Abdeckung.

Alle50 Quellmodelle besitzen denselben Z-Anker. Absolute XYZ-Entfernungen enthalten den gemeinsamen Z-Anteil; das ist keine räumliche XY-Lücke. Die vorberechneten bedrohten Farben wirken unabhängig davon auf die aktuelle Harmonie. Der bestehende Algorithmus wurde nicht verändert. `COVERAGE.json` zeigt regionale Kandidaten/IDs. Produktionsnachweis separat: 180 natürliche acht-taktige Situationen, einschließlich 15 Fälle bei Y=0, tatsächliche MIDI-Ausgabe statt nur zulässiger Katalogeinträge. Kein Nachweis musikalischer Gleichwertigkeit sämtlicher Positionen ohne Hörtest.
