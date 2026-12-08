# 03 · Harmonischer Materialkatalog

Stilprofil „Shore / Mittelerde“ · Phase 2 · 80 eigenständige, transponierbare Modelle.

## Lesehilfe

- **Tonzentrum = Offset 0.** Alle Grundtöne, Bässe und Voicings sind Halbtonabstände zum Tonzentrum. Akkordsymbole stehen beispielhaft in **C**.
- **Akkord-Code** `Grundton:Qualität[/Bass]` – z. B. `8:M/0` = Dur-Dreiklang auf ♭6 mit Bass auf dem Tonzentrum (in C: A♭/C). `CL[…]` = Cluster mit explizit genannter Tonmenge, `POLY[a+b]` = zwei Dreiklänge gleichzeitig.
- **Dauern** in Vierteln (4/4). **Periode** = Länge eines vollständigen Durchlaufs in Takten.
- **Voicing** als MIDI-Noten im Beispiel C (Offset 0 = MIDI 48): `Bass ‖ Oberstimmen`. Die Oktavbezeichnung ist DAW-abhängig; deshalb nur MIDI-Nummern.
- **Stimmbewegung** = Halbtonbewegung jeder Oberstimme beim Wechsel zum nächsten Akkord (letzter Wert: Rückkehr zum Periodenanfang).
- **Sicherheit:** B = Progressionsklasse durch Quelle belegt · A = eigene Analyse auf Grundlage belegter Merkmale · D = freie kompositorische Ableitung. Kein Modell ist ein Zitat; „belegt“ bezieht sich immer auf die Klasse, nie auf eine konkrete Filmpassage.
- **Stufe:** A = Grundmaterial für die erste spielbare Version · B = Erweiterung mit vorhandenen Verfahren · C = experimentell.

### Qualitätscodes

| Code | Intervalle über Grundton | Bedeutung |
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
| CL | explizite Tonmenge | Cluster (Tonmenge explizit) |
| POLY | zwei Dreiklänge | Polyakkord (zwei Dreiklänge explizit) |

**Unterscheidung verminderter Septakkorde (Korrektur zu Phase 1):** `o7` = vollverminderter Septakkord (0, 3, 6, 9 – kleine Terzen gestapelt, z. B. B°7 = B–D–F–A♭); `ø7` = halbverminderter Septakkord (0, 3, 6, 10 – verminderter Dreiklang plus kleine Septime, z. B. Dø7 = D–F–A♭–C). Beide kommen im Katalog getrennt vor.

## Übersicht

| ID | Name | Region | X | Y | System | Folge in C | Takte | Stufe | Sich. |
|---|---|---|---|---|---|---|---|---|---|
| H01 | Versunkene Halle | Verlorene Hallen | 0.08 | 0.04 | modal | C5 – Cm – A♭/C – Cm | 8 | A | A |
| H02 | Aschenatem | Verlorene Hallen | 0.04 | 0.08 | modal | Cm – D♭/C – Cm – B♭m/C | 8 | A | A |
| H03 | Leere Ebene | Verlorene Hallen | 0.16 | 0.02 | modal | C5 – Csus2 – C5 – Cm(add9) | 8 | A | D |
| H04 | Tarnhelm-Dämmer | Verlorene Hallen | 0.14 | 0.13 | chromatisch-mediantisch | Cm – A♭m – Cm – Em | 8 | A | B |
| H05 | Grabgesang | Verlorene Hallen | 0.22 | 0.09 | modal | Cm – Gm – A♭ – E♭/G – Gm | 8 | A | A |
| H06 | Verlassene Kapelle | Verlorene Hallen | 0.27 | 0.05 | diatonisch | Cm – Fm – B♭ – E♭ | 8 | A | A |
| H07 | Sumpflicht | Verlorene Hallen | 0.2 | 0.17 | chromatisch-mediantisch | Csus2 – F♯sus2 – Csus2 – Asus2 | 8 | B | D |
| H08 | Kleinterz-Rotation | Fremder Wald | 0.32 | 0.12 | chromatisch-mediantisch | Cm – Am – F♯m – E♭m | 8 | A | B |
| H09 | Hijaz-Bordun | Fremder Wald | 0.36 | 0.05 | modal | C – D♭/C – C – B♭m/C – C | 8 | A | B |
| H10 | Hexatonischer Zyklus | Fremder Wald | 0.42 | 0.18 | chromatisch-mediantisch | Cm – A♭ – A♭m – E – Em – C | 6 | A | B |
| H11 | Quartenturm | Fremder Wald | 0.4 | 0.07 | modal | C7sus4 – G7sus4/C – D7sus4/C – G7sus4/C | 8 | A | D |
| H12 | Moos und Stein | Fremder Wald | 0.3 | 0.21 | diatonisch | Cm(add9) – B♭sus2 – A♭maj7 – B♭sus2 | 8 | A | D |
| H13 | Terzlose Schwebe | Mythos-Schwebe | 0.48 | 0.04 | modal | Csus2 – Fsus2/C – B♭sus2/C – Csus4 – C5 | 8 | A | A |
| H14 | Necker-Würfel | Mythos-Schwebe | 0.52 | 0.12 | diatonisch | C/E – Em – C/E – Am/E | 8 | A | B |
| H15 | Nebelmediante | Mythos-Schwebe | 0.46 | 0.15 | chromatisch-mediantisch | Csus2 – A♭sus2 – Csus2 – Esus2 | 8 | A | D |
| H16 | Ferne Mediante | Elbenwehmut | 0.66 | 0.14 | chromatisch-mediantisch | C – E – C – A♭ | 8 | A | B |
| H17 | Sternenlicht über Ruinen | Elbenwehmut | 0.6 | 0.08 | chromatisch-mediantisch | Cmaj7 – E – Cmaj7 – A♭maj7/C | 8 | B | D |
| H18 | Abschiedsglanz | Elbenwehmut | 0.72 | 0.16 | modal | C – B♭ – Dø7 – C | 8 | A | B |
| H19 | Wehmütiger Abstieg | Elbenwehmut | 0.64 | 0.22 | diatonisch | Cadd9 – Em/B – Am – F – Fm | 8 | A | A |
| H20 | Lydische Lichtung | Elbenwehmut | 0.7 | 0.05 | modal | C – D/C – Cmaj7 – D/C | 8 | A | D |
| H21 | Mondlicht-Pedal | Elbenwehmut | 0.58 | 0.03 | diatonisch | Csus2 – Em/C – Am/C – F/C | 8 | A | A |
| H22 | Herdfeuer-Bordun | Herdfeuer | 0.9 | 0.05 | diatonisch | C – F/C – C – Cadd9 – Gsus4/C – G/C | 8 | A | B |
| H23 | Pentatonische Weide | Herdfeuer | 0.84 | 0.12 | diatonisch | Cadd9 – Am7 – D7sus4 – Cadd9 | 8 | A | A |
| H24 | Erinnerungsdämmerung | Herdfeuer | 0.76 | 0.07 | diatonisch | C – F/C – Fm/C – C – Cadd9 | 8 | A | B |
| H25 | Hobbit-Pastorale | Herdfeuer | 0.92 | 0.2 | diatonisch | C – G/B – Am – F – C/G – Dm7 – G | 6 | A | A |
| H26 | Kaminglut | Herdfeuer | 0.96 | 0.02 | diatonisch | C6 – Fadd9/C | 4 | A | D |
| H27 | Halbton-Sog | Lauernde Schatten | 0.14 | 0.24 | chromatisch-dissonant | Cm – Bm/C – Cm – C♯m/C – Cm | 8 | A | B |
| H28 | Schattenplagal | Lauernde Schatten | 0.2 | 0.34 | modal | Fm(add9)/C – Cm | 4 | A | A |
| H29 | Chromatische Innenstimme | Lauernde Schatten | 0.26 | 0.3 | diatonisch | Cm – Cm(maj7) – Cm7 – Cm6 | 4 | A | D |
| H30 | Ringgeister-Sekunden | Lauernde Schatten | 0.08 | 0.4 | modal | Cm(add9) – Fm(add9) – Cm(add9) – D♭sus2 | 4 | A | B |
| H31 | Verminderte Schlinge | Lauernde Schatten | 0.22 | 0.44 | diatonisch | Cm – B°7 – Cm – Dø7 – G | 4 | A | D |
| H32 | Edle Trauer | Würde und Klage | 0.37 | 0.3 | modal | Cm – F – E♭ – Gsus4 – Gm | 4 | A | A |
| H33 | Ruinenkönig | Würde und Klage | 0.33 | 0.26 | modal | Cm – A♭ – E♭ – Fm – Gm – Cm | 8 | A | B |
| H34 | Neapolitanische Klage | Würde und Klage | 0.29 | 0.38 | diatonisch | Cm – Fm – D♭/F – Cm/G – G – Cm | 8 | A | D |
| H35 | Grenzwacht-Quintsäulen | Würde und Klage | 0.34 | 0.47 | modal | C5 – B♭5 – A♭5 – B♭5 | 4 | A | B |
| H36 | Dorischer Horizont | Würde und Klage | 0.48 | 0.26 | modal | Cm – F | 4 | A | B |
| H37 | Sehnsuchtsweite | Weite Lande | 0.55 | 0.24 | diatonisch | Cm(add9) – A♭maj7 – E♭ – B♭sus4 – B♭ | 6 | A | D |
| H38 | Lydische Weite | Weite Lande | 0.7 | 0.31 | modal | C – D – Am – D/F♯ | 4 | A | D |
| H39 | Würdiges Ankommen | Weite Lande | 0.72 | 0.43 | modal | C – Am – A♭ – B♭ | 4 | A | B |
| H40 | Tritonus-Pendel | Weite Lande | 0.44 | 0.38 | chromatisch-mediantisch | C – F♯ | 4 | A | B |
| H41 | Hymnische Wärme | Aufbruch | 0.82 | 0.3 | diatonisch | C – Em – F – C/E – Dm7 – Gsus4 – G – C | 8 | A | A |
| H42 | Ländliches Kreisen | Aufbruch | 0.8 | 0.41 | modal | C – B♭ – F – C | 4 | A | B |
| H43 | Morgengrauen | Aufbruch | 0.67 | 0.45 | hybrid | Cm – F – Csus2 – C | 4 | A | D |
| H44 | Aufbruchsfanfare | Aufbruch | 0.84 | 0.54 | modal | C – B♭ – F – C – Gsus4 – G | 4 | A | A |
| H45 | Abgrund-Abstieg | Abgrund | 0.18 | 0.56 | modal | C5 – B♭5 – A♭5 – G5 – F♯–C (Tritonus) | 4 | A | A |
| H46 | Phrygische Drohung | Abgrund | 0.12 | 0.5 | modal | Cm – D♭ – A♭ – G° – D♭ | 4 | A | D |
| H47 | Wüstenzug | Abgrund | 0.3 | 0.54 | modal | C – Fm – D♭ – B♭m – C | 4 | A | B |
| H48 | Bedrohte Wacht | Abgrund | 0.24 | 0.63 | chromatisch-dissonant | Cm – F♯/C – Cm – Dø7/C | 4 | A | D |
| H49 | Dorischer Aufstieg | Entschlossenheit | 0.54 | 0.52 | modal | Cm – B♭ – E♭ – F | 4 | A | A |
| H50 | Äolischer Schub | Entschlossenheit | 0.46 | 0.62 | modal | A♭ – B♭ – Cm | 4 | A | B |
| H51 | Hoffnung im Moll | Entschlossenheit | 0.56 | 0.45 | hybrid | Cm – Fm – A♭ – B♭ – G | 4 | A | B |
| H52 | Fall und Erlösung | Entschlossenheit | 0.58 | 0.57 | hybrid | C – C+ – F – Cm – C | 4 | A | B |
| H53 | Edles Opfer | Entschlossenheit | 0.48 | 0.72 | diatonisch | Cm – A♭ – Fm – Gsus4 – G – Cm | 4 | A | D |
| H54 | Dur-Erlösung | Heroische Entwicklung | 0.66 | 0.62 | hybrid | Cm – C | 4 | A | B |
| H55 | Pantriadische Brücke | Heroische Entwicklung | 0.72 | 0.58 | chromatisch-mediantisch | C – E – A♭ – D | 4 | A | B |
| H56 | Ganztonbund | Heroische Entwicklung | 0.62 | 0.7 | chromatisch-mediantisch | C – D – E – F♯ – A♭ – B♭ | 3 | B | A |
| H57 | Gefährten-Sammlung | Heroische Entwicklung | 0.76 | 0.64 | modal | C – E♭ – F – G – C | 4 | A | B |
| H58 | Reiter im Morgenlicht | Heroische Entwicklung | 0.66 | 0.76 | modal | Cm – B♭ – F – C | 2 | A | B |
| H59 | Aufsteigender Bass zum Licht | Heroische Entwicklung | 0.8 | 0.7 | diatonisch | C – C/E – F – F/A – B♭ – G/B – C | 4 | A | D |
| H60 | Hammer-Wechsel | Maschine | 0.06 | 0.78 | chromatisch-dissonant | Cm – E♭m | 1 | A | A |
| H61 | Eisenschritt | Maschine | 0.1 | 0.7 | chromatisch-dissonant | C5 – D♭5 – C5 – B♭5 – B5 – C5 | 4 | A | D |
| H62 | Sekundmacht | Maschine | 0.04 | 0.92 | chromatisch-dissonant | Cluster{C D♭ E♭ G} – C♯m/C – Cluster{C D♭ E♭ G} | 4 | A | B |
| H63 | Dunkler Marsch | Maschine | 0.2 | 0.76 | diatonisch | Cm – A♭ – D♭ – G – Cm | 4 | A | D |
| H64 | Pedal-Pyramide | Übermacht | 0.26 | 0.7 | chromatisch-dissonant | Cluster{B♭}/C – Cluster{A♭ B♭}/C – Cluster{G A♭ B♭}/C – Cluster{F G A♭ B♭}/C – Cluster{E♭ F G A♭ B♭}/C – Cluster{D♭ E♭ F G A♭ B♭}/C | 4 | B | B |
| H65 | Untergang | Übermacht | 0.12 | 0.96 | chromatisch-dissonant | Cm – Bm/C – B♭m/C – Am/C | 2 | A | B |
| H66 | Bitonale Mauer | Übermacht | 0.24 | 0.86 | chromatisch-dissonant | Poly(F♯ über Cm) – Poly(G über C♯m) | 4 | B | D |
| H67 | Belagerung | Übermacht | 0.32 | 0.9 | modal | Cm – F♯°/C – D♭/C – Cm | 2 | A | D |
| H68 | Verzweifelter Widerstand | Konflikt | 0.44 | 0.84 | hybrid | Cm – F – A♭ – G | 2 | A | D |
| H69 | Wende (Konvergenz) | Konflikt | 0.56 | 0.88 | chromatisch-mediantisch | Cm – E – Am – C | 4 | A | B |
| H70 | Sieg mit Narben | Konflikt | 0.7 | 0.86 | hybrid | C – E♭ – Fm – C | 4 | A | A |
| H71 | Äolische Krönung | Triumph | 0.9 | 0.9 | modal | A♭ – B♭ – C – F – C | 4 | A | B |
| H72 | Lichtdurchbruch | Triumph | 0.86 | 0.8 | chromatisch-mediantisch | C – E – Am – F – G | 4 | A | D |
| H73 | Triumph-Mediante | Triumph | 0.96 | 0.96 | chromatisch-mediantisch | C – A – F – C | 4 | A | B |
| H74 | Krönungsglocken | Triumph | 0.94 | 0.74 | modal | Cadd9 – D/C – Cadd9 – G/C | 4 | A | D |
| H75 | Einsamer Wanderer | Verlorene Hallen | 0.24 | 0.12 | modal | Cm – Dm/F – Cm/E♭ – F/C | 8 | A | D |
| H76 | Nebelhorn | Fremder Wald | 0.26 | 0.11 | modal | C5 – E♭/B♭ – A♭/C – B♭5 | 8 | A | D |
| H77 | Lauernde Stille | Lauernde Schatten | 0.1 | 0.2 | chromatisch-dissonant | Cm – Cm(add9) – A♭/C – Cm | 8 | A | D |
| H78 | Ahnung | Lauernde Schatten | 0.22 | 0.26 | diatonisch | Cm – Csus4 – A♭ – Gsus4 – Gm | 4 | A | D |
| H79 | Trotzige Wacht | Entschlossenheit | 0.4 | 0.58 | modal | C5 – Cm – B♭5 – B♭ – A♭5 – A♭ – G5 – Gm | 4 | A | D |
| H80 | Weite der Reiter | Entschlossenheit | 0.6 | 0.66 | modal | Cm – F – Dm/F – Gsus4 – Gm | 4 | A | B |

## L01 · Verlorene Hallen

*Zentrum X 0.10 · Y 0.07 — Trauer, Ruinen, dunkle Stille, Einsamkeit*

### H01 · Versunkene Halle

- **Ausdruck:** Trauer, verlorene Welt
- **XY:** X 0.08 · Y 0.04 · Einflussradius σ 0.076
- **Harmoniesystem / Modus:** modal · äolisch über Bordun
- **Pedal:** 0 (C), 7 (G) · MIDI 36, 43
- **Periode:** 8 Takte 4/4 · Folge: `0:5@8 0:m@8 8:M/0@8 0:m@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:5` | C5 | terzloser Quintklang | 0,7 | 0 (C) | 36 (C) ‖ 48 55 60 67  [C G C G] |
| 8 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 55 63 67  [C G E♭ G] |
| 16 | 8 | `8:M/0` | A♭/C | Dur-Dreiklang | 0,3,8 | 0 (C) | 36 (C) ‖ 48 56 63 68  [C A♭ E♭ A♭] |
| 24 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 55 63 67  [C G E♭ G] |

- **Stimmbewegung:** 1→2: 0,0,+3,0 (Σ 3); 2→3: 0,+1,0,+1 (Σ 2); 3→4: 0,-1,0,-1 (Σ 2); 4→1: 0,0,-3,0 (Σ 3)
- **Begründung:** Terzloser Beginn, Terz tritt erst im 2. Feld ein; ♭VI über Pedal reibt mit der gehaltenen Quinte (Halbton A♭–G).
- **Rhythmische Begleitung:** R01 Atemfläche, R03 Liegender Bass, R18 Ferne Störung · Texturprofil T_still (Atmende Stille)
- **Morph-Nachbarn (berechnet):** H02 Aschenatem (Akkord 2→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H04 Tarnhelm-Dämmer (Akkord 2→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H03 Leere Ebene (Akkord 1→1, Distanz 0 HT, 2 gemeinsame Töne → Morph); H05 Grabgesang (Akkord 2→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q2 (offene Harmonien, Moria), Q6 (Pedalstatik) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H02 · Aschenatem

- **Ausdruck:** Unheil in Ruhe, Leere
- **XY:** X 0.04 · Y 0.08 · Einflussradius σ 0.094
- **Harmoniesystem / Modus:** modal · phrygisch über Pedal
- **Pedal:** 0 (C) · MIDI 36
- **Periode:** 8 Takte 4/4 · Folge: `0:m@8 1:M/0@8 0:m@8 10:m/0@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 51 55 60  [C E♭ G C] |
| 8 | 8 | `1:M/0` | D♭/C | Dur-Dreiklang | 1,5,8 | 0 (C) | 36 (C) ‖ 49 53 56 61  [D♭ F A♭ D♭] |
| 16 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 51 55 60  [C E♭ G C] |
| 24 | 8 | `10:m/0` | B♭m/C | Moll-Dreiklang | 1,5,10 | 0 (C) | 36 (C) ‖ 46 49 53 58  [B♭ D♭ F B♭] |

- **Stimmbewegung:** 1→2: +1,+2,+1,+1 (Σ 5); 2→3: -1,-2,-1,-1 (Σ 5); 3→4: -2,-2,-2,-2 (Σ 8); 4→1: +2,+2,+2,+2 (Σ 8)
- **Begründung:** Phrygische ♭II über Tonika-Pedal: große Septime zum Bass als dunkle, aber leise Farbe.
- **Rhythmische Begleitung:** R01 Atemfläche, R03 Liegender Bass · Texturprofil T_still (Atmende Stille)
- **Morph-Nachbarn (berechnet):** H01 Versunkene Halle (Akkord 1→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H04 Tarnhelm-Dämmer (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H77 Lauernde Stille (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H05 Grabgesang (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q4 (secundal/close-spaced harmonies als Bedrohungsfarbe), eigene Analyse · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H03 · Leere Ebene

- **Ausdruck:** Einsamkeit, Weite ohne Trost
- **XY:** X 0.16 · Y 0.02 · Einflussradius σ 0.078
- **Harmoniesystem / Modus:** modal · offen (Grundton-Zentrum ohne feste Terz)
- **Pedal:** 0 (C) · MIDI 36
- **Periode:** 8 Takte 4/4 · Folge: `0:5@8 0:sus2@8 0:5@8 0:madd9@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:5` | C5 | terzloser Quintklang | 0,7 | 0 (C) | 36 (C) ‖ 48 55 60 67  [C G C G] |
| 8 | 8 | `0:sus2` | Csus2 | Sekundvorhalt-Klang (sus2) | 0,2,7 | 0 (C) | 36 (C) ‖ 48 55 62 67  [C G D G] |
| 16 | 8 | `0:5` | C5 | terzloser Quintklang | 0,7 | 0 (C) | 36 (C) ‖ 48 55 60 67  [C G C G] |
| 24 | 8 | `0:madd9` | Cm(add9) | Moll mit hinzugefügter None | 0,2,3,7 | 0 (C) | 36 (C) ‖ 50 55 60 63  [D G C E♭] |

- **Stimmbewegung:** 1→2: 0,0,+2,0 (Σ 2); 2→3: 0,0,-2,0 (Σ 2); 3→4: +2,0,0,-4 (Σ 6); 4→1: -2,0,0,+4 (Σ 6)
- **Begründung:** Nahezu statisch, aber jede 2 Takte ändert sich eine Farbstimme (None kommt, geht, Moll-Terz erscheint zuletzt).
- **Rhythmische Begleitung:** R01 Atemfläche, R03 Liegender Bass, R13 Glockenschläge · Texturprofil T_still (Atmende Stille)
- **Morph-Nachbarn (berechnet):** H01 Versunkene Halle (Akkord 1→1, Distanz 0 HT, 2 gemeinsame Töne → Morph); H07 Sumpflicht (Akkord 2→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H77 Lauernde Stille (Akkord 4→2, Distanz 0 HT, 4 gemeinsame Töne → Morph); H76 Nebelhorn (Akkord 1→1, Distanz 0 HT, 2 gemeinsame Töne → Morph)
- **Quellenbezug:** Q2 (open fourths and fifths) · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H04 · Tarnhelm-Dämmer

- **Ausdruck:** Unheimlichkeit, Fluch
- **XY:** X 0.14 · Y 0.13 · Einflussradius σ 0.063
- **Harmoniesystem / Modus:** chromatisch-mediantisch · Moll-Moll-Großterzbeziehung
- **Pedal:** keins
- **Periode:** 8 Takte 4/4 · Folge: `0:m@8 8:m@8 0:m@8 4:m@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| 8 | 8 | `8:m` | A♭m | Moll-Dreiklang | 3,8,11 | 8 (A♭) | 32 (A♭) ‖ 47 56 59 63  [B A♭ B E♭] |
| 16 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| 24 | 8 | `4:m` | Em | Moll-Dreiklang | 4,7,11 | 4 (E) | 40 (E) ‖ 47 55 59 64  [B G B E] |

- **Stimmbewegung:** 1→2: -1,+1,-1,0 (Σ 3); 2→3: +1,-1,+1,0 (Σ 3); 3→4: -1,0,-1,+1 (Σ 3); 4→1: +1,0,+1,-1 (Σ 3)
- **Begründung:** Zwei Moll-Dreiklänge im Großterzabstand teilen einen Ton; zwei Stimmen bewegen sich im Halbton.
- **Rhythmische Begleitung:** R01 Atemfläche, R18 Ferne Störung · Texturprofil T_mystisch (Schwebende Mystik)
- **Morph-Nachbarn (berechnet):** H77 Lauernde Stille (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H05 Grabgesang (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H75 Einsamer Wanderer (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H01 Versunkene Halle (Akkord 1→2, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q5 Kap. 6, Q8, Q11 (Tarnhelm-Klasse) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H05 · Grabgesang

- **Ausdruck:** Trauer, Abschied von Toten
- **XY:** X 0.22 · Y 0.09 · Einflussradius σ 0.060
- **Harmoniesystem / Modus:** modal · äolisch mit Moll-v
- **Pedal:** keins
- **Periode:** 8 Takte 4/4 · Folge: `0:m@8 7:m@8 8:M@8 3:M/7@4 7:m@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| 8 | 8 | `7:m` | Gm | Moll-Dreiklang | 2,7,10 | 7 (G) | 31 (G) ‖ 50 55 58 62  [D G B♭ D] |
| 16 | 8 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | 8 (A♭) | 32 (A♭) ‖ 51 56 60 63  [E♭ A♭ C E♭] |
| 24 | 4 | `3:M/7` | E♭/G | Dur-Dreiklang | 3,7,10 | 7 (G) | 31 (G) ‖ 51 55 58 63  [E♭ G B♭ E♭] |
| 28 | 4 | `7:m` | Gm | Moll-Dreiklang | 2,7,10 | 7 (G) | 31 (G) ‖ 50 55 58 62  [D G B♭ D] |

- **Stimmbewegung:** 1→2: +2,0,-2,-1 (Σ 5); 2→3: +1,+1,+2,+1 (Σ 5); 3→4: 0,-1,-2,0 (Σ 3); 4→5: -1,0,0,-1 (Σ 2); 5→1: -2,0,+2,+1 (Σ 5)
- **Begründung:** Moll-v statt Dominante vermeidet Leitton (archaisch); E♭/G hält den Bass auf G.
- **Rhythmische Begleitung:** R01 Atemfläche, R05 Wandernder Bass, R19 Prozession · Texturprofil T_lyrisch (Lyrische Begleitung)
- **Morph-Nachbarn (berechnet):** H75 Einsamer Wanderer (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H76 Nebelhorn (Akkord 3→3, Distanz 0 HT, 3 gemeinsame Töne → Morph); H06 Verlassene Kapelle (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H04 Tarnhelm-Dämmer (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q1 (Menschen = äolisch/dorisch) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H06 · Verlassene Kapelle

- **Ausdruck:** Melancholie, Erinnerung an Größe
- **XY:** X 0.27 · Y 0.05 · Einflussradius σ 0.060
- **Harmoniesystem / Modus:** diatonisch · natürliches Moll
- **Pedal:** keins
- **Periode:** 8 Takte 4/4 · Folge: `0:m@8 5:m@8 10:M@8 3:M@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| 8 | 8 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | 5 (F) | 41 (F) ‖ 48 56 60 65  [C A♭ C F] |
| 16 | 8 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | 10 (B♭) | 34 (B♭) ‖ 46 58 62 65  [B♭ B♭ D F] |
| 24 | 8 | `3:M` | E♭ | Dur-Dreiklang | 3,7,10 | 3 (E♭) | 39 (E♭) ‖ 46 58 63 67  [B♭ B♭ E♭ G] |

- **Stimmbewegung:** 1→2: 0,+1,0,+2 (Σ 3); 2→3: -2,+2,+2,0 (Σ 6); 3→4: 0,0,+1,+2 (Σ 3); 4→1: +2,-3,-3,-4 (Σ 12)
- **Begründung:** Rein diatonisch und dunkel: zeigt, dass Diatonik nicht automatisch hell ist (X-Achse entkoppelt).
- **Rhythmische Begleitung:** R01 Atemfläche, R11 Hymnenpuls · Texturprofil T_lyrisch (Lyrische Begleitung)
- **Morph-Nachbarn (berechnet):** H76 Nebelhorn (Akkord 4→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H05 Grabgesang (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H75 Einsamer Wanderer (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H08 Kleinterz-Rotation (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** eigene Analyse; Q1 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H07 · Sumpflicht

- **Ausdruck:** Verlorene Seelen, Irrlichter
- **XY:** X 0.20 · Y 0.17 · Einflussradius σ 0.060
- **Harmoniesystem / Modus:** chromatisch-mediantisch · Tritonus-Achse, terzlos
- **Pedal:** keins
- **Periode:** 8 Takte 4/4 · Folge: `0:sus2@8 6:sus2@8 0:sus2@8 9:sus2@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:sus2` | Csus2 | Sekundvorhalt-Klang (sus2) | 0,2,7 | 0 (C) | 36 (C) ‖ 50 55 60 67  [D G C G] |
| 8 | 8 | `6:sus2` | F♯sus2 | Sekundvorhalt-Klang (sus2) | 1,6,8 | 6 (F♯) | 30 (F♯) ‖ 49 54 61 68  [D♭ F♯ D♭ A♭] |
| 16 | 8 | `0:sus2` | Csus2 | Sekundvorhalt-Klang (sus2) | 0,2,7 | 0 (C) | 36 (C) ‖ 48 55 62 67  [C G D G] |
| 24 | 8 | `9:sus2` | Asus2 | Sekundvorhalt-Klang (sus2) | 4,9,11 | 9 (A) | 33 (A) ‖ 47 57 64 69  [B A E A] |

- **Stimmbewegung:** 1→2: -1,-1,+1,+1 (Σ 4); 2→3: -1,+1,+1,-1 (Σ 4); 3→4: -1,+2,+2,+2 (Σ 7); 4→1: +3,-2,-4,-2 (Σ 11)
- **Begründung:** Terzlose Klänge im Tritonus- und Kleinterzabstand: unbestimmt, gespenstisch, ohne Dissonanzschärfe.
- **Rhythmische Begleitung:** R01 Atemfläche, R16 Harfen-Tupfer · Texturprofil T_mystisch (Schwebende Mystik)
- **Morph-Nachbarn (berechnet):** H78 Ahnung (Akkord 1→4, Distanz 0 HT, 3 gemeinsame Töne → Morph); H03 Leere Ebene (Akkord 1→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H75 Einsamer Wanderer (Akkord 1→1, Distanz 1 HT, 2 gemeinsame Töne → Morph); H04 Tarnhelm-Dämmer (Akkord 1→1, Distanz 1 HT, 2 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung aus Q1 (Kleinterz-Achsen) und Q2 (offene Klänge) · **Sicherheit:** D – freie Ableitung · **Stufe:** B – Erweiterung

### H75 · Einsamer Wanderer

- **Ausdruck:** Einsamkeit, Weg ohne Ziel
- **XY:** X 0.24 · Y 0.12 · Einflussradius σ 0.060
- **Harmoniesystem / Modus:** modal · dorisch, sehr langsam
- **Pedal:** keins
- **Periode:** 8 Takte 4/4 · Folge: `0:m@8 2:m/5@8 0:m/3@8 5:M/0@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 8 | 8 | `2:m/5` | Dm/F | Moll-Dreiklang | 2,5,9 | 5 (F) | 41 (F) ‖ 50 53 62 69  [D F D A] |
| 16 | 8 | `0:m/3` | Cm/E♭ | Moll-Dreiklang | 0,3,7 | 3 (E♭) | 39 (E♭) ‖ 48 55 63 67  [C G E♭ G] |
| 24 | 8 | `5:M/0` | F/C | Dur-Dreiklang | 0,5,9 | 0 (C) | 36 (C) ‖ 48 53 65 69  [C F F A] |

- **Stimmbewegung:** 1→2: -1,-2,+2,+2 (Σ 7); 2→3: -2,+2,+1,-2 (Σ 7); 3→4: 0,-2,+2,+2 (Σ 6); 4→1: +3,+2,-5,-2 (Σ 12)
- **Begründung:** Dorische ii mit Terzbass, Moll-Tonika mit Terzbass, Dur-IV über Grundton; Bass wandert C–F–E♭–C.
- **Rhythmische Begleitung:** R01 Atemfläche, R05 Wandernder Bass · Texturprofil T_lyrisch (Lyrische Begleitung)
- **Morph-Nachbarn (berechnet):** H05 Grabgesang (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H06 Verlassene Kapelle (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H08 Kleinterz-Rotation (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H04 Tarnhelm-Dämmer (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung aus Q1 · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

## L02 · Fremder Wald

*Zentrum X 0.33 · Y 0.10 — Mystik, Fremdheit, alte Magie*

### H08 · Kleinterz-Rotation

- **Ausdruck:** Mystik, Fremdheit
- **XY:** X 0.32 · Y 0.12 · Einflussradius σ 0.060
- **Harmoniesystem / Modus:** chromatisch-mediantisch · Kleinterzzyklus (oktatonisch nah)
- **Pedal:** keins
- **Periode:** 8 Takte 4/4 · Folge: `0:m@8 9:m@8 6:m@8 3:m@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 8 | 8 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | 9 (A) | 33 (A) ‖ 52 57 60 69  [E A C A] |
| 16 | 8 | `6:m` | F♯m | Moll-Dreiklang | 1,6,9 | 6 (F♯) | 30 (F♯) ‖ 54 57 61 69  [F♯ A D♭ A] |
| 24 | 8 | `3:m` | E♭m | Moll-Dreiklang | 3,6,10 | 3 (E♭) | 39 (E♭) ‖ 54 58 63 70  [F♯ B♭ E♭ B♭] |

- **Stimmbewegung:** 1→2: +1,+2,0,+2 (Σ 5); 2→3: +2,0,+1,0 (Σ 3); 3→4: 0,+1,+2,+1 (Σ 4); 4→1: -3,-3,-3,-3 (Σ 12)
- **Begründung:** Moll-Dreiklänge im Kleinterzabstand abwärts; je Wechsel ein gemeinsamer Ton.
- **Rhythmische Begleitung:** R01 Atemfläche, R32 Hemiolen-Trommel (3er-Zyklus) · Texturprofil T_mystisch (Schwebende Mystik)
- **Morph-Nachbarn (berechnet):** H75 Einsamer Wanderer (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H06 Verlassene Kapelle (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H05 Grabgesang (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H10 Hexatonischer Zyklus (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q1 (Lothlórien-Kleinterzen) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H09 · Hijaz-Bordun

- **Ausdruck:** alte Fremde, entrückte Trauer
- **XY:** X 0.36 · Y 0.05 · Einflussradius σ 0.063
- **Harmoniesystem / Modus:** modal · Hijaz (1 ♭2 3 4 5 ♭6 ♭7)
- **Pedal:** 0 (C), 7 (G) · MIDI 36, 43
- **Periode:** 8 Takte 4/4 · Folge: `0:M@8 1:M/0@4 0:M@4 10:m/0@8 0:M@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 8 | 4 | `1:M/0` | D♭/C | Dur-Dreiklang | 1,5,8 | 0 (C) | 36 (C) ‖ 53 56 61 68  [F A♭ D♭ A♭] |
| 12 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 16 | 8 | `10:m/0` | B♭m/C | Moll-Dreiklang | 1,5,10 | 0 (C) | 36 (C) ‖ 53 58 61 65  [F B♭ D♭ F] |
| 24 | 8 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |

- **Stimmbewegung:** 1→2: +1,+1,+1,+1 (Σ 4); 2→3: -1,-1,-1,-1 (Σ 4); 3→4: +1,+3,+1,-2 (Σ 7); 4→5: -1,-3,-1,+2 (Σ 7); 5→1: 0,0,0,0 (Σ 0)
- **Begründung:** Dur-Tonika mit ♭II und ♭vii über Quint-Bordun; die Farbe entsteht durch die übermäßige Sekunde ♭2–3.
- **Rhythmische Begleitung:** R01 Atemfläche, R03 Liegender Bass, R16 Harfen-Tupfer · Texturprofil T_mystisch (Schwebende Mystik)
- **Morph-Nachbarn (berechnet):** H10 Hexatonischer Zyklus (Akkord 1→6, Distanz 0 HT, 3 gemeinsame Töne → Morph); H14 Necker-Würfel (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H08 Kleinterz-Rotation (Akkord 1→1, Distanz 1 HT, 2 gemeinsame Töne → Morph); H06 Verlassene Kapelle (Akkord 1→1, Distanz 1 HT, 2 gemeinsame Töne → Morph)
- **Quellenbezug:** Q2 (FOTR CR D3/T2: adaptiertes Maqam Hijaz über Bordun) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H10 · Hexatonischer Zyklus

- **Ausdruck:** Verzauberung, Zwielicht
- **XY:** X 0.42 · Y 0.18 · Einflussradius σ 0.078
- **Harmoniesystem / Modus:** chromatisch-mediantisch · hexatonisch (Neo-Riemann L/P)
- **Pedal:** keins
- **Periode:** 6 Takte 4/4 · Folge: `0:m@4 8:M@4 8:m@4 4:M@4 4:m@4 0:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 4 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | 8 (A♭) | 32 (A♭) ‖ 51 56 60 68  [E♭ A♭ C A♭] |
| 8 | 4 | `8:m` | A♭m | Moll-Dreiklang | 3,8,11 | 8 (A♭) | 32 (A♭) ‖ 51 56 59 68  [E♭ A♭ B A♭] |
| 12 | 4 | `4:M` | E | Dur-Dreiklang | 4,8,11 | 4 (E) | 40 (E) ‖ 52 56 59 68  [E A♭ B A♭] |
| 16 | 4 | `4:m` | Em | Moll-Dreiklang | 4,7,11 | 4 (E) | 40 (E) ‖ 52 55 59 67  [E G B G] |
| 20 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |

- **Stimmbewegung:** 1→2: 0,+1,0,+1 (Σ 2); 2→3: 0,0,-1,0 (Σ 1); 3→4: +1,0,0,0 (Σ 1); 4→5: 0,-1,0,-1 (Σ 2); 5→6: 0,0,+1,0 (Σ 1); 6→1: -1,0,0,0 (Σ 1)
- **Begründung:** Vollständiger hexatonischer Zyklus; jeder Schritt bewegt genau eine Stimme um einen Halbton.
- **Rhythmische Begleitung:** R14 Langsame Wellenarpeggien, R01 Atemfläche · Texturprofil T_mystisch (Schwebende Mystik)
- **Morph-Nachbarn (berechnet):** H36 Dorischer Horizont (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H08 Kleinterz-Rotation (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H14 Necker-Würfel (Akkord 5→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H33 Ruinenkönig (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q6 (Pantriadik/Wunder), Neo-Riemann-Analyse (eigene) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H11 · Quartenturm

- **Ausdruck:** archaische Magie, Stein
- **XY:** X 0.40 · Y 0.07 · Einflussradius σ 0.066
- **Harmoniesystem / Modus:** modal · quartal über Pedal
- **Pedal:** 0 (C) · MIDI 36
- **Periode:** 8 Takte 4/4 · Folge: `0:7sus4@8 7:7sus4/0@8 2:7sus4/0@8 7:7sus4/0@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:7sus4` | C7sus4 | Quartvorhalt mit kleiner Septime | 0,5,7,10 | 0 (C) | 36 (C) ‖ 55 60 65 70  [G C F B♭] |
| 8 | 8 | `7:7sus4/0` | G7sus4/C | Quartvorhalt mit kleiner Septime | 0,2,5,7 | 0 (C) | 36 (C) ‖ 50 55 60 65  [D G C F] |
| 16 | 8 | `2:7sus4/0` | D7sus4/C | Quartvorhalt mit kleiner Septime | 0,2,7,9 | 0 (C) | 36 (C) ‖ 45 50 55 60  [A D G C] |
| 24 | 8 | `7:7sus4/0` | G7sus4/C | Quartvorhalt mit kleiner Septime | 0,2,5,7 | 0 (C) | 36 (C) ‖ 50 55 60 65  [D G C F] |

- **Stimmbewegung:** 1→2: -5,-5,-5,-5 (Σ 20); 2→3: -5,-5,-5,-5 (Σ 20); 3→4: +5,+5,+5,+5 (Σ 20); 4→1: +5,+5,+5,+5 (Σ 20)
- **Begründung:** Reine Quartenstapel wandern über Pedal; keine Terzen, keine Leittöne.
- **Rhythmische Begleitung:** R01 Atemfläche, R13 Glockenschläge · Texturprofil T_still (Atmende Stille)
- **Morph-Nachbarn (berechnet):** H13 Terzlose Schwebe (Akkord 1→2, Distanz 2 HT, 3 gemeinsame Töne → Morph); H15 Nebelmediante (Akkord 2→1, Distanz 2 HT, 3 gemeinsame Töne → Morph); H09 Hijaz-Bordun (Akkord 1→1, Distanz 3 HT, 2 gemeinsame Töne → Morph); H12 Moos und Stein (Akkord 1→2, Distanz 2 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q2 (offene Quarten/Quinten), freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H12 · Moos und Stein

- **Ausdruck:** Natur in Dunkelheit, alter Wald
- **XY:** X 0.30 · Y 0.21 · Einflussradius σ 0.066
- **Harmoniesystem / Modus:** diatonisch · äolisch mit Farbtönen
- **Pedal:** keins
- **Periode:** 8 Takte 4/4 · Folge: `0:madd9@8 10:sus2@8 8:maj7@8 10:sus2@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:madd9` | Cm(add9) | Moll mit hinzugefügter None | 0,2,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 62  [E♭ G C D] |
| 8 | 8 | `10:sus2` | B♭sus2 | Sekundvorhalt-Klang (sus2) | 0,5,10 | 10 (B♭) | 34 (B♭) ‖ 53 58 60 65  [F B♭ C F] |
| 16 | 8 | `8:maj7` | A♭maj7 | Dur mit großer Septime | 0,3,7,8 | 8 (A♭) | 32 (A♭) ‖ 51 56 60 67  [E♭ A♭ C G] |
| 24 | 8 | `10:sus2` | B♭sus2 | Sekundvorhalt-Klang (sus2) | 0,5,10 | 10 (B♭) | 34 (B♭) ‖ 53 58 60 65  [F B♭ C F] |

- **Stimmbewegung:** 1→2: +2,+3,0,+3 (Σ 8); 2→3: -2,-2,0,+2 (Σ 6); 3→4: +2,+2,0,-2 (Σ 6); 4→1: -2,-3,0,-3 (Σ 8)
- **Begründung:** Diatonische Stufen mit Nonen/Septimen; Sus-Klang auf ♭VII hält die Mehrdeutigkeit.
- **Rhythmische Begleitung:** R14 Langsame Wellenarpeggien, R16 Harfen-Tupfer · Texturprofil T_mystisch (Schwebende Mystik)
- **Morph-Nachbarn (berechnet):** H33 Ruinenkönig (Akkord 1→1, Distanz 1 HT, 3 gemeinsame Töne → Morph); H77 Lauernde Stille (Akkord 1→2, Distanz 0 HT, 4 gemeinsame Töne → Morph); H08 Kleinterz-Rotation (Akkord 1→1, Distanz 1 HT, 3 gemeinsame Töne → Morph); H78 Ahnung (Akkord 1→1, Distanz 1 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** eigene Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H76 · Nebelhorn

- **Ausdruck:** Ferne Rufe, verborgene Gefahr
- **XY:** X 0.26 · Y 0.11 · Einflussradius σ 0.060
- **Harmoniesystem / Modus:** modal · äolisch, Hornquinten
- **Pedal:** keins
- **Periode:** 8 Takte 4/4 · Folge: `0:5@8 3:M/10@8 8:M/0@8 10:5@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:5` | C5 | terzloser Quintklang | 0,7 | 0 (C) | 36 (C) ‖ 48 55 60 67  [C G C G] |
| 8 | 8 | `3:M/10` | E♭/B♭ | Dur-Dreiklang | 3,7,10 | 10 (B♭) | 34 (B♭) ‖ 46 55 63 67  [B♭ G E♭ G] |
| 16 | 8 | `8:M/0` | A♭/C | Dur-Dreiklang | 0,3,8 | 0 (C) | 36 (C) ‖ 48 56 63 68  [C A♭ E♭ A♭] |
| 24 | 8 | `10:5` | B♭5 | terzloser Quintklang | 5,10 | 10 (B♭) | 34 (B♭) ‖ 46 53 65 70  [B♭ F F B♭] |

- **Stimmbewegung:** 1→2: -2,0,+3,0 (Σ 5); 2→3: +2,+1,0,+1 (Σ 4); 3→4: -2,-3,+2,+2 (Σ 9); 4→1: +2,+2,-5,-3 (Σ 12)
- **Begründung:** Terzlose Rahmenklänge, dazwischen Dur-Klänge auf Nebenbässen.
- **Rhythmische Begleitung:** R01 Atemfläche, R13 Glockenschläge · Texturprofil T_still (Atmende Stille)
- **Morph-Nachbarn (berechnet):** H05 Grabgesang (Akkord 2→4, Distanz 0 HT, 3 gemeinsame Töne → Morph); H06 Verlassene Kapelle (Akkord 2→4, Distanz 0 HT, 3 gemeinsame Töne → Morph); H75 Einsamer Wanderer (Akkord 3→1, Distanz 1 HT, 2 gemeinsame Töne → Morph); H78 Ahnung (Akkord 3→3, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

## L03 · Mythos-Schwebe

*Zentrum X 0.50 · Y 0.08 — Geheimnis, Archaik, harmonische Schwebe*

### H13 · Terzlose Schwebe

- **Ausdruck:** neutrales Mythos, Erwartung
- **XY:** X 0.48 · Y 0.04 · Einflussradius σ 0.070
- **Harmoniesystem / Modus:** modal · mixolydisch/dorisch offen
- **Pedal:** 0 (C) · MIDI 36
- **Periode:** 8 Takte 4/4 · Folge: `0:sus2@8 5:sus2/0@8 10:sus2/0@8 0:sus4@4 0:5@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:sus2` | Csus2 | Sekundvorhalt-Klang (sus2) | 0,2,7 | 0 (C) | 36 (C) ‖ 48 60 62 67  [C C D G] |
| 8 | 8 | `5:sus2/0` | Fsus2/C | Sekundvorhalt-Klang (sus2) | 0,5,7 | 0 (C) | 36 (C) ‖ 48 60 65 67  [C C F G] |
| 16 | 8 | `10:sus2/0` | B♭sus2/C | Sekundvorhalt-Klang (sus2) | 0,5,10 | 0 (C) | 36 (C) ‖ 48 60 65 70  [C C F B♭] |
| 24 | 4 | `0:sus4` | Csus4 | Quartvorhalt-Klang (sus4) | 0,5,7 | 0 (C) | 36 (C) ‖ 48 60 65 67  [C C F G] |
| 28 | 4 | `0:5` | C5 | terzloser Quintklang | 0,7 | 0 (C) | 36 (C) ‖ 48 60 67 72  [C C G C] |

- **Stimmbewegung:** 1→2: 0,0,+3,0 (Σ 3); 2→3: 0,0,0,+3 (Σ 3); 3→4: 0,0,0,-3 (Σ 3); 4→5: 0,0,+2,+5 (Σ 7); 5→1: 0,0,-5,-5 (Σ 10)
- **Begründung:** Nur Sekund-/Quartklänge über Pedal; die fehlende Terz lässt Dur und Moll offen.
- **Rhythmische Begleitung:** R01 Atemfläche, R03 Liegender Bass · Texturprofil T_still (Atmende Stille)
- **Morph-Nachbarn (berechnet):** H21 Mondlicht-Pedal (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H15 Nebelmediante (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H14 Necker-Würfel (Akkord 2→1, Distanz 1 HT, 2 gemeinsame Töne → Morph); H09 Hijaz-Bordun (Akkord 2→1, Distanz 1 HT, 2 gemeinsame Töne → Morph)
- **Quellenbezug:** Q2 (offene Harmonien) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H14 · Necker-Würfel

- **Ausdruck:** Ambivalenz, Schwebe
- **XY:** X 0.52 · Y 0.12 · Einflussradius σ 0.063
- **Harmoniesystem / Modus:** diatonisch · ionisch/äolisch mehrdeutig über Bass E
- **Pedal:** 4 (E) · MIDI 40
- **Periode:** 8 Takte 4/4 · Folge: `0:M/4@8 4:m@8 0:M/4@8 9:m/4@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:M/4` | C/E | Dur-Dreiklang | 0,4,7 | 4 (E) | 40 (E) ‖ 52 55 60 67  [E G C G] |
| 8 | 8 | `4:m` | Em | Moll-Dreiklang | 4,7,11 | 4 (E) | 40 (E) ‖ 52 55 59 67  [E G B G] |
| 16 | 8 | `0:M/4` | C/E | Dur-Dreiklang | 0,4,7 | 4 (E) | 40 (E) ‖ 52 55 60 67  [E G C G] |
| 24 | 8 | `9:m/4` | Am/E | Moll-Dreiklang | 0,4,9 | 4 (E) | 40 (E) ‖ 52 57 60 69  [E A C A] |

- **Stimmbewegung:** 1→2: 0,0,-1,0 (Σ 1); 2→3: 0,0,+1,0 (Σ 1); 3→4: 0,+2,0,+2 (Σ 4); 4→1: 0,-2,0,-2 (Σ 4)
- **Begründung:** Bass bleibt auf der 3. Stufe; Oberstimme wechselt die Deutung (L-Schritt), ohne dass der Bass etwas bestätigt.
- **Rhythmische Begleitung:** R01 Atemfläche, R14 Langsame Wellenarpeggien · Texturprofil T_lyrisch (Lyrische Begleitung)
- **Morph-Nachbarn (berechnet):** H21 Mondlicht-Pedal (Akkord 2→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H10 Hexatonischer Zyklus (Akkord 1→6, Distanz 0 HT, 3 gemeinsame Töne → Morph); H16 Ferne Mediante (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H19 Wehmütiger Abstieg (Akkord 2→2, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q1 (Fig. 10, Necker-Würfel) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H15 · Nebelmediante

- **Ausdruck:** Geheimnis zwischen Hell und Dunkel
- **XY:** X 0.46 · Y 0.15 · Einflussradius σ 0.070
- **Harmoniesystem / Modus:** chromatisch-mediantisch · Großterz-Medianten, terzlos
- **Pedal:** keins
- **Periode:** 8 Takte 4/4 · Folge: `0:sus2@8 8:sus2@8 0:sus2@8 4:sus2@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:sus2` | Csus2 | Sekundvorhalt-Klang (sus2) | 0,2,7 | 0 (C) | 36 (C) ‖ 48 60 62 67  [C C D G] |
| 8 | 8 | `8:sus2` | A♭sus2 | Sekundvorhalt-Klang (sus2) | 3,8,10 | 8 (A♭) | 32 (A♭) ‖ 46 58 63 68  [B♭ B♭ E♭ A♭] |
| 16 | 8 | `0:sus2` | Csus2 | Sekundvorhalt-Klang (sus2) | 0,2,7 | 0 (C) | 36 (C) ‖ 48 60 62 67  [C C D G] |
| 24 | 8 | `4:sus2` | Esus2 | Sekundvorhalt-Klang (sus2) | 4,6,11 | 4 (E) | 40 (E) ‖ 47 59 64 66  [B B E F♯] |

- **Stimmbewegung:** 1→2: -2,-2,+1,+1 (Σ 6); 2→3: +2,+2,-1,-1 (Σ 6); 3→4: -1,-1,+2,-1 (Σ 5); 4→1: +1,+1,-2,+1 (Σ 5)
- **Begründung:** Mediantenbewegung ohne Terzen: weder Elben-Glanz noch Tarnhelm-Schatten – reine Farbe.
- **Rhythmische Begleitung:** R01 Atemfläche, R16 Harfen-Tupfer · Texturprofil T_mystisch (Schwebende Mystik)
- **Morph-Nachbarn (berechnet):** H13 Terzlose Schwebe (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H10 Hexatonischer Zyklus (Akkord 1→1, Distanz 1 HT, 2 gemeinsame Töne → Morph); H21 Mondlicht-Pedal (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H32 Edle Trauer (Akkord 1→4, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung aus Q1/Q6 · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

## L04 · Elbenwehmut

*Zentrum X 0.65 · Y 0.10 — Sehnsucht, Abschied, geheimnisvolle Schönheit*

### H16 · Ferne Mediante

- **Ausdruck:** Elbenwunder, Ferne
- **XY:** X 0.66 · Y 0.14 · Einflussradius σ 0.060
- **Harmoniesystem / Modus:** chromatisch-mediantisch · Großterz-Oszillation (Dur)
- **Pedal:** keins
- **Periode:** 8 Takte 4/4 · Folge: `0:M@8 4:M@8 0:M@8 8:M@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 55 60 64 67  [G C E G] |
| 8 | 8 | `4:M` | E | Dur-Dreiklang | 4,8,11 | 4 (E) | 40 (E) ‖ 56 59 64 68  [A♭ B E A♭] |
| 16 | 8 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 55 60 64 67  [G C E G] |
| 24 | 8 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | 8 (A♭) | 32 (A♭) ‖ 56 60 63 68  [A♭ C E♭ A♭] |

- **Stimmbewegung:** 1→2: +1,-1,0,+1 (Σ 3); 2→3: -1,+1,0,-1 (Σ 3); 3→4: +1,0,-1,+1 (Σ 3); 4→1: -1,0,+1,-1 (Σ 3)
- **Begründung:** Dur-Dreiklänge im Großterzabstand, gemeinsamer Ton, zwei Halbtonbewegungen.
- **Rhythmische Begleitung:** R14 Langsame Wellenarpeggien, R01 Atemfläche · Texturprofil T_lyrisch (Lyrische Begleitung)
- **Morph-Nachbarn (berechnet):** H18 Abschiedsglanz (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H17 Sternenlicht über Ruinen (Akkord 2→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H20 Lydische Lichtung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H24 Erinnerungsdämmerung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q1 (Fig. 7, Bruchtal F↔A) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H17 · Sternenlicht über Ruinen

- **Ausdruck:** geheimnisvolle Schönheit
- **XY:** X 0.60 · Y 0.08 · Einflussradius σ 0.063
- **Harmoniesystem / Modus:** chromatisch-mediantisch · Dur-Septimenklänge mit Medianten
- **Pedal:** keins
- **Periode:** 8 Takte 4/4 · Folge: `0:maj7@8 4:M@8 0:maj7@8 8:maj7/0@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:maj7` | Cmaj7 | Dur mit großer Septime | 0,4,7,11 | 0 (C) | 36 (C) ‖ 48 59 64 67  [C B E G] |
| 8 | 8 | `4:M` | E | Dur-Dreiklang | 4,8,11 | 4 (E) | 40 (E) ‖ 47 59 64 68  [B B E A♭] |
| 16 | 8 | `0:maj7` | Cmaj7 | Dur mit großer Septime | 0,4,7,11 | 0 (C) | 36 (C) ‖ 48 59 64 67  [C B E G] |
| 24 | 8 | `8:maj7/0` | A♭maj7/C | Dur mit großer Septime | 0,3,7,8 | 0 (C) | 36 (C) ‖ 48 56 63 67  [C A♭ E♭ G] |

- **Stimmbewegung:** 1→2: -1,0,0,+1 (Σ 2); 2→3: +1,0,0,-1 (Σ 2); 3→4: 0,-3,-1,0 (Σ 4); 4→1: 0,+3,+1,0 (Σ 4)
- **Begründung:** maj7-Klang enthält bereits die Töne der Oberterz-Mediante; der Wechsel klingt wie Lichtbrechung.
- **Rhythmische Begleitung:** R15 Triolische Welle, R01 Atemfläche · Texturprofil T_lyrisch (Lyrische Begleitung)
- **Morph-Nachbarn (berechnet):** H20 Lydische Lichtung (Akkord 1→3, Distanz 0 HT, 4 gemeinsame Töne → Morph); H16 Ferne Mediante (Akkord 2→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H21 Mondlicht-Pedal (Akkord 1→2, Distanz 1 HT, 3 gemeinsame Töne → Morph); H37 Sehnsuchtsweite (Akkord 4→2, Distanz 0 HT, 4 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** B – Erweiterung

### H18 · Abschiedsglanz

- **Ausdruck:** Abschied, Transzendenz
- **XY:** X 0.72 · Y 0.16 · Einflussradius σ 0.070
- **Harmoniesystem / Modus:** modal · mixolydisch-♭6 (I–♭VII–iiø7–I)
- **Pedal:** keins
- **Periode:** 8 Takte 4/4 · Folge: `0:M@8 10:M@4 2:ø7@4 0:M@16`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 55 60 64 67  [G C E G] |
| 8 | 4 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | 10 (B♭) | 34 (B♭) ‖ 53 58 62 65  [F B♭ D F] |
| 12 | 4 | `2:ø7` | Dø7 | halbverminderter Septakkord | 0,2,5,8 | 2 (D) | 38 (D) ‖ 53 60 62 68  [F C D A♭] |
| 16 | 16 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 55 60 64 67  [G C E G] |

- **Stimmbewegung:** 1→2: -2,-2,-2,-2 (Σ 8); 2→3: 0,+2,0,+3 (Σ 5); 3→4: +2,0,+2,-1 (Σ 5); 4→1: 0,0,0,0 (Σ 0)
- **Begründung:** Halbverminderter Septakkord auf der II (Moll-Plagal-Farbe) vor langer Tonika.
- **Rhythmische Begleitung:** R01 Atemfläche, R14 Langsame Wellenarpeggien · Texturprofil T_lyrisch (Lyrische Begleitung)
- **Morph-Nachbarn (berechnet):** H16 Ferne Mediante (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H24 Erinnerungsdämmerung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H20 Lydische Lichtung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H38 Lydische Weite (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q6 Afterword (Fig. A.1: I–♭VII–iiø7–I) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H19 · Wehmütiger Abstieg

- **Ausdruck:** Sehnsucht, Rückblick
- **XY:** X 0.64 · Y 0.22 · Einflussradius σ 0.070
- **Harmoniesystem / Modus:** diatonisch · ionisch mit Moll-Plagal
- **Pedal:** keins
- **Periode:** 8 Takte 4/4 · Folge: `0:add9@8 4:m/11@8 9:m@8 5:M@4 5:m@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | 0 (C) | 36 (C) ‖ 55 60 62 64  [G C D E] |
| 8 | 8 | `4:m/11` | Em/B | Moll-Dreiklang | 4,7,11 | 11 (B) | 35 (B) ‖ 52 59 64 67  [E B E G] |
| 16 | 8 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | 9 (A) | 33 (A) ‖ 52 60 64 69  [E C E A] |
| 24 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | 5 (F) | 29 (F) ‖ 53 60 65 69  [F C F A] |
| 28 | 4 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | 5 (F) | 29 (F) ‖ 53 60 65 68  [F C F A♭] |

- **Stimmbewegung:** 1→2: -3,-1,+2,+3 (Σ 9); 2→3: 0,+1,0,+2 (Σ 3); 3→4: +1,0,+1,0 (Σ 2); 4→5: 0,0,0,-1 (Σ 1); 5→1: +2,0,-3,-4 (Σ 9)
- **Begründung:** Bass steigt stufig ab (C–B–A–F), am Ende wird die IV zur iv getrübt.
- **Rhythmische Begleitung:** R14 Langsame Wellenarpeggien, R05 Wandernder Bass · Texturprofil T_lyrisch (Lyrische Begleitung)
- **Morph-Nachbarn (berechnet):** H38 Lydische Weite (Akkord 3→3, Distanz 0 HT, 3 gemeinsame Töne → Morph); H14 Necker-Würfel (Akkord 2→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H24 Erinnerungsdämmerung (Akkord 1→5, Distanz 0 HT, 4 gemeinsame Töne → Morph); H36 Dorischer Horizont (Akkord 4→2, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q6 (Moll-Plagal = bittersüß) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H20 · Lydische Lichtung

- **Ausdruck:** Staunen, Reinheit
- **XY:** X 0.70 · Y 0.05 · Einflussradius σ 0.073
- **Harmoniesystem / Modus:** modal · lydisch über Pedal
- **Pedal:** 0 (C) · MIDI 36
- **Periode:** 8 Takte 4/4 · Folge: `0:M@8 2:M/0@8 0:maj7@8 2:M/0@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 55 60 64 67  [G C E G] |
| 8 | 8 | `2:M/0` | D/C | Dur-Dreiklang | 2,6,9 | 0 (C) | 36 (C) ‖ 57 62 66 69  [A D F♯ A] |
| 16 | 8 | `0:maj7` | Cmaj7 | Dur mit großer Septime | 0,4,7,11 | 0 (C) | 36 (C) ‖ 55 60 64 71  [G C E B] |
| 24 | 8 | `2:M/0` | D/C | Dur-Dreiklang | 2,6,9 | 0 (C) | 36 (C) ‖ 57 62 66 69  [A D F♯ A] |

- **Stimmbewegung:** 1→2: +2,+2,+2,+2 (Σ 8); 2→3: -2,-2,-2,+2 (Σ 8); 3→4: +2,+2,+2,-2 (Σ 8); 4→1: -2,-2,-2,-2 (Σ 8)
- **Begründung:** Dur-II über Tonika-Pedal (♯4) als schwebende Aufhellung; maj7 verbindet die beiden Klänge.
- **Rhythmische Begleitung:** R01 Atemfläche, R16 Harfen-Tupfer · Texturprofil T_still (Atmende Stille)
- **Morph-Nachbarn (berechnet):** H24 Erinnerungsdämmerung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H17 Sternenlicht über Ruinen (Akkord 3→1, Distanz 0 HT, 4 gemeinsame Töne → Morph); H16 Ferne Mediante (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H18 Abschiedsglanz (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H21 · Mondlicht-Pedal

- **Ausdruck:** stille Ambivalenz, Nacht
- **XY:** X 0.58 · Y 0.03 · Einflussradius σ 0.076
- **Harmoniesystem / Modus:** diatonisch · ionisch über Pedal (Oberstruktur wandert)
- **Pedal:** 0 (C) · MIDI 36
- **Periode:** 8 Takte 4/4 · Folge: `0:sus2@8 4:m/0@8 9:m/0@8 5:M/0@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:sus2` | Csus2 | Sekundvorhalt-Klang (sus2) | 0,2,7 | 0 (C) | 36 (C) ‖ 48 60 62 67  [C C D G] |
| 8 | 8 | `4:m/0` | Em/C | Moll-Dreiklang | 4,7,11 | 0 (C) | 36 (C) ‖ 47 59 64 67  [B B E G] |
| 16 | 8 | `9:m/0` | Am/C | Moll-Dreiklang | 0,4,9 | 0 (C) | 36 (C) ‖ 48 57 64 69  [C A E A] |
| 24 | 8 | `5:M/0` | F/C | Dur-Dreiklang | 0,5,9 | 0 (C) | 36 (C) ‖ 48 57 65 69  [C A F A] |

- **Stimmbewegung:** 1→2: -1,-1,+2,0 (Σ 4); 2→3: +1,-2,0,+2 (Σ 5); 3→4: 0,0,+1,0 (Σ 1); 4→1: 0,+3,-3,-2 (Σ 8)
- **Begründung:** Oberstruktur wandert über unverändertem Pedal; jede Stufe ändert ein bis zwei Töne.
- **Rhythmische Begleitung:** R01 Atemfläche, R03 Liegender Bass · Texturprofil T_still (Atmende Stille)
- **Morph-Nachbarn (berechnet):** H13 Terzlose Schwebe (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H14 Necker-Würfel (Akkord 2→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H17 Sternenlicht über Ruinen (Akkord 2→1, Distanz 1 HT, 3 gemeinsame Töne → Morph); H15 Nebelmediante (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q2/Q4 (Pedalbehandlung) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## L05 · Herdfeuer

*Zentrum X 0.88 · Y 0.09 — Heimat, Geborgenheit, Nostalgie*

### H22 · Herdfeuer-Bordun

- **Ausdruck:** Heimat, Geborgenheit
- **XY:** X 0.90 · Y 0.05 · Einflussradius σ 0.099
- **Harmoniesystem / Modus:** diatonisch · ionisch über Quint-Bordun
- **Pedal:** 0 (C), 7 (G) · MIDI 36, 43
- **Periode:** 8 Takte 4/4 · Folge: `0:M@8 5:M/0@4 0:M@4 0:add9@8 7:sus4/0@4 7:M/0@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 55 60 64 67  [G C E G] |
| 8 | 4 | `5:M/0` | F/C | Dur-Dreiklang | 0,5,9 | 0 (C) | 36 (C) ‖ 53 60 65 69  [F C F A] |
| 12 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 55 60 64 67  [G C E G] |
| 16 | 8 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | 0 (C) | 36 (C) ‖ 52 60 62 67  [E C D G] |
| 24 | 4 | `7:sus4/0` | Gsus4/C | Quartvorhalt-Klang (sus4) | 0,2,7 | 0 (C) | 36 (C) ‖ 50 60 62 67  [D C D G] |
| 28 | 4 | `7:M/0` | G/C | Dur-Dreiklang | 2,7,11 | 0 (C) | 36 (C) ‖ 50 59 62 67  [D B D G] |

- **Stimmbewegung:** 1→2: -2,0,+1,+2 (Σ 5); 2→3: +2,0,-1,-2 (Σ 5); 3→4: -3,0,-2,0 (Σ 5); 4→5: -2,0,0,0 (Σ 2); 5→6: 0,-1,0,0 (Σ 1); 6→1: +5,+1,+2,0 (Σ 8)
- **Begründung:** Diatonik über Bordun; Bewegung entsteht über Farbstimmen (None, Quartvorhalt).
- **Rhythmische Begleitung:** R06 Musette-Bordun, R01 Atemfläche, R07 Herzschlag · Texturprofil T_pastoral (Pastorale Wärme)
- **Morph-Nachbarn (berechnet):** H23 Pentatonische Weide (Akkord 4→1, Distanz 0 HT, 4 gemeinsame Töne → Morph); H24 Erinnerungsdämmerung (Akkord 4→5, Distanz 0 HT, 4 gemeinsame Töne → Morph); H25 Hobbit-Pastorale (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H20 Lydische Lichtung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q1 (Hobbits = diatonisch), Q2 (Bordun, offene Quinten) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H23 · Pentatonische Weide

- **Ausdruck:** Natur, Unbeschwertheit
- **XY:** X 0.84 · Y 0.12 · Einflussradius σ 0.079
- **Harmoniesystem / Modus:** diatonisch · pentatonisch (C D E G A)
- **Pedal:** keins
- **Periode:** 8 Takte 4/4 · Folge: `0:add9@8 9:m7@8 2:7sus4@8 0:add9@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | 0 (C) | 36 (C) ‖ 55 60 62 64  [G C D E] |
| 8 | 8 | `9:m7` | Am7 | Moll mit kleiner Septime | 0,4,7,9 | 9 (A) | 33 (A) ‖ 55 57 60 64  [G A C E] |
| 16 | 8 | `2:7sus4` | D7sus4 | Quartvorhalt mit kleiner Septime | 0,2,7,9 | 2 (D) | 38 (D) ‖ 55 57 60 62  [G A C D] |
| 24 | 8 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 62  [E G C D] |

- **Stimmbewegung:** 1→2: 0,-3,-2,0 (Σ 5); 2→3: 0,0,0,-2 (Σ 2); 3→4: -3,-2,0,0 (Σ 5); 4→1: +3,+5,+2,+2 (Σ 12)
- **Begründung:** Alle Klänge aus derselben Pentatonik: keine Halbtonreibung, maximale Ruhe.
- **Rhythmische Begleitung:** R14 Langsame Wellenarpeggien, R09 Pastorale im 12/8-Gefühl · Texturprofil T_pastoral (Pastorale Wärme)
- **Morph-Nachbarn (berechnet):** H22 Herdfeuer-Bordun (Akkord 1→4, Distanz 0 HT, 4 gemeinsame Töne → Morph); H24 Erinnerungsdämmerung (Akkord 1→5, Distanz 0 HT, 4 gemeinsame Töne → Morph); H26 Kaminglut (Akkord 2→1, Distanz 0 HT, 4 gemeinsame Töne → Morph); H19 Wehmütiger Abstieg (Akkord 1→1, Distanz 0 HT, 4 gemeinsame Töne → Morph)
- **Quellenbezug:** Q2 (Instrumente/Volksmusik), eigene Analyse · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H24 · Erinnerungsdämmerung

- **Ausdruck:** Nostalgie
- **XY:** X 0.76 · Y 0.07 · Einflussradius σ 0.069
- **Harmoniesystem / Modus:** diatonisch · ionisch mit Moll-Plagal über Pedal
- **Pedal:** 0 (C) · MIDI 36
- **Periode:** 8 Takte 4/4 · Folge: `0:M@8 5:M/0@4 5:m/0@4 0:M@8 0:add9@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 8 | 4 | `5:M/0` | F/C | Dur-Dreiklang | 0,5,9 | 0 (C) | 36 (C) ‖ 53 57 60 65  [F A C F] |
| 12 | 4 | `5:m/0` | Fm/C | Moll-Dreiklang | 0,5,8 | 0 (C) | 36 (C) ‖ 53 56 60 65  [F A♭ C F] |
| 16 | 8 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 24 | 8 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | 0 (C) | 36 (C) ‖ 50 52 60 67  [D E C G] |

- **Stimmbewegung:** 1→2: +1,+2,0,-2 (Σ 5); 2→3: 0,-1,0,0 (Σ 1); 3→4: -1,-1,0,+2 (Σ 4); 4→5: -2,-3,0,0 (Σ 5); 5→1: +2,+3,0,0 (Σ 5)
- **Begründung:** Nur die Terz der IV sinkt (A→A♭); der Rest bleibt liegen.
- **Rhythmische Begleitung:** R01 Atemfläche, R10 Lyrische Begleitung · Texturprofil T_lyrisch (Lyrische Begleitung)
- **Morph-Nachbarn (berechnet):** H20 Lydische Lichtung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H23 Pentatonische Weide (Akkord 5→1, Distanz 0 HT, 4 gemeinsame Töne → Morph); H18 Abschiedsglanz (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H22 Herdfeuer-Bordun (Akkord 5→4, Distanz 0 HT, 4 gemeinsame Töne → Morph)
- **Quellenbezug:** Q6 (Moll-Plagal) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H25 · Hobbit-Pastorale

- **Ausdruck:** Alltag, Wärme, Gemeinschaft
- **XY:** X 0.92 · Y 0.20 · Einflussradius σ 0.106
- **Harmoniesystem / Modus:** diatonisch · ionisch, stufiger Bass
- **Pedal:** keins
- **Periode:** 6 Takte 4/4 · Folge: `0:M@4 7:M/11@4 9:m@4 5:M@4 0:M/7@4 2:m7@2 7:M@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 55 60 64 67  [G C E G] |
| 4 | 4 | `7:M/11` | G/B | Dur-Dreiklang | 2,7,11 | 11 (B) | 35 (B) ‖ 55 59 62 67  [G B D G] |
| 8 | 4 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | 9 (A) | 33 (A) ‖ 57 60 64 69  [A C E A] |
| 12 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | 5 (F) | 29 (F) ‖ 57 60 65 69  [A C F A] |
| 16 | 4 | `0:M/7` | C/G | Dur-Dreiklang | 0,4,7 | 7 (G) | 31 (G) ‖ 55 60 64 67  [G C E G] |
| 20 | 2 | `2:m7` | Dm7 | Moll mit kleiner Septime | 0,2,5,9 | 2 (D) | 38 (D) ‖ 53 60 62 69  [F C D A] |
| 22 | 2 | `7:M` | G | Dur-Dreiklang | 2,7,11 | 7 (G) | 31 (G) ‖ 55 59 62 67  [G B D G] |

- **Stimmbewegung:** 1→2: 0,-1,-2,0 (Σ 3); 2→3: +2,+1,+2,+2 (Σ 7); 3→4: 0,0,+1,0 (Σ 1); 4→5: -2,0,-1,-2 (Σ 5); 5→6: -2,0,-2,+2 (Σ 6); 6→7: +2,-1,0,-2 (Σ 5); 7→1: 0,+1,+2,0 (Σ 3)
- **Begründung:** Bass schreitet stufig abwärts (C–B–A–F–G–D–G), Oberstimmen bleiben eng.
- **Rhythmische Begleitung:** R08 Dorfschritt, R09 Pastorale im 12/8-Gefühl · Texturprofil T_pastoral (Pastorale Wärme)
- **Morph-Nachbarn (berechnet):** H41 Hymnische Wärme (Akkord 6→5, Distanz 0 HT, 4 gemeinsame Töne → Morph); H22 Herdfeuer-Bordun (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H18 Abschiedsglanz (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H24 Erinnerungsdämmerung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q1, eigene Analyse · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H26 · Kaminglut

- **Ausdruck:** tiefe Geborgenheit, Schlaf
- **XY:** X 0.96 · Y 0.02 · Einflussradius σ 0.129
- **Harmoniesystem / Modus:** diatonisch · ionisch über Pedal
- **Pedal:** 0 (C) · MIDI 36
- **Periode:** 4 Takte 4/4 · Folge: `0:M6@8 5:add9/0@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:M6` | C6 | Dur mit großer Sexte | 0,4,7,9 | 0 (C) | 36 (C) ‖ 55 57 60 64  [G A C E] |
| 8 | 8 | `5:add9/0` | Fadd9/C | Dur mit hinzugefügter None | 0,5,7,9 | 0 (C) | 36 (C) ‖ 55 57 60 65  [G A C F] |

- **Stimmbewegung:** 1→2: 0,0,0,+1 (Σ 1); 2→1: 0,0,0,-1 (Σ 1)
- **Begründung:** Zwei Klänge mit drei gemeinsamen Tönen (C, A und G/E-Austausch); minimale Bewegung.
- **Rhythmische Begleitung:** R01 Atemfläche, R03 Liegender Bass · Texturprofil T_still (Atmende Stille)
- **Morph-Nachbarn (berechnet):** H23 Pentatonische Weide (Akkord 1→2, Distanz 0 HT, 4 gemeinsame Töne → Morph); H22 Herdfeuer-Bordun (Akkord 1→1, Distanz 2 HT, 3 gemeinsame Töne → Morph); H25 Hobbit-Pastorale (Akkord 1→1, Distanz 2 HT, 3 gemeinsame Töne → Morph); H24 Erinnerungsdämmerung (Akkord 1→1, Distanz 2 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

## L06 · Lauernde Schatten

*Zentrum X 0.16 · Y 0.33 — unterschwellige Bedrohung, Beklemmung, Verführung*

### H27 · Halbton-Sog

- **Ausdruck:** Verführung, Last
- **XY:** X 0.14 · Y 0.24 · Einflussradius σ 0.065
- **Harmoniesystem / Modus:** chromatisch-dissonant · chromatisch über Pedal
- **Pedal:** 0 (C) · MIDI 36
- **Periode:** 8 Takte 4/4 · Folge: `0:m@8 11:m/0@4 0:m@4 1:m/0@8 0:m@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| 8 | 4 | `11:m/0` | Bm/C | Moll-Dreiklang | 2,6,11 | 0 (C) | 36 (C) ‖ 47 54 59 62  [B F♯ B D] |
| 12 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| 16 | 8 | `1:m/0` | C♯m/C | Moll-Dreiklang | 1,4,8 | 0 (C) | 36 (C) ‖ 49 56 61 64  [D♭ A♭ D♭ E] |
| 24 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 55 60 63  [C G C E♭] |

- **Stimmbewegung:** 1→2: -1,-1,-1,-1 (Σ 4); 2→3: +1,+1,+1,+1 (Σ 4); 3→4: +1,+1,+1,+1 (Σ 4); 4→5: -1,-1,-1,-1 (Σ 4); 5→1: 0,0,0,0 (Σ 0)
- **Begründung:** Moll-Dreiklänge im Halbtonabstand über gehaltenem Grundton.
- **Rhythmische Begleitung:** R01 Atemfläche, R22 Lauernde Lücke · Texturprofil T_mystisch (Schwebende Mystik)
- **Morph-Nachbarn (berechnet):** H77 Lauernde Stille (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H78 Ahnung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H04 Tarnhelm-Dämmer (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H28 Schattenplagal (Akkord 1→2, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q5 Kap. 1 (Ring-Thema: Moll-Dreiklänge im Halbtonabstand) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H28 · Schattenplagal

- **Ausdruck:** lauernde Gefahr
- **XY:** X 0.20 · Y 0.34 · Einflussradius σ 0.069
- **Harmoniesystem / Modus:** modal · äolisch, Moll-Plagal
- **Pedal:** 0 (C) · MIDI 36
- **Periode:** 4 Takte 4/4 · Folge: `5:madd9/0@8 0:m@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `5:madd9/0` | Fm(add9)/C | Moll mit hinzugefügter None | 0,5,7,8 | 0 (C) | 36 (C) ‖ 53 56 60 67  [F A♭ C G] |
| 8 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |

- **Stimmbewegung:** 1→2: -2,-1,0,0 (Σ 3); 2→1: +2,+1,0,0 (Σ 3)
- **Begründung:** iv(add9) über Tonika-Pedal; die None reibt an der Moll-Terz der Tonika.
- **Rhythmische Begleitung:** R22 Lauernde Lücke, R18 Ferne Störung · Texturprofil T_schwer (Schwere Archaik)
- **Morph-Nachbarn (berechnet):** H29 Chromatische Innenstimme (Akkord 2→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H78 Ahnung (Akkord 2→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H34 Neapolitanische Klage (Akkord 2→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H31 Verminderte Schlinge (Akkord 2→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q9 [FAN] (Moll-add9, Moll-Plagal) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H29 · Chromatische Innenstimme

- **Ausdruck:** schleichende Unruhe, Grübeln
- **XY:** X 0.26 · Y 0.30 · Einflussradius σ 0.060
- **Harmoniesystem / Modus:** diatonisch · harmonisch/melodisch Moll
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:m@4 0:mMaj7@4 0:m7@4 0:m6@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 4 | 4 | `0:mMaj7` | Cm(maj7) | Moll mit großer Septime | 0,3,7,11 | 0 (C) | 36 (C) ‖ 51 55 60 71  [E♭ G C B] |
| 8 | 4 | `0:m7` | Cm7 | Moll mit kleiner Septime | 0,3,7,10 | 0 (C) | 36 (C) ‖ 51 55 60 70  [E♭ G C B♭] |
| 12 | 4 | `0:m6` | Cm6 | Moll mit großer Sexte | 0,3,7,9 | 0 (C) | 36 (C) ‖ 51 55 60 69  [E♭ G C A] |

- **Stimmbewegung:** 1→2: 0,0,0,+4 (Σ 4); 2→3: 0,0,0,-1 (Σ 1); 3→4: 0,0,0,-1 (Σ 1); 4→1: 0,0,0,-2 (Σ 2)
- **Begründung:** Eine Innenstimme sinkt chromatisch (C–B–B♭–A), Grundklang bleibt.
- **Rhythmische Begleitung:** R10 Lyrische Begleitung, R22 Lauernde Lücke · Texturprofil T_lyrisch (Lyrische Begleitung)
- **Morph-Nachbarn (berechnet):** H78 Ahnung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H28 Schattenplagal (Akkord 1→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H33 Ruinenkönig (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H34 Neapolitanische Klage (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung (Stimmführungsmodell) · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H30 · Ringgeister-Sekunden

- **Ausdruck:** nächtliche Bedrohung
- **XY:** X 0.08 · Y 0.40 · Einflussradius σ 0.102
- **Harmoniesystem / Modus:** modal · äolisch mit Sekundklängen
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:madd9@4 5:madd9@4 0:madd9@4 1:sus2@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:madd9` | Cm(add9) | Moll mit hinzugefügter None | 0,2,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 62  [E♭ G C D] |
| 4 | 4 | `5:madd9` | Fm(add9) | Moll mit hinzugefügter None | 0,5,7,8 | 5 (F) | 41 (F) ‖ 53 56 60 67  [F A♭ C G] |
| 8 | 4 | `0:madd9` | Cm(add9) | Moll mit hinzugefügter None | 0,2,3,7 | 0 (C) | 36 (C) ‖ 50 55 60 63  [D G C E♭] |
| 12 | 4 | `1:sus2` | D♭sus2 | Sekundvorhalt-Klang (sus2) | 1,3,8 | 1 (D♭) | 37 (D♭) ‖ 49 56 61 63  [D♭ A♭ D♭ E♭] |

- **Stimmbewegung:** 1→2: +2,+1,0,+5 (Σ 8); 2→3: -3,-1,0,-4 (Σ 8); 3→4: -1,+1,+1,0 (Σ 3); 4→1: +2,-1,-1,-1 (Σ 5)
- **Begründung:** Enge Sekundklänge (Ganzton- und Halbtonreibungen) im Chorsatz.
- **Rhythmische Begleitung:** R22 Lauernde Lücke, R18 Ferne Störung · Texturprofil T_schwer (Schwere Archaik)
- **Morph-Nachbarn (berechnet):** H28 Schattenplagal (Akkord 2→1, Distanz 0 HT, 4 gemeinsame Töne → Morph); H77 Lauernde Stille (Akkord 1→2, Distanz 0 HT, 4 gemeinsame Töne → Morph); H46 Phrygische Drohung (Akkord 1→1, Distanz 1 HT, 3 gemeinsame Töne → Morph); H31 Verminderte Schlinge (Akkord 1→1, Distanz 1 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q4 (close-spaced/secundal harmonies), Q9 [FAN] · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H31 · Verminderte Schlinge

- **Ausdruck:** Bedrängnis, Falle
- **XY:** X 0.22 · Y 0.44 · Einflussradius σ 0.082
- **Harmoniesystem / Modus:** diatonisch · harmonisch Moll
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:m@4 11:o7@4 0:m@2 2:ø7@2 7:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 4 | 4 | `11:o7` | B°7 | vollverminderter Septakkord | 2,5,8,11 | 11 (B) | 35 (B) ‖ 50 53 59 68  [D F B A♭] |
| 8 | 2 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 10 | 2 | `2:ø7` | Dø7 | halbverminderter Septakkord | 0,2,5,8 | 2 (D) | 38 (D) ‖ 50 53 60 68  [D F C A♭] |
| 12 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | 7 (G) | 31 (G) ‖ 50 55 59 67  [D G B G] |

- **Stimmbewegung:** 1→2: -1,-2,-1,+1 (Σ 5); 2→3: +1,+2,+1,-1 (Σ 5); 3→4: -1,-2,0,+1 (Σ 4); 4→5: 0,+2,-1,-1 (Σ 4); 5→1: +1,0,+1,0 (Σ 2)
- **Begründung:** Vollverminderter VII⁷ und halbverminderter II⁷ als tonale Spannung; klare Unterscheidung o7/ø7.
- **Rhythmische Begleitung:** R22 Lauernde Lücke, R21 Trauermarsch · Texturprofil T_schwer (Schwere Archaik)
- **Morph-Nachbarn (berechnet):** H34 Neapolitanische Klage (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H28 Schattenplagal (Akkord 1→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H46 Phrygische Drohung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H29 Chromatische Innenstimme (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H77 · Lauernde Stille

- **Ausdruck:** Beklemmung in Ruhe
- **XY:** X 0.10 · Y 0.20 · Einflussradius σ 0.073
- **Harmoniesystem / Modus:** chromatisch-dissonant · Moll mit Halbtonnachbar im Pedal
- **Pedal:** 0 (C), 1 (D♭) · MIDI 36, 49
- **Periode:** 8 Takte 4/4 · Folge: `0:m@8 0:madd9@8 8:M/0@8 0:m@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 8 | 8 | `0:madd9` | Cm(add9) | Moll mit hinzugefügter None | 0,2,3,7 | 0 (C) | 36 (C) ‖ 50 55 60 63  [D G C E♭] |
| 16 | 8 | `8:M/0` | A♭/C | Dur-Dreiklang | 0,3,8 | 0 (C) | 36 (C) ‖ 51 56 60 63  [E♭ A♭ C E♭] |
| 24 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 63  [E♭ G C E♭] |

- **Stimmbewegung:** 1→2: -1,0,0,-4 (Σ 5); 2→3: +1,+1,0,0 (Σ 2); 3→4: 0,-1,0,0 (Σ 1); 4→1: 0,0,0,+4 (Σ 4)
- **Begründung:** Pedal aus Grundton und ♭2 (C+D♭) erzeugt unterschwellige Reibung unter ruhigen Akkorden.
- **Rhythmische Begleitung:** R01 Atemfläche, R18 Ferne Störung · Texturprofil T_still (Atmende Stille)
- **Morph-Nachbarn (berechnet):** H27 Halbton-Sog (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H04 Tarnhelm-Dämmer (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H02 Aschenatem (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H78 Ahnung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung (Q4: close-spaced) · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H78 · Ahnung

- **Ausdruck:** Vorahnung, Unsicherheit
- **XY:** X 0.22 · Y 0.26 · Einflussradius σ 0.060
- **Harmoniesystem / Modus:** diatonisch · äolisch mit Vorhalten
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:m@4 0:sus4@4 8:M@4 7:sus4@2 7:m@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 4 | 4 | `0:sus4` | Csus4 | Quartvorhalt-Klang (sus4) | 0,5,7 | 0 (C) | 36 (C) ‖ 53 55 60 67  [F G C G] |
| 8 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | 8 (A♭) | 32 (A♭) ‖ 51 56 60 68  [E♭ A♭ C A♭] |
| 12 | 2 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | 7 (G) | 31 (G) ‖ 50 55 60 67  [D G C G] |
| 14 | 2 | `7:m` | Gm | Moll-Dreiklang | 2,7,10 | 7 (G) | 31 (G) ‖ 50 55 58 67  [D G B♭ G] |

- **Stimmbewegung:** 1→2: +2,0,0,0 (Σ 2); 2→3: -2,+1,0,+1 (Σ 4); 3→4: -1,-1,0,-1 (Σ 3); 4→5: 0,0,-2,0 (Σ 2); 5→1: +1,0,+2,0 (Σ 3)
- **Begründung:** Quartvorhalte verzögern jede Bestätigung; Moll-v statt Dominante.
- **Rhythmische Begleitung:** R10 Lyrische Begleitung, R22 Lauernde Lücke · Texturprofil T_lyrisch (Lyrische Begleitung)
- **Morph-Nachbarn (berechnet):** H29 Chromatische Innenstimme (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H27 Halbton-Sog (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H28 Schattenplagal (Akkord 1→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H07 Sumpflicht (Akkord 4→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

## L07 · Würde und Klage

*Zentrum X 0.36 · Y 0.32 — Trauer, archaische Melancholie, Würde*

### H32 · Edle Trauer

- **Ausdruck:** Opfer, Würde
- **XY:** X 0.37 · Y 0.30 · Einflussradius σ 0.077
- **Harmoniesystem / Modus:** modal · dorisch → Moll-v
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:m@4 5:M@4 3:M@4 7:sus4@2 7:m@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 4 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | 5 (F) | 41 (F) ‖ 53 57 60 65  [F A C F] |
| 8 | 4 | `3:M` | E♭ | Dur-Dreiklang | 3,7,10 | 3 (E♭) | 39 (E♭) ‖ 51 55 58 63  [E♭ G B♭ E♭] |
| 12 | 2 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | 7 (G) | 31 (G) ‖ 50 55 60 62  [D G C D] |
| 14 | 2 | `7:m` | Gm | Moll-Dreiklang | 2,7,10 | 7 (G) | 31 (G) ‖ 50 55 58 62  [D G B♭ D] |

- **Stimmbewegung:** 1→2: +2,+2,0,-2 (Σ 6); 2→3: -2,-2,-2,-2 (Σ 8); 3→4: -1,0,+2,-1 (Σ 4); 4→5: 0,0,-2,0 (Σ 2); 5→1: +1,0,+2,+5 (Σ 8)
- **Begründung:** Dorische Dur-IV, dann Quartvorhalt löst in Moll-v (kein Leitton).
- **Rhythmische Begleitung:** R19 Prozession, R10 Lyrische Begleitung · Texturprofil T_lyrisch (Lyrische Begleitung)
- **Morph-Nachbarn (berechnet):** H33 Ruinenkönig (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H29 Chromatische Innenstimme (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H34 Neapolitanische Klage (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H36 Dorischer Horizont (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q1 (Rohan dorisch), Q7/Q12 (i–IV) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H33 · Ruinenkönig

- **Ausdruck:** verblasste Größe, Niedergang
- **XY:** X 0.33 · Y 0.26 · Einflussradius σ 0.060
- **Harmoniesystem / Modus:** modal · äolisch
- **Pedal:** keins
- **Periode:** 8 Takte 4/4 · Folge: `0:m@8 8:M@4 3:M@4 5:m@4 7:m@4 0:m@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 8 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | 8 (A♭) | 32 (A♭) ‖ 51 56 60 68  [E♭ A♭ C A♭] |
| 12 | 4 | `3:M` | E♭ | Dur-Dreiklang | 3,7,10 | 3 (E♭) | 39 (E♭) ‖ 51 55 58 70  [E♭ G B♭ B♭] |
| 16 | 4 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | 5 (F) | 41 (F) ‖ 53 56 60 72  [F A♭ C C] |
| 20 | 4 | `7:m` | Gm | Moll-Dreiklang | 2,7,10 | 7 (G) | 31 (G) ‖ 55 58 62 74  [G B♭ D D] |
| 24 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 55 60 63 72  [G C E♭ C] |

- **Stimmbewegung:** 1→2: 0,+1,0,+1 (Σ 2); 2→3: 0,-1,-2,+2 (Σ 5); 3→4: +2,+1,+2,+2 (Σ 7); 4→5: +2,+2,+2,+2 (Σ 8); 5→6: 0,+2,+1,-2 (Σ 5); 6→1: -4,-5,-3,-5 (Σ 17)
- **Begründung:** Äolische ♭VI–♭III–iv–v–i: Würdeformel im Niedergang, ohne Leitton.
- **Rhythmische Begleitung:** R19 Prozession, R05 Wandernder Bass · Texturprofil T_lyrisch (Lyrische Begleitung)
- **Morph-Nachbarn (berechnet):** H32 Edle Trauer (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H29 Chromatische Innenstimme (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H78 Ahnung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H10 Hexatonischer Zyklus (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q1 (Fig. 6, Gondor äolisch), Q4 · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H34 · Neapolitanische Klage

- **Ausdruck:** Klage, Schicksal
- **XY:** X 0.29 · Y 0.38 · Einflussradius σ 0.069
- **Harmoniesystem / Modus:** diatonisch · harmonisch Moll mit ♭II⁶
- **Pedal:** keins
- **Periode:** 8 Takte 4/4 · Folge: `0:m@8 5:m@4 1:M/5@4 0:m/7@4 7:M@4 0:m@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 8 | 4 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | 5 (F) | 41 (F) ‖ 53 56 60 65  [F A♭ C F] |
| 12 | 4 | `1:M/5` | D♭/F | Dur-Dreiklang | 1,5,8 | 5 (F) | 41 (F) ‖ 53 56 61 65  [F A♭ D♭ F] |
| 16 | 4 | `0:m/7` | Cm/G | Moll-Dreiklang | 0,3,7 | 7 (G) | 31 (G) ‖ 51 55 60 67  [E♭ G C G] |
| 20 | 4 | `7:M` | G | Dur-Dreiklang | 2,7,11 | 7 (G) | 31 (G) ‖ 50 55 59 67  [D G B G] |
| 24 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |

- **Stimmbewegung:** 1→2: +2,+1,0,-2 (Σ 5); 2→3: 0,0,+1,0 (Σ 1); 3→4: -2,-1,-1,+2 (Σ 6); 4→5: -1,0,-1,0 (Σ 2); 5→6: +1,0,+1,0 (Σ 2); 6→1: 0,0,0,0 (Σ 0)
- **Begründung:** Neapolitanischer Sextakkord (D♭/F) über Subdominantbass, Kadenz über Quartsextvorhalt.
- **Rhythmische Begleitung:** R21 Trauermarsch, R10 Lyrische Begleitung · Texturprofil T_lyrisch (Lyrische Begleitung)
- **Morph-Nachbarn (berechnet):** H29 Chromatische Innenstimme (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H31 Verminderte Schlinge (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H28 Schattenplagal (Akkord 1→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H32 Edle Trauer (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H35 · Grenzwacht-Quintsäulen

- **Ausdruck:** Zwergenwürde, Stein, Wacht
- **XY:** X 0.34 · Y 0.47 · Einflussradius σ 0.087
- **Harmoniesystem / Modus:** modal · äolisch, terzlos
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:5@4 10:5@4 8:5@4 10:5@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:5` | C5 | terzloser Quintklang | 0,7 | 0 (C) | 36 (C) ‖ 48 55 60 67  [C G C G] |
| 4 | 4 | `10:5` | B♭5 | terzloser Quintklang | 5,10 | 10 (B♭) | 34 (B♭) ‖ 46 53 58 65  [B♭ F B♭ F] |
| 8 | 4 | `8:5` | A♭5 | terzloser Quintklang | 3,8 | 8 (A♭) | 32 (A♭) ‖ 44 51 56 63  [A♭ E♭ A♭ E♭] |
| 12 | 4 | `10:5` | B♭5 | terzloser Quintklang | 5,10 | 10 (B♭) | 34 (B♭) ‖ 46 53 58 65  [B♭ F B♭ F] |

- **Stimmbewegung:** 1→2: -2,-2,-2,-2 (Σ 8); 2→3: -2,-2,-2,-2 (Σ 8); 3→4: +2,+2,+2,+2 (Σ 8); 4→1: +2,+2,+2,+2 (Σ 8)
- **Begründung:** Parallele Quintklänge ohne Terz; Würde ohne Emotionalisierung.
- **Rhythmische Begleitung:** R20 Archaischer Puls 3+3+2, R19 Prozession · Texturprofil T_schwer (Schwere Archaik)
- **Morph-Nachbarn (berechnet):** H79 Trotzige Wacht (Akkord 1→1, Distanz 0 HT, 2 gemeinsame Töne → Morph); H45 Abgrund-Abstieg (Akkord 1→1, Distanz 0 HT, 2 gemeinsame Töne → Morph); H47 Wüstenzug (Akkord 1→1, Distanz 3 HT, 2 gemeinsame Töne → Morph); H61 Eisenschritt (Akkord 1→1, Distanz 0 HT, 2 gemeinsame Töne → Morph)
- **Quellenbezug:** Q2 (open harmonies), Q9 [FAN] · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H36 · Dorischer Horizont

- **Ausdruck:** Weite, Stolz, leise
- **XY:** X 0.48 · Y 0.26 · Einflussradius σ 0.078
- **Harmoniesystem / Modus:** modal · dorisch
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:m@8 5:M@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 8 | 8 | `5:M` | F | Dur-Dreiklang | 0,5,9 | 5 (F) | 41 (F) ‖ 53 57 60 65  [F A C F] |

- **Stimmbewegung:** 1→2: +2,+2,0,-2 (Σ 6); 2→1: -2,-2,0,+2 (Σ 6)
- **Begründung:** Moll-Tonika zu Dur-Subdominante: Grundton bleibt liegen, nur zwei Stimmen steigen je einen Ganzton.
- **Rhythmische Begleitung:** R25 Reiterpuls, R01 Atemfläche, R15 Triolische Welle · Texturprofil T_lyrisch (Lyrische Begleitung)
- **Morph-Nachbarn (berechnet):** H10 Hexatonischer Zyklus (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H32 Edle Trauer (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H33 Ruinenkönig (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H37 Sehnsuchtsweite (Akkord 1→1, Distanz 1 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q1 (Fig. 4), Q12 (i–IV = wonderment/transcendence) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial
- **Hinweis:** Stimmführungsangabe siehe berechnete Bewegung im Katalog.

## L08 · Weite Lande

*Zentrum X 0.60 · Y 0.32 — Reise, Natur, Sehnsucht, Erhabenheit*

### H37 · Sehnsuchtsweite

- **Ausdruck:** Sehnsucht, Fernweh
- **XY:** X 0.55 · Y 0.24 · Einflussradius σ 0.087
- **Harmoniesystem / Modus:** diatonisch · äolisch mit Farbtönen
- **Pedal:** keins
- **Periode:** 6 Takte 4/4 · Folge: `0:madd9@8 8:maj7@8 3:M@4 10:sus4@2 10:M@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:madd9` | Cm(add9) | Moll mit hinzugefügter None | 0,2,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 62  [E♭ G C D] |
| 8 | 8 | `8:maj7` | A♭maj7 | Dur mit großer Septime | 0,3,7,8 | 8 (A♭) | 32 (A♭) ‖ 51 56 60 67  [E♭ A♭ C G] |
| 16 | 4 | `3:M` | E♭ | Dur-Dreiklang | 3,7,10 | 3 (E♭) | 39 (E♭) ‖ 51 58 63 67  [E♭ B♭ E♭ G] |
| 20 | 2 | `10:sus4` | B♭sus4 | Quartvorhalt-Klang (sus4) | 3,5,10 | 10 (B♭) | 34 (B♭) ‖ 51 58 63 65  [E♭ B♭ E♭ F] |
| 22 | 2 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | 10 (B♭) | 34 (B♭) ‖ 53 58 62 65  [F B♭ D F] |

- **Stimmbewegung:** 1→2: 0,+1,0,+5 (Σ 6); 2→3: 0,+2,+3,0 (Σ 5); 3→4: 0,0,0,-2 (Σ 2); 4→5: +2,0,-1,0 (Σ 3); 5→1: -2,-3,-2,-3 (Σ 10)
- **Begründung:** Moll mit None öffnet zu ♭VI-maj7 und ♭III; Quartvorhalt auf ♭VII.
- **Rhythmische Begleitung:** R14 Langsame Wellenarpeggien, R05 Wandernder Bass · Texturprofil T_lyrisch (Lyrische Begleitung)
- **Morph-Nachbarn (berechnet):** H17 Sternenlicht über Ruinen (Akkord 2→4, Distanz 0 HT, 4 gemeinsame Töne → Morph); H36 Dorischer Horizont (Akkord 1→1, Distanz 1 HT, 3 gemeinsame Töne → Morph); H19 Wehmütiger Abstieg (Akkord 1→1, Distanz 1 HT, 3 gemeinsame Töne → Morph); H18 Abschiedsglanz (Akkord 5→2, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H38 · Lydische Weite

- **Ausdruck:** Natur, Weite, Staunen
- **XY:** X 0.70 · Y 0.31 · Einflussradius σ 0.085
- **Harmoniesystem / Modus:** modal · lydisch mit bewegtem Bass
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:M@4 2:M@4 9:m@4 2:M/6@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 55 60 64 67  [G C E G] |
| 4 | 4 | `2:M` | D | Dur-Dreiklang | 2,6,9 | 2 (D) | 38 (D) ‖ 57 62 66 69  [A D F♯ A] |
| 8 | 4 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | 9 (A) | 33 (A) ‖ 57 60 64 69  [A C E A] |
| 12 | 4 | `2:M/6` | D/F♯ | Dur-Dreiklang | 2,6,9 | 6 (F♯) | 30 (F♯) ‖ 57 62 66 69  [A D F♯ A] |

- **Stimmbewegung:** 1→2: +2,+2,+2,+2 (Σ 8); 2→3: 0,-2,-2,0 (Σ 4); 3→4: 0,+2,+2,0 (Σ 4); 4→1: -2,-2,-2,-2 (Σ 8)
- **Begründung:** Dur-II als lydische Aufhellung, vi als Ruhepunkt, D/F♯ führt zurück.
- **Rhythmische Begleitung:** R14 Langsame Wellenarpeggien, R25 Reiterpuls · Texturprofil T_lyrisch (Lyrische Begleitung)
- **Morph-Nachbarn (berechnet):** H19 Wehmütiger Abstieg (Akkord 3→3, Distanz 0 HT, 3 gemeinsame Töne → Morph); H41 Hymnische Wärme (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H39 Würdiges Ankommen (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H42 Ländliches Kreisen (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H39 · Würdiges Ankommen

- **Ausdruck:** Ankunft, Erhabenheit
- **XY:** X 0.72 · Y 0.43 · Einflussradius σ 0.085
- **Harmoniesystem / Modus:** modal · äolisch-Dur-Mischung (♭VI–♭VII–I)
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:M@4 9:m@4 8:M@4 10:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 4 | 4 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | 9 (A) | 33 (A) ‖ 52 57 60 69  [E A C A] |
| 8 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | 8 (A♭) | 32 (A♭) ‖ 51 56 60 68  [E♭ A♭ C A♭] |
| 12 | 4 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | 10 (B♭) | 34 (B♭) ‖ 53 58 62 70  [F B♭ D B♭] |

- **Stimmbewegung:** 1→2: 0,+2,0,+2 (Σ 4); 2→3: -1,-1,0,-1 (Σ 3); 3→4: +2,+2,+2,+2 (Σ 8); 4→1: -1,-3,-2,-3 (Σ 9)
- **Begründung:** Von vi rückt der Bass chromatisch auf ♭VI; ♭VII führt zurück zur Tonika.
- **Rhythmische Begleitung:** R11 Hymnenpuls, R19 Prozession · Texturprofil T_heroisch (Heroische Entwicklung)
- **Morph-Nachbarn (berechnet):** H43 Morgengrauen (Akkord 1→4, Distanz 0 HT, 3 gemeinsame Töne → Morph); H42 Ländliches Kreisen (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H38 Lydische Weite (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H55 Pantriadische Brücke (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q1 (Fig. 6), Q6 (♭VII = antik) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H40 · Tritonus-Pendel

- **Ausdruck:** uralte Natur, erwachende Wesen
- **XY:** X 0.44 · Y 0.38 · Einflussradius σ 0.094
- **Harmoniesystem / Modus:** chromatisch-mediantisch · Dur-Dreiklänge im Tritonusabstand
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:M@8 6:M@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 8 | 8 | `6:M` | F♯ | Dur-Dreiklang | 1,6,10 | 6 (F♯) | 30 (F♯) ‖ 49 54 58 66  [D♭ F♯ B♭ F♯] |

- **Stimmbewegung:** 1→2: -3,-1,-2,-1 (Σ 7); 2→1: +3,+1,+2,+1 (Σ 7)
- **Begründung:** Kein gemeinsamer Ton; Verbindung nur über stufige Stimmen. Fremd, aber nicht bedrohlich.
- **Rhythmische Begleitung:** R19 Prozession, R32 Hemiolen-Trommel (3er-Zyklus) · Texturprofil T_schwer (Schwere Archaik)
- **Morph-Nachbarn (berechnet):** H10 Hexatonischer Zyklus (Akkord 1→6, Distanz 0 HT, 3 gemeinsame Töne → Morph); H47 Wüstenzug (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H32 Edle Trauer (Akkord 1→1, Distanz 1 HT, 2 gemeinsame Töne → Morph); H52 Fall und Erlösung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q9 [FAN] (Ents: Dur-Triaden im Tritonus) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

## L09 · Aufbruch

*Zentrum X 0.84 · Y 0.38 — Zuversicht, Wanderschaft, Hymne*

### H41 · Hymnische Wärme

- **Ausdruck:** Geborgenheit, Dank
- **XY:** X 0.82 · Y 0.30 · Einflussradius σ 0.099
- **Harmoniesystem / Modus:** diatonisch · ionisch
- **Pedal:** keins
- **Periode:** 8 Takte 4/4 · Folge: `0:M@4 4:m@4 5:M@4 0:M/4@4 2:m7@4 7:sus4@2 7:M@2 0:M@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 4 | 4 | `4:m` | Em | Moll-Dreiklang | 4,7,11 | 4 (E) | 40 (E) ‖ 52 55 59 67  [E G B G] |
| 8 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | 5 (F) | 41 (F) ‖ 53 57 60 65  [F A C F] |
| 12 | 4 | `0:M/4` | C/E | Dur-Dreiklang | 0,4,7 | 4 (E) | 40 (E) ‖ 52 55 60 67  [E G C G] |
| 16 | 4 | `2:m7` | Dm7 | Moll mit kleiner Septime | 0,2,5,9 | 2 (D) | 38 (D) ‖ 50 53 60 69  [D F C A] |
| 20 | 2 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | 7 (G) | 31 (G) ‖ 50 55 60 67  [D G C G] |
| 22 | 2 | `7:M` | G | Dur-Dreiklang | 2,7,11 | 7 (G) | 31 (G) ‖ 50 55 59 67  [D G B G] |
| 24 | 8 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |

- **Stimmbewegung:** 1→2: 0,0,-1,0 (Σ 1); 2→3: +1,+2,+1,-2 (Σ 6); 3→4: -1,-2,0,+2 (Σ 5); 4→5: -2,-2,0,+2 (Σ 6); 5→6: 0,+2,0,-2 (Σ 4); 6→7: 0,0,-1,0 (Σ 1); 7→8: +2,0,+1,0 (Σ 3); 8→1: 0,0,0,0 (Σ 0)
- **Begründung:** Choralsatz mit Gegenbewegung von Sopran und Bass, Quartvorhalt vor der Dominante.
- **Rhythmische Begleitung:** R11 Hymnenpuls, R12 Schreitbass · Texturprofil T_pastoral (Pastorale Wärme)
- **Morph-Nachbarn (berechnet):** H25 Hobbit-Pastorale (Akkord 5→6, Distanz 0 HT, 4 gemeinsame Töne → Morph); H42 Ländliches Kreisen (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H38 Lydische Weite (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H39 Würdiges Ankommen (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q2 (Hymn-Setting, Adams) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H42 · Ländliches Kreisen

- **Ausdruck:** Wanderlust, Alltag
- **XY:** X 0.80 · Y 0.41 · Einflussradius σ 0.095
- **Harmoniesystem / Modus:** modal · mixolydisch
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:M@4 10:M@4 5:M@4 0:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 4 | 4 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | 10 (B♭) | 34 (B♭) ‖ 50 53 58 65  [D F B♭ F] |
| 8 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | 5 (F) | 29 (F) ‖ 48 53 57 65  [C F A F] |
| 12 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 48 52 55 67  [C E G G] |

- **Stimmbewegung:** 1→2: -2,-2,-2,-2 (Σ 8); 2→3: -2,0,-1,0 (Σ 3); 3→4: 0,-1,-2,+2 (Σ 5); 4→1: +4,+3,+5,0 (Σ 12)
- **Begründung:** Doppelt-plagale Kreisbewegung I–♭VII–IV–I.
- **Rhythmische Begleitung:** R08 Dorfschritt, R23 Achtel-Ostinato · Texturprofil T_pastoral (Pastorale Wärme)
- **Morph-Nachbarn (berechnet):** H39 Würdiges Ankommen (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H41 Hymnische Wärme (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H43 Morgengrauen (Akkord 1→4, Distanz 0 HT, 3 gemeinsame Töne → Morph); H44 Aufbruchsfanfare (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q6 (♭VII = folk) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H43 · Morgengrauen

- **Ausdruck:** Hoffnung keimt
- **XY:** X 0.67 · Y 0.45 · Einflussradius σ 0.095
- **Harmoniesystem / Modus:** hybrid · Moll → terzlos → Dur
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:m@4 5:M@4 0:sus2@4 0:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 4 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | 5 (F) | 41 (F) ‖ 53 57 60 65  [F A C F] |
| 8 | 4 | `0:sus2` | Csus2 | Sekundvorhalt-Klang (sus2) | 0,2,7 | 0 (C) | 36 (C) ‖ 50 55 60 67  [D G C G] |
| 12 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |

- **Stimmbewegung:** 1→2: +2,+2,0,-2 (Σ 6); 2→3: -3,-2,0,+2 (Σ 7); 3→4: +2,0,0,0 (Σ 2); 4→1: -1,0,0,0 (Σ 1)
- **Begründung:** Terz verschwindet (sus2) und kehrt als Dur-Terz zurück: Hoffnung ohne Kitsch.
- **Rhythmische Begleitung:** R17 Sanftes Anschwellen, R14 Langsame Wellenarpeggien · Texturprofil T_lyrisch (Lyrische Begleitung)
- **Morph-Nachbarn (berechnet):** H39 Würdiges Ankommen (Akkord 4→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H51 Hoffnung im Moll (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H42 Ländliches Kreisen (Akkord 2→3, Distanz 0 HT, 3 gemeinsame Töne → Morph); H55 Pantriadische Brücke (Akkord 4→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung aus Q5 (Moll→Dur-Erlösung) · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H44 · Aufbruchsfanfare

- **Ausdruck:** Aufbruch, Zuversicht
- **XY:** X 0.84 · Y 0.54 · Einflussradius σ 0.095
- **Harmoniesystem / Modus:** modal · mixolydisch
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:M@4 10:M@2 5:M@2 0:M@4 7:sus4@2 7:M@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 55 60 64 67  [G C E G] |
| 4 | 2 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | 10 (B♭) | 34 (B♭) ‖ 53 58 62 65  [F B♭ D F] |
| 6 | 2 | `5:M` | F | Dur-Dreiklang | 0,5,9 | 5 (F) | 29 (F) ‖ 53 57 60 65  [F A C F] |
| 8 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 12 | 2 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | 7 (G) | 31 (G) ‖ 50 55 60 67  [D G C G] |
| 14 | 2 | `7:M` | G | Dur-Dreiklang | 2,7,11 | 7 (G) | 31 (G) ‖ 50 55 59 67  [D G B G] |

- **Stimmbewegung:** 1→2: -2,-2,-2,-2 (Σ 8); 2→3: 0,-1,-2,0 (Σ 3); 3→4: -1,-2,0,+2 (Σ 5); 4→5: -2,0,0,0 (Σ 2); 5→6: 0,0,-1,0 (Σ 1); 6→1: +5,+5,+5,0 (Σ 15)
- **Begründung:** ♭VII–IV als Volkston, Dominante nur mit Vorhalt.
- **Rhythmische Begleitung:** R26 Heldengeste, R25 Reiterpuls · Texturprofil T_heroisch (Heroische Entwicklung)
- **Morph-Nachbarn (berechnet):** H55 Pantriadische Brücke (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H57 Gefährten-Sammlung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H42 Ländliches Kreisen (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H39 Würdiges Ankommen (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q6 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## L10 · Abgrund

*Zentrum X 0.18 · Y 0.56 — Bedrohung, Tiefe, Fremdheit in Bewegung*

### H45 · Abgrund-Abstieg

- **Ausdruck:** Tiefe, Gefahr
- **XY:** X 0.18 · Y 0.56 · Einflussradius σ 0.085
- **Harmoniesystem / Modus:** modal · äolisch → Tritonus, terzlos
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:5@4 10:5@4 8:5@4 7:5@2 6:tt@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:5` | C5 | terzloser Quintklang | 0,7 | 0 (C) | 36 (C) ‖ 43 48 60 67  [G C C G] |
| 4 | 4 | `10:5` | B♭5 | terzloser Quintklang | 5,10 | 10 (B♭) | 34 (B♭) ‖ 41 46 58 65  [F B♭ B♭ F] |
| 8 | 4 | `8:5` | A♭5 | terzloser Quintklang | 3,8 | 8 (A♭) | 32 (A♭) ‖ 39 44 56 63  [E♭ A♭ A♭ E♭] |
| 12 | 2 | `7:5` | G5 | terzloser Quintklang | 2,7 | 7 (G) | 31 (G) ‖ 38 43 55 62  [D G G D] |
| 14 | 2 | `6:tt` | F♯–C (Tritonus) | Tritonus-Dyade | 0,6 | 6 (F♯) | 30 (F♯) ‖ 42 48 54 60  [F♯ C F♯ C] |

- **Stimmbewegung:** 1→2: -2,-2,-2,-2 (Σ 8); 2→3: -2,-2,-2,-2 (Σ 8); 3→4: -1,-1,-1,-1 (Σ 4); 4→5: +4,+5,-1,-2 (Σ 12); 5→1: +1,0,+6,+7 (Σ 14)
- **Begründung:** Parallele Quinten fallen; die letzte Quinte schrumpft zum Tritonus.
- **Rhythmische Begleitung:** R20 Archaischer Puls 3+3+2, R18 Ferne Störung · Texturprofil T_schwer (Schwere Archaik)
- **Morph-Nachbarn (berechnet):** H61 Eisenschritt (Akkord 1→1, Distanz 0 HT, 2 gemeinsame Töne → Morph); H35 Grenzwacht-Quintsäulen (Akkord 1→1, Distanz 0 HT, 2 gemeinsame Töne → Morph); H79 Trotzige Wacht (Akkord 1→1, Distanz 0 HT, 2 gemeinsame Töne → Morph); H46 Phrygische Drohung (Akkord 1→1, Distanz 3 HT, 2 gemeinsame Töne → Morph)
- **Quellenbezug:** Q9 [FAN] (Moria: Quinte fällt zum Tritonus) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H46 · Phrygische Drohung

- **Ausdruck:** Bedrohung, Fremdheit
- **XY:** X 0.12 · Y 0.50 · Einflussradius σ 0.082
- **Harmoniesystem / Modus:** modal · phrygisch
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:m@4 1:M@4 8:M@4 7:o@2 1:M@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| 4 | 4 | `1:M` | D♭ | Dur-Dreiklang | 1,5,8 | 1 (D♭) | 37 (D♭) ‖ 49 56 61 65  [D♭ A♭ D♭ F] |
| 8 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | 8 (A♭) | 32 (A♭) ‖ 51 56 60 63  [E♭ A♭ C E♭] |
| 12 | 2 | `7:o` | G° | verminderter Dreiklang | 1,7,10 | 7 (G) | 31 (G) ‖ 49 55 58 61  [D♭ G B♭ D♭] |
| 14 | 2 | `1:M` | D♭ | Dur-Dreiklang | 1,5,8 | 1 (D♭) | 37 (D♭) ‖ 49 53 56 61  [D♭ F A♭ D♭] |

- **Stimmbewegung:** 1→2: +1,+1,+1,+2 (Σ 5); 2→3: +2,0,-1,-2 (Σ 5); 3→4: -2,-1,-2,-2 (Σ 7); 4→5: 0,-2,-2,0 (Σ 4); 5→1: -1,+2,+4,+2 (Σ 9)
- **Begründung:** Phrygische ♭II und verminderter v als modale (nicht dominantische) Spannung.
- **Rhythmische Begleitung:** R22 Lauernde Lücke, R21 Trauermarsch · Texturprofil T_schwer (Schwere Archaik)
- **Morph-Nachbarn (berechnet):** H31 Verminderte Schlinge (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H48 Bedrohte Wacht (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H28 Schattenplagal (Akkord 1→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H47 Wüstenzug (Akkord 2→3, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H47 · Wüstenzug

- **Ausdruck:** Fremde Heere, alte Kulturen
- **XY:** X 0.30 · Y 0.54 · Einflussradius σ 0.076
- **Harmoniesystem / Modus:** modal · Hijaz in Bewegung
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:M@4 5:m@4 1:M@2 10:m@2 0:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 48 55 60 64  [C G C E] |
| 4 | 4 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | 5 (F) | 41 (F) ‖ 48 56 60 65  [C A♭ C F] |
| 8 | 2 | `1:M` | D♭ | Dur-Dreiklang | 1,5,8 | 1 (D♭) | 37 (D♭) ‖ 49 56 61 65  [D♭ A♭ D♭ F] |
| 10 | 2 | `10:m` | B♭m | Moll-Dreiklang | 1,5,10 | 10 (B♭) | 34 (B♭) ‖ 49 58 61 65  [D♭ B♭ D♭ F] |
| 12 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 48 55 60 64  [C G C E] |

- **Stimmbewegung:** 1→2: 0,+1,0,+1 (Σ 2); 2→3: +1,0,+1,0 (Σ 2); 3→4: 0,+2,0,0 (Σ 2); 4→5: -1,-3,-1,-1 (Σ 6); 5→1: 0,0,0,0 (Σ 0)
- **Begründung:** Akkorde ausschließlich aus Hijaz-Tonvorrat; Dur-Tonika klingt durch ♭2 und ♭6 dunkel.
- **Rhythmische Begleitung:** R20 Archaischer Puls 3+3+2, R31 Hinkender Zug (7er-Zyklus) · Texturprofil T_schwer (Schwere Archaik)
- **Morph-Nachbarn (berechnet):** H34 Neapolitanische Klage (Akkord 2→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H46 Phrygische Drohung (Akkord 3→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H40 Tritonus-Pendel (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H79 Trotzige Wacht (Akkord 1→2, Distanz 1 HT, 2 gemeinsame Töne → Morph)
- **Quellenbezug:** Q2 (Hijaz), Q4 (östliche Modalität Mordor) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H48 · Bedrohte Wacht

- **Ausdruck:** Belauerung, Eingeschlossensein
- **XY:** X 0.24 · Y 0.63 · Einflussradius σ 0.076
- **Harmoniesystem / Modus:** chromatisch-dissonant · Moll mit Tritonus-Klang über Pedal
- **Pedal:** 0 (C) · MIDI 36
- **Periode:** 4 Takte 4/4 · Folge: `0:m@4 6:M/0@4 0:m@4 2:ø7/0@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| 4 | 4 | `6:M/0` | F♯/C | Dur-Dreiklang | 1,6,10 | 0 (C) | 36 (C) ‖ 49 54 58 61  [D♭ F♯ B♭ D♭] |
| 8 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| 12 | 4 | `2:ø7/0` | Dø7/C | halbverminderter Septakkord | 0,2,5,8 | 0 (C) | 36 (C) ‖ 48 56 62 65  [C A♭ D F] |

- **Stimmbewegung:** 1→2: +1,-1,-2,-2 (Σ 6); 2→3: -1,+1,+2,+2 (Σ 6); 3→4: 0,+1,+2,+2 (Σ 5); 4→1: 0,-1,-2,-2 (Σ 5)
- **Begründung:** F♯-Dur über C-Pedal (Tritonus zum Bass) wechselt mit Moll-Tonika; Dø7 als Zwischenstufe.
- **Rhythmische Begleitung:** R22 Lauernde Lücke, R29 Schmiede 3+2 (5er-Zyklus) · Texturprofil T_schwer (Schwere Archaik)
- **Morph-Nachbarn (berechnet):** H63 Dunkler Marsch (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H31 Verminderte Schlinge (Akkord 4→4, Distanz 0 HT, 4 gemeinsame Töne → Morph); H79 Trotzige Wacht (Akkord 1→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H46 Phrygische Drohung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

## L11 · Entschlossenheit

*Zentrum X 0.52 · Y 0.56 — Mobilisierung, Opferbereitschaft, Trotz*

### H49 · Dorischer Aufstieg

- **Ausdruck:** Entschlossenheit
- **XY:** X 0.54 · Y 0.52 · Einflussradius σ 0.090
- **Harmoniesystem / Modus:** modal · dorisch
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:m@4 10:M@4 3:M@4 5:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 4 | 4 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | 10 (B♭) | 34 (B♭) ‖ 50 53 58 65  [D F B♭ F] |
| 8 | 4 | `3:M` | E♭ | Dur-Dreiklang | 3,7,10 | 3 (E♭) | 39 (E♭) ‖ 51 55 58 63  [E♭ G B♭ E♭] |
| 12 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | 5 (F) | 41 (F) ‖ 53 57 60 65  [F A C F] |

- **Stimmbewegung:** 1→2: -1,-2,-2,-2 (Σ 7); 2→3: +1,+2,0,-2 (Σ 5); 3→4: +2,+2,+2,+2 (Σ 8); 4→1: -2,-2,0,+2 (Σ 6)
- **Begründung:** Moll-Tonika, ♭VII, ♭III, Dur-IV: Oberstimme steigt pro Akkord.
- **Rhythmische Begleitung:** R25 Reiterpuls, R27 Marsch · Texturprofil T_heroisch (Heroische Entwicklung)
- **Morph-Nachbarn (berechnet):** H52 Fall und Erlösung (Akkord 1→4, Distanz 0 HT, 3 gemeinsame Töne → Morph); H51 Hoffnung im Moll (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H50 Äolischer Schub (Akkord 1→3, Distanz 0 HT, 3 gemeinsame Töne → Morph); H43 Morgengrauen (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q1, Q12 · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H50 · Äolischer Schub

- **Ausdruck:** Mobilisierung
- **XY:** X 0.46 · Y 0.62 · Einflussradius σ 0.090
- **Harmoniesystem / Modus:** modal · äolisch
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `8:M@4 10:M@4 0:m@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | 8 (A♭) | 32 (A♭) ‖ 51 56 60 63  [E♭ A♭ C E♭] |
| 4 | 4 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | 10 (B♭) | 34 (B♭) ‖ 53 58 62 65  [F B♭ D F] |
| 8 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 55 60 63 67  [G C E♭ G] |

- **Stimmbewegung:** 1→2: +2,+2,+2,+2 (Σ 8); 2→3: +2,+2,+1,+2 (Σ 7); 3→1: -4,-4,-3,-4 (Σ 15)
- **Begründung:** ♭VI–♭VII–i: stufig steigender Bass in die Moll-Tonika.
- **Rhythmische Begleitung:** R27 Marsch, R24 Machina · Texturprofil T_marsch (Marsch und Mobilisierung)
- **Morph-Nachbarn (berechnet):** H79 Trotzige Wacht (Akkord 1→6, Distanz 0 HT, 3 gemeinsame Töne → Morph); H53 Edles Opfer (Akkord 1→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H49 Dorischer Aufstieg (Akkord 2→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H52 Fall und Erlösung (Akkord 3→4, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q1 (Fig. 6) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H51 · Hoffnung im Moll

- **Ausdruck:** Trotz, Morgengrauen
- **XY:** X 0.56 · Y 0.45 · Einflussradius σ 0.085
- **Harmoniesystem / Modus:** hybrid · äolisch → Dur-V
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:m@4 5:m@4 8:M@4 10:M@2 7:M@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 4 | 4 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | 5 (F) | 41 (F) ‖ 53 56 60 65  [F A♭ C F] |
| 8 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | 8 (A♭) | 32 (A♭) ‖ 51 56 60 63  [E♭ A♭ C E♭] |
| 12 | 2 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | 10 (B♭) | 34 (B♭) ‖ 53 58 62 65  [F B♭ D F] |
| 14 | 2 | `7:M` | G | Dur-Dreiklang | 2,7,11 | 7 (G) | 31 (G) ‖ 55 59 62 67  [G B D G] |

- **Stimmbewegung:** 1→2: +2,+1,0,-2 (Σ 5); 2→3: -2,0,0,-2 (Σ 4); 3→4: +2,+2,+2,+2 (Σ 8); 4→5: +2,+1,0,+2 (Σ 5); 5→1: -4,-4,-2,0 (Σ 10)
- **Begründung:** Leitton erscheint erst am Schluss (Dur-V), die Periode endet offen.
- **Rhythmische Begleitung:** R27 Marsch, R12 Schreitbass · Texturprofil T_heroisch (Heroische Entwicklung)
- **Morph-Nachbarn (berechnet):** H49 Dorischer Aufstieg (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H43 Morgengrauen (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H52 Fall und Erlösung (Akkord 1→4, Distanz 0 HT, 3 gemeinsame Töne → Morph); H39 Würdiges Ankommen (Akkord 3→3, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q1 (Gondor-Schluss auf Dur-V) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H52 · Fall und Erlösung

- **Ausdruck:** Opfermut, Läuterung
- **XY:** X 0.58 · Y 0.57 · Einflussradius σ 0.066
- **Harmoniesystem / Modus:** hybrid · Dur mit ♭6-Färbung
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:M@2 0:aug@2 5:M@4 0:m@4 0:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 2 | 2 | `0:aug` | C+ | übermäßiger Dreiklang | 0,4,8 | 0 (C) | 36 (C) ‖ 52 56 60 68  [E A♭ C A♭] |
| 4 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | 5 (F) | 41 (F) ‖ 53 57 60 69  [F A C A] |
| 8 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 12 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |

- **Stimmbewegung:** 1→2: 0,+1,0,+1 (Σ 2); 2→3: +1,+1,0,+1 (Σ 3); 3→4: -2,-2,0,-2 (Σ 6); 4→5: +1,0,0,0 (Σ 1); 5→1: 0,0,0,0 (Σ 0)
- **Begründung:** Quinte steigt zur kleinen Sexte (übermäßiger Dreiklang), Moll-Einschub, Dur-Rückkehr.
- **Rhythmische Begleitung:** R10 Lyrische Begleitung, R26 Heldengeste · Texturprofil T_heroisch (Heroische Entwicklung)
- **Morph-Nachbarn (berechnet):** H49 Dorischer Aufstieg (Akkord 3→4, Distanz 0 HT, 3 gemeinsame Töne → Morph); H80 Weite der Reiter (Akkord 3→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H54 Dur-Erlösung (Akkord 1→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H51 Hoffnung im Moll (Akkord 4→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q4 (ROTK D1/T15: Dreiklang + kleine Sexte) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H53 · Edles Opfer

- **Ausdruck:** Opferbereitschaft
- **XY:** X 0.48 · Y 0.72 · Einflussradius σ 0.094
- **Harmoniesystem / Modus:** diatonisch · harmonisch Moll
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:m@4 8:M@2 5:m@2 7:sus4@2 7:M@2 0:m@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 4 | 2 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | 8 (A♭) | 32 (A♭) ‖ 51 56 60 68  [E♭ A♭ C A♭] |
| 6 | 2 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | 5 (F) | 29 (F) ‖ 53 56 60 68  [F A♭ C A♭] |
| 8 | 2 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | 7 (G) | 31 (G) ‖ 50 55 60 67  [D G C G] |
| 10 | 2 | `7:M` | G | Dur-Dreiklang | 2,7,11 | 7 (G) | 31 (G) ‖ 50 55 59 67  [D G B G] |
| 12 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |

- **Stimmbewegung:** 1→2: 0,+1,0,+1 (Σ 2); 2→3: +2,0,0,0 (Σ 2); 3→4: -3,-1,0,-1 (Σ 5); 4→5: 0,0,-1,0 (Σ 1); 5→6: +1,0,+1,0 (Σ 2); 6→1: 0,0,0,0 (Σ 0)
- **Begründung:** Kadenz mit Vorhalt; das Moll wird nicht erlöst.
- **Rhythmische Begleitung:** R21 Trauermarsch, R26 Heldengeste · Texturprofil T_heroisch (Heroische Entwicklung)
- **Morph-Nachbarn (berechnet):** H50 Äolischer Schub (Akkord 1→3, Distanz 0 HT, 3 gemeinsame Töne → Morph); H68 Verzweifelter Widerstand (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H80 Weite der Reiter (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H56 Ganztonbund (Akkord 2→5, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H79 · Trotzige Wacht

- **Ausdruck:** Standhalten
- **XY:** X 0.40 · Y 0.58 · Einflussradius σ 0.088
- **Harmoniesystem / Modus:** modal · dorisch mit Moll-v
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:5@2 0:m@2 10:5@2 10:M@2 8:5@2 8:M@2 7:5@2 7:m@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `0:5` | C5 | terzloser Quintklang | 0,7 | 0 (C) | 36 (C) ‖ 48 55 60 67  [C G C G] |
| 2 | 2 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 55 63 67  [C G E♭ G] |
| 4 | 2 | `10:5` | B♭5 | terzloser Quintklang | 5,10 | 10 (B♭) | 34 (B♭) ‖ 46 53 65 70  [B♭ F F B♭] |
| 6 | 2 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | 10 (B♭) | 34 (B♭) ‖ 46 53 62 70  [B♭ F D B♭] |
| 8 | 2 | `8:5` | A♭5 | terzloser Quintklang | 3,8 | 8 (A♭) | 32 (A♭) ‖ 44 51 63 68  [A♭ E♭ E♭ A♭] |
| 10 | 2 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | 8 (A♭) | 32 (A♭) ‖ 44 51 60 68  [A♭ E♭ C A♭] |
| 12 | 2 | `7:5` | G5 | terzloser Quintklang | 2,7 | 7 (G) | 31 (G) ‖ 43 50 62 67  [G D D G] |
| 14 | 2 | `7:m` | Gm | Moll-Dreiklang | 2,7,10 | 7 (G) | 31 (G) ‖ 43 50 62 70  [G D D B♭] |

- **Stimmbewegung:** 1→2: 0,0,+3,0 (Σ 3); 2→3: -2,-2,+2,+3 (Σ 9); 3→4: 0,0,-3,0 (Σ 3); 4→5: -2,-2,+1,-2 (Σ 7); 5→6: 0,0,-3,0 (Σ 3); 6→7: -1,-1,+2,-1 (Σ 5); 7→8: 0,0,0,+3 (Σ 3); 8→1: +5,+5,-2,-3 (Σ 15)
- **Begründung:** Jede Stufe erscheint erst terzlos, dann ausformuliert: Klangöffnung als Trotzgeste.
- **Rhythmische Begleitung:** R27 Marsch, R20 Archaischer Puls 3+3+2 · Texturprofil T_marsch (Marsch und Mobilisierung)
- **Morph-Nachbarn (berechnet):** H50 Äolischer Schub (Akkord 2→3, Distanz 0 HT, 3 gemeinsame Töne → Morph); H49 Dorischer Aufstieg (Akkord 2→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H35 Grenzwacht-Quintsäulen (Akkord 1→1, Distanz 0 HT, 2 gemeinsame Töne → Morph); H53 Edles Opfer (Akkord 2→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H80 · Weite der Reiter

- **Ausdruck:** Ritt, Entschlossenheit
- **XY:** X 0.60 · Y 0.66 · Einflussradius σ 0.065
- **Harmoniesystem / Modus:** modal · dorisch im Galopp
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:m@4 5:M@4 2:m/5@4 7:sus4@2 7:m@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 4 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | 5 (F) | 41 (F) ‖ 53 57 60 65  [F A C F] |
| 8 | 4 | `2:m/5` | Dm/F | Moll-Dreiklang | 2,5,9 | 5 (F) | 41 (F) ‖ 53 57 62 65  [F A D F] |
| 12 | 2 | `7:sus4` | Gsus4 | Quartvorhalt-Klang (sus4) | 0,2,7 | 7 (G) | 31 (G) ‖ 55 60 62 67  [G C D G] |
| 14 | 2 | `7:m` | Gm | Moll-Dreiklang | 2,7,10 | 7 (G) | 31 (G) ‖ 55 58 62 67  [G B♭ D G] |

- **Stimmbewegung:** 1→2: +2,+2,0,-2 (Σ 6); 2→3: 0,0,+2,0 (Σ 2); 3→4: +2,+3,0,+2 (Σ 7); 4→5: 0,-2,0,0 (Σ 2); 5→1: -4,-3,-2,0 (Σ 9)
- **Begründung:** Dorische i–IV–ii⁶, Quartvorhalt auf Moll-v.
- **Rhythmische Begleitung:** R25 Reiterpuls, R28 Kriegsverdichtung · Texturprofil T_heroisch (Heroische Entwicklung)
- **Morph-Nachbarn (berechnet):** H54 Dur-Erlösung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H52 Fall und Erlösung (Akkord 1→4, Distanz 0 HT, 3 gemeinsame Töne → Morph); H58 Reiter im Morgenlicht (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H53 Edles Opfer (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q1, Q3 (Rohan, 6er-Takt) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

## L12 · Heroische Entwicklung

*Zentrum X 0.74 · Y 0.66 — Heroik, Wende zum Licht, Gemeinschaft*

### H54 · Dur-Erlösung

- **Ausdruck:** Wende zum Licht
- **XY:** X 0.66 · Y 0.62 · Einflussradius σ 0.063
- **Harmoniesystem / Modus:** hybrid · Moll → Dur (gleicher Grundton)
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:m@8 0:M@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 8 | 8 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |

- **Stimmbewegung:** 1→2: +1,0,0,0 (Σ 1); 2→1: -1,0,0,0 (Σ 1)
- **Begründung:** Nur die Terz steigt um einen Halbton.
- **Rhythmische Begleitung:** R27 Marsch, R17 Sanftes Anschwellen · Texturprofil T_heroisch (Heroische Entwicklung)
- **Morph-Nachbarn (berechnet):** H55 Pantriadische Brücke (Akkord 2→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H80 Weite der Reiter (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H56 Ganztonbund (Akkord 2→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H52 Fall und Erlösung (Akkord 1→4, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q5 Kap. 1 (Ring-Material von Moll nach Dur gewendet) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H55 · Pantriadische Brücke

- **Ausdruck:** Wunder, Wende
- **XY:** X 0.72 · Y 0.58 · Einflussradius σ 0.089
- **Harmoniesystem / Modus:** chromatisch-mediantisch · pantriadisch, Zentrumswechsel
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:M@4 4:M@4 8:M@4 2:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 55 60 64 67  [G C E G] |
| 4 | 4 | `4:M` | E | Dur-Dreiklang | 4,8,11 | 4 (E) | 40 (E) ‖ 56 59 64 68  [A♭ B E A♭] |
| 8 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | 8 (A♭) | 32 (A♭) ‖ 56 60 63 68  [A♭ C E♭ A♭] |
| 12 | 4 | `2:M` | D | Dur-Dreiklang | 2,6,9 | 2 (D) | 38 (D) ‖ 54 57 62 69  [F♯ A D A] |

- **Stimmbewegung:** 1→2: +1,-1,0,+1 (Σ 3); 2→3: 0,+1,-1,0 (Σ 2); 3→4: -2,-3,-1,+1 (Σ 7); 4→1: +1,+3,+2,-2 (Σ 8)
- **Begründung:** Dur-Dreiklänge in Großterzen, dann Ganzton-Schritt in ein neues Zentrum (D).
- **Rhythmische Begleitung:** R15 Triolische Welle, R24 Machina · Texturprofil T_heroisch (Heroische Entwicklung)
- **Morph-Nachbarn (berechnet):** H54 Dur-Erlösung (Akkord 1→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H57 Gefährten-Sammlung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H44 Aufbruchsfanfare (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H43 Morgengrauen (Akkord 1→4, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q6 Kap. 5 (Gandalf’s Escape, pantriadisch) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial
- **Hinweis:** Endet auf neuem Zentrum (+2). Für Loop: Periode transponiert sich bei Wiederholung um +2 oder kehrt per regulärem Wechsel zurück.

### H56 · Ganztonbund

- **Ausdruck:** Bündnis, Aufbruch ins Ungewisse
- **XY:** X 0.62 · Y 0.70 · Einflussradius σ 0.063
- **Harmoniesystem / Modus:** chromatisch-mediantisch · Ganzton-Kette von Dur-Dreiklängen
- **Pedal:** keins
- **Periode:** 3 Takte 4/4 · Folge: `0:M@2 2:M@2 4:M@2 6:M@2 8:M@2 10:M@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 2 | 2 | `2:M` | D | Dur-Dreiklang | 2,6,9 | 2 (D) | 38 (D) ‖ 50 54 62 69  [D F♯ D A] |
| 4 | 2 | `4:M` | E | Dur-Dreiklang | 4,8,11 | 4 (E) | 40 (E) ‖ 52 56 64 71  [E A♭ E B] |
| 6 | 2 | `6:M` | F♯ | Dur-Dreiklang | 1,6,10 | 6 (F♯) | 42 (F♯) ‖ 54 58 66 73  [F♯ B♭ F♯ D♭] |
| 8 | 2 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | 8 (A♭) | 32 (A♭) ‖ 51 56 68 72  [E♭ A♭ A♭ C] |
| 10 | 2 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | 10 (B♭) | 34 (B♭) ‖ 53 58 70 74  [F B♭ B♭ D] |

- **Stimmbewegung:** 1→2: -2,-1,+2,+2 (Σ 7); 2→3: +2,+2,+2,+2 (Σ 8); 3→4: +2,+2,+2,+2 (Σ 8); 4→5: -3,-2,+2,-1 (Σ 8); 5→6: +2,+2,+2,+2 (Σ 8); 6→1: -1,-3,-10,-7 (Σ 21)
- **Begründung:** Parallel geführte Dur-Dreiklänge im Ganztonabstand; Zyklus schließt nach 6 Schritten.
- **Rhythmische Begleitung:** R24 Machina, R25 Reiterpuls · Texturprofil T_heroisch (Heroische Entwicklung)
- **Morph-Nachbarn (berechnet):** H58 Reiter im Morgenlicht (Akkord 1→4, Distanz 0 HT, 3 gemeinsame Töne → Morph); H54 Dur-Erlösung (Akkord 1→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H52 Fall und Erlösung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H53 Edles Opfer (Akkord 5→2, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q9 [FAN] (Ganzton-Akkordkette) · **Sicherheit:** A – eigene Analyse · **Stufe:** B – Erweiterung
- **Hinweis:** Sequenzmodell: bei Wiederholung Oktavversetzung der Oberstimmen (Registerwechsel) statt Rücksprung im Satz.

### H57 · Gefährten-Sammlung

- **Ausdruck:** Zusammenhalt, Gemeinschaft
- **XY:** X 0.76 · Y 0.64 · Einflussradius σ 0.071
- **Harmoniesystem / Modus:** modal · Dur mit ♭III und ♭VII
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:M@4 3:M@4 5:M@2 7:M@2 0:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 4 | 4 | `3:M` | E♭ | Dur-Dreiklang | 3,7,10 | 3 (E♭) | 39 (E♭) ‖ 51 55 58 67  [E♭ G B♭ G] |
| 8 | 2 | `5:M` | F | Dur-Dreiklang | 0,5,9 | 5 (F) | 41 (F) ‖ 53 57 60 65  [F A C F] |
| 10 | 2 | `7:M` | G | Dur-Dreiklang | 2,7,11 | 7 (G) | 31 (G) ‖ 55 59 62 67  [G B D G] |
| 12 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 55 60 64 67  [G C E G] |

- **Stimmbewegung:** 1→2: -1,0,-2,0 (Σ 3); 2→3: +2,+2,+2,-2 (Σ 8); 3→4: +2,+2,+2,+2 (Σ 8); 4→5: 0,+1,+2,0 (Σ 3); 5→1: -3,-5,-4,0 (Σ 12)
- **Begründung:** Bass steigt I–♭III–IV–V–I; ♭III als heroische Mediante.
- **Rhythmische Begleitung:** R26 Heldengeste, R27 Marsch · Texturprofil T_heroisch (Heroische Entwicklung)
- **Morph-Nachbarn (berechnet):** H59 Aufsteigender Bass zum Licht (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H55 Pantriadische Brücke (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H54 Dur-Erlösung (Akkord 1→2, Distanz 0 HT, 3 gemeinsame Töne → Morph); H44 Aufbruchsfanfare (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q9 [FAN] (I–♭III–I-Färbung), Q6 · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H58 · Reiter im Morgenlicht

- **Ausdruck:** Angriff, Durchbruch
- **XY:** X 0.66 · Y 0.76 · Einflussradius σ 0.082
- **Harmoniesystem / Modus:** modal · dorisch → Dur
- **Pedal:** keins
- **Periode:** 2 Takte 4/4 · Folge: `0:m@2 10:M@2 5:M@2 0:M@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 2 | 2 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | 10 (B♭) | 34 (B♭) ‖ 50 53 58 65  [D F B♭ F] |
| 4 | 2 | `5:M` | F | Dur-Dreiklang | 0,5,9 | 5 (F) | 29 (F) ‖ 48 53 57 65  [C F A F] |
| 6 | 2 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 48 52 55 67  [C E G G] |

- **Stimmbewegung:** 1→2: -1,-2,-2,-2 (Σ 7); 2→3: -2,0,-1,0 (Σ 3); 3→4: 0,-1,-2,+2 (Σ 5); 4→1: +3,+3,+5,0 (Σ 11)
- **Begründung:** Schnelle dorische Kette, Picardie-Schluss auf Dur.
- **Rhythmische Begleitung:** R25 Reiterpuls, R28 Kriegsverdichtung · Texturprofil T_heroisch (Heroische Entwicklung)
- **Morph-Nachbarn (berechnet):** H56 Ganztonbund (Akkord 2→6, Distanz 0 HT, 3 gemeinsame Töne → Morph); H70 Sieg mit Narben (Akkord 4→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H80 Weite der Reiter (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H54 Dur-Erlösung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q1 (Rohan dorisch), Q3 (Rohan-Klage↔Angriff) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H59 · Aufsteigender Bass zum Licht

- **Ausdruck:** Heroische Steigerung
- **XY:** X 0.80 · Y 0.70 · Einflussradius σ 0.101
- **Harmoniesystem / Modus:** diatonisch · ionisch mit ♭VII
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:M@2 0:M/4@2 5:M@2 5:M/9@2 10:M@2 7:M/11@2 0:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 2 | 2 | `0:M/4` | C/E | Dur-Dreiklang | 0,4,7 | 4 (E) | 40 (E) ‖ 52 55 60 67  [E G C G] |
| 4 | 2 | `5:M` | F | Dur-Dreiklang | 0,5,9 | 5 (F) | 41 (F) ‖ 53 57 60 65  [F A C F] |
| 6 | 2 | `5:M/9` | F/A | Dur-Dreiklang | 0,5,9 | 9 (A) | 33 (A) ‖ 53 57 60 65  [F A C F] |
| 8 | 2 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | 10 (B♭) | 34 (B♭) ‖ 53 58 62 65  [F B♭ D F] |
| 10 | 2 | `7:M/11` | G/B | Dur-Dreiklang | 2,7,11 | 11 (B) | 35 (B) ‖ 55 59 62 67  [G B D G] |
| 12 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 55 60 64 67  [G C E G] |

- **Stimmbewegung:** 1→2: 0,0,0,0 (Σ 0); 2→3: +1,+2,0,-2 (Σ 5); 3→4: 0,0,0,0 (Σ 0); 4→5: 0,+1,+2,0 (Σ 3); 5→6: +2,+1,0,+2 (Σ 5); 6→7: 0,+1,+2,0 (Σ 3); 7→1: -3,-5,-4,0 (Σ 12)
- **Begründung:** Bass steigt C–E–F–A–B♭–B–C; Oberstimmen gegenläufig.
- **Rhythmische Begleitung:** R26 Heldengeste, R24 Machina · Texturprofil T_heroisch (Heroische Entwicklung)
- **Morph-Nachbarn (berechnet):** H57 Gefährten-Sammlung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H72 Lichtdurchbruch (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H55 Pantriadische Brücke (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H74 Krönungsglocken (Akkord 6→4, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

## L13 · Maschine

*Zentrum X 0.07 · Y 0.82 — Industrie, Krieg, mechanische Gewalt*

### H60 · Hammer-Wechsel

- **Ausdruck:** Industrie, Kampf
- **XY:** X 0.06 · Y 0.78 · Einflussradius σ 0.099
- **Harmoniesystem / Modus:** chromatisch-dissonant · Moll-Moll Kleinterz
- **Pedal:** keins
- **Periode:** 1 Takte 4/4 · Folge: `0:m@2 3:m@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| 2 | 2 | `3:m` | E♭m | Moll-Dreiklang | 3,6,10 | 3 (E♭) | 39 (E♭) ‖ 46 54 58 63  [B♭ F♯ B♭ E♭] |

- **Stimmbewegung:** 1→2: -2,-1,-2,0 (Σ 5); 2→1: +2,+1,+2,0 (Σ 5)
- **Begründung:** Zwei Moll-Dreiklänge im Kleinterzabstand, gehämmert.
- **Rhythmische Begleitung:** R29 Schmiede 3+2 (5er-Zyklus), R30 Schmiede 2+3 (5er-Zyklus), R24 Machina · Texturprofil T_maschine (Maschine)
- **Morph-Nachbarn (berechnet):** H63 Dunkler Marsch (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H65 Untergang (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H62 Sekundmacht (Akkord 1→1, Distanz 1 HT, 3 gemeinsame Töne → Morph); H48 Bedrohte Wacht (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q9 [FAN] (Uruk-hai), Q2 (Isengart-Rhythmus) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

### H61 · Eisenschritt

- **Ausdruck:** mechanische Bedrohung
- **XY:** X 0.10 · Y 0.70 · Einflussradius σ 0.110
- **Harmoniesystem / Modus:** chromatisch-dissonant · chromatische Quintklänge
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:5@4 1:5@2 0:5@2 10:5@2 11:5@2 0:5@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:5` | C5 | terzloser Quintklang | 0,7 | 0 (C) | 36 (C) ‖ 43 48 60 67  [G C C G] |
| 4 | 2 | `1:5` | D♭5 | terzloser Quintklang | 1,8 | 1 (D♭) | 37 (D♭) ‖ 44 49 61 68  [A♭ D♭ D♭ A♭] |
| 6 | 2 | `0:5` | C5 | terzloser Quintklang | 0,7 | 0 (C) | 36 (C) ‖ 43 48 60 67  [G C C G] |
| 8 | 2 | `10:5` | B♭5 | terzloser Quintklang | 5,10 | 10 (B♭) | 34 (B♭) ‖ 41 46 58 65  [F B♭ B♭ F] |
| 10 | 2 | `11:5` | B5 | terzloser Quintklang | 6,11 | 11 (B) | 35 (B) ‖ 42 47 59 66  [F♯ B B F♯] |
| 12 | 4 | `0:5` | C5 | terzloser Quintklang | 0,7 | 0 (C) | 36 (C) ‖ 43 48 60 67  [G C C G] |

- **Stimmbewegung:** 1→2: +1,+1,+1,+1 (Σ 4); 2→3: -1,-1,-1,-1 (Σ 4); 3→4: -2,-2,-2,-2 (Σ 8); 4→5: +1,+1,+1,+1 (Σ 4); 5→6: +1,+1,+1,+1 (Σ 4); 6→1: 0,0,0,0 (Σ 0)
- **Begründung:** Terzlose Quintklänge im Halbtonumfeld der Tonika.
- **Rhythmische Begleitung:** R29 Schmiede 3+2 (5er-Zyklus), R31 Hinkender Zug (7er-Zyklus) · Texturprofil T_maschine (Maschine)
- **Morph-Nachbarn (berechnet):** H45 Abgrund-Abstieg (Akkord 1→1, Distanz 0 HT, 2 gemeinsame Töne → Morph); H79 Trotzige Wacht (Akkord 1→1, Distanz 0 HT, 2 gemeinsame Töne → Morph); H60 Hammer-Wechsel (Akkord 1→1, Distanz 3 HT, 2 gemeinsame Töne → Morph); H35 Grenzwacht-Quintsäulen (Akkord 1→1, Distanz 0 HT, 2 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H62 · Sekundmacht

- **Ausdruck:** Unterdrückung
- **XY:** X 0.04 · Y 0.92 · Einflussradius σ 0.146
- **Harmoniesystem / Modus:** chromatisch-dissonant · Cluster über Pedal
- **Pedal:** 0 (C) · MIDI 36
- **Periode:** 4 Takte 4/4 · Folge: `CL[0,1,3,7]@8 1:m/0@4 CL[0,1,3,7]@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `CL[0,1,3,7]` | Cluster{C D♭ E♭ G} | Cluster (Tonmenge explizit) | 0,1,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 61  [E♭ G C D♭] |
| 8 | 4 | `1:m/0` | C♯m/C | Moll-Dreiklang | 1,4,8 | 0 (C) | 36 (C) ‖ 49 56 61 64  [D♭ A♭ D♭ E] |
| 12 | 4 | `CL[0,1,3,7]` | Cluster{C D♭ E♭ G} | Cluster (Tonmenge explizit) | 0,1,3,7 | 0 (C) | 36 (C) ‖ 48 55 61 63  [C G D♭ E♭] |

- **Stimmbewegung:** 1→2: -2,+1,+1,+3 (Σ 7); 2→3: -1,-1,0,-1 (Σ 3); 3→1: +3,0,-1,-2 (Σ 6)
- **Begründung:** Cluster aus Grundton, ♭2, ♭3, 5; Wechsel zu C♯-Moll über C-Pedal.
- **Rhythmische Begleitung:** R28 Kriegsverdichtung, R29 Schmiede 3+2 (5er-Zyklus) · Texturprofil T_tutti (Massive Klangblöcke)
- **Morph-Nachbarn (berechnet):** H65 Untergang (Akkord 1→1, Distanz 1 HT, 3 gemeinsame Töne → Morph); H60 Hammer-Wechsel (Akkord 1→1, Distanz 1 HT, 3 gemeinsame Töne → Morph); H63 Dunkler Marsch (Akkord 1→1, Distanz 1 HT, 3 gemeinsame Töne → Morph); H67 Belagerung (Akkord 1→1, Distanz 1 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q4 (secundal harmonies) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H63 · Dunkler Marsch

- **Ausdruck:** Heer, Gewalt
- **XY:** X 0.20 · Y 0.76 · Einflussradius σ 0.082
- **Harmoniesystem / Modus:** diatonisch · harmonisch Moll
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:m@4 8:M@4 1:M@2 7:M@2 0:m@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| 4 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | 8 (A♭) | 32 (A♭) ‖ 48 56 60 63  [C A♭ C E♭] |
| 8 | 2 | `1:M` | D♭ | Dur-Dreiklang | 1,5,8 | 1 (D♭) | 37 (D♭) ‖ 49 56 61 65  [D♭ A♭ D♭ F] |
| 10 | 2 | `7:M` | G | Dur-Dreiklang | 2,7,11 | 7 (G) | 31 (G) ‖ 47 55 62 67  [B G D G] |
| 12 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 55 63 67  [C G E♭ G] |

- **Stimmbewegung:** 1→2: 0,+1,0,0 (Σ 1); 2→3: +1,0,+1,+2 (Σ 4); 3→4: -2,-1,+1,+2 (Σ 6); 4→5: +1,0,+1,0 (Σ 2); 5→1: 0,0,-3,-4 (Σ 7)
- **Begründung:** ♭VI und neapolitanische ♭II vor Dur-V; Schwere durch Bass und Rhythmus, nicht durch Dissonanz.
- **Rhythmische Begleitung:** R27 Marsch, R28 Kriegsverdichtung · Texturprofil T_marsch (Marsch und Mobilisierung)
- **Morph-Nachbarn (berechnet):** H48 Bedrohte Wacht (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H60 Hammer-Wechsel (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H67 Belagerung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H65 Untergang (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

## L14 · Übermacht

*Zentrum X 0.26 · Y 0.88 — Zerstörung, Verzweiflung, Belagerung*

### H64 · Pedal-Pyramide

- **Ausdruck:** Niedergang, Erdrückung
- **XY:** X 0.26 · Y 0.70 · Einflussradius σ 0.112
- **Harmoniesystem / Modus:** chromatisch-dissonant · äolisch/phrygisch → Cluster (additiv)
- **Pedal:** 0 (C) · MIDI 36
- **Periode:** 4 Takte 4/4 · Folge: `CL[10]/0@2 CL[8,10]/0@2 CL[7,8,10]/0@2 CL[5,7,8,10]/0@2 CL[3,5,7,8,10]/0@2 CL[1,3,5,7,8,10]/0@6`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `CL[10]/0` | Cluster{B♭}/C | Cluster (Tonmenge explizit) | 10 | 0 (C) | 36 (C) ‖ 58  [B♭] |
| 2 | 2 | `CL[8,10]/0` | Cluster{A♭ B♭}/C | Cluster (Tonmenge explizit) | 8,10 | 0 (C) | 36 (C) ‖ 56 58  [A♭ B♭] |
| 4 | 2 | `CL[7,8,10]/0` | Cluster{G A♭ B♭}/C | Cluster (Tonmenge explizit) | 7,8,10 | 0 (C) | 36 (C) ‖ 55 56 58  [G A♭ B♭] |
| 6 | 2 | `CL[5,7,8,10]/0` | Cluster{F G A♭ B♭}/C | Cluster (Tonmenge explizit) | 5,7,8,10 | 0 (C) | 36 (C) ‖ 53 55 56 58  [F G A♭ B♭] |
| 8 | 2 | `CL[3,5,7,8,10]/0` | Cluster{E♭ F G A♭ B♭}/C | Cluster (Tonmenge explizit) | 3,5,7,8,10 | 0 (C) | 36 (C) ‖ 51 53 55 56 58  [E♭ F G A♭ B♭] |
| 10 | 6 | `CL[1,3,5,7,8,10]/0` | Cluster{D♭ E♭ F G A♭ B♭}/C | Cluster (Tonmenge explizit) | 1,3,5,7,8,10 | 0 (C) | 36 (C) ‖ 49 51 53 55 56 58  [D♭ E♭ F G A♭ B♭] |

**Additive Einsätze (jede Note bleibt bis Periodenende liegen):** B♭ (Offset 10, MIDI 58) ab Viertel 0, Dauer 16, A♭ (Offset 8, MIDI 56) ab Viertel 2, Dauer 14, G (Offset 7, MIDI 55) ab Viertel 4, Dauer 12, F (Offset 5, MIDI 53) ab Viertel 6, Dauer 10, E♭ (Offset 3, MIDI 51) ab Viertel 8, Dauer 8, D♭ (Offset 1, MIDI 49) ab Viertel 10, Dauer 6

- **Stimmbewegung:** additiv – Töne kommen hinzu, keine Bewegung
- **Begründung:** Eine absteigende Linie (B♭–A♭–G–F–E♭–D♭) hält jeden Ton: aus einer Melodie wird ein Cluster.
- **Rhythmische Begleitung:** R18 Ferne Störung, R13 Glockenschläge · Texturprofil T_schwer (Schwere Archaik)
- **Morph-Nachbarn (berechnet):** 
- **Quellenbezug:** Q4 (ROTK D1/T10: Pedal C → pyramid cluster), Q2 (Howard Divisi) · **Sicherheit:** B – Klasse belegt · **Stufe:** B – Erweiterung

### H65 · Untergang

- **Ausdruck:** Verzweiflung, Krieg
- **XY:** X 0.12 · Y 0.96 · Einflussradius σ 0.133
- **Harmoniesystem / Modus:** chromatisch-dissonant · chromatisch fallende Molltriaden über Pedal
- **Pedal:** 0 (C) · MIDI 36
- **Periode:** 2 Takte 4/4 · Folge: `0:m@2 11:m/0@2 10:m/0@2 9:m/0@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| 2 | 2 | `11:m/0` | Bm/C | Moll-Dreiklang | 2,6,11 | 0 (C) | 36 (C) ‖ 47 54 59 62  [B F♯ B D] |
| 4 | 2 | `10:m/0` | B♭m/C | Moll-Dreiklang | 1,5,10 | 0 (C) | 36 (C) ‖ 46 53 58 61  [B♭ F B♭ D♭] |
| 6 | 2 | `9:m/0` | Am/C | Moll-Dreiklang | 0,4,9 | 0 (C) | 36 (C) ‖ 45 52 57 60  [A E A C] |

- **Stimmbewegung:** 1→2: -1,-1,-1,-1 (Σ 4); 2→3: -1,-1,-1,-1 (Σ 4); 3→4: -1,-1,-1,-1 (Σ 4); 4→1: +3,+3,+3,+3 (Σ 12)
- **Begründung:** Parallele Moll-Dreiklänge fallen chromatisch über Pauken-Pedal.
- **Rhythmische Begleitung:** R28 Kriegsverdichtung, R24 Machina · Texturprofil T_tutti (Massive Klangblöcke)
- **Morph-Nachbarn (berechnet):** H62 Sekundmacht (Akkord 1→1, Distanz 1 HT, 3 gemeinsame Töne → Morph); H60 Hammer-Wechsel (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H67 Belagerung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H63 Dunkler Marsch (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q4 (ROTK D2/T1: chromatically descending pyramid) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H66 · Bitonale Mauer

- **Ausdruck:** Übermacht, Wahnsinn
- **XY:** X 0.24 · Y 0.86 · Einflussradius σ 0.109
- **Harmoniesystem / Modus:** chromatisch-dissonant · bitonal (Tritonus-Polyakkord)
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `POLY[0:m+6:M]@8 POLY[1:m+7:M]@8`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 8 | `POLY[0:m+6:M]` | Poly(F♯ über Cm) | Polyakkord (zwei Dreiklänge explizit) | 0,1,3,6,7,10 | 0 (C) | 36 (C) ‖ 48 51 55 66 70 73  [C E♭ G F♯ B♭ D♭] |
| 8 | 8 | `POLY[1:m+7:M]` | Poly(G über C♯m) | Polyakkord (zwei Dreiklänge explizit) | 1,2,4,7,8,11 | 1 (D♭) | 37 (D♭) ‖ 49 52 56 67 71 74  [D♭ E A♭ G B D] |

- **Stimmbewegung:** 1→2: +1,+1,+1,+1,+1,+1 (Σ 6); 2→1: -1,-1,-1,-1,-1,-1 (Σ 6)
- **Begründung:** Zwei Dreiklänge im Tritonusabstand gleichzeitig; Wechsel um einen Halbton.
- **Rhythmische Begleitung:** R28 Kriegsverdichtung, R33 Polymeter 3:5 · Texturprofil T_tutti (Massive Klangblöcke)
- **Morph-Nachbarn (berechnet):** H67 Belagerung (Akkord 1→1, Distanz 4 HT, 3 gemeinsame Töne → Morph über Zwischenstufe); H62 Sekundmacht (Akkord 1→1, Distanz 3 HT, 4 gemeinsame Töne → Morph); H63 Dunkler Marsch (Akkord 1→1, Distanz 4 HT, 3 gemeinsame Töne → Morph über Zwischenstufe); H65 Untergang (Akkord 1→1, Distanz 4 HT, 3 gemeinsame Töne → Morph über Zwischenstufe)
- **Quellenbezug:** Q9 [FAN] (bitonal), freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** B – Erweiterung

### H67 · Belagerung

- **Ausdruck:** Belagerung, Ansturm
- **XY:** X 0.32 · Y 0.90 · Einflussradius σ 0.129
- **Harmoniesystem / Modus:** modal · phrygisch über Pedal
- **Pedal:** 0 (C) · MIDI 36
- **Periode:** 2 Takte 4/4 · Folge: `0:m@2 6:o/0@2 1:M/0@2 0:m@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| 2 | 2 | `6:o/0` | F♯°/C | verminderter Dreiklang | 0,6,9 | 0 (C) | 36 (C) ‖ 48 57 60 66  [C A C F♯] |
| 4 | 2 | `1:M/0` | D♭/C | Dur-Dreiklang | 1,5,8 | 0 (C) | 36 (C) ‖ 49 56 61 65  [D♭ A♭ D♭ F] |
| 6 | 2 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 48 55 60 63  [C G C E♭] |

- **Stimmbewegung:** 1→2: 0,+2,0,+3 (Σ 5); 2→3: +1,-1,+1,-1 (Σ 4); 3→4: -1,-1,-1,-2 (Σ 5); 4→1: 0,0,0,0 (Σ 0)
- **Begründung:** Verminderter Klang auf ♯4 und ♭II über Pedal im Halbtaktwechsel.
- **Rhythmische Begleitung:** R28 Kriegsverdichtung, R27 Marsch · Texturprofil T_tutti (Massive Klangblöcke)
- **Morph-Nachbarn (berechnet):** H68 Verzweifelter Widerstand (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H63 Dunkler Marsch (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H65 Untergang (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H53 Edles Opfer (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

## L15 · Konflikt

*Zentrum X 0.52 · Y 0.85 — Konflikt, Opfer, dramatische Spannung*

### H68 · Verzweifelter Widerstand

- **Ausdruck:** Widerstand gegen Übermacht
- **XY:** X 0.44 · Y 0.84 · Einflussradius σ 0.094
- **Harmoniesystem / Modus:** hybrid · dorisch-harmonisch Moll
- **Pedal:** keins
- **Periode:** 2 Takte 4/4 · Folge: `0:m@2 5:M@2 8:M@2 7:M@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 2 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 2 | 2 | `5:M` | F | Dur-Dreiklang | 0,5,9 | 5 (F) | 41 (F) ‖ 53 57 60 65  [F A C F] |
| 4 | 2 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | 8 (A♭) | 32 (A♭) ‖ 51 56 60 63  [E♭ A♭ C E♭] |
| 6 | 2 | `7:M` | G | Dur-Dreiklang | 2,7,11 | 7 (G) | 31 (G) ‖ 50 55 59 62  [D G B D] |

- **Stimmbewegung:** 1→2: +2,+2,0,-2 (Σ 6); 2→3: -2,-1,0,-2 (Σ 5); 3→4: -1,-1,-1,-1 (Σ 4); 4→1: +1,0,+1,+5 (Σ 7)
- **Begründung:** Dorische IV, ♭VI und Dur-V in Halbtaktfolge.
- **Rhythmische Begleitung:** R28 Kriegsverdichtung, R25 Reiterpuls · Texturprofil T_tutti (Massive Klangblöcke)
- **Morph-Nachbarn (berechnet):** H53 Edles Opfer (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H69 Wende (Konvergenz) (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H67 Belagerung (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H50 Äolischer Schub (Akkord 1→3, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H69 · Wende (Konvergenz)

- **Ausdruck:** Umschlag, Opfer und Sieg
- **XY:** X 0.56 · Y 0.88 · Einflussradius σ 0.109
- **Harmoniesystem / Modus:** chromatisch-mediantisch · hexatonischer Pol → Dur
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:m@4 4:M@4 9:m@4 0:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:m` | Cm | Moll-Dreiklang | 0,3,7 | 0 (C) | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| 4 | 4 | `4:M` | E | Dur-Dreiklang | 4,8,11 | 4 (E) | 40 (E) ‖ 52 56 59 68  [E A♭ B A♭] |
| 8 | 4 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | 9 (A) | 33 (A) ‖ 52 57 60 69  [E A C A] |
| 12 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |

- **Stimmbewegung:** 1→2: +1,+1,-1,+1 (Σ 4); 2→3: 0,+1,+1,+1 (Σ 3); 3→4: 0,-2,0,-2 (Σ 4); 4→1: -1,0,0,0 (Σ 1)
- **Begründung:** Moll-Tonika springt zum hexatonischen Pol (E-Dur) und erreicht über a-Moll das Dur der Tonika.
- **Rhythmische Begleitung:** R26 Heldengeste, R28 Kriegsverdichtung · Texturprofil T_tutti (Massive Klangblöcke)
- **Morph-Nachbarn (berechnet):** H68 Verzweifelter Widerstand (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H70 Sieg mit Narben (Akkord 4→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H58 Reiter im Morgenlicht (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H53 Edles Opfer (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q6 (Pol als Staunen), Q4 (Konvergenz) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H70 · Sieg mit Narben

- **Ausdruck:** bittersüßer Triumph
- **XY:** X 0.70 · Y 0.86 · Einflussradius σ 0.120
- **Harmoniesystem / Modus:** hybrid · Dur mit ♭III und iv
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:M@4 3:M@4 5:m@4 0:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |
| 4 | 4 | `3:M` | E♭ | Dur-Dreiklang | 3,7,10 | 3 (E♭) | 39 (E♭) ‖ 51 55 58 67  [E♭ G B♭ G] |
| 8 | 4 | `5:m` | Fm | Moll-Dreiklang | 0,5,8 | 5 (F) | 41 (F) ‖ 53 56 60 65  [F A♭ C F] |
| 12 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 55 60 67  [E G C G] |

- **Stimmbewegung:** 1→2: -1,0,-2,0 (Σ 3); 2→3: +2,+1,+2,-2 (Σ 7); 3→4: -1,-1,0,+2 (Σ 4); 4→1: 0,0,0,0 (Σ 0)
- **Begründung:** Dur-Tonika mit Moll-Entlehnungen (♭III, iv).
- **Rhythmische Begleitung:** R26 Heldengeste, R11 Hymnenpuls · Texturprofil T_heroisch (Heroische Entwicklung)
- **Morph-Nachbarn (berechnet):** H58 Reiter im Morgenlicht (Akkord 1→4, Distanz 0 HT, 3 gemeinsame Töne → Morph); H69 Wende (Konvergenz) (Akkord 1→4, Distanz 0 HT, 3 gemeinsame Töne → Morph); H72 Lichtdurchbruch (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H56 Ganztonbund (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q6 (Moll-Plagal) · **Sicherheit:** A – eigene Analyse · **Stufe:** A – Grundmaterial

## L16 · Triumph

*Zentrum X 0.88 · Y 0.88 — Triumph, monumentale Erhabenheit*

### H71 · Äolische Krönung

- **Ausdruck:** Triumph
- **XY:** X 0.90 · Y 0.90 · Einflussradius σ 0.115
- **Harmoniesystem / Modus:** modal · äolisch → Dur
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `8:M@4 10:M@4 0:M@4 5:M@2 0:M@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `8:M` | A♭ | Dur-Dreiklang | 0,3,8 | 8 (A♭) | 32 (A♭) ‖ 51 60 63 68  [E♭ C E♭ A♭] |
| 4 | 4 | `10:M` | B♭ | Dur-Dreiklang | 2,5,10 | 10 (B♭) | 34 (B♭) ‖ 50 58 65 70  [D B♭ F B♭] |
| 8 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 60 67 72  [E C G C] |
| 12 | 2 | `5:M` | F | Dur-Dreiklang | 0,5,9 | 5 (F) | 41 (F) ‖ 53 60 69 72  [F C A C] |
| 14 | 2 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 52 60 67 72  [E C G C] |

- **Stimmbewegung:** 1→2: -1,-2,+2,+2 (Σ 7); 2→3: +2,+2,+2,+2 (Σ 8); 3→4: +1,0,+2,0 (Σ 3); 4→5: -1,0,-2,0 (Σ 3); 5→1: -1,0,-4,-4 (Σ 9)
- **Begründung:** ♭VI–♭VII–I mit plagaler Bestätigung.
- **Rhythmische Begleitung:** R28 Kriegsverdichtung, R26 Heldengeste · Texturprofil T_tutti (Massive Klangblöcke)
- **Morph-Nachbarn (berechnet):** H73 Triumph-Mediante (Akkord 3→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H72 Lichtdurchbruch (Akkord 3→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H70 Sieg mit Narben (Akkord 3→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H59 Aufsteigender Bass zum Licht (Akkord 2→5, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q1 (Fig. 6), Q6 · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H72 · Lichtdurchbruch

- **Ausdruck:** Erhabenheit, Durchbruch
- **XY:** X 0.86 · Y 0.80 · Einflussradius σ 0.082
- **Harmoniesystem / Modus:** chromatisch-mediantisch · Dur mit Dur-III und vi
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:M@4 4:M@4 9:m@4 5:M@2 7:M@2`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 55 60 64 67  [G C E G] |
| 4 | 4 | `4:M` | E | Dur-Dreiklang | 4,8,11 | 4 (E) | 40 (E) ‖ 56 59 64 68  [A♭ B E A♭] |
| 8 | 4 | `9:m` | Am | Moll-Dreiklang | 0,4,9 | 9 (A) | 33 (A) ‖ 57 60 64 69  [A C E A] |
| 12 | 2 | `5:M` | F | Dur-Dreiklang | 0,5,9 | 5 (F) | 29 (F) ‖ 57 60 65 69  [A C F A] |
| 14 | 2 | `7:M` | G | Dur-Dreiklang | 2,7,11 | 7 (G) | 31 (G) ‖ 55 62 67 71  [G D G B] |

- **Stimmbewegung:** 1→2: +1,-1,0,+1 (Σ 3); 2→3: +1,+1,0,+1 (Σ 3); 3→4: 0,0,+1,0 (Σ 1); 4→5: -2,+2,+2,+2 (Σ 8); 5→1: 0,-2,-3,-4 (Σ 9)
- **Begründung:** Dur-III (E-Dur) als chromatische Mediante bricht die Kadenz auf; vi und IV–V führen zurück.
- **Rhythmische Begleitung:** R11 Hymnenpuls, R13 Glockenschläge · Texturprofil T_tutti (Massive Klangblöcke)
- **Morph-Nachbarn (berechnet):** H74 Krönungsglocken (Akkord 5→4, Distanz 0 HT, 3 gemeinsame Töne → Morph); H71 Äolische Krönung (Akkord 1→3, Distanz 0 HT, 3 gemeinsame Töne → Morph); H59 Aufsteigender Bass zum Licht (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H70 Sieg mit Narben (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q6 (Mediantik = Wunder) · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial

### H73 · Triumph-Mediante

- **Ausdruck:** Glanz, Wunder im Sieg
- **XY:** X 0.96 · Y 0.96 · Einflussradius σ 0.150
- **Harmoniesystem / Modus:** chromatisch-mediantisch · Dur mit chromatischer Mediante VI
- **Pedal:** keins
- **Periode:** 4 Takte 4/4 · Folge: `0:M@4 9:M@4 5:M@4 0:M@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 55 60 64 67  [G C E G] |
| 4 | 4 | `9:M` | A | Dur-Dreiklang | 1,4,9 | 9 (A) | 33 (A) ‖ 57 61 64 69  [A D♭ E A] |
| 8 | 4 | `5:M` | F | Dur-Dreiklang | 0,5,9 | 5 (F) | 29 (F) ‖ 57 60 65 69  [A C F A] |
| 12 | 4 | `0:M` | C | Dur-Dreiklang | 0,4,7 | 0 (C) | 36 (C) ‖ 55 60 64 67  [G C E G] |

- **Stimmbewegung:** 1→2: +2,+1,0,+2 (Σ 5); 2→3: 0,-1,+1,0 (Σ 2); 3→4: -2,0,-1,-2 (Σ 5); 4→1: 0,0,0,0 (Σ 0)
- **Begründung:** Dur-VI (A-Dur) als chromatische Mediante leuchtet über die Kadenz.
- **Rhythmische Begleitung:** R26 Heldengeste, R28 Kriegsverdichtung · Texturprofil T_tutti (Massive Klangblöcke)
- **Morph-Nachbarn (berechnet):** H71 Äolische Krönung (Akkord 1→3, Distanz 0 HT, 3 gemeinsame Töne → Morph); H72 Lichtdurchbruch (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H70 Sieg mit Narben (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph); H59 Aufsteigender Bass zum Licht (Akkord 1→1, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** Q6 (Mediantik = Wunder) · **Sicherheit:** B – Klasse belegt · **Stufe:** A – Grundmaterial

### H74 · Krönungsglocken

- **Ausdruck:** feierlicher Glanz
- **XY:** X 0.94 · Y 0.74 · Einflussradius σ 0.115
- **Harmoniesystem / Modus:** modal · lydisch über Pedal
- **Pedal:** 0 (C) · MIDI 36
- **Periode:** 4 Takte 4/4 · Folge: `0:add9@4 2:M/0@4 0:add9@4 7:M/0@4`

| Start | Dauer | Code | in C | Qualität | Tonklassen | Bass | Voicing (MIDI, Beispiel C) |
|---|---|---|---|---|---|---|---|
| 0 | 4 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | 0 (C) | 36 (C) ‖ 55 60 62 64  [G C D E] |
| 4 | 4 | `2:M/0` | D/C | Dur-Dreiklang | 2,6,9 | 0 (C) | 36 (C) ‖ 54 57 62 66  [F♯ A D F♯] |
| 8 | 4 | `0:add9` | Cadd9 | Dur mit hinzugefügter None | 0,2,4,7 | 0 (C) | 36 (C) ‖ 52 60 62 67  [E C D G] |
| 12 | 4 | `7:M/0` | G/C | Dur-Dreiklang | 2,7,11 | 0 (C) | 36 (C) ‖ 50 59 62 67  [D B D G] |

- **Stimmbewegung:** 1→2: -1,-3,0,+2 (Σ 6); 2→3: -2,+3,0,+1 (Σ 6); 3→4: -2,-1,0,0 (Σ 3); 4→1: +5,+1,0,-3 (Σ 9)
- **Begründung:** Lydische II und Dur-V über Tonika-Pedal: helle Spannung ohne Auflösungsdruck.
- **Rhythmische Begleitung:** R13 Glockenschläge, R11 Hymnenpuls · Texturprofil T_heroisch (Heroische Entwicklung)
- **Morph-Nachbarn (berechnet):** H72 Lichtdurchbruch (Akkord 4→5, Distanz 0 HT, 3 gemeinsame Töne → Morph); H59 Aufsteigender Bass zum Licht (Akkord 4→6, Distanz 0 HT, 3 gemeinsame Töne → Morph); H57 Gefährten-Sammlung (Akkord 4→4, Distanz 0 HT, 3 gemeinsame Töne → Morph); H44 Aufbruchsfanfare (Akkord 4→6, Distanz 0 HT, 3 gemeinsame Töne → Morph)
- **Quellenbezug:** freie Ableitung · **Sicherheit:** D – freie Ableitung · **Stufe:** A – Grundmaterial
