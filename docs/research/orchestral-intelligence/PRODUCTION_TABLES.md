# Abgeleitete Produktionsdaten

Alle Zahlen sind MIDI-Beobachtungen, keine musikalischen Sollquoten. Quellen und methodische Grenzen: QUALITY_AUDIT.md. 29 Fälle je Stil, CUSTOM zusätzlich mit JAM und zwei weiteren gespeicherten Feldern.

## Natürliche Material- und Instrumentenerreichbarkeit

Die „gehört“-IDs sind bestehende Runtime-Beobachtungen in Viertelnoten-Snapshots; bei sehr kurzen Gedanken kann diese Liste unvollständig sein. Note-on-Zahlen stammen dagegen vollständig aus der tatsächlichen MIDI-Ausgabe. Unterschiedliche Falllängen nicht als Stilranking vergleichen.

| Stil | Pool | beobachtete Wendungs-IDs | HM / GS Note-ons | Piano / Horns / Trumpets / Low Brass Note-ons | tatsächlich beobachtete Colour-IDs |
|---|---:|---:|---:|---:|---|
| Neutral | 48 | 43 | 369 / 413 | 531 / 816 / 0 / 0 | 500001, 500011, 510017 |
| John Barry | 46 | 43 | 615 / 591 | 341 / 21 / 0 / 0 | 500001, 500005, 510001, 510002 |
| Bernard Herrmann | 54 | 45 | 402 / 299 | 4 / 0 / 1 / 4 | 500010, 510012 |
| John Williams | 49 | 44 | 577 / 558 | 24 / 0 / 0 / 128 | 500010, 500011, 510010 |
| Ennio Morricone | 14 | 14 | 507 / 489 | 304 / 0 / 0 / 0 | 500001, 500005 |
| Dark Synth | 94 | 68 | 414 / 5419 | 27 / 0 / 0 / 0 | 500010 |
| Jerry Goldsmith | 63 | 56 | 518 / 322 | 0 / 3 / 0 / 1 | 510015 |
| 80s Pop-Rock | 39 | 38 | 403 / 3397 | 7349 / 0 / 0 / 0 | keine (Pop-Piano läuft als Stock-Pad) |
| Howard Shore | 78 | 55 | 737 / 450 | 0 / 37 / 123 / 22 | 510003, 510007 |
| X-MAS | 50 | 34 | 683 / 672 | 962 / 6 / 24 / 4 | 500004, 510008 |
| Cinematic Americana | 71 | 50 | 778 / 626 | 2696 / 444 / 164 / 199 | 500001, 500002, 500003, 500005, 500006, 500007, 500008, 510004, 510005, 510006, 510009, 510013 |
| CUSTOM (ruhiges Barry-Feld) | gespeichert | 2 | 0 / 0 | 846 / 0 / 0 / 0 | 500001 |

## Unverändertes XYZ über 256 Takte

X/Y/Z = 50/50/50 %, Seed 23, D, 100 BPM, 4/4. „Wendungen“ zählt IDs, nicht Slots. Unterbrechungen sind Rollenpausen, nicht automatisch Fehler. CUSTOM hier nur das ruhige Zweipunkt-Barry-Feld.

| Stil | Wendungen | HM Noten / klingende Zeit / längste Pause in Takten | GS Noten / klingende Zeit / längste Pause in Takten | maximale Horn-Note in Takten |
|---|---:|---|---|---:|
| Neutral | 6 | 73 / 15.1 % / 32.00 | 81 / 17.4 % / 32.00 | 6.00 |
| John Barry | 3 | 39 / 8.1 % / 74.00 | 109 / 17.9 % / 18.00 | 0.00 |
| Bernard Herrmann | 6 | 27 / 3.3 % / 55.25 | 50 / 18.1 % / 22.00 | 0.00 |
| John Williams | 4 | 97 / 9.7 % / 15.00 | 102 / 16.6 % / 17.00 | 0.00 |
| Ennio Morricone | 11 | 93 / 18.7 % / 14.00 | 89 / 17.3 % / 31.44 | 0.00 |
| Dark Synth | 5 | 68 / 24.9 % / 22.00 | 1516 / 20.6 % / 8.07 | 0.00 |
| Jerry Goldsmith | 4 | 75 / 19.2 % / 20.00 | 56 / 14.5 % / 24.12 | 0.00 |
| 80s Pop-Rock | 3 | 93 / 17.7 % / 14.62 | 656 / 32.0 % / 14.00 | 0.00 |
| Howard Shore | 17 | 95 / 14.7 % / 22.00 | 30 / 5.5 % / 138.50 | 0.00 |
| X-MAS | 9 | 92 / 9.3 % / 16.75 | 104 / 8.5 % / 35.81 | 0.00 |
| Cinematic Americana | 15 | 114 / 14.9 % / 20.75 | 112 / 6.6 % / 28.38 | 3.50 |
| CUSTOM (ruhiges Barry-Feld) | 1 | 0 / 0.0 % / 256.00 | 0 / 0.0 % / 256.00 | 0.00 |

## Zusätzliche tatsächlich gespeicherte CUSTOM-Mischfelder

| Feld | Fälle | tatsächlich beobachtete Herkunftsstile | HM / GS Noten | Piano / Horns / Trumpets / Low Brass |
|---|---:|---|---:|---:|
| CUSTOM-Mix5 | 18 | Neutral, John Williams, Ennio Morricone, Jerry Goldsmith, 80s Pop-Rock | 562 / 278 | 4884 / 198 / 0 / 240 |
| CUSTOM-Mix8 | 18 | Neutral, John Barry, John Williams, Ennio Morricone, Jerry Goldsmith, 80s Pop-Rock | 2070 / 796 | 312 / 264 / 0 / 0 |

Die Wege erreichen nicht jeden Punkt jedes Feldes. Nicht beobachtete Herrmann-/Dark-Synth-Punkte in Mix8 sind kein Beweis technischer Unerreichbarkeit. Gespeicherte Quellenintensität und aktuelle CUSTOM-Feldkoordinate sind verschiedene Größen.

## Ganze Rollenbilanz

| Rolle | Note-ons insgesamt | Fälle mit mindestens einem Note-on | Null-Gates (gleiches Sample) |
|---|---:|---:|---:|
| LF | 38240 | 366 | 449 |
| KF | 166722 | 270 | 253 |
| LB | 13539 | 351 | 16 |
| KB | 48720 | 247 | 0 |
| AR | 120653 | 280 | 4 |
| TU | 9418 | 229 | 0 |
| ST | 7891 | 250 | 0 |
| GS | 14310 | 290 | 16 |
| HM | 8635 | 316 | 8 |
| PIANO | 18280 | 165 | 0 |
| HORNS | 1789 | 73 | 0 |
| TRUMPETS | 312 | 13 | 0 |
| LOW_BRASS | 598 | 25 | 0 |

DRUMS war in dieser natürlichen Matrix absichtlich AUS (Werkseinstellung); keine erfundene Drum-Abdeckung. Quellprüfung und wiederverwendete tatsächliche P2-Prozessor-/Exportprüfung mit Drums: QUALITY_AUDIT.md.
