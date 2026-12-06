# Auswertung der gespeicherten Prozessormessungen

Durch `analyze.py` aus den Rohdaten erzeugt. Alle Zeitwerte in µs. Pro Fall sind sämtliche Statistiken in `BLOCK_METRICS.csv` enthalten. Keine Zusammenlegung unterschiedlicher Blockgrößen zu einem scheinbaren Perzentil.

Die Tabellen zeigen den **Median der pro Lauf gemessenen** Mittelwerte und Perzentile, das größte Einzelblockmaximum und die **Summe** der Budgetüberschreitungen. Die Eingaben unterscheiden sich zwischen den Fällen; „vor → nach“ vergleicht jeweils exakt dieselben Eingaben. Windows: hochauflösende Wandzeit, nicht die grob quantisierte GetThreadTimes-Uhr.

## Linux: 170 gepaarte Fälle

| Profil | Fälle | Mittel | Median | p95 | p99 | p99,9 | Maximum | Überschreitungen |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Neutral | 6 | 25.56 → 22.69 | 15.21 → 14.09 | 72.68 → 68.54 | 164.06 → 160.89 | 1210.68 → 736.56 | 35992.07 → 4710.12 | 153 → 120 |
| John Barry | 6 | 47.00 → 26.57 | 17.09 → 15.34 | 170.06 → 71.46 | 399.56 → 160.58 | 1285.96 → 464.41 | 7744.48 → 3431.99 | 82 → 13 |
| Bernard Herrmann | 64 | 97.93 → 57.06 | 48.85 → 47.43 | 350.43 → 123.17 | 569.30 → 209.30 | 1691.79 → 600.77 | 79547.93 → 18686.60 | 6,259 → 89 |
| John Williams | 64 | 25.78 → 22.52 | 16.44 → 15.44 | 49.71 → 42.93 | 128.01 → 117.96 | 761.22 → 407.40 | 10555.67 → 4909.73 | 9,235 → 38 |
| Ennio Morricone | 6 | 19.23 → 23.95 | 15.45 → 15.17 | 39.38 → 54.92 | 100.92 → 118.72 | 272.54 → 358.63 | 2424.37 → 2426.04 | 17 → 12 |
| Dark Synth | 6 | 25.25 → 22.43 | 16.50 → 15.74 | 65.82 → 61.44 | 142.58 → 121.12 | 355.65 → 340.23 | 2030.96 → 6175.30 | 2 → 7 |
| Jerry Goldsmith | 6 | 79.89 → 82.15 | 62.73 → 63.21 | 170.83 → 190.99 | 258.08 → 305.01 | 564.18 → 630.56 | 8203.87 → 4884.68 | 16 → 29 |
| 80s Pop-Rock | 6 | 19.14 → 18.51 | 9.99 → 9.67 | 56.47 → 57.54 | 179.07 → 168.91 | 386.20 → 450.37 | 4814.64 → 1586.79 | 4 → 1 |
| CUSTOM | 6 | 19.05 → 9.65 | 4.26 → 4.35 | 30.57 → 19.83 | 749.93 → 146.99 | 1034.40 → 472.55 | 3681.44 → 43360.58 | 31 → 1 |

## Windows: 170 gepaarte Fälle

| Profil | Fälle | Mittel | Median | p95 | p99 | p99,9 | Maximum | Überschreitungen |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Neutral | 6 | 27.16 → 24.67 | 21.75 → 19.00 | 54.90 → 50.75 | 119.85 → 107.10 | 180.35 → 172.60 | 501.60 → 500.80 | 0 → 0 |
| John Barry | 6 | 49.02 → 25.69 | 23.95 → 20.65 | 168.10 → 59.75 | 230.10 → 113.70 | 415.70 → 159.80 | 4306.20 → 1061.50 | 29 → 0 |
| Bernard Herrmann | 64 | 118.68 → 64.58 | 68.65 → 63.35 | 407.10 → 119.75 | 570.80 → 161.70 | 947.40 → 316.85 | 6994.10 → 2385.80 | 9,323 → 10 |
| John Williams | 64 | 26.93 → 23.23 | 22.75 → 19.95 | 41.10 → 35.90 | 74.05 → 66.10 | 169.35 → 162.05 | 9704.70 → 1858.20 | 9,114 → 16 |
| Ennio Morricone | 6 | 22.57 → 21.48 | 21.00 → 19.80 | 37.65 → 36.40 | 60.05 → 58.15 | 101.05 → 97.55 | 512.40 → 297.80 | 0 → 0 |
| Dark Synth | 6 | 28.49 → 23.71 | 21.30 → 19.30 | 72.75 → 63.45 | 120.15 → 91.80 | 157.55 → 162.80 | 823.50 → 806.10 | 0 → 0 |
| Jerry Goldsmith | 6 | 86.32 → 80.13 | 70.40 → 66.40 | 179.30 → 163.15 | 222.10 → 205.25 | 325.35 → 291.65 | 819.40 → 791.40 | 0 → 0 |
| 80s Pop-Rock | 6 | 18.23 → 16.93 | 11.80 → 11.10 | 44.10 → 41.60 | 136.85 → 129.85 | 265.80 → 265.70 | 752.10 → 741.70 | 0 → 0 |
| CUSTOM | 6 | 19.21 → 8.41 | 5.00 → 5.00 | 24.90 → 15.00 | 816.00 → 129.20 | 836.30 → 242.45 | 2631.80 → 1090.50 | 24 → 0 |

## Linux lang: 24 gepaarte Fälle

| Profil | Fälle | Mittel | Median | p95 | p99 | p99,9 | Maximum | Überschreitungen |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Bernard Herrmann | 12 | 65.00 → 57.35 | 47.94 → 46.56 | 147.82 → 107.06 | 284.14 → 186.17 | 1170.74 → 533.10 | 62119.31 → 25058.80 | 231 → 73 |
| John Williams | 12 | 26.99 → 20.91 | 18.14 → 16.54 | 37.60 → 39.74 | 127.59 → 98.66 | 1096.99 → 225.21 | 41783.11 → 3867.34 | 288 → 6 |

## Historie: 128 Samples / 48 kHz, hektischer unterer Feldweg, Z0, Seed23

Zwei Wiederholungen je Stand. Darstellung beider Werte, keine Vermischung der Historienstände.

| Profil | Stand | p99,9 CPU | Maximum CPU | Überschreitungen |
|---|---|---:|---:|---:|
| Bernard Herrmann | M3 | 3230.362 / 4552.731 | 6472.918 / 7722.461 | 96 / 268 |
| Bernard Herrmann | M4 | 3195.959 / 5593.895 | 7934.843 / 9190.148 | 110 / 345 |
| Bernard Herrmann | M5 | 2429.098 / 3127.967 | 5799.89 / 4849.195 | 23 / 77 |
| Bernard Herrmann | M6 | 1874.337 / 2138.166 | 3318.315 / 3632.028 | 7 / 9 |
| John Williams | M3 | 2256.137 / 2232.33 | 4058.796 / 4813.466 | 10 / 10 |
| John Williams | M4 | 2459.983 / 2434.694 | 8974.398 / 4806.16 | 22 / 13 |
| John Williams | M5 | 3208.757 / 3282.696 | 5305.479 / 7120.319 | 227 / 220 |
| John Williams | M6 | 3333.157 / 3766.35 | 7316.795 / 6788.129 | 217 / 229 |
