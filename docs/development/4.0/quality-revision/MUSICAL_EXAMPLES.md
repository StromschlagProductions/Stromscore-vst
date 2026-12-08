# Reproduzierbare musikalische Messbeispiele

Basis 397b6d1 gegenüber Runtime 600748d; D, 100 BPM, 4/4, 64 Takte, Seed 23, UNRUHE 0. Die Rohfolgen sind tatsächliche Generator-Ausgaben mit Allokationswächter und vollständiger physischer Note-on/off-Bilanz. Die getrennten A/B-MIDIs in listening stammen zusätzlich aus dem tatsächlichen Plugin-Prozessor.

„Familien“ zählt die ausgewählten Quellfamilien der Rollen, nicht gleichzeitig klingende Noten und nicht musikalische Qualität. Ein Gedanken-Eintritt ist eine Kombination aus Wendungs-ID und Eintrittszeit, kein einzelner Akkordwechsel.

| Stil | Weg | Eintritte A/B | Zeit in späteren Slots A/B | ausgewählte Familien A/B |
|---|---|---:|---:|---:|
| Shore | statisch 30/10 | 8/8 | 75.0/75.0 % | 2.91/0.62 |
| Shore | kleine Dreiecksfahrt | 8/13 | 75.0/57.0 % | 2.88/0.45 |
| Shore | große Dreiecksfahrt | 28/47 | 45.7/43.0 % | 3.12/1.26 |
| Shore | Sprünge | 16/16 | 60.9/62.5 % | 3.00/1.00 |
| Shore | statisch 10/3 | 8/8 | 75.0/75.0 % | 1.96/0.12 |
| X-MAS | statisch 30/10 | 8/8 | 75.0/75.0 % | 5.00/1.32 |
| X-MAS | kleine Dreiecksfahrt | 17/11 | 49.2/69.1 % | 4.09/1.39 |
| X-MAS | große Dreiecksfahrt | 37/35 | 48.4/63.7 % | 3.87/1.40 |
| X-MAS | Sprünge | 16/16 | 65.6/65.6 % | 4.25/1.04 |
| X-MAS | statisch 10/3 | 8/8 | 75.0/75.0 % | 3.00/0.38 |
| Americana | statisch 30/10 | 8/8 | 75.0/75.0 % | 3.38/1.69 |
| Americana | kleine Dreiecksfahrt | 16/16 | 57.0/55.1 % | 3.07/1.45 |
| Americana | große Dreiecksfahrt | 49/45 | 38.3/48.4 % | 3.38/1.27 |
| Americana | Sprünge | 16/16 | 65.6/65.6 % | 3.23/1.50 |
| Americana | statisch 10/3 | 9/8 | 73.4/76.6 % | 3.03/1.00 |

Die große Shore-Fahrt hat mehr Eintritte (28 → 47), obwohl die Begleitquellen geordneter ausgewählt werden. Die Revision behauptet daher keine allgemeine Senkung der Wechselhäufigkeit. Die neuen halbtaktigen und längeren Quellen verändern die verfügbare Materiallandschaft. Gerade diese Fahrt sollte im Hörtest gezielt geprüft werden.

## Konkrete klingende Ereignisse

Zeit q in Viertelnoten ab Start; MIDI-Notennummern sind eindeutig und unabhängig von DAW-Oktavnamen. Die folgenden Originalereignisse sind keine erfundenen Filmthemen.

### Shore: untere Fahrt, Seed 23

| Rolle | Einsatz q | Noten | Velocity | Quelle | Harmonie |
|---|---:|---|---|---|---|
| LF | 0 | 50,57,69,45,62 | 41,41,41,41,60 | 0 | 100001 |
| LF | 8 | 65 | 42 | 0 | 100001 |
| LF | 16 | 62 | 43 | 0 | 100004 |
| LF | 24 | 49 | 44 | 0 | 100004 |
| LB | 0 | 38 | 49 | 0 | 100001 |
| LB | 16 | 38 | 62 | 101032 | 100004 |
| LB | 24 | 34 | 62 | 101032 | 100004 |
| LB | 32 | 38 | 62 | 101032 | 100004 |
| LB | 39 | 38 | 52 | 0 | 100004 |
| LB | 40 | 42 | 52 | 0 | 100004 |
| LB | 48 | 38 | 53 | 0 | 100004 |
| LB | 84 | 34 | 53 | 0 | 100004 |
| HM | 73 | 70 | 56 | 0 | 100009 |
| HM | 76 | 69 | 56 | 0 | 100004 |
| HM | 176 | 69 | 55 | 0 | 100004 |
| HM | 181 | 69 | 55 | 0 | 100009 |
| HM | 193 | 74 | 62 | 0 | 100009 |
| HM | 194 | 66 | 62 | 0 | 100009 |
| HM | 209 | 74 | 62 | 0 | 100004 |
| HM | 210 | 65 | 62 | 0 | 100004 |
| GS | 48 | 69 | 55 | 0 | 100004 |
| GS | 53 | 69 | 55 | 0 | 100009 |
| GS | 61 | 70 | 56 | 0 | 100009 |
| GS | 64 | 69,76 | 56,69 | 0 | 100015 |
| GS | 65 | 74 | 62 | 0 | 100009 |
| GS | 66 | 66 | 62 | 0 | 100009 |
| GS | 80 | 77 | 69 | 0 | 100004 |

Quelle 0 bezeichnet hier generative Harmonie/Motiv- oder gehaltene Ankerausgabe; sie ist kein Beweis für fehlendes Quellmaterial. Die genaue LF-/LB-Dauer und die Note-offs stehen in der zugehörigen Ereignisdatei.

### X-MAS: untere Fahrt, Seed 23

| Rolle | Einsatz q | Noten | Velocity | Quelle | Harmonie |
|---|---:|---|---|---|---|
| LF | 0 | 53,57,62,64 | 41,41,41,41 | 0 | 110002 |
| LF | 8 | 60 | 42 | 0 | 110002 |
| LF | 16 | 62,58 | 43,58 | 0 | 110002 |
| LF | 20 | 58 | 43 | 0 | 110002 |
| LB | 0 | 38 | 60 | 111032 | 110002 |
| LB | 8 | 41 | 60 | 111032 | 110002 |
| LB | 16 | 34 | 50 | 0 | 110002 |
| LB | 20 | 34 | 60 | 111032 | 110002 |
| LB | 24 | 33 | 60 | 111032 | 110002 |
| LB | 30 | 38 | 51 | 0 | 110004 |
| LB | 38 | 38 | 52 | 0 | 110004 |
| LB | 40 | 38 | 60 | 111032 | 110004 |
| AR | 7.51777777778 | 57 | 60 | 111094 | 110002 |
| AR | 8.64222222222 | 60 | 54 | 111094 | 110002 |
| AR | 9 | 57 | 60 | 111094 | 110002 |
| AR | 9.5 | 64 | 50 | 111094 | 110002 |
| AR | 10 | 60 | 54 | 111094 | 110002 |
| AR | 10.5 | 57 | 60 | 111094 | 110002 |
| AR | 11.2133333333 | 64 | 50 | 111094 | 110002 |
| AR | 11.5 | 60 | 54 | 111094 | 110002 |
| HM | 174 | 69 | 55 | 0 | 110004 |
| HM | 182 | 69 | 56 | 0 | 110004 |
| GS | 46 | 69 | 55 | 0 | 110004 |
| GS | 54 | 69 | 56 | 0 | 110004 |
| GS | 62 | 69 | 56 | 0 | 110006 |
| GS | 64 | 76 | 69 | 0 | 110006 |
| GS | 66 | 74 | 62 | 0 | 110006 |
| GS | 67 | 81 | 62 | 0 | 110004 |
| GS | 80 | 77 | 69 | 0 | 110004 |
| GS | 82 | 74 | 62 | 0 | 110004 |

Quelle 0 bezeichnet hier generative Harmonie/Motiv- oder gehaltene Ankerausgabe; sie ist kein Beweis für fehlendes Quellmaterial. Die genaue LF-/LB-Dauer und die Note-offs stehen in der zugehörigen Ereignisdatei.

### Americana: untere Fahrt, Seed 23

| Rolle | Einsatz q | Noten | Velocity | Quelle | Harmonie |
|---|---:|---|---|---|---|
| LF | 0 | 45,62,74,81 | 41,41,41,41 | 0 | 120001 |
| LF | 8 | 46,65,72,82 | 42,42,42,42 | 0 | 120001 |
| LB | 0 | 38 | 49 | 0 | 120001 |
| LB | 16 | 37 | 50 | 0 | 120003 |
| LB | 20 | 36 | 50 | 0 | 120003 |
| LB | 24 | 35 | 51 | 0 | 120003 |
| LB | 26 | 38 | 51 | 0 | 120005 |
| LB | 44 | 38 | 58 | 121102 | 120006 |
| LB | 48 | 38 | 58 | 121102 | 120006 |
| LB | 52 | 38 | 58 | 121102 | 120006 |
| AR | 0 | 45 | 52 | 121084 | 120001 |
| AR | 1.5 | 74 | 46 | 121084 | 120001 |
| AR | 3 | 62 | 48 | 121084 | 120001 |
| AR | 5 | 81 | 44 | 121084 | 120001 |
| AR | 7 | 62 | 42 | 121084 | 120001 |
| AR | 8 | 46 | 52 | 121084 | 120001 |
| AR | 9.5 | 72 | 46 | 121084 | 120001 |
| AR | 11 | 65 | 48 | 121084 | 120001 |
| HM | 74 | 69 | 56 | 0 | 120006 |
| HM | 180 | 69 | 55 | 0 | 120006 |
| HM | 184 | 69 | 56 | 0 | 120006 |
| HM | 210 | 69 | 55 | 0 | 120006 |
| GS | 52 | 69 | 55 | 0 | 120006 |
| GS | 56 | 69 | 56 | 0 | 120006 |
| GS | 60 | 69 | 56 | 0 | 120006 |
| GS | 63 | 69 | 56 | 0 | 120009 |
| GS | 64 | 62 | 69 | 0 | 120009 |
| GS | 65 | 69 | 62 | 0 | 120009 |
| GS | 68 | 69 | 62 | 0 | 120006 |
| GS | 70 | 64 | 62 | 0 | 120006 |

Quelle 0 bezeichnet hier generative Harmonie/Motiv- oder gehaltene Ankerausgabe; sie ist kein Beweis für fehlendes Quellmaterial. Die genaue LF-/LB-Dauer und die Note-offs stehen in der zugehörigen Ereignisdatei.

## Motivvielfalt: ausdrücklich begrenztes Ergebnis

Die 66-Szenarien-Matrix weist bei Americana vor der Revision drei, danach fünf unterschiedliche gespeicherte Quellmotiv-IDs nach. Bei Shore bleiben es zwei; bei X-MAS sinkt dieser Nachweis von zwei auf eine. Das sind beobachtete IDs dieser konkreten Wege, keine globale Erreichbarkeitsstatistik. Das neue freie-zu-autorisierte-Motiv-Fenster ist gezielt geprüft, garantiert aber keine vollständige Abdeckung aller registrierten Motive. Eine pauschale Behauptung, die hörbare Motivvielfalt aller drei Profile sei bereits verbessert, wäre anhand dieser Daten nicht begründet. Längere Motivplanung bleibt außerhalb dieses Pakets.

## Harmonie und Besitz

151.482 Vorher- und 153.976 Nachher-LF-Notenmomentaufnahmen wurden gegen den jeweils tatsächlich ausgeführten Akkord geprüft. Die 48 zunächst auffälligen Nachher-Snapshots sind der ausdrücklich gebundene obere Pedalton A (MIDI 45 in D) in HS-H09; der aktive Besitzer ist layerAnchor, highPedal 43 + Tonart 2. Die autorisierte Pedaldissonanz bleibt erhalten. Nach dieser getrennten Lizenzprüfung zeigt die Matrix keinen nicht autorisierten alten harmonischen Kontext. Das beweist nicht sämtliche denkbaren Parameterkombinationen.

Die diagnostischen Ablationen m1 (ohne rhythmische Layer/HM), m2 (Harmonie halten) und m3 (ohne Morphing) sind interne Vergleichswerkzeuge. Sie werden nicht zu neuen Bedienoptionen. Frühe Kontext-Snapshots mit dem beschriebenen Messfehler stehen ausdrücklich nur komprimiert unter intermediate und dienen nicht als harmonischer Qualitätsnachweis.
