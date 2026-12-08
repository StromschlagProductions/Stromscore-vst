# 03 · Harmonischer Materialkatalog X-MAS

50 eigenständige, transponierbare Modelle; 11 davon auch für AMERICANA geeignet (Profil XA).

## Lesehilfe

- **Tonzentrum = Offset 0** = die vom Anwender gewählte globale Tonart. Kein Modell verschiebt sie dauerhaft; lokale Medianten und umgelenkte Kadenzen kehren innerhalb der Periode zurück (geprüft: jedes Modell enthält Tonika-Grundton oder Tonika-Bass).
- **Akkord-Code** `Grundton:Qualität[/Bass]`, Akkordsymbole beispielhaft in C. Dauern in Vierteln (4/4).
- **Symmetrische Akkorde** (übermäßig `aug`, vollvermindert `o7`) werden immer mit **Grundton = Bass** notiert. Gleiche Tonmenge bedeutet gleichen Tonvorrat – C+, E+ und A♭+ sind derselbe Klang; ein Wechsel zwischen ihnen wäre nur eine Bassbewegung. Funktionsnamen (z. B. „♯ii°7“) stehen nur im Text.
- **o7 ≠ ø7:** `o7` = vollvermindert (0, 3, 6, 9), `ø7` = halbvermindert (0, 3, 6, 10).
- **Voicing** als MIDI-Noten im Beispiel C (Offset 0 = MIDI 48): `Bass ‖ Oberstimmen`. Voicings sind so gewählt, dass auch der Rücksprung vom Periodenende zum Anfang glatt ist.
- **Zeitlich kompatible Motive** = Motive, deren Töne an allen Schwerpunkten und Akkordwechseln zum tatsächlichen Akkordverlauf dieses Modells passen (Taktversatz in Klammern).
- **Bedrohter Zwilling** = vorberechnete UNRUHE-Variante mit identischem Register: je Akkord ein („leicht“) oder zwei („stark“) Töne um einen Halbton verschoben.

### Qualitätscodes

| Code | Intervalle | Bedeutung |
|---|---|---|
| M | 0,4,7 | Dur-Dreiklang |
| m | 0,3,7 | Moll-Dreiklang |
| 5 | 0,7 | terzloser Quintklang |
| sus2 | 0,2,7 | Sekundvorhalt-Klang (sus2) |
| sus4 | 0,5,7 | Quartvorhalt-Klang (sus4) |
| add9 | 0,2,4,7 | Dur mit hinzugefügter None |
| madd9 | 0,2,3,7 | Moll mit hinzugefügter None |
| maj7 | 0,4,7,11 | Dur mit großer Septime |
| m7 | 0,3,7,10 | Moll mit kleiner Septime |
| 7 | 0,4,7,10 | Dominantseptakkord |
| 7sus4 | 0,5,7,10 | Quartvorhalt mit kleiner Septime |
| m6 | 0,3,7,9 | Moll mit großer Sexte |
| M6 | 0,4,7,9 | Dur mit großer Sexte |
| mMaj7 | 0,3,7,11 | Moll mit großer Septime |
| o | 0,3,6 | verminderter Dreiklang |
| o7 | 0,3,6,9 | vollverminderter Septakkord |
| ø7 | 0,3,6,10 | halbverminderter Septakkord |
| aug | 0,4,8 | übermäßiger Dreiklang |
| tt | 0,6 | Tritonus-Dyade |
| 69 | 0,2,4,7,9 | Dur mit Sexte und None (6/9) |
| maj9 | 0,2,4,7,11 | Dur mit großer Septime und None |
| 9 | 0,2,4,7,10 | Dominantseptnonakkord |
| 7b9 | 0,1,4,7,10 | Dominantseptakkord mit kleiner None |
| m9 | 0,2,3,7,10 | Moll mit kleiner Septime und None |
| maj7#5 | 0,4,8,11 | übermäßiger Dreiklang mit großer Septime |
| 7#5 | 0,4,8,10 | übermäßiger Dreiklang mit kleiner Septime |
| maj7#11 | 0,4,6,7,11 | Dur mit großer Septime und übermäßiger Undezime (lydisch) |
| add#11 | 0,4,6,7 | Dur mit hinzugefügter ♯11 (lydisch) |

## Übersicht

| ID | Name | Profil | Region | X | Y | System | Folge in C | Takte | Prio | Zwilling |
|---|---|---|---|---|---|---|---|---|---|---|
| H01 | Schneestille | XA | Schneestille | 0,06 | 0,03 | modal | C5 – Csus2 – Fsus2/C – B♭sus2/C | 8 | 1 | – |
| H02 | Gefrorener See | X | Schneestille | 0,11 | 0,09 | diatonisch | Cm(add9) – E♭maj7 – A♭maj7 – Gsus4 | 8 | 2 | – |
| H03 | Leere Straße | XA | Schneestille | 0,17 | 0,06 | modal | Cm – Fm/C – A♭maj7/C – Cm(add9) | 8 | 1 | – |
| H04 | Frostlinie | XA | Einsame Laterne | 0,22 | 0,14 | diatonisch | Cm – Cm(maj7) – Cm7 – Cm6 | 8 | 1 | – |
| H05 | Offener Winterschluss | X | Einsame Laterne | 0,32 | 0,12 | diatonisch | Cm – E♭ – B♭ – A♭maj7 | 4 | 1 | – |
| H06 | Einsame Laterne | X | Einsame Laterne | 0,30 | 0,07 | diatonisch | Cadd9 – Fm/C – Csus2 – C5 | 8 | 1 | – |
| H07 | Magische Nacht | X | Magische Nacht | 0,44 | 0,05 | chromatisch-mediantisch | Cadd9 – A♭/C – Cadd9 – A♭maj7/C | 8 | 1 | ja |
| H08 | Mondglanz | XA | Magische Nacht | 0,50 | 0,12 | modal | Cmaj7 – D/C – C6/9 – D/C | 8 | 1 | ja |
| H09 | Sternenkette | X | Magische Nacht | 0,40 | 0,16 | chromatisch-mediantisch | C – A♭/C – E/C – Cadd9 | 8 | 2 | – |
| H10 | Funkelnder Stern | X | Schneefeld im Mondlicht | 0,58 | 0,07 | diatonisch | C – C°7 – C – Cadd9 | 4 | 1 | ja |
| H11 | Schneefeld | XA | Schneefeld im Mondlicht | 0,66 | 0,04 | diatonisch | Csus2 – Cadd9 – Fsus2/C – C6/9 | 8 | 2 | ja |
| H12 | Aufziehende Spieluhr | X | Schneefeld im Mondlicht | 0,62 | 0,17 | diatonisch | C – C+ – C6 – C7 – F – Fm | 8 | 1 | ja |
| H13 | Schneekugel | X | Schneefeld im Mondlicht | 0,60 | 0,15 | diatonisch | Cadd9 – Am – A♭ – Gsus4 | 4 | 2 | – |
| H14 | Kerzenlicht | X | Kerzenlicht | 0,84 | 0,04 | diatonisch | Cmaj7 – C6 – Cadd9 – Fmaj9/C | 8 | 1 | ja |
| H15 | Stilles Zuhause | XA | Kerzenlicht | 0,78 | 0,12 | diatonisch | C – F/C – Dm7/C – B♭/C – Fm/C – Cadd9 | 6 | 1 | ja |
| H16 | Amen-Heimat | XA | Kerzenlicht | 0,92 | 0,09 | diatonisch | C6 – Fadd9/C – C – F6 – C | 8 | 2 | ja |
| H17 | Moll-Plagal-Seufzer | X | Kerzenlicht | 0,74 | 0,07 | diatonisch | Cadd9 – F – Fm – C | 4 | 1 | ja |
| H18 | Kirchenlicht | X | Kerzenlicht | 0,80 | 0,20 | diatonisch | C – Fm/A♭ – C/G – G7 | 4 | 1 | ja |
| H19 | Kaminzimmer-Kreis | X | Kaminzimmer | 0,90 | 0,25 | diatonisch | Cmaj7 – A7 – Dm7 – G7 | 4 | 1 | ja |
| H20 | Tritonus-Wärme | X | Kaminzimmer | 0,96 | 0,38 | diatonisch | C – D♭7 – C – A♭7 – G7 | 4 | 2 | – |
| H21 | Wintermärchen | X | Wintermärchen | 0,18 | 0,30 | diatonisch | Cm – E♭ – A♭ – G | 4 | 1 | – |
| H22 | Eulenruf | X | Wintermärchen | 0,12 | 0,24 | chromatisch-mediantisch | Cm – E – Cm – A♭ | 4 | 1 | – |
| H23 | Nordlicht | X | Wintermärchen | 0,24 | 0,38 | chromatisch-mediantisch | Cm – A♭m – Cm – E♭m | 4 | 2 | – |
| H24 | Schleichende Celesta | X | Spukhaus | 0,26 | 0,46 | diatonisch | Cm – Cm(maj7) – Cm7 – Cm6 – A♭ – G7 | 4 | 1 | – |
| H25 | Einbrecher-Schleichen | X | Spukhaus | 0,32 | 0,54 | diatonisch | Cm – Dø7 – G7 – Cm – A♭ – D♭ – G7 | 4 | 1 | – |
| H26 | Knarrende Treppe | X | Spukhaus | 0,18 | 0,54 | diatonisch | Cm – B°7 – Cm – F♯°7 – Gsus4 – G7 | 4 | 2 | – |
| H27 | Zauberwalzer | X | Weihnachtszauber | 0,48 | 0,34 | diatonisch | C – E♭ – F – G7 | 4 | 1 | ja |
| H28 | Glanzschleife | X | Weihnachtszauber | 0,56 | 0,44 | chromatisch-mediantisch | Cmaj7 – A♭maj7 – Fmaj7 – G7sus4 | 4 | 1 | ja |
| H29 | Wunderwende | X | Weihnachtszauber | 0,46 | 0,48 | chromatisch-mediantisch | C – Dm7 – G7 – A♭maj7 – Gsus4 – G7 | 4 | 1 | – |
| H30 | Lichtwechsel | XA | Vorfreude | 0,76 | 0,34 | chromatisch-mediantisch | C – E – C – A | 4 | 2 | – |
| H31 | Bittersüßer Stich | XA | Bittersüße Erinnerung | 0,58 | 0,26 | diatonisch | C – E7 – Am – F – Fm | 4 | 1 | – |
| H32 | Goldene Leinwand | X | Bittersüße Erinnerung | 0,70 | 0,18 | diatonisch | Dm7 – Dø7 – G7(♭9) – Cmaj9 | 4 | 1 | – |
| H33 | Standardbogen | X | Bittersüße Erinnerung | 0,74 | 0,30 | diatonisch | Cmaj7 – C7 – Fmaj7 – Fm6 | 4 | 2 | – |
| H34 | Schritt ins Licht | X | Vorfreude | 0,84 | 0,48 | diatonisch | C – C♯°7 – Dm7 – G7 | 4 | 1 | – |
| H35 | Tin-Pan-Wärme | X | Vorfreude | 0,80 | 0,40 | diatonisch | F – F♯°7 – C/G – G7 – C | 4 | 1 | – |
| H36 | Familien-Scherzo | X | Scherzo | 0,72 | 0,60 | diatonisch | C – G7/B – C – F/A – C/G – Dm7 – G7 | 4 | 1 | ja |
| H37 | Schelmenkadenz | X | Scherzo | 0,66 | 0,52 | diatonisch | C – A♭7 – G7 – C – E7 – Am – D7 – G7 | 4 | 2 | – |
| H38 | Wintersturm | X | Wintersturm | 0,10 | 0,80 | diatonisch | Cm – B♭ – A♭ – G | 2 | 1 | – |
| H39 | Eisige Jagd | X | Wintersturm | 0,24 | 0,90 | modal | Cm – D♭ – B♭m – A♭ | 2 | 2 | – |
| H40 | Frostklirren | X | Wintersturm | 0,04 | 0,70 | chromatisch-dissonant | Cm – F♯/C – Cm – D♭/C | 4 | 2 | – |
| H41 | Nachtzug | X | Abenteuer | 0,30 | 0,66 | modal | Cm – Fm/C – A♭/C – B♭/C | 4 | 1 | – |
| H42 | Kindliches Abenteuer | X | Abenteuer | 0,42 | 0,74 | modal | C – E♭ – B♭ – F | 2 | 1 | – |
| H43 | Wunder über der Dominante | X | Wunder und Wende | 0,50 | 0,80 | diatonisch | G – A♭/G – F/G – C/G – G7 | 4 | 1 | – |
| H44 | Rettung | X | Wunder und Wende | 0,64 | 0,86 | hybrid | Cm – A♭ – B♭ – C | 4 | 1 | – |
| H45 | Sternenwunder | X | Wunder und Wende | 0,70 | 0,92 | chromatisch-mediantisch | C – E – A♭ – B♭ – G7 | 4 | 2 | – |
| H46 | Heimkehr | XA | Heimkehr | 0,68 | 0,66 | diatonisch | Cadd9 – Em/B – Am – F – Fm – C/G – Gsus4 – G7 – C | 8 | 1 | – |
| H47 | Hymnenbass | XA | Heimkehr | 0,76 | 0,74 | diatonisch | C – G/B – Am – Em/G – F – C/E – Dm – G | 4 | 1 | ja |
| H48 | Festliche Ankunft | X | Festlichkeit | 0,86 | 0,92 | modal | C – A♭ – B♭ – C – Fm/C | 4 | 1 | – |
| H49 | Carol-Tutti | X | Festlichkeit | 0,92 | 0,76 | diatonisch | C – F/A – G/B – C – Am – Dm7 – G7 | 4 | 1 | ja |
| H50 | Glockenjubel | X | Festlichkeit | 0,96 | 0,94 | diatonisch | C – C+ – C6 – C7 – F – F♯°7 – C/G – G7 | 4 | 2 | – |

## W01 · Schneestille

*Zentrum X 0,08 · Y 0,05 — stille Winterlandschaft, Leere*

### H01 · Schneestille

- **Profil:** X-MAS + AMERICANA · **Ausdruck:** Stille, Leere, Schnee · **Erststand-Priorität:** 1
- **XY:** X 0,06 · Y 0,03 · σ 0,146
- **System / Modus:** modal · offen, Bordun aus Grundton und Quinte
- **Pedal:** C, G (MIDI 36, 43)
- **Periode:** 8 Takte · `0:5@8 0:sus2@8 5:sus2/0@8 10:sus2/0@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:5` | C5 | terzloser Quintklang | 0,7 | C | 36 (C) ‖ 48 55 60 67  [C G C G] |
| 8 | 8 | `0:sus2` | Csus2 | Sekundvorhalt-Klang (sus2) | 0,2,7 | C | 36 (C) ‖ 48 55 62 67  [C G D G] |
| 16 | 8 | `5:sus2/0` | Fsus2/C | Sekundvorhalt-Klang (sus2) | 0,5,7 | C | 36 (C) ‖ 48 53 60 67  [C F C G] |
| 24 | 8 | `10:sus2/0` | B♭sus2/C | Sekundvorhalt-Klang (sus2) | 0,5,10 | C | 36 (C) ‖ 46 53 60 65  [B♭ F C F] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,+2,0; 2→3: 0,-2,-2,0; 3→4: -2,0,0,-2; 4→1: +2,+2,0,+2
- **Begründung:** Leere Quinte mit wandernder Sekundfarbe; keine Terz, kein Leitton – Kälte ohne Bedrohung.
- **Rhythmen:** R01 Atemfläche, R03 Liegender Bass, R06 Stille Glocke · **Texturprofil:** Schneestille
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,1,2,3,4,5); M04 Funkeln (0,1,2,3,4,5); M18 Walzerzauber (3/4-Zyklus) (0,1,2,3,4); M20 Märchenbeginn (1,2); M21 Schleichmotiv (2,3); M23 Kichern (0,1,2,3,4,5); M25 Sturmmotiv (6,7); M26 Jagdmotiv (0,1,2,3,4,5) … (+1)
- **Morph-Nachbarn:** H02 Gefrorener See (2→4, 0 HT, Morph); H03 Leere Straße (2→4, 1 HT, Morph); H06 Einsame Laterne (2→3, 0 HT, Morph); H04 Frostlinie (2→1, 1 HT, Morph)
- **Quelle:** K5 (leere Quinte, Q15/Q16), Q5 (Winter-Topic: Hall, spärliche Textur) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H02 · Gefrorener See

- **Profil:** X-MAS · **Ausdruck:** Kälte, Weite, glitzernde Melancholie · **Erststand-Priorität:** 2
- **XY:** X 0,11 · Y 0,09 · σ 0,091
- **System / Modus:** diatonisch · äolisch mit Septimenfarben
- **Pedal:** keins
- **Periode:** 8 Takte · `0:madd9@8 3:maj7@8 8:maj7@8 7:sus4@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:madd9` | Cm(add9) | Moll mit hinzugefügter None | 0,2,3,7 | C | 36 (C) ‖ 51 55 60 62  [E♭ G C D] |
| 8 | 8 | `3:maj7` | E♭maj7 | Dur mit großer Septime | 2,3,7,10 | E♭ | 39 (E♭) ‖ 51 55 58 62  [E♭ G B♭ D] |
| 16 | 8 | `8:maj7` | A♭maj7 | Dur mit großer Septime | 0,3,7,8 | A♭ | 32 (A♭) ‖ 51 55 56 60  [E♭ G A♭ C] |
| 24 | 8 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 62  [D G C D] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,-2,0; 2→3: 0,0,-2,-2; 3→4: -1,0,+4,+2; 4→1: +1,0,0,0
- **Begründung:** Moll mit None, dann zwei große Septakkorde der Moll-Medianten; Quartvorhalt auf V bleibt ungelöst.
- **Rhythmen:** R01 Atemfläche, R05 Schneetupfer · **Texturprofil:** Schneestille
- **Zeitlich kompatible Motive:** M01 Schneeflocke (6,7); M04 Funkeln (6,7); M18 Walzerzauber (3/4-Zyklus) (2,3,7); M20 Märchenbeginn (0,5); M21 Schleichmotiv (0,1,6,7); M23 Kichern (6,7); M26 Jagdmotiv (0,1,4,5); M27 Einsame Solostimme (0) … (+1)
- **Morph-Nachbarn:** H03 Leere Straße (1→4, 0 HT, Morph); H01 Schneestille (4→2, 0 HT, Morph); H05 Offener Winterschluss (3→4, 0 HT, Morph); H06 Einsame Laterne (4→3, 0 HT, Morph)
- **Quelle:** K20/K13 (äolisch, ♭VI maj7), eigene Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H03 · Leere Straße

- **Profil:** X-MAS + AMERICANA · **Ausdruck:** Einsamkeit, Wintermelancholie · **Erststand-Priorität:** 1
- **XY:** X 0,17 · Y 0,06 · σ 0,086
- **System / Modus:** modal · äolisch über Pedal
- **Pedal:** C (MIDI 36)
- **Periode:** 8 Takte · `0:m@8 5:m/0@8 8:maj7/0@8 0:madd9@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 8 | 8 | `5:m/0` | Fm/C | Moll-Dreiklang | 0,5,8 | C | 36 (C) ‖ 53 56 60 65  [F A♭ C F] |
| 16 | 8 | `8:maj7/0` | A♭maj7/C | Dur mit großer Septime | 0,3,7,8 | C | 36 (C) ‖ 51 56 60 67  [E♭ A♭ C G] |
| 24 | 8 | `0:madd9` | Cm(add9) | Moll mit hinzugefügter None | 0,2,3,7 | C | 36 (C) ‖ 50 55 60 63  [D G C E♭] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: +2,+1,0,-2; 2→3: -2,0,0,+2; 3→4: -1,-1,0,-4; 4→1: +1,0,0,+4
- **Begründung:** Moll-Tonika, Moll-iv und ♭VI(maj7) über gehaltenem Grundton: Einsamkeit ohne Drama (Prinzip der einsamen Solo-Linie über Bordun).
- **Rhythmen:** R01 Atemfläche, R03 Liegender Bass, R05 Schneetupfer · **Texturprofil:** Schneestille
- **Zeitlich kompatible Motive:** M11 Offener Schluss (1); M20 Märchenbeginn (5,6); M21 Schleichmotiv (6,7); M23 Kichern (2,3); M26 Jagdmotiv (0,1,4,5,6,7); M27 Einsame Solostimme (0,6,7); M30 Vorfreude-Auftakt (5)
- **Morph-Nachbarn:** H02 Gefrorener See (3→3, 0 HT, Morph); H04 Frostlinie (1→1, 0 HT, Morph); H06 Einsame Laterne (2→2, 0 HT, Morph); H05 Offener Winterschluss (3→4, 0 HT, Morph)
- **Quelle:** K10, K13; Q8/Q10 (Home Alone 2: Einsamkeits-Cues), Analyse · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## W02 · Einsame Laterne

*Zentrum X 0,27 · Y 0,11 — Einsamkeit, winterliche Melancholie*

### H04 · Frostlinie

- **Profil:** X-MAS + AMERICANA · **Ausdruck:** winterliche Melancholie, Grübeln · **Erststand-Priorität:** 1
- **XY:** X 0,22 · Y 0,14 · σ 0,080
- **System / Modus:** diatonisch · Moll mit chromatischer Innenstimme 1–7–♭7–6
- **Pedal:** keins
- **Periode:** 8 Takte · `0:m@8 0:mMaj7@8 0:m7@8 0:m6@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| 8 | 8 | `0:mMaj7` | Cm(maj7) | Moll mit großer Septime | 0,3,7,11 | C | 36 (C) ‖ 47 55 60 63  [B G C E♭] |
| 16 | 8 | `0:m7` | Cm7 | Moll mit kleiner Septime | 0,3,7,10 | C | 36 (C) ‖ 46 55 60 63  [B♭ G C E♭] |
| 24 | 8 | `0:m6` | Cm6 | Moll mit großer Sexte | 0,3,7,9 | C | 36 (C) ‖ 45 55 60 63  [A G C E♭] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -1,0,0,0; 2→3: -1,0,0,0; 3→4: -1,0,0,0; 4→1: +3,0,0,0
- **Begründung:** Eine Innenstimme sinkt chromatisch (C–B–B♭–A), der Moll-Klang bleibt stehen.
- **Rhythmen:** R01 Atemfläche, R13 Lyrische Welle · **Texturprofil:** Bittersüße Erinnerung
- **Zeitlich kompatible Motive:** M24 Abenteuerruf (6,7); M25 Sturmmotiv (4,5); M26 Jagdmotiv (0,1,2,3,4,5,6,7); M27 Einsame Solostimme (0,1,2,3,4,5,6,7)
- **Morph-Nachbarn:** H03 Leere Straße (1→1, 0 HT, Morph); H05 Offener Winterschluss (1→1, 0 HT, Morph); H22 Eulenruf (1→1, 0 HT, Morph); H21 Wintermärchen (1→1, 0 HT, Morph)
- **Quelle:** K34 (Klischee-Moll), Tin-Pan-Alley-Harmonik (Q2 Kap. 1) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H05 · Offener Winterschluss

- **Profil:** X-MAS · **Ausdruck:** bittersüßer, unaufgelöster Abschied · **Erststand-Priorität:** 1
- **XY:** X 0,32 · Y 0,12 · σ 0,076
- **System / Modus:** diatonisch · äolisch, Schluss auf ♭VI
- **Pedal:** keins
- **Periode:** 4 Takte · `0:m@4 3:M@4 10:M@4 8:maj7@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 55 60 63 72  [G C E♭ C] |
| 4 | 4 | `3:M` | E♭ | Dur-Dreiklang | 3,7,10 | E♭ | 39 (E♭) ‖ 55 58 63 70  [G B♭ E♭ B♭] |
| 8 | 4 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | B♭ | 34 (B♭) ‖ 53 58 62 70  [F B♭ D B♭] |
| 12 | 4 | `8:maj7` | A♭maj7 | Dur mit großer Septime | 0,3,7,8 | A♭ | 32 (A♭) ‖ 55 60 63 68  [G C E♭ A♭] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,-2,0,-2; 2→3: -2,0,-1,0; 3→4: +2,+2,+1,-2; 4→1: 0,0,0,+4
- **Begründung:** Die Periode endet auf ♭VI(maj7) statt auf der Tonika – das Thema „schließt nicht“.
- **Rhythmen:** R13 Lyrische Welle, R02 Versetzte Winterfläche · **Texturprofil:** Bittersüße Erinnerung
- **Zeitlich kompatible Motive:** M26 Jagdmotiv (0,3)
- **Morph-Nachbarn:** H04 Frostlinie (1→1, 0 HT, Morph); H07 Magische Nacht (4→4, 0 HT, Morph); H03 Leere Straße (4→3, 0 HT, Morph); H06 Einsame Laterne (1→3, 1 HT, Morph)
- **Quelle:** K46 (Schluss auf IV/♭VI; Q19 Elfman [FAN]) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H06 · Einsame Laterne

- **Profil:** X-MAS · **Ausdruck:** allein, aber nicht verloren · **Erststand-Priorität:** 1
- **XY:** X 0,30 · Y 0,07 · σ 0,098
- **System / Modus:** diatonisch · Dur mit Moll-Plagal, terzloser Ausklang
- **Pedal:** C (MIDI 36)
- **Periode:** 8 Takte · `0:add9@8 5:m/0@8 0:sus2@8 0:5@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 52 55 60 62  [E G C D] |
| 8 | 8 | `5:m/0` | Fm/C | Moll-Dreiklang | 0,5,8 | C | 36 (C) ‖ 53 56 60 65  [F A♭ C F] |
| 16 | 8 | `0:sus2` | Csus2 | Sekundvorhalt-Klang (sus2) | 0,2,7 | C | 36 (C) ‖ 50 55 60 67  [D G C G] |
| 24 | 8 | `0:5` | C5 | terzloser Quintklang | 0,7 | C | 36 (C) ‖ 48 55 60 67  [C G C G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: +1,+1,0,+3; 2→3: -3,-1,0,+2; 3→4: -2,0,0,0; 4→1: +4,0,0,-5
- **Begründung:** Dur-Tonika wird durch iv eingetrübt und verliert dann ihre Terz: Wärme zieht sich zurück.
- **Rhythmen:** R01 Atemfläche, R06 Stille Glocke · **Texturprofil:** Schneestille
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,1,4,5,6,7); M03 Spieluhr-Antwort (0,7); M04 Funkeln (0,1,4,5,6,7); M11 Offener Schluss (1); M13 Carol-Zeile (0,7); M15 Festfanfare (0,7); M18 Walzerzauber (3/4-Zyklus) (4,5,6); M20 Märchenbeginn (4) … (+5)
- **Morph-Nachbarn:** H09 Sternenkette (1→4, 0 HT, Morph); H07 Magische Nacht (1→1, 0 HT, Morph); H03 Leere Straße (2→2, 0 HT, Morph); H05 Offener Winterschluss (3→1, 1 HT, Morph)
- **Quelle:** K10, K5, eigene Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

## W03 · Magische Nacht

*Zentrum X 0,46 · Y 0,08 — magische Nacht, schwebende Winteratmosphäre*

### H07 · Magische Nacht

- **Profil:** X-MAS · **Ausdruck:** sanfte Magie, Schneefall · **Erststand-Priorität:** 1
- **XY:** X 0,44 · Y 0,05 · σ 0,104
- **System / Modus:** chromatisch-mediantisch · I–♭VI über liegendem Grundton
- **Pedal:** C (MIDI 36)
- **Periode:** 8 Takte · `0:add9@8 8:M/0@8 0:add9@8 8:maj7/0@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 52 55 60 62  [E G C D] |
| 8 | 8 | `8:M/0` | A♭/C | Dur-Dreiklang | 0,3,8 | C | 36 (C) ‖ 51 56 60 63  [E♭ A♭ C E♭] |
| 16 | 8 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 50 55 60 64  [D G C E] |
| 24 | 8 | `8:maj7/0` | A♭maj7/C | Dur mit großer Septime | 0,3,7,8 | C | 36 (C) ‖ 51 56 60 67  [E♭ A♭ C G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -1,+1,0,+1; 2→3: -1,-1,0,+1; 3→4: +1,+1,0,+3; 4→1: +1,-1,0,-5
- **Begründung:** A♭-Dur über C: der Grundton liegt, Terz und Quinte rücken um einen Halbton – Magie ohne Funktionsdruck.
- **Rhythmen:** R01 Atemfläche, R09 Spieluhr gegen den Takt (3er-Zyklus) · **Texturprofil:** Spieluhr-Nacht
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,1,4,5); M03 Spieluhr-Antwort (0,4); M04 Funkeln (0,1,4,5); M13 Carol-Zeile (0,4); M15 Festfanfare (0,4); M18 Walzerzauber (3/4-Zyklus) (5); M22 Tapsmotiv (0,1,4,5); M23 Kichern (0,1,4,5) … (+2)
- **Morph-Nachbarn:** H09 Sternenkette (1→4, 0 HT, Morph); H05 Offener Winterschluss (4→4, 0 HT, Morph); H10 Funkelnder Stern (1→4, 0 HT, Morph); H06 Einsame Laterne (1→1, 0 HT, Morph)
- **Bedrohter Zwilling** (9>b9, 5>#5): leicht = 0:add9→{C,D♭,E,G} · 8:M/0→{C,E,A♭} · 0:add9→{C,D♭,E,G} · 8:maj7/0→{C,E,G,A♭}
- **Quelle:** K23 (Q2 S. 167: Dreiklangschromatik = Staunen) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H08 · Mondglanz

- **Profil:** X-MAS + AMERICANA · **Ausdruck:** Schweben, Flug, Staunen · **Erststand-Priorität:** 1
- **XY:** X 0,50 · Y 0,12 · σ 0,078
- **System / Modus:** modal · lydisch über Pedal
- **Pedal:** C (MIDI 36)
- **Periode:** 8 Takte · `0:maj7@8 2:M/0@8 0:69@8 2:M/0@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:maj7` | Cmaj7 | Dur mit großer Septime | 0,4,7,11 | C | 36 (C) ‖ 52 55 60 67 71  [E G C G B] |
| 8 | 8 | `2:M/0` | D/C | Dur-Dreiklang | 2,6,9 | C | 36 (C) ‖ 50 57 62 66 69  [D A D F♯ A] |
| 16 | 8 | `0:69` | C6/9 | Dur mit Sexte und None (6/9) | 0,2,4,7,9 | C | 36 (C) ‖ 48 55 62 64 69  [C G D E A] |
| 24 | 8 | `2:M/0` | D/C | Dur-Dreiklang | 2,6,9 | C | 36 (C) ‖ 50 57 62 66 69  [D A D F♯ A] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,+2,+2,-1,-2; 2→3: -2,-2,0,-2,0; 3→4: +2,+2,0,+2,0; 4→1: +2,-2,-2,+1,+2
- **Begründung:** Dur-II über der Tonika bringt die ♯4: Schweben und Flug.
- **Rhythmen:** R15 Harfen-Triolen, R05 Schneetupfer · **Texturprofil:** Spieluhr-Nacht
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,1,4,5); M03 Spieluhr-Antwort (4); M04 Funkeln (0,1,4,5); M05 Glockenkaskade (4,5); M06 Wiegenlied (6/8) (4); M07 Kerzenlicht-Melodie (4); M13 Carol-Zeile (0,4); M14 Heimkehr-Bogen (0) … (+7)
- **Morph-Nachbarn:** H11 Schneefeld (3→4, 0 HT, Morph); H10 Funkelnder Stern (1→1, 1 HT, Morph); H09 Sternenkette (1→1, 1 HT, Morph); H12 Aufziehende Spieluhr (1→1, 1 HT, Morph)
- **Bedrohter Zwilling** (5>#5, 9>b9): leicht = 0:maj7→{C,E,A♭,B} · 2:M/0→{D,F♯,B♭} · 0:69→{C,D,E,A♭,A} · 2:M/0→{D,F♯,B♭}
- **Quelle:** K4/K28 (Q3 Schneller: lydische II = Magie/Flug) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H09 · Sternenkette

- **Profil:** X-MAS · **Ausdruck:** Zeitlupe, Wunder · **Erststand-Priorität:** 2
- **XY:** X 0,40 · Y 0,16 · σ 0,088
- **System / Modus:** chromatisch-mediantisch · Großterz-Medianten über Pedal
- **Pedal:** C (MIDI 36)
- **Periode:** 8 Takte · `0:M@8 8:M/0@8 4:M/0@8 0:add9@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 55 60 64  [C G C E] |
| 8 | 8 | `8:M/0` | A♭/C | Dur-Dreiklang | 0,3,8 | C | 36 (C) ‖ 48 56 60 63  [C A♭ C E♭] |
| 16 | 8 | `4:M/0` | E/C | Dur-Dreiklang | 4,8,11 | C | 36 (C) ‖ 47 56 59 64  [B A♭ B E] |
| 24 | 8 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 48 55 62 64  [C G D E] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+1,0,-1; 2→3: -1,0,-1,+1; 3→4: +1,-1,+3,0; 4→1: 0,0,-2,0
- **Begründung:** C – A♭ – E über C-Pedal: der hexatonische Kreis der Dur-Dreiklänge; E-Dur über C klingt wie Cmaj7(♯5).
- **Rhythmen:** R15 Harfen-Triolen, R01 Atemfläche · **Texturprofil:** Spieluhr-Nacht
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,1,6,7); M03 Spieluhr-Antwort (6); M04 Funkeln (0,1,6,7); M13 Carol-Zeile (0,6,7); M15 Festfanfare (6); M22 Tapsmotiv (0,1,6,7); M23 Kichern (0,1,6,7); M30 Vorfreude-Auftakt (6)
- **Morph-Nachbarn:** H07 Magische Nacht (4→1, 0 HT, Morph); H06 Einsame Laterne (4→1, 0 HT, Morph); H05 Offener Winterschluss (2→4, 1 HT, Morph); H13 Schneekugel (4→1, 0 HT, Morph)
- **Quelle:** K27 (Q2 S. 186) · **Sicherheit:** A – eigene Analyse · **Stufe:** B – Erweiterung

## W04 · Schneefeld im Mondlicht

*Zentrum X 0,63 · Y 0,08 — Staunen, kindliche Neugier, Schneefall*

### H10 · Funkelnder Stern

- **Profil:** X-MAS · **Ausdruck:** Funkeln, Spieluhr-Zwinkern · **Erststand-Priorität:** 1
- **XY:** X 0,58 · Y 0,07 · σ 0,071
- **System / Modus:** diatonisch · Dur mit gemeinsamtönigem °7
- **Pedal:** C (MIDI 36)
- **Periode:** 4 Takte · `0:M@4 0:o7@4 0:M@4 0:add9@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 55 60 64 72  [G C E C] |
| 4 | 4 | `0:o7` | C°7 | vollverminderter Septakkord | 0,3,6,9 | C | 36 (C) ‖ 54 57 63 72  [F♯ A E♭ C] |
| 8 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 55 60 64 72  [G C E C] |
| 12 | 4 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 55 62 64 72  [G D E C] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -1,-3,-1,0; 2→3: +1,+3,+1,0; 3→4: 0,+2,0,0; 4→1: 0,-2,0,0
- **Begründung:** Gemeinsamtöniger vollverminderter Septakkord (funktional ♯ii°7, kanonisch C°7 über C): C bleibt liegen, Terz und Quinte sinken um einen Halbton, die Sexte A tritt hinzu – ein kurzes Funkeln.
- **Rhythmen:** R08 Spieluhr-Ostinato, R05 Schneetupfer · **Texturprofil:** Spieluhr-Nacht
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,2,3); M03 Spieluhr-Antwort (2); M04 Funkeln (0,2,3); M13 Carol-Zeile (2,3); M15 Festfanfare (2); M22 Tapsmotiv (0,2,3); M23 Kichern (0,2,3); M30 Vorfreude-Auftakt (2)
- **Morph-Nachbarn:** H13 Schneekugel (4→1, 0 HT, Morph); H11 Schneefeld (4→2, 0 HT, Morph); H12 Aufziehende Spieluhr (1→1, 0 HT, Morph); H07 Magische Nacht (4→1, 0 HT, Morph)
- **Bedrohter Zwilling** (5>b5, 9>b9): leicht = 0:M→{C,E,F♯} · 0:o7→{C,E♭,F♯,A} · 0:M→{C,E,F♯} · 0:add9→{C,D,E,F♯}
- **Quelle:** K29 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H11 · Schneefeld

- **Profil:** X-MAS + AMERICANA · **Ausdruck:** Weite, Neuschnee, Morgen · **Erststand-Priorität:** 2
- **XY:** X 0,66 · Y 0,04 · σ 0,094
- **System / Modus:** diatonisch · pentatonisch-offen über Pedal
- **Pedal:** C (MIDI 36)
- **Periode:** 8 Takte · `0:sus2@8 0:add9@8 5:sus2/0@8 0:69@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:sus2` | Csus2 | Sekundvorhalt-Klang (sus2) | 0,2,7 | C | 36 (C) ‖ 50 67 72 74 79  [D G C D G] |
| 8 | 8 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 50 67 72 76 79  [D G C E G] |
| 16 | 8 | `5:sus2/0` | Fsus2/C | Sekundvorhalt-Klang (sus2) | 0,5,7 | C | 36 (C) ‖ 48 67 72 77 79  [C G C F G] |
| 24 | 8 | `0:69` | C6/9 | Dur mit Sexte und None (6/9) | 0,2,4,7,9 | C | 36 (C) ‖ 48 67 74 76 81  [C G D E A] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,0,+2,0; 2→3: -2,0,0,+1,0; 3→4: 0,0,+2,-1,+2; 4→1: +2,0,-2,-2,-2
- **Begründung:** Terz kommt spät und mit None und Sexte; weite Lage empfohlen (Copland-Prinzip).
- **Rhythmen:** R01 Atemfläche, R33 Pastoraler Bass · **Texturprofil:** Schneestille
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,1,2,3,4,5,6,7); M03 Spieluhr-Antwort (1,2,5,6); M04 Funkeln (0,1,2,3,4,5,6,7); M05 Glockenkaskade (6,7); M06 Wiegenlied (6/8) (6); M07 Kerzenlicht-Melodie (6); M13 Carol-Zeile (1,2,5,6); M15 Festfanfare (1,2,5,6) … (+9)
- **Morph-Nachbarn:** H17 Moll-Plagal-Seufzer (2→1, 0 HT, Morph); H10 Funkelnder Stern (2→4, 0 HT, Morph); H13 Schneekugel (2→1, 0 HT, Morph); H15 Stilles Zuhause (2→6, 0 HT, Morph)
- **Bedrohter Zwilling** (9>b9, 5>b5): leicht = 0:sus2→{C,D♭,G} · 0:add9→{C,D♭,E,G} · 5:sus2/0→{C,F,F♯} · 0:69→{C,D♭,E,G,A}
- **Quelle:** K3/K7 (Q16 Copland: leere Quarten/Quinten) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H12 · Aufziehende Spieluhr

- **Profil:** X-MAS · **Ausdruck:** Neugier, Erwartung, Märchenbeginn · **Erststand-Priorität:** 1
- **XY:** X 0,62 · Y 0,17 · σ 0,074
- **System / Modus:** diatonisch · Dur, chromatische Linie 5–♯5–6–♭7
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@4 0:aug@4 0:M6@4 0:7@4 5:M@8 5:m@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 55 60 64 67  [G C E G] |
| 4 | 4 | `0:aug` | C+ | übermäßiger Dreiklang | 0,4,8 | C | 36 (C) ‖ 56 60 64 68  [A♭ C E A♭] |
| 8 | 4 | `0:M6` | C6 | Dur mit großer Sexte | 0,4,7,9 | C | 36 (C) ‖ 55 60 64 69  [G C E A] |
| 12 | 4 | `0:7` | C7 | Dominantseptakkord | 0,4,7,10 | C | 36 (C) ‖ 55 60 64 70  [G C E B♭] |
| 16 | 8 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 41 (F) ‖ 53 60 65 69  [F C F A] |
| 24 | 8 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | F | 41 (F) ‖ 53 60 65 68  [F C F A♭] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: +1,0,0,+1; 2→3: -1,0,0,+1; 3→4: 0,0,0,+1; 4→5: -2,0,+1,-1; 5→6: 0,0,0,-1; 6→1: +2,0,-1,-1
- **Begründung:** Die Quinte steigt chromatisch (G–G♯–A–B♭) bis zur Dominantwirkung auf IV; danach Moll-Plagal.
- **Rhythmen:** R08 Spieluhr-Ostinato, R11 Celesta-Figur · **Texturprofil:** Spieluhr-Nacht
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,2,3); M04 Funkeln (0,2,3); M05 Glockenkaskade (2,4,5); M07 Kerzenlicht-Melodie (1); M13 Carol-Zeile (2); M22 Tapsmotiv (0,1,2,3); M23 Kichern (0,1,2,3,4,5,6,7); M25 Sturmmotiv (3)
- **Morph-Nachbarn:** H31 Bittersüßer Stich (1→1, 0 HT, Morph); H10 Funkelnder Stern (1→1, 0 HT, Morph); H13 Schneekugel (2→2, 1 HT, Morph); H33 Standardbogen (4→2, 0 HT, Morph)
- **Bedrohter Zwilling** (5>b5, 3>b3): leicht = 0:M→{C,E,F♯} · 0:aug→{C,E,A♭} · 0:M6→{C,E,F♯,A} · 0:7→{C,E,F♯,B♭} · 5:M→{F,A,B} · 5:m→{F,A♭,B}
- **Quelle:** K33, K10 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H13 · Schneekugel

- **Profil:** X-MAS · **Ausdruck:** Schütteln, Staunen, Wirbel · **Erststand-Priorität:** 2
- **XY:** X 0,60 · Y 0,15 · σ 0,078
- **System / Modus:** diatonisch · Dur mit chromatisch fallendem Bass
- **Pedal:** keins
- **Periode:** 4 Takte · `0:add9@4 9:m@4 8:M@4 7:sus4@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 52 55 60 62  [E G C D] |
| 4 | 4 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | A | 33 (A) ‖ 52 57 60 64  [E A C E] |
| 8 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 51 56 60 63  [E♭ A♭ C E♭] |
| 12 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 62  [D G C D] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+2,0,+2; 2→3: -1,-1,0,-1; 3→4: -1,-1,0,-1; 4→1: +2,0,0,0
- **Begründung:** Bass C–A–A♭–G: vi und ♭VI teilen C und E/E♭-Spannung; Quartvorhalt auf V hält offen.
- **Rhythmen:** R10 Spieluhr gegen den Takt (5er-Zyklus), R13 Lyrische Welle · **Texturprofil:** Spieluhr-Nacht
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,3); M03 Spieluhr-Antwort (3); M04 Funkeln (0,3); M05 Glockenkaskade (1); M13 Carol-Zeile (3); M15 Festfanfare (3); M21 Schleichmotiv (3); M22 Tapsmotiv (0,1) … (+2)
- **Morph-Nachbarn:** H10 Funkelnder Stern (1→4, 0 HT, Morph); H11 Schneefeld (1→2, 0 HT, Morph); H31 Bittersüßer Stich (2→3, 0 HT, Morph); H17 Moll-Plagal-Seufzer (1→1, 0 HT, Morph)
- **Quelle:** K13, eigene Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

## W05 · Kerzenlicht

*Zentrum X 0,83 · Y 0,06 — Geborgenheit, Kerzenlicht*

### H14 · Kerzenlicht

- **Profil:** X-MAS · **Ausdruck:** Geborgenheit, Kerzenflackern · **Erststand-Priorität:** 1
- **XY:** X 0,84 · Y 0,04 · σ 0,078
- **System / Modus:** diatonisch · Dur-Tonika mit Farbstimme 7–6–9 über Pedal
- **Pedal:** C (MIDI 36)
- **Periode:** 8 Takte · `0:maj7@8 0:M6@8 0:add9@8 5:maj9/0@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:maj7` | Cmaj7 | Dur mit großer Septime | 0,4,7,11 | C | 36 (C) ‖ 48 52 55 59 67  [C E G B G] |
| 8 | 8 | `0:M6` | C6 | Dur mit großer Sexte | 0,4,7,9 | C | 36 (C) ‖ 48 52 55 57 67  [C E G A G] |
| 16 | 8 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 50 52 55 60 67  [D E G C G] |
| 24 | 8 | `5:maj9/0` | Fmaj9/C | Dur mit großer Septime und None | 0,4,5,7,9 | C | 36 (C) ‖ 48 52 55 57 65  [C E G A F] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,0,-2,0; 2→3: +2,0,0,+3,0; 3→4: -2,0,0,-3,-2; 4→1: 0,0,0,+2,+2
- **Begründung:** Die Farbe wandert von der großen Septime über die Sexte zur None; E und G klingen durchgehend, das Pedal C bleibt; Fmaj9/C als warme Öffnung.
- **Rhythmen:** R01 Atemfläche, R14 Klavier-Arpeggio · **Texturprofil:** Kerzenlicht-Klavier
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,1,2,3,4,5,6,7); M02 Spieluhr-Frage (1); M03 Spieluhr-Antwort (3,4); M04 Funkeln (0,1,2,3,4,5,6,7); M05 Glockenkaskade (2,3,6,7); M06 Wiegenlied (6/8) (3); M07 Kerzenlicht-Melodie (1,2,5,6); M12 Hymnischer Schritt (6) … (+11)
- **Morph-Nachbarn:** H16 Amen-Heimat (2→1, 0 HT, Morph); H15 Stilles Zuhause (3→6, 0 HT, Morph); H17 Moll-Plagal-Seufzer (3→1, 0 HT, Morph); H11 Schneefeld (3→2, 0 HT, Morph)
- **Bedrohter Zwilling** (5>#5, 9>b9): leicht = 0:maj7→{C,E,A♭,B} · 0:M6→{C,E,A♭,A} · 0:add9→{C,D,E,A♭} · 5:maj9/0→{C,E,F,F♯,A}
- **Quelle:** K1, K2 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H15 · Stilles Zuhause

- **Profil:** X-MAS + AMERICANA · **Ausdruck:** Geborgenheit mit Farbwechsel · **Erststand-Priorität:** 1
- **XY:** X 0,78 · Y 0,12 · σ 0,075
- **System / Modus:** diatonisch · Pedal mit rotierender Oberharmonie
- **Pedal:** C (MIDI 36)
- **Periode:** 6 Takte · `0:M@4 5:M/0@4 2:m7/0@4 10:M/0@4 5:m/0@4 0:add9@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 55 60 64  [C G C E] |
| 4 | 4 | `5:M/0` | F/C | Dur-Dreiklang | 0,5,9 | C | 36 (C) ‖ 48 57 60 65  [C A C F] |
| 8 | 4 | `2:m7/0` | Dm7/C | Moll mit kleiner Septime | 0,2,5,9 | C | 36 (C) ‖ 48 57 62 65  [C A D F] |
| 12 | 4 | `10:M/0` | B♭/C | Dur-Dreiklang | 2,5,10 | C | 36 (C) ‖ 46 58 62 65  [B♭ B♭ D F] |
| 16 | 4 | `5:m/0` | Fm/C | Moll-Dreiklang | 0,5,8 | C | 36 (C) ‖ 48 56 60 65  [C A♭ C F] |
| 20 | 4 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 48 55 62 64  [C G D E] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+2,0,+1; 2→3: 0,0,+2,0; 3→4: -2,+1,0,0; 4→5: +2,-2,-2,0; 5→6: 0,-1,+2,-1; 6→1: 0,0,-2,0
- **Begründung:** Grundton liegt, darüber F – Dm7 – B♭ – Fm: Farbe wechselt, Halt bleibt.
- **Rhythmen:** R04 Atmender Bass, R13 Lyrische Welle · **Texturprofil:** Kerzenlicht-Klavier
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,5); M04 Funkeln (0,5); M05 Glockenkaskade (1,2); M13 Carol-Zeile (5); M15 Festfanfare (4); M21 Schleichmotiv (2); M22 Tapsmotiv (0,5); M23 Kichern (0,1,2,4,5)
- **Morph-Nachbarn:** H17 Moll-Plagal-Seufzer (6→1, 0 HT, Morph); H14 Kerzenlicht (6→3, 0 HT, Morph); H32 Goldene Leinwand (3→1, 0 HT, Morph); H18 Kirchenlicht (1→1, 0 HT, Morph)
- **Bedrohter Zwilling** (5>#5, 9>b9): leicht = 0:M→{C,E,A♭} · 5:M/0→{C,F,A} · 2:m7/0→{C,D,F,B♭} · 10:M/0→{D,F♯,B♭} · 5:m/0→{C,F,A♭} · 0:add9→{C,D,E,A♭}
- **Quelle:** K8 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H16 · Amen-Heimat

- **Profil:** X-MAS + AMERICANA · **Ausdruck:** Heimat, Ruhe, Dank · **Erststand-Priorität:** 2
- **XY:** X 0,92 · Y 0,09 · σ 0,121
- **System / Modus:** diatonisch · plagal mit Sexten und Nonen
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M6@8 5:add9/0@8 0:M@8 5:M6@4 0:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:M6` | C6 | Dur mit großer Sexte | 0,4,7,9 | C | 36 (C) ‖ 57 60 64 67  [A C E G] |
| 8 | 8 | `5:add9/0` | Fadd9/C | Dur mit hinzugefügter None | 0,5,7,9 | C | 36 (C) ‖ 57 60 65 67  [A C F G] |
| 16 | 8 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 55 60 64 67  [G C E G] |
| 24 | 4 | `5:M6` | F6 | Dur mit großer Sexte | 0,2,5,9 | F | 41 (F) ‖ 53 60 62 69  [F C D A] |
| 28 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 55 60 64 67  [G C E G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,+1,0; 2→3: -2,0,-1,0; 3→4: -2,0,-2,+2; 4→5: +2,0,+2,-2; 5→1: +2,0,0,0
- **Begründung:** Rein plagal (I–IV–I), Farbe durch Sexte und None.
- **Rhythmen:** R31 Choral-Puls, R01 Atemfläche · **Texturprofil:** Kerzenlicht-Klavier
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,1,2,3,4,5,7); M04 Funkeln (0,1,2,3,4,5,7); M05 Glockenkaskade (0,1,2,3,6); M07 Kerzenlicht-Melodie (0,1,7); M08 Erinnerungssexte (5); M12 Hymnischer Schritt (1); M13 Carol-Zeile (0,3,4,7); M18 Walzerzauber (3/4-Zyklus) (1,2) … (+4)
- **Morph-Nachbarn:** H14 Kerzenlicht (1→2, 0 HT, Morph); H15 Stilles Zuhause (4→3, 0 HT, Morph); H19 Kaminzimmer-Kreis (4→3, 0 HT, Morph); H18 Kirchenlicht (3→1, 0 HT, Morph)
- **Bedrohter Zwilling** (5>#5, 9>b9): leicht = 0:M6→{C,E,A♭,A} · 5:add9/0→{C,F,F♯,A} · 0:M→{C,E,A♭} · 5:M6→{D♭,D,F,A} · 0:M→{C,E,A♭}
- **Quelle:** K9 (Q1 Lehman: Plagalschluss) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H17 · Moll-Plagal-Seufzer

- **Profil:** X-MAS · **Ausdruck:** bittersüße Rührung · **Erststand-Priorität:** 1
- **XY:** X 0,74 · Y 0,07 · σ 0,078
- **System / Modus:** diatonisch · gemischter Plagalschluss IV–iv–I
- **Pedal:** keins
- **Periode:** 4 Takte · `0:add9@4 5:M@4 5:m@4 0:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 50 52 55 60  [D E G C] |
| 4 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 41 (F) ‖ 48 53 57 60  [C F A C] |
| 8 | 4 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | F | 41 (F) ‖ 48 53 56 60  [C F A♭ C] |
| 12 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 52 55 60  [C E G C] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,+1,+2,0; 2→3: 0,0,-1,0; 3→4: 0,-1,-1,0; 4→1: +2,0,0,0
- **Begründung:** Innenstimme 6–♭6–5 (A–A♭–G): Erhebung mit Resignation.
- **Rhythmen:** R14 Klavier-Arpeggio, R01 Atemfläche · **Texturprofil:** Kerzenlicht-Klavier
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,3); M03 Spieluhr-Antwort (3); M04 Funkeln (0,3); M05 Glockenkaskade (1); M09 Bittersüße Wendung (1); M13 Carol-Zeile (3); M15 Festfanfare (3); M22 Tapsmotiv (0,3) … (+2)
- **Morph-Nachbarn:** H15 Stilles Zuhause (1→6, 0 HT, Morph); H11 Schneefeld (1→2, 0 HT, Morph); H14 Kerzenlicht (1→3, 0 HT, Morph); H10 Funkelnder Stern (1→4, 0 HT, Morph)
- **Bedrohter Zwilling** (5>#5, 3>b3): leicht = 0:add9→{C,D,E,A♭} · 5:M→{D♭,F,A} · 5:m→{D♭,F,A♭} · 0:M→{C,E,A♭}
- **Quelle:** K10/K11 (Q1 Lehman §1.3–1.6, Ex. 3) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H18 · Kirchenlicht

- **Profil:** X-MAS · **Ausdruck:** Kirche, Andacht, Versöhnung · **Erststand-Priorität:** 1
- **XY:** X 0,80 · Y 0,20 · σ 0,084
- **System / Modus:** diatonisch · Choralkadenz mit iv⁶
- **Pedal:** keins
- **Periode:** 4 Takte · `0:M@4 5:m/8@4 0:M/7@4 7:7@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 55 60 64  [C G C E] |
| 4 | 4 | `5:m/8` | Fm/A♭ | Moll-Dreiklang | 0,5,8 | A♭ | 32 (A♭) ‖ 48 56 60 65  [C A♭ C F] |
| 8 | 4 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 48 55 60 64  [C G C E] |
| 12 | 4 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 47 55 62 65  [B G D F] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+1,0,+1; 2→3: 0,-1,0,-1; 3→4: -1,0,+2,+1; 4→1: +1,0,-2,-1
- **Begründung:** I – iv⁶ (Fm/A♭) – I⁶₄ – V⁷, Auflösung beim Wiederbeginn: Kirchen-Nostalgie im Carol-Satz.
- **Rhythmen:** R31 Choral-Puls, R01 Atemfläche · **Texturprofil:** Hymnus-Tutti
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,2); M04 Funkeln (0,2); M08 Erinnerungssexte (2); M11 Offener Schluss (0); M16 Lydisches Staunen (2); M22 Tapsmotiv (0,2); M23 Kichern (0,1,2)
- **Morph-Nachbarn:** H19 Kaminzimmer-Kreis (4→4, 0 HT, Morph); H15 Stilles Zuhause (1→1, 0 HT, Morph); H17 Moll-Plagal-Seufzer (1→4, 0 HT, Morph); H30 Lichtwechsel (1→1, 0 HT, Morph)
- **Bedrohter Zwilling** (5>b5, 3>b3): leicht = 0:M→{C,E,F♯} · 5:m/8→{F,A♭,B} · 0:M/7→{C,E,G} · 7:7→{D♭,F,G,B}
- **Quelle:** K15/K42 (Q8: Carols im Stil Alfred Burts) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## W06 · Kaminzimmer

*Zentrum X 0,90 · Y 0,22 — Kindheitserinnerung, Nostalgie, Wärme*

### H19 · Kaminzimmer-Kreis

- **Profil:** X-MAS · **Ausdruck:** Kaminzimmer, gemütliche Erinnerung · **Erststand-Priorität:** 1
- **XY:** X 0,90 · Y 0,25 · σ 0,121
- **System / Modus:** diatonisch · Tin-Pan-Alley-Turnaround I–VI⁷–ii⁷–V⁷
- **Pedal:** keins
- **Periode:** 4 Takte · `0:maj7@4 9:7@4 2:m7@4 7:7@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:maj7` | Cmaj7 | Dur mit großer Septime | 0,4,7,11 | C | 36 (C) ‖ 48 59 64 67  [C B E G] |
| 4 | 4 | `9:7` | A7 | Dominantseptakkord | 1,4,7,9 | A | 33 (A) ‖ 49 57 64 67  [D♭ A E G] |
| 8 | 4 | `2:m7` | Dm7 | Moll mit kleiner Septime | 0,2,5,9 | D | 38 (D) ‖ 48 57 62 65  [C A D F] |
| 12 | 4 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 47 55 62 65  [B G D F] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: +1,-2,0,0; 2→3: -1,0,-2,-2; 3→4: -1,-2,0,0; 4→1: +1,+4,+2,+2
- **Begründung:** Sekundärdominante A⁷ führt in den Quintfall; Standard-Weihnachtswärme ohne Melodiezitat.
- **Rhythmen:** R14 Klavier-Arpeggio, R04 Atmender Bass · **Texturprofil:** Kerzenlicht-Klavier
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0); M02 Spieluhr-Frage (0); M04 Funkeln (0); M05 Glockenkaskade (2); M07 Kerzenlicht-Melodie (0); M08 Erinnerungssexte (1); M12 Hymnischer Schritt (1); M19 Eulenruf (1) … (+5)
- **Morph-Nachbarn:** H18 Kirchenlicht (4→4, 0 HT, Morph); H20 Tritonus-Wärme (4→5, 0 HT, Morph); H16 Amen-Heimat (3→4, 0 HT, Morph); H33 Standardbogen (1→1, 0 HT, Morph)
- **Bedrohter Zwilling** (5>b5, 9>b9): leicht = 0:maj7→{C,E,F♯,B} · 9:7→{D♭,E♭,G,A} · 2:m7→{C,D,F,A♭} · 7:7→{D♭,F,G,B}
- **Quelle:** K36 (Q2 Kap. 1: Popularmusik als Vorläufer) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H20 · Tritonus-Wärme

- **Profil:** X-MAS · **Ausdruck:** weiche Basschromatik, Augenzwinkern · **Erststand-Priorität:** 2
- **XY:** X 0,96 · Y 0,38 · σ 0,121
- **System / Modus:** diatonisch · Tritonus-Substitution
- **Pedal:** keins
- **Periode:** 4 Takte · `0:M@4 1:7@4 0:M@4 8:7@2 7:7@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 55 60 64  [C G C E] |
| 4 | 4 | `1:7` | D♭7 | Dominantseptakkord | 1,5,8,11 | D♭ | 37 (D♭) ‖ 47 56 61 65  [B A♭ D♭ F] |
| 8 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 55 60 64  [C G C E] |
| 12 | 2 | `8:7` | A♭7 | Dominantseptakkord | 0,3,6,8 | A♭ | 32 (A♭) ‖ 48 56 63 66  [C A♭ E♭ F♯] |
| 14 | 2 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 47 55 62 65  [B G D F] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -1,+1,+1,+1; 2→3: +1,-1,-1,-1; 3→4: 0,+1,+3,+2; 4→5: -1,-1,-1,-1; 5→1: +1,0,-2,-1
- **Begründung:** D♭⁷ als Tritonus-Vertreter der Dominante; A♭⁷ gleitet chromatisch nach G⁷.
- **Rhythmen:** R04 Atmender Bass, R18 Tuba-Tapsen · **Texturprofil:** Familien-Scherzo
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,2); M04 Funkeln (0,2); M17 Wunder-Aufstieg (3); M21 Schleichmotiv (3); M22 Tapsmotiv (0,2); M23 Kichern (0,2)
- **Morph-Nachbarn:** H19 Kaminzimmer-Kreis (5→4, 0 HT, Morph); H34 Schritt ins Licht (5→4, 0 HT, Morph); H35 Tin-Pan-Wärme (5→4, 0 HT, Morph); H30 Lichtwechsel (1→1, 0 HT, Morph)
- **Quelle:** K39 · **Sicherheit:** A – eigene Analyse · **Stufe:** B – Erweiterung

## W07 · Wintermärchen

*Zentrum X 0,18 · Y 0,32 — geheimnisvolles Wintermärchen, unterschwellige Spannung*

### H21 · Wintermärchen

- **Profil:** X-MAS · **Ausdruck:** Märchen, Geheimnis, Erzählung · **Erststand-Priorität:** 1
- **XY:** X 0,18 · Y 0,30 · σ 0,124
- **System / Modus:** diatonisch · harmonisch Moll (Märchenmoll)
- **Pedal:** keins
- **Periode:** 4 Takte · `0:m@4 3:M@4 8:M@4 7:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 4 | 4 | `3:M` | E♭ | Dur-Dreiklang | 3,7,10 | E♭ | 39 (E♭) ‖ 51 55 58 67  [E♭ G B♭ G] |
| 8 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 51 56 60 68  [E♭ A♭ C A♭] |
| 12 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 50 55 59 67  [D G B G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,-2,0; 2→3: 0,+1,+2,+1; 3→4: -1,-1,-1,-1; 4→1: +1,0,+1,0
- **Begründung:** i–♭III–♭VI–V: Moll mit Dur-Dominante als klassischer Erzählton.
- **Rhythmen:** R22 Walzer (3/4-Zyklus über 4/4), R17 Pizzicato-Schleichen · **Texturprofil:** Spukhaus
- **Zeitlich kompatible Motive:** M18 Walzerzauber (3/4-Zyklus) (3); M26 Jagdmotiv (0)
- **Morph-Nachbarn:** H22 Eulenruf (1→1, 0 HT, Morph); H23 Nordlicht (1→1, 0 HT, Morph); H04 Frostlinie (1→1, 0 HT, Morph); H24 Schleichende Celesta (1→1, 0 HT, Morph)
- **Quelle:** K20 + eigene Analyse · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H22 · Eulenruf

- **Profil:** X-MAS · **Ausdruck:** Geheimnis, Waldnacht · **Erststand-Priorität:** 1
- **XY:** X 0,12 · Y 0,24 · σ 0,113
- **System / Modus:** chromatisch-mediantisch · hexatonischer Pol über Moll
- **Pedal:** keins
- **Periode:** 4 Takte · `0:m@4 4:M@4 0:m@4 8:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| 4 | 4 | `4:M` | E | Dur-Dreiklang | 4,8,11 | E | 40 (E) ‖ 47 56 59 64  [B A♭ B E] |
| 8 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| 12 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 48 56 60 63  [C A♭ C E♭] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -1,+1,-1,+1; 2→3: +1,-1,+1,-1; 3→4: 0,+1,0,0; 4→1: 0,-1,0,0
- **Begründung:** c-Moll ↔ E-Dur (hexatonischer Pol), dann A♭: unheimlich, aber nicht bedrohlich.
- **Rhythmen:** R01 Atemfläche, R06 Stille Glocke · **Texturprofil:** Spukhaus
- **Zeitlich kompatible Motive:** M26 Jagdmotiv (0,2)
- **Morph-Nachbarn:** H21 Wintermärchen (1→1, 0 HT, Morph); H04 Frostlinie (1→1, 0 HT, Morph); H23 Nordlicht (1→1, 0 HT, Morph); H03 Leere Straße (1→1, 0 HT, Morph)
- **Quelle:** Q4 (Murphy 2014: hexatonischer Pol) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H23 · Nordlicht

- **Profil:** X-MAS · **Ausdruck:** kaltes Leuchten, fremde Schönheit · **Erststand-Priorität:** 2
- **XY:** X 0,24 · Y 0,38 · σ 0,128
- **System / Modus:** chromatisch-mediantisch · Moll-Medianten mit gemeinsamem Ton
- **Pedal:** keins
- **Periode:** 4 Takte · `0:m@4 8:m@4 0:m@4 3:m@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 4 | 4 | `8:m` | A♭m | Moll-Dreiklang | 3,8,11 | A♭ | 32 (A♭) ‖ 51 56 59 68  [E♭ A♭ B A♭] |
| 8 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 12 | 4 | `3:m` | E♭m | Moll-Dreiklang | 3,6,10 | E♭ | 39 (E♭) ‖ 51 54 58 66  [E♭ F♯ B♭ F♯] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+1,-1,+1; 2→3: 0,-1,+1,-1; 3→4: 0,-1,-2,-1; 4→1: 0,+1,+2,+1
- **Begründung:** c-Moll → a♭-Moll (Tarnhelm-Klasse) → c-Moll → e♭-Moll: Glanz mit Schatten.
- **Rhythmen:** R15 Harfen-Triolen, R10 Spieluhr gegen den Takt (5er-Zyklus) · **Texturprofil:** Spukhaus
- **Zeitlich kompatible Motive:** M26 Jagdmotiv (0,2)
- **Morph-Nachbarn:** H24 Schleichende Celesta (1→1, 0 HT, Morph); H21 Wintermärchen (1→1, 0 HT, Morph); H26 Knarrende Treppe (1→1, 0 HT, Morph); H25 Einbrecher-Schleichen (1→1, 0 HT, Morph)
- **Quelle:** Q4 (Tarnhelm via Murphy/Bribitzer-Stull) · **Sicherheit:** B – Klasse belegt · **Stufe:** B – Erweiterung

## W08 · Spukhaus

*Zentrum X 0,28 · Y 0,50 — Schleichen, Spuk mit Augenzwinkern*

### H24 · Schleichende Celesta

- **Profil:** X-MAS · **Ausdruck:** Spuk mit Augenzwinkern · **Erststand-Priorität:** 1
- **XY:** X 0,26 · Y 0,46 · σ 0,085
- **System / Modus:** diatonisch · Moll-Klischee mit Kadenz
- **Pedal:** keins
- **Periode:** 4 Takte · `0:m@2 0:mMaj7@2 0:m7@2 0:m6@2 8:M@4 7:7@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 2 | 2 | `0:mMaj7` | Cm(maj7) | Moll mit großer Septime | 0,3,7,11 | C | 36 (C) ‖ 51 55 60 71  [E♭ G C B] |
| 4 | 2 | `0:m7` | Cm7 | Moll mit kleiner Septime | 0,3,7,10 | C | 36 (C) ‖ 51 55 60 70  [E♭ G C B♭] |
| 6 | 2 | `0:m6` | Cm6 | Moll mit großer Sexte | 0,3,7,9 | C | 36 (C) ‖ 51 55 60 69  [E♭ G C A] |
| 8 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 51 56 60 68  [E♭ A♭ C A♭] |
| 12 | 4 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 50 53 59 67  [D F B G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,0,+4; 2→3: 0,0,0,-1; 3→4: 0,0,0,-1; 4→5: 0,+1,0,-1; 5→6: -1,-3,-1,-1; 6→1: +1,+2,+1,0
- **Begründung:** Schnelle Klischee-Linie, dann ♭VI–V⁷: das Haus knarrt, aber man lächelt.
- **Rhythmen:** R17 Pizzicato-Schleichen, R11 Celesta-Figur · **Texturprofil:** Spukhaus
- **Zeitlich kompatible Motive:** M18 Walzerzauber (3/4-Zyklus) (3); M26 Jagdmotiv (0,1); M27 Einsame Solostimme (0)
- **Morph-Nachbarn:** H25 Einbrecher-Schleichen (6→3, 0 HT, Morph); H23 Nordlicht (1→1, 0 HT, Morph); H26 Knarrende Treppe (6→6, 0 HT, Morph); H29 Wunderwende (6→3, 0 HT, Morph)
- **Quelle:** K34; Q11 (The House: hohe Holzbläser, Celesta, Pizzicati) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H25 · Einbrecher-Schleichen

- **Profil:** X-MAS · **Ausdruck:** listige Schurken, Spannung mit Humor · **Erststand-Priorität:** 1
- **XY:** X 0,32 · Y 0,54 · σ 0,105
- **System / Modus:** diatonisch · harmonisch Moll mit ♭II
- **Pedal:** keins
- **Periode:** 4 Takte · `0:m@2 2:ø7@2 7:7@2 0:m@2 8:M@2 1:M@2 7:7@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 51 55 60  [C E♭ G C] |
| 2 | 2 | `2:ø7` | Dø7 | halbverminderter Septakkord | 0,2,5,8 | D | 38 (D) ‖ 48 53 56 62  [C F A♭ D] |
| 4 | 2 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 47 53 55 62  [B F G D] |
| 6 | 2 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 51 55 60  [C E♭ G C] |
| 8 | 2 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 48 51 56 60  [C E♭ A♭ C] |
| 10 | 2 | `1:M` | D♭ | Dur-Dreiklang | 1,5,8 | D♭ | 37 (D♭) ‖ 49 53 56 61  [D♭ F A♭ D♭] |
| 12 | 4 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 47 53 55 62  [B F G D] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+2,+1,+2; 2→3: -1,0,-1,0; 3→4: +1,-2,0,-2; 4→5: 0,0,+1,0; 5→6: +1,+2,0,+1; 6→7: -2,0,-1,+1; 7→1: +1,-2,0,-2
- **Begründung:** Halbverminderte ii⁷ (Dø7) und neapolitanische ♭II vor V⁷: Schurken-Kadenz im Prokofjew-Sinn.
- **Rhythmen:** R17 Pizzicato-Schleichen, R18 Tuba-Tapsen · **Texturprofil:** Spukhaus
- **Zeitlich kompatible Motive:** M04 Funkeln (1); M18 Walzerzauber (3/4-Zyklus) (3); M21 Schleichmotiv (0); M23 Kichern (0); M26 Jagdmotiv (0,1)
- **Morph-Nachbarn:** H24 Schleichende Celesta (3→6, 0 HT, Morph); H26 Knarrende Treppe (3→6, 0 HT, Morph); H41 Nachtzug (1→1, 0 HT, Morph); H29 Wunderwende (3→3, 0 HT, Morph)
- **Quelle:** Q8 (listiges Schurkenmotiv à la Peter und der Wolf), eigene Ableitung · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H26 · Knarrende Treppe

- **Profil:** X-MAS · **Ausdruck:** Vorsicht, Dunkelheit, Kinderangst · **Erststand-Priorität:** 2
- **XY:** X 0,18 · Y 0,54 · σ 0,127
- **System / Modus:** diatonisch · Moll mit vollvermindertem Durchgang
- **Pedal:** keins
- **Periode:** 4 Takte · `0:m@4 11:o7@2 0:m@2 6:o7@2 7:sus4@2 7:7@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 4 | 2 | `11:o7` | B°7 | vollverminderter Septakkord | 2,5,8,11 | B | 35 (B) ‖ 50 53 59 68  [D F B A♭] |
| 6 | 2 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 8 | 2 | `6:o7` | F♯°7 | vollverminderter Septakkord | 0,3,6,9 | F♯ | 30 (F♯) ‖ 51 54 60 69  [E♭ F♯ C A] |
| 10 | 2 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 67  [D G C G] |
| 12 | 4 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 50 53 59 67  [D F B G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -1,-2,-1,+1; 2→3: +1,+2,+1,-1; 3→4: 0,-1,0,+2; 4→5: -1,+1,0,-2; 5→6: 0,-2,-1,0; 6→1: +1,+2,+1,0
- **Begründung:** Zwei vollverminderte Septakkorde (B°7, F♯°7 – verschiedene Tonmengen) als Wackelstufen vor der Dominante.
- **Rhythmen:** R21 Countdown-Tick, R17 Pizzicato-Schleichen · **Texturprofil:** Spukhaus
- **Zeitlich kompatible Motive:** M01 Schneeflocke (2); M16 Lydisches Staunen (2); M18 Walzerzauber (3/4-Zyklus) (3); M20 Märchenbeginn (2); M21 Schleichmotiv (2); M23 Kichern (2); M26 Jagdmotiv (0)
- **Morph-Nachbarn:** H24 Schleichende Celesta (6→6, 0 HT, Morph); H25 Einbrecher-Schleichen (6→3, 0 HT, Morph); H41 Nachtzug (1→1, 0 HT, Morph); H23 Nordlicht (1→1, 0 HT, Morph)
- **Quelle:** K30-Prinzip in Moll · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

## W09 · Weihnachtszauber

*Zentrum X 0,50 · Y 0,40 — Weihnachtszauber, märchenhafte Entwicklung*

### H27 · Zauberwalzer

- **Profil:** X-MAS · **Ausdruck:** märchenhafter Ausflug, Tanz · **Erststand-Priorität:** 1
- **XY:** X 0,48 · Y 0,34 · σ 0,106
- **System / Modus:** diatonisch · Dur mit I–♭III–IV
- **Pedal:** keins
- **Periode:** 4 Takte · `0:M@4 3:M@4 5:M@4 7:7@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 52 55 60  [C E G C] |
| 4 | 4 | `3:M` | E♭ | Dur-Dreiklang | 3,7,10 | E♭ | 39 (E♭) ‖ 46 51 55 58  [B♭ E♭ G B♭] |
| 8 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 41 (F) ‖ 48 53 57 60  [C F A C] |
| 12 | 4 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 47 53 55 62  [B F G D] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,-1,0,-2; 2→3: +2,+2,+2,+2; 3→4: -1,0,-2,+2; 4→1: +1,-1,0,-2
- **Begründung:** Die Mediante ♭III als Märchen-Ausflug, über IV und V⁷ zurück in die Heimat.
- **Rhythmen:** R22 Walzer (3/4-Zyklus über 4/4), R08 Spieluhr-Ostinato · **Texturprofil:** Walzerzauber
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0); M04 Funkeln (0); M05 Glockenkaskade (2); M18 Walzerzauber (3/4-Zyklus) (0); M22 Tapsmotiv (0); M23 Kichern (0,2); M31 Weite (pentatonisch) (2); M32 Veranda (6/8) (2)
- **Morph-Nachbarn:** H29 Wunderwende (4→3, 0 HT, Morph); H31 Bittersüßer Stich (1→1, 0 HT, Morph); H09 Sternenkette (1→1, 0 HT, Morph); H28 Glanzschleife (1→1, 1 HT, Morph)
- **Bedrohter Zwilling** (5>b5, 3>b3): leicht = 0:M→{C,E,F♯} · 3:M→{E♭,G,A} · 5:M→{F,A,B} · 7:7→{D♭,F,G,B}
- **Quelle:** K25 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H28 · Glanzschleife

- **Profil:** X-MAS · **Ausdruck:** Weihnachtszauber, Glanz · **Erststand-Priorität:** 1
- **XY:** X 0,56 · Y 0,44 · σ 0,096
- **System / Modus:** chromatisch-mediantisch · maj7-Klänge in Medianten
- **Pedal:** keins
- **Periode:** 4 Takte · `0:maj7@4 8:maj7@4 5:maj7@4 7:7sus4@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:maj7` | Cmaj7 | Dur mit großer Septime | 0,4,7,11 | C | 36 (C) ‖ 55 60 64 71  [G C E B] |
| 4 | 4 | `8:maj7` | A♭maj7 | Dur mit großer Septime | 0,3,7,8 | A♭ | 32 (A♭) ‖ 55 60 63 68  [G C E♭ A♭] |
| 8 | 4 | `5:maj7` | Fmaj7 | Dur mit großer Septime | 0,4,5,9 | F | 29 (F) ‖ 53 60 64 69  [F C E A] |
| 12 | 4 | `7:7sus4` | G7sus4 | Quartvorhalt mit kleiner Septime | 0,2,5,7 | G | 31 (G) ‖ 53 60 62 67  [F C D G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,-1,-3; 2→3: -2,0,+1,+1; 3→4: 0,0,-2,-2; 4→1: +2,0,+2,+4
- **Begründung:** Drei große Septakkorde (C, A♭, F) teilen jeweils zwei Töne; 7sus4 auf V schwebt zurück.
- **Rhythmen:** R23 Schneller Walzer im Triolenraster, R15 Harfen-Triolen · **Texturprofil:** Walzerzauber
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,3); M04 Funkeln (0,3); M05 Glockenkaskade (2); M12 Hymnischer Schritt (2); M13 Carol-Zeile (3); M16 Lydisches Staunen (3); M18 Walzerzauber (3/4-Zyklus) (0); M21 Schleichmotiv (3) … (+5)
- **Morph-Nachbarn:** H29 Wunderwende (2→4, 0 HT, Morph); H33 Standardbogen (1→1, 0 HT, Morph); H27 Zauberwalzer (1→1, 1 HT, Morph); H37 Schelmenkadenz (1→1, 1 HT, Morph)
- **Bedrohter Zwilling** (5>#5, 9>b9): leicht = 0:maj7→{C,E,A♭,B} · 8:maj7→{C,E,G,A♭} · 5:maj7→{D♭,E,F,A} · 7:7sus4→{C,E♭,F,G}
- **Quelle:** K13/K23 erweitert · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H29 · Wunderwende

- **Profil:** X-MAS · **Ausdruck:** Weihnachtswunder: die Auflösung geht in die Ferne · **Erststand-Priorität:** 1
- **XY:** X 0,46 · Y 0,48 · σ 0,114
- **System / Modus:** chromatisch-mediantisch · umgelenkte Kadenz (CMCR)
- **Pedal:** keins
- **Periode:** 4 Takte · `0:M@4 2:m7@2 7:7@2 8:maj7@4 7:sus4@2 7:7@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 4 | 2 | `2:m7` | Dm7 | Moll mit kleiner Septime | 0,2,5,9 | D | 38 (D) ‖ 50 53 60 69  [D F C A] |
| 6 | 2 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 50 53 59 67  [D F B G] |
| 8 | 4 | `8:maj7` | A♭maj7 | Dur mit großer Septime | 0,3,7,8 | A♭ | 32 (A♭) ‖ 51 55 60 68  [E♭ G C A♭] |
| 12 | 2 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 67  [D G C G] |
| 14 | 2 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 50 53 59 67  [D F B G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,-2,0,+2; 2→3: 0,0,-1,-2; 3→4: +1,+2,+1,+1; 4→5: -1,0,0,-1; 5→6: 0,-2,-1,0; 6→1: +2,+2,+1,0
- **Begründung:** ii⁷–V⁷ erwarten C, landen aber auf A♭maj7; danach V zurück. Tonartanker bleibt C.
- **Rhythmen:** R23 Schneller Walzer im Triolenraster, R15 Harfen-Triolen · **Texturprofil:** Walzerzauber
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,1,3); M04 Funkeln (0); M07 Kerzenlicht-Melodie (0); M08 Erinnerungssexte (0); M17 Wunder-Aufstieg (1,3); M20 Märchenbeginn (2); M21 Schleichmotiv (1,3); M22 Tapsmotiv (0) … (+3)
- **Morph-Nachbarn:** H28 Glanzschleife (4→2, 0 HT, Morph); H27 Zauberwalzer (3→4, 0 HT, Morph); H25 Einbrecher-Schleichen (3→3, 0 HT, Morph); H24 Schleichende Celesta (3→6, 0 HT, Morph)
- **Quelle:** K26 (Q1 Lehman §5–6, CMCR) · **Sicherheit:** B – Klasse belegt · **Stufe:** B – Erweiterung

## W10 · Bittersüße Erinnerung

*Zentrum X 0,64 · Y 0,24 — Nostalgie, bittersüße Sehnsucht*

### H31 · Bittersüßer Stich

- **Profil:** X-MAS + AMERICANA · **Ausdruck:** bittersüße Erinnerung · **Erststand-Priorität:** 1
- **XY:** X 0,58 · Y 0,26 · σ 0,096
- **System / Modus:** diatonisch · III⁷–vi mit Moll-Plagal
- **Pedal:** keins
- **Periode:** 4 Takte · `0:M@4 4:7@4 9:m@4 5:M@2 5:m@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 55 60 64  [C G C E] |
| 4 | 4 | `4:7` | E7 | Dominantseptakkord | 2,4,8,11 | E | 40 (E) ‖ 47 56 62 64  [B A♭ D E] |
| 8 | 4 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | A | 33 (A) ‖ 45 57 60 64  [A A C E] |
| 12 | 2 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 29 (F) ‖ 45 57 60 65  [A A C F] |
| 14 | 2 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | F | 29 (F) ‖ 48 56 60 65  [C A♭ C F] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -1,+1,+2,0; 2→3: -2,+1,-2,0; 3→4: 0,0,0,+1; 4→5: +3,-1,0,0; 5→1: 0,-1,0,-1
- **Begründung:** E⁷ führt nach a-Moll (Stich ins Herz), IV–iv führt zurück.
- **Rhythmen:** R14 Klavier-Arpeggio, R13 Lyrische Welle · **Texturprofil:** Bittersüße Erinnerung
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0); M03 Spieluhr-Antwort (0); M04 Funkeln (0); M05 Glockenkaskade (2); M10 Seufzer-Gegenstimme (3); M12 Hymnischer Schritt (2); M15 Festfanfare (0); M22 Tapsmotiv (0,2) … (+1)
- **Morph-Nachbarn:** H12 Aufziehende Spieluhr (1→1, 0 HT, Morph); H13 Schneekugel (3→2, 0 HT, Morph); H27 Zauberwalzer (1→1, 0 HT, Morph); H10 Funkelnder Stern (1→1, 0 HT, Morph)
- **Quelle:** K37, K10 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H32 · Goldene Leinwand

- **Profil:** X-MAS · **Ausdruck:** Rückblick, nostalgische Rührung · **Erststand-Priorität:** 1
- **XY:** X 0,70 · Y 0,18 · σ 0,076
- **System / Modus:** diatonisch · ii⁷–iiø⁷–V⁷(♭9)–I
- **Pedal:** keins
- **Periode:** 4 Takte · `2:m7@4 2:ø7@4 7:7b9@4 0:maj9@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `2:m7` | Dm7 | Moll mit kleiner Septime | 0,2,5,9 | D | 38 (D) ‖ 57 60 62 65 69  [A C D F A] |
| 4 | 4 | `2:ø7` | Dø7 | halbverminderter Septakkord | 0,2,5,8 | D | 38 (D) ‖ 56 60 62 65 68  [A♭ C D F A♭] |
| 8 | 4 | `7:7b9` | G7(♭9) | Dominantseptakkord mit kleiner None | 2,5,7,8,11 | G | 31 (G) ‖ 55 59 62 65 68  [G B D F A♭] |
| 12 | 4 | `0:maj9` | Cmaj9 | Dur mit großer Septime und None | 0,2,4,7,11 | C | 36 (C) ‖ 55 60 62 64 71  [G C D E B] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -1,0,0,0,-1; 2→3: -1,-1,0,0,0; 3→4: 0,+1,0,-1,+3; 4→1: +2,0,0,+1,-2
- **Begründung:** Dm⁷ trübt sich zu Dø⁷ (A→A♭), G⁷(♭9) behält A♭: retrospektive Kadenz.
- **Rhythmen:** R14 Klavier-Arpeggio, R02 Versetzte Winterfläche · **Texturprofil:** Bittersüße Erinnerung
- **Zeitlich kompatible Motive:** M01 Schneeflocke (3); M04 Funkeln (3); M05 Glockenkaskade (0); M08 Erinnerungssexte (3); M09 Bittersüße Wendung (0); M21 Schleichmotiv (0,1); M22 Tapsmotiv (3); M23 Kichern (0,1,3) … (+2)
- **Morph-Nachbarn:** H15 Stilles Zuhause (1→3, 0 HT, Morph); H33 Standardbogen (2→4, 0 HT, Morph); H18 Kirchenlicht (3→4, 1 HT, Morph); H13 Schneekugel (4→1, 1 HT, Morph)
- **Quelle:** K12 (Q1 Lehman §1.3) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H33 · Standardbogen

- **Profil:** X-MAS · **Ausdruck:** Hoffnung kippt in Rührung · **Erststand-Priorität:** 2
- **XY:** X 0,74 · Y 0,30 · σ 0,087
- **System / Modus:** diatonisch · Imaj⁷–I⁷–IVmaj⁷–iv⁶
- **Pedal:** keins
- **Periode:** 4 Takte · `0:maj7@4 0:7@4 5:maj7@4 5:m6@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:maj7` | Cmaj7 | Dur mit großer Septime | 0,4,7,11 | C | 36 (C) ‖ 48 59 64 67  [C B E G] |
| 4 | 4 | `0:7` | C7 | Dominantseptakkord | 0,4,7,10 | C | 36 (C) ‖ 48 58 64 67  [C B♭ E G] |
| 8 | 4 | `5:maj7` | Fmaj7 | Dur mit großer Septime | 0,4,5,9 | F | 41 (F) ‖ 48 57 64 65  [C A E F] |
| 12 | 4 | `5:m6` | Fm6 | Moll mit großer Sexte | 0,2,5,8 | F | 41 (F) ‖ 48 56 62 65  [C A♭ D F] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,-1,0,0; 2→3: 0,-1,0,-2; 3→4: 0,-1,-2,0; 4→1: 0,+3,+2,+2
- **Begründung:** Septime sinkt (B→B♭), dann IV wird iv⁶: zwei einzelne Halbtonschritte tragen den Bogen.
- **Rhythmen:** R14 Klavier-Arpeggio, R04 Atmender Bass · **Texturprofil:** Bittersüße Erinnerung
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,1); M04 Funkeln (0,1); M05 Glockenkaskade (2); M09 Bittersüße Wendung (2); M12 Hymnischer Schritt (2); M13 Carol-Zeile (0); M21 Schleichmotiv (3); M22 Tapsmotiv (0,1,2) … (+2)
- **Morph-Nachbarn:** H32 Goldene Leinwand (4→2, 0 HT, Morph); H30 Lichtwechsel (1→1, 1 HT, Morph); H19 Kaminzimmer-Kreis (1→1, 0 HT, Morph); H12 Aufziehende Spieluhr (2→4, 0 HT, Morph)
- **Quelle:** K38 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## W11 · Vorfreude

*Zentrum X 0,85 · Y 0,42 — Familienidylle, Vorfreude*

### H30 · Lichtwechsel

- **Profil:** X-MAS + AMERICANA · **Ausdruck:** „Licht geht an“, Staunen · **Erststand-Priorität:** 2
- **XY:** X 0,76 · Y 0,34 · σ 0,109
- **System / Modus:** chromatisch-mediantisch · Dur-Medianten III und VI
- **Pedal:** keins
- **Periode:** 4 Takte · `0:M@4 4:M@4 0:M@4 9:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 55 60 64  [C G C E] |
| 4 | 4 | `4:M` | E | Dur-Dreiklang | 4,8,11 | E | 40 (E) ‖ 47 56 59 64  [B A♭ B E] |
| 8 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 55 60 64  [C G C E] |
| 12 | 4 | `9:M` | A | Dur-Dreiklang | 1,4,9 | A | 33 (A) ‖ 49 57 61 64  [D♭ A D♭ E] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -1,+1,-1,0; 2→3: +1,-1,+1,0; 3→4: +1,+2,+1,0; 4→1: -1,-2,-1,0
- **Begründung:** Dur-III (E) und Dur-VI (A) als chromatische Medianten mit je einem gemeinsamen Ton.
- **Rhythmen:** R15 Harfen-Triolen, R01 Atemfläche · **Texturprofil:** Walzerzauber
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,2); M04 Funkeln (0,2); M22 Tapsmotiv (0,2); M23 Kichern (0,2)
- **Morph-Nachbarn:** H35 Tin-Pan-Wärme (1→3, 0 HT, Morph); H33 Standardbogen (1→1, 1 HT, Morph); H18 Kirchenlicht (1→1, 0 HT, Morph); H34 Schritt ins Licht (1→1, 0 HT, Morph)
- **Quelle:** K24 (Q2) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H34 · Schritt ins Licht

- **Profil:** X-MAS · **Ausdruck:** Vorfreude, Aufbruch · **Erststand-Priorität:** 1
- **XY:** X 0,84 · Y 0,48 · σ 0,121
- **System / Modus:** diatonisch · steigender Bass mit ♯i°7
- **Pedal:** keins
- **Periode:** 4 Takte · `0:M@4 1:o7@4 2:m7@4 7:7@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 55 60 64 72  [G C E C] |
| 4 | 4 | `1:o7` | C♯°7 | vollverminderter Septakkord | 1,4,7,10 | D♭ | 37 (D♭) ‖ 55 58 64 73  [G B♭ E D♭] |
| 8 | 4 | `2:m7` | Dm7 | Moll mit kleiner Septime | 0,2,5,9 | D | 38 (D) ‖ 57 60 65 74  [A C F D] |
| 12 | 4 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 55 59 65 74  [G B F D] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,-2,0,+1; 2→3: +2,+2,+1,+1; 3→4: -2,-1,0,0; 4→1: 0,+1,-1,-2
- **Begründung:** C – C♯°7 – Dm⁷ – G⁷: der Bass steigt chromatisch, die Spannung wächst freundlich.
- **Rhythmen:** R18 Tuba-Tapsen, R08 Spieluhr-Ostinato · **Texturprofil:** Familien-Scherzo
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0); M04 Funkeln (0); M05 Glockenkaskade (2); M08 Erinnerungssexte (1); M18 Walzerzauber (3/4-Zyklus) (0); M19 Eulenruf (1); M21 Schleichmotiv (2); M22 Tapsmotiv (0) … (+3)
- **Morph-Nachbarn:** H35 Tin-Pan-Wärme (4→4, 0 HT, Morph); H20 Tritonus-Wärme (4→5, 0 HT, Morph); H36 Familien-Scherzo (3→6, 0 HT, Morph); H37 Schelmenkadenz (4→3, 0 HT, Morph)
- **Quelle:** K31 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H35 · Tin-Pan-Wärme

- **Profil:** X-MAS · **Ausdruck:** Familienidylle, Weihnachtsstandard-Wärme · **Erststand-Priorität:** 1
- **XY:** X 0,80 · Y 0,40 · σ 0,087
- **System / Modus:** diatonisch · IV–♯iv°7–I⁶₄–V⁷–I
- **Pedal:** keins
- **Periode:** 4 Takte · `5:M@4 6:o7@4 0:M/7@4 7:7@2 0:M@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 41 (F) ‖ 53 60 65 69  [F C F A] |
| 4 | 4 | `6:o7` | F♯°7 | vollverminderter Septakkord | 0,3,6,9 | F♯ | 42 (F♯) ‖ 51 60 66 69  [E♭ C F♯ A] |
| 8 | 4 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 52 60 67 72  [E C G C] |
| 12 | 2 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 53 59 67 74  [F B G D] |
| 14 | 2 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 52 60 67 72  [E C G C] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,0,+1,0; 2→3: +1,0,+1,+3; 3→4: +1,-1,0,+2; 4→5: -1,+1,0,-2; 5→1: +1,0,-2,-3
- **Begründung:** Vollverminderter Durchgang F♯°7 zwischen IV und I⁶₄ (Bass F–F♯–G).
- **Rhythmen:** R14 Klavier-Arpeggio, R22 Walzer (3/4-Zyklus über 4/4) · **Texturprofil:** Kerzenlicht-Klavier
- **Zeitlich kompatible Motive:** M01 Schneeflocke (2); M03 Spieluhr-Antwort (2); M04 Funkeln (2,3); M05 Glockenkaskade (0,1); M13 Carol-Zeile (2); M14 Heimkehr-Bogen (2); M16 Lydisches Staunen (2); M22 Tapsmotiv (2) … (+2)
- **Morph-Nachbarn:** H34 Schritt ins Licht (4→4, 0 HT, Morph); H30 Lichtwechsel (3→1, 0 HT, Morph); H20 Tritonus-Wärme (4→5, 0 HT, Morph); H19 Kaminzimmer-Kreis (4→4, 0 HT, Morph)
- **Quelle:** K30 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## W12 · Scherzo

*Zentrum X 0,74 · Y 0,58 — humorvolle Verspieltheit, Trubel*

### H36 · Familien-Scherzo

- **Profil:** X-MAS · **Ausdruck:** Trubel, Hektik, Familienchaos · **Erststand-Priorität:** 1
- **XY:** X 0,72 · Y 0,60 · σ 0,109
- **System / Modus:** diatonisch · Dur mit stufigem Bass
- **Pedal:** keins
- **Periode:** 4 Takte · `0:M@2 7:7/11@2 0:M@2 5:M/9@2 0:M/7@2 2:m7@2 7:7@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 55 60 64  [C G C E] |
| 2 | 2 | `7:7/11` | G7/B | Dominantseptakkord | 2,5,7,11 | B | 35 (B) ‖ 47 55 62 65  [B G D F] |
| 4 | 2 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 55 60 64  [C G C E] |
| 6 | 2 | `5:M/9` | F/A | Dur-Dreiklang | 0,5,9 | A | 33 (A) ‖ 48 57 60 65  [C A C F] |
| 8 | 2 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 48 55 60 64  [C G C E] |
| 10 | 2 | `2:m7` | Dm7 | Moll mit kleiner Septime | 0,2,5,9 | D | 38 (D) ‖ 48 57 62 65  [C A D F] |
| 12 | 4 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 47 55 62 65  [B G D F] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -1,0,+2,+1; 2→3: +1,0,-2,-1; 3→4: 0,+2,0,+1; 4→5: 0,-2,0,-1; 5→6: 0,+2,+2,+1; 6→7: -1,-2,0,0; 7→1: +1,0,-2,-1
- **Begründung:** Bass C–B–C–A–G–D–G; schneller harmonischer Rhythmus für Staccato-Texturen.
- **Rhythmen:** R19 Scherzo-Holz, R18 Tuba-Tapsen · **Texturprofil:** Familien-Scherzo
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0); M02 Spieluhr-Frage (0); M04 Funkeln (1,2); M05 Glockenkaskade (1,2); M15 Festfanfare (1); M23 Kichern (1,2); M31 Weite (pentatonisch) (1,2); M32 Veranda (6/8) (1,2)
- **Morph-Nachbarn:** H46 Heimkehr (2→8, 0 HT, Morph); H37 Schelmenkadenz (2→3, 0 HT, Morph); H34 Schritt ins Licht (2→4, 0 HT, Morph); H47 Hymnenbass (1→1, 0 HT, Morph)
- **Bedrohter Zwilling** (5>b5, 3>b3): leicht = 0:M→{C,E,F♯} · 7:7/11→{D♭,F,G,B} · 0:M→{C,E,F♯} · 5:M/9→{F,A,B} · 0:M/7→{C,E,G} · 2:m7→{C,D,F,A♭} · 7:7→{D♭,F,G,B}
- **Quelle:** Q8 (burleske Komödiensequenzen), eigene Ableitung · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H37 · Schelmenkadenz

- **Profil:** X-MAS · **Ausdruck:** Schalk, Mickey-Mousing · **Erststand-Priorität:** 2
- **XY:** X 0,66 · Y 0,52 · σ 0,106
- **System / Modus:** diatonisch · Dur mit chromatischen Dominanten
- **Pedal:** keins
- **Periode:** 4 Takte · `0:M@2 8:7@2 7:7@2 0:M@2 4:7@2 9:m@2 2:7@2 7:7@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 55 60 64 67  [G C E G] |
| 2 | 2 | `8:7` | A♭7 | Dominantseptakkord | 0,3,6,8 | A♭ | 32 (A♭) ‖ 54 60 63 68  [F♯ C E♭ A♭] |
| 4 | 2 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 53 59 62 67  [F B D G] |
| 6 | 2 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 55 60 64 67  [G C E G] |
| 8 | 2 | `4:7` | E7 | Dominantseptakkord | 2,4,8,11 | E | 40 (E) ‖ 52 59 62 68  [E B D A♭] |
| 10 | 2 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | A | 33 (A) ‖ 52 60 64 69  [E C E A] |
| 12 | 2 | `2:7` | D7 | Dominantseptakkord | 0,2,6,9 | D | 38 (D) ‖ 54 60 62 69  [F♯ C D A] |
| 14 | 2 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 53 59 62 67  [F B D G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -1,0,-1,+1; 2→3: -1,-1,-1,-1; 3→4: +2,+1,+2,0; 4→5: -3,-1,-2,+1; 5→6: 0,+1,+2,+1; 6→7: +2,0,-2,0; 7→8: -1,-1,0,-2; 8→1: +2,+1,+2,0
- **Begründung:** Sekundärdominanten (E⁷, D⁷) und ♭VI⁷ als chromatischer Weg zur V: Slapstick-Harmonik.
- **Rhythmen:** R19 Scherzo-Holz, R20 Mickey-Mousing-Stiche · **Texturprofil:** Familien-Scherzo
- **Zeitlich kompatible Motive:** M01 Schneeflocke (3); M04 Funkeln (0,1); M07 Kerzenlicht-Melodie (2); M13 Carol-Zeile (0); M14 Heimkehr-Bogen (0); M21 Schleichmotiv (3)
- **Morph-Nachbarn:** H36 Familien-Scherzo (3→2, 0 HT, Morph); H46 Heimkehr (3→8, 0 HT, Morph); H34 Schritt ins Licht (3→4, 0 HT, Morph); H35 Tin-Pan-Wärme (3→4, 0 HT, Morph)
- **Quelle:** K39-Prinzip, eigene Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** B – Erweiterung

## W13 · Wintersturm

*Zentrum X 0,10 · Y 0,82 — Sturm, Gefahr*

### H38 · Wintersturm

- **Profil:** X-MAS · **Ausdruck:** Sturm, Gefahr · **Erststand-Priorität:** 1
- **XY:** X 0,10 · Y 0,80 · σ 0,160
- **System / Modus:** diatonisch · Moll mit absteigendem Bass und Dur-V
- **Pedal:** keins
- **Periode:** 2 Takte · `0:m@2 10:M@2 8:M@2 7:M@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| 2 | 2 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | B♭ | 34 (B♭) ‖ 46 53 58 62  [B♭ F B♭ D] |
| 4 | 2 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 44 51 60 63  [A♭ E♭ C E♭] |
| 6 | 2 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 43 50 59 62  [G D B D] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,-2,-2,-1; 2→3: -2,-2,+2,+1; 3→4: -1,-1,-1,-1; 4→1: +5,+5,+1,+1
- **Begründung:** Absteigender Bass C–B♭–A♭–G mit Dur-Dominante: Sturz in den Sturm.
- **Rhythmen:** R36 Sturmwirbel, R34 Lokomotiv-Ostinato · **Texturprofil:** Lokomotive / Sturm
- **Zeitlich kompatible Motive:** M20 Märchenbeginn (1); M21 Schleichmotiv (0,1); M25 Sturmmotiv (0); M28 Einsame Frage (0)
- **Morph-Nachbarn:** H40 Frostklirren (1→1, 0 HT, Morph); H39 Eisige Jagd (1→1, 0 HT, Morph); H41 Nachtzug (1→1, 0 HT, Morph); H26 Knarrende Treppe (1→1, 0 HT, Morph)
- **Quelle:** eigene Analyse · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H39 · Eisige Jagd

- **Profil:** X-MAS · **Ausdruck:** Verfolgung über das Eis · **Erststand-Priorität:** 2
- **XY:** X 0,24 · Y 0,90 · σ 0,160
- **System / Modus:** modal · phrygisch
- **Pedal:** keins
- **Periode:** 2 Takte · `0:m@2 1:M@2 10:m@2 8:M@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 2 | 2 | `1:M` | D♭ | Dur-Dreiklang | 1,5,8 | D♭ | 37 (D♭) ‖ 53 56 61 68  [F A♭ D♭ A♭] |
| 4 | 2 | `10:m` | B♭m | Moll-Dreiklang | 1,5,10 | B♭ | 34 (B♭) ‖ 53 58 61 70  [F B♭ D♭ B♭] |
| 6 | 2 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 51 56 60 68  [E♭ A♭ C A♭] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: +2,+1,+1,+1; 2→3: 0,+2,0,+2; 3→4: -2,-2,-1,-2; 4→1: 0,-1,0,-1
- **Begründung:** Phrygische ♭II, ♭vii und ♭VI um die Tonika: dunkle Gefahr ohne Dominantauflösung.
- **Rhythmen:** R36 Sturmwirbel, R35 Abenteuer-Trommeln · **Texturprofil:** Lokomotive / Sturm
- **Zeitlich kompatible Motive:** – (Motive über eigene Stütze verwenden)
- **Morph-Nachbarn:** H38 Wintersturm (1→1, 0 HT, Morph); H41 Nachtzug (1→1, 0 HT, Morph); H43 Wunder über der Dominante (4→2, 0 HT, Morph); H40 Frostklirren (1→1, 0 HT, Morph)
- **Quelle:** eigene Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H40 · Frostklirren

- **Profil:** X-MAS · **Ausdruck:** eisige Bedrohung · **Erststand-Priorität:** 2
- **XY:** X 0,04 · Y 0,70 · σ 0,160
- **System / Modus:** chromatisch-dissonant · Tritonus- und ♭II-Klänge über Pedal
- **Pedal:** C (MIDI 36)
- **Periode:** 4 Takte · `0:m@4 6:M/0@4 0:m@4 1:M/0@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 4 | 4 | `6:M/0` | F♯/C | Dur-Dreiklang | 1,6,10 | C | 36 (C) ‖ 49 54 58 66  [D♭ F♯ B♭ F♯] |
| 8 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 12 | 4 | `1:M/0` | D♭/C | Dur-Dreiklang | 1,5,8 | C | 36 (C) ‖ 53 56 61 68  [F A♭ D♭ A♭] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,-1,-2,-1; 2→3: +2,+1,+2,+1; 3→4: +2,+1,+1,+1; 4→1: -2,-1,-1,-1
- **Begründung:** F♯-Dur über C-Pedal (Tritonus zum Bass) und D♭/C: das Eis klirrt.
- **Rhythmen:** R36 Sturmwirbel, R06 Stille Glocke · **Texturprofil:** Lokomotive / Sturm
- **Zeitlich kompatible Motive:** M26 Jagdmotiv (0,2)
- **Morph-Nachbarn:** H38 Wintersturm (1→1, 0 HT, Morph); H26 Knarrende Treppe (1→1, 0 HT, Morph); H41 Nachtzug (1→1, 0 HT, Morph); H39 Eisige Jagd (1→1, 0 HT, Morph)
- **Quelle:** Q4 (Murphy 2006: Dur-Tritonus-Beziehung), eigene Ableitung · **Sicherheit:** B – Klasse belegt · **Stufe:** B – Erweiterung

## W14 · Abenteuer

*Zentrum X 0,32 · Y 0,72 — kindliches Abenteuer, Verfolgung*

### H41 · Nachtzug

- **Profil:** X-MAS · **Ausdruck:** Reise ins Ungewisse, Abenteuer bei Nacht · **Erststand-Priorität:** 1
- **XY:** X 0,30 · Y 0,66 · σ 0,127
- **System / Modus:** modal · äolisch über Pedal
- **Pedal:** C (MIDI 36)
- **Periode:** 4 Takte · `0:m@4 5:m/0@4 8:M/0@4 10:M/0@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| 4 | 4 | `5:m/0` | Fm/C | Moll-Dreiklang | 0,5,8 | C | 36 (C) ‖ 48 56 60 65  [C A♭ C F] |
| 8 | 4 | `8:M/0` | A♭/C | Dur-Dreiklang | 0,3,8 | C | 36 (C) ‖ 48 56 60 63  [C A♭ C E♭] |
| 12 | 4 | `10:M/0` | B♭/C | Dur-Dreiklang | 2,5,10 | C | 36 (C) ‖ 46 58 62 65  [B♭ B♭ D F] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+1,0,+2; 2→3: 0,0,0,-2; 3→4: -2,+2,+2,+2; 4→1: +2,-3,-2,-2
- **Begründung:** Pedal C trägt i–iv–♭VI–♭VII: die Bewegung kommt aus dem Ostinato, nicht aus der Harmonik.
- **Rhythmen:** R34 Lokomotiv-Ostinato, R26 Schlittenschellen-Achtel · **Texturprofil:** Lokomotive / Sturm
- **Zeitlich kompatible Motive:** M11 Offener Schluss (0); M23 Kichern (1); M26 Jagdmotiv (0)
- **Morph-Nachbarn:** H25 Einbrecher-Schleichen (1→1, 0 HT, Morph); H42 Kindliches Abenteuer (4→3, 0 HT, Morph); H26 Knarrende Treppe (1→1, 0 HT, Morph); H24 Schleichende Celesta (1→1, 0 HT, Morph)
- **Quelle:** Q19 (Polar Express: Glocken über tiefem Ostinato [FAN]) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H42 · Kindliches Abenteuer

- **Profil:** X-MAS · **Ausdruck:** Mut, Streich, Abenteuer · **Erststand-Priorität:** 1
- **XY:** X 0,42 · Y 0,74 · σ 0,160
- **System / Modus:** modal · mixolydisch mit ♭III
- **Pedal:** keins
- **Periode:** 2 Takte · `0:M@2 3:M@2 10:M@2 5:M@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 2 | 2 | `3:M` | E♭ | Dur-Dreiklang | 3,7,10 | E♭ | 39 (E♭) ‖ 51 55 58 67  [E♭ G B♭ G] |
| 4 | 2 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | B♭ | 34 (B♭) ‖ 50 53 58 65  [D F B♭ F] |
| 6 | 2 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 29 (F) ‖ 48 53 57 65  [C F A F] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -1,0,-2,0; 2→3: -1,-2,0,-2; 3→4: -2,0,-1,0; 4→1: +4,+2,+3,+2
- **Begründung:** Dur-Tonika mit ♭III und ♭VII: kecke modale Abenteuerfarbe.
- **Rhythmen:** R27 Schlittengalopp, R35 Abenteuer-Trommeln · **Texturprofil:** Familien-Scherzo
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0); M25 Sturmmotiv (0); M30 Vorfreude-Auftakt (0)
- **Morph-Nachbarn:** H43 Wunder über der Dominante (1→4, 0 HT, Morph); H41 Nachtzug (3→4, 0 HT, Morph); H44 Rettung (1→4, 0 HT, Morph); H29 Wunderwende (1→1, 0 HT, Morph)
- **Quelle:** K25/K18 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## W15 · Wunder und Wende

*Zentrum X 0,52 · Y 0,85 — Aufregung, emotionale Wende, Weihnachtswunder*

### H43 · Wunder über der Dominante

- **Profil:** X-MAS · **Ausdruck:** Aufbau, offenes Ziel, Erwartung · **Erststand-Priorität:** 1
- **XY:** X 0,50 · Y 0,80 · σ 0,160
- **System / Modus:** diatonisch · Dominantpedal mit wechselnden Oberklängen
- **Pedal:** G (MIDI 31)
- **Periode:** 4 Takte · `7:M@4 8:M/7@4 5:M/7@2 0:M/7@2 7:7@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 55 62 67 71  [G D G B] |
| 4 | 4 | `8:M/7` | A♭/G | Dur-Dreiklang | 0,3,8 | G | 31 (G) ‖ 56 63 68 72  [A♭ E♭ A♭ C] |
| 8 | 2 | `5:M/7` | F/G | Dur-Dreiklang | 0,5,9 | G | 31 (G) ‖ 57 65 69 72  [A F A C] |
| 10 | 2 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 55 64 67 72  [G E G C] |
| 12 | 4 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 53 62 67 71  [F D G B] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: +1,+1,+1,+1; 2→3: +1,+2,+1,0; 3→4: -2,-1,-2,0; 4→5: -2,-2,0,-1; 5→1: +2,0,0,0
- **Begründung:** G liegt im Bass, oben A♭ – F – C: Spannung baut sich auf, die Tonika erscheint nur über der Dominante.
- **Rhythmen:** R29 Festliche Steigerung, R28 Festliche Glocken · **Texturprofil:** Hymnus-Tutti
- **Zeitlich kompatible Motive:** M01 Schneeflocke (2); M16 Lydisches Staunen (2); M20 Märchenbeginn (2); M22 Tapsmotiv (2); M23 Kichern (2)
- **Morph-Nachbarn:** H42 Kindliches Abenteuer (3→4, 0 HT, Morph); H44 Rettung (2→2, 0 HT, Morph); H46 Heimkehr (5→8, 0 HT, Morph); H45 Sternenwunder (5→5, 0 HT, Morph)
- **Quelle:** K44 (Q1 Lehman §2.3) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H44 · Rettung

- **Profil:** X-MAS · **Ausdruck:** Rettung in letzter Sekunde · **Erststand-Priorität:** 1
- **XY:** X 0,64 · Y 0,86 · σ 0,127
- **System / Modus:** hybrid · Moll → Dur über Mediante
- **Pedal:** keins
- **Periode:** 4 Takte · `0:m@4 8:M@4 10:M@4 0:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 60 63 67 72  [C E♭ G C] |
| 4 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 60 63 68 72  [C E♭ A♭ C] |
| 8 | 4 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | B♭ | 34 (B♭) ‖ 58 65 70 74  [B♭ F B♭ D] |
| 12 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 60 64 67 72  [C E G C] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,+1,0; 2→3: -2,+2,+2,+2; 3→4: +2,-1,-3,-2; 4→1: 0,-1,0,0
- **Begründung:** Äolischer Anlauf ♭VI–♭VII endet in Dur statt Moll: der Umschwung.
- **Rhythmen:** R29 Festliche Steigerung, R30 Heroischer Auftakt · **Texturprofil:** Hymnus-Tutti
- **Zeitlich kompatible Motive:** M01 Schneeflocke (3); M04 Funkeln (3); M18 Walzerzauber (3/4-Zyklus) (3); M22 Tapsmotiv (3); M23 Kichern (3); M26 Jagdmotiv (0)
- **Morph-Nachbarn:** H45 Sternenwunder (2→3, 0 HT, Morph); H43 Wunder über der Dominante (2→2, 0 HT, Morph); H47 Hymnenbass (4→1, 0 HT, Morph); H46 Heimkehr (4→6, 0 HT, Morph)
- **Quelle:** K21/K17 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H45 · Sternenwunder

- **Profil:** X-MAS · **Ausdruck:** Weihnachtswunder, Überwältigung · **Erststand-Priorität:** 2
- **XY:** X 0,70 · Y 0,92 · σ 0,142
- **System / Modus:** chromatisch-mediantisch · Dur-Medianten im Tutti
- **Pedal:** keins
- **Periode:** 4 Takte · `0:M@4 4:M@4 8:M@4 10:M@2 7:7@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 55 60 64  [C G C E] |
| 4 | 4 | `4:M` | E | Dur-Dreiklang | 4,8,11 | E | 40 (E) ‖ 47 56 59 64  [B A♭ B E] |
| 8 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 48 56 60 63  [C A♭ C E♭] |
| 12 | 2 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | B♭ | 34 (B♭) ‖ 46 58 62 65  [B♭ B♭ D F] |
| 14 | 2 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 47 55 62 65  [B G D F] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -1,+1,-1,0; 2→3: +1,0,+1,-1; 3→4: -2,+2,+2,+2; 4→5: +1,-3,0,0; 5→1: +1,0,-2,-1
- **Begründung:** Dur-Dreiklänge im Großterzabstand (C–E–A♭), dann ♭VII–V⁷ zurück: Triadenchromatik als Staunen.
- **Rhythmen:** R28 Festliche Glocken, R29 Festliche Steigerung · **Texturprofil:** Hymnus-Tutti
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0); M04 Funkeln (0); M22 Tapsmotiv (0); M23 Kichern (0)
- **Morph-Nachbarn:** H44 Rettung (1→4, 0 HT, Morph); H48 Festliche Ankunft (1→1, 0 HT, Morph); H47 Hymnenbass (1→1, 0 HT, Morph); H43 Wunder über der Dominante (5→5, 0 HT, Morph)
- **Quelle:** K24/K27 (Q2 S. 167) · **Sicherheit:** B – Klasse belegt · **Stufe:** B – Erweiterung

## W16 · Heimkehr

*Zentrum X 0,68 · Y 0,70 — emotionale Heimkehr, Versöhnung*

### H46 · Heimkehr

- **Profil:** X-MAS + AMERICANA · **Ausdruck:** emotionale Heimkehr · **Erststand-Priorität:** 1
- **XY:** X 0,68 · Y 0,66 · σ 0,106
- **System / Modus:** diatonisch · Choralbogen mit Moll-Plagal
- **Pedal:** keins
- **Periode:** 8 Takte · `0:add9@4 4:m/11@4 9:m@4 5:M@2 5:m@2 0:M/7@4 7:sus4@2 7:7@2 0:M@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 55 60 62 64  [G C D E] |
| 4 | 4 | `4:m/11` | Em/B | Moll-Dreiklang | 4,7,11 | B | 35 (B) ‖ 52 59 64 67  [E B E G] |
| 8 | 4 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | A | 33 (A) ‖ 52 60 64 69  [E C E A] |
| 12 | 2 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 29 (F) ‖ 53 60 65 69  [F C F A] |
| 14 | 2 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | F | 29 (F) ‖ 53 60 65 68  [F C F A♭] |
| 16 | 4 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 55 60 64 67  [G C E G] |
| 20 | 2 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 55 60 62 67  [G C D G] |
| 22 | 2 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 53 59 62 67  [F B D G] |
| 24 | 8 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 55 60 64 67  [G C E G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -3,-1,+2,+3; 2→3: 0,+1,0,+2; 3→4: +1,0,+1,0; 4→5: 0,0,0,-1; 5→6: +2,0,-1,-1; 6→7: 0,0,-2,0; 7→8: -2,-1,0,0; 8→9: +2,+1,+2,0; 9→1: 0,0,-2,-3
- **Begründung:** Stufiger Bass C–B–A–F, Moll-Plagal, Kadenz mit Vorhalt: Rührung, die sich auflöst.
- **Rhythmen:** R31 Choral-Puls, R14 Klavier-Arpeggio · **Texturprofil:** Hymnus-Tutti
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,4,5,6,7); M03 Spieluhr-Antwort (7); M04 Funkeln (0,4,6,7); M05 Glockenkaskade (2); M10 Seufzer-Gegenstimme (3); M12 Hymnischer Schritt (2); M13 Carol-Zeile (0,6,7); M14 Heimkehr-Bogen (0) … (+8)
- **Morph-Nachbarn:** H36 Familien-Scherzo (8→2, 0 HT, Morph); H37 Schelmenkadenz (8→3, 0 HT, Morph); H47 Hymnenbass (2→4, 0 HT, Morph); H43 Wunder über der Dominante (8→5, 0 HT, Morph)
- **Quelle:** K11, K42 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H47 · Hymnenbass

- **Profil:** X-MAS + AMERICANA · **Ausdruck:** Gemeinschaft, Feier · **Erststand-Priorität:** 1
- **XY:** X 0,76 · Y 0,74 · σ 0,121
- **System / Modus:** diatonisch · Hymnen-/Romanesca-Bass
- **Pedal:** keins
- **Periode:** 4 Takte · `0:M@2 7:M/11@2 9:m@2 4:m/7@2 5:M@2 0:M/4@2 2:m@2 7:M@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 55 60 64 72  [G C E C] |
| 2 | 2 | `7:M/11` | G/B | Dur-Dreiklang | 2,7,11 | B | 35 (B) ‖ 55 59 62 74  [G B D D] |
| 4 | 2 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | A | 33 (A) ‖ 52 57 64 72  [E A E C] |
| 6 | 2 | `4:m/7` | Em/G | Moll-Dreiklang | 4,7,11 | G | 31 (G) ‖ 52 55 64 71  [E G E B] |
| 8 | 2 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 29 (F) ‖ 53 57 65 72  [F A F C] |
| 10 | 2 | `0:M/4` | C/E | Dur-Dreiklang | 0,4,7 | E | 40 (E) ‖ 52 55 67 72  [E G G C] |
| 12 | 2 | `2:m` | Dm | Moll-Dreiklang | 2,5,9 | D | 38 (D) ‖ 53 57 69 74  [F A A D] |
| 14 | 2 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 55 59 67 74  [G B G D] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,-1,-2,+2; 2→3: -3,-2,+2,-2; 3→4: 0,-2,0,-1; 4→5: +1,+2,+1,+1; 5→6: -1,-2,+2,0; 6→7: +1,+2,+2,+2; 7→8: +2,+2,-2,0; 8→1: 0,+1,-3,-2
- **Begründung:** I–V⁶–vi–iii⁶–IV–I⁶–ii–V: stufig fallender Bass, Hymnen-Gemeinschaft.
- **Rhythmen:** R31 Choral-Puls, R32 Feierliches Bassostinato · **Texturprofil:** Hymnus-Tutti
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,1,2); M07 Kerzenlicht-Melodie (1); M22 Tapsmotiv (1,2); M23 Kichern (2)
- **Morph-Nachbarn:** H46 Heimkehr (1→6, 0 HT, Morph); H36 Familien-Scherzo (1→1, 0 HT, Morph); H49 Carol-Tutti (1→1, 0 HT, Morph); H44 Rettung (1→4, 0 HT, Morph)
- **Bedrohter Zwilling** (5>b5, 3>b3): leicht = 0:M→{C,E,F♯} · 7:M/11→{D♭,G,B} · 9:m→{C,E♭,A} · 4:m/7→{E,G,B♭} · 5:M→{F,A,B} · 0:M/4→{C,E,F♯} · 2:m→{D,F,A♭} · 7:M→{D♭,G,B}
- **Quelle:** K41 (Hymnen-/Romanesca-Modell, Sánchez-Kisielewska via Bericht) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

## W17 · Festlichkeit

*Zentrum X 0,88 · Y 0,88 — Festlichkeit, große Auflösung*

### H48 · Festliche Ankunft

- **Profil:** X-MAS · **Ausdruck:** Festlichkeit, Triumph · **Erststand-Priorität:** 1
- **XY:** X 0,86 · Y 0,92 · σ 0,128
- **System / Modus:** modal · I–♭VI–♭VII–I mit plagaler Bestätigung
- **Pedal:** keins
- **Periode:** 4 Takte · `0:M@4 8:M@2 10:M@2 0:M@4 5:m/0@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 60 64 67 72  [C E G C] |
| 4 | 2 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 60 63 68 72  [C E♭ A♭ C] |
| 6 | 2 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | B♭ | 34 (B♭) ‖ 58 65 70 74  [B♭ F B♭ D] |
| 8 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 60 64 67 72  [C E G C] |
| 12 | 4 | `5:m/0` | Fm/C | Moll-Dreiklang | 0,5,8 | C | 36 (C) ‖ 60 65 68 72  [C F A♭ C] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,-1,+1,0; 2→3: -2,+2,+2,+2; 3→4: +2,-1,-3,-2; 4→5: 0,+1,+1,0; 5→1: 0,-1,-1,0
- **Begründung:** ♭VI–♭VII–I ohne Leitton, am Ende Moll-Plagal über Pedal-Bass.
- **Rhythmen:** R28 Festliche Glocken, R30 Heroischer Auftakt · **Texturprofil:** Hymnus-Tutti
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,2); M04 Funkeln (0,2); M11 Offener Schluss (2); M21 Schleichmotiv (1); M22 Tapsmotiv (0,2); M23 Kichern (0,2,3)
- **Morph-Nachbarn:** H50 Glockenjubel (1→1, 0 HT, Morph); H45 Sternenwunder (1→1, 0 HT, Morph); H49 Carol-Tutti (1→1, 0 HT, Morph); H47 Hymnenbass (1→1, 0 HT, Morph)
- **Quelle:** K13/K17 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H49 · Carol-Tutti

- **Profil:** X-MAS · **Ausdruck:** Carol, Gemeinschaft, Kirche · **Erststand-Priorität:** 1
- **XY:** X 0,92 · Y 0,76 · σ 0,138
- **System / Modus:** diatonisch · Choral-Ganzschluss
- **Pedal:** keins
- **Periode:** 4 Takte · `0:M@4 5:M/9@2 7:M/11@2 0:M@2 9:m@2 2:m7@2 7:7@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 60 64 67 72  [C E G C] |
| 4 | 2 | `5:M/9` | F/A | Dur-Dreiklang | 0,5,9 | A | 33 (A) ‖ 60 65 69 72  [C F A C] |
| 6 | 2 | `7:M/11` | G/B | Dur-Dreiklang | 2,7,11 | B | 35 (B) ‖ 62 67 71 74  [D G B D] |
| 8 | 2 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 60 64 67 72  [C E G C] |
| 10 | 2 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | A | 33 (A) ‖ 60 64 69 72  [C E A C] |
| 12 | 2 | `2:m7` | Dm7 | Moll mit kleiner Septime | 0,2,5,9 | D | 38 (D) ‖ 60 65 69 74  [C F A D] |
| 14 | 2 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 59 65 67 74  [B F G D] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+1,+2,0; 2→3: +2,+2,+2,+2; 3→4: -2,-3,-4,-2; 4→5: 0,0,+2,0; 5→6: 0,+1,0,+2; 6→7: -1,0,-2,0; 7→1: +1,-1,0,-2
- **Begründung:** Choralsatz mit Bass C–A–B–C, dann Rückführung über vi–ii⁷–V⁷ zum Ganzschluss.
- **Rhythmen:** R31 Choral-Puls, R26 Schlittenschellen-Achtel · **Texturprofil:** Hymnus-Tutti
- **Zeitlich kompatible Motive:** M01 Schneeflocke (0,1,3); M04 Funkeln (0,2); M05 Glockenkaskade (2); M07 Kerzenlicht-Melodie (0,2); M08 Erinnerungssexte (0,2); M17 Wunder-Aufstieg (3); M21 Schleichmotiv (1,3); M22 Tapsmotiv (0,2) … (+2)
- **Morph-Nachbarn:** H50 Glockenjubel (7→8, 0 HT, Morph); H47 Hymnenbass (1→1, 0 HT, Morph); H48 Festliche Ankunft (1→1, 0 HT, Morph); H36 Familien-Scherzo (6→6, 0 HT, Morph)
- **Bedrohter Zwilling** (5>#5, 3>b3): leicht = 0:M→{C,E,A♭} · 5:M/9→{D♭,F,A} · 7:M/11→{E♭,G,B} · 0:M→{C,E,A♭} · 9:m→{C,F,A} · 2:m7→{C,D,F,B♭} · 7:7→{E♭,F,G,B}
- **Quelle:** K42 (Q8: Carol-Stil) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H50 · Glockenjubel

- **Profil:** X-MAS · **Ausdruck:** Jubel, Glocken, Finale · **Erststand-Priorität:** 2
- **XY:** X 0,96 · Y 0,94 · σ 0,160
- **System / Modus:** diatonisch · Dur mit chromatischer Quintlinie im Tutti
- **Pedal:** keins
- **Periode:** 4 Takte · `0:M@2 0:aug@2 0:M6@2 0:7@2 5:M@2 6:o7@2 0:M/7@2 7:7@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 55 64 67 72  [G E G C] |
| 2 | 2 | `0:aug` | C+ | übermäßiger Dreiklang | 0,4,8 | C | 36 (C) ‖ 56 64 68 72  [A♭ E A♭ C] |
| 4 | 2 | `0:M6` | C6 | Dur mit großer Sexte | 0,4,7,9 | C | 36 (C) ‖ 55 64 69 72  [G E A C] |
| 6 | 2 | `0:7` | C7 | Dominantseptakkord | 0,4,7,10 | C | 36 (C) ‖ 55 64 70 72  [G E B♭ C] |
| 8 | 2 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 41 (F) ‖ 53 65 69 72  [F F A C] |
| 10 | 2 | `6:o7` | F♯°7 | vollverminderter Septakkord | 0,3,6,9 | F♯ | 42 (F♯) ‖ 54 63 69 72  [F♯ E♭ A C] |
| 12 | 2 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 55 64 67 72  [G E G C] |
| 14 | 2 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 53 62 67 71  [F D G B] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: +1,0,+1,0; 2→3: -1,0,+1,0; 3→4: 0,0,+1,0; 4→5: -2,+1,-1,0; 5→6: +1,-2,0,0; 6→7: +1,+1,-2,0; 7→8: -2,-2,0,-1; 8→1: +2,+2,0,+1
- **Begründung:** Quinte steigt G–G♯–A–B♭ zur IV, ♯iv°7 führt zum Kadenz-Quartsextakkord.
- **Rhythmen:** R28 Festliche Glocken, R31 Choral-Puls · **Texturprofil:** Hymnus-Tutti
- **Zeitlich kompatible Motive:** M01 Schneeflocke (1,3); M04 Funkeln (0,1); M05 Glockenkaskade (2); M07 Kerzenlicht-Melodie (0); M13 Carol-Zeile (0); M15 Festfanfare (2); M22 Tapsmotiv (0,1); M23 Kichern (0,1,2) … (+3)
- **Morph-Nachbarn:** H48 Festliche Ankunft (1→1, 0 HT, Morph); H49 Carol-Tutti (8→7, 0 HT, Morph); H45 Sternenwunder (8→5, 0 HT, Morph); H47 Hymnenbass (1→1, 0 HT, Morph)
- **Quelle:** K33 + K30 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial
