# Piano-Module (Auftrag A)

Ein polyphoner Ausgang PIANO. Jedes Modul ist **ein** musikalischer Gedanke mit gemeinsamer Periode für beide Hände; Notenenden sind je Hand unabhängig. Tonhöhen werden beim Einsatz aus dem gemeinsamen Harmonieplan aufgelöst (B = Bass, Q = nächste Quinte über dem Bass, A1…A3 = Oberstimmen von unten, A* = oberste, V = alle Oberstimmen, V- = alle außer der obersten). Herkunft: Q = Quelle unverändert, QP = Quelle auf neuen Träger projiziert, E = eigene Konstruktion.

## OC-P01 · Einzelne Klaviertöne

**Kategorie:** sparsame Einzeltöne  
**Herkunft:** QP: Töne, Einsätze, Dauern und Velocitys unverändert aus AM-R08; nur der Träger wechselt von AR zu PIANO.  
**Zweck:** Ein Ton nach dem anderen; Kinderperspektive, Einsamkeit. Trägt bereits bei Y nahe null.  
**XY:** X 0,0–0,45, Y 0,0–0,35 · **UNRUHE:** Eignung 0–0,5 (Quelle Z-Anker 0,1); keine Schwelle.  
**Harmonische Voraussetzung:** beliebiger Akkordwechsel (Quelle); Töne werden beim Einsatz gegen das aktuelle Quellvoicing aufgelöst.  
**Empfohlene Harmonien:** AM-H03, AM-H05, AM-H07, AM-H32

### Zelle OC-P01 – Quelle AM-R08; Periode 7680 Ticks
Laufzeitprojektion heute: 121084 (AR).  
LH-Rolle: keine linke Hand: der Bass bleibt beim bestehenden Langen Bass bzw. fehlt, wenn das Bündel (z. B. AM-H03: R08+R01) keinen Bass vorsieht.

| Hand | # | Einsatz | Dauer | Vel | Tonreferenz | Absicht | Ziel | Herkunft | Quellereignis |
|---|---|---|---|---|---|---|---|---|---|
| RH | 0 | 0 | 960 | 52 | A1 | A |  | QP | AM-R08 Arpeggio[0] |
| RH | 1 | 1440 | 960 | 46 | A3 | A |  | QP | AM-R08 Arpeggio[1] |
| RH | 2 | 2880 | 960 | 48 | A2 | A |  | QP | AM-R08 Arpeggio[2] |
| RH | 3 | 4800 | 1440 | 44 | A* | A |  | QP | AM-R08 Arpeggio[3] |
| RH | 4 | 6720 | 960 | 42 | A2 | A |  | QP | AM-R08 Arpeggio[4] |

**Übernahme:** ersetzt AR (Figur 121084) für diesen Gedanken – keine AR-Kopie daneben; unabhängig bleiben LF (z. B. R01 Prärie-Atem), LB, falls das Bündel ihn enthält, HM/GS. Farbe aus: AR spielt wie bisher 121084 (Ausgabe identisch zu 600748d).  
**Polyphonie:** Höchstzahl gleichzeitiger Töne 1 – einstimmig; Töne überlappen nicht.  
**Pedal:** nicht nötig; Nachklang ausschließlich über die notierten Dauern (4–6 Sechzehntel).  
**Lage:** Quelllage des Voicings (Oberstimmen). Ganzfigur-Oktavlage +1 als Benutzerregister zulässig, keine Einzeltonfaltung.

**Studien:** `midi/piano/P01_AM-H03_minimal.mid` (minimal), `midi/piano/P01_AM-H03_koordiniert.mid` (koordiniert), `midi/piano/P01_AM-H05_minimal.mid` (kontext)

## OC-P02 · LH/RH-Wiege

**Kategorie:** gemeinsame LH/RH-Wiege (gebrochene Akkorde)  
**Herkunft:** QP: beide Zellen unverändert (AM-R09 bzw. XM-R14). Neu ist nur die Handzuordnung (E) – die Quelle selbst kennt keine Hände.  
**Zweck:** Geborgenheit/Kaminzimmer: das Klavier trägt allein Bewegung und Bass. Americana (P02a) und X-MAS (P02b) besitzen damit schon bei Y nahe null eine eigene Klavierfarbe.  
**XY:** X 0,45–1,0, Y 0,0–0,7 · **UNRUHE:** P02a: Zwilling ab der Quellgrenze 0,425 (vorhanden); P02b: kein Zwilling vorhanden, Zelle bleibt.  
**Harmonische Voraussetzung:** beliebiger Akkordwechsel (beide Quellen).  
**Empfohlene Harmonien:** AM-H15, AM-H19, AM-H21, AM-H23, AM-H24, AM-H40, AM-H41, XM-H14, XM-H17, XM-H19, XM-H31, XM-H32, XM-H33, XM-H35

### Zelle OC-P02a – Quelle AM-R09; Periode 3840 Ticks
Laufzeitprojektion heute: 121094 (AR), 121093 (KB).  
LH-Rolle: LH übernimmt die Bassfunktion (B in Halben, dann Q). Bestehender KB und LB ruhen für diesen Gedanken; keine doppelten Basswürfe.

| Hand | # | Einsatz | Dauer | Vel | Tonreferenz | Absicht | Ziel | Herkunft | Quellereignis |
|---|---|---|---|---|---|---|---|---|---|
| LH | 0 | 0 | 1920 | 58 | B | A |  | QP | AM-R09 Kurzer Bass[0] |
| LH | 1 | 1920 | 1920 | 52 | Q | A |  | QP | AM-R09 Kurzer Bass[1] |
| RH | 0 | 0 | 480 | 60 | A1 | A |  | QP | AM-R09 Arpeggio[0] |
| RH | 1 | 480 | 480 | 50 | A2 | A |  | QP | AM-R09 Arpeggio[1] |
| RH | 2 | 960 | 480 | 54 | A3 | A |  | QP | AM-R09 Arpeggio[2] |
| RH | 3 | 1440 | 480 | 50 | A* | A |  | QP | AM-R09 Arpeggio[3] |
| RH | 4 | 1920 | 480 | 56 | A1 | A |  | QP | AM-R09 Arpeggio[4] |
| RH | 5 | 2400 | 480 | 48 | A2 | A |  | QP | AM-R09 Arpeggio[5] |
| RH | 6 | 2880 | 480 | 52 | A3 | A |  | QP | AM-R09 Arpeggio[6] |
| RH | 7 | 3360 | 480 | 46 | A2 | A |  | QP | AM-R09 Arpeggio[7] |

**UNRUHE-Zwilling** (121594 (AR-Zwilling), 121593 (KB-Zwilling), ab 0.425): Beide Hände wechseln gemeinsam in die vorbereitete Zwillingszelle (Quelle 600748d); keine Einzelhand-Zwillinge. RH-Einsätze: 0, 480, 960, 1440, 2160, 2400, 2880, 3360.

### Zelle OC-P02b – Quelle XM-R14; Periode 3840 Ticks
Laufzeitprojektion heute: 111144 (AR).  
LH-Rolle: LH spielt den Aufgang B–Q–B+12 und übernimmt damit die Bassfunktion; LB/KB ruhen. RH setzt den Bogen A2–A3–A*–A3–A2 fort.

| Hand | # | Einsatz | Dauer | Vel | Tonreferenz | Absicht | Ziel | Herkunft | Quellereignis |
|---|---|---|---|---|---|---|---|---|---|
| LH | 0 | 0 | 480 | 62 | B | A |  | QP | XM-R14 Arpeggio[0] |
| LH | 1 | 480 | 480 | 50 | Q | A |  | QP | XM-R14 Arpeggio[1] |
| LH | 2 | 960 | 480 | 54 | B +1 Okt. | A |  | QP | XM-R14 Arpeggio[2] |
| RH | 0 | 1440 | 480 | 50 | A2 | A |  | QP | XM-R14 Arpeggio[3] |
| RH | 1 | 1920 | 480 | 58 | A3 | A |  | QP | XM-R14 Arpeggio[4] |
| RH | 2 | 2400 | 480 | 52 | A* | A |  | QP | XM-R14 Arpeggio[5] |
| RH | 3 | 2880 | 480 | 54 | A3 | A |  | QP | XM-R14 Arpeggio[6] |
| RH | 4 | 3360 | 480 | 48 | A2 | A |  | QP | XM-R14 Arpeggio[7] |

**Übernahme:** ersetzt AR (121094 bzw. 111144), KB (121093), LB für diesen Gedanken; unabhängig bleiben LF, TU, HM/GS. Farbe aus: AR/KB spielen wie bisher dieselben Zellen.  
**Polyphonie:** Höchstzahl gleichzeitiger Töne 2 – je Hand einstimmig; LH-Halbe und RH-Achtel klingen gleichzeitig. Gleiche Taste beider Hände wird geprüft (Befund, falls vorhanden).  
**Pedal:** nicht nötig; Halbe in der LH ersetzen den Pedalnachklang.  
**Lage:** Quelllage. LH: Bass/Quinte (P02a) bzw. B, Q, B+12 (P02b); RH: Oberstimmen des Quellvoicings. Registerkreuzung LH/RH kann bei P02b am Ton B+12 vs. A2 auftreten und wird je Studie dokumentiert.

**Studien:** `midi/piano/P02a_AM-H19_minimal.mid` (minimal), `midi/piano/P02a_AM-H19_koordiniert.mid` (koordiniert), `midi/piano/P02a_AM-H19_AB_A_Original.mid` (ab_original), `midi/piano/P02a_AM-H19_AB_B_Zwilling.mid` (ab_zwilling), `midi/piano/P02a_AM-H19_transponiert_Es.mid` (transponiert), `midi/piano/P02a_AM-H24_minimal.mid` (kontext), `midi/piano/P02b_XM-H14_minimal.mid` (minimal), `midi/piano/P02b_XM-H14_koordiniert.mid` (koordiniert), `midi/piano/P02b_XM-H19_minimal.mid` (kontext)

## OC-P03 · Synkopierte warme Akkorde

**Kategorie:** synkopierte warme Akkorde (jazzgefärbte Ballade)  
**Herkunft:** QP: Anschläge 0/6/10 (V-/V-/V) und Bass B unverändert aus AM-R10; Morricone-Bindungsform E.  
**Zweck:** Intime, nachdenkliche Klavierballade: Akkord auf 1, Antizipation auf 2-und, Nachschlag auf 3-und, liegender Bass.  
**XY:** X 0,2–0,7, Y 0,0–0,45 · **UNRUHE:** Eignung 0–0,4; kein Zwilling in der Quelle.  
**Harmonische Voraussetzung:** beliebiger Akkordwechsel; volle Septim-/Nonenfarben bleiben im RH-Akkord erhalten (V enthält alle Oberstimmen).  
**Empfohlene Harmonien:** AM-H06, AM-H16, AM-H19, AM-H21, AM-H39, EM-H051 (Bindungsform), JB-H03

### Zelle OC-P03 – Quelle AM-R10; Periode 3840 Ticks
Laufzeitprojektion heute: 121101 (KF), 121102 (LB).  
LH-Rolle: LH hält den Bass (B, ganze Note je Takt) und übernimmt damit LB; der bestehende LB ruht.

| Hand | # | Einsatz | Dauer | Vel | Tonreferenz | Absicht | Ziel | Herkunft | Quellereignis |
|---|---|---|---|---|---|---|---|---|---|
| LH | 0 | 0 | 3840 | 58 | B | A |  | QP | AM-R10 Langer Bass[0] |
| RH | 0 | 0 | 1440 | 58 | V- | A |  | QP | AM-R10 Kurze Fläche[0] |
| RH | 1 | 1440 | 480 | 50 | V- | A |  | QP | AM-R10 Kurze Fläche[1] |
| RH | 2 | 2400 | 1440 | 54 | V | A |  | QP | AM-R10 Kurze Fläche[2] |

**Bindungsform (E (neue Satzkonstruktion, keine Transkription)):** Liefert die Harmonie eine Angabe „gehalten aus Vorgänger“ (z. B. EM-H051), wird ein RH-Ton, der am Ende der vorigen Periode klingt und im ersten Anschlag der neuen Harmonie wiederkehrt, nicht neu angeschlagen, sondern gebunden. Nur an Akkordwechseln.

**Übernahme:** ersetzt KF (121101), LB (121102); unabhängig bleiben LF darf leise weiterklingen, wenn sie nicht denselben vollständigen Akkord verdoppelt; im Standard ruht LF, HM/GS. Farbe aus: KF/LB spielen wie bisher 121101/121102.  
**Polyphonie:** Höchstzahl gleichzeitiger Töne 7 – RH bis 5 Töne, LH 1 Ton. Gleiche Tasten bei Schritt 6 werden mit Note-off vor Note-on am selben Tick neu angeschlagen (keine Überlappung).  
**Pedal:** Wirkung über Dauern: Akkord 1 klingt 6 Sechzehntel, Bass liegt den ganzen Takt. CC64 nicht erforderlich.  
**Lage:** Quelllage; RH-Spannweite bis zur Dezime (16 Halbtöne) zulässig und im Prüfbericht ausgewiesen.

**Studien:** `midi/piano/P03_AM-H06_minimal.mid` (minimal), `midi/piano/P03_AM-H06_koordiniert.mid` (koordiniert), `midi/piano/P03_EM-H051_Morricone_Bindung.mid` (bindungsform)

## OC-P04 · Mäandernder Klavierteppich

**Kategorie:** zwei Takte mäandernde (nostalgische) Begleitung  
**Herkunft:** QP: 16 Achtel mit veränderter Tonordnung im zweiten Takt unverändert aus AM-R11; LH-Übernahme E.  
**Zweck:** Mäanderndes Klavierbett (Natur, Fluss, Zeit). Gelegentlich tragend statt generell zusätzlicher Motor.  
**XY:** X 0,15–0,7, Y 0,0–0,45 · **UNRUHE:** Zwilling ab 0,425 (Quelle).  
**Harmonische Voraussetzung:** beliebiger Akkordwechsel.  
**Empfohlene Harmonien:** AM-H13, AM-H14, AM-H18, AM-H34, AM-H36, AM-H38

### Zelle OC-P04 – Quelle AM-R11; Periode 7680 Ticks
Laufzeitprojektion heute: 121114 (AR).  
LH-Rolle: LH (E) nur, wenn das Klavier den Bass übernimmt (Minimalbesetzung, Y nahe null): ganze Noten auf B je Takt. Bei klingendem LB entfällt die LH vollständig – keine Konkurrenz zum Bass.

| Hand | # | Einsatz | Dauer | Vel | Tonreferenz | Absicht | Ziel | Herkunft | Quellereignis |
|---|---|---|---|---|---|---|---|---|---|
| LH | 0 | 0 | 3840 | 50 | B | A |  | E | LH-Übernahme |
| LH | 1 | 3840 | 3840 | 46 | B | A |  | E | LH-Übernahme |
| RH | 0 | 0 | 480 | 54 | A1 | A |  | QP | AM-R11 Arpeggio[0] |
| RH | 1 | 480 | 480 | 46 | A3 | A |  | QP | AM-R11 Arpeggio[1] |
| RH | 2 | 960 | 480 | 50 | A2 | A |  | QP | AM-R11 Arpeggio[2] |
| RH | 3 | 1440 | 480 | 46 | A* | A |  | QP | AM-R11 Arpeggio[3] |
| RH | 4 | 1920 | 480 | 52 | A1 | A |  | QP | AM-R11 Arpeggio[4] |
| RH | 5 | 2400 | 480 | 46 | A3 | A |  | QP | AM-R11 Arpeggio[5] |
| RH | 6 | 2880 | 480 | 48 | A2 | A |  | QP | AM-R11 Arpeggio[6] |
| RH | 7 | 3360 | 480 | 44 | A3 | A |  | QP | AM-R11 Arpeggio[7] |
| RH | 8 | 3840 | 480 | 54 | A1 | A |  | QP | AM-R11 Arpeggio[8] |
| RH | 9 | 4320 | 480 | 46 | A2 | A |  | QP | AM-R11 Arpeggio[9] |
| RH | 10 | 4800 | 480 | 50 | A3 | A |  | QP | AM-R11 Arpeggio[10] |
| RH | 11 | 5280 | 480 | 46 | A* | A |  | QP | AM-R11 Arpeggio[11] |
| RH | 12 | 5760 | 480 | 52 | A2 | A |  | QP | AM-R11 Arpeggio[12] |
| RH | 13 | 6240 | 480 | 46 | A3 | A |  | QP | AM-R11 Arpeggio[13] |
| RH | 14 | 6720 | 480 | 48 | A1 | A |  | QP | AM-R11 Arpeggio[14] |
| RH | 15 | 7200 | 480 | 44 | A2 | A |  | QP | AM-R11 Arpeggio[15] |

Die LH-Zeilen gelten nur in der Übernahmeform (Klavier trägt den Bass).

**UNRUHE-Zwilling** (121614 (AR-Zwilling), ab 0.425): RH wechselt in den vorbereiteten Zwilling; die LH-Übernahme bleibt unverändert. RH-Einsätze: 0, 480, 960, 1440, 2160, 2400, 2880, 3360, 4080, 4320, 4800, 5280, 6000, 6240, 6720, 7200.

**Übernahme:** ersetzt AR (121114), LB nur in der Übernahmeform; unabhängig bleiben LF, LB (Standard), HM/GS. Farbe aus: AR spielt 121114.  
**Polyphonie:** Höchstzahl gleichzeitiger Töne 2 – RH einstimmig in Achteln; LH ein Ton.  
**Pedal:** nicht nötig.  
**Lage:** Quelllage; Übernahme-LH in Basslage des Voicings.

**Studien:** `midi/piano/P04_AM-H18_minimal_LH_Uebernahme.mid` (minimal), `midi/piano/P04_AM-H18_koordiniert.mid` (koordiniert), `midi/piano/P04_AM-H18_AB_A_Original.mid` (ab_original), `midi/piano/P04_AM-H18_AB_B_Zwilling.mid` (ab_zwilling)

## OC-P05 · Klavier gegen den Takt (5/8-Zyklus)

**Kategorie:** unveränderter 5/8-Zyklus  
**Herkunft:** QP: fünf Achtel, Periode 2400 Ticks, unverändert. Die Phase läuft über Takte und Akkordwechsel weiter und trifft nach fünf Takten (19200 Ticks) wieder die Eins.  
**Zweck:** Zeitlosigkeit, Erinnerungsschleife; das Klavier verschiebt sich gegen den Takt.  
**XY:** X 0,3–0,75, Y 0,1–0,5 · **UNRUHE:** Eignung 0–0,5; kein Zwilling.  
**Harmonische Voraussetzung:** Akkordwechsel ≥ 1 Takt (Quelle). Ton wird beim jeweiligen Einsatz aufgelöst; da Einsätze auf dem Achtelraster liegen und Akkorde auf Taktgrenzen wechseln, überschreitet keine Note eine Harmoniegrenze.  
**Empfohlene Harmonien:** AM-H13, AM-H18 (eigene Zuordnung, Quelle nennt kein Modell)

### Zelle OC-P05 – Quelle AM-R22; Periode 2400 Ticks
Laufzeitprojektion heute: 121224 (AR).  
LH-Rolle: keine LH; Bass bleibt beim bestehenden LB.

| Hand | # | Einsatz | Dauer | Vel | Tonreferenz | Absicht | Ziel | Herkunft | Quellereignis |
|---|---|---|---|---|---|---|---|---|---|
| RH | 0 | 0 | 480 | 56 | A1 | A |  | QP | AM-R22 Arpeggio[0] |
| RH | 1 | 480 | 480 | 46 | A3 | A |  | QP | AM-R22 Arpeggio[1] |
| RH | 2 | 960 | 480 | 50 | A2 | A |  | QP | AM-R22 Arpeggio[2] |
| RH | 3 | 1440 | 480 | 46 | A* | A |  | QP | AM-R22 Arpeggio[3] |
| RH | 4 | 1920 | 480 | 44 | A3 | A |  | QP | AM-R22 Arpeggio[4] |

**Übernahme:** ersetzt AR (121224); unabhängig bleiben LF, LB, HM/GS. Farbe aus: AR spielt 121224.  
**Polyphonie:** Höchstzahl gleichzeitiger Töne 1 – einstimmig.  
**Pedal:** nicht nötig.  
**Lage:** Quelllage.

**Studien:** `midi/piano/P05_AM-H13_minimal_10Takte.mid` (minimal), `midi/piano/P05_AM-H13_koordiniert_10Takte.mid` (koordiniert)

## OC-P06 · Kurze melodische Antwort

**Kategorie:** kurze Antwort auf die Hauptmelodie  
**Herkunft:** E: eigene Konstruktion aus vorhandenen Tonreferenzen (AM-Konvention A*+1 = diatonischer Nachbar im Modelltonvorrat). Keine Filmthemen-Nachbildung.  
**Zweck:** Seufzer und Nachklang als Antwort in einer Pause der Hauptmelodie; keine zweite Melodie.  
**XY:** X 0,4–0,9, Y 0,05–0,6 · **UNRUHE:** Eignung 0–0,45.  
**Harmonische Voraussetzung:** Akkord am Antwortstart bleibt mindestens 1920 Ticks bestehen; sonst entfällt die Antwort (keine Umdeutung).  
**Empfohlene Harmonien:** AM-H15, AM-H16, AM-H24, AM-H41

### Zelle OC-P06 – Quelle keine (E); Periode nicht zyklisch (Einzelereignis)
Laufzeitprojektion heute: keine.  
LH-Rolle: keine LH.

| Hand | # | Einsatz | Dauer | Vel | Tonreferenz | Absicht | Ziel | Herkunft | Quellereignis |
|---|---|---|---|---|---|---|---|---|---|
| RH | 0 | 0 | 240 | 50 | A* +1 Okt. +1 diat. | V | 1 | E | A*+1 (diatonischer Nachbar, AM-Konvention) |
| RH | 1 | 240 | 720 | 56 | A* +1 Okt. | A |  | E | A* |
| RH | 2 | 960 | 960 | 44 | A3 +1 Okt. | A |  | E | A3 |

**Platzierung:** mit_hm: Start auf dem ersten Viertelschlag ≥ eine Achtel nach dem Ende einer HM-Note, wenn bis zur nächsten HM-Note mindestens 1920 Ticks frei sind. Höchstens eine Antwort je HM-Phrase. Nie gleichzeitig mit klingenden HM-Tönen. ohne_hm: Höchstens einmal je vier Takte auf Schlag 3 des zweiten Taktes der Phrase (Ticks 5760 + n·15360) als kleine Erinnerung.

**Übernahme:** ersetzt nichts; unabhängig bleiben alle bestehenden Rollen. Farbe aus: keine Antwort (kein Ersatzträger).  
**Polyphonie:** Höchstzahl gleichzeitiger Töne 1 – einstimmig.  
**Pedal:** nicht nötig.  
**Lage:** Ganzfigur-Oktavlage +1 gegenüber dem Quellvoicing (über der Fläche, im Antwortfenster der HM).

**Studien:** `midi/piano/P06_AM-H15_minimal.mid` (minimal), `midi/piano/P06_AM-H15_koordiniert.mid` (koordiniert)

## OC-P07 · Tiefe Einzeltöne unter hoher Fläche

**Kategorie:** geheimnisvolle/dissonante Geste mit konkretem Kontext  
**Herkunft:** Rhythmus: Forschungsraster JW-R47 (Einsätze Schritt 10 und 19, Verfahren N). Tonbezug und Dauern E: Basston, dann tiefster Oberstimmenton eine Oktave tiefer. Die Dissonanz entsteht ausschließlich aus der autorisierten Harmonie (Pedal/Fremdbass), keine freie Fremdtonfreigabe.  
**Zweck:** Lauschen, Geheimnis; mit Herrmann-Fremdbass (HE-H18) als dissonante Reibung.  
**XY:** X 0,1–0,75, Y 0,0–0,3 · **UNRUHE:** Eignung 0,3–0,8 (Quelle JW-R47 Z 0,55); keine Schwelle.  
**Harmonische Voraussetzung:** Pedal oder autorisierter Fremdbass (Quelle: „Pedal, leise Reibung“). Liegt ein Ton über eine Harmoniegrenze, muss er im Folgeakkord enthalten sein (Pedal), sonst endet er an der Grenze.  
**Empfohlene Harmonien:** JW-H61, JW-H03, HE-H18, HE-H67, HE-H05

### Zelle OC-P07 – Quelle JW-R47; Periode 7680 Ticks
Laufzeitprojektion heute: keine.  
LH-Rolle: LH allein; LF bleibt als hohe Fläche (Quelle: „LF hoch, TU tief (Klavier)“).

| Hand | # | Einsatz | Dauer | Vel | Tonreferenz | Absicht | Ziel | Herkunft | Quellereignis |
|---|---|---|---|---|---|---|---|---|---|
| LH | 0 | 2400 | 2160 | 40 | B | A |  | E | JW-R47 TU[0] |
| LH | 1 | 4560 | 3120 | 36 | A1 -1 Okt. | A |  | E | JW-R47 TU[1] |

**Übernahme:** ersetzt TU (die Quelle sieht TU als Klavier vor); unabhängig bleiben LF hoch, LB. Farbe aus: TU-Träger spielt wie bisher.  
**Polyphonie:** Höchstzahl gleichzeitiger Töne 2 – zwei Einzeltöne, deren Nachklang sich kurz überschneiden darf.  
**Pedal:** Nachklang über Dauern (9 bzw. 13 Sechzehntel).  
**Lage:** tiefe LH-Lage; HE-H18 erreicht MIDI 25 (C♯1) aus der Laufzeitbindung.

**Studien:** `midi/piano/P07_JW-H61_minimal.mid` (minimal), `midi/piano/P07_JW-H61_koordiniert.mid` (koordiniert), `midi/piano/P07_HE-H18_dissonant.mid` (kontext)

## OC-P08 · Dramatischer Akkordakzent

**Kategorie:** dramatischer, aber nicht permanenter Akkordakzent  
**Herkunft:** E: einzelner Anschlag aus dem vorhandenen Voicing und Bass; kein neues Harmoniematerial.  
**Zweck:** Ein einziger schwerer Akzent beim Eintritt eines dramatischen Gedankens.  
**XY:** X 0,0–0,6, Y 0,6–1,0 · **UNRUHE:** unabhängig; keine Schwelle.  
**Harmonische Voraussetzung:** erster Akkord des Gedankens dauert mindestens einen Takt; sonst LH-Dauer bis zur Akkordgrenze.  
**Empfohlene Harmonien:** AM-H53, AM-H54, JW-H56, HS-H70

### Zelle OC-P08 – Quelle keine (E); Periode nicht zyklisch (Einzelereignis)
Laufzeitprojektion heute: keine.  
LH-Rolle: LH Bass-Oktave als Gewicht; ergänzt LB/LF, ersetzt nichts.

| Hand | # | Einsatz | Dauer | Vel | Tonreferenz | Absicht | Ziel | Herkunft | Quellereignis |
|---|---|---|---|---|---|---|---|---|---|
| LH | 0 | 0 | 3840 | 100 | B -1 Okt. | A |  | E | B −1 Okt. |
| LH | 1 | 0 | 3840 | 96 | B | A |  | E | B |
| RH | 0 | 0 | 1920 | 96 | V | A |  | E | V (alle Oberstimmen) |

**Platzierung:** regel: Einmal beim Eintritt eines harmonischen Gedankens (erster Akkord); frühestens beim nächsten Gedanken erneut. Mit HM nur auf deren Phrasenbeginn oder in einer HM-Pause, nie mitten in einen HM-Ton.

**Übernahme:** ersetzt nichts; unabhängig bleiben alle bestehenden Rollen. Farbe aus: kein Akzent.  
**Polyphonie:** Höchstzahl gleichzeitiger Töne 7 – LH Oktave + RH bis 5 Töne.  
**Pedal:** Nachklang über LH-Dauer eines Taktes.  
**Lage:** RH Quelllage, LH Bass und Unteroktave.

**Studien:** `midi/piano/P08_AM-H53_minimal.mid` (minimal), `midi/piano/P08_AM-H53_koordiniert.mid` (koordiniert), `midi/piano/P08_JW-H56_minimal.mid` (kontext)
