# 03 · Harmonischer Materialkatalog CINEMATIC AMERICANA

71 eigenständige, transponierbare Modelle; 4 davon teilen ihre Harmonieklasse mit X-MAS (Profil XA) und haben hier eine eigene Americana-Fassung und Feldposition.

## Lesehilfe

- **Tonzentrum = Offset 0** = die vom Anwender gewählte globale Tonart. Kein Modell verschiebt sie dauerhaft; lokale Medianten und umgelenkte Kadenzen kehren innerhalb der Periode zurück (geprüft: jedes Modell enthält Tonika-Grundton oder Tonika-Bass).
- **Akkord-Code** `Grundton:Qualität[/Bass]`, Akkordsymbole beispielhaft in C. Dauern in Vierteln (4/4).
- **Symmetrische Akkorde** (übermäßig `aug`, vollvermindert `o7`) werden immer mit **Grundton = Bass** notiert. Gleiche Tonmenge bedeutet gleichen Tonvorrat – C+, E+ und A♭+ sind derselbe Klang; ein Wechsel zwischen ihnen wäre nur eine Bassbewegung. Funktionsnamen (z. B. „♯ii°7“) stehen nur im Text.
- **o7 ≠ ø7:** `o7` = vollvermindert (0, 3, 6, 9), `ø7` = halbvermindert (0, 3, 6, 10).
- **Quartenklänge** `Q3`/`Q4`: Grundton = tiefster Ton der Quartenschichtung; **Polyakkorde** `POLY[a:q+b:q]`: zwei Dreiklänge übereinander, unterer zuerst.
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
| 9sus4 | 0,2,5,7,10 | Quartvorhalt mit kleiner Septime und None (9sus4) |
| sus24 | 0,2,5,7 | Sekund- und Quartklang ohne Terz (sus2/4) |
| m11 | 0,3,5,7,10 | Moll mit kleiner Septime und Undezime |
| m69 | 0,2,3,7,9 | Moll mit großer Sexte und None (dorisch) |
| maj7sus2 | 0,2,7,11 | große Septime mit Sekunde statt Terz |
| add4 | 0,4,5,7 | Dur mit hinzugefügter Quarte (add4/add11) |
| Q3 | 0,5,10 | Quartenklang aus drei Tönen (Grundton = tiefster Quartton) |
| Q4 | 0,3,5,10 | Quartenklang aus vier Tönen (Grundton = tiefster Quartton) |

## Übersicht

| ID | Name | Profil | Region | X | Y | System | Folge in C | Takte | Prio | Zwilling |
|---|---|---|---|---|---|---|---|---|---|---|
| H01 | Verlassene Farm | XA | Vergessene Orte | 0,05 | 0,03 | modal | C5 – A♭sus2/C – E♭5/C – B♭sus2/C | 8 | 1 | – |
| H02 | Rostige Windmühle | A | Vergessene Orte | 0,11 | 0,08 | modal | C(Quarten⁴) – D(Quarten³)/C – F(Quarten³)/C – G(Quarten³)/C | 8 | 1 | – |
| H03 | Leeres Klassenzimmer | A | Vergessene Orte | 0,15 | 0,07 | diatonisch | Cm – G/B – Cm7/B♭ – Aø7 – A♭maj7 – Gsus4 – G | 6 | 2 | – |
| H04 | Staub und Wind | A | Vergessene Orte | 0,03 | 0,12 | modal | C5 – D♭/C – Csus4 – B♭m/C | 8 | 2 | – |
| H05 | Einsame Landstraße | A | Leise Melancholie | 0,20 | 0,10 | diatonisch | Cm(add9) – E♭maj7/C – Fm6/C – Cm | 8 | 1 | – |
| H06 | Regen am Fenster | A | Leise Melancholie | 0,26 | 0,16 | diatonisch | Cm9 – Cm7 – Cm6 – Fm9 – G7sus4 – G7(♭9) | 8 | 1 | – |
| H07 | Verblasstes Foto | A | Leise Melancholie | 0,30 | 0,08 | diatonisch | Cadd9 – Em7 – Fm6 – C/G – Gsus4 | 8 | 2 | ja |
| H08 | Hügel der Ahnen | A | Leise Melancholie | 0,18 | 0,18 | modal | Cm – B♭ – A♭ – G5 – Fm – E♭ – B♭5 – C5 | 8 | 1 | – |
| H09 | Weite Prärie | A | Weite Prärie | 0,37 | 0,03 | modal | Csus2 – Cadd9 – C6/9 – Csus2/4 | 8 | 1 | ja |
| H10 | Morgen auf der Prärie | A | Weite Prärie | 0,44 | 0,07 | modal | Poly(G über C) – Cadd9 – Poly(C über F)/C – Csus2 | 8 | 1 | – |
| H11 | Stimmen im Feld | A | Weite Prärie | 0,34 | 0,14 | chromatisch-mediantisch | Cm(add9) – A♭maj7(♯11)/C – Csus2/4 – F9sus4/C | 8 | 1 | – |
| H12 | Fernes Gewitter | A | Weite Prärie | 0,32 | 0,03 | modal | C5 – B♭sus2/C – Fsus2/C – Csus2 | 8 | 2 | – |
| H13 | Wind im Kornfeld | A | Weite Prärie | 0,42 | 0,11 | hybrid | Csus2 – Csus2/A – Csus2/F – Csus2/G | 8 | 1 | – |
| H14 | Stille Sehnsucht | A | Stille Sehnsucht | 0,50 | 0,12 | diatonisch | Cadd9 – Am7 – Em7 – Fmaj7 | 8 | 1 | ja |
| H15 | Brief von zuhause | A | Stille Sehnsucht | 0,56 | 0,18 | diatonisch | C – G/D – C/E – Fadd9 – C/G – Am7 – Fmaj7 – Gsus4 | 8 | 1 | ja |
| H16 | Nachdenkliche Erinnerung | A | Stille Sehnsucht | 0,47 | 0,19 | diatonisch | Fmaj9 – C6/9/E – Dm9 – G9sus4 | 8 | 2 | – |
| H17 | Lagerfeuer | A | Stille Sehnsucht | 0,46 | 0,10 | modal | Cm7 – F/C – Cm9 – Fadd9/C | 8 | 2 | – |
| H18 | Abendlicht am Fluss | A | Abendlicht am Fluss | 0,64 | 0,04 | diatonisch | C6 – Fadd9/C – Cmaj7 – Dm7/C | 8 | 1 | ja |
| H19 | Morgen am See | A | Abendlicht am Fluss | 0,58 | 0,06 | diatonisch | Cmaj9 – Fmaj7(♯11) – Em7 – Am9 – Dm9 – G9sus4 | 8 | 2 | – |
| H20 | Flussnebel am Morgen | A | Abendlicht am Fluss | 0,70 | 0,09 | modal | Cmaj7 – Dadd9/C – Cmaj7(♯11) – Gadd9/C | 8 | 2 | – |
| H21 | Stiller Teich | A | Abendlicht am Fluss | 0,60 | 0,08 | diatonisch | Cadd9 – G/B – Am7 – C/G – Fmaj7 – C/E – Dm7 – G9sus4 | 8 | 1 | ja |
| H22 | Veranda am Abend | XA | Veranda | 0,80 | 0,10 | modal | Cadd9 – F/C – B♭add9/C – Fadd9/C – C | 8 | 1 | ja |
| H23 | Schaukelstuhl | A | Veranda | 0,86 | 0,08 | diatonisch | C – G/B – Am – F – C/G – Gsus4 – G – Cadd9 – Fadd9 | 8 | 2 | – |
| H24 | Großmutters Küche | A | Veranda | 0,76 | 0,17 | diatonisch | C – C+ – C6 – C7 – F – Fm – C/G – G7 | 8 | 1 | ja |
| H25 | Sommernachmittag | A | Sommernachmittag | 0,93 | 0,04 | diatonisch | C6/9 – Fadd9 – Cadd9/E – Gsus4 – Gadd9 | 8 | 1 | ja |
| H26 | Barfuß im Gras | A | Sommernachmittag | 0,88 | 0,02 | modal | B♭add9 – Fadd9 – C – B♭ – F/A – Cadd9 | 8 | 2 | ja |
| H27 | Kinderspiel im Hof | A | Sommernachmittag | 0,97 | 0,10 | diatonisch | C – Em – F – C/G – Am7 – D7/F♯ – Gsus4 – G | 8 | 2 | ja |
| H28 | Leere Hauptstraße bei Nacht | A | Unheimliche Kleinstadt | 0,06 | 0,36 | chromatisch-mediantisch | Cm – E/C – C+ – Cm6 | 8 | 1 | – |
| H29 | Uhr im Flur | A | Unheimliche Kleinstadt | 0,12 | 0,46 | chromatisch-dissonant | Cm – B°7 – Cm – A♭7 – Gsus4 – G7(♭9) – Cm – F♯°7 | 8 | 2 | – |
| H30 | Geheimnis hinter der Scheune | A | Unheimliche Kleinstadt | 0,04 | 0,30 | modal | Cm(add9) – D♭maj7/C – Cm – A♭/C | 8 | 2 | – |
| H31 | Unheimliches Kinderlied | A | Unheimliche Kleinstadt | 0,14 | 0,48 | chromatisch-mediantisch | C/F♯ – Fadd9/F♯ – C/F♯ – D7/F♯ | 8 | 2 | – |
| H32 | Innerer Konflikt | A | Innerer Konflikt | 0,24 | 0,28 | diatonisch | Cm – Gm/B♭ – F/A – A♭maj7 – Cm/G – Dø7 – Gsus4 – G | 8 | 1 | – |
| H33 | Zweifel | A | Innerer Konflikt | 0,30 | 0,36 | hybrid | Cadd9 – Cm(add9) – F – Fm – B♭ – A♭ – Gsus4 – G | 8 | 2 | – |
| H34 | Schlaflose Nacht | A | Innerer Konflikt | 0,18 | 0,24 | chromatisch-mediantisch | Cm – A♭m – Em – Gsus4 | 8 | 2 | – |
| H35 | Auf der Landstraße | A | Unterwegs | 0,40 | 0,36 | modal | C – B♭/D – F – C/E – B♭add9 – Fadd9/A – Gsus4 – G | 8 | 1 | – |
| H36 | Am Zugfenster | A | Unterwegs | 0,46 | 0,44 | diatonisch | Cadd9 – Cadd9/B – Cadd9/A – Cadd9/G – Fmaj7 – Fmaj7/E – Dm7 – G9sus4 | 8 | 2 | – |
| H37 | Flussabwärts | A | Unterwegs | 0,36 | 0,46 | chromatisch-mediantisch | C – E♭ – C – A – Dm – F – Gsus4 – G | 8 | 2 | – |
| H38 | Bittersüße Nostalgie | A | Bittersüße Nostalgie | 0,56 | 0,26 | diatonisch | Cadd9 – Em7 – Fmaj7 – Fm6 – C/G – A♭maj7 – B♭add9 | 8 | 1 | ja |
| H39 | Album der Großeltern | A | Bittersüße Nostalgie | 0,52 | 0,32 | diatonisch | Cmaj7 – Am7 – Dm7 – G7 – Em7 – A7 – Dm7 – G9sus4 | 8 | 2 | – |
| H40 | Goldene Erinnerung | A | Bittersüße Nostalgie | 0,62 | 0,36 | diatonisch | Cmaj7 – Am7 – Dm7 – Dø7 – G7(♭9) – C6/9 – Fmaj7 – Fm6 | 8 | 2 | – |
| H41 | Erinnerung an den Sommer | A | Bittersüße Nostalgie | 0,62 | 0,22 | diatonisch | C/G – Fadd9/G – Am7/G – Gsus4 | 8 | 2 | – |
| H42 | Würde | A | Würde | 0,60 | 0,48 | diatonisch | C – F/A – Dm7 – Gsus4 – G – Am – Em/G – Fadd9 – Gsus4 | 8 | 1 | – |
| H43 | Der Veteran | A | Würde | 0,66 | 0,56 | diatonisch | C – Em/B – Am – F – Fm – C/G – Gsus4 – G | 8 | 2 | – |
| H44 | Stolz | A | Würde | 0,56 | 0,56 | hybrid | C – D – C – A♭ – F – E♭ – Gsus4 – G | 8 | 2 | – |
| H45 | Kleinstadt am Morgen | A | Kleinstadt | 0,78 | 0,32 | diatonisch | C – Am7 – Dm7 – G7 – C/E – F – D7/F♯ – Gsus4 | 8 | 1 | ja |
| H46 | Zwei Freunde | A | Kleinstadt | 0,74 | 0,40 | diatonisch | C – F/C – C – Em – F – Dm7 – C/G – G | 8 | 2 | ja |
| H47 | Kleinstadtkirche | XA | Kleinstadt | 0,84 | 0,28 | diatonisch | C – F – C5 – G – Am – F – G5 – C5 | 8 | 2 | – |
| H48 | Schulweg | A | Kleinstadt | 0,86 | 0,38 | diatonisch | C – F – G – Am – F – C/E – Dm – G | 8 | 2 | ja |
| H49 | Entdeckungsfreude | A | Entdeckungsfreude | 0,92 | 0,44 | modal | Cadd9 – D/C – Cmaj7 – D/C – Am7 – G – Fadd9 – Gsus4 | 8 | 1 | ja |
| H50 | Baumhaus | A | Entdeckungsfreude | 0,88 | 0,52 | diatonisch | C – C♯°7 – Dm7 – G7 – C/E – F – F♯°7 – G7 | 8 | 2 | ja |
| H51 | Drachensteigen | A | Entdeckungsfreude | 0,97 | 0,36 | diatonisch | C6/9 – Fadd9 – Am7 – G – C6/9/E – F – Gsus4 – Gadd9 | 8 | 2 | – |
| H52 | Schicksalsschlag | A | Schicksalsschlag | 0,08 | 0,80 | diatonisch | Cm – A♭ – D♭/F – G7 – Cm – Fm/A♭ – Gsus4 – G7(♭9) | 8 | 1 | – |
| H53 | Verlust | A | Schicksalsschlag | 0,12 | 0,90 | chromatisch-mediantisch | Cm – A♭m – Cm – E – Am – Fm – Gsus4 – G | 8 | 2 | – |
| H54 | Tragödie | A | Schicksalsschlag | 0,04 | 0,70 | diatonisch | Cm – Fm/A♭ – Dø7 – G7 – A♭ – E♭/G – Fm – G7sus4 | 8 | 2 | – |
| H55 | Gefahr | A | Gefahr | 0,24 | 0,64 | chromatisch-dissonant | Cm – F♯°7 – Cm – D♭ – Cm – F♯°7 – A♭ – G7(♭9) | 8 | 1 | – |
| H56 | Sturm über den Feldern | A | Gefahr | 0,30 | 0,72 | modal | Cm – A♭ – B♭ – Cm – Fm – A♭ – Gsus4 – G | 8 | 2 | – |
| H57 | Verfolgung | A | Gefahr | 0,18 | 0,58 | chromatisch-mediantisch | Cm – E♭m – F♯m – Am | 4 | 2 | – |
| H58 | Abenteuer | A | Abenteuer | 0,42 | 0,76 | modal | C – B♭ – C – F – E♭ – B♭ – C – G/B – Am – F – Gsus4 – G | 8 | 1 | – |
| H59 | Ritt über die Ebene | A | Abenteuer | 0,36 | 0,82 | modal | C5 – D5 – E♭5 – F5 – G5 – F5 – E♭5 – Csus4 – B♭sus2 – C5 – Gsus4 | 8 | 2 | – |
| H60 | Entschlossenheit | A | Abenteuer | 0,48 | 0,70 | modal | C – E♭ – B♭ – F – C – A♭ – B♭ – C/G | 8 | 2 | – |
| H61 | Überwindung | A | Überwindung | 0,56 | 0,90 | chromatisch-mediantisch | C – E – A♭ – C – F – Fm – Gsus4 – G | 8 | 1 | – |
| H62 | Durchbruch | A | Überwindung | 0,62 | 0,96 | diatonisch | C/G – F/G – Am/G – G7sus4 – C/G – Dm7/G – G7 – Cadd9 | 8 | 2 | – |
| H63 | Kampf um die Farm | A | Überwindung | 0,48 | 0,86 | hybrid | Cm – Fm – A♭ – B♭ – Cm – A♭ – B♭ – C | 8 | 2 | – |
| H64 | Heimkehr | XA | Heimkehr | 0,72 | 0,70 | diatonisch | C – F – Am7 – Fm – C/G – Gsus4 – G – Cadd9 – Fadd9/C | 8 | 1 | ja |
| H65 | Versöhnung | A | Heimkehr | 0,66 | 0,64 | diatonisch | Fmaj9 – C/E – Am7 – C/G – Dm9 – G9sus4 – Cadd9 | 8 | 2 | – |
| H66 | Licht im Fenster | A | Heimkehr | 0,78 | 0,62 | chromatisch-mediantisch | Cadd9 – E/A♭ – Am – F – A♭ – C/G – Gsus4 – G | 8 | 2 | – |
| H67 | Staunende Ankunft | A | Heimkehr | 0,82 | 0,58 | chromatisch-mediantisch | Cadd9 – Dm7 – G7 – E – Am – F – Gsus4 – G | 8 | 2 | – |
| H68 | Familienfest | A | Heimkehr | 0,86 | 0,70 | diatonisch | Cadd9 – F – C/E – Dm7 – C/G – E7/A♭ – Am7 – G9sus4 | 8 | 2 | ja |
| H69 | Triumph | A | Triumph und Erfüllung | 0,90 | 0,88 | modal | C – B♭ – F – C – B♭ – F/A – Gsus4 – G7 | 8 | 1 | – |
| H70 | Hymne der Ebene | A | Triumph und Erfüllung | 0,84 | 0,94 | diatonisch | C – F/A – B♭ – F – C/E – Dm7 – Gsus4 – G – Fadd9/C | 8 | 2 | – |
| H71 | Erfüllung | A | Triumph und Erfüllung | 0,96 | 0,80 | diatonisch | Gsus4 – G9sus4 – G7 – C6/9 – Fmaj7 – Fm6 – Cadd9 | 8 | 2 | – |

## A01 · Vergessene Orte

*Zentrum X 0,07 · Y 0,05 — Verlust, verlassene Orte, Leere*

### H01 · Verlassene Farm

- **Profil:** AMERICANA (Harmonieklasse gemeinsam mit X-MAS) · **Ausdruck:** Verlust, Leere, verlassener Hof · **Kernauswahl-Priorität:** 1
- **XY:** X 0,05 · Y 0,03 · σ 0,081
- **System / Modus:** modal · äolischer Bordun, terzlos
- **Pedal:** C (MIDI 36)
- **Periode:** 8 Takte · `0:5@8 8:sus2/0@8 3:5/0@8 10:sus2/0@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:5` | C5 | terzloser Quintklang | 0,7 | C | 36 (C) ‖ 43 60 72 79  [G C C G] |
| 8 | 8 | `8:sus2/0` | A♭sus2/C | Sekundvorhalt-Klang (sus2) | 3,8,10 | C | 36 (C) ‖ 44 63 70 80  [A♭ E♭ B♭ A♭] |
| 16 | 8 | `3:5/0` | E♭5/C | terzloser Quintklang | 3,10 | C | 36 (C) ‖ 46 63 70 82  [B♭ E♭ B♭ B♭] |
| 24 | 8 | `10:sus2/0` | B♭sus2/C | Sekundvorhalt-Klang (sus2) | 0,5,10 | C | 36 (C) ‖ 46 65 72 82  [B♭ F C B♭] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: +1,+3,-2,+1; 2→3: +2,0,0,+2; 3→4: 0,+2,+2,0; 4→1: -3,-5,0,-3
- **Begründung:** Leere Quinten über liegendem Grundton; die Oberstimmen wandern in Ganz- und Halbtönen durch äolische Farben (♭VI, ♭III, ♭VII), ohne je eine Terz zu setzen. Zwei Töne genügen als Klang – ein Prinzip des Sacred-Harp-Satzes, hier als Leere gedeutet.
- **Rhythmen:** R02 Quint-Bordun, R01 Prärie-Atem · **Texturprofil:** Prärie-Weite
- **Zeitlich kompatible Motive:** M27 Verzerrtes Kinderlied (0,1)
- **Morph-Nachbarn:** H04 Staub und Wind (1→1, 0 HT, Morph); H08 Hügel der Ahnen (1→8, 0 HT, Morph); H02 Rostige Windmühle (4→1, 2 HT, Morph); H12 Fernes Gewitter (4→2, 0 HT, Morph)
- **Quelle:** QA7/QA8 (Sacred Harp: Zweiklänge, Quintparallelen), QA33 (offene Quinten), K5 (leere Quinte) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H02 · Rostige Windmühle

- **Profil:** AMERICANA · **Ausdruck:** verlassene Weite, Wind · **Kernauswahl-Priorität:** 1
- **XY:** X 0,11 · Y 0,08 · σ 0,067
- **System / Modus:** modal · dorisch, Quartenklänge über Pedal
- **Pedal:** C (MIDI 36)
- **Periode:** 8 Takte · `0:Q4@8 2:Q3/0@8 5:Q3/0@8 7:Q3/0@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:Q4` | C(Quarten⁴) | Quartenklang aus vier Tönen (Grundton = tiefster Quartton) | 0,3,5,10 | C | 36 (C) ‖ 48 53 58 63  [C F B♭ E♭] |
| 8 | 8 | `2:Q3/0` | D(Quarten³)/C | Quartenklang aus drei Tönen (Grundton = tiefster Quartton) | 0,2,7 | C | 36 (C) ‖ 50 55 60 62  [D G C D] |
| 16 | 8 | `5:Q3/0` | F(Quarten³)/C | Quartenklang aus drei Tönen (Grundton = tiefster Quartton) | 3,5,10 | C | 36 (C) ‖ 53 58 63 65  [F B♭ E♭ F] |
| 24 | 8 | `7:Q3/0` | G(Quarten³)/C | Quartenklang aus drei Tönen (Grundton = tiefster Quartton) | 0,5,7 | C | 36 (C) ‖ 55 60 65 67  [G C F G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: +2,+2,+2,-1; 2→3: +3,+3,+3,+3; 3→4: +2,+2,+2,+2; 4→1: -7,-7,-7,-4
- **Begründung:** Reine Quartenschichtungen über dem Grundton; jede Schicht verschiebt sich als Block. Quarten und Quinten wie in Gitarren- und Banjostimmungen sind ein Kernmittel der Copland-Weite.
- **Rhythmen:** R01 Prärie-Atem, R03 Fernruf · **Texturprofil:** Prärie-Weite
- **Zeitlich kompatible Motive:** M01 Weite Quinte (2); M02 Prärie-Ruf (7); M04 Hoffnungsantwort (2); M25 Aufbruchsruf (6,7); M27 Verzerrtes Kinderlied (2,3,6,7)
- **Morph-Nachbarn:** H03 Leeres Klassenzimmer (2→6, 0 HT, Morph); H04 Staub und Wind (4→3, 0 HT, Morph); H05 Einsame Landstraße (2→1, 1 HT, Morph); H34 Schlaflose Nacht (2→4, 0 HT, Morph)
- **Quelle:** QA11 (Copland: Quarten/Quinten wie Gitarren-/Banjostimmungen), QA6 · **Sicherheit:** A – eigene Analyse · **Stufe:** B – Erweiterung

### H03 · Leeres Klassenzimmer

- **Profil:** AMERICANA · **Ausdruck:** schmerzliche Erinnerung, Abwesenheit · **Kernauswahl-Priorität:** 2
- **XY:** X 0,15 · Y 0,07 · σ 0,081
- **System / Modus:** diatonisch · Moll mit Lamento-Bass (stufig abwärts)
- **Pedal:** keins
- **Periode:** 6 Takte · `0:m@4 7:M/11@4 0:m7/10@4 9:ø7@4 8:maj7@4 7:sus4@2 7:M@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 4 | 4 | `7:M/11` | G/B | Dur-Dreiklang | 2,7,11 | B | 35 (B) ‖ 50 55 59 67  [D G B G] |
| 8 | 4 | `0:m7/10` | Cm7/B♭ | Moll mit kleiner Septime | 0,3,7,10 | B♭ | 34 (B♭) ‖ 51 58 60 67  [E♭ B♭ C G] |
| 12 | 4 | `9:ø7` | Aø7 | halbverminderter Septakkord | 0,3,7,9 | A | 33 (A) ‖ 51 57 60 67  [E♭ A C G] |
| 16 | 4 | `8:maj7` | A♭maj7 | Dur mit großer Septime | 0,3,7,8 | A♭ | 32 (A♭) ‖ 51 56 60 67  [E♭ A♭ C G] |
| 20 | 2 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 67  [D G C G] |
| 22 | 2 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 50 55 59 67  [D G B G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -1,0,-1,0; 2→3: +1,+3,+1,0; 3→4: 0,-1,0,0; 4→5: 0,-1,0,0; 5→6: -1,-1,0,0; 6→7: 0,0,-1,0; 7→1: +1,0,+1,0
- **Begründung:** Der Bass sinkt stufig von C bis G (C–B–B♭–A–A♭–G), darüber bewegen sich je Wechsel nur ein bis zwei Oberstimmen im Halb- oder Ganztonschritt. Aø7 ist halbvermindert (A C E♭ G), nicht vollvermindert. Ruhig gesetzt wird daraus eine leise Trauer ohne Drama.
- **Rhythmen:** R08 Einzelne Klaviertöne, R01 Prärie-Atem · **Texturprofil:** Bittersüße Erinnerung
- **Zeitlich kompatible Motive:** M01 Weite Quinte (0,4); M03 Einsames Horn (3); M04 Hoffnungsantwort (1,5); M11 Chromatischer Seufzer (4); M12 Klischee-Gegenstimme (3); M19 Lagerfeuer-Weise (2); M27 Verzerrtes Kinderlied (1,3,5); M29 Gewitter (4) … (+1)
- **Morph-Nachbarn:** H02 Rostige Windmühle (6→2, 0 HT, Morph); H05 Einsame Landstraße (1→4, 0 HT, Morph); H06 Regen am Fenster (3→2, 0 HT, Morph); H08 Hügel der Ahnen (1→1, 0 HT, Morph)
- **Quelle:** Lamento-Topos (allgemein), QA12 (Einzeltöne des Klaviers als Kinderperspektive) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H04 · Staub und Wind

- **Profil:** AMERICANA · **Ausdruck:** Dürre, ausgedörrtes Land · **Kernauswahl-Priorität:** 2
- **XY:** X 0,03 · Y 0,12 · σ 0,098
- **System / Modus:** modal · phrygisch-äolischer Bordun
- **Pedal:** C (MIDI 36)
- **Periode:** 8 Takte · `0:5@8 1:M/0@8 0:sus4@8 10:m/0@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:5` | C5 | terzloser Quintklang | 0,7 | C | 36 (C) ‖ 48 67 72 79  [C G C G] |
| 8 | 8 | `1:M/0` | D♭/C | Dur-Dreiklang | 1,5,8 | C | 36 (C) ‖ 49 65 73 80  [D♭ F D♭ A♭] |
| 16 | 8 | `0:sus4` | Csus4 | Quartvorhalt-Klang (sus4) | 0,5,7 | C | 36 (C) ‖ 48 65 72 79  [C F C G] |
| 24 | 8 | `10:m/0` | B♭m/C | Moll-Dreiklang | 1,5,10 | C | 36 (C) ‖ 46 65 73 77  [B♭ F D♭ F] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: +1,-2,+1,+1; 2→3: -1,0,-1,-1; 3→4: -2,0,+1,-2; 4→1: +2,+2,-1,+2
- **Begründung:** Über dem Grundton reibt sich D♭-Dur (phrygische ♭II) an der Quinte; danach Quartvorhalt und b-Moll über C. Bild des Staubsturms als leise Bedrohung der Landschaft.
- **Rhythmen:** R02 Quint-Bordun, R35 Tiefer Herzschlag · **Texturprofil:** Prärie-Weite
- **Zeitlich kompatible Motive:** M25 Aufbruchsruf (4,5); M27 Verzerrtes Kinderlied (0,1,4,5)
- **Morph-Nachbarn:** H02 Rostige Windmühle (3→4, 0 HT, Morph); H01 Verlassene Farm (1→1, 0 HT, Morph); H08 Hügel der Ahnen (1→8, 0 HT, Morph); H30 Geheimnis hinter der Scheune (2→2, 1 HT, Morph)
- **Quelle:** QA34 (Dust-Bowl-Dokumentarfilm, Thomson), eigene Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** B – Erweiterung

## A02 · Leise Melancholie

*Zentrum X 0,22 · Y 0,12 — Einsamkeit, schmerzliche Erinnerung*

### H05 · Einsame Landstraße

- **Profil:** AMERICANA · **Ausdruck:** Einsamkeit, endlose leere Straße · **Kernauswahl-Priorität:** 1
- **XY:** X 0,20 · Y 0,10 · σ 0,064
- **System / Modus:** diatonisch · äolisch über Pedal, Septnonfarben
- **Pedal:** C (MIDI 36)
- **Periode:** 8 Takte · `0:madd9@8 3:maj7/0@8 5:m6/0@8 0:m@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:madd9` | Cm(add9) | Moll mit hinzugefügter None | 0,2,3,7 | C | 36 (C) ‖ 51 55 60 62  [E♭ G C D] |
| 8 | 8 | `3:maj7/0` | E♭maj7/C | Dur mit großer Septime | 2,3,7,10 | C | 36 (C) ‖ 51 55 58 62  [E♭ G B♭ D] |
| 16 | 8 | `5:m6/0` | Fm6/C | Moll mit großer Sexte | 0,2,5,8 | C | 36 (C) ‖ 53 56 60 62  [F A♭ C D] |
| 24 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 51 55 60 63  [E♭ G C E♭] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,-2,0; 2→3: +2,+1,+2,0; 3→4: -2,-1,0,+1; 4→1: 0,0,0,-1
- **Begründung:** E♭maj7 über C ergibt den Klang Cm9, Fm6 über C den Schatten der Moll-Subdominante. Der Bass liegt, nur die Farben wandern – synthetische Flächen und ein einzelnes Klavier tragen genügen.
- **Rhythmen:** R01 Prärie-Atem, R08 Einzelne Klaviertöne · **Texturprofil:** Elektronische Felder
- **Zeitlich kompatible Motive:** M01 Weite Quinte (0,1,7); M04 Hoffnungsantwort (0); M13 Regentropfen (3,4); M29 Gewitter (4,5)
- **Morph-Nachbarn:** H03 Leeres Klassenzimmer (4→1, 0 HT, Morph); H07 Verblasstes Foto (3→3, 0 HT, Morph); H08 Hügel der Ahnen (4→1, 0 HT, Morph); H11 Stimmen im Feld (1→1, 0 HT, Morph)
- **Quelle:** QA14 (Field of Dreams: überwiegend elektronisch), QA19 (statische Strukturen) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H06 · Regen am Fenster

- **Profil:** AMERICANA · **Ausdruck:** Grübeln, Regen, innere Stille · **Kernauswahl-Priorität:** 1
- **XY:** X 0,26 · Y 0,16 · σ 0,064
- **System / Modus:** diatonisch · Moll mit Klischee-Innenstimme, jazzbeeinflusst
- **Pedal:** keins
- **Periode:** 8 Takte · `0:m9@8 0:m7@4 0:m6@4 5:m9@8 7:7sus4@4 7:7b9@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:m9` | Cm9 | Moll mit kleiner Septime und None | 0,2,3,7,10 | C | 36 (C) ‖ 51 58 60 62 67  [E♭ B♭ C D G] |
| 8 | 4 | `0:m7` | Cm7 | Moll mit kleiner Septime | 0,3,7,10 | C | 36 (C) ‖ 51 58 60 63 67  [E♭ B♭ C E♭ G] |
| 12 | 4 | `0:m6` | Cm6 | Moll mit großer Sexte | 0,3,7,9 | C | 36 (C) ‖ 51 57 60 63 67  [E♭ A C E♭ G] |
| 16 | 8 | `5:m9` | Fm9 | Moll mit kleiner Septime und None | 0,3,5,7,8 | F | 41 (F) ‖ 51 56 60 65 67  [E♭ A♭ C F G] |
| 24 | 4 | `7:7sus4` | G7sus4 | Quartvorhalt mit kleiner Septime | 0,2,5,7 | G | 31 (G) ‖ 50 55 60 65 67  [D G C F G] |
| 28 | 4 | `7:7b9` | G7(♭9) | Dominantseptakkord mit kleiner None | 2,5,7,8,11 | G | 31 (G) ‖ 50 55 59 65 68  [D G B F A♭] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,0,+1,0; 2→3: 0,-1,0,0,0; 3→4: 0,-1,0,+2,0; 4→5: -1,-1,0,0,0; 5→6: 0,0,-1,0,+1; 6→1: +1,+3,+1,-3,-1
- **Begründung:** Die None verschwindet, die Septime sinkt zur Sexte (B♭→A), Fm9 und die Sus-Dominante mit kleiner None schließen den Kreis. Intime, jazznahe Klavierharmonik.
- **Rhythmen:** R10 Klavier-Ballade (synkopiert), R06 Dezimenbass · **Texturprofil:** Bittersüße Erinnerung
- **Zeitlich kompatible Motive:** M01 Weite Quinte (0,6); M02 Prärie-Ruf (0,1); M03 Einsames Horn (3,4); M04 Hoffnungsantwort (0,1,7); M19 Lagerfeuer-Weise (2); M21 Ferne Trompete (5,6); M25 Aufbruchsruf (4,5,6,7); M27 Verzerrtes Kinderlied (4,5,6,7) … (+2)
- **Morph-Nachbarn:** H11 Stimmen im Feld (5→3, 0 HT, Morph); H03 Leeres Klassenzimmer (2→3, 0 HT, Morph); H09 Weite Prärie (5→4, 0 HT, Morph); H17 Lagerfeuer (1→3, 0 HT, Morph)
- **Quelle:** QA16 (Grusin, Klavierlage), K34 (Klischee) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H07 · Verblasstes Foto

- **Profil:** AMERICANA · **Ausdruck:** Erinnerung, die verblasst · **Kernauswahl-Priorität:** 2
- **XY:** X 0,30 · Y 0,08 · σ 0,065
- **System / Modus:** diatonisch · Dur mit Moll-Subdominante
- **Pedal:** keins
- **Periode:** 8 Takte · `0:add9@8 4:m7@8 5:m6@8 0:M/7@4 7:sus4@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 52 55 60 62  [E G C D] |
| 8 | 8 | `4:m7` | Em7 | Moll mit kleiner Septime | 2,4,7,11 | E | 40 (E) ‖ 52 55 59 62  [E G B D] |
| 16 | 8 | `5:m6` | Fm6 | Moll mit großer Sexte | 0,2,5,8 | F | 41 (F) ‖ 53 56 60 62  [F A♭ C D] |
| 24 | 4 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 52 55 60 64  [E G C E] |
| 28 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 62  [D G C D] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,-1,0; 2→3: +1,+1,+1,0; 3→4: -1,-1,0,+2; 4→5: -2,0,0,-2; 5→1: +2,0,0,0
- **Begründung:** Cadd9 und Em7 teilen drei Töne; Fm6 trübt mit A♭ ein, bevor I⁶₄ und der Quartvorhalt zurückführen.
- **Rhythmen:** R08 Einzelne Klaviertöne, R05 Pastoraler Bass · **Texturprofil:** Bittersüße Erinnerung
- **Zeitlich kompatible Motive:** M01 Weite Quinte (0,6,7); M04 Hoffnungsantwort (0,7); M06 Veranda-Frage (0); M09 Fragende Sexte (0,1,6); M13 Regentropfen (4); M16 Kleinstadt-Pfiff (0,1,6); M23 Heimkehr-Hymne (0,7); M24 Erfüllungsbogen (3) … (+2)
- **Morph-Nachbarn:** H12 Fernes Gewitter (5→4, 0 HT, Morph); H09 Weite Prärie (1→2, 0 HT, Morph); H05 Einsame Landstraße (3→3, 0 HT, Morph); H10 Morgen auf der Prärie (1→2, 0 HT, Morph)
- **Bedrohter Zwilling** (9>b9, 5>#5): leicht = 0:add9→{C,D♭,E,G} · 4:m7→{C,D,E,G} · 5:m6→{D♭,D,F,A♭} · 0:M/7→{C,E,G} · 7:sus4→{C,E♭,G}
- **Quelle:** K10 (Moll-Plagal), eigene Analyse · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H08 · Hügel der Ahnen

- **Profil:** AMERICANA · **Ausdruck:** Gedenken, Würde der Toten · **Kernauswahl-Priorität:** 1
- **XY:** X 0,18 · Y 0,18 · σ 0,062
- **System / Modus:** modal · Moll-Choral im Sacred-Harp-Satz, leere Schlussquinten
- **Pedal:** keins
- **Periode:** 8 Takte · `0:m@4 10:M@4 8:M@4 7:5@4 5:m@4 3:M@4 10:5@4 0:5@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 51 55 60  [C E♭ G C] |
| 4 | 4 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | B♭ | 34 (B♭) ‖ 46 50 53 58  [B♭ D F B♭] |
| 8 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 44 51 56 60  [A♭ E♭ A♭ C] |
| 12 | 4 | `7:5` | G5 | terzloser Quintklang | 2,7 | G | 31 (G) ‖ 43 50 55 62  [G D G D] |
| 16 | 4 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | F | 29 (F) ‖ 41 48 56 60  [F C A♭ C] |
| 20 | 4 | `3:M` | E♭ | Dur-Dreiklang | 3,7,10 | E♭ | 27 (E♭) ‖ 39 46 55 58  [E♭ B♭ G B♭] |
| 24 | 4 | `10:5` | B♭5 | terzloser Quintklang | 5,10 | B♭ | 34 (B♭) ‖ 41 46 53 58  [F B♭ F B♭] |
| 28 | 4 | `0:5` | C5 | terzloser Quintklang | 0,7 | C | 36 (C) ‖ 43 48 55 60  [G C G C] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,-1,-2,-2; 2→3: -2,+1,+3,+2; 3→4: -1,-1,-1,+2; 4→5: -2,-2,+1,-2; 5→6: -2,-2,-1,-2; 6→7: +2,0,-2,0; 7→8: +2,+2,+2,+2; 8→1: +5,+3,0,0
- **Begründung:** Modaler Choral mit terzlosen Kadenzen (G5, B♭5, C5); der Satz bleibt lange in der Tonika-Funktion und schließt auf der leeren Quinte. Tief und kompakt gesetzt; Quint- und Oktavparallelen sind ausdrücklich erlaubt.
- **Rhythmen:** R37 Choral in Halben · **Texturprofil:** Prärie-Weite
- **Zeitlich kompatible Motive:** M11 Chromatischer Seufzer (2); M13 Regentropfen (1,3); M27 Verzerrtes Kinderlied (3,7); M29 Gewitter (2,4); M30 Schicksalsmotiv (0)
- **Morph-Nachbarn:** H34 Schlaflose Nacht (1→1, 0 HT, Morph); H05 Einsame Landstraße (1→4, 0 HT, Morph); H03 Leeres Klassenzimmer (1→1, 0 HT, Morph); H32 Innerer Konflikt (1→1, 0 HT, Morph)
- **Quelle:** QA7 (Kelley: Parallelen, unvollständige Dreiklänge, lange Tonika-Phasen), QA8 · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

## A03 · Weite Prärie

*Zentrum X 0,38 · Y 0,05 — Weite, friedliche Natur, offene Räume*

### H09 · Weite Prärie

- **Profil:** AMERICANA · **Ausdruck:** Weite, offener Himmel · **Kernauswahl-Priorität:** 1
- **XY:** X 0,37 · Y 0,03 · σ 0,065
- **System / Modus:** modal · pandiatonische Farbwanderung über Quint-Bordun
- **Pedal:** C, G (MIDI 36, 43)
- **Periode:** 8 Takte · `0:sus2@8 0:add9@8 0:69@8 0:sus24@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:sus2` | Csus2 | Sekundvorhalt-Klang (sus2) | 0,2,7 | C | 36 (C) ‖ 50 67 72 74 79  [D G C D G] |
| 8 | 8 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 50 67 72 76 79  [D G C E G] |
| 16 | 8 | `0:69` | C6/9 | Dur mit Sexte und None (6/9) | 0,2,4,7,9 | C | 36 (C) ‖ 50 67 72 76 81  [D G C E A] |
| 24 | 8 | `0:sus24` | Csus2/4 | Sekund- und Quartklang ohne Terz (sus2/4) | 0,2,5,7 | C | 36 (C) ‖ 50 67 72 77 79  [D G C F G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,0,+2,0; 2→3: 0,0,0,0,+2; 3→4: 0,0,0,+1,-2; 4→1: 0,0,0,-3,0
- **Begründung:** Kein Akkordwechsel im funktionalen Sinn: über C–G kommen Terz, Sexte und Quarte hinzu und verschwinden wieder. Entwicklung allein durch Farbwechsel einzelner Stimmen – das Prinzip für sehr niedrige Intensität.
- **Rhythmen:** R02 Quint-Bordun, R01 Prärie-Atem, R03 Fernruf · **Texturprofil:** Prärie-Weite
- **Zeitlich kompatible Motive:** M01 Weite Quinte (0,1,2,3,4,5,6,7); M04 Hoffnungsantwort (0,1,2,3,4,5,6,7); M06 Veranda-Frage (2,3,4,5); M07 Veranda-Antwort (4,5); M08 Sehnsuchtsbogen (3,4); M09 Fragende Sexte (2,3,4,5); M10 Warme Gegenstimme (3,4); M14 Sommerflug (4,5) … (+12)
- **Morph-Nachbarn:** H12 Fernes Gewitter (1→4, 0 HT, Morph); H10 Morgen auf der Prärie (2→2, 0 HT, Morph); H07 Verblasstes Foto (2→1, 0 HT, Morph); H11 Stimmen im Feld (4→3, 0 HT, Morph)
- **Bedrohter Zwilling** (6>b6, 9>b9): leicht = 0:sus2→{C,D♭,G} · 0:add9→{C,D♭,E,G} · 0:69→{C,D,E,G,A♭} · 0:sus24→{C,D♭,F,G}
- **Quelle:** QA33/QA11 (offene Quinten, Weite), QA6, QA10 (Ruhe statt Zielstreben) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H10 · Morgen auf der Prärie

- **Profil:** AMERICANA · **Ausdruck:** Morgendämmerung, Erwachen der Landschaft · **Kernauswahl-Priorität:** 1
- **XY:** X 0,44 · Y 0,07 · σ 0,060
- **System / Modus:** modal · Polyakkord zweier Dur-Dreiklänge im Quintabstand
- **Pedal:** C (MIDI 36)
- **Periode:** 8 Takte · `POLY[0:M+7:M]@8 0:add9@8 POLY[5:M+0:M]/0@8 0:sus2@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `POLY[0:M+7:M]` | Poly(G über C) | Polyakkord (zwei Dreiklänge explizit) | 0,2,4,7,11 | C | 36 (C) ‖ 48 52 55 67 71 74  [C E G G B D] |
| 8 | 8 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 48 52 55 67 74  [C E G G D] |
| 16 | 8 | `POLY[5:M+0:M]/0` | Poly(C über F)/C | Polyakkord (zwei Dreiklänge explizit) | 0,4,5,7,9 | C | 36 (C) ‖ 53 57 60 72 76 79  [F A C C E G] |
| 24 | 8 | `0:sus2` | Csus2 | Sekundvorhalt-Klang (sus2) | 0,2,7 | C | 36 (C) ‖ 50 55 60 72 74  [D G C C D] |

- **Stimmbewegung (HT je Oberstimme):** 
- **Begründung:** Zwei Dur-Dreiklänge im Quintabstand übereinander (C unter G, F unter C) – das Verfahren ist belegt (Kleppinger), die Lage ist eigene Ableitung. Kein Werkzitat: Tonart, Lage und Folge sind frei.
- **Rhythmen:** R01 Prärie-Atem, R15 Harfenwelle · **Texturprofil:** Prärie-Weite
- **Zeitlich kompatible Motive:** M01 Weite Quinte (0,1,2,5,6,7); M04 Hoffnungsantwort (0,1,2,3,6,7); M05 Abendlied am Fluss (4); M06 Veranda-Frage (0,1,2,3); M07 Veranda-Antwort (5); M09 Fragende Sexte (0,1,2,3,4,5); M10 Warme Gegenstimme (3,4); M16 Kleinstadt-Pfiff (0,1,2,3,4,5) … (+9)
- **Morph-Nachbarn:** H13 Wind im Kornfeld (4→1, 0 HT, Morph); H14 Stille Sehnsucht (2→1, 0 HT, Morph); H09 Weite Prärie (2→2, 0 HT, Morph); H16 Nachdenkliche Erinnerung (3→1, 0 HT, Morph)
- **Quelle:** QA6 (Polyakkord aus zwei Dur-Dreiklängen im Quintabstand), QA33 · **Sicherheit:** B – Klasse belegt · **Stufe:** B – Erweiterung

### H11 · Stimmen im Feld

- **Profil:** AMERICANA · **Ausdruck:** Ahnung, Geisterhaftes, Ruf aus dem Feld · **Kernauswahl-Priorität:** 1
- **XY:** X 0,34 · Y 0,14 · σ 0,064
- **System / Modus:** chromatisch-mediantisch · schwebend-geheimnisvoll über Pedal (Horner-Grundprinzip)
- **Pedal:** keins
- **Periode:** 8 Takte · `0:madd9@8 8:maj7#11/0@8 0:sus24@8 5:9sus4/0@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:madd9` | Cm(add9) | Moll mit hinzugefügter None | 0,2,3,7 | C | 36 (C) ‖ 51 55 60 62 67  [E♭ G C D G] |
| 8 | 8 | `8:maj7#11/0` | A♭maj7(♯11)/C | Dur mit großer Septime und übermäßiger Undezime (lydisch) | 0,2,3,7,8 | C | 36 (C) ‖ 51 55 60 62 68  [E♭ G C D A♭] |
| 16 | 8 | `0:sus24` | Csus2/4 | Sekund- und Quartklang ohne Terz (sus2/4) | 0,2,5,7 | C | 36 (C) ‖ 53 55 60 62 67  [F G C D G] |
| 24 | 8 | `5:9sus4/0` | F9sus4/C | Quartvorhalt mit kleiner Septime und None (9sus4) | 0,3,5,7,10 | C | 36 (C) ‖ 53 55 60 63 70  [F G C E♭ B♭] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,0,0,+1; 2→3: +2,0,0,0,-1; 3→4: 0,0,0,+1,+3; 4→1: -2,0,0,-1,-3
- **Begründung:** Über liegendem C wechseln c-Moll mit None, A♭maj7(♯11) und terzlose Sekund-Quart-Klänge: die Terz verschwindet, Farben schweben ohne Funktion.
- **Rhythmen:** R16 Synthesizer-Puls, R04 Weiter Himmel · **Texturprofil:** Elektronische Felder
- **Zeitlich kompatible Motive:** M01 Weite Quinte (0,1,2,3,4,7); M02 Prärie-Ruf (5,6); M03 Einsames Horn (1,2); M04 Hoffnungsantwort (0,1,2,3,4,5); M11 Chromatischer Seufzer (2,3); M13 Regentropfen (1,2); M21 Ferne Trompete (4); M25 Aufbruchsruf (4,5,6,7) … (+3)
- **Morph-Nachbarn:** H06 Regen am Fenster (3→5, 0 HT, Morph); H09 Weite Prärie (3→4, 0 HT, Morph); H05 Einsame Landstraße (1→1, 0 HT, Morph); H07 Verblasstes Foto (1→1, 1 HT, Morph)
- **Quelle:** QA14 (Field of Dreams: geisterhafte, ruhige Flächen), QA37 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H12 · Fernes Gewitter

- **Profil:** AMERICANA · **Ausdruck:** Weite mit fernem Grollen · **Kernauswahl-Priorität:** 2
- **XY:** X 0,32 · Y 0,03 · σ 0,084
- **System / Modus:** modal · mixolydisch, ♭VII als Horizont
- **Pedal:** keins
- **Periode:** 8 Takte · `0:5@8 10:sus2/0@8 5:sus2/0@8 0:sus2@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:5` | C5 | terzloser Quintklang | 0,7 | C | 36 (C) ‖ 48 55 60 67  [C G C G] |
| 8 | 8 | `10:sus2/0` | B♭sus2/C | Sekundvorhalt-Klang (sus2) | 0,5,10 | C | 36 (C) ‖ 48 53 60 70  [C F C B♭] |
| 16 | 8 | `5:sus2/0` | Fsus2/C | Sekundvorhalt-Klang (sus2) | 0,5,7 | C | 36 (C) ‖ 48 53 60 67  [C F C G] |
| 24 | 8 | `0:sus2` | Csus2 | Sekundvorhalt-Klang (sus2) | 0,2,7 | C | 36 (C) ‖ 48 55 62 67  [C G D G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,-2,0,+3; 2→3: 0,0,0,-3; 3→4: 0,+2,+2,0; 4→1: 0,0,-2,0
- **Begründung:** Quintklang, ♭VII- und IV-Sekundklänge über dem Grundton, Rückkehr zum Sekundklang der Tonika: mixolydische Weite ohne Terz; das ferne Grollen liefert die Perkussion.
- **Rhythmen:** R02 Quint-Bordun, R18 Fernes Grollen · **Texturprofil:** Prärie-Weite
- **Zeitlich kompatible Motive:** M01 Weite Quinte (5,6); M02 Prärie-Ruf (1); M04 Hoffnungsantwort (6,7); M25 Aufbruchsruf (4,5); M27 Verzerrtes Kinderlied (0,1,4,5,6,7)
- **Morph-Nachbarn:** H09 Weite Prärie (4→1, 0 HT, Morph); H07 Verblasstes Foto (4→5, 0 HT, Morph); H10 Morgen auf der Prärie (4→4, 0 HT, Morph); H13 Wind im Kornfeld (4→1, 0 HT, Morph)
- **Quelle:** QA33, QA11 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H13 · Wind im Kornfeld

- **Profil:** AMERICANA · **Ausdruck:** Wind, Kornfeld, Ahnung · **Kernauswahl-Priorität:** 1
- **XY:** X 0,42 · Y 0,11 · σ 0,060
- **System / Modus:** hybrid · Sekundklang über wanderndem Bass (elektronische Fläche)
- **Pedal:** keins
- **Periode:** 8 Takte · `0:sus2@8 0:sus2/9@8 0:sus2/5@8 0:sus2/7@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:sus2` | Csus2 | Sekundvorhalt-Klang (sus2) | 0,2,7 | C | 36 (C) ‖ 50 55 60 67  [D G C G] |
| 8 | 8 | `0:sus2/9` | Csus2/A | Sekundvorhalt-Klang (sus2) | 0,2,7 | A | 33 (A) ‖ 50 55 60 67  [D G C G] |
| 16 | 8 | `0:sus2/5` | Csus2/F | Sekundvorhalt-Klang (sus2) | 0,2,7 | F | 29 (F) ‖ 50 55 60 67  [D G C G] |
| 24 | 8 | `0:sus2/7` | Csus2/G | Sekundvorhalt-Klang (sus2) | 0,2,7 | G | 31 (G) ‖ 50 55 60 67  [D G C G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,0,0; 2→3: 0,0,0,0; 3→4: 0,0,0,0; 4→1: 0,0,0,0
- **Begründung:** Ein einziger Klang (C–D–G) bleibt stehen, der Bass wandert A–F–G: die Fläche färbt sich zu Am7(11), Fmaj9 und Gsus4. Melodische Fragmente können frei darüber liegen.
- **Rhythmen:** R16 Synthesizer-Puls, R11 Klavierteppich · **Texturprofil:** Elektronische Felder
- **Zeitlich kompatible Motive:** M01 Weite Quinte (0,1,2,3,4,5,6,7); M04 Hoffnungsantwort (0,1,2,3,4,5,6,7); M27 Verzerrtes Kinderlied (0,1,2,3,4,5,6,7)
- **Morph-Nachbarn:** H10 Morgen auf der Prärie (1→4, 0 HT, Morph); H09 Weite Prärie (1→1, 0 HT, Morph); H07 Verblasstes Foto (1→5, 0 HT, Morph); H12 Fernes Gewitter (1→4, 0 HT, Morph)
- **Quelle:** QA14 (Horner: Field of Dreams großteils elektronisch, Orchester erst am Ende), eigene Analyse · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## A04 · Stille Sehnsucht

*Zentrum X 0,52 · Y 0,14 — Sehnsucht, nachdenkliche Erinnerung*

### H14 · Stille Sehnsucht

- **Profil:** AMERICANA · **Ausdruck:** Sehnsucht, offener Schluss · **Kernauswahl-Priorität:** 1
- **XY:** X 0,50 · Y 0,12 · σ 0,060
- **System / Modus:** diatonisch · Dur mit Septakkorden der VI. und III. Stufe
- **Pedal:** keins
- **Periode:** 8 Takte · `0:add9@8 9:m7@8 4:m7@8 5:maj7@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 52 55 60 62  [E G C D] |
| 8 | 8 | `9:m7` | Am7 | Moll mit kleiner Septime | 0,4,7,9 | A | 33 (A) ‖ 52 55 57 60  [E G A C] |
| 16 | 8 | `4:m7` | Em7 | Moll mit kleiner Septime | 2,4,7,11 | E | 40 (E) ‖ 52 55 59 62  [E G B D] |
| 24 | 8 | `5:maj7` | Fmaj7 | Dur mit großer Septime | 0,4,5,9 | F | 41 (F) ‖ 53 57 60 64  [F A C E] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,-3,-2; 2→3: 0,0,+2,+2; 3→4: +1,+2,+1,+2; 4→1: -1,-2,0,-2
- **Begründung:** Langsame Folge I–vi⁷–iii⁷–IVmaj7: die ersten beiden Wechsel halten zwei Töne, iii⁷→IVmaj7 verschiebt alle Stimmen schrittweise; die Periode endet offen auf IVmaj7.
- **Rhythmen:** R11 Klavierteppich, R01 Prärie-Atem · **Texturprofil:** Elektronische Felder
- **Zeitlich kompatible Motive:** M01 Weite Quinte (0); M04 Hoffnungsantwort (0,1); M05 Abendlied am Fluss (6); M06 Veranda-Frage (0,1); M09 Fragende Sexte (0,1,2,3,6,7); M10 Warme Gegenstimme (1,2); M12 Klischee-Gegenstimme (2,3); M15 Helles Kinderlied (3,7) … (+9)
- **Morph-Nachbarn:** H10 Morgen auf der Prärie (1→2, 0 HT, Morph); H15 Brief von zuhause (2→6, 0 HT, Morph); H19 Morgen am See (3→3, 0 HT, Morph); H21 Stiller Teich (1→1, 0 HT, Morph)
- **Bedrohter Zwilling** (9>b9, 5>b5): leicht = 0:add9→{C,D♭,E,G} · 9:m7→{C,E♭,G,A} · 4:m7→{D,E,G,B♭} · 5:maj7→{E,F,A,B}
- **Quelle:** QA25/QA26 (Horner: Zurückhaltung), eigene Analyse · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H15 · Brief von zuhause

- **Profil:** AMERICANA · **Ausdruck:** Heimweh, Zärtlichkeit · **Kernauswahl-Priorität:** 1
- **XY:** X 0,56 · Y 0,18 · σ 0,064
- **System / Modus:** diatonisch · stufig steigender Bass, Dezimen zur Oberstimme
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@4 7:M/2@4 0:M/4@4 5:add9@4 0:M/7@4 9:m7@4 5:maj7@4 7:sus4@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 4 | 4 | `7:M/2` | G/D | Dur-Dreiklang | 2,7,11 | D | 38 (D) ‖ 50 55 59 67  [D G B G] |
| 8 | 4 | `0:M/4` | C/E | Dur-Dreiklang | 0,4,7 | E | 40 (E) ‖ 52 55 60 67  [E G C G] |
| 12 | 4 | `5:add9` | Fadd9 | Dur mit hinzugefügter None | 0,5,7,9 | F | 41 (F) ‖ 53 55 60 69  [F G C A] |
| 16 | 4 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 52 55 60 67  [E G C G] |
| 20 | 4 | `9:m7` | Am7 | Moll mit kleiner Septime | 0,4,7,9 | A | 33 (A) ‖ 52 55 60 69  [E G C A] |
| 24 | 4 | `5:maj7` | Fmaj7 | Dur mit großer Septime | 0,4,5,9 | F | 29 (F) ‖ 52 53 60 69  [E F C A] |
| 28 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 67  [D G C G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,0,-1,0; 2→3: +2,0,+1,0; 3→4: +1,0,0,+2; 4→5: -1,0,0,-2; 5→6: 0,0,0,+2; 6→7: 0,-2,0,0; 7→8: -2,+2,0,-2; 8→1: +2,0,0,0
- **Begründung:** Der Bass steigt C–D–E–F–G–A und fällt zum Schluss auf F und G zurück; die Gegenstimme des Rhythmus „Dezimenbass“ (Tonfunktion T+12) läuft in Dezimen mit. Lyrische Bassführung statt Akkordblöcken.
- **Rhythmen:** R06 Dezimenbass, R09 Klavier-Wiege · **Texturprofil:** Veranda-Klavier
- **Zeitlich kompatible Motive:** M01 Weite Quinte (0); M04 Hoffnungsantwort (1,7); M05 Abendlied am Fluss (5); M09 Fragende Sexte (0,2,4,5,6); M10 Warme Gegenstimme (2,4); M12 Klischee-Gegenstimme (5); M16 Kleinstadt-Pfiff (0,2,4,5,6); M17 Drachen im Wind (5,6) … (+6)
- **Morph-Nachbarn:** H41 Erinnerung an den Sommer (4→2, 0 HT, Morph); H38 Bittersüße Nostalgie (7→3, 0 HT, Morph); H14 Stille Sehnsucht (6→2, 0 HT, Morph); H21 Stiller Teich (6→3, 0 HT, Morph)
- **Bedrohter Zwilling** (5>#5, 9>b9): leicht = 0:M→{C,E,A♭} · 7:M/2→{D,G,B} · 0:M/4→{C,E,A♭} · 5:add9→{D♭,F,G,A} · 0:M/7→{C,E,G} · 9:m7→{C,F,G,A} · 5:maj7→{D♭,E,F,A} · 7:sus4→{C,E♭,G}
- **Quelle:** eigene Ableitung (Dezimenkontrapunkt), QA16 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H16 · Nachdenkliche Erinnerung

- **Profil:** AMERICANA · **Ausdruck:** Nachdenken, Rückblick · **Kernauswahl-Priorität:** 2
- **XY:** X 0,47 · Y 0,19 · σ 0,068
- **System / Modus:** diatonisch · Septnonakkorde, Sus-Dominante (Klavierharmonik)
- **Pedal:** keins
- **Periode:** 8 Takte · `5:maj9@8 0:69/4@8 2:m9@8 7:9sus4@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `5:maj9` | Fmaj9 | Dur mit großer Septime und None | 0,4,5,7,9 | F | 41 (F) ‖ 53 57 60 64 67  [F A C E G] |
| 8 | 8 | `0:69/4` | C6/9/E | Dur mit Sexte und None (6/9) | 0,2,4,7,9 | E | 40 (E) ‖ 52 57 60 62 67  [E A C D G] |
| 16 | 8 | `2:m9` | Dm9 | Moll mit kleiner Septime und None | 0,2,4,5,9 | D | 38 (D) ‖ 52 57 60 62 65  [E A C D F] |
| 24 | 8 | `7:9sus4` | G9sus4 | Quartvorhalt mit kleiner Septime und None (9sus4) | 0,2,5,7,9 | G | 31 (G) ‖ 53 57 60 62 67  [F A C D G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -1,0,0,-2,0; 2→3: 0,0,0,0,-2; 3→4: +1,0,0,0,+2; 4→1: 0,0,0,+2,0
- **Begründung:** Fmaj9 – C6/9 über E – Dm9 – G9sus4: lauter erweiterte Klänge mit großen gemeinsamen Tonmengen; die Dominante bleibt im Quartvorhalt.
- **Rhythmen:** R10 Klavier-Ballade (synkopiert) · **Texturprofil:** Veranda-Klavier
- **Zeitlich kompatible Motive:** M01 Weite Quinte (1,2,6); M04 Hoffnungsantwort (2,6,7); M05 Abendlied am Fluss (0,3,4,5); M06 Veranda-Frage (2,5); M07 Veranda-Antwort (1,2,3,6); M09 Fragende Sexte (0,1,2,3,4,5); M10 Warme Gegenstimme (0,1,2); M12 Klischee-Gegenstimme (6,7) … (+14)
- **Morph-Nachbarn:** H10 Morgen auf der Prärie (1→3, 0 HT, Morph); H39 Album der Großeltern (4→8, 0 HT, Morph); H19 Morgen am See (3→5, 0 HT, Morph); H21 Stiller Teich (4→8, 0 HT, Morph)
- **Quelle:** QA16 (Grusin), eigene Analyse · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H17 · Lagerfeuer

- **Profil:** AMERICANA · **Ausdruck:** Nacht unter Sternen, Gemeinschaft · **Kernauswahl-Priorität:** 2
- **XY:** X 0,46 · Y 0,10 · σ 0,060
- **System / Modus:** modal · dorisch, i–IV über Pedal
- **Pedal:** C (MIDI 36)
- **Periode:** 8 Takte · `0:m7@8 5:M/0@8 0:m9@8 5:add9/0@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:m7` | Cm7 | Moll mit kleiner Septime | 0,3,7,10 | C | 36 (C) ‖ 51 55 58 60 67  [E♭ G B♭ C G] |
| 8 | 8 | `5:M/0` | F/C | Dur-Dreiklang | 0,5,9 | C | 36 (C) ‖ 48 53 57 60 65  [C F A C F] |
| 16 | 8 | `0:m9` | Cm9 | Moll mit kleiner Septime und None | 0,2,3,7,10 | C | 36 (C) ‖ 48 51 58 62 67  [C E♭ B♭ D G] |
| 24 | 8 | `5:add9/0` | Fadd9/C | Dur mit hinzugefügter None | 0,5,7,9 | C | 36 (C) ‖ 48 53 57 60 67  [C F A C G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -3,-2,-1,0,-2; 2→3: 0,-2,+1,+2,+2; 3→4: 0,+2,-1,-2,0; 4→1: +3,+2,+1,0,0
- **Begründung:** Die dorische Dur-IV (F mit A) hellt den Moll-Grund auf; Gitarrenlage, eine Melodik im Stil eines Volkslieds passt darüber.
- **Rhythmen:** R13 Gitarren-Picking, R17 Atmende Gegenstimme · **Texturprofil:** Dezente Folk-Wärme
- **Zeitlich kompatible Motive:** M01 Weite Quinte (4); M02 Prärie-Ruf (0,4,7); M04 Hoffnungsantwort (4,5); M19 Lagerfeuer-Weise (1,5,6); M25 Aufbruchsruf (6,7); M26 Triumphruf (5); M27 Verzerrtes Kinderlied (6,7); M31 Gefahr (2,3,6,7)
- **Morph-Nachbarn:** H10 Morgen auf der Prärie (4→3, 1 HT, Morph); H15 Brief von zuhause (4→4, 0 HT, Morph); H14 Stille Sehnsucht (2→4, 1 HT, Morph); H16 Nachdenkliche Erinnerung (4→1, 1 HT, Morph)
- **Quelle:** QA27 (Gitarre, Akkordeon statt Mundharmonika), K4 (dorisch) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## A05 · Abendlicht am Fluss

*Zentrum X 0,66 · Y 0,05 — Ruhe, Natur, warmes Abendlicht*

### H18 · Abendlicht am Fluss

- **Profil:** AMERICANA · **Ausdruck:** Ruhe, Wasser, warmes Licht · **Kernauswahl-Priorität:** 1
- **XY:** X 0,64 · Y 0,04 · σ 0,060
- **System / Modus:** diatonisch · Dur über Pedal, wandernde Sexte und Septime
- **Pedal:** C (MIDI 36)
- **Periode:** 8 Takte · `0:M6@8 5:add9/0@8 0:maj7@8 2:m7/0@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:M6` | C6 | Dur mit großer Sexte | 0,4,7,9 | C | 36 (C) ‖ 55 57 60 64  [G A C E] |
| 8 | 8 | `5:add9/0` | Fadd9/C | Dur mit hinzugefügter None | 0,5,7,9 | C | 36 (C) ‖ 55 57 60 65  [G A C F] |
| 16 | 8 | `0:maj7` | Cmaj7 | Dur mit großer Septime | 0,4,7,11 | C | 36 (C) ‖ 55 59 60 64  [G B C E] |
| 24 | 8 | `2:m7/0` | Dm7/C | Moll mit kleiner Septime | 0,2,5,9 | C | 36 (C) ‖ 53 57 60 62  [F A C D] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,0,+1; 2→3: 0,+2,0,-1; 3→4: -2,-2,0,-2; 4→1: +2,0,0,+2
- **Begründung:** Über dem Grundton wechseln C6, Fadd9, Cmaj7 und Dm7: Sexte, None und Septime lösen sich ab, der Klang bleibt hell und unbewegt.
- **Rhythmen:** R11 Klavierteppich, R02 Quint-Bordun · **Texturprofil:** Elektronische Felder
- **Zeitlich kompatible Motive:** M05 Abendlied am Fluss (1); M09 Fragende Sexte (0,1,4,5); M10 Warme Gegenstimme (0,1); M14 Sommerflug (6,7); M16 Kleinstadt-Pfiff (0,1,4,5); M17 Drachen im Wind (0,1); M19 Lagerfeuer-Weise (0,1,2,5); M20 Prärie-Hymne (0) … (+7)
- **Morph-Nachbarn:** H21 Stiller Teich (1→3, 0 HT, Morph); H20 Flussnebel am Morgen (3→1, 0 HT, Morph); H19 Morgen am See (1→4, 1 HT, Morph); H15 Brief von zuhause (1→6, 0 HT, Morph)
- **Bedrohter Zwilling** (6>b6, 9>b9): leicht = 0:M6→{C,E,G,A♭} · 5:add9/0→{C,F,F♯,A} · 0:maj7→{C,E,G,B} · 2:m7/0→{C,D,F,A}
- **Quelle:** QA19 (Isham: ruhige, statische Klangbetten), eigene Analyse · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H19 · Morgen am See

- **Profil:** AMERICANA · **Ausdruck:** Stille, Wasser, Morgenlicht · **Kernauswahl-Priorität:** 2
- **XY:** X 0,58 · Y 0,06 · σ 0,075
- **System / Modus:** diatonisch · jazzgefärbte Klavierharmonik (Grusin-Grundprinzip)
- **Pedal:** keins
- **Periode:** 8 Takte · `0:maj9@8 5:maj7#11@8 4:m7@4 9:m9@4 2:m9@4 7:9sus4@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:maj9` | Cmaj9 | Dur mit großer Septime und None | 0,2,4,7,11 | C | 36 (C) ‖ 48 50 52 55 59  [C D E G B] |
| 8 | 8 | `5:maj7#11` | Fmaj7(♯11) | Dur mit großer Septime und übermäßiger Undezime (lydisch) | 0,4,5,9,11 | F | 41 (F) ‖ 48 52 53 57 59  [C E F A B] |
| 16 | 4 | `4:m7` | Em7 | Moll mit kleiner Septime | 2,4,7,11 | E | 40 (E) ‖ 47 50 52 55 59  [B D E G B] |
| 20 | 4 | `9:m9` | Am9 | Moll mit kleiner Septime und None | 0,4,7,9,11 | A | 33 (A) ‖ 45 48 52 55 59  [A C E G B] |
| 24 | 4 | `2:m9` | Dm9 | Moll mit kleiner Septime und None | 0,2,4,5,9 | D | 38 (D) ‖ 45 50 52 53 60  [A D E F C] |
| 28 | 4 | `7:9sus4` | G9sus4 | Quartvorhalt mit kleiner Septime und None (9sus4) | 0,2,5,7,9 | G | 31 (G) ‖ 45 50 53 55 60  [A D F G C] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+2,+1,+2,0; 2→3: -1,-2,-1,-2,0; 3→4: -2,-2,0,0,0; 4→5: 0,+2,0,-2,+1; 5→6: 0,0,+1,+2,0; 6→1: +3,0,-1,0,-1
- **Begründung:** Cmaj9 – Fmaj7(♯11) – Em7 – Am9 – Dm9 – G9sus4: Hymnenruhe mit Jazz-Voicings, die Dominante bleibt im Quartvorhalt.
- **Rhythmen:** R10 Klavier-Ballade (synkopiert), R09 Klavier-Wiege · **Texturprofil:** Veranda-Klavier
- **Zeitlich kompatible Motive:** M01 Weite Quinte (0,7); M04 Hoffnungsantwort (0,7); M05 Abendlied am Fluss (2,5,6); M06 Veranda-Frage (0,4,6); M07 Veranda-Antwort (5,7); M09 Fragende Sexte (0,1,2,3,5,6); M10 Warme Gegenstimme (4); M12 Klischee-Gegenstimme (5,7) … (+14)
- **Morph-Nachbarn:** H21 Stiller Teich (6→8, 0 HT, Morph); H14 Stille Sehnsucht (3→3, 0 HT, Morph); H10 Morgen auf der Prärie (1→1, 0 HT, Morph); H16 Nachdenkliche Erinnerung (5→3, 0 HT, Morph)
- **Quelle:** QA38 (Grusin: Hymnenbezug von On Golden Pond), QA16 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H20 · Flussnebel am Morgen

- **Profil:** AMERICANA · **Ausdruck:** Morgennebel, Schweben · **Kernauswahl-Priorität:** 2
- **XY:** X 0,70 · Y 0,09 · σ 0,075
- **System / Modus:** modal · lydisch über Pedal
- **Pedal:** C (MIDI 36)
- **Periode:** 8 Takte · `0:maj7@8 2:add9/0@8 0:maj7#11@8 7:add9/0@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:maj7` | Cmaj7 | Dur mit großer Septime | 0,4,7,11 | C | 36 (C) ‖ 48 55 59 64 67  [C G B E G] |
| 8 | 8 | `2:add9/0` | Dadd9/C | Dur mit hinzugefügter None | 2,4,6,9 | C | 36 (C) ‖ 50 54 57 64 69  [D F♯ A E A] |
| 16 | 8 | `0:maj7#11` | Cmaj7(♯11) | Dur mit großer Septime und übermäßiger Undezime (lydisch) | 0,4,6,7,11 | C | 36 (C) ‖ 48 54 59 64 67  [C F♯ B E G] |
| 24 | 8 | `7:add9/0` | Gadd9/C | Dur mit hinzugefügter None | 2,7,9,11 | C | 36 (C) ‖ 47 55 57 62 67  [B G A D G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: +2,-1,-2,0,+2; 2→3: -2,0,+2,0,-2; 3→4: -1,+1,-2,-2,0; 4→1: +1,0,+2,+2,0
- **Begründung:** D-Dur mit None über C bringt die ♯4; G-Dur mit None über C klingt wie Cmaj9(♯11). Schweben ohne Funktionsdruck.
- **Rhythmen:** R15 Harfenwelle, R01 Prärie-Atem · **Texturprofil:** Elektronische Felder
- **Zeitlich kompatible Motive:** M01 Weite Quinte (5); M04 Hoffnungsantwort (7); M06 Veranda-Frage (3); M09 Fragende Sexte (0,1,4,5); M10 Warme Gegenstimme (5); M14 Sommerflug (2,3,6,7); M16 Kleinstadt-Pfiff (0,1,4,5); M17 Drachen im Wind (2,3) … (+3)
- **Morph-Nachbarn:** H18 Abendlicht am Fluss (1→3, 0 HT, Morph); H24 Großmutters Küche (1→1, 1 HT, Morph); H21 Stiller Teich (1→4, 1 HT, Morph); H22 Veranda am Abend (1→5, 1 HT, Morph)
- **Quelle:** QA2 (Lehman: Staunen), K4/K28 (lydisch) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H21 · Stiller Teich

- **Profil:** AMERICANA · **Ausdruck:** Stille, Spiegelung, intime Wärme · **Kernauswahl-Priorität:** 1
- **XY:** X 0,60 · Y 0,08 · σ 0,075
- **System / Modus:** diatonisch · Klavierharmonik, stufig fallender Bass
- **Pedal:** keins
- **Periode:** 8 Takte · `0:add9@4 7:M/11@4 9:m7@4 0:M/7@4 5:maj7@4 0:M/4@4 2:m7@4 7:9sus4@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 52 55 60 62 67  [E G C D G] |
| 4 | 4 | `7:M/11` | G/B | Dur-Dreiklang | 2,7,11 | B | 35 (B) ‖ 50 55 59 62 67  [D G B D G] |
| 8 | 4 | `9:m7` | Am7 | Moll mit kleiner Septime | 0,4,7,9 | A | 33 (A) ‖ 48 55 57 64 67  [C G A E G] |
| 12 | 4 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 48 55 60 64 67  [C G C E G] |
| 16 | 4 | `5:maj7` | Fmaj7 | Dur mit großer Septime | 0,4,5,9 | F | 29 (F) ‖ 48 53 60 64 69  [C F C E A] |
| 20 | 4 | `0:M/4` | C/E | Dur-Dreiklang | 0,4,7 | E | 40 (E) ‖ 48 55 60 64 67  [C G C E G] |
| 24 | 4 | `2:m7` | Dm7 | Moll mit kleiner Septime | 0,2,5,9 | D | 38 (D) ‖ 48 53 60 62 69  [C F C D A] |
| 28 | 4 | `7:9sus4` | G9sus4 | Quartvorhalt mit kleiner Septime und None (9sus4) | 0,2,5,7,9 | G | 31 (G) ‖ 45 53 60 62 67  [A F C D G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,0,-1,0,0; 2→3: -2,0,-2,+2,0; 3→4: 0,0,+3,0,0; 4→5: 0,-2,0,0,+2; 5→6: 0,+2,0,0,-2; 6→7: 0,-2,0,-2,+2; 7→8: -3,0,0,0,-2; 8→1: +7,+2,0,0,0
- **Begründung:** Der Bass fällt stufig C–B–A–G–F–E–D und springt zur Dominante im Quartvorhalt. Die Oberstimmen halten pro Wechsel zwei Töne. Typisch für nostalgische Klavierballaden; ruhiges Tempo.
- **Rhythmen:** R09 Klavier-Wiege, R10 Klavier-Ballade (synkopiert) · **Texturprofil:** Veranda-Klavier
- **Zeitlich kompatible Motive:** M01 Weite Quinte (0,7); M04 Hoffnungsantwort (1,7); M07 Veranda-Antwort (7); M09 Fragende Sexte (0,2,3,4,5); M12 Klischee-Gegenstimme (2,7); M14 Sommerflug (6,7); M15 Helles Kinderlied (7); M16 Kleinstadt-Pfiff (0,2,3,4,5) … (+11)
- **Morph-Nachbarn:** H19 Morgen am See (8→6, 0 HT, Morph); H18 Abendlicht am Fluss (3→1, 0 HT, Morph); H14 Stille Sehnsucht (1→1, 0 HT, Morph); H15 Brief von zuhause (3→6, 0 HT, Morph)
- **Bedrohter Zwilling** (5>#5, 9>b9): leicht = 0:add9→{C,D,E,A♭} · 7:M/11→{E♭,G,B} · 9:m7→{C,F,G,A} · 0:M/7→{C,E,G} · 5:maj7→{D♭,E,F,A} · 0:M/4→{C,E,A♭} · 2:m7→{C,D,F,B♭} · 7:9sus4→{C,E♭,F,G,A}
- **Quelle:** QA16 (Grusin, Klavierlage), eigene Analyse · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## A06 · Veranda

*Zentrum X 0,80 · Y 0,13 — Heimat, Geborgenheit, Familienwärme*

### H22 · Veranda am Abend

- **Profil:** AMERICANA (Harmonieklasse gemeinsam mit X-MAS) · **Ausdruck:** Heimat, Abendruhe, Familie · **Kernauswahl-Priorität:** 1
- **XY:** X 0,80 · Y 0,10 · σ 0,075
- **System / Modus:** modal · mixolydische ♭VII und IV über Tonika-Pedal
- **Pedal:** C (MIDI 36)
- **Periode:** 8 Takte · `0:add9@8 5:M/0@4 10:add9/0@4 5:add9/0@8 0:M@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 52 55 60 62  [E G C D] |
| 8 | 4 | `5:M/0` | F/C | Dur-Dreiklang | 0,5,9 | C | 36 (C) ‖ 53 57 60 65  [F A C F] |
| 12 | 4 | `10:add9/0` | B♭add9/C | Dur mit hinzugefügter None | 0,2,5,10 | C | 36 (C) ‖ 50 58 60 65  [D B♭ C F] |
| 16 | 8 | `5:add9/0` | Fadd9/C | Dur mit hinzugefügter None | 0,5,7,9 | C | 36 (C) ‖ 53 57 60 67  [F A C G] |
| 24 | 8 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 52 55 60 67  [E G C G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: +1,+2,0,+3; 2→3: -3,+1,0,0; 3→4: +3,-1,0,+2; 4→5: -1,-2,0,0; 5→1: 0,0,0,-5
- **Begründung:** Plagale Pendelbewegung I–IV–♭VII–IV–I über liegendem Grundton: die Kirchenschluss-Wendung wird zur Verandaruhe.
- **Rhythmen:** R13 Gitarren-Picking, R05 Pastoraler Bass · **Texturprofil:** Dezente Folk-Wärme
- **Zeitlich kompatible Motive:** M01 Weite Quinte (0,7); M04 Hoffnungsantwort (0); M06 Veranda-Frage (0); M09 Fragende Sexte (0,1,6,7); M16 Kleinstadt-Pfiff (0,1,6,7); M19 Lagerfeuer-Weise (1,4); M23 Heimkehr-Hymne (0,5,6,7); M24 Erfüllungsbogen (1) … (+4)
- **Morph-Nachbarn:** H23 Schaukelstuhl (1→8, 0 HT, Morph); H24 Großmutters Küche (2→5, 0 HT, Morph); H26 Barfuß im Gras (1→6, 0 HT, Morph); H25 Sommernachmittag (1→3, 0 HT, Morph)
- **Bedrohter Zwilling** (5>#5, 9>b9): leicht = 0:add9→{C,D,E,A♭} · 5:M/0→{C,F,A} · 10:add9/0→{C,D,F♯,B♭} · 5:add9/0→{C,F,F♯,A} · 0:M→{C,E,A♭}
- **Quelle:** K10/K11 (plagal, ♭VII), QA15 (Gitarre und Flöte) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H23 · Schaukelstuhl

- **Profil:** AMERICANA · **Ausdruck:** Großeltern, wiegende Ruhe · **Kernauswahl-Priorität:** 2
- **XY:** X 0,86 · Y 0,08 · σ 0,060
- **System / Modus:** diatonisch · I–V⁶–vi–IV im Dreier-Zyklus
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@4 7:M/11@4 9:m@4 5:M@4 0:M/7@4 7:sus4@2 7:M@2 0:add9@4 5:add9@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 4 | 4 | `7:M/11` | G/B | Dur-Dreiklang | 2,7,11 | B | 35 (B) ‖ 50 55 59 67  [D G B G] |
| 8 | 4 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | A | 33 (A) ‖ 52 57 60 69  [E A C A] |
| 12 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 29 (F) ‖ 53 57 60 69  [F A C A] |
| 16 | 4 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 52 55 60 67  [E G C G] |
| 20 | 2 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 67  [D G C G] |
| 22 | 2 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 50 55 59 67  [D G B G] |
| 24 | 4 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 50 52 60 67  [D E C G] |
| 28 | 4 | `5:add9` | Fadd9 | Dur mit hinzugefügter None | 0,5,7,9 | F | 41 (F) ‖ 48 53 57 67  [C F A G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,0,-1,0; 2→3: +2,+2,+1,+2; 3→4: +1,0,0,0; 4→5: -1,-2,0,-2; 5→6: -2,0,0,0; 6→7: 0,0,-1,0; 7→8: 0,-3,+1,0; 8→9: -2,+1,-3,0; 9→1: +4,+2,+3,0
- **Begründung:** Bewährte Folge mit fallendem Bass C–B–A; der Walzer läuft als eigener Dreier-Zyklus über dem 4/4-Takt.
- **Rhythmen:** R19 Veranda-Walzer (3/4-Zyklus), R09 Klavier-Wiege · **Texturprofil:** Veranda-Klavier
- **Zeitlich kompatible Motive:** M01 Weite Quinte (0,4,5); M04 Hoffnungsantwort (5,6); M05 Abendlied am Fluss (2); M06 Veranda-Frage (6); M09 Fragende Sexte (0,2,4,6); M10 Warme Gegenstimme (6); M16 Kleinstadt-Pfiff (0,2,4,6); M17 Drachen im Wind (2) … (+7)
- **Morph-Nachbarn:** H22 Veranda am Abend (8→1, 0 HT, Morph); H26 Barfuß im Gras (8→6, 0 HT, Morph); H25 Sommernachmittag (8→3, 0 HT, Morph); H27 Kinderspiel im Hof (1→1, 0 HT, Morph)
- **Quelle:** QA12 (Walzer als Kindheits-/Erinnerungsfigur), eigene Ableitung · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H24 · Großmutters Küche

- **Profil:** AMERICANA · **Ausdruck:** Familienwärme, Duft von früher · **Kernauswahl-Priorität:** 1
- **XY:** X 0,76 · Y 0,17 · σ 0,101
- **System / Modus:** diatonisch · Klischee-Linie aufwärts (5–♯5–6–♭7)
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@4 0:aug@4 0:M6@4 0:7@4 5:M@4 5:m@4 0:M/7@4 7:7@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 4 | 4 | `0:aug` | C+ | übermäßiger Dreiklang | 0,4,8 | C | 36 (C) ‖ 52 56 60 68  [E A♭ C A♭] |
| 8 | 4 | `0:M6` | C6 | Dur mit großer Sexte | 0,4,7,9 | C | 36 (C) ‖ 52 55 60 69  [E G C A] |
| 12 | 4 | `0:7` | C7 | Dominantseptakkord | 0,4,7,10 | C | 36 (C) ‖ 52 55 60 70  [E G C B♭] |
| 16 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 41 (F) ‖ 53 57 60 72  [F A C C] |
| 20 | 4 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | F | 41 (F) ‖ 53 56 60 72  [F A♭ C C] |
| 24 | 4 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 52 55 60 72  [E G C C] |
| 28 | 4 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 53 55 62 71  [F G D B] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+1,0,+1; 2→3: 0,-1,0,+1; 3→4: 0,0,0,+1; 4→5: +1,+2,0,+2; 5→6: 0,-1,0,0; 6→7: -1,-1,0,0; 7→8: +1,0,+2,-1; 8→1: -1,0,-2,-4
- **Begründung:** Eine Innenstimme steigt G–G♯–A–B♭, über F-Dur trübt sich A nach A♭: sentimentale, beinahe kitschige Wärme der Tin-Pan-Alley-Harmonik.
- **Rhythmen:** R09 Klavier-Wiege, R06 Dezimenbass · **Texturprofil:** Veranda-Klavier
- **Zeitlich kompatible Motive:** M01 Weite Quinte (6); M02 Prärie-Ruf (2); M04 Hoffnungsantwort (7); M09 Fragende Sexte (0,1,2,3,6); M11 Chromatischer Seufzer (1); M16 Kleinstadt-Pfiff (0,1,2,3,6); M17 Drachen im Wind (2); M19 Lagerfeuer-Weise (3) … (+8)
- **Morph-Nachbarn:** H22 Veranda am Abend (1→5, 0 HT, Morph); H41 Erinnerung an den Sommer (3→3, 0 HT, Morph); H45 Kleinstadt am Morgen (3→2, 0 HT, Morph); H23 Schaukelstuhl (1→1, 0 HT, Morph)
- **Bedrohter Zwilling** (6>b6, 9>b9): leicht = 0:M→{C,E,G} · 0:aug→{C,E,A♭} · 0:M6→{C,E,G,A♭} · 0:7→{C,E,G,B♭} · 5:M→{C,F,A} · 5:m→{C,F,A♭} · 0:M/7→{C,E,G} · 7:7→{D,F,G,B}
- **Quelle:** QA20 (Newman: Avalon, kleine Ensembles), K34 (Klischee) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## A07 · Sommernachmittag

*Zentrum X 0,93 · Y 0,05 — Kindheit, friedlicher Sommernachmittag*

### H25 · Sommernachmittag

- **Profil:** AMERICANA · **Ausdruck:** Kindheit, Sommer, Sorglosigkeit · **Kernauswahl-Priorität:** 1
- **XY:** X 0,93 · Y 0,04 · σ 0,060
- **System / Modus:** diatonisch · pentatonisch-pandiatonisch, 6/9 und add9
- **Pedal:** keins
- **Periode:** 8 Takte · `0:69@8 5:add9@8 0:add9/4@8 7:sus4@4 7:add9@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:69` | C6/9 | Dur mit Sexte und None (6/9) | 0,2,4,7,9 | C | 36 (C) ‖ 50 52 55 57 60  [D E G A C] |
| 8 | 8 | `5:add9` | Fadd9 | Dur mit hinzugefügter None | 0,5,7,9 | F | 41 (F) ‖ 48 53 55 57 60  [C F G A C] |
| 16 | 8 | `0:add9/4` | Cadd9/E | Dur mit hinzugefügter None | 0,2,4,7 | E | 40 (E) ‖ 48 52 55 60 62  [C E G C D] |
| 24 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 48 50 55 60 62  [C D G C D] |
| 28 | 4 | `7:add9` | Gadd9 | Dur mit hinzugefügter None | 2,7,9,11 | G | 31 (G) ‖ 45 50 55 59 62  [A D G B D] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,+1,0,0,0; 2→3: 0,-1,0,+3,+2; 3→4: 0,-2,0,0,0; 4→5: -3,0,0,-1,0; 5→1: +5,+2,0,-2,-2
- **Begründung:** Pentatonische Klänge ohne Leitton-Spannung; die Dominante bleibt im Quartvorhalt bzw. mit None weich.
- **Rhythmen:** R13 Gitarren-Picking, R15 Harfenwelle · **Texturprofil:** Dezente Folk-Wärme
- **Zeitlich kompatible Motive:** M01 Weite Quinte (0,3,4,5,6); M04 Hoffnungsantwort (0,1,4,5,7); M05 Abendlied am Fluss (1); M06 Veranda-Frage (0,1,4,5); M07 Veranda-Antwort (0,3,7); M08 Sehnsuchtsbogen (7); M09 Fragende Sexte (0,1,4,5); M10 Warme Gegenstimme (0,1) … (+13)
- **Morph-Nachbarn:** H26 Barfuß im Gras (2→2, 0 HT, Morph); H23 Schaukelstuhl (2→9, 0 HT, Morph); H27 Kinderspiel im Hof (4→7, 0 HT, Morph); H22 Veranda am Abend (2→4, 0 HT, Morph)
- **Bedrohter Zwilling** (6>b6, 9>b9): leicht = 0:69→{C,D,E,G,A♭} · 5:add9→{C,F,F♯,A} · 0:add9/4→{C,D♭,E,G} · 7:sus4→{C,D,G} · 7:add9→{D,G,A♭,B}
- **Quelle:** QA15 (The River: Gitarre und pastorale Flöte), eigene Analyse · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H26 · Barfuß im Gras

- **Profil:** AMERICANA · **Ausdruck:** Leichtigkeit, Sommerwiese · **Kernauswahl-Priorität:** 2
- **XY:** X 0,88 · Y 0,02 · σ 0,085
- **System / Modus:** modal · mixolydisch, ♭VII–IV–I
- **Pedal:** keins
- **Periode:** 8 Takte · `10:add9@4 5:add9@4 0:M@8 10:M@4 5:M/9@4 0:add9@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `10:add9` | B♭add9 | Dur mit hinzugefügter None | 0,2,5,10 | B♭ | 34 (B♭) ‖ 48 50 53 58  [C D F B♭] |
| 4 | 4 | `5:add9` | Fadd9 | Dur mit hinzugefügter None | 0,5,7,9 | F | 29 (F) ‖ 48 53 55 57  [C F G A] |
| 8 | 8 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 52 55 60  [C E G C] |
| 16 | 4 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | B♭ | 34 (B♭) ‖ 46 53 58 62  [B♭ F B♭ D] |
| 20 | 4 | `5:M/9` | F/A | Dur-Dreiklang | 0,5,9 | A | 33 (A) ‖ 48 53 57 60  [C F A C] |
| 24 | 8 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 48 52 55 62  [C E G D] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+3,+2,-1; 2→3: 0,-1,0,+3; 3→4: -2,+1,+3,+2; 4→5: +2,0,-1,-2; 5→6: 0,-1,-2,+2; 6→1: 0,-2,-2,-4
- **Begründung:** Die subtonale Kadenz ♭VII–IV–I in zwei Färbungen (mit None, dann mit Terzbass A): Folk-Wendung, sehr ruhig gesetzt.
- **Rhythmen:** R23 Folk-Schaukel, R13 Gitarren-Picking · **Texturprofil:** Dezente Folk-Wärme
- **Zeitlich kompatible Motive:** M01 Weite Quinte (6); M02 Prärie-Ruf (7); M04 Hoffnungsantwort (6); M06 Veranda-Frage (6); M09 Fragende Sexte (2,3,6,7); M15 Helles Kinderlied (5); M16 Kleinstadt-Pfiff (2,3,6,7); M21 Ferne Trompete (3,7) … (+6)
- **Morph-Nachbarn:** H25 Sommernachmittag (2→2, 0 HT, Morph); H23 Schaukelstuhl (2→9, 0 HT, Morph); H22 Veranda am Abend (1→3, 0 HT, Morph); H27 Kinderspiel im Hof (3→1, 0 HT, Morph)
- **Bedrohter Zwilling** (5>#5, 9>b9): leicht = 10:add9→{C,D,F♯,B♭} · 5:add9→{D♭,F,G,A} · 0:M→{C,E,A♭} · 10:M→{D,F♯,B♭} · 5:M/9→{D♭,F,A} · 0:add9→{C,D,E,A♭}
- **Quelle:** K11 (♭VII–IV–I), QA27 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H27 · Kinderspiel im Hof

- **Profil:** AMERICANA · **Ausdruck:** Kinderspiel, Unbeschwertheit · **Kernauswahl-Priorität:** 2
- **XY:** X 0,97 · Y 0,10 · σ 0,090
- **System / Modus:** diatonisch · Dur mit Nebendominante V/V
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@4 4:m@4 5:M@4 0:M/7@4 9:m7@4 2:7/6@4 7:sus4@4 7:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 4 | 4 | `4:m` | Em | Moll-Dreiklang | 4,7,11 | E | 40 (E) ‖ 52 55 59 67  [E G B G] |
| 8 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 41 (F) ‖ 53 57 60 65  [F A C F] |
| 12 | 4 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 52 55 60 67  [E G C G] |
| 16 | 4 | `9:m7` | Am7 | Moll mit kleiner Septime | 0,4,7,9 | A | 33 (A) ‖ 52 55 60 69  [E G C A] |
| 20 | 4 | `2:7/6` | D7/F♯ | Dominantseptakkord | 0,2,6,9 | F♯ | 30 (F♯) ‖ 50 54 60 69  [D F♯ C A] |
| 24 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 67  [D G C G] |
| 28 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 50 55 59 67  [D G B G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,-1,0; 2→3: +1,+2,+1,-2; 3→4: -1,-2,0,+2; 4→5: 0,0,0,+2; 5→6: -2,-1,0,0; 6→7: 0,+1,0,-2; 7→8: 0,0,-1,0; 8→1: +2,0,+1,0
- **Begründung:** Einfache Kadenzharmonik mit D7/F♯ als Wärmeschub; geeignet für verspielte Fragmente.
- **Rhythmen:** R24 Kinder-Pizzicato, R23 Folk-Schaukel · **Texturprofil:** Kleinstadt und Kinder
- **Zeitlich kompatible Motive:** M01 Weite Quinte (6); M04 Hoffnungsantwort (7); M07 Veranda-Antwort (4); M09 Fragende Sexte (0,3,4); M10 Warme Gegenstimme (3); M12 Klischee-Gegenstimme (4); M14 Sommerflug (5); M16 Kleinstadt-Pfiff (0,3,4) … (+7)
- **Morph-Nachbarn:** H25 Sommernachmittag (7→4, 0 HT, Morph); H23 Schaukelstuhl (1→1, 0 HT, Morph); H26 Barfuß im Gras (1→3, 0 HT, Morph); H22 Veranda am Abend (1→5, 0 HT, Morph)
- **Bedrohter Zwilling** (5>#5, 3>b3): leicht = 0:M→{C,E,A♭} · 4:m→{C,E,G} · 5:M→{D♭,F,A} · 0:M/7→{C,E,G} · 9:m7→{C,F,G,A} · 2:7/6→{C,D,F♯,B♭} · 7:sus4→{C,E♭,G} · 7:M→{E♭,G,B}
- **Quelle:** eigene Ableitung · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## A08 · Unheimliche Kleinstadt

*Zentrum X 0,08 · Y 0,40 — unterschwellige Bedrohung, Geheimnis*

### H28 · Leere Hauptstraße bei Nacht

- **Profil:** AMERICANA · **Ausdruck:** Unheimliche Stille, etwas stimmt nicht · **Kernauswahl-Priorität:** 1
- **XY:** X 0,06 · Y 0,36 · σ 0,108
- **System / Modus:** chromatisch-mediantisch · Moll mit hexatonischem Pol über Pedal
- **Pedal:** C (MIDI 36)
- **Periode:** 8 Takte · `0:m@8 4:M/0@8 0:aug@8 0:m6@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 8 | 8 | `4:M/0` | E/C | Dur-Dreiklang | 4,8,11 | C | 36 (C) ‖ 52 56 59 68  [E A♭ B A♭] |
| 16 | 8 | `0:aug` | C+ | übermäßiger Dreiklang | 0,4,8 | C | 36 (C) ‖ 52 56 60 68  [E A♭ C A♭] |
| 24 | 8 | `0:m6` | Cm6 | Moll mit großer Sexte | 0,3,7,9 | C | 36 (C) ‖ 51 55 60 69  [E♭ G C A] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: +1,+1,-1,+1; 2→3: 0,0,+1,0; 3→4: -1,-1,0,+1; 4→1: 0,0,0,-2
- **Begründung:** c-Moll und E-Dur sind hexatonische Pole: sie teilen keinen Ton, die Oberstimmen gleiten in Halbtönen (E♭→E, G→G♯). Über dem liegenden C wird E-Dur zum fremden Licht; C+ als Brücke, Cm6 als fahler Rückweg.
- **Rhythmen:** R35 Tiefer Herzschlag, R36 Uhr im Flur · **Texturprofil:** Unheimliche Kleinstadt
- **Zeitlich kompatible Motive:** M09 Fragende Sexte (4,5); M11 Chromatischer Seufzer (4,5); M16 Kleinstadt-Pfiff (4,5); M19 Lagerfeuer-Weise (6); M28 Schatten über der Hauptstraße (1)
- **Morph-Nachbarn:** H30 Geheimnis hinter der Scheune (1→3, 0 HT, Morph); H29 Uhr im Flur (1→1, 0 HT, Morph); H34 Schlaflose Nacht (1→1, 0 HT, Morph); H32 Innerer Konflikt (1→1, 0 HT, Morph)
- **Quelle:** QA2 (Lehman, pantriadische Chromatik), K27 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H29 · Uhr im Flur

- **Profil:** AMERICANA · **Ausdruck:** Ticken, Warten, Unbehagen · **Kernauswahl-Priorität:** 2
- **XY:** X 0,12 · Y 0,46 · σ 0,101
- **System / Modus:** chromatisch-dissonant · Moll mit vollvermindertem Septakkord und Tritonus
- **Pedal:** keins
- **Periode:** 8 Takte · `0:m@4 11:o7@4 0:m@4 8:7@4 7:sus4@4 7:7b9@4 0:m@4 6:o7@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 55 60 63 67  [C G C E♭ G] |
| 4 | 4 | `11:o7` | B°7 | vollverminderter Septakkord | 2,5,8,11 | B | 35 (B) ‖ 47 53 59 62 68  [B F B D A♭] |
| 8 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 55 60 63 67  [C G C E♭ G] |
| 12 | 4 | `8:7` | A♭7 | Dominantseptakkord | 0,3,6,8 | A♭ | 32 (A♭) ‖ 48 54 60 63 68  [C F♯ C E♭ A♭] |
| 16 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 48 55 60 62 67  [C G C D G] |
| 20 | 4 | `7:7b9` | G7(♭9) | Dominantseptakkord mit kleiner None | 2,5,7,8,11 | G | 31 (G) ‖ 47 55 62 65 68  [B G D F A♭] |
| 24 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 55 60 63 67  [C G C E♭ G] |
| 28 | 4 | `6:o7` | F♯°7 | vollverminderter Septakkord | 0,3,6,9 | F♯ | 30 (F♯) ‖ 48 54 60 63 69  [C F♯ C E♭ A] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -1,-2,-1,-1,+1; 2→3: +1,+2,+1,+1,-1; 3→4: 0,-1,0,0,+1; 4→5: 0,+1,0,-1,-1; 5→6: -1,0,+2,+3,+1; 6→7: +1,0,-2,-2,-1; 7→8: 0,-1,0,0,+2; 8→1: 0,+1,0,0,-2
- **Begründung:** B°7 und F♯°7 sind vollvermindert (verschiedene Tonmengen); A♭7 als Tritonus-Schatten der Dominante.
- **Rhythmen:** R36 Uhr im Flur, R35 Tiefer Herzschlag · **Texturprofil:** Unheimliche Kleinstadt
- **Zeitlich kompatible Motive:** M01 Weite Quinte (4); M03 Einsames Horn (2); M04 Hoffnungsantwort (5); M11 Chromatischer Seufzer (3); M19 Lagerfeuer-Weise (6); M21 Ferne Trompete (4); M25 Aufbruchsruf (5); M27 Verzerrtes Kinderlied (4,5) … (+4)
- **Morph-Nachbarn:** H31 Unheimliches Kinderlied (8→4, 1 HT, Morph); H28 Leere Hauptstraße bei Nacht (1→1, 0 HT, Morph); H57 Verfolgung (1→1, 0 HT, Morph); H55 Gefahr (6→8, 0 HT, Morph)
- **Quelle:** eigene Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H30 · Geheimnis hinter der Scheune

- **Profil:** AMERICANA · **Ausdruck:** Geheimnis, Neugier mit Schauer · **Kernauswahl-Priorität:** 2
- **XY:** X 0,04 · Y 0,30 · σ 0,134
- **System / Modus:** modal · phrygisch über Pedal
- **Pedal:** C (MIDI 36)
- **Periode:** 8 Takte · `0:madd9@8 1:maj7/0@8 0:m@8 8:M/0@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:madd9` | Cm(add9) | Moll mit hinzugefügter None | 0,2,3,7 | C | 36 (C) ‖ 48 51 55 62  [C E♭ G D] |
| 8 | 8 | `1:maj7/0` | D♭maj7/C | Dur mit großer Septime | 0,1,5,8 | C | 36 (C) ‖ 48 53 56 61  [C F A♭ D♭] |
| 16 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 51 55 60  [C E♭ G C] |
| 24 | 8 | `8:M/0` | A♭/C | Dur-Dreiklang | 0,3,8 | C | 36 (C) ‖ 48 51 56 60  [C E♭ A♭ C] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+2,+1,-1; 2→3: 0,-2,-1,-1; 3→4: 0,0,+1,0; 4→1: 0,0,-1,+2
- **Begründung:** D♭maj7 über C setzt die phrygische ♭II als Reibung gegen den Grundton; A♭ über C (Cm♭6) bleibt dunkel, aber nicht bedrohlich.
- **Rhythmen:** R35 Tiefer Herzschlag, R01 Prärie-Atem · **Texturprofil:** Unheimliche Kleinstadt
- **Zeitlich kompatible Motive:** M01 Weite Quinte (0); M03 Einsames Horn (5); M04 Hoffnungsantwort (0); M11 Chromatischer Seufzer (6,7); M13 Regentropfen (1); M29 Gewitter (6,7)
- **Morph-Nachbarn:** H28 Leere Hauptstraße bei Nacht (3→1, 0 HT, Morph); H34 Schlaflose Nacht (3→1, 0 HT, Morph); H29 Uhr im Flur (3→1, 0 HT, Morph); H08 Hügel der Ahnen (3→1, 0 HT, Morph)
- **Quelle:** eigene Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** B – Erweiterung

### H31 · Unheimliches Kinderlied

- **Profil:** AMERICANA · **Ausdruck:** verzerrte Unschuld, Kleinstadt-Spuk · **Kernauswahl-Priorität:** 2
- **XY:** X 0,14 · Y 0,48 · σ 0,108
- **System / Modus:** chromatisch-mediantisch · Dur-Kinderlied über Tritonus-Pedal
- **Pedal:** F♯ (MIDI 30)
- **Periode:** 8 Takte · `0:M/6@8 5:add9/6@8 0:M/6@8 2:7/6@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:M/6` | C/F♯ | Dur-Dreiklang | 0,4,7 | F♯ | 30 (F♯) ‖ 52 55 60 67  [E G C G] |
| 8 | 8 | `5:add9/6` | Fadd9/F♯ | Dur mit hinzugefügter None | 0,5,7,9 | F♯ | 30 (F♯) ‖ 53 55 60 69  [F G C A] |
| 16 | 8 | `0:M/6` | C/F♯ | Dur-Dreiklang | 0,4,7 | F♯ | 30 (F♯) ‖ 52 55 60 67  [E G C G] |
| 24 | 8 | `2:7/6` | D7/F♯ | Dominantseptakkord | 0,2,6,9 | F♯ | 30 (F♯) ‖ 50 54 60 69  [D F♯ C A] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: +1,0,0,+2; 2→3: -1,0,0,-2; 3→4: -2,-1,0,+2; 4→1: +2,+1,0,-2
- **Begründung:** Harmlose Dur-Klänge über F♯ im Bass: der Tritonus unter der Tonika verwandelt das Kinderlied in eine Drohung.
- **Rhythmen:** R36 Uhr im Flur, R24 Kinder-Pizzicato · **Texturprofil:** Unheimliche Kleinstadt
- **Zeitlich kompatible Motive:** M09 Fragende Sexte (0,1,4,5); M10 Warme Gegenstimme (1); M14 Sommerflug (6,7); M16 Kleinstadt-Pfiff (0,1,4,5); M18 Lydische Entdeckung (5); M19 Lagerfeuer-Weise (1,2,5); M23 Heimkehr-Hymne (0,3,4); M24 Erfüllungsbogen (1) … (+4)
- **Morph-Nachbarn:** H29 Uhr im Flur (4→8, 1 HT, Morph); H57 Verfolgung (1→1, 1 HT, Morph); H37 Flussabwärts (1→1, 0 HT, Morph); H28 Leere Hauptstraße bei Nacht (1→1, 1 HT, Morph)
- **Quelle:** eigene Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** B – Erweiterung

## A09 · Innerer Konflikt

*Zentrum X 0,25 · Y 0,30 — Unsicherheit, emotionale Belastung*

### H32 · Innerer Konflikt

- **Profil:** AMERICANA · **Ausdruck:** Zerrissenheit, Last · **Kernauswahl-Priorität:** 1
- **XY:** X 0,24 · Y 0,28 · σ 0,087
- **System / Modus:** diatonisch · Moll, Lamento-Bass mit dorischer IV
- **Pedal:** keins
- **Periode:** 8 Takte · `0:m@4 7:m/10@4 5:M/9@4 8:maj7@4 0:m/7@4 2:ø7@4 7:sus4@4 7:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 55 60 63 67  [G C E♭ G] |
| 4 | 4 | `7:m/10` | Gm/B♭ | Moll-Dreiklang | 2,7,10 | B♭ | 34 (B♭) ‖ 55 58 62 67  [G B♭ D G] |
| 8 | 4 | `5:M/9` | F/A | Dur-Dreiklang | 0,5,9 | A | 33 (A) ‖ 53 57 60 65  [F A C F] |
| 12 | 4 | `8:maj7` | A♭maj7 | Dur mit großer Septime | 0,3,7,8 | A♭ | 32 (A♭) ‖ 51 56 60 67  [E♭ A♭ C G] |
| 16 | 4 | `0:m/7` | Cm/G | Moll-Dreiklang | 0,3,7 | G | 31 (G) ‖ 51 55 60 67  [E♭ G C G] |
| 20 | 4 | `2:ø7` | Dø7 | halbverminderter Septakkord | 0,2,5,8 | D | 38 (D) ‖ 50 53 60 68  [D F C A♭] |
| 24 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 67  [D G C G] |
| 28 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 50 55 59 67  [D G B G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,-2,-1,0; 2→3: -2,-1,-2,-2; 3→4: -2,-1,0,+2; 4→5: 0,-1,0,0; 5→6: -1,-2,0,+1; 6→7: 0,+2,0,-1; 7→8: 0,0,-1,0; 8→1: +5,+5,+4,0
- **Begründung:** Bass C–B♭–A–A♭–G: dorische Dur-IV (F/A) und äolische ♭VI liegen nebeneinander; Dø7 (halbvermindert) leitet zur Dominante.
- **Rhythmen:** R08 Einzelne Klaviertöne, R06 Dezimenbass · **Texturprofil:** Bittersüße Erinnerung
- **Zeitlich kompatible Motive:** M01 Weite Quinte (0,6); M04 Hoffnungsantwort (7); M11 Chromatischer Seufzer (3,5); M27 Verzerrtes Kinderlied (1,6,7); M29 Gewitter (3,5); M30 Schicksalsmotiv (4); M31 Gefahr (2)
- **Morph-Nachbarn:** H34 Schlaflose Nacht (1→1, 0 HT, Morph); H33 Zweifel (3→3, 0 HT, Morph); H08 Hügel der Ahnen (1→1, 0 HT, Morph); H05 Einsame Landstraße (6→3, 0 HT, Morph)
- **Quelle:** Lamento-Topos, eigene Analyse · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H33 · Zweifel

- **Profil:** AMERICANA · **Ausdruck:** Unsicherheit, Schwanken · **Kernauswahl-Priorität:** 2
- **XY:** X 0,30 · Y 0,36 · σ 0,087
- **System / Modus:** hybrid · Dur/Moll-Ambivalenz (P-Wechsel)
- **Pedal:** keins
- **Periode:** 8 Takte · `0:add9@4 0:madd9@4 5:M@4 5:m@4 10:M@4 8:M@4 7:sus4@4 7:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 52 55 60 62  [E G C D] |
| 4 | 4 | `0:madd9` | Cm(add9) | Moll mit hinzugefügter None | 0,2,3,7 | C | 36 (C) ‖ 51 55 60 62  [E♭ G C D] |
| 8 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 41 (F) ‖ 53 57 60 65  [F A C F] |
| 12 | 4 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | F | 41 (F) ‖ 53 56 60 65  [F A♭ C F] |
| 16 | 4 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | B♭ | 34 (B♭) ‖ 53 58 62 65  [F B♭ D F] |
| 20 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 51 56 60 63  [E♭ A♭ C E♭] |
| 24 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 62  [D G C D] |
| 28 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 50 55 59 62  [D G B D] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -1,0,0,0; 2→3: +2,+2,0,+3; 3→4: 0,-1,0,0; 4→5: 0,+2,+2,0; 5→6: -2,-2,-2,-2; 6→7: -1,-1,0,-1; 7→8: 0,0,-1,0; 8→1: +2,0,+1,0
- **Begründung:** Jede Dur-Stufe kippt nach Moll (nur die Terz wechselt); ♭VII und ♭VI führen zur unaufgelösten Dominante.
- **Rhythmen:** R12 Weiche 3+3+2-Gruppen, R05 Pastoraler Bass · **Texturprofil:** Bittersüße Erinnerung
- **Zeitlich kompatible Motive:** M01 Weite Quinte (0,6); M04 Hoffnungsantwort (0,7); M06 Veranda-Frage (0); M09 Fragende Sexte (0); M11 Chromatischer Seufzer (5); M13 Regentropfen (4); M16 Kleinstadt-Pfiff (0); M19 Lagerfeuer-Weise (1) … (+4)
- **Morph-Nachbarn:** H32 Innerer Konflikt (3→3, 0 HT, Morph); H35 Auf der Landstraße (3→3, 0 HT, Morph); H37 Flussabwärts (3→6, 0 HT, Morph); H36 Am Zugfenster (1→1, 0 HT, Morph)
- **Quelle:** K23 (P-Transformation), eigene Ableitung · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H34 · Schlaflose Nacht

- **Profil:** AMERICANA · **Ausdruck:** Grübeln, Kreisen der Gedanken · **Kernauswahl-Priorität:** 2
- **XY:** X 0,18 · Y 0,24 · σ 0,085
- **System / Modus:** chromatisch-mediantisch · Moll-Dreiklänge im Großterzabstand
- **Pedal:** keins
- **Periode:** 8 Takte · `0:m@8 8:m@8 4:m@8 7:sus4@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 8 | 8 | `8:m` | A♭m | Moll-Dreiklang | 3,8,11 | A♭ | 32 (A♭) ‖ 51 56 59 68  [E♭ A♭ B A♭] |
| 16 | 8 | `4:m` | Em | Moll-Dreiklang | 4,7,11 | E | 40 (E) ‖ 52 55 59 67  [E G B G] |
| 24 | 8 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 67  [D G C G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+1,-1,+1; 2→3: +1,-1,0,-1; 3→4: -2,0,+1,0; 4→1: +1,0,0,0
- **Begründung:** c-, as- und e-Moll teilen jeweils einen Ton mit dem Nachbarn; die Kette kreist und findet über den Quartvorhalt zurück.
- **Rhythmen:** R11 Klavierteppich · **Texturprofil:** Elektronische Felder
- **Zeitlich kompatible Motive:** M01 Weite Quinte (6); M03 Einsames Horn (1); M04 Hoffnungsantwort (6,7); M27 Verzerrtes Kinderlied (4,5,6,7); M28 Schatten über der Hauptstraße (1)
- **Morph-Nachbarn:** H08 Hügel der Ahnen (1→1, 0 HT, Morph); H32 Innerer Konflikt (1→1, 0 HT, Morph); H05 Einsame Landstraße (1→4, 0 HT, Morph); H30 Geheimnis hinter der Scheune (1→3, 0 HT, Morph)
- **Quelle:** QA2 (Lehman), K27 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## A10 · Unterwegs

*Zentrum X 0,42 · Y 0,38 — Reise, Landstraße, Bewegung*

### H35 · Auf der Landstraße

- **Profil:** AMERICANA · **Ausdruck:** Reise, Bewegung, Fahrtwind · **Kernauswahl-Priorität:** 1
- **XY:** X 0,40 · Y 0,36 · σ 0,081
- **System / Modus:** modal · mixolydisch mit Quartvorhalten, bewegter Bass
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@4 10:M/2@4 5:M@4 0:M/4@4 10:add9@4 5:add9/9@4 7:sus4@4 7:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 55 60 64  [C G C E] |
| 4 | 4 | `10:M/2` | B♭/D | Dur-Dreiklang | 2,5,10 | D | 38 (D) ‖ 46 53 62 65  [B♭ F D F] |
| 8 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 41 (F) ‖ 45 53 60 65  [A F C F] |
| 12 | 4 | `0:M/4` | C/E | Dur-Dreiklang | 0,4,7 | E | 40 (E) ‖ 43 52 60 67  [G E C G] |
| 16 | 4 | `10:add9` | B♭add9 | Dur mit hinzugefügter None | 0,2,5,10 | B♭ | 34 (B♭) ‖ 46 50 60 65  [B♭ D C F] |
| 20 | 4 | `5:add9/9` | Fadd9/A | Dur mit hinzugefügter None | 0,5,7,9 | A | 33 (A) ‖ 45 53 60 67  [A F C G] |
| 24 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 43 50 60 67  [G D C G] |
| 28 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 43 50 59 67  [G D B G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,-2,+2,+1; 2→3: -1,0,-2,0; 3→4: -2,-1,0,+2; 4→5: +3,-2,0,-2; 5→6: -1,+3,0,+2; 6→7: -2,-3,0,0; 7→8: 0,0,-1,0; 8→1: +5,+5,+1,-3
- **Begründung:** Mixolydisches B♭ als Horizont, Bass C–D–F–E–B♭–A–G; die Bewegung kommt aus Bass und Rhythmus, nicht aus Spannungsakkorden.
- **Rhythmen:** R12 Weiche 3+3+2-Gruppen, R05 Pastoraler Bass · **Texturprofil:** Aufbruch und Abenteuer
- **Zeitlich kompatible Motive:** M01 Weite Quinte (5,6); M02 Prärie-Ruf (3); M04 Hoffnungsantwort (7); M07 Veranda-Antwort (5); M09 Fragende Sexte (0,3); M16 Kleinstadt-Pfiff (0,3); M21 Ferne Trompete (0,3); M24 Erfüllungsbogen (3) … (+4)
- **Morph-Nachbarn:** H33 Zweifel (2→5, 0 HT, Morph); H37 Flussabwärts (1→1, 0 HT, Morph); H38 Bittersüße Nostalgie (5→7, 0 HT, Morph); H32 Innerer Konflikt (3→3, 0 HT, Morph)
- **Quelle:** QA3 (Coplandeske Weite in Williams-Westernmusik), QA33 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H36 · Am Zugfenster

- **Profil:** AMERICANA · **Ausdruck:** vorbeiziehende Landschaft · **Kernauswahl-Priorität:** 2
- **XY:** X 0,46 · Y 0,44 · σ 0,101
- **System / Modus:** diatonisch · gleichbleibender Klang über wanderndem Bass
- **Pedal:** keins
- **Periode:** 8 Takte · `0:add9@4 0:add9/11@4 0:add9/9@4 0:add9/7@4 5:maj7@4 5:maj7/4@4 2:m7@4 7:9sus4@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 55 60 62 64 67  [G C D E G] |
| 4 | 4 | `0:add9/11` | Cadd9/B | Dur mit hinzugefügter None | 0,2,4,7 | B | 35 (B) ‖ 55 60 62 64 67  [G C D E G] |
| 8 | 4 | `0:add9/9` | Cadd9/A | Dur mit hinzugefügter None | 0,2,4,7 | A | 33 (A) ‖ 55 60 62 64 67  [G C D E G] |
| 12 | 4 | `0:add9/7` | Cadd9/G | Dur mit hinzugefügter None | 0,2,4,7 | G | 31 (G) ‖ 55 60 62 64 67  [G C D E G] |
| 16 | 4 | `5:maj7` | Fmaj7 | Dur mit großer Septime | 0,4,5,9 | F | 29 (F) ‖ 53 60 64 65 69  [F C E F A] |
| 20 | 4 | `5:maj7/4` | Fmaj7/E | Dur mit großer Septime | 0,4,5,9 | E | 40 (E) ‖ 53 60 64 65 69  [F C E F A] |
| 24 | 4 | `2:m7` | Dm7 | Moll mit kleiner Septime | 0,2,5,9 | D | 38 (D) ‖ 53 60 62 65 69  [F C D F A] |
| 28 | 4 | `7:9sus4` | G9sus4 | Quartvorhalt mit kleiner Septime und None (9sus4) | 0,2,5,7,9 | G | 31 (G) ‖ 53 60 62 67 69  [F C D G A] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,0,0,0; 2→3: 0,0,0,0,0; 3→4: 0,0,0,0,0; 4→5: -2,0,+2,+1,+2; 5→6: 0,0,0,0,0; 6→7: 0,0,-2,0,0; 7→8: 0,0,0,+2,0; 8→1: +2,0,0,-3,-2
- **Begründung:** Cadd9 bleibt über B, A und G liegen, Fmaj7 über F und E: der Bass erzählt, die Fläche bleibt.
- **Rhythmen:** R11 Klavierteppich, R16 Synthesizer-Puls · **Texturprofil:** Elektronische Felder
- **Zeitlich kompatible Motive:** M01 Weite Quinte (0,1,2,7); M04 Hoffnungsantwort (0,1,2,7); M05 Abendlied am Fluss (4,5); M06 Veranda-Frage (0,1,2); M07 Veranda-Antwort (7); M09 Fragende Sexte (0,1,2,3,4,5); M12 Klischee-Gegenstimme (7); M14 Sommerflug (6,7) … (+12)
- **Morph-Nachbarn:** H39 Album der Großeltern (8→8, 0 HT, Morph); H42 Würde (7→3, 0 HT, Morph); H40 Goldene Erinnerung (5→7, 0 HT, Morph); H33 Zweifel (1→1, 0 HT, Morph)
- **Quelle:** QA19 (Klavierbett unter statischen Themen), eigene Analyse · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H37 · Flussabwärts

- **Profil:** AMERICANA · **Ausdruck:** Fahrt ins Unbekannte, Staunen · **Kernauswahl-Priorität:** 2
- **XY:** X 0,36 · Y 0,46 · σ 0,087
- **System / Modus:** chromatisch-mediantisch · Dur-Medianten im Großterzabstand
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@4 3:M@4 0:M@4 9:M@4 2:m@4 5:M@4 7:sus4@4 7:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 4 | 4 | `3:M` | E♭ | Dur-Dreiklang | 3,7,10 | E♭ | 39 (E♭) ‖ 51 55 58 67  [E♭ G B♭ G] |
| 8 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 12 | 4 | `9:M` | A | Dur-Dreiklang | 1,4,9 | A | 33 (A) ‖ 52 57 61 69  [E A D♭ A] |
| 16 | 4 | `2:m` | Dm | Moll-Dreiklang | 2,5,9 | D | 38 (D) ‖ 53 57 62 69  [F A D A] |
| 20 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 41 (F) ‖ 53 57 60 69  [F A C A] |
| 24 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 67  [D G C G] |
| 28 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 50 55 59 67  [D G B G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -1,0,-2,0; 2→3: +1,0,+2,0; 3→4: 0,+2,+1,+2; 4→5: +1,0,+1,0; 5→6: 0,0,-2,0; 6→7: -3,-2,0,-2; 7→8: 0,0,-1,0; 8→1: +2,0,+1,0
- **Begründung:** C–E♭–C–A: Kleinterz-Medianten (je ein gemeinsamer Ton) erzeugen Staunen; A-Dur kippt über d-Moll diatonisch zurück.
- **Rhythmen:** R15 Harfenwelle, R28 Aufbruch-Achtel · **Texturprofil:** Aufbruch und Abenteuer
- **Zeitlich kompatible Motive:** M01 Weite Quinte (6); M04 Hoffnungsantwort (7); M05 Abendlied am Fluss (3); M09 Fragende Sexte (0,2); M14 Sommerflug (4); M16 Kleinstadt-Pfiff (0,2); M17 Drachen im Wind (3); M27 Verzerrtes Kinderlied (0,2,6,7) … (+1)
- **Morph-Nachbarn:** H35 Auf der Landstraße (1→1, 0 HT, Morph); H33 Zweifel (6→3, 0 HT, Morph); H36 Am Zugfenster (6→5, 1 HT, Morph); H32 Innerer Konflikt (6→3, 0 HT, Morph)
- **Quelle:** QA2 (Lehman: chromatische Medianten und Staunen) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

## A11 · Bittersüße Nostalgie

*Zentrum X 0,56 · Y 0,27 — Erinnerung, bittersüße Nostalgie*

### H38 · Bittersüße Nostalgie

- **Profil:** AMERICANA · **Ausdruck:** Nostalgie, Wehmut mit Lächeln · **Kernauswahl-Priorität:** 1
- **XY:** X 0,56 · Y 0,26 · σ 0,060
- **System / Modus:** diatonisch · Dur mit Moll-Plagal und ♭VI–♭VII
- **Pedal:** keins
- **Periode:** 8 Takte · `0:add9@4 4:m7@4 5:maj7@4 5:m6@4 0:M/7@4 8:maj7@4 10:add9@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 52 55 60 62  [E G C D] |
| 4 | 4 | `4:m7` | Em7 | Moll mit kleiner Septime | 2,4,7,11 | E | 40 (E) ‖ 52 55 59 62  [E G B D] |
| 8 | 4 | `5:maj7` | Fmaj7 | Dur mit großer Septime | 0,4,5,9 | F | 41 (F) ‖ 53 57 60 64  [F A C E] |
| 12 | 4 | `5:m6` | Fm6 | Moll mit großer Sexte | 0,2,5,8 | F | 41 (F) ‖ 53 56 60 62  [F A♭ C D] |
| 16 | 4 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 52 55 60 64  [E G C E] |
| 20 | 4 | `8:maj7` | A♭maj7 | Dur mit großer Septime | 0,3,7,8 | A♭ | 32 (A♭) ‖ 51 56 60 67  [E♭ A♭ C G] |
| 24 | 8 | `10:add9` | B♭add9 | Dur mit hinzugefügter None | 0,2,5,10 | B♭ | 34 (B♭) ‖ 50 58 60 65  [D B♭ C F] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,-1,0; 2→3: +1,+2,+1,+2; 3→4: 0,-1,0,-2; 4→5: -1,-1,0,+2; 5→6: -1,+1,0,+3; 6→7: -1,+2,0,-2; 7→1: +2,-3,0,-3
- **Begründung:** IVmaj7 trübt sich zu iv⁶ (A→A♭), nach I⁶₄ führen ♭VI und ♭VII direkt zur Tonika zurück (♭VII–I, bewusst kein Western-Halbschluss ♭VII–V) – das Lächeln unter Tränen.
- **Rhythmen:** R11 Klavierteppich, R06 Dezimenbass · **Texturprofil:** Bittersüße Erinnerung
- **Zeitlich kompatible Motive:** M02 Prärie-Ruf (5); M09 Fragende Sexte (0,2,4); M11 Chromatischer Seufzer (5); M16 Kleinstadt-Pfiff (0,2,4); M17 Drachen im Wind (2); M24 Erfüllungsbogen (1,2); M27 Verzerrtes Kinderlied (0,1,4); M29 Gewitter (3,5) … (+1)
- **Morph-Nachbarn:** H39 Album der Großeltern (2→5, 0 HT, Morph); H15 Brief von zuhause (3→7, 0 HT, Morph); H41 Erinnerung an den Sommer (5→1, 0 HT, Morph); H40 Goldene Erinnerung (3→7, 0 HT, Morph)
- **Bedrohter Zwilling** (5>#5, 9>b9): leicht = 0:add9→{C,D,E,A♭} · 4:m7→{C,D,E,G} · 5:maj7→{D♭,E,F,A} · 5:m6→{D♭,D,F,A♭} · 0:M/7→{C,E,G} · 8:maj7→{C,E,G,A♭} · 10:add9→{C,D,F♯,B♭}
- **Quelle:** K10 (Moll-Plagal), QA25 (Horner: Sepia-Melodramatik) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H39 · Album der Großeltern

- **Profil:** AMERICANA · **Ausdruck:** Erinnerung an frühere Generationen · **Kernauswahl-Priorität:** 2
- **XY:** X 0,52 · Y 0,32 · σ 0,095
- **System / Modus:** diatonisch · Quintfallsequenz mit Septakkorden
- **Pedal:** keins
- **Periode:** 8 Takte · `0:maj7@4 9:m7@4 2:m7@4 7:7@4 4:m7@4 9:7@4 2:m7@4 7:9sus4@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:maj7` | Cmaj7 | Dur mit großer Septime | 0,4,7,11 | C | 36 (C) ‖ 52 55 60 67 71  [E G C G B] |
| 4 | 4 | `9:m7` | Am7 | Moll mit kleiner Septime | 0,4,7,9 | A | 33 (A) ‖ 52 55 60 67 69  [E G C G A] |
| 8 | 4 | `2:m7` | Dm7 | Moll mit kleiner Septime | 0,2,5,9 | D | 38 (D) ‖ 50 57 60 65 69  [D A C F A] |
| 12 | 4 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 50 55 59 65 67  [D G B F G] |
| 16 | 4 | `4:m7` | Em7 | Moll mit kleiner Septime | 2,4,7,11 | E | 40 (E) ‖ 50 55 59 64 67  [D G B E G] |
| 20 | 4 | `9:7` | A7 | Dominantseptakkord | 1,4,7,9 | A | 33 (A) ‖ 49 55 57 64 67  [D♭ G A E G] |
| 24 | 4 | `2:m7` | Dm7 | Moll mit kleiner Septime | 0,2,5,9 | D | 38 (D) ‖ 48 53 57 62 69  [C F A D A] |
| 28 | 4 | `7:9sus4` | G9sus4 | Quartvorhalt mit kleiner Septime und None (9sus4) | 0,2,5,7,9 | G | 31 (G) ‖ 48 53 55 62 69  [C F G D A] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,0,0,-2; 2→3: -2,+2,0,-2,0; 3→4: 0,-2,-1,0,-2; 4→5: 0,0,0,-1,0; 5→6: -1,0,-2,0,0; 6→7: -1,-2,0,-2,+2; 7→8: 0,0,-2,0,0; 8→1: +4,+2,+5,+5,+2
- **Begründung:** Quintfall I–vi–ii–V und iii–VI⁷–ii–V: Song- und Jazzharmonik einer älteren Generation.
- **Rhythmen:** R19 Veranda-Walzer (3/4-Zyklus), R10 Klavier-Ballade (synkopiert) · **Texturprofil:** Veranda-Klavier
- **Zeitlich kompatible Motive:** M04 Hoffnungsantwort (7); M05 Abendlied am Fluss (1,5); M07 Veranda-Antwort (1); M09 Fragende Sexte (0,1); M10 Warme Gegenstimme (0); M12 Klischee-Gegenstimme (1,5,7); M14 Sommerflug (2,6,7); M16 Kleinstadt-Pfiff (0,1) … (+9)
- **Morph-Nachbarn:** H38 Bittersüße Nostalgie (5→2, 0 HT, Morph); H36 Am Zugfenster (8→8, 0 HT, Morph); H40 Goldene Erinnerung (1→1, 0 HT, Morph); H16 Nachdenkliche Erinnerung (8→4, 0 HT, Morph)
- **Quelle:** QA20 (Avalon), QA23 (The Natural: Jazz-Elemente der Zeit) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H40 · Goldene Erinnerung

- **Profil:** AMERICANA · **Ausdruck:** Nostalgie, die sich erhebt · **Kernauswahl-Priorität:** 2
- **XY:** X 0,62 · Y 0,36 · σ 0,091
- **System / Modus:** diatonisch · Hollywood-Kadenz: ii⁷ → iiø⁷ → V⁷(♭9) → I, dann IV–iv
- **Pedal:** keins
- **Periode:** 8 Takte · `0:maj7@4 9:m7@4 2:m7@4 2:ø7@4 7:7b9@4 0:69@4 5:maj7@4 5:m6@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:maj7` | Cmaj7 | Dur mit großer Septime | 0,4,7,11 | C | 36 (C) ‖ 48 55 59 64 67  [C G B E G] |
| 4 | 4 | `9:m7` | Am7 | Moll mit kleiner Septime | 0,4,7,9 | A | 33 (A) ‖ 48 55 57 64 67  [C G A E G] |
| 8 | 4 | `2:m7` | Dm7 | Moll mit kleiner Septime | 0,2,5,9 | D | 38 (D) ‖ 48 53 57 62 69  [C F A D A] |
| 12 | 4 | `2:ø7` | Dø7 | halbverminderter Septakkord | 0,2,5,8 | D | 38 (D) ‖ 48 53 56 62 68  [C F A♭ D A♭] |
| 16 | 4 | `7:7b9` | G7(♭9) | Dominantseptakkord mit kleiner None | 2,5,7,8,11 | G | 31 (G) ‖ 47 53 55 62 68  [B F G D A♭] |
| 20 | 4 | `0:69` | C6/9 | Dur mit Sexte und None (6/9) | 0,2,4,7,9 | C | 36 (C) ‖ 48 52 55 62 69  [C E G D A] |
| 24 | 4 | `5:maj7` | Fmaj7 | Dur mit großer Septime | 0,4,5,9 | F | 41 (F) ‖ 48 53 57 64 69  [C F A E A] |
| 28 | 4 | `5:m6` | Fm6 | Moll mit großer Sexte | 0,2,5,8 | F | 41 (F) ‖ 48 53 60 62 68  [C F C D A♭] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,-2,0,0; 2→3: 0,-2,0,-2,+2; 3→4: 0,0,-1,0,-1; 4→5: -1,0,-1,0,0; 5→6: +1,-1,0,0,+1; 6→7: 0,+1,+2,+2,0; 7→8: 0,0,+3,-2,-1; 8→1: 0,+2,-1,+2,-1
- **Begründung:** Gemischte Plagal- bzw. Hollywood-Kadenz: über D bleibt der Bass, A sinkt nach A♭ (ii⁷ → iiø⁷), die Dominante mit kleiner None löst in C6/9; danach IV → iv mit demselben Seufzer A → A♭. Verbreitete Folge, hier frei gesetzt.
- **Rhythmen:** R37 Choral in Halben, R09 Klavier-Wiege · **Texturprofil:** Bittersüße Erinnerung
- **Zeitlich kompatible Motive:** M04 Hoffnungsantwort (4); M05 Abendlied am Fluss (1,5); M07 Veranda-Antwort (1); M09 Fragende Sexte (0,1,5,6); M10 Warme Gegenstimme (0); M11 Chromatischer Seufzer (3); M12 Klischee-Gegenstimme (1); M14 Sommerflug (2,5) … (+12)
- **Morph-Nachbarn:** H39 Album der Großeltern (1→1, 0 HT, Morph); H38 Bittersüße Nostalgie (4→4, 0 HT, Morph); H42 Würde (3→3, 0 HT, Morph); H46 Zwei Freunde (3→6, 0 HT, Morph)
- **Quelle:** QA37 (Lehman 2013: gemischte Plagalkadenz, „harmonische Nostalgie“) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H41 · Erinnerung an den Sommer

- **Profil:** AMERICANA · **Ausdruck:** Erinnerung im Schwebezustand · **Kernauswahl-Priorität:** 2
- **XY:** X 0,62 · Y 0,22 · σ 0,105
- **System / Modus:** diatonisch · Dominantpedal, Oberstimmen fallen
- **Pedal:** G (MIDI 31)
- **Periode:** 8 Takte · `0:M/7@8 5:add9/7@8 9:m7/7@8 7:sus4@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 52 55 60 67  [E G C G] |
| 8 | 8 | `5:add9/7` | Fadd9/G | Dur mit hinzugefügter None | 0,5,7,9 | G | 31 (G) ‖ 53 55 60 69  [F G C A] |
| 16 | 8 | `9:m7/7` | Am7/G | Moll mit kleiner Septime | 0,4,7,9 | G | 31 (G) ‖ 52 55 60 69  [E G C A] |
| 24 | 8 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 67  [D G C G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: +1,0,0,+2; 2→3: -1,0,0,0; 3→4: -2,0,0,-2; 4→1: +2,0,0,0
- **Begründung:** Alles liegt über G: die Tonika erscheint als Quartsextklang, die Auflösung wird erinnert statt vollzogen.
- **Rhythmen:** R01 Prärie-Atem, R09 Klavier-Wiege · **Texturprofil:** Bittersüße Erinnerung
- **Zeitlich kompatible Motive:** M01 Weite Quinte (5,6); M04 Hoffnungsantwort (6,7); M07 Veranda-Antwort (5); M09 Fragende Sexte (0,1,4,5); M10 Warme Gegenstimme (1,4); M12 Klischee-Gegenstimme (4,5); M16 Kleinstadt-Pfiff (0,1,4,5); M17 Drachen im Wind (4,5) … (+6)
- **Morph-Nachbarn:** H15 Brief von zuhause (2→4, 0 HT, Morph); H38 Bittersüße Nostalgie (1→5, 0 HT, Morph); H40 Goldene Erinnerung (3→2, 0 HT, Morph); H39 Album der Großeltern (3→2, 0 HT, Morph)
- **Quelle:** eigene Ableitung · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## A12 · Würde

*Zentrum X 0,62 · Y 0,50 — persönliche Entwicklung, Würde*

### H42 · Würde

- **Profil:** AMERICANA · **Ausdruck:** Würde, menschliche Größe · **Kernauswahl-Priorität:** 1
- **XY:** X 0,60 · Y 0,48 · σ 0,091
- **System / Modus:** diatonisch · Choral mit Vorhalt, hymnische Stimmführung
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@4 5:M/9@4 2:m7@4 7:sus4@2 7:M@2 9:m@4 4:m/7@4 5:add9@4 7:sus4@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 55 60 64  [C G C E] |
| 4 | 4 | `5:M/9` | F/A | Dur-Dreiklang | 0,5,9 | A | 33 (A) ‖ 48 57 60 65  [C A C F] |
| 8 | 4 | `2:m7` | Dm7 | Moll mit kleiner Septime | 0,2,5,9 | D | 38 (D) ‖ 48 57 62 65  [C A D F] |
| 12 | 2 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 48 55 62 67  [C G D G] |
| 14 | 2 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 47 55 62 67  [B G D G] |
| 16 | 4 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | A | 33 (A) ‖ 48 57 64 69  [C A E A] |
| 20 | 4 | `4:m/7` | Em/G | Moll-Dreiklang | 4,7,11 | G | 31 (G) ‖ 47 55 64 71  [B G E B] |
| 24 | 4 | `5:add9` | Fadd9 | Dur mit hinzugefügter None | 0,5,7,9 | F | 29 (F) ‖ 48 55 65 69  [C G F A] |
| 28 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 48 55 62 67  [C G D G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+2,0,+1; 2→3: 0,0,+2,0; 3→4: 0,-2,0,+2; 4→5: -1,0,0,0; 5→6: +1,+2,+2,+2; 6→7: -1,-2,0,+2; 7→8: +1,0,+1,-2; 8→9: 0,0,-3,-2; 9→1: 0,0,-2,-3
- **Begründung:** Vierstimmiger Choral mit gemeinsamen Tönen und Vorhalten; die Periode endet im Quartvorhalt, damit die Würde offen bleibt.
- **Rhythmen:** R37 Choral in Halben, R38 Choral in Vierteln · **Texturprofil:** Hymnus und Erfüllung
- **Zeitlich kompatible Motive:** M01 Weite Quinte (6); M04 Hoffnungsantwort (7); M07 Veranda-Antwort (6); M09 Fragende Sexte (0,4); M10 Warme Gegenstimme (5); M14 Sommerflug (2); M16 Kleinstadt-Pfiff (0,4); M17 Drachen im Wind (4) … (+7)
- **Morph-Nachbarn:** H44 Stolz (1→1, 0 HT, Morph); H40 Goldene Erinnerung (3→3, 0 HT, Morph); H43 Der Veteran (1→1, 0 HT, Morph); H36 Am Zugfenster (3→7, 0 HT, Morph)
- **Quelle:** QA4 (Power: Hymnodik bei Williams), QA35 (würdige Hymnen-/Choralidiome) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H43 · Der Veteran

- **Profil:** AMERICANA · **Ausdruck:** Erinnerung an Opfer und Pflicht · **Kernauswahl-Priorität:** 2
- **XY:** X 0,66 · Y 0,56 · σ 0,075
- **System / Modus:** diatonisch · Dur-Choral mit Moll-Plagal, Solo-Trompete
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@4 4:m/11@4 9:m@4 5:M@4 5:m@4 0:M/7@4 7:sus4@4 7:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 4 | 4 | `4:m/11` | Em/B | Moll-Dreiklang | 4,7,11 | B | 35 (B) ‖ 52 55 59 67  [E G B G] |
| 8 | 4 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | A | 33 (A) ‖ 52 57 60 69  [E A C A] |
| 12 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 29 (F) ‖ 53 57 60 69  [F A C A] |
| 16 | 4 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | F | 29 (F) ‖ 53 56 60 68  [F A♭ C A♭] |
| 20 | 4 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 52 55 60 67  [E G C G] |
| 24 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 67  [D G C G] |
| 28 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 50 55 59 67  [D G B G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,-1,0; 2→3: 0,+2,+1,+2; 3→4: +1,0,0,0; 4→5: 0,-1,0,-1; 5→6: -1,-1,0,-1; 6→7: -2,0,0,0; 7→8: 0,0,-1,0; 8→1: +2,0,+1,0
- **Begründung:** Fallender Bass C–B–A–F, dann iv als Schatten. Die elegische Solo-Trompete ist ein belegtes Americana-Idiom.
- **Rhythmen:** R37 Choral in Halben, R03 Fernruf · **Texturprofil:** Hymnus und Erfüllung
- **Zeitlich kompatible Motive:** M01 Weite Quinte (5,6); M04 Hoffnungsantwort (7); M05 Abendlied am Fluss (2); M09 Fragende Sexte (0,2,5); M16 Kleinstadt-Pfiff (0,2,5); M17 Drachen im Wind (2); M24 Erfüllungsbogen (2); M27 Verzerrtes Kinderlied (0,1,5,6,7) … (+2)
- **Morph-Nachbarn:** H65 Versöhnung (1→2, 0 HT, Morph); H44 Stolz (1→1, 0 HT, Morph); H42 Würde (1→1, 0 HT, Morph); H66 Licht im Fenster (1→6, 0 HT, Morph)
- **Quelle:** QA35 (elegische Solotrompete), QA3 (Power: Trompetenthemen, z. B. Born on the Fourth of July) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H44 · Stolz

- **Profil:** AMERICANA · **Ausdruck:** Stolz, Aufrichtung · **Kernauswahl-Priorität:** 2
- **XY:** X 0,56 · Y 0,56 · σ 0,096
- **System / Modus:** hybrid · lydische II und Dur-Mediante
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@4 2:M@4 0:M@4 8:M@4 5:M@4 3:M@4 7:sus4@4 7:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 4 | 4 | `2:M` | D | Dur-Dreiklang | 2,6,9 | D | 38 (D) ‖ 50 54 62 69  [D F♯ D A] |
| 8 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 55 64 67  [C G E G] |
| 12 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 48 56 63 68  [C A♭ E♭ A♭] |
| 16 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 29 (F) ‖ 48 53 65 69  [C F F A] |
| 20 | 4 | `3:M` | E♭ | Dur-Dreiklang | 3,7,10 | E♭ | 39 (E♭) ‖ 46 55 63 70  [B♭ G E♭ B♭] |
| 24 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 48 55 62 72  [C G D C] |
| 28 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 50 55 62 71  [D G D B] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,-1,+2,+2; 2→3: -2,+1,+2,-2; 3→4: 0,+1,-1,+1; 4→5: 0,-3,+2,+1; 5→6: -2,+2,-2,+1; 6→7: +2,0,-1,+2; 7→8: +2,0,0,-1; 8→1: +2,0,-2,-4
- **Begründung:** D-Dur (lydische II) und A♭-, E♭-Dur (Medianten) erweitern die Kadenz zum leuchtenden Bogen.
- **Rhythmen:** R38 Choral in Vierteln, R28 Aufbruch-Achtel · **Texturprofil:** Hymnus und Erfüllung
- **Zeitlich kompatible Motive:** M01 Weite Quinte (6); M04 Hoffnungsantwort (7); M09 Fragende Sexte (0,2); M11 Chromatischer Seufzer (3); M14 Sommerflug (1); M16 Kleinstadt-Pfiff (0,2); M18 Lydische Entdeckung (0); M27 Verzerrtes Kinderlied (0,2,6,7) … (+2)
- **Morph-Nachbarn:** H42 Würde (1→1, 0 HT, Morph); H43 Der Veteran (1→1, 0 HT, Morph); H65 Versöhnung (1→2, 0 HT, Morph); H60 Entschlossenheit (1→1, 0 HT, Morph)
- **Quelle:** QA2 (Lehman), K4 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## A13 · Kleinstadt

*Zentrum X 0,78 · Y 0,33 — Kleinstadt, Freundschaft, Begegnung*

### H45 · Kleinstadt am Morgen

- **Profil:** AMERICANA · **Ausdruck:** Kleinstadt, Hauptstraße, Begegnung · **Kernauswahl-Priorität:** 1
- **XY:** X 0,78 · Y 0,32 · σ 0,075
- **System / Modus:** diatonisch · Dur mit Nebendominanten
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@4 9:m7@4 2:m7@4 7:7@4 0:M/4@4 5:M@4 2:7/6@4 7:sus4@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 4 | 4 | `9:m7` | Am7 | Moll mit kleiner Septime | 0,4,7,9 | A | 33 (A) ‖ 52 55 60 69  [E G C A] |
| 8 | 4 | `2:m7` | Dm7 | Moll mit kleiner Septime | 0,2,5,9 | D | 38 (D) ‖ 50 53 60 69  [D F C A] |
| 12 | 4 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 50 53 59 67  [D F B G] |
| 16 | 4 | `0:M/4` | C/E | Dur-Dreiklang | 0,4,7 | E | 40 (E) ‖ 48 52 60 67  [C E C G] |
| 20 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 41 (F) ‖ 48 53 60 69  [C F C A] |
| 24 | 4 | `2:7/6` | D7/F♯ | Dominantseptakkord | 0,2,6,9 | F♯ | 42 (F♯) ‖ 48 54 62 69  [C F♯ D A] |
| 28 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 48 55 62 67  [C G D G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,0,+2; 2→3: -2,-2,0,0; 3→4: 0,0,-1,-2; 4→5: -2,-1,+1,0; 5→6: 0,+1,0,+2; 6→7: 0,+1,+2,0; 7→8: 0,+1,0,-2; 8→1: +4,0,-2,0
- **Begründung:** Kadenzharmonik mit Terzbass und D7/F♯: freundlich, beweglich, nie triumphal.
- **Rhythmen:** R26 Kleinstadt-Schritt, R25 Holzbläser-Staccato · **Texturprofil:** Kleinstadt und Kinder
- **Zeitlich kompatible Motive:** M04 Hoffnungsantwort (3,7); M05 Abendlied am Fluss (1); M07 Veranda-Antwort (1); M09 Fragende Sexte (0,1,4); M10 Warme Gegenstimme (0); M12 Klischee-Gegenstimme (1); M14 Sommerflug (2,6); M16 Kleinstadt-Pfiff (0,1,4) … (+8)
- **Morph-Nachbarn:** H46 Zwei Freunde (3→6, 0 HT, Morph); H47 Kleinstadtkirche (1→1, 0 HT, Morph); H48 Schulweg (1→1, 0 HT, Morph); H24 Großmutters Küche (2→3, 0 HT, Morph)
- **Bedrohter Zwilling** (5>#5, 3>b3): leicht = 0:M→{C,E,A♭} · 9:m7→{C,F,G,A} · 2:m7→{C,D,F,B♭} · 7:7→{E♭,F,G,B} · 0:M/4→{C,E,A♭} · 5:M→{D♭,F,A} · 2:7/6→{C,D,F♯,B♭} · 7:sus4→{C,E♭,G}
- **Quelle:** QA20/QA21 (Newman, Broughton: kleine Ensembles, Wärme), eigene Ableitung · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H46 · Zwei Freunde

- **Profil:** AMERICANA · **Ausdruck:** Freundschaft, Zusammenhalt · **Kernauswahl-Priorität:** 2
- **XY:** X 0,74 · Y 0,40 · σ 0,095
- **System / Modus:** diatonisch · Plagales Pendel und Terzbass
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@4 5:M/0@4 0:M@4 4:m@4 5:M@4 2:m7@4 0:M/7@4 7:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 55 60 64  [C G C E] |
| 4 | 4 | `5:M/0` | F/C | Dur-Dreiklang | 0,5,9 | C | 36 (C) ‖ 48 57 60 65  [C A C F] |
| 8 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 55 60 64  [C G C E] |
| 12 | 4 | `4:m` | Em | Moll-Dreiklang | 4,7,11 | E | 40 (E) ‖ 47 55 59 64  [B G B E] |
| 16 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 41 (F) ‖ 48 57 60 65  [C A C F] |
| 20 | 4 | `2:m7` | Dm7 | Moll mit kleiner Septime | 0,2,5,9 | D | 38 (D) ‖ 48 57 62 65  [C A D F] |
| 24 | 4 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 48 55 60 64  [C G C E] |
| 28 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 50 55 59 62  [D G B D] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+2,0,+1; 2→3: 0,-2,0,-1; 3→4: -1,0,-1,0; 4→5: +1,+2,+1,+1; 5→6: 0,0,+2,0; 6→7: 0,-2,-2,-1; 7→8: +2,0,-1,-2; 8→1: -2,0,+1,+2
- **Begründung:** I–IV⁶₄–I als Pendel, dann iii und IV: einfache, warme Harmonik für Freundschaftsszenen.
- **Rhythmen:** R23 Folk-Schaukel, R14 Sanfter Gitarrenanschlag · **Texturprofil:** Dezente Folk-Wärme
- **Zeitlich kompatible Motive:** M01 Weite Quinte (6); M04 Hoffnungsantwort (7); M09 Fragende Sexte (0,2,6); M14 Sommerflug (5); M16 Kleinstadt-Pfiff (0,2,6); M19 Lagerfeuer-Weise (0); M24 Erfüllungsbogen (0,3); M27 Verzerrtes Kinderlied (0,2,3,6,7) … (+1)
- **Morph-Nachbarn:** H45 Kleinstadt am Morgen (6→3, 0 HT, Morph); H40 Goldene Erinnerung (6→3, 0 HT, Morph); H48 Schulweg (1→1, 0 HT, Morph); H42 Würde (6→3, 0 HT, Morph)
- **Bedrohter Zwilling** (5>#5, 9>b9): leicht = 0:M→{C,E,A♭} · 5:M/0→{C,F,A} · 0:M→{C,E,A♭} · 4:m→{C,E,G} · 5:M→{D♭,F,A} · 2:m7→{C,D,F,B♭} · 0:M/7→{C,E,G} · 7:M→{E♭,G,B}
- **Quelle:** eigene Ableitung · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H47 · Kleinstadtkirche

- **Profil:** AMERICANA (Harmonieklasse gemeinsam mit X-MAS) · **Ausdruck:** Gemeinde, Sonntag · **Kernauswahl-Priorität:** 2
- **XY:** X 0,84 · Y 0,28 · σ 0,102
- **System / Modus:** diatonisch · Dur-Choral mit leeren Quinten (Sacred-Harp-Satz)
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@4 5:M@4 0:5@4 7:M@4 9:m@4 5:M@4 7:5@4 0:5@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 55 60 64  [C G C E] |
| 4 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 41 (F) ‖ 48 57 60 65  [C A C F] |
| 8 | 4 | `0:5` | C5 | terzloser Quintklang | 0,7 | C | 36 (C) ‖ 48 55 60 67  [C G C G] |
| 12 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 47 55 62 67  [B G D G] |
| 16 | 4 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | A | 33 (A) ‖ 48 57 64 69  [C A E A] |
| 20 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 29 (F) ‖ 48 57 65 69  [C A F A] |
| 24 | 4 | `7:5` | G5 | terzloser Quintklang | 2,7 | G | 31 (G) ‖ 50 55 62 67  [D G D G] |
| 28 | 4 | `0:5` | C5 | terzloser Quintklang | 0,7 | C | 36 (C) ‖ 48 55 60 67  [C G C G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+2,0,+1; 2→3: 0,-2,0,+2; 3→4: -1,0,+2,0; 4→5: +1,+2,+2,+2; 5→6: 0,0,+1,0; 6→7: +2,-2,-3,-2; 7→8: -2,0,-2,0; 8→1: 0,0,0,-3
- **Begründung:** Dur-Choral mit terzlosen Zwischen- und Schlussklängen; Quinten statt Terzen geben den archaischen Gemeindeklang.
- **Rhythmen:** R38 Choral in Vierteln · **Texturprofil:** Hymnus und Erfüllung
- **Zeitlich kompatible Motive:** M01 Weite Quinte (2); M04 Hoffnungsantwort (6); M05 Abendlied am Fluss (4); M09 Fragende Sexte (0,4); M16 Kleinstadt-Pfiff (0,4); M17 Drachen im Wind (4); M19 Lagerfeuer-Weise (0); M23 Heimkehr-Hymne (7) … (+3)
- **Morph-Nachbarn:** H45 Kleinstadt am Morgen (1→1, 0 HT, Morph); H48 Schulweg (1→1, 0 HT, Morph); H24 Großmutters Küche (1→1, 0 HT, Morph); H51 Drachensteigen (2→6, 0 HT, Morph)
- **Quelle:** QA7/QA8 (Sacred Harp) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H48 · Schulweg

- **Profil:** AMERICANA · **Ausdruck:** Lebensfreude, Alltag · **Kernauswahl-Priorität:** 2
- **XY:** X 0,86 · Y 0,38 · σ 0,076
- **System / Modus:** diatonisch · Folk-Zweierschritt
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@4 5:M@4 7:M@4 9:m@4 5:M@4 0:M/4@4 2:m@4 7:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 4 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 41 (F) ‖ 53 57 60 65  [F A C F] |
| 8 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 50 55 59 67  [D G B G] |
| 12 | 4 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | A | 33 (A) ‖ 52 57 60 69  [E A C A] |
| 16 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 29 (F) ‖ 53 57 60 69  [F A C A] |
| 20 | 4 | `0:M/4` | C/E | Dur-Dreiklang | 0,4,7 | E | 40 (E) ‖ 52 55 60 67  [E G C G] |
| 24 | 4 | `2:m` | Dm | Moll-Dreiklang | 2,5,9 | D | 38 (D) ‖ 53 57 62 69  [F A D A] |
| 28 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 55 59 62 67  [G B D G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: +1,+2,0,-2; 2→3: -3,-2,-1,+2; 3→4: +2,+2,+1,+2; 4→5: +1,0,0,0; 5→6: -1,-2,0,-2; 6→7: +1,+2,+2,+2; 7→8: +2,+2,0,-2; 8→1: -3,-4,-2,0
- **Begründung:** Grundkadenzen im Zweierschritt; Terzbass und ii für Leichtigkeit.
- **Rhythmen:** R23 Folk-Schaukel, R24 Kinder-Pizzicato · **Texturprofil:** Kleinstadt und Kinder
- **Zeitlich kompatible Motive:** M04 Hoffnungsantwort (7); M05 Abendlied am Fluss (3); M09 Fragende Sexte (0,3,5); M14 Sommerflug (6); M16 Kleinstadt-Pfiff (0,3,5); M17 Drachen im Wind (3); M19 Lagerfeuer-Weise (0); M21 Ferne Trompete (5) … (+3)
- **Morph-Nachbarn:** H49 Entdeckungsfreude (3→6, 0 HT, Morph); H45 Kleinstadt am Morgen (1→1, 0 HT, Morph); H47 Kleinstadtkirche (1→1, 0 HT, Morph); H51 Drachensteigen (2→6, 0 HT, Morph)
- **Bedrohter Zwilling** (5>#5, 3>b3): leicht = 0:M→{C,E,A♭} · 5:M→{D♭,F,A} · 7:M→{E♭,G,B} · 9:m→{C,F,A} · 5:M→{D♭,F,A} · 0:M/4→{C,E,A♭} · 2:m→{D,F,B♭} · 7:M→{E♭,G,B}
- **Quelle:** eigene Ableitung · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## A14 · Entdeckungsfreude

*Zentrum X 0,92 · Y 0,45 — kindliche Entdeckung, Lebensfreude*

### H49 · Entdeckungsfreude

- **Profil:** AMERICANA · **Ausdruck:** Staunen, Entdeckung, Neugier · **Kernauswahl-Priorität:** 1
- **XY:** X 0,92 · Y 0,44 · σ 0,071
- **System / Modus:** modal · lydische II über Pedal, dann Kadenz
- **Pedal:** keins
- **Periode:** 8 Takte · `0:add9@4 2:M/0@4 0:maj7@4 2:M/0@4 9:m7@4 7:M@4 5:add9@4 7:sus4@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 52 55 60 62  [E G C D] |
| 4 | 4 | `2:M/0` | D/C | Dur-Dreiklang | 2,6,9 | C | 36 (C) ‖ 50 54 57 62  [D F♯ A D] |
| 8 | 4 | `0:maj7` | Cmaj7 | Dur mit großer Septime | 0,4,7,11 | C | 36 (C) ‖ 48 55 59 64  [C G B E] |
| 12 | 4 | `2:M/0` | D/C | Dur-Dreiklang | 2,6,9 | C | 36 (C) ‖ 50 54 57 62  [D F♯ A D] |
| 16 | 4 | `9:m7` | Am7 | Moll mit kleiner Septime | 0,4,7,9 | A | 33 (A) ‖ 48 55 57 64  [C G A E] |
| 20 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 50 55 59 62  [D G B D] |
| 24 | 4 | `5:add9` | Fadd9 | Dur mit hinzugefügter None | 0,5,7,9 | F | 29 (F) ‖ 48 55 57 65  [C G A F] |
| 28 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 48 55 60 62  [C G C D] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,-1,-3,0; 2→3: -2,+1,+2,+2; 3→4: +2,-1,-2,-2; 4→5: -2,+1,0,+2; 5→6: +2,0,+2,-2; 6→7: -2,0,-2,+3; 7→8: 0,0,+3,-3; 8→1: +4,0,0,0
- **Begründung:** D-Dur über C bringt das lydische F♯ (Staunen, Flug); danach erdet die Kadenz.
- **Rhythmen:** R15 Harfenwelle, R25 Holzbläser-Staccato · **Texturprofil:** Kleinstadt und Kinder
- **Zeitlich kompatible Motive:** M01 Weite Quinte (4,6,7); M04 Hoffnungsantwort (5,7); M07 Veranda-Antwort (6); M08 Sehnsuchtsbogen (5); M09 Fragende Sexte (0,2,4); M12 Klischee-Gegenstimme (4); M14 Sommerflug (1,3); M16 Kleinstadt-Pfiff (0,2,4) … (+6)
- **Morph-Nachbarn:** H51 Drachensteigen (5→3, 0 HT, Morph); H48 Schulweg (6→3, 0 HT, Morph); H67 Staunende Ankunft (1→1, 0 HT, Morph); H45 Kleinstadt am Morgen (5→2, 0 HT, Morph)
- **Bedrohter Zwilling** (5>#5, 9>b9): leicht = 0:add9→{C,D,E,A♭} · 2:M/0→{D,F♯,B♭} · 0:maj7→{C,E,A♭,B} · 2:M/0→{D,F♯,B♭} · 9:m7→{C,F,G,A} · 7:M→{E♭,G,B} · 5:add9→{D♭,F,G,A} · 7:sus4→{C,E♭,G}
- **Quelle:** QA2 (Lehman), QA31 (Goldsmith: Explorers, Kinderfantasie) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H50 · Baumhaus

- **Profil:** AMERICANA · **Ausdruck:** Kinderbande, Abenteuerlust · **Kernauswahl-Priorität:** 2
- **XY:** X 0,88 · Y 0,52 · σ 0,106
- **System / Modus:** diatonisch · verspielt, chromatischer Bass aufwärts
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@4 1:o7@4 2:m7@4 7:7@4 0:M/4@4 5:M@4 6:o7@4 7:7@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 55 60 64  [C G C E] |
| 4 | 4 | `1:o7` | C♯°7 | vollverminderter Septakkord | 1,4,7,10 | D♭ | 37 (D♭) ‖ 46 55 61 64  [B♭ G D♭ E] |
| 8 | 4 | `2:m7` | Dm7 | Moll mit kleiner Septime | 0,2,5,9 | D | 38 (D) ‖ 48 57 62 65  [C A D F] |
| 12 | 4 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 47 55 62 65  [B G D F] |
| 16 | 4 | `0:M/4` | C/E | Dur-Dreiklang | 0,4,7 | E | 40 (E) ‖ 48 55 60 64  [C G C E] |
| 20 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 41 (F) ‖ 48 57 60 65  [C A C F] |
| 24 | 4 | `6:o7` | F♯°7 | vollverminderter Septakkord | 0,3,6,9 | F♯ | 42 (F♯) ‖ 48 57 63 66  [C A E♭ F♯] |
| 28 | 4 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 47 55 62 65  [B G D F] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,0,+1,0; 2→3: +2,+2,+1,+1; 3→4: -1,-2,0,0; 4→5: +1,0,-2,-1; 5→6: 0,+2,0,+1; 6→7: 0,0,+3,+1; 7→8: -1,-2,-1,-1; 8→1: +1,0,-2,-1
- **Begründung:** C♯°7 und F♯°7 (vollvermindert) schieben den Bass chromatisch nach oben – verschmitzt, nicht bedrohlich.
- **Rhythmen:** R24 Kinder-Pizzicato, R25 Holzbläser-Staccato · **Texturprofil:** Kleinstadt und Kinder
- **Zeitlich kompatible Motive:** M04 Hoffnungsantwort (3,7); M09 Fragende Sexte (0,4); M14 Sommerflug (2); M16 Kleinstadt-Pfiff (0,4); M19 Lagerfeuer-Weise (4); M24 Erfüllungsbogen (1,4); M25 Aufbruchsruf (3,7); M27 Verzerrtes Kinderlied (0,1,3,4,7) … (+1)
- **Morph-Nachbarn:** H67 Staunende Ankunft (3→2, 0 HT, Morph); H66 Licht im Fenster (1→6, 0 HT, Morph); H48 Schulweg (1→1, 0 HT, Morph); H68 Familienfest (3→4, 0 HT, Morph)
- **Bedrohter Zwilling** (5>#5, 3>b3): leicht = 0:M→{C,E,A♭} · 1:o7→{D♭,E,G,B♭} · 2:m7→{C,D,F,B♭} · 7:7→{E♭,F,G,B} · 0:M/4→{C,E,A♭} · 5:M→{D♭,F,A} · 6:o7→{C,E♭,F♯,A} · 7:7→{E♭,F,G,B}
- **Quelle:** QA21 (Broughton: Wärme und Humor), eigene Ableitung · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H51 · Drachensteigen

- **Profil:** AMERICANA · **Ausdruck:** Wind, Spiel, Lebensfreude · **Kernauswahl-Priorität:** 2
- **XY:** X 0,97 · Y 0,36 · σ 0,114
- **System / Modus:** diatonisch · pentatonisch, IV und vi
- **Pedal:** keins
- **Periode:** 8 Takte · `0:69@4 5:add9@4 9:m7@4 7:M@4 0:69/4@4 5:M@4 7:sus4@4 7:add9@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:69` | C6/9 | Dur mit Sexte und None (6/9) | 0,2,4,7,9 | C | 36 (C) ‖ 52 55 57 60 62  [E G A C D] |
| 4 | 4 | `5:add9` | Fadd9 | Dur mit hinzugefügter None | 0,5,7,9 | F | 41 (F) ‖ 53 55 57 60 65  [F G A C F] |
| 8 | 4 | `9:m7` | Am7 | Moll mit kleiner Septime | 0,4,7,9 | A | 33 (A) ‖ 52 55 57 60 64  [E G A C E] |
| 12 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 50 55 59 62 67  [D G B D G] |
| 16 | 4 | `0:69/4` | C6/9/E | Dur mit Sexte und None (6/9) | 0,2,4,7,9 | E | 40 (E) ‖ 50 55 60 64 69  [D G C E A] |
| 20 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 41 (F) ‖ 48 53 60 65 69  [C F C F A] |
| 24 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 48 55 60 62 67  [C G C D G] |
| 28 | 4 | `7:add9` | Gadd9 | Dur mit hinzugefügter None | 2,7,9,11 | G | 31 (G) ‖ 47 55 57 62 67  [B G A D G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: +1,0,0,0,+3; 2→3: -1,0,0,0,-1; 3→4: -2,0,+2,+2,+3; 4→5: 0,0,+1,+2,+2; 5→6: -2,-2,0,+1,0; 6→7: 0,+2,0,-3,-2; 7→8: -1,0,-3,0,0; 8→1: +5,0,0,-2,-5
- **Begründung:** Durchgehend pentatonisch gefärbte Klänge; die Dominante mit None statt Septime.
- **Rhythmen:** R28 Aufbruch-Achtel, R15 Harfenwelle · **Texturprofil:** Kleinstadt und Kinder
- **Zeitlich kompatible Motive:** M01 Weite Quinte (2,6); M04 Hoffnungsantwort (0,3,7); M05 Abendlied am Fluss (0,4); M06 Veranda-Frage (0); M07 Veranda-Antwort (7); M08 Sehnsuchtsbogen (4); M09 Fragende Sexte (0,2,4); M10 Warme Gegenstimme (0) … (+12)
- **Morph-Nachbarn:** H49 Entdeckungsfreude (2→7, 0 HT, Morph); H48 Schulweg (4→3, 0 HT, Morph); H47 Kleinstadtkirche (4→4, 0 HT, Morph); H45 Kleinstadt am Morgen (3→2, 0 HT, Morph)
- **Quelle:** eigene Ableitung · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## A15 · Schicksalsschlag

*Zentrum X 0,08 · Y 0,82 — Tragödie, Schicksalsschlag*

### H52 · Schicksalsschlag

- **Profil:** AMERICANA · **Ausdruck:** Tragödie, Schicksalsschlag · **Kernauswahl-Priorität:** 1
- **XY:** X 0,08 · Y 0,80 · σ 0,160
- **System / Modus:** diatonisch · Moll mit neapolitanischem Sextakkord
- **Pedal:** keins
- **Periode:** 8 Takte · `0:m@4 8:M@4 1:M/5@4 7:7@4 0:m@4 5:m/8@4 7:sus4@4 7:7b9@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 55 60 63 67  [C G C E♭ G] |
| 4 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 48 56 60 63 68  [C A♭ C E♭ A♭] |
| 8 | 4 | `1:M/5` | D♭/F | Dur-Dreiklang | 1,5,8 | F | 29 (F) ‖ 49 56 61 65 68  [D♭ A♭ D♭ F A♭] |
| 12 | 4 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 47 55 62 65 67  [B G D F G] |
| 16 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 55 60 63 67  [C G C E♭ G] |
| 20 | 4 | `5:m/8` | Fm/A♭ | Moll-Dreiklang | 0,5,8 | A♭ | 32 (A♭) ‖ 48 53 60 65 68  [C F C F A♭] |
| 24 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 48 55 60 62 67  [C G C D G] |
| 28 | 4 | `7:7b9` | G7(♭9) | Dominantseptakkord mit kleiner None | 2,5,7,8,11 | G | 31 (G) ‖ 47 55 62 65 68  [B G D F A♭] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+1,0,0,+1; 2→3: +1,0,+1,+2,0; 3→4: -2,-1,+1,0,-1; 4→5: +1,0,-2,-2,0; 5→6: 0,-2,0,+2,+1; 6→7: 0,+2,0,-3,-1; 7→8: -1,0,+2,+3,+1; 8→1: +1,0,-2,-2,-1
- **Begründung:** D♭/F (neapolitanischer Sextakkord) vor der Dominante, Fm/A♭ als schwerer Vorhalt: tragische Kadenz in großer Lage.
- **Rhythmen:** R32 Drama-Ostinato, R33 Pauken-Drama · **Texturprofil:** Schicksal und Gefahr
- **Zeitlich kompatible Motive:** M01 Weite Quinte (6); M03 Einsames Horn (0); M04 Hoffnungsantwort (3,7); M11 Chromatischer Seufzer (1); M21 Ferne Trompete (6); M25 Aufbruchsruf (3,7); M27 Verzerrtes Kinderlied (3,6,7); M29 Gewitter (1,5)
- **Morph-Nachbarn:** H54 Tragödie (4→4, 0 HT, Morph); H53 Verlust (1→1, 0 HT, Morph); H55 Gefahr (8→8, 0 HT, Morph); H56 Sturm über den Feldern (1→1, 0 HT, Morph)
- **Quelle:** Standardharmonik, eigene Ableitung · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H53 · Verlust

- **Profil:** AMERICANA · **Ausdruck:** Schmerz, Fassungslosigkeit · **Kernauswahl-Priorität:** 2
- **XY:** X 0,12 · Y 0,90 · σ 0,160
- **System / Modus:** chromatisch-mediantisch · Moll-Medianten, Tutti
- **Pedal:** keins
- **Periode:** 8 Takte · `0:m@4 8:m@4 0:m@4 4:M@4 9:m@4 5:m@4 7:sus4@4 7:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 4 | 4 | `8:m` | A♭m | Moll-Dreiklang | 3,8,11 | A♭ | 32 (A♭) ‖ 51 56 59 68  [E♭ A♭ B A♭] |
| 8 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 12 | 4 | `4:M` | E | Dur-Dreiklang | 4,8,11 | E | 40 (E) ‖ 52 56 59 68  [E A♭ B A♭] |
| 16 | 4 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | A | 33 (A) ‖ 52 57 60 69  [E A C A] |
| 20 | 4 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | F | 29 (F) ‖ 53 56 60 68  [F A♭ C A♭] |
| 24 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 67  [D G C G] |
| 28 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 50 55 59 67  [D G B G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+1,-1,+1; 2→3: 0,-1,+1,-1; 3→4: +1,+1,-1,+1; 4→5: 0,+1,+1,+1; 5→6: +1,-1,0,-1; 6→7: -3,-1,0,-1; 7→8: 0,0,-1,0; 8→1: +1,0,+1,0
- **Begründung:** c-Moll und as-Moll pendeln (gemeinsamer Ton E♭), E-Dur reißt auf, dann Rückkehr über a- und f-Moll.
- **Rhythmen:** R33 Pauken-Drama, R37 Choral in Halben · **Texturprofil:** Schicksal und Gefahr
- **Zeitlich kompatible Motive:** M01 Weite Quinte (6); M03 Einsames Horn (0); M04 Hoffnungsantwort (7); M09 Fragende Sexte (4); M16 Kleinstadt-Pfiff (4); M17 Drachen im Wind (4); M24 Erfüllungsbogen (4); M27 Verzerrtes Kinderlied (6,7) … (+3)
- **Morph-Nachbarn:** H52 Schicksalsschlag (1→1, 0 HT, Morph); H54 Tragödie (1→1, 0 HT, Morph); H59 Ritt über die Ebene (7→11, 0 HT, Morph); H56 Sturm über den Feldern (1→1, 0 HT, Morph)
- **Quelle:** QA2, K27 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H54 · Tragödie

- **Profil:** AMERICANA · **Ausdruck:** Klage, unabwendbares Leid · **Kernauswahl-Priorität:** 2
- **XY:** X 0,04 · Y 0,70 · σ 0,157
- **System / Modus:** diatonisch · Moll mit halbverminderter ii und Dominante
- **Pedal:** keins
- **Periode:** 8 Takte · `0:m@4 5:m/8@4 2:ø7@4 7:7@4 8:M@4 3:M/7@4 5:m@4 7:7sus4@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 51 55 60  [C E♭ G C] |
| 4 | 4 | `5:m/8` | Fm/A♭ | Moll-Dreiklang | 0,5,8 | A♭ | 32 (A♭) ‖ 48 53 56 60  [C F A♭ C] |
| 8 | 4 | `2:ø7` | Dø7 | halbverminderter Septakkord | 0,2,5,8 | D | 38 (D) ‖ 48 53 56 62  [C F A♭ D] |
| 12 | 4 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 47 53 55 62  [B F G D] |
| 16 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 48 51 56 63  [C E♭ A♭ E♭] |
| 20 | 4 | `3:M/7` | E♭/G | Dur-Dreiklang | 3,7,10 | G | 31 (G) ‖ 46 51 55 63  [B♭ E♭ G E♭] |
| 24 | 4 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | F | 29 (F) ‖ 48 53 56 65  [C F A♭ F] |
| 28 | 4 | `7:7sus4` | G7sus4 | Quartvorhalt mit kleiner Septime | 0,2,5,7 | G | 31 (G) ‖ 48 53 55 62  [C F G D] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+2,+1,0; 2→3: 0,0,0,+2; 3→4: -1,0,-1,0; 4→5: +1,-2,+1,+1; 5→6: -2,0,-1,0; 6→7: +2,+2,+1,+2; 7→8: 0,0,-1,-3; 8→1: 0,-2,0,-2
- **Begründung:** Moll-Kadenz mit Dø7 (halbvermindert), dann ♭VI und ♭III⁶₄ als zweite, breitere Klage.
- **Rhythmen:** R32 Drama-Ostinato, R37 Choral in Halben · **Texturprofil:** Schicksal und Gefahr
- **Zeitlich kompatible Motive:** M04 Hoffnungsantwort (7); M11 Chromatischer Seufzer (2,4); M25 Aufbruchsruf (3,7); M27 Verzerrtes Kinderlied (3,7); M29 Gewitter (1,2,4,6)
- **Morph-Nachbarn:** H52 Schicksalsschlag (4→4, 0 HT, Morph); H57 Verfolgung (1→1, 0 HT, Morph); H55 Gefahr (1→1, 0 HT, Morph); H53 Verlust (1→1, 0 HT, Morph)
- **Quelle:** QA25 (Horner: tragisches Melodram), eigene Ableitung · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## A16 · Gefahr

*Zentrum X 0,24 · Y 0,65 — Gefahr, Konflikt*

### H55 · Gefahr

- **Profil:** AMERICANA · **Ausdruck:** Gefahr, Bedrohung · **Kernauswahl-Priorität:** 1
- **XY:** X 0,24 · Y 0,64 · σ 0,142
- **System / Modus:** chromatisch-dissonant · Moll-Ostinato mit vollvermindertem Septakkord
- **Pedal:** keins
- **Periode:** 8 Takte · `0:m@4 6:o7@4 0:m@4 1:M@4 0:m@4 6:o7@4 8:M@4 7:7b9@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 55 60 63 67  [C G C E♭ G] |
| 4 | 4 | `6:o7` | F♯°7 | vollverminderter Septakkord | 0,3,6,9 | F♯ | 30 (F♯) ‖ 48 54 60 63 69  [C F♯ C E♭ A] |
| 8 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 55 60 63 67  [C G C E♭ G] |
| 12 | 4 | `1:M` | D♭ | Dur-Dreiklang | 1,5,8 | D♭ | 37 (D♭) ‖ 49 56 61 65 68  [D♭ A♭ D♭ F A♭] |
| 16 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 55 60 63 67  [C G C E♭ G] |
| 20 | 4 | `6:o7` | F♯°7 | vollverminderter Septakkord | 0,3,6,9 | F♯ | 30 (F♯) ‖ 48 54 60 63 69  [C F♯ C E♭ A] |
| 24 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 48 56 60 63 68  [C A♭ C E♭ A♭] |
| 28 | 4 | `7:7b9` | G7(♭9) | Dominantseptakkord mit kleiner None | 2,5,7,8,11 | G | 31 (G) ‖ 47 55 62 65 68  [B G D F A♭] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,-1,0,0,+2; 2→3: 0,+1,0,0,-2; 3→4: +1,+1,+1,+2,+1; 4→5: -1,-1,-1,-2,-1; 5→6: 0,-1,0,0,+2; 6→7: 0,+2,0,0,-1; 7→8: -1,-1,+2,+2,0; 8→1: +1,0,-2,-2,-1
- **Begründung:** F♯°7 (vollvermindert, Tritonus zum Grundton) und D♭-Dur umkreisen c-Moll; G7(♭9) schließt.
- **Rhythmen:** R32 Drama-Ostinato, R31 Abenteuer-Trommel · **Texturprofil:** Schicksal und Gefahr
- **Zeitlich kompatible Motive:** M04 Hoffnungsantwort (7); M11 Chromatischer Seufzer (6); M19 Lagerfeuer-Weise (0,4); M25 Aufbruchsruf (7); M27 Verzerrtes Kinderlied (7); M29 Gewitter (6); M31 Gefahr (1,5)
- **Morph-Nachbarn:** H57 Verfolgung (1→1, 0 HT, Morph); H56 Sturm über den Feldern (1→1, 0 HT, Morph); H29 Uhr im Flur (8→6, 0 HT, Morph); H52 Schicksalsschlag (8→8, 0 HT, Morph)
- **Quelle:** eigene Ableitung, QA30 (Western-Gefahrtopoi) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H56 · Sturm über den Feldern

- **Profil:** AMERICANA · **Ausdruck:** Naturgewalt, Kampf gegen das Wetter · **Kernauswahl-Priorität:** 2
- **XY:** X 0,30 · Y 0,72 · σ 0,095
- **System / Modus:** modal · äolische Kette ♭VI–♭VII–i
- **Pedal:** keins
- **Periode:** 8 Takte · `0:m@4 8:M@4 10:M@4 0:m@4 5:m@4 8:M@4 7:sus4@4 7:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| 4 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 48 56 60 63  [C A♭ C E♭] |
| 8 | 4 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | B♭ | 34 (B♭) ‖ 46 58 62 65  [B♭ B♭ D F] |
| 12 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 60 63 67  [C C E♭ G] |
| 16 | 4 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | F | 41 (F) ‖ 48 60 65 68  [C C F A♭] |
| 20 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 48 60 63 68  [C C E♭ A♭] |
| 24 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 48 60 62 67  [C C D G] |
| 28 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 50 59 62 67  [D B D G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+1,0,0; 2→3: -2,+2,+2,+2; 3→4: +2,+2,+1,+2; 4→5: 0,0,+2,+1; 5→6: 0,0,-2,0; 6→7: 0,0,-1,-1; 7→8: +2,-1,0,0; 8→1: -2,-4,-2,-4
- **Begründung:** Äolische Stufen in kräftigen Dreiklängen; die Copland-Akzentgruppen treiben voran.
- **Rhythmen:** R29 Copland-Akzentgruppen, R33 Pauken-Drama · **Texturprofil:** Aufbruch und Abenteuer
- **Zeitlich kompatible Motive:** M01 Weite Quinte (6); M03 Einsames Horn (0); M04 Hoffnungsantwort (7); M11 Chromatischer Seufzer (1,5); M27 Verzerrtes Kinderlied (6,7); M29 Gewitter (1,4,5)
- **Morph-Nachbarn:** H55 Gefahr (1→1, 0 HT, Morph); H59 Ritt über die Ebene (7→11, 0 HT, Morph); H58 Abenteuer (3→2, 0 HT, Morph); H60 Entschlossenheit (2→6, 0 HT, Morph)
- **Quelle:** QA33/QA6, eigene Ableitung · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H57 · Verfolgung

- **Profil:** AMERICANA · **Ausdruck:** Jagd, Atemlosigkeit · **Kernauswahl-Priorität:** 2
- **XY:** X 0,18 · Y 0,58 · σ 0,101
- **System / Modus:** chromatisch-mediantisch · Moll-Dreiklänge im Kleinterzabstand
- **Pedal:** keins
- **Periode:** 4 Takte · `0:m@4 3:m@4 6:m@4 9:m@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 55 60 63 67  [G C E♭ G] |
| 4 | 4 | `3:m` | E♭m | Moll-Dreiklang | 3,6,10 | E♭ | 39 (E♭) ‖ 54 58 63 70  [F♯ B♭ E♭ B♭] |
| 8 | 4 | `6:m` | F♯m | Moll-Dreiklang | 1,6,9 | F♯ | 42 (F♯) ‖ 54 57 61 69  [F♯ A D♭ A] |
| 12 | 4 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | A | 33 (A) ‖ 52 57 60 69  [E A C A] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -1,-2,0,+3; 2→3: 0,-1,-2,-1; 3→4: -2,0,-1,0; 4→1: +3,+3,+3,-2
- **Begründung:** c-, es-, fis- und a-Moll: der Kleinterzzyklus (oktatonischer Rahmen) treibt ohne Ziel.
- **Rhythmen:** R32 Drama-Ostinato, R31 Abenteuer-Trommel · **Texturprofil:** Schicksal und Gefahr
- **Zeitlich kompatible Motive:** M09 Fragende Sexte (3); M16 Kleinstadt-Pfiff (3); M17 Drachen im Wind (3); M31 Gefahr (3)
- **Morph-Nachbarn:** H55 Gefahr (1→1, 0 HT, Morph); H29 Uhr im Flur (1→1, 0 HT, Morph); H54 Tragödie (1→1, 0 HT, Morph); H56 Sturm über den Feldern (1→1, 0 HT, Morph)
- **Quelle:** QA2 (Lehman), eigene Analyse · **Sicherheit:** A – eigene Analyse · **Stufe:** B – Erweiterung

## A17 · Abenteuer

*Zentrum X 0,42 · Y 0,76 — Abenteuer, Entschlossenheit*

### H58 · Abenteuer

- **Profil:** AMERICANA · **Ausdruck:** Aufbruch, Entschlossenheit · **Kernauswahl-Priorität:** 1
- **XY:** X 0,42 · Y 0,76 · σ 0,087
- **System / Modus:** modal · mixolydisch-dorisch, Copland-Rhythmus
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@2 10:M@2 0:M@4 5:M@2 3:M@2 10:M@4 0:M@2 7:M/11@2 9:m@2 5:M@2 7:sus4@4 7:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 43 52 55 60  [G E G C] |
| 2 | 2 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | B♭ | 34 (B♭) ‖ 41 50 53 58  [F D F B♭] |
| 4 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 40 48 55 60  [E C G C] |
| 8 | 2 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 29 (F) ‖ 41 48 57 60  [F C A C] |
| 10 | 2 | `3:M` | E♭ | Dur-Dreiklang | 3,7,10 | E♭ | 27 (E♭) ‖ 39 46 55 58  [E♭ B♭ G B♭] |
| 12 | 4 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | B♭ | 34 (B♭) ‖ 38 46 53 58  [D B♭ F B♭] |
| 16 | 2 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 40 48 55 60  [E C G C] |
| 18 | 2 | `7:M/11` | G/B | Dur-Dreiklang | 2,7,11 | B | 35 (B) ‖ 38 47 55 62  [D B G D] |
| 20 | 2 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | A | 33 (A) ‖ 40 48 57 64  [E C A E] |
| 22 | 2 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 29 (F) ‖ 41 48 57 65  [F C A F] |
| 24 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 43 48 55 62  [G C G D] |
| 28 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 43 47 55 62  [G B G D] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,-2,-2,-2; 2→3: -1,-2,+2,+2; 3→4: +1,0,+2,0; 4→5: -2,-2,-2,-2; 5→6: -1,0,-2,0; 6→7: +2,+2,+2,+2; 7→8: -2,-1,0,+2; 8→9: +2,+1,+2,+2; 9→10: +1,0,0,+1; 10→11: +2,0,-2,-3; 11→12: 0,-1,0,0; 12→1: 0,+5,0,-2
- **Begründung:** ♭VII und ♭III als modale Farben im schnellen Harmonierhythmus; dazu Akzentgruppen 3+3+2.
- **Rhythmen:** R29 Copland-Akzentgruppen, R31 Abenteuer-Trommel · **Texturprofil:** Aufbruch und Abenteuer
- **Zeitlich kompatible Motive:** M01 Weite Quinte (6); M02 Prärie-Ruf (1); M04 Hoffnungsantwort (0); M06 Veranda-Frage (0); M08 Sehnsuchtsbogen (4); M09 Fragende Sexte (1,5); M10 Warme Gegenstimme (1); M16 Kleinstadt-Pfiff (1) … (+6)
- **Morph-Nachbarn:** H59 Ritt über die Ebene (11→11, 0 HT, Morph); H60 Entschlossenheit (1→1, 0 HT, Morph); H63 Kampf um die Farm (1→8, 0 HT, Morph); H56 Sturm über den Feldern (2→3, 0 HT, Morph)
- **Quelle:** QA3 (Coplandeske Westernmusik bei Williams), QA35 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H59 · Ritt über die Ebene

- **Profil:** AMERICANA · **Ausdruck:** Galopp, Weite in Bewegung · **Kernauswahl-Priorität:** 2
- **XY:** X 0,36 · Y 0,82 · σ 0,095
- **System / Modus:** modal · Quintklänge in Parallelen, ♭VII
- **Pedal:** keins
- **Periode:** 8 Takte · `0:5@2 2:5@2 3:5@2 5:5@2 7:5@4 5:5@2 3:5@2 0:sus4@4 10:sus2@4 0:5@4 7:sus4@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `0:5` | C5 | terzloser Quintklang | 0,7 | C | 36 (C) ‖ 55 60 67 72  [G C G C] |
| 2 | 2 | `2:5` | D5 | terzloser Quintklang | 2,9 | D | 38 (D) ‖ 57 62 69 74  [A D A D] |
| 4 | 2 | `3:5` | E♭5 | terzloser Quintklang | 3,10 | E♭ | 39 (E♭) ‖ 51 58 63 70  [E♭ B♭ E♭ B♭] |
| 6 | 2 | `5:5` | F5 | terzloser Quintklang | 0,5 | F | 41 (F) ‖ 53 60 65 72  [F C F C] |
| 8 | 4 | `7:5` | G5 | terzloser Quintklang | 2,7 | G | 31 (G) ‖ 55 62 67 74  [G D G D] |
| 12 | 2 | `5:5` | F5 | terzloser Quintklang | 0,5 | F | 29 (F) ‖ 53 60 65 72  [F C F C] |
| 14 | 2 | `3:5` | E♭5 | terzloser Quintklang | 3,10 | E♭ | 39 (E♭) ‖ 51 58 63 70  [E♭ B♭ E♭ B♭] |
| 16 | 4 | `0:sus4` | Csus4 | Quartvorhalt-Klang (sus4) | 0,5,7 | C | 36 (C) ‖ 53 60 65 67  [F C F G] |
| 20 | 4 | `10:sus2` | B♭sus2 | Sekundvorhalt-Klang (sus2) | 0,5,10 | B♭ | 34 (B♭) ‖ 53 60 65 70  [F C F B♭] |
| 24 | 4 | `0:5` | C5 | terzloser Quintklang | 0,7 | C | 36 (C) ‖ 55 60 67 72  [G C G C] |
| 28 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 55 60 67 74  [G C G D] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: +2,+2,+2,+2; 2→3: -6,-4,-6,-4; 3→4: +2,+2,+2,+2; 4→5: +2,+2,+2,+2; 5→6: -2,-2,-2,-2; 6→7: -2,-2,-2,-2; 7→8: +2,+2,+2,-3; 8→9: 0,0,0,+3; 9→10: +2,0,+2,+2; 10→11: 0,0,0,+2; 11→1: 0,0,0,-2
- **Begründung:** Parallele leere Quinten auf den Stufen der Moll-Skala – das Verfahren ist für Copland belegt (Billy the Kid, Beginn); die Folge hier ist frei.
- **Rhythmen:** R30 Prärie-Galopp, R29 Copland-Akzentgruppen · **Texturprofil:** Aufbruch und Abenteuer
- **Zeitlich kompatible Motive:** M01 Weite Quinte (6,7); M02 Prärie-Ruf (4); M25 Aufbruchsruf (4); M27 Verzerrtes Kinderlied (2,4,6,7); M31 Gefahr (0)
- **Morph-Nachbarn:** H58 Abenteuer (11→11, 0 HT, Morph); H56 Sturm über den Feldern (11→7, 0 HT, Morph); H61 Überwindung (11→7, 0 HT, Morph); H63 Kampf um die Farm (8→2, 1 HT, Morph)
- **Quelle:** QA6 (Kleppinger: Quintparallelen), QA8 · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H60 · Entschlossenheit

- **Profil:** AMERICANA · **Ausdruck:** Entschluss, fester Schritt · **Kernauswahl-Priorität:** 2
- **XY:** X 0,48 · Y 0,70 · σ 0,121
- **System / Modus:** modal · mixolydische und äolische Leihstufen
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@4 3:M@4 10:M@4 5:M@4 0:M@4 8:M@4 10:M@4 0:M/7@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 55 60 64  [C G C E] |
| 4 | 4 | `3:M` | E♭ | Dur-Dreiklang | 3,7,10 | E♭ | 39 (E♭) ‖ 46 55 58 63  [B♭ G B♭ E♭] |
| 8 | 4 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | B♭ | 34 (B♭) ‖ 46 53 58 62  [B♭ F B♭ D] |
| 12 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 29 (F) ‖ 48 53 57 60  [C F A C] |
| 16 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 52 55 60  [C E G C] |
| 20 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 48 51 56 60  [C E♭ A♭ C] |
| 24 | 4 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | B♭ | 34 (B♭) ‖ 46 53 58 62  [B♭ F B♭ D] |
| 28 | 4 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 48 55 60 64  [C G C E] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,0,-2,-1; 2→3: 0,-2,0,-1; 3→4: +2,0,-1,-2; 4→5: 0,-1,-2,0; 5→6: 0,-1,+1,0; 6→7: -2,+2,+2,+2; 7→8: +2,+2,+2,+2; 8→1: 0,0,0,0
- **Begründung:** Kräftige Dur-Dreiklänge auf ♭III, ♭VII, ♭VI: Moll-Leihstufen in Dur geben Kraft statt Trauer.
- **Rhythmen:** R28 Aufbruch-Achtel, R34 Blechruf · **Texturprofil:** Aufbruch und Abenteuer
- **Zeitlich kompatible Motive:** M09 Fragende Sexte (0,4,7); M11 Chromatischer Seufzer (5); M16 Kleinstadt-Pfiff (0,4,7); M23 Heimkehr-Hymne (7); M27 Verzerrtes Kinderlied (0,4,7); M29 Gewitter (5); M30 Schicksalsmotiv (1); M31 Gefahr (3)
- **Morph-Nachbarn:** H58 Abenteuer (1→1, 0 HT, Morph); H63 Kampf um die Farm (1→8, 0 HT, Morph); H44 Stolz (1→1, 0 HT, Morph); H56 Sturm über den Feldern (3→3, 0 HT, Morph)
- **Quelle:** K11, eigene Ableitung · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## A18 · Überwindung

*Zentrum X 0,56 · Y 0,92 — persönliche Überwindung, Durchbruch*

### H61 · Überwindung

- **Profil:** AMERICANA · **Ausdruck:** Durchbruch, Überwindung · **Kernauswahl-Priorität:** 1
- **XY:** X 0,56 · Y 0,90 · σ 0,148
- **System / Modus:** chromatisch-mediantisch · Dur-Medianten aufwärts, Durchbruch
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@4 4:M@4 8:M@4 0:M@4 5:M@4 5:m@4 7:sus4@4 7:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 4 | 4 | `4:M` | E | Dur-Dreiklang | 4,8,11 | E | 40 (E) ‖ 52 56 59 68  [E A♭ B A♭] |
| 8 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 51 56 60 68  [E♭ A♭ C A♭] |
| 12 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 16 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 41 (F) ‖ 53 57 60 65  [F A C F] |
| 20 | 4 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | F | 41 (F) ‖ 53 56 60 65  [F A♭ C F] |
| 24 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 67  [D G C G] |
| 28 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 50 55 59 67  [D G B G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+1,-1,+1; 2→3: -1,0,+1,0; 3→4: +1,-1,0,-1; 4→5: +1,+2,0,-2; 5→6: 0,-1,0,0; 6→7: -3,-1,0,+2; 7→8: 0,0,-1,0; 8→1: +2,0,+1,0
- **Begründung:** C–E–A♭–C: der hexatonische Großterzzyklus der Dur-Dreiklänge als Moment des Staunens, dann IV–iv–V mit Vorhalt (gemischte Plagalfarbe statt Western-Halbschluss).
- **Rhythmen:** R39 Große Auflösung, R34 Blechruf · **Texturprofil:** Hymnus und Erfüllung
- **Zeitlich kompatible Motive:** M01 Weite Quinte (6); M04 Hoffnungsantwort (7); M09 Fragende Sexte (0,3); M11 Chromatischer Seufzer (2); M16 Kleinstadt-Pfiff (0,3); M19 Lagerfeuer-Weise (3); M24 Erfüllungsbogen (3); M27 Verzerrtes Kinderlied (0,3,6,7) … (+2)
- **Morph-Nachbarn:** H62 Durchbruch (1→1, 0 HT, Morph); H63 Kampf um die Farm (1→8, 0 HT, Morph); H58 Abenteuer (1→1, 0 HT, Morph); H59 Ritt über die Ebene (7→11, 0 HT, Morph)
- **Quelle:** QA2 (Lehman: pantriadisches Staunen) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H62 · Durchbruch

- **Profil:** AMERICANA · **Ausdruck:** Steigerung, Ziel in Sicht · **Kernauswahl-Priorität:** 2
- **XY:** X 0,62 · Y 0,96 · σ 0,160
- **System / Modus:** diatonisch · Dominantpedal-Steigerung, dann I
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M/7@4 5:M/7@4 9:m/7@4 7:7sus4@4 0:M/7@4 2:m7/7@4 7:7@4 0:add9@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 48 55 60 64  [C G C E] |
| 4 | 4 | `5:M/7` | F/G | Dur-Dreiklang | 0,5,9 | G | 31 (G) ‖ 48 57 60 65  [C A C F] |
| 8 | 4 | `9:m/7` | Am/G | Moll-Dreiklang | 0,4,9 | G | 31 (G) ‖ 48 57 60 64  [C A C E] |
| 12 | 4 | `7:7sus4` | G7sus4 | Quartvorhalt mit kleiner Septime | 0,2,5,7 | G | 31 (G) ‖ 48 55 62 65  [C G D F] |
| 16 | 4 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 48 55 60 64  [C G C E] |
| 20 | 4 | `2:m7/7` | Dm7/G | Moll mit kleiner Septime | 0,2,5,9 | G | 31 (G) ‖ 48 57 62 65  [C A D F] |
| 24 | 4 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 47 55 62 65  [B G D F] |
| 28 | 4 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 48 55 62 64  [C G D E] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+2,0,+1; 2→3: 0,0,0,-1; 3→4: 0,-2,+2,+1; 4→5: 0,0,-2,-1; 5→6: 0,+2,+2,+1; 6→7: -1,-2,0,0; 7→8: +1,0,0,-1; 8→1: 0,0,-2,0
- **Begründung:** Sieben Akkorde über G im Bass bauen Spannung auf; erst der letzte erreicht die Tonika.
- **Rhythmen:** R39 Große Auflösung, R38 Choral in Vierteln · **Texturprofil:** Hymnus und Erfüllung
- **Zeitlich kompatible Motive:** M04 Hoffnungsantwort (3,6,7); M06 Veranda-Frage (7); M09 Fragende Sexte (0,2,4,7); M14 Sommerflug (5); M16 Kleinstadt-Pfiff (0,2,4,7); M17 Drachen im Wind (2); M19 Lagerfeuer-Weise (0,4); M21 Ferne Trompete (4) … (+5)
- **Morph-Nachbarn:** H61 Überwindung (1→1, 0 HT, Morph); H63 Kampf um die Farm (1→8, 0 HT, Morph); H70 Hymne der Ebene (6→6, 0 HT, Morph); H64 Heimkehr (8→8, 0 HT, Morph)
- **Quelle:** eigene Ableitung · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H63 · Kampf um die Farm

- **Profil:** AMERICANA · **Ausdruck:** Kampf, Wendung zum Guten · **Kernauswahl-Priorität:** 2
- **XY:** X 0,48 · Y 0,86 · σ 0,095
- **System / Modus:** hybrid · Moll → Dur über ♭VI–♭VII
- **Pedal:** keins
- **Periode:** 8 Takte · `0:m@4 5:m@4 8:M@4 10:M@4 0:m@4 8:M@4 10:M@4 0:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 51 55 60  [C E♭ G C] |
| 4 | 4 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | F | 41 (F) ‖ 48 53 56 60  [C F A♭ C] |
| 8 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 48 51 56 60  [C E♭ A♭ C] |
| 12 | 4 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | B♭ | 34 (B♭) ‖ 46 53 58 62  [B♭ F B♭ D] |
| 16 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | C | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| 20 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 48 56 60 63  [C A♭ C E♭] |
| 24 | 4 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | B♭ | 34 (B♭) ‖ 46 58 62 65  [B♭ B♭ D F] |
| 28 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 55 60 64  [C G C E] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+2,+1,0; 2→3: 0,-2,0,0; 3→4: -2,+2,+2,+2; 4→5: +2,+2,+2,+1; 5→6: 0,+1,0,0; 6→7: -2,+2,+2,+2; 7→8: +2,-3,-2,-1; 8→1: 0,-4,-5,-4
- **Begründung:** Zweimal derselbe Anlauf ♭VI–♭VII: beim ersten Mal zurück nach Moll, beim zweiten Mal in Dur.
- **Rhythmen:** R29 Copland-Akzentgruppen, R33 Pauken-Drama · **Texturprofil:** Schicksal und Gefahr
- **Zeitlich kompatible Motive:** M03 Einsames Horn (4); M09 Fragende Sexte (7); M11 Chromatischer Seufzer (2,5); M16 Kleinstadt-Pfiff (7); M27 Verzerrtes Kinderlied (7); M29 Gewitter (1,2,5)
- **Morph-Nachbarn:** H61 Überwindung (2→6, 0 HT, Morph); H58 Abenteuer (4→2, 0 HT, Morph); H60 Entschlossenheit (3→6, 0 HT, Morph); H62 Durchbruch (8→1, 0 HT, Morph)
- **Quelle:** eigene Ableitung · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## A19 · Heimkehr

*Zentrum X 0,72 · Y 0,70 — emotionale Heimkehr*

### H64 · Heimkehr

- **Profil:** AMERICANA (Harmonieklasse gemeinsam mit X-MAS) · **Ausdruck:** emotionale Heimkehr · **Kernauswahl-Priorität:** 1
- **XY:** X 0,72 · Y 0,70 · σ 0,105
- **System / Modus:** diatonisch · Hymnus mit Moll-Plagal und Vorhalt
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@4 5:M@4 9:m7@4 5:m@4 0:M/7@4 7:sus4@2 7:M@2 0:add9@4 5:add9/0@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 4 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 41 (F) ‖ 53 57 60 65  [F A C F] |
| 8 | 4 | `9:m7` | Am7 | Moll mit kleiner Septime | 0,4,7,9 | A | 33 (A) ‖ 52 57 60 67  [E A C G] |
| 12 | 4 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | F | 29 (F) ‖ 53 56 60 65  [F A♭ C F] |
| 16 | 4 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 52 55 60 67  [E G C G] |
| 20 | 2 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 67  [D G C G] |
| 22 | 2 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 50 55 59 67  [D G B G] |
| 24 | 4 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 50 52 60 67  [D E C G] |
| 28 | 4 | `5:add9/0` | Fadd9/C | Dur mit hinzugefügter None | 0,5,7,9 | C | 36 (C) ‖ 48 53 57 67  [C F A G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: +1,+2,0,-2; 2→3: -1,0,0,+2; 3→4: +1,-1,0,-2; 4→5: -1,-1,0,+2; 5→6: -2,0,0,0; 6→7: 0,0,-1,0; 7→8: 0,-3,+1,0; 8→9: -2,+1,-3,0; 9→1: +4,+2,+3,0
- **Begründung:** IV und iv nacheinander, I⁶₄ mit Quartvorhalt, Schluss auf IV über Tonika-Pedal: Heimkehr mit Tränen.
- **Rhythmen:** R37 Choral in Halben, R14 Sanfter Gitarrenanschlag · **Texturprofil:** Hymnus und Erfüllung
- **Zeitlich kompatible Motive:** M01 Weite Quinte (4,5); M04 Hoffnungsantwort (5,6); M06 Veranda-Frage (6); M09 Fragende Sexte (0,2,4,6); M10 Warme Gegenstimme (6); M12 Klischee-Gegenstimme (2); M16 Kleinstadt-Pfiff (0,2,4,6); M17 Drachen im Wind (2) … (+8)
- **Morph-Nachbarn:** H65 Versöhnung (3→3, 0 HT, Morph); H66 Licht im Fenster (8→1, 0 HT, Morph); H68 Familienfest (3→7, 0 HT, Morph); H67 Staunende Ankunft (8→1, 0 HT, Morph)
- **Bedrohter Zwilling** (5>#5, 9>b9): leicht = 0:M→{C,E,A♭} · 5:M→{D♭,F,A} · 9:m7→{C,F,G,A} · 5:m→{D♭,F,A♭} · 0:M/7→{C,E,G} · 7:sus4→{C,E♭,G} · 7:M→{E♭,G,B} · 0:add9→{C,D,E,A♭} · 5:add9/0→{C,F,F♯,A}
- **Quelle:** K10, QA4/QA5 (Hymnodik, lyrisches Horn im Pastoraltopos) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H65 · Versöhnung

- **Profil:** AMERICANA · **Ausdruck:** Versöhnung, Umarmung · **Kernauswahl-Priorität:** 2
- **XY:** X 0,66 · Y 0,64 · σ 0,091
- **System / Modus:** diatonisch · Septnonklänge mit Terzbass
- **Pedal:** keins
- **Periode:** 8 Takte · `5:maj9@4 0:M/4@4 9:m7@4 0:M/7@4 2:m9@4 7:9sus4@4 0:add9@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `5:maj9` | Fmaj9 | Dur mit großer Septime und None | 0,4,5,7,9 | F | 41 (F) ‖ 53 57 60 64 67  [F A C E G] |
| 4 | 4 | `0:M/4` | C/E | Dur-Dreiklang | 0,4,7 | E | 40 (E) ‖ 52 55 60 64 67  [E G C E G] |
| 8 | 4 | `9:m7` | Am7 | Moll mit kleiner Septime | 0,4,7,9 | A | 33 (A) ‖ 52 55 60 64 69  [E G C E A] |
| 12 | 4 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 52 55 60 64 67  [E G C E G] |
| 16 | 4 | `2:m9` | Dm9 | Moll mit kleiner Septime und None | 0,2,4,5,9 | D | 38 (D) ‖ 50 53 60 64 69  [D F C E A] |
| 20 | 4 | `7:9sus4` | G9sus4 | Quartvorhalt mit kleiner Septime und None (9sus4) | 0,2,5,7,9 | G | 31 (G) ‖ 50 55 60 65 69  [D G C F A] |
| 24 | 8 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 50 55 60 64 67  [D G C E G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -1,-2,0,0,0; 2→3: 0,0,0,0,+2; 3→4: 0,0,0,0,-2; 4→5: -2,-2,0,0,+2; 5→6: 0,+2,0,+1,0; 6→7: 0,0,0,-1,-2; 7→1: +3,+2,0,0,0
- **Begründung:** Fmaj9 und C/E teilen drei Töne (C, E, G); die Kadenz bleibt im Quartvorhalt und landet weich auf Cadd9.
- **Rhythmen:** R09 Klavier-Wiege, R37 Choral in Halben · **Texturprofil:** Bittersüße Erinnerung
- **Zeitlich kompatible Motive:** M01 Weite Quinte (5,6); M04 Hoffnungsantwort (5,6,7); M05 Abendlied am Fluss (4); M06 Veranda-Frage (4,6,7); M07 Veranda-Antwort (5); M09 Fragende Sexte (0,1,2,3,4,6,7); M10 Warme Gegenstimme (1,7); M12 Klischee-Gegenstimme (2,5) … (+14)
- **Morph-Nachbarn:** H64 Heimkehr (3→3, 0 HT, Morph); H43 Der Veteran (2→1, 0 HT, Morph); H66 Licht im Fenster (7→1, 0 HT, Morph); H44 Stolz (2→1, 0 HT, Morph)
- **Quelle:** QA16, eigene Ableitung · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H66 · Licht im Fenster

- **Profil:** AMERICANA · **Ausdruck:** Ankunft bei Nacht, Licht im Haus · **Kernauswahl-Priorität:** 2
- **XY:** X 0,78 · Y 0,62 · σ 0,085
- **System / Modus:** chromatisch-mediantisch · Dur-Medianten III und ♭VI als Wärmeschübe
- **Pedal:** keins
- **Periode:** 8 Takte · `0:add9@4 4:M/8@4 9:m@4 5:M@4 8:M@4 0:M/7@4 7:sus4@4 7:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 52 55 60 62  [E G C D] |
| 4 | 4 | `4:M/8` | E/A♭ | Dur-Dreiklang | 4,8,11 | A♭ | 32 (A♭) ‖ 52 56 59 64  [E A♭ B E] |
| 8 | 4 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | A | 33 (A) ‖ 52 57 60 64  [E A C E] |
| 12 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 29 (F) ‖ 53 57 60 65  [F A C F] |
| 16 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | A♭ | 32 (A♭) ‖ 51 56 60 63  [E♭ A♭ C E♭] |
| 20 | 4 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 52 55 60 64  [E G C E] |
| 24 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 62  [D G C D] |
| 28 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 50 55 59 62  [D G B D] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,+1,-1,+2; 2→3: 0,+1,+1,0; 3→4: +1,0,0,+1; 4→5: -2,-1,0,-2; 5→6: +1,-1,0,+1; 6→7: -2,0,0,-2; 7→8: 0,0,-1,0; 8→1: +2,0,+1,0
- **Begründung:** E-Dur (III) und A♭-Dur (♭VI) umrahmen die Tonika von beiden Seiten – helle chromatische Medianten als Wärmeschübe, nicht als Bedrohung.
- **Rhythmen:** R37 Choral in Halben, R09 Klavier-Wiege · **Texturprofil:** Hymnus und Erfüllung
- **Zeitlich kompatible Motive:** M01 Weite Quinte (5,6); M04 Hoffnungsantwort (7); M05 Abendlied am Fluss (2); M09 Fragende Sexte (0,2,5); M11 Chromatischer Seufzer (4); M16 Kleinstadt-Pfiff (0,2,5); M17 Drachen im Wind (2); M24 Erfüllungsbogen (2) … (+3)
- **Morph-Nachbarn:** H67 Staunende Ankunft (1→1, 0 HT, Morph); H64 Heimkehr (1→8, 0 HT, Morph); H68 Familienfest (1→1, 0 HT, Morph); H65 Versöhnung (1→7, 0 HT, Morph)
- **Quelle:** QA2 (Lehman), K27 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H67 · Staunende Ankunft

- **Profil:** AMERICANA · **Ausdruck:** Ankunft, Staunen, Wunder · **Kernauswahl-Priorität:** 2
- **XY:** X 0,82 · Y 0,58 · σ 0,095
- **System / Modus:** chromatisch-mediantisch · chromatisch umgelenkte Kadenz (Dominante → Dur-Mediante)
- **Pedal:** keins
- **Periode:** 8 Takte · `0:add9@4 2:m7@4 7:7@4 4:M@4 9:m@4 5:M@4 7:sus4@4 7:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 52 55 60 62  [E G C D] |
| 4 | 4 | `2:m7` | Dm7 | Moll mit kleiner Septime | 0,2,5,9 | D | 38 (D) ‖ 53 57 60 62  [F A C D] |
| 8 | 4 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 53 55 59 62  [F G B D] |
| 12 | 4 | `4:M` | E | Dur-Dreiklang | 4,8,11 | E | 40 (E) ‖ 52 56 59 64  [E A♭ B E] |
| 16 | 4 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | A | 33 (A) ‖ 52 57 60 64  [E A C E] |
| 20 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 29 (F) ‖ 53 57 60 65  [F A C F] |
| 24 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 67  [D G C G] |
| 28 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 50 55 59 67  [D G B G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: +1,+2,0,0; 2→3: 0,-2,-1,0; 3→4: -1,+1,0,+2; 4→5: 0,+1,+1,0; 5→6: +1,0,0,+1; 6→7: -3,-2,0,+2; 7→8: 0,0,-1,0; 8→1: +2,0,+1,-5
- **Begründung:** G7 löst sich nicht nach C, sondern nach E-Dur auf (gemeinsamer Ton B bzw. G→G♯): eine chromatisch umgelenkte Kadenz als Moment des Staunens; über a-Moll und F kehrt die Periode in die globale Tonart zurück.
- **Rhythmen:** R15 Harfenwelle, R37 Choral in Halben · **Texturprofil:** Hymnus und Erfüllung
- **Zeitlich kompatible Motive:** M01 Weite Quinte (6); M04 Hoffnungsantwort (7); M05 Abendlied am Fluss (4); M08 Sehnsuchtsbogen (0); M09 Fragende Sexte (0,4); M14 Sommerflug (1); M16 Kleinstadt-Pfiff (0,4); M17 Drachen im Wind (4) … (+7)
- **Morph-Nachbarn:** H66 Licht im Fenster (1→1, 0 HT, Morph); H50 Baumhaus (2→3, 0 HT, Morph); H68 Familienfest (1→1, 0 HT, Morph); H64 Heimkehr (1→8, 0 HT, Morph)
- **Quelle:** QA37 (Lehman 2013: CMCR in Kinderfilmen von Williams) · **Sicherheit:** B – Klasse belegt · **Stufe:** B – Erweiterung

### H68 · Familienfest

- **Profil:** AMERICANA · **Ausdruck:** Familienfest, Wiedersehen · **Kernauswahl-Priorität:** 2
- **XY:** X 0,86 · Y 0,70 · σ 0,105
- **System / Modus:** diatonisch · Dur mit Nebendominante zur VI, Sus-Dominante
- **Pedal:** keins
- **Periode:** 8 Takte · `0:add9@4 5:M@4 0:M/4@4 2:m7@4 0:M/7@4 4:7/8@4 9:m7@4 7:9sus4@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 50 52 55 60 62  [D E G C D] |
| 4 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 41 (F) ‖ 48 53 57 60 65  [C F A C F] |
| 8 | 4 | `0:M/4` | C/E | Dur-Dreiklang | 0,4,7 | E | 40 (E) ‖ 48 52 55 60 67  [C E G C G] |
| 12 | 4 | `2:m7` | Dm7 | Moll mit kleiner Septime | 0,2,5,9 | D | 38 (D) ‖ 48 50 53 60 69  [C D F C A] |
| 16 | 4 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | G | 31 (G) ‖ 48 52 55 60 67  [C E G C G] |
| 20 | 4 | `4:7/8` | E7/A♭ | Dominantseptakkord | 2,4,8,11 | A♭ | 32 (A♭) ‖ 47 52 56 62 64  [B E A♭ D E] |
| 24 | 4 | `9:m7` | Am7 | Moll mit kleiner Septime | 0,4,7,9 | A | 33 (A) ‖ 45 52 55 60 64  [A E G C E] |
| 28 | 4 | `7:9sus4` | G9sus4 | Quartvorhalt mit kleiner Septime und None (9sus4) | 0,2,5,7,9 | G | 31 (G) ‖ 45 50 55 60 65  [A D G C F] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,+1,+2,0,+3; 2→3: 0,-1,-2,0,+2; 3→4: 0,-2,-2,0,+2; 4→5: 0,+2,+2,0,-2; 5→6: -1,0,+1,+2,-3; 6→7: -2,0,-1,-2,0; 7→8: 0,-2,0,0,+1; 8→1: +5,+2,0,0,-3
- **Begründung:** Kadenz mit Terzbass und E7/G♯; der Schluss bleibt im 9sus4 offen, damit die Freude weiterläuft.
- **Rhythmen:** R28 Aufbruch-Achtel, R27 Besen-Puls · **Texturprofil:** Kleinstadt und Kinder
- **Zeitlich kompatible Motive:** M01 Weite Quinte (6,7); M04 Hoffnungsantwort (7); M05 Abendlied am Fluss (6); M07 Veranda-Antwort (6,7); M09 Fragende Sexte (0,2,4,6); M10 Warme Gegenstimme (6); M12 Klischee-Gegenstimme (6,7); M14 Sommerflug (3,7) … (+12)
- **Morph-Nachbarn:** H71 Erfüllung (8→2, 0 HT, Morph); H66 Licht im Fenster (1→1, 0 HT, Morph); H67 Staunende Ankunft (1→1, 0 HT, Morph); H64 Heimkehr (1→8, 0 HT, Morph)
- **Bedrohter Zwilling** (5>#5, 9>b9): leicht = 0:add9→{C,D,E,A♭} · 5:M→{D♭,F,A} · 0:M/4→{C,E,A♭} · 2:m7→{C,D,F,B♭} · 0:M/7→{C,E,G} · 4:7/8→{C,D,E,A♭} · 9:m7→{C,F,G,A} · 7:9sus4→{C,E♭,F,G,A}
- **Quelle:** eigene Ableitung · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## A20 · Triumph und Erfüllung

*Zentrum X 0,90 · Y 0,88 — Hoffnung, Triumph, große Erfüllung*

### H69 · Triumph

- **Profil:** AMERICANA · **Ausdruck:** Triumph, Sieg · **Kernauswahl-Priorität:** 1
- **XY:** X 0,90 · Y 0,88 · σ 0,138
- **System / Modus:** modal · ♭VII–IV–I, große Lage
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@4 10:M@4 5:M@4 0:M@4 10:M@4 5:M/9@4 7:sus4@4 7:7@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 52 55 60  [C E G C] |
| 4 | 4 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | B♭ | 34 (B♭) ‖ 46 53 58 62  [B♭ F B♭ D] |
| 8 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 29 (F) ‖ 48 53 57 60  [C F A C] |
| 12 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 48 52 55 60  [C E G C] |
| 16 | 4 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | B♭ | 34 (B♭) ‖ 46 53 58 62  [B♭ F B♭ D] |
| 20 | 4 | `5:M/9` | F/A | Dur-Dreiklang | 0,5,9 | A | 33 (A) ‖ 48 53 57 60  [C F A C] |
| 24 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 48 50 55 60  [C D G C] |
| 28 | 4 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 47 53 55 62  [B F G D] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,+1,+3,+2; 2→3: +2,0,-1,-2; 3→4: 0,-1,-2,0; 4→5: -2,+1,+3,+2; 5→6: +2,0,-1,-2; 6→7: 0,-3,-2,0; 7→8: -1,+3,0,+2; 8→1: +1,-1,0,-2
- **Begründung:** Die subtonale Kadenz ♭VII–IV–I als Siegesgeste; die Periode endet mit Quartvorhalt und Dominantseptakkord.
- **Rhythmen:** R39 Große Auflösung, R34 Blechruf · **Texturprofil:** Hymnus und Erfüllung
- **Zeitlich kompatible Motive:** M01 Weite Quinte (6); M04 Hoffnungsantwort (7); M09 Fragende Sexte (0,3); M16 Kleinstadt-Pfiff (0,3); M21 Ferne Trompete (0,3,6); M25 Aufbruchsruf (7); M27 Verzerrtes Kinderlied (0,3,6,7); M31 Gefahr (2,5)
- **Morph-Nachbarn:** H71 Erfüllung (8→3, 0 HT, Morph); H70 Hymne der Ebene (1→1, 0 HT, Morph); H68 Familienfest (1→3, 0 HT, Morph); H64 Heimkehr (1→1, 0 HT, Morph)
- **Quelle:** K11, QA23 (The Natural: aufsteigende Blechfanfare) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H70 · Hymne der Ebene

- **Profil:** AMERICANA · **Ausdruck:** Erfüllung, Gemeinschaft · **Kernauswahl-Priorität:** 2
- **XY:** X 0,84 · Y 0,94 · σ 0,160
- **System / Modus:** diatonisch · Choral-Tutti, Plagal-Amen
- **Pedal:** keins
- **Periode:** 8 Takte · `0:M@4 5:M/9@4 10:M@4 5:M@4 0:M/4@4 2:m7@4 7:sus4@2 7:M@2 5:add9/0@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | C | 36 (C) ‖ 43 52 55 60  [G E G C] |
| 4 | 4 | `5:M/9` | F/A | Dur-Dreiklang | 0,5,9 | A | 33 (A) ‖ 41 53 57 60  [F F A C] |
| 8 | 4 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | B♭ | 34 (B♭) ‖ 41 53 58 62  [F F B♭ D] |
| 12 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | F | 29 (F) ‖ 41 53 57 60  [F F A C] |
| 16 | 4 | `0:M/4` | C/E | Dur-Dreiklang | 0,4,7 | E | 40 (E) ‖ 43 52 55 60  [G E G C] |
| 20 | 4 | `2:m7` | Dm7 | Moll mit kleiner Septime | 0,2,5,9 | D | 38 (D) ‖ 41 50 57 60  [F D A C] |
| 24 | 2 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 43 50 55 60  [G D G C] |
| 26 | 2 | `7:M` | G | Dur-Dreiklang | 2,7,11 | G | 31 (G) ‖ 43 50 55 59  [G D G B] |
| 28 | 4 | `5:add9/0` | Fadd9/C | Dur mit hinzugefügter None | 0,5,7,9 | C | 36 (C) ‖ 45 53 55 60  [A F G C] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: -2,+1,+2,0; 2→3: 0,0,+1,+2; 3→4: 0,0,-1,-2; 4→5: +2,-1,-2,0; 5→6: -2,-2,+2,0; 6→7: +2,0,-2,0; 7→8: 0,0,0,-1; 8→9: +2,+3,0,+1; 9→1: -2,-1,0,0
- **Begründung:** Vollstimmiger Choral mit ♭VII als hellem Umweg; die Periode schließt mit Fadd9 über C als Amen.
- **Rhythmen:** R38 Choral in Vierteln, R39 Große Auflösung · **Texturprofil:** Hymnus und Erfüllung
- **Zeitlich kompatible Motive:** M04 Hoffnungsantwort (6); M09 Fragende Sexte (0,4); M14 Sommerflug (5); M16 Kleinstadt-Pfiff (0,4); M19 Lagerfeuer-Weise (0,4); M21 Ferne Trompete (4); M23 Heimkehr-Hymne (7); M24 Erfüllungsbogen (0,4) … (+4)
- **Morph-Nachbarn:** H69 Triumph (1→1, 0 HT, Morph); H71 Erfüllung (7→1, 0 HT, Morph); H62 Durchbruch (6→6, 0 HT, Morph); H68 Familienfest (6→4, 0 HT, Morph)
- **Quelle:** QA4/QA35 (Hymnenidiom), QA7 · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H71 · Erfüllung

- **Profil:** AMERICANA · **Ausdruck:** große Erfüllung, Tränen der Freude · **Kernauswahl-Priorität:** 2
- **XY:** X 0,96 · Y 0,80 · σ 0,138
- **System / Modus:** diatonisch · Dominant-Vorhalte → Tonika mit 6/9
- **Pedal:** keins
- **Periode:** 8 Takte · `7:sus4@4 7:9sus4@4 7:7@4 0:69@8 5:maj7@4 5:m6@4 0:add9@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | G | 31 (G) ‖ 50 55 60 62 67  [D G C D G] |
| 4 | 4 | `7:9sus4` | G9sus4 | Quartvorhalt mit kleiner Septime und None (9sus4) | 0,2,5,7,9 | G | 31 (G) ‖ 50 55 60 65 69  [D G C F A] |
| 8 | 4 | `7:7` | G7 | Dominantseptakkord | 2,5,7,11 | G | 31 (G) ‖ 50 55 59 65 67  [D G B F G] |
| 12 | 8 | `0:69` | C6/9 | Dur mit Sexte und None (6/9) | 0,2,4,7,9 | C | 36 (C) ‖ 50 55 60 64 69  [D G C E A] |
| 20 | 4 | `5:maj7` | Fmaj7 | Dur mit großer Septime | 0,4,5,9 | F | 41 (F) ‖ 48 53 60 64 69  [C F C E A] |
| 24 | 4 | `5:m6` | Fm6 | Moll mit großer Sexte | 0,2,5,8 | F | 41 (F) ‖ 48 53 60 62 68  [C F C D A♭] |
| 28 | 4 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | C | 36 (C) ‖ 48 52 60 62 67  [C E C D G] |

- **Stimmbewegung (HT je Oberstimme):** 1→2: 0,0,0,+3,+2; 2→3: 0,0,-1,0,-2; 3→4: 0,0,+1,-1,+2; 4→5: -2,-2,0,0,0; 5→6: 0,0,0,-2,-1; 6→7: 0,-1,0,0,-1; 7→1: +2,+3,0,0,0
- **Begründung:** Drei Stufen der Dominantspannung, Auflösung in C6/9, danach IV und iv als Nachhall.
- **Rhythmen:** R39 Große Auflösung, R15 Harfenwelle · **Texturprofil:** Hymnus und Erfüllung
- **Zeitlich kompatible Motive:** M01 Weite Quinte (0,1,3,7); M04 Hoffnungsantwort (0,2,3,7); M05 Abendlied am Fluss (4); M06 Veranda-Frage (3,7); M07 Veranda-Antwort (3); M08 Sehnsuchtsbogen (0,2); M09 Fragende Sexte (3,4,5,7); M10 Warme Gegenstimme (3) … (+16)
- **Morph-Nachbarn:** H69 Triumph (3→8, 0 HT, Morph); H68 Familienfest (2→8, 0 HT, Morph); H70 Hymne der Ebene (1→7, 0 HT, Morph); H66 Licht im Fenster (7→1, 0 HT, Morph)
- **Quelle:** K10, eigene Ableitung · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial
