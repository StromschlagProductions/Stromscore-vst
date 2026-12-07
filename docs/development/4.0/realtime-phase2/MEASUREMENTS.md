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

## Linux lang: 24 gepaarte Fälle

| Profil | Fälle | Mittel | Median | p95 | p99 | p99,9 | Maximum | Überschreitungen |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Bernard Herrmann | 12 | 28.56 → 16.50 | 17.68 → 10.70 | 49.63 → 27.17 | 152.67 → 84.38 | 1311.75 → 834.02 | 131111.81 → 57688.26 | 3,215 → 1,691 |
| John Williams | 12 | 15.01 → 9.42 | 11.50 → 7.02 | 26.25 → 12.33 | 91.81 → 62.01 | 765.60 → 456.14 | 9839.40 → 35989.24 | 2,339 → 1,116 |
