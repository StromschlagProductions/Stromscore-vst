# 09 · UNRUHE-Konzept (Phase 2)

## 1 · Grundsätze

1. **Entkopplung bleibt:** UNRUHE verändert die **Stabilität** des gerade gespielten Materials – nicht seine Färbung (X) und nicht seine Intensität (Y).
2. **Hohe UNRUHE ist auch in Ruhe möglich.** Bei Y < 0,2 werden Instabilitäten leise, lang und dünn gesetzt: Beklemmung statt Lärm.
3. **Keine neuen Pflicht-Echtzeitverfahren:** keine Tempo-Drift, kein Taktartwechsel, keine Zwangsaktivierung von Rollen. Operatoren wirken nur auf Rollen, die das Texturprofil ohnehin aktiv hat.
4. **Vorberechenbar:** Jeder Operator ist eine deterministische Transformation von Akkordtönen, Bässen oder Ereignissen. Varianten können pro Modell vorab berechnet werden; die Engine blendet zwischen ihnen.
5. **Weiche Bänder:** Jeder Operator besitzt ein Band, in dem sein Anteil von 0 auf 100 % wächst. Bänder überlappen sich, damit es keine Sprungstellen gibt.
6. **Bestand nutzen:** Die vorhandenen extremen Streichereinwürfe der Engine (UNRUHE 80–100) werden nicht neu erfunden (U14).

## 2 · Operatoren

| ID | Operator | Band | Regel | Färbung (X) | Intensität (Y) | Stufe | Vorbild |
|---|---|---|---|---|---|---|---|
| U01 | Terzverschleierung | 8–25 | Lange Fläche: Terz → Sekunde (sus2) bei X < 0,5 bzw. → Quarte (sus4) bei X ≥ 0,5. Anteil der betroffenen Akkorde wächst im Band von 0 auf 100 %. | hell: Vorhalt löst nach 2 Vierteln in die Terz auf; dunkel: keine Auflösung. | bei Y < 0,2 nur in der Langen Fläche; bei höherem Y auch in der Kurzen Fläche. | A | Q2: offene Quarten/Quinten, Terz als „spät gesetzte Schicht“ (eigene Ableitung) |
| U02 | Bass auf der Quinte | 15–35 | Bei jedem zweiten Akkordwechsel spielt der Bass die Quinte des Akkords statt des Grundtons (Quartsextlage). Pedalmodelle: Pedal bleibt, zusätzlicher Bass entfällt. | unabhängig | unabhängig | A | eigene Ableitung (Instabilität durch Umkehrung) |
| U03 | Tongeschlecht-Tausch (P) | 25–45 | Akkorde, die nicht auf dem Tonzentrum stehen, wechseln Dur ↔ Moll (nur M und m). Pro Periode zuerst ein Akkord, am Bandende alle. | hell: zuerst Dur → Moll; dunkel: zuerst Moll → Dur (Fremdlicht). | unabhängig | A | Q1 (Necker-Würfel, P/L-Mehrdeutigkeit) |
| U04 | Halbton-Nebennote | 28–50 | Eine Innenstimme (A2) pendelt in Halben zur oberen chromatischen Nebennote und zurück (Dauer je 8 Sechzehntel). | hell: Nebennote unten (Leittoncharakter); dunkel: Nebennote oben (♭2-Charakter). | bei Y < 0,2 in Ganzen statt Halben. | A | Q5 (Halbtonbewegung als Bedrohungsfarbe) |
| U05 | ♭9-Zusatz | 40–60 | Zusätzlicher Ton Grundton+1 eine Oktave über der höchsten Flächenstimme, Velocity −20 gegenüber der Fläche. | hell: nur auf Nicht-Tonika-Akkorden; dunkel: überall. | bei Y < 0,2 sehr leise und lang. | A | Q4 (secundal/close-spaced harmonies) |
| U06 | Tritonus-Zusatz | 45–65 | Zusätzliche Mittelstimme Grundton+6. | hell: als ♯11 (lydische Schärfe) über Dur; dunkel: als ♭5 in Moll. | unabhängig | B | Q9 [FAN] (Tritonus-Färbungen), eigene Ableitung |
| U07 | Rhythmische Verschiebung | 40–60 | Kurzer Bass und Kurze Fläche: jedes zweite Ereignis um +1 Sechzehntel versetzt; Ereignisse auf Schritt 0 entfallen (Lückenpuls). Kein Tempo- oder Taktartwechsel. | unabhängig | bei Y < 0,3 nur Tupfer und Stich betroffen. | A | Q9 [FAN] (Skip Beat), eigene Ableitung |
| U08 | Tarnhelm-Einschub | 55–75 | In der harmonischen Periode wird ein Akkord (nie der erste) durch einen Moll-Dreiklang eine große Terz tiefer als das Tonzentrum ersetzt (vorberechnete Variante des Modells). | hell: Einschub nur einmal pro zwei Perioden. | unabhängig | B | Q5 Kap. 6, Q8, Q11 (Tarnhelm-Klasse) |
| U09 | Gegenpedal | 55–75 | Langer Bass erhält einen zweiten gehaltenen Ton: Tritonus (dunkel) bzw. ♭2 (sehr dunkel, X < 0,2) über dem Bass, eine Oktave höher gelegt. | hell: Tritonus nur bei UNRUHE > 65. | bei Y < 0,2 einzige Maßnahme neben U01–U05. | B | Q4 (Pedal gegen Harmonie), eigene Ableitung |
| U10 | Zyklus-Überlagerung | 60–80 | Wenn Drums oder Tupfer ohnehin aktiv sind: ein unabhängiger Zyklus (hemiole3 oder schmiede32) läuft mit halber Velocity mit. Keine Zwangsaktivierung neuer Rollen. | dunkel: schmiede32; hell/mittel: hemiole3. | bei Y < 0,3 nur Tupfer. | B | Q2 (Five Beat, Balins Grab 3/4 gegen 5/4) |
| U11 | Chromatischer Bassgang | 60–80 | Kurzer Bass: NX-Hinführungen werden chromatisch (Halbton von oben bzw. unten); zusätzlich ein chromatischer Durchgang pro Takt. | unabhängig | nur bei aktivem Kurzen Bass. | B | eigene Ableitung |
| U12 | Cluster aus dem Unisono | 70–90 | Lange Fläche ergänzt Sekundnachbarn: zuerst Grundton+1, dann Terz±1, dann Quinte+1 – jeweils hinzugefügt, nie ersetzt (Spreizung). | hell: Nachbarn als Ganztöne (+2) zuerst. | bei Y < 0,2: leise, lang, wenige Stimmen – Beklemmung statt Lärm. | B | Q2 („Howard Divisi“: Unisono → Akkord → Cluster), Q4 (Pyramiden-Cluster) |
| U13 | Bitonale Schicht | 75–95 | Wenn die Kurze Fläche aktiv ist: Dur-Dreiklang auf Grundton+6 (dunkel) bzw. +1 (sehr dunkel) parallel zur Harmonie. | hell: +6 nur oberhalb UNRUHE 85. | bei Y < 0,3 nur als einzelner gehaltener Klang pro Periode. | C | Q9 [FAN] (Totenheer bitonal), Q2 (überlagerte Tonalitäten) |
| U14 | Vorhandene Streicher-Einwürfe der Engine | 80–100 | Bestehende extreme dissonante Einwürfe der STROMSCORE-Engine (nicht neu definiert). Empfehlung: Tonmaterial an die Töne von U12 koppeln. | — | — | A | STROMSCORE-Bestand |

## 3 · Verlauf von unterschwellig bis massiv

| Bereich | Charakter | wirksame Operatoren | Shore-Vorbild (Prinzip) |
|---|---|---|---|
| 0–10 | stabil | – | – |
| 10–25 | unterschwellige Verunsicherung | U01, U02 | tiefe, ferne Störung (Q2) |
| 25–45 | modale Mehrdeutigkeit | + U03, U04 | Necker-Würfel (Q1), Halbtonbewegung (Q5) |
| 40–65 | chromatische Reibung, rhythmische Verschiebung | + U05, U06, U07 | enge Sekundklänge (Q4) |
| 55–80 | schwebende Instabilität, bedrohliche Schichtung | + U08, U09, U10, U11 | Tarnhelm (Q5), Fünferpattern als „Virus“ (Q16) |
| 70–95 | extreme Instabilität | + U12, U13 | Pyramiden-Cluster, überlagerte Tonalitäten (Q2, Q4) |
| 80–100 | massive Bedrohung | + U14 (Bestand) | Khazad-dûm, Minas Morgul (Q2, Q4) |

## 4 · Zusammenspiel mit X und Y

- **Helles X:** Dissonanzen erscheinen als **Vorhalte mit Auflösung** (U01 löst nach zwei Vierteln auf; U05 nur auf Nebenstufen; U06 als ♯11). Ergebnis: „bedrohte Heimat“ statt Horror.
- **Dunkles X:** Dissonanzen bleiben **ungelöst**; Gegenpedal mit ♭2 möglich.
- **Niedriges Y:** Nur Lange Fläche, Langer Bass, Tupfer und Stich sind betroffen. Cluster werden mit wenigen Stimmen, leise und lang gesetzt (U12). Rhythmische Operatoren wirken nur auf Einzelereignisse.
- **Hohes Y:** Alle aktiven Rollen sind betroffen; U10 und U13 nur, wenn die Rollen ohnehin spielen.
- **Pedal-Erhalt:** Der tiefste Pedal- bzw. Basston bleibt bis UNRUHE 85 unangetastet, damit die Rückkehr zur Stabilität organisch bleibt.

## 5 · Berechnete Beispiele

Die folgenden Ergebnisse wurden aus den Modelldaten erzeugt (Akkordsymbole in C). Sie zeigen die volle Wirkung des jeweiligen Operators am Bandende.

**H22 Herdfeuer-Bordun (hell, X ≥ 0,5)** – Grundform: C · F/C · C · Cadd9 · Gsus4/C · G/C

| Operator | Ergebnis |
|---|---|
| U01 Terzverschleierung | Csus4→C · Fsus4/C→F/C · Csus4→C · Cadd9 · Gsus4/C · Gsus4/C→G/C |
| U03 P-Tausch | C · Fm/C · C · Cadd9 · Gsus4/C · Gm/C |
| U05 ♭9-Zusatz | C · F/C + G♭ (♭9) · C · Cadd9 · Gsus4/C + A♭ (♭9) · G/C + A♭ (♭9) |
| U08 Tarnhelm-Einschub | C · F/C · A♭m (Einschub, nur jede 2. Periode) · Cadd9 · Gsus4/C · G/C |
| U09 Gegenpedal | Gegenpedal F♯ (Tritonus) über C – bei hellem X erst ab UNRUHE 65 |
| U12 Cluster-Spreizung (1. Stufe) | C + D (Ganzton) · F/C + G (Ganzton) · C + D (Ganzton) · Cadd9 + D (Ganzton) · Gsus4/C + A (Ganzton) · G/C + A (Ganzton) |
| U13 Bitonale Schicht | C ‖ F♯-Dur · F/C ‖ B-Dur · C ‖ F♯-Dur · Cadd9 ‖ F♯-Dur · Gsus4/C ‖ D♭-Dur · G/C ‖ D♭-Dur |

**H36 Dorischer Horizont (dunkel/mittel, X < 0,5)** – Grundform: Cm · F

| Operator | Ergebnis |
|---|---|
| U01 Terzverschleierung | Csus2 · Fsus2 |
| U03 P-Tausch | Cm · Fm |
| U05 ♭9-Zusatz | Cm + D♭ (♭9) · F + G♭ (♭9) |
| U08 Tarnhelm-Einschub | Cm · A♭m (Einschub) |
| U09 Gegenpedal | Gegenpedal F♯ (Tritonus) über C |
| U12 Cluster-Spreizung (1. Stufe) | Cm + D♭ (Halbton) · F + G♭ (Halbton) |
| U13 Bitonale Schicht | Cm ‖ F♯-Dur · F ‖ B-Dur |

**H18 Abschiedsglanz (hell, X ≥ 0,5)** – Grundform: C · B♭ · Dø7 · C

| Operator | Ergebnis |
|---|---|
| U01 Terzverschleierung | Csus4→C · B♭sus4→B♭ · Dø7 · Csus4→C |
| U03 P-Tausch | C · B♭m · Dø7 · C |
| U05 ♭9-Zusatz | C · B♭ + C♭ (♭9) · Dø7 + E♭ (♭9) · C |
| U08 Tarnhelm-Einschub | C · B♭ · A♭m (Einschub, nur jede 2. Periode) · C |
| U09 Gegenpedal | Gegenpedal F♯ (Tritonus) über C – bei hellem X erst ab UNRUHE 65 |
| U12 Cluster-Spreizung (1. Stufe) | C + D (Ganzton) · B♭ + C (Ganzton) · Dø7 + E (Ganzton) · C + D (Ganzton) |
| U13 Bitonale Schicht | C ‖ F♯-Dur · B♭ ‖ E-Dur · Dø7 ‖ A♭-Dur · C ‖ F♯-Dur |

**H08 Kleinterz-Rotation (dunkel/mittel, X < 0,5)** – Grundform: Cm · Am · F♯m · E♭m

| Operator | Ergebnis |
|---|---|
| U01 Terzverschleierung | Csus2 · Asus2 · F♯sus2 · E♭sus2 |
| U03 P-Tausch | Cm · A · F♯ · E♭ |
| U05 ♭9-Zusatz | Cm + D♭ (♭9) · Am + B♭ (♭9) · F♯m + G (♭9) · E♭m + E (♭9) |
| U08 Tarnhelm-Einschub | Cm · Am · A♭m (Einschub) · E♭m |
| U09 Gegenpedal | Gegenpedal F♯ (Tritonus) über C |
| U12 Cluster-Spreizung (1. Stufe) | Cm + D♭ (Halbton) · Am + B♭ (Halbton) · F♯m + G (Halbton) · E♭m + E (Halbton) |
| U13 Bitonale Schicht | Cm ‖ F♯-Dur · Am ‖ E♭-Dur · F♯m ‖ C-Dur · E♭m ‖ A-Dur |


## 6 · Einordnung für die Umsetzung

- **Stufe A** (mit Standardverfahren sofort umsetzbar): U01, U02, U03, U04, U05, U07, U14.
- **Stufe B** (vorberechnete Varianten, vorhandene Verfahren): U06, U08, U09, U10, U11, U12.
- **Stufe C** (Machbarkeit prüfen): U13 bitonale Schicht.

**Nicht mehr enthalten** (gegenüber Phase 1): Tempo-Drift, zufällige Akzente als Pflicht, pauschale Aktivierung aller Schichten bei hoher UNRUHE.
