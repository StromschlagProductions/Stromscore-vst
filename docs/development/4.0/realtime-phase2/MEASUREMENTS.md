# Auswertung der gespeicherten Prozessormessungen

Durch `analyze.py` aus den Rohdaten erzeugt. Alle Zeitwerte in µs. Pro Fall sind sämtliche Statistiken in `BLOCK_METRICS.csv` enthalten. Keine Zusammenlegung unterschiedlicher Blockgrößen zu einem scheinbaren Perzentil.

Die Tabellen zeigen den **Median der pro Lauf gemessenen** Mittelwerte und Perzentile, das größte Einzelblockmaximum und die **Summe** der Budgetüberschreitungen. Die Eingaben unterscheiden sich zwischen den Fällen; „vor → nach“ vergleicht jeweils exakt dieselben Eingaben. Windows: hochauflösende Wandzeit, nicht die grob quantisierte GetThreadTimes-Uhr.

## Linux: 194 gepaarte Fälle

| Profil | Fälle | Mittel | Median | p95 | p99 | p99,9 | Maximum | Überschreitungen |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Neutral | 6 | 24.47 → 16.50 | 14.13 → 9.27 | 50.93 → 32.47 | 144.16 → 109.20 | 1160.07 → 742.54 | 3640.04 → 3726.72 | 69 → 41 |
| John Barry | 6 | 29.62 → 19.37 | 15.44 → 10.07 | 69.80 → 45.27 | 188.89 → 126.43 | 1283.57 → 981.02 | 3601.21 → 3370.42 | 79 → 53 |
| Bernard Herrmann | 76 | 57.52 → 33.70 | 44.18 → 26.06 | 123.23 → 71.27 | 217.80 → 148.07 | 753.46 → 486.03 | 111075.85 → 8107.09 | 295 → 188 |
| John Williams | 76 | 21.84 → 14.22 | 15.16 → 9.68 | 37.32 → 19.47 | 109.43 → 86.57 | 820.64 → 573.47 | 26646.11 → 9168.04 | 880 → 191 |
| Ennio Morricone | 6 | 20.96 → 15.86 | 15.04 → 9.86 | 35.15 → 27.27 | 88.81 → 83.31 | 1045.89 → 997.30 | 3246.93 → 58714.42 | 72 → 65 |
| Dark Synth | 6 | 24.75 → 18.31 | 15.77 → 11.27 | 57.99 → 45.11 | 129.69 → 103.68 | 1191.69 → 1083.16 | 5967.27 → 2995.28 | 61 → 53 |
| Jerry Goldsmith | 6 | 88.04 → 48.68 | 62.69 → 38.54 | 183.02 → 89.39 | 491.72 → 215.22 | 2491.84 → 1824.89 | 6798.83 → 7860.84 | 276 → 138 |
| 80s Pop-Rock | 6 | 23.17 → 16.73 | 9.76 → 6.76 | 58.69 → 38.08 | 209.77 → 132.11 | 1529.18 → 1362.13 | 4247.71 → 11792.00 | 144 → 95 |
| CUSTOM | 6 | 9.96 → 7.62 | 4.36 → 3.27 | 17.57 → 11.07 | 147.69 → 125.63 | 486.27 → 479.13 | 6141.63 → 5571.62 | 26 → 26 |

## Windows: 194 gepaarte Fälle

| Profil | Fälle | Mittel | Median | p95 | p99 | p99,9 | Maximum | Überschreitungen |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Neutral | 6 | 31.82 → 20.84 | 24.90 → 15.40 | 62.00 → 40.40 | 127.85 → 98.90 | 203.55 → 190.65 | 636.90 → 429.50 | 0 → 0 |
| John Barry | 6 | 34.10 → 22.48 | 27.30 → 16.90 | 78.40 → 49.15 | 145.50 → 101.15 | 213.85 → 172.25 | 1398.80 → 860.80 | 3 → 0 |
| Bernard Herrmann | 76 | 83.21 → 41.12 | 73.25 → 36.05 | 138.20 → 71.40 | 187.65 → 108.80 | 371.55 → 189.30 | 3858.50 → 1727.30 | 30 → 7 |
| John Williams | 76 | 27.66 → 18.06 | 24.25 → 15.25 | 44.00 → 28.20 | 68.65 → 50.50 | 189.75 → 163.40 | 2886.30 → 2559.50 | 45 → 11 |
| Ennio Morricone | 6 | 27.52 → 18.19 | 25.30 → 16.00 | 51.00 → 39.50 | 74.80 → 58.50 | 133.25 → 97.70 | 296.40 → 317.40 | 0 → 0 |
| Dark Synth | 6 | 31.58 → 21.34 | 25.30 → 16.90 | 85.20 → 60.30 | 124.05 → 77.30 | 195.30 → 140.75 | 1696.80 → 855.40 | 1 → 0 |
| Jerry Goldsmith | 6 | 107.46 → 54.37 | 90.35 → 51.40 | 221.70 → 95.80 | 280.50 → 135.00 | 462.75 → 185.65 | 1650.10 → 698.10 | 1 → 0 |
| 80s Pop-Rock | 6 | 21.81 → 15.43 | 14.40 → 9.60 | 56.25 → 35.75 | 164.60 → 120.10 | 390.60 → 306.85 | 1085.70 → 922.90 | 0 → 0 |
| CUSTOM | 6 | 10.80 → 8.06 | 6.35 → 4.50 | 19.35 → 13.10 | 169.20 → 140.20 | 308.25 → 311.15 | 938.80 → 1450.60 | 0 → 0 |

## Linux lang: 24 gepaarte Fälle

| Profil | Fälle | Mittel | Median | p95 | p99 | p99,9 | Maximum | Überschreitungen |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Bernard Herrmann | 12 | 28.56 → 16.50 | 17.68 → 10.70 | 49.63 → 27.17 | 152.67 → 84.38 | 1311.75 → 834.02 | 131111.81 → 57688.26 | 3,215 → 1,691 |
| John Williams | 12 | 15.01 → 9.42 | 11.50 → 7.02 | 26.25 → 12.33 | 91.81 → 62.01 | 765.60 → 456.14 | 9839.40 → 35989.24 | 2,339 → 1,116 |
