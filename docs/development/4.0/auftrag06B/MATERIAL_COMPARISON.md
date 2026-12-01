# 06B – Tatsächlich erzeugtes musikalisches Material

48 Produktionsrenderings, acht Stile × drei Verläufe × Vorher/Nachher; jeweils 32 Takte, D, 100 BPM, 4/4, 48 kHz. Referenz: musikalischer 06A-Kern 110c378 (identisch mit 1182adf); Automatik eingeschaltet, interne alte Referenzwerte 1/10 %. **10 % ist ausschließlich eine reproduzierbare Referenzeingabe, kein musikalisches Ziel.** 06B ignoriert die alten Eingaben vollständig. Keine erzwungenen Katalogindizes. Unbegrenzte Wiedergabe ohne Aufbau, Hauptmelodie und deren Motivfunktion aktiv, Gegenstimme mit freier Linie (deren Motivfunktion AUS), reguläre Rollenschwellen. Der tatsächliche Prozessor wird separat mit beiden Motivschaltern geprüft. Die Begleitung wird nicht für Messwerte ausgedünnt oder verdichtet.

Statisch: XYZ (0,45/0,75/0,65). Langsame/schnelle Fahrt: die bestehenden Sinusverläufe P5/P6 aus `tools/development_probe.cpp`, Perioden 64/8 Takte, Wertebereich 0,07–0,93, identische zeitgestempelte Eingaben. `scripts/check_material06B.py` erzeugt Daten und Hördateien.

## Produktionsbefunde

„Wendungen“ zählt tatsächlich im laufenden Produktionsplan erreichte unterschiedliche stabile IDs. „Harmoniephasen“ zählt Wechsel des vollständigen harmonischen Inhalts inklusive Färbung, **nicht** ausschließlich neue Wendungen. Die geplante Harmonik ist kein Beweis, dass jeder ihrer Töne erklang. Note-ons sind tatsächlich ausgegeben; sämtliche Note-offs sind bilanziert. Keine Aktivitätsquote als Qualitätsziel.

| Stil | Verlauf | Note-ons A→B | Wendungen A→B | Harmoniephasen A→B |
|---|---|---:|---:|---:|
| Neutral | statisch | 816→1047 | 2→3 | 2→5 |
| Neutral | langsam | 735→945 | 5→6 | 5→7 |
| Neutral | schnell | 639→792 | 10→17 | 31→34 |
| John Barry | statisch | 981→1022 | 2→3 | 2→3 |
| John Barry | langsam | 784→762 | 7→8 | 7→8 |
| John Barry | schnell | 584→584 | 10→17 | 28→30 |
| Bernard Herrmann | statisch | 568→562 | 2→4 | 2→4 |
| Bernard Herrmann | langsam | 446→346 | 4→6 | 4→7 |
| Bernard Herrmann | schnell | 562→476 | 8→12 | 26→23 |
| John Williams | statisch | 1395→1415 | 2→2 | 4→4 |
| John Williams | langsam | 988→902 | 5→12 | 5→12 |
| John Williams | schnell | 721→714 | 9→18 | 32→39 |
| Ennio Morricone | statisch | 550→558 | 1→2 | 1→3 |
| Ennio Morricone | langsam | 597→587 | 4→4 | 4→5 |
| Ennio Morricone | schnell | 413→408 | 6→7 | 16→14 |
| Dark Synth | statisch | 1077→947 | 1→3 | 1→4 |
| Dark Synth | langsam | 790→768 | 4→7 | 4→8 |
| Dark Synth | schnell | 606→569 | 12→17 | 29→24 |
| Jerry Goldsmith | statisch | 1423→1433 | 2→2 | 6→6 |
| Jerry Goldsmith | langsam | 655→672 | 6→5 | 6→8 |
| Jerry Goldsmith | schnell | 623→599 | 16→16 | 33→30 |
| 80s Pop-Rock | statisch | 1651→1405 | 1→4 | 1→4 |
| 80s Pop-Rock | langsam | 1383→1152 | 8→7 | 8→7 |
| 80s Pop-Rock | schnell | 1053→976 | 9→17 | 30→32 |

Die Ergebnisse sind nicht pauschal dichter: Bei statischem XYZ steigt z. B. Neutral 816→1047, Herrmann sinkt 568→562 und Dark Synth 1077→947. Langsame/schnelle Fahrten können weniger oder mehr harmonische Phasen erreichen. Das Ziel ist geeignete, zusammenhängende Auswahl; eine höhere Anzahl allein belegt keine bessere Musik.

## Tatsächlich gespielte Figuren bei statischem XYZ

Anzahl unterschiedlicher zweitäktiger ausgegebener Figuren pro Ziel, normiert auf erste Tonhöhe, mit exakten Einsätzen/Dauern. Unterschiedliche Akkordlagen oder Grenzüberschreitungen können eine neue Signatur ergeben; dies ist **keine** Zahl vollständig gespielter kanonischer Vorlagen. Null bedeutet hier keine Ausgabe dieses Ziels im konkreten 32-Takt-Lauf, nicht dessen generelle Unerreichbarkeit.

| Stil | LF | KF | LB | KB | AR | TU | ST | GS | HM |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Neutral | 8 | 5 | 2 | 9 | 14 | 15 | 11 | 7 | 4 |
| John Barry | 0 | 5 | 0 | 4 | 16 | 14 | 12 | 8 | 2 |
| Bernard Herrmann | 8 | 6 | 3 | 3 | 11 | 0 | 14 | 12 | 2 |
| John Williams | 0 | 12 | 0 | 8 | 14 | 13 | 15 | 5 | 2 |
| Ennio Morricone | 10 | 0 | 1 | 0 | 13 | 12 | 10 | 7 | 3 |
| Dark Synth | 6 | 0 | 0 | 8 | 13 | 3 | 11 | 8 | 2 |
| Jerry Goldsmith | 5 | 2 | 2 | 13 | 11 | 1 | 13 | 3 | 2 |
| 80s Pop-Rock | 4 | 8 | 0 | 11 | 13 | 14 | 14 | 5 | 2 |

Die Quellenreferenzen inSUMMARY.json werden nur beim Anstieg physischer Note-ons berücksichtigt. Aliasquellen und nur geplantes Material sind nicht als vollständig gespielte Vorlagen gezählt. Motividentitäten stammen aus dem bestehenden Motivspeicher. Bereits eingeführte Originale werden nicht für bessere Vielfaltsstatistiken ersetzt.

## Kleine konkrete Notenbeispiele

Erste acht tatsächlich gespielteAR-Note-ons der statischen Beispiele. Zeit in Takten ab 0, MIDI-Notennummer (60 = C4), Velocity. Vollständige Dauern, Pausen und die übrigen Rollen in den MIDI-Dateien; diese Kurzlisten ersetzen keinen Hörvergleich.

### Neutral

A06A: 2.000:86(v68), 2.062:89(v61), 2.125:93(v65), 2.188:74(v67), 2.250:76(v69), 2.312:81(v67), 2.375:86(v68), 2.438:89(v61)

B06B: 1.250:81(v83), 1.312:77(v75), 1.375:73(v75), 1.438:69(v81), 1.500:65(v79), 1.562:61(v80), 1.625:81(v75), 1.688:76(v78)

### John Barry

A06A: 2.000:81(v74), 2.125:86(v77), 2.250:88(v75), 2.375:91(v80), 2.500:69(v76), 2.625:74(v81), 2.750:76(v83), 2.812:79(v79)

B06B: 1.000:74(v89), 1.500:73(v74), 2.000:69(v77), 2.125:65(v73), 2.250:62(v77), 2.375:85(v75), 2.500:69(v81), 2.625:73(v84)

### Bernard Herrmann

A06A: 2.000:68(v66), 2.125:72(v66), 2.250:76(v66), 2.375:80(v66), 2.500:64(v66), 2.625:68(v66), 2.750:72(v66), 2.875:76(v66)

B06B: 1.000:75(v66), 1.125:78(v66), 1.250:63(v66), 1.375:66(v66), 1.500:70(v66), 1.625:75(v66), 1.750:78(v66), 1.875:63(v66)

### Jerry Goldsmith

A06A: 2.000:80(v80), 2.062:83(v73), 2.125:87(v77), 2.188:68(v79), 2.250:71(v81), 2.312:75(v79), 2.375:80(v80), 2.438:83(v73)

B06B: 2.000:68(v88), 2.062:71(v75), 2.125:75(v82), 2.188:80(v74), 2.250:83(v81), 2.312:87(v77), 2.375:68(v80), 2.438:71(v72)

### 80s Pop-Rock

A06A: 0.000:74(v78), 0.062:77(v79), 0.125:81(v82), 0.188:74(v81), 0.250:77(v86), 0.312:81(v73), 0.375:74(v83), 0.438:76(v76)

B06B: 0.000:74(v88), 0.062:81(v81), 0.125:86(v81), 0.188:74(v74), 0.250:80(v84), 0.312:86(v72), 0.375:74(v81), 0.438:81(v72)

## Abdeckung und Grenzen

Die fokussierte AutonomousSelection-Prüfung lässt alle 407 stilbezogenen Katalogeinträge an ihren eigenenXYZ-Ankern zu (48/46/54/49/14/94/63/39 entsprechend den stabilenProfilIDs). Das ist ein vollständiger **Ankerzugangstest**, keine exhaustive Hörabnahme aller Vorlagen und Kombinationen. Die 48 Produktionsrenderings ergänzen ihn durch tatsächliches MIDI. Ausgangsdaten, Profilgewichte und kanonische Bibliotheken wurden nicht entfernt oder geändert. Instrumenten-, Kontext-, Harmonie- und Rollenprüfungen bleiben maßgeblich; ungeeignetes Material darf pausieren.

[MIDI-A/B-Paket](validation/material/MATERIAL_AB_MIDI.zip):32 Dateien, acht Stile × statisch/langsam × A/B. Gleiche externen Patches und gleiche DAW-Einstellungen verwenden. Vorher undNachher nacheinander hören, nicht gleichzeitig. [Rohdaten](validation/material/MATERIAL_RAW.zip), [Messzusammenfassung](validation/material/SUMMARY.json). Die musikalische Kohärenz und Zurückhaltung müssen praktisch gehört werden. Keine automatische Qualitätsabnahme aus diesen Zahlen.
