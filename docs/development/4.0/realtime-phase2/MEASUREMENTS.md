# Auswertung der gespeicherten Prozessormessungen

Durch `analyze.py` aus den Rohdaten erzeugt. Alle Zeitwerte in µs. Pro Fall sind sämtliche Statistiken in `BLOCK_METRICS.csv` enthalten. Keine Zusammenlegung unterschiedlicher Blockgrößen zu einem scheinbaren Perzentil.

Die Tabellen zeigen den **Median der pro Lauf gemessenen** Mittelwerte und Perzentile, das größte Einzelblockmaximum und die **Summe** der Budgetüberschreitungen. Die Eingaben unterscheiden sich zwischen den Fällen; „vor → nach“ vergleicht jeweils exakt dieselben Eingaben. Windows: hochauflösende Wandzeit, nicht die grob quantisierte GetThreadTimes-Uhr.

## Linux: 194 gepaarte Fälle

| Profil | Fälle | Mittel | Median | p95 | p99 | p99,9 | Maximum | Überschreitungen |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Neutral | 6 | 22.84 → 15.23 | 14.20 → 9.54 | 60.91 → 37.42 | 141.19 → 110.17 | 371.15 → 263.58 | 2142.16 → 1807.46 | 1 → 4 |
| John Barry | 6 | 27.35 → 17.47 | 15.41 → 10.34 | 69.82 → 46.61 | 151.46 → 112.49 | 400.72 → 274.10 | 5264.98 → 3409.31 | 22 → 9 |
| Bernard Herrmann | 76 | 56.65 → 43.83 | 44.23 → 33.75 | 120.55 → 86.06 | 210.96 → 172.84 | 614.45 → 519.27 | 21523.03 → 10150.62 | 130 → 130 |
| John Williams | 76 | 19.72 → 14.04 | 15.14 → 10.15 | 37.46 → 22.48 | 100.98 → 83.55 | 295.18 → 281.57 | 45834.66 → 10319.92 | 177 → 88 |
| Ennio Morricone | 6 | 20.04 → 13.13 | 15.09 → 10.05 | 41.09 → 28.36 | 106.54 → 71.91 | 278.06 → 210.41 | 2893.37 → 3266.04 | 4 → 2 |
| Dark Synth | 6 | 23.12 → 17.30 | 15.79 → 11.55 | 64.87 → 46.19 | 127.27 → 96.78 | 360.04 → 302.86 | 4000.42 → 3692.10 | 9 → 12 |
| Jerry Goldsmith | 6 | 80.64 → 51.34 | 63.55 → 43.77 | 181.65 → 107.00 | 289.21 → 182.06 | 689.33 → 477.82 | 4376.42 → 83746.73 | 27 → 8 |
| 80s Pop-Rock | 6 | 18.81 → 14.29 | 9.72 → 6.85 | 55.75 → 39.95 | 174.27 → 140.12 | 344.53 → 360.98 | 8165.19 → 4923.27 | 3 → 12 |
| CUSTOM | 6 | 9.65 → 7.61 | 4.34 → 3.25 | 16.53 → 9.94 | 144.38 → 129.42 | 550.11 → 479.94 | 1804.04 → 2835.91 | 4 → 13 |

## Linux lang: 24 gepaarte Fälle

| Profil | Fälle | Mittel | Median | p95 | p99 | p99,9 | Maximum | Überschreitungen |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Bernard Herrmann | 12 | 23.54 → 16.51 | 17.61 → 12.20 | 45.21 → 29.34 | 106.95 → 76.23 | 305.02 → 202.97 | 92529.90 → 44629.34 | 444 → 136 |
| John Williams | 12 | 12.79 → 8.35 | 11.46 → 7.35 | 20.58 → 11.56 | 68.53 → 52.40 | 205.48 → 154.68 | 18088.29 → 39260.36 | 157 → 152 |
