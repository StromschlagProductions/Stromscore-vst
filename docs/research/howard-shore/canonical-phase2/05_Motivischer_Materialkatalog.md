# 05 · Motivischer Materialkatalog

31 eigenständige Motivformen mit Stützharmonik, Endungsvarianten und Entwicklungsoperatoren.

## Konventionen

- Tonhöhen als Offset zum Tonzentrum (0), Tonnamen beispielhaft in C. Einsatz und Dauer in Rasterschritten (16 = Sechzehntel, 12 = Achteltriolen).
- **Stütze** = Akkord, der während der Note klingen muss. **Schwerpunkte** (Raster 16: Viertel 1 und 3; Raster 12: Halbe; 5er-Zyklus: Viertel 1 und 4) sind *immer* Akkordtöne der Stütze – automatisch geprüft. Nebenzeiten dürfen Durchgangs- oder Nebentöne der angegebenen Skala sein.
- **Kompatible Modelle** werden berechnet: „vollständig“ = alle Stützakkorde kommen im Harmoniemodell vor (Tonklassengleichheit, Grundtonbezug 0).
- **Ähnlichkeitsrisiko:** Die Motive wurden ohne Vorlage einer Shore-Melodie entworfen. Ein Abgleich mit Originalmelodien wurde **nicht** durchgeführt (Partituren standen nicht zur Verfügung). Geprüft wurde nur die Unterscheidbarkeit der Motive untereinander (Intervallfolge und Rhythmus). Für die Produktion empfiehlt sich eine Sperrliste im Plugin (siehe Codex-Übergabe).

## Entwicklungsoperatoren

| ID | Operator | Regel | Vorbild |
|---|---|---|---|
| O01 | Fragmentierung | Nur die ersten 2–3 Noten, Rest Pause; Fragment darf auf jedem Schwerpunkt neu ansetzen. | Q2 (Fragmente des Mitleid-Themas) |
| O02 | Intervalldehnung | Größter Sprung wird um 1–2 HT auf den nächsten Skalenton vergrößert (z. B. kl. Terz → Quarte). | Q4 (Rohan in Dunharrow: kl. Terz → Quarte) |
| O03 | Endungstausch | Noten ab Schritt „ab“ durch eine hinterlegte Endung ersetzen (steigend ↔ fallend, offen ↔ geschlossen). | Q4 (Gondor in Decline/Ascension) |
| O04 | Reharmonisierung | Gleiche Noten, alternative Stütze; Schwerpunkttöne müssen Akkordtöne bleiben (geprüft). | Q4 (Beacons) |
| O05 | Modus-Umfärbung | Tonklassen schrittweise abbilden: ionisch → mixolydisch (11→10) → dorisch (4→3) → äolisch (9→8) → phrygisch (2→1). | Q1 (Kulturstufen), eigene Ableitung |
| O06 | Augmentation / Diminution | Alle Dauern ×2 bzw. ×½ (Raster bleibt). | Standardverfahren |
| O07 | Kanon / Gegenbewegung | Kopie in der Gegenstimme mit 8 oder 16 Schritten Versatz, −5 oder −12 HT; alternativ Spiegelung um den Anfangston. | Q4 (Gondor-Kanon) |
| O08 | Instrumentaler Aufbau | Gleiche Linie: 1 Stimme → Oktavverdopplung → Terz-/Sextparallele → Tutti (über Rollen, nicht über Instrumente). | Q2 (Fellowship: 1 Horn → 3 Hörner → Tutti) |
| O09 | Sequenzierung | Motiv auf der nächsten Skalenstufe wiederholen (diatonisch), höchstens zweimal. | Standardverfahren |
| O10 | Pinched / eingeengt | Ambitus halbieren (Sprünge → Schritte), Dauern ×½, Velocity −20, enges Register. | Q4 (eingeengte Fassungen des History-Themas) |
| O11 | Hybridisierung | Kopf von Motiv A + Schluss von Motiv B, wenn der Anschlusston ≤ 2 HT entfernt ist. | Q4 (Konvergenz im dritten Film) |
| O12 | Chromatische Verzerrung | Ein Ton pro Takt um ±1 HT alteriert (Verstümmelung), nur bei UNRUHE ≥ 40. | Q14 (Gollum-Thema bewusst verstümmelt) |

## Übersicht

| ID | Name | Rolle | Skala | Kontur | Ambitus | XY | Partner | Operatoren |
|---|---|---|---|---|---|---|---|---|
| M01 | Feldweg (Frage) | Hauptmelodie | ionisch | `+---++-` | 7 | 0.88/0.15 | M02 | O01, O05, O08 |
| M02 | Feldweg (Antwort) | Hauptmelodie | ionisch | `--+---` | 9 | 0.88/0.15 | M01 | O05, O06 |
| M03 | Hügelchen | Hauptmelodie | pentatonik-dur | `+++---+-` | 7 | 0.92/0.32 | – | O06, O09 |
| M04 | Kaminlied | Hauptmelodie | ionisch | `+---` | 5 | 0.94/0.05 | – | O06, O04 |
| M05 | Erinnerungsbogen | Hauptmelodie | harmonisch-dur | `+--+-+` | 9 | 0.76/0.10 | – | O03, O05, O10 |
| M06 | Klagebogen | Hauptmelodie | äolisch | `---+-` | 7 | 0.30/0.22 | – | O01, O06, O10 |
| M07 | Seufzerkette | Gegenstimme | äolisch | `------` | 10 | 0.35/0.25 | – | O07, O11 |
| M08 | Verlorene Frage | Hauptmelodie | dorisch | `++++--` | 9 | 0.48/0.22 | – | O02, O03 |
| M09 | Schmerzliche Sexte | Hauptmelodie | äolisch | `--+-` | 8 | 0.25/0.15 | – | O02, O06 |
| M10 | Abschiedswendung | Hauptmelodie | dur-moll | `++--` | 5 | 0.72/0.14 | – | O04, O06 |
| M11 | Wächterruf | Hauptmelodie | mixolydisch | `+---+` | 12 | 0.40/0.40 | M12 | O02, O08, O09 |
| M12 | Gegenruf | Gegenstimme | mixolydisch | `+-` | 7 | 0.40/0.40 | M11 | O01, O07 |
| M13 | Steinerne Inschrift | Hauptmelodie | dorisch | `+-+++--` | 10 | 0.45/0.35 | – | O02, O03, O07 |
| M14 | Quintenpfad | Hauptmelodie | äolisch | `---++` | 5 | 0.32/0.46 | – | O06, O07 |
| M15 | Mixolydischer Gruß | Hauptmelodie | mixolydisch | `++----+` | 7 | 0.80/0.45 | – | O05, O09 |
| M16 | Hijaz-Seufzer | Hauptmelodie | hijaz | `+----` | 8 | 0.36/0.10 | – | O01, O06 |
| M17 | Kleinterz-Spiegel | Hauptmelodie | oktatonisch-HG | `-++-` | 6 | 0.32/0.12 | – | O01, O11 |
| M18 | Glimmen | Tupfer | pentatonik-dur | `-+` | 7 | 0.70/0.06 | – | O01, O09 |
| M19 | Ungelöste Frage | Hauptmelodie | äolisch | `+--+` | 7 | 0.50/0.06 | – | O03, O06 |
| M20 | Halbtonkreis | Gegenstimme | chromatisch | `+--+` | 2 | 0.16/0.24 | – | O06, O12 |
| M21 | Sekundpfahl | Gegenstimme | chromatisch | `+-+--+` | 2 | 0.08/0.50 | – | O06, O12 |
| M22 | Schmiedestoß (5er-Zyklus) | Stich | chromatisch | `+--=-+` | 4 | 0.06/0.78 | – | O06, O12 |
| M23 | Abstiegsfluch | Hauptmelodie | chromatisch | `-+` | 7 | 0.18/0.56 | – | O02, O06 |
| M24 | Aufbruchsprung | Hauptmelodie | mixolydisch | `+++++--` | 14 | 0.80/0.58 | – | O03, O08, O02 |
| M25 | Bannerlinie | Hauptmelodie | ionisch | `=+--++-` | 9 | 0.82/0.70 | – | O02, O08, O07 |
| M26 | Krönungsplateau | Hauptmelodie | mixolydisch | `=++--` | 4 | 0.90/0.90 | – | O06, O08 |
| M27 | Heldenwende (Moll → Dur) | Hauptmelodie | dur-moll | `++-++` | 7 | 0.64/0.62 | – | O04, O05 |
| M28 | Innere Stimme | Gegenstimme | ionisch | `++-` | 3 | 0.82/0.30 | – | O07 |
| M29 | Klarinettenlinie | Gegenstimme | äolisch | `-----` | 8 | 0.36/0.30 | – | O07, O11 |
| M30 | Wellenlinie | Hauptmelodie | pentatonik-dur | `++++---+--` | 9 | 0.86/0.18 | – | O06, O10 |
| M31 | Trauerruf | Hauptmelodie | dorisch | `----` | 12 | 0.30/0.30 | – | O02, O06, O10 |

### M01 · Feldweg (Frage)

- **Ausdruck / Rolle:** Heimat, Frage · Hauptmelodie · XY 0.88/0.15
- **Skala:** ionisch (0,2,4,5,7,9,11) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** G♩ A♪ G♪ E♩. D♪ E♩ G♩ D𝅗𝅥
- **Intervalle:** +2, -2, -3, -2, +2, +3, -5 · Ambitus 7 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 7 | G | 0 | 4 | 0:M |
| 9 | A | 4 | 2 | 0:M |
| 7 | G | 6 | 2 | 0:M |
| 4 | E | 8 | 6 | 0:M |
| 2 | D | 14 | 2 | 0:M |
| 4 | E | 16 | 4 | 0:M |
| 7 | G | 20 | 4 | 0:M |
| 2 | D | 24 | 8 | 7:M |

- **Stützharmonik:** 0–24: `0:M` (C) · 24–32: `7:M` (G)
- **Reharmonisierung (O04, geprüft):** 0–8: `0:M` (C) · 8–16: `9:m` (Am) · 16–24: `4:m` (Em) · 24–32: `7:sus4` (Gsus4)
- **Call-and-Response-Partner:** M02
- **Kompatible Modelle:** H22, H25, H41, H44, H57, H59, H72 · teilweise: H09, H10, H14, H16, H18, H20, H24, H31
- **Operatoren:** O01, O05, O08 · **Quelle:** Q1 (diatonisch-pentatonische Hobbit-Melodik), freie Ableitung · **Sicherheit:** D – freie Ableitung

### M02 · Feldweg (Antwort)

- **Ausdruck / Rolle:** Heimkehr, Antwort · Hauptmelodie · XY 0.88/0.15
- **Skala:** ionisch (0,2,4,5,7,9,11) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** A♪ G♪ E♩ F♪ E♪ D♩ C𝅝
- **Intervalle:** -2, -3, +1, -1, -2, -2 · Ambitus 9 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 9 | A | 0 | 2 | 9:m |
| 7 | G | 2 | 2 | 9:m |
| 4 | E | 4 | 4 | 9:m |
| 5 | F | 8 | 2 | 5:M |
| 4 | E | 10 | 2 | 5:M |
| 2 | D | 12 | 4 | 5:M |
| 0 | C | 16 | 16 | 0:M |

- **Stützharmonik:** 0–8: `9:m` (Am) · 8–16: `5:M` (F) · 16–32: `0:M` (C)
- **Endung „offen“ (ab Schritt 16, geprüft):** D𝅝 · Stütze `7:sus4`
- **Endung „moll_plagal“ (ab Schritt 16, geprüft):** C𝅝 · Stütze `5:m/0`
- **Call-and-Response-Partner:** M01
- **Kompatible Modelle:** H25, H72 · teilweise: H14, H19, H21, H22, H24, H38, H39, H41
- **Operatoren:** O05, O06 · **Quelle:** freie Ableitung · **Sicherheit:** D – freie Ableitung

### M03 · Hügelchen

- **Ausdruck / Rolle:** Tanz, Unbeschwertheit · Hauptmelodie · XY 0.92/0.32
- **Skala:** pentatonik-dur (0,2,4,7,9) · Raster 12 · Länge 24 Schritte
- **Tonfolge in C:** C♩³ D♪³ E♩³ G♪³ E♩ D♩ C𝅗𝅥 D♩ C♩
- **Intervalle:** +2, +2, +3, -3, -2, -2, +2, -2 · Ambitus 7 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 0 | C | 0 | 2 | 0:M |
| 2 | D | 2 | 1 | 0:M |
| 4 | E | 3 | 2 | 0:M |
| 7 | G | 5 | 1 | 0:M |
| 4 | E | 6 | 3 | 0:M |
| 2 | D | 9 | 3 | 0:M |
| 0 | C | 12 | 6 | 0:M |
| 2 | D | 18 | 3 | 7:M |
| 0 | C | 21 | 3 | 7:M |

- **Stützharmonik:** 0–18: `0:M` (C) · 18–24: `7:M` (G)
- **Kompatible Modelle:** H22, H25, H41, H44, H57, H59, H72 · teilweise: H09, H10, H14, H16, H18, H20, H24, H31
- **Operatoren:** O06, O09 · **Quelle:** Q2 (Tanzfiguren Auenland), freie Ableitung · **Sicherheit:** D – freie Ableitung

### M04 · Kaminlied

- **Ausdruck / Rolle:** Geborgenheit, Ruhe · Hauptmelodie · XY 0.94/0.05
- **Skala:** ionisch (0,2,4,5,7,9,11) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** E𝅗𝅥 F♩ E♩ D𝅗𝅥 C𝅗𝅥
- **Intervalle:** +1, -1, -2, -2 · Ambitus 5 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 4 | E | 0 | 8 | 0:M |
| 5 | F | 8 | 4 | 5:M/0 |
| 4 | E | 12 | 4 | 5:M/0 |
| 2 | D | 16 | 8 | 7:sus4 |
| 0 | C | 24 | 8 | 0:M |

- **Stützharmonik:** 0–8: `0:M` (C) · 8–16: `5:M/0` (F/C) · 16–24: `7:sus4` (Gsus4) · 24–32: `0:M` (C)
- **Kompatible Modelle:** H22, H41, H43, H44 · teilweise: H09, H10, H14, H16, H18, H20, H21, H24
- **Operatoren:** O06, O04 · **Quelle:** freie Ableitung · **Sicherheit:** D – freie Ableitung
- **Hinweis:** Sehr einfache Linie; trägt durch Dauer und Harmonik, nicht durch Kontur.

### M05 · Erinnerungsbogen

- **Ausdruck / Rolle:** Nostalgie · Hauptmelodie · XY 0.76/0.10
- **Skala:** harmonisch-dur (0,2,4,5,7,8,11) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** G♩ E𝅗𝅥 D♪ C♪ D♩. B♪ C𝅗𝅥
- **Intervalle:** +9, -2, -2, +2, -3, +1 · Ambitus 9 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| -5 | G | 0 | 4 | 0:M |
| 4 | E | 4 | 8 | 0:M |
| 2 | D | 12 | 2 | 0:M |
| 0 | C | 14 | 2 | 0:M |
| 2 | D | 16 | 6 | 7:M |
| -1 | B | 22 | 2 | 7:M |
| 0 | C | 24 | 8 | 0:M |

- **Stützharmonik:** 0–16: `0:M` (C) · 16–24: `7:M` (G) · 24–32: `0:M` (C)
- **Endung „getruebt“ (ab Schritt 16, geprüft):** A♭♩. G♪ E𝅗𝅥 · Stütze `5:m`, `0:M`
- **Kompatible Modelle:** H22, H25, H41, H44, H57, H59, H72 · teilweise: H09, H10, H14, H16, H18, H20, H24, H31
- **Operatoren:** O03, O05, O10 · **Quelle:** freie Ableitung · **Sicherheit:** D – freie Ableitung

### M06 · Klagebogen

- **Ausdruck / Rolle:** Trauer · Hauptmelodie · XY 0.30/0.22
- **Skala:** äolisch (0,2,3,5,7,8,10) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** G♩ F♪ E♭♪ D♩ E♭♩ C𝅝
- **Intervalle:** -2, -2, -1, +1, -3 · Ambitus 7 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 7 | G | 0 | 4 | 0:m |
| 5 | F | 4 | 2 | 0:m |
| 3 | E♭ | 6 | 2 | 0:m |
| 2 | D | 8 | 4 | 7:sus4 |
| 3 | E♭ | 12 | 4 | 7:sus4 |
| 0 | C | 16 | 16 | 0:m |

- **Stützharmonik:** 0–8: `0:m` (Cm) · 8–16: `7:sus4` (Gsus4) · 16–32: `0:m` (Cm)
- **Kompatible Modelle:** H32, H43, H53, H78, H80 · teilweise: H01, H02, H03, H04, H05, H06, H07, H08
- **Operatoren:** O01, O06, O10 · **Quelle:** freie Ableitung (Phase-1-Zelle M13 überarbeitet) · **Sicherheit:** D – freie Ableitung

### M07 · Seufzerkette

- **Ausdruck / Rolle:** Melancholie · Gegenstimme · XY 0.35/0.25
- **Skala:** äolisch (0,2,3,5,7,8,10) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** A♭♩. G♪ F♩. E♭♪ D♩. C♪ B♭𝅗𝅥
- **Intervalle:** -1, -2, -2, -1, -2, -2 · Ambitus 10 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 8 | A♭ | 0 | 6 | 8:M |
| 7 | G | 6 | 2 | 8:M |
| 5 | F | 8 | 6 | 5:m |
| 3 | E♭ | 14 | 2 | 5:m |
| 2 | D | 16 | 6 | 10:M |
| 0 | C | 22 | 2 | 10:M |
| -2 | B♭ | 24 | 8 | 10:M |

- **Stützharmonik:** 0–8: `8:M` (A♭) · 8–16: `5:m` (Fm) · 16–32: `10:M` (B♭)
- **Kompatible Modelle:** H51 · teilweise: H06, H33, H39, H50, H53, H56, H71, H79
- **Operatoren:** O07, O11 · **Quelle:** freie Ableitung · **Sicherheit:** D – freie Ableitung

### M08 · Verlorene Frage

- **Ausdruck / Rolle:** Sehnsucht, offene Frage · Hauptmelodie · XY 0.48/0.22
- **Skala:** dorisch (0,2,3,5,7,9,10) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** C♩ E♭♩ F♪ G♪ A♩ G𝅗𝅥. F♩
- **Intervalle:** +3, +2, +2, +2, -2, -2 · Ambitus 9 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 0 | C | 0 | 4 | 0:m |
| 3 | E♭ | 4 | 4 | 0:m |
| 5 | F | 8 | 2 | 5:M |
| 7 | G | 10 | 2 | 5:M |
| 9 | A | 12 | 4 | 5:M |
| 7 | G | 16 | 12 | 0:m |
| 5 | F | 28 | 4 | 0:m |

- **Stützharmonik:** 0–8: `0:m` (Cm) · 8–16: `5:M` (F) · 16–32: `0:m` (Cm)
- **Endung „antwort_abwaerts“ (ab Schritt 16, geprüft):** G♩ E♭♩ D♩ C♩ · Stütze `0:m`, `7:sus4`
- **Endung „antwort_hell“ (ab Schritt 16, geprüft):** A𝅗𝅥 C𝅗𝅥 · Stütze `5:M`, `5:M`
- **Kompatible Modelle:** H32, H36, H43, H49, H52, H58, H68, H75, H80 · teilweise: H01, H02, H04, H05, H06, H08, H10, H19
- **Operatoren:** O02, O03 · **Quelle:** Q1 (dorische Färbung), freie Ableitung · **Sicherheit:** D – freie Ableitung

### M09 · Schmerzliche Sexte

- **Ausdruck / Rolle:** Schmerz, Erinnerung · Hauptmelodie · XY 0.25/0.15
- **Skala:** äolisch (0,2,3,5,7,8,10) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** E♭♩. D♪ C♩ A♭♩ G𝅝
- **Intervalle:** -1, -2, +8, -1 · Ambitus 8 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 3 | E♭ | 0 | 6 | 0:m |
| 2 | D | 6 | 2 | 0:m |
| 0 | C | 8 | 4 | 0:m |
| 8 | A♭ | 12 | 4 | 0:m |
| 7 | G | 16 | 16 | 3:M/7 |

- **Stützharmonik:** 0–16: `0:m` (Cm) · 16–32: `3:M/7` (E♭/G)
- **Kompatible Modelle:** H05, H06, H32, H33, H49 · teilweise: H01, H02, H04, H08, H10, H27, H28, H29
- **Operatoren:** O02, O06 · **Quelle:** freie Ableitung · **Sicherheit:** D – freie Ableitung

### M10 · Abschiedswendung

- **Ausdruck / Rolle:** Abschied, bittersüß · Hauptmelodie · XY 0.72/0.14
- **Skala:** dur-moll (0,2,3,4,5,7,8,9,10,11) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** E♩ G♩ A♩ A♭♩ G𝅝
- **Intervalle:** +3, +2, -1, -1 · Ambitus 5 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 4 | E | 0 | 4 | 0:M |
| 7 | G | 4 | 4 | 0:M |
| 9 | A | 8 | 4 | 5:M |
| 8 | A♭ | 12 | 4 | 5:m |
| 7 | G | 16 | 16 | 0:M |

- **Stützharmonik:** 0–8: `0:M` (C) · 8–12: `5:M` (F) · 12–16: `5:m` (Fm) · 16–32: `0:M` (C)
- **Kompatible Modelle:** H24 · teilweise: H09, H10, H14, H16, H18, H19, H20, H22
- **Operatoren:** O04, O06 · **Quelle:** Q6 (Moll-Plagal), freie Ableitung · **Sicherheit:** D – freie Ableitung

### M11 · Wächterruf

- **Ausdruck / Rolle:** Ruf, Wacht, Archaik · Hauptmelodie · XY 0.40/0.40
- **Skala:** mixolydisch (0,2,4,5,7,9,10) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** C♩. G♪ F𝅗𝅥 C♩ G♩ C𝅗𝅥
- **Intervalle:** +7, -2, -5, -5, +5 · Ambitus 12 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 0 | C | 0 | 6 | 0:5 |
| 7 | G | 6 | 2 | 0:5 |
| 5 | F | 8 | 8 | 10:M |
| 0 | C | 16 | 4 | 0:5 |
| -5 | G | 20 | 4 | 0:5 |
| 0 | C | 24 | 8 | 0:5 |

- **Stützharmonik:** 0–8: `0:5` (C5) · 8–16: `10:M` (B♭) · 16–32: `0:5` (C5)
- **Call-and-Response-Partner:** M12
- **Kompatible Modelle:** H79 · teilweise: H01, H03, H06, H13, H18, H35, H37, H39
- **Operatoren:** O02, O08, O09 · **Quelle:** Q2 (Hornrufe, Quarten/Quinten), freie Ableitung · **Sicherheit:** D – freie Ableitung

### M12 · Gegenruf

- **Ausdruck / Rolle:** Antwort aus der Ferne · Gegenstimme · XY 0.40/0.40
- **Skala:** mixolydisch (0,2,4,5,7,9,10) · Raster 16 · Länge 16 Schritte
- **Tonfolge in C:** F♪ G♪ C𝅗𝅥.
- **Intervalle:** +2, -7 · Ambitus 7 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 5 | F | 0 | 2 | 10:M |
| 7 | G | 2 | 2 | 10:M |
| 0 | C | 4 | 12 | 0:5 |

- **Stützharmonik:** 0–4: `10:M` (B♭) · 4–16: `0:5` (C5)
- **Call-and-Response-Partner:** M11
- **Kompatible Modelle:** H79 · teilweise: H01, H03, H06, H13, H18, H35, H37, H39
- **Operatoren:** O01, O07 · **Quelle:** freie Ableitung · **Sicherheit:** D – freie Ableitung

### M13 · Steinerne Inschrift

- **Ausdruck / Rolle:** Würde, alte Völker · Hauptmelodie · XY 0.45/0.35
- **Skala:** dorisch (0,2,3,5,7,9,10) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** C♩ F♩ E♭♪ F♪ G♩ B♭♩. A♪ G𝅗𝅥
- **Intervalle:** +5, -2, +2, +2, +3, -1, -2 · Ambitus 10 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 0 | C | 0 | 4 | 0:m |
| 5 | F | 4 | 4 | 0:m |
| 3 | E♭ | 8 | 2 | 0:m |
| 5 | F | 10 | 2 | 0:m |
| 7 | G | 12 | 4 | 0:m |
| 10 | B♭ | 16 | 6 | 10:M |
| 9 | A | 22 | 2 | 10:M |
| 7 | G | 24 | 8 | 0:m |

- **Stützharmonik:** 0–16: `0:m` (Cm) · 16–24: `10:M` (B♭) · 24–32: `0:m` (Cm)
- **Endung „aufgehellt“ (ab Schritt 24, geprüft):** A𝅗𝅥 · Stütze `5:M`
- **Kompatible Modelle:** H06, H49, H50, H51, H58, H79 · teilweise: H01, H02, H04, H05, H08, H10, H18, H27
- **Operatoren:** O02, O03, O07 · **Quelle:** Q1 (modale Menschen-Melodik), freie Ableitung · **Sicherheit:** D – freie Ableitung

### M14 · Quintenpfad

- **Ausdruck / Rolle:** Zwergenwürde, Tiefe · Hauptmelodie · XY 0.32/0.46
- **Skala:** äolisch (0,2,3,5,7,8,10) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** C𝅗𝅥 B♭♩ A♭♩ G𝅗𝅥 B♭♩ C♩
- **Intervalle:** -2, -2, -1, +3, +2 · Ambitus 5 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 0 | C | 0 | 8 | 0:5 |
| -2 | B♭ | 8 | 4 | 10:5 |
| -4 | A♭ | 12 | 4 | 8:5 |
| -5 | G | 16 | 8 | 0:5 |
| -2 | B♭ | 24 | 4 | 10:5 |
| 0 | C | 28 | 4 | 10:5 |

- **Stützharmonik:** 0–8: `0:5` (C5) · 8–12: `10:5` (B♭5) · 12–16: `8:5` (A♭5) · 16–24: `0:5` (C5) · 24–32: `10:5` (B♭5)
- **Kompatible Modelle:** H35, H45, H79 · teilweise: H01, H03, H13, H61, H76
- **Operatoren:** O06, O07 · **Quelle:** Q2 (offene Quinten Moria), freie Ableitung · **Sicherheit:** D – freie Ableitung
- **Hinweis:** Für Parallelführung in Quinten (Gegenstimme = Motiv −5 bzw. +7) geeignet.

### M15 · Mixolydischer Gruß

- **Ausdruck / Rolle:** Aufbruch, Volkston · Hauptmelodie · XY 0.80/0.45
- **Skala:** mixolydisch (0,2,4,5,7,9,10) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** G♪ B♭♪ C𝅗𝅥 B♭♩ A♩ G♩ F♩ G♩
- **Intervalle:** +3, +2, -2, -1, -2, -2, +2 · Ambitus 7 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 7 | G | 0 | 2 | 0:M |
| 10 | B♭ | 2 | 2 | 0:M |
| 12 | C | 4 | 8 | 0:M |
| 10 | B♭ | 12 | 4 | 0:M |
| 9 | A | 16 | 4 | 5:M |
| 7 | G | 20 | 4 | 5:M |
| 5 | F | 24 | 4 | 10:M |
| 7 | G | 28 | 4 | 10:M |

- **Stützharmonik:** 0–16: `0:M` (C) · 16–24: `5:M` (F) · 24–32: `10:M` (B♭)
- **Kompatible Modelle:** H42, H44, H58, H59, H71 · teilweise: H18, H22, H24, H25, H39, H41, H43, H49
- **Operatoren:** O05, O09 · **Quelle:** Q6 (♭VII = folk), freie Ableitung · **Sicherheit:** D – freie Ableitung

### M16 · Hijaz-Seufzer

- **Ausdruck / Rolle:** Fremdheit, Klage · Hauptmelodie · XY 0.36/0.10
- **Skala:** hijaz (0,1,4,5,7,8,10) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** G♩. A♭♪ F♩ E𝅗𝅥 D♭♩ C𝅗𝅥
- **Intervalle:** +1, -3, -1, -3, -1 · Ambitus 8 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 7 | G | 0 | 6 | 0:M |
| 8 | A♭ | 6 | 2 | 0:M |
| 5 | F | 8 | 4 | 1:M |
| 4 | E | 12 | 8 | 1:M |
| 1 | D♭ | 20 | 4 | 0:M |
| 0 | C | 24 | 8 | 0:M |

- **Stützharmonik:** 0–8: `0:M` (C) · 8–16: `1:M` (D♭) · 16–32: `0:M` (C)
- **Kompatible Modelle:** H09, H47 · teilweise: H02, H10, H14, H16, H18, H20, H22, H24
- **Operatoren:** O01, O06 · **Quelle:** Q2 (Hijaz, FOTR CR D3/T2), freie Ableitung · **Sicherheit:** D – freie Ableitung

### M17 · Kleinterz-Spiegel

- **Ausdruck / Rolle:** Mystik, Zauber · Hauptmelodie · XY 0.32/0.12
- **Skala:** oktatonisch-HG (0,1,3,4,6,7,9,10) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** G𝅗𝅥 E♭♩ E♩ A𝅗𝅥 F♯𝅗𝅥
- **Intervalle:** -4, +1, +5, -3 · Ambitus 6 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 7 | G | 0 | 8 | 0:m |
| 3 | E♭ | 8 | 4 | 0:m |
| 4 | E | 12 | 4 | 9:m |
| 9 | A | 16 | 8 | 9:m |
| 6 | F♯ | 24 | 8 | 6:m |

- **Stützharmonik:** 0–12: `0:m` (Cm) · 12–24: `9:m` (Am) · 24–32: `6:m` (F♯m)
- **Kompatible Modelle:** H08 · teilweise: H65, H69
- **Operatoren:** O01, O11 · **Quelle:** Q1 (Kleinterz-Achsen), freie Ableitung · **Sicherheit:** D – freie Ableitung

### M18 · Glimmen

- **Ausdruck / Rolle:** Funkeln, Hoffnungsschimmer · Tupfer · XY 0.70/0.06
- **Skala:** pentatonik-dur (0,2,4,7,9) · Raster 16 · Länge 16 Schritte
- **Tonfolge in C:** D♪ C♪ G𝅗𝅥
- **Intervalle:** -2, +7 · Ambitus 7 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 14 | D | 0 | 2 | 0:add9 |
| 12 | C | 4 | 2 | 0:add9 |
| 19 | G | 8 | 8 | 0:add9 |

- **Stützharmonik:** 0–16: `0:add9` (Cadd9)
- **Kompatible Modelle:** H19, H22, H23, H24, H74
- **Operatoren:** O01, O09 · **Quelle:** freie Ableitung · **Sicherheit:** D – freie Ableitung

### M19 · Ungelöste Frage

- **Ausdruck / Rolle:** Geheimnis, Erwartung · Hauptmelodie · XY 0.50/0.06
- **Skala:** äolisch (0,2,3,5,7,8,10) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** F𝅗𝅥 G♩ D♩ C♩ D𝅗𝅥.
- **Intervalle:** +2, -5, -2, +2 · Ambitus 7 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 5 | F | 0 | 8 | 5:sus2 |
| 7 | G | 8 | 4 | 0:5 |
| 2 | D | 12 | 4 | 0:5 |
| 0 | C | 16 | 4 | 0:sus2 |
| 2 | D | 20 | 12 | 0:sus2 |

- **Stützharmonik:** 0–8: `5:sus2` (Fsus2) · 8–16: `0:5` (C5) · 16–32: `0:sus2` (Csus2)
- **Kompatible Modelle:** H13 · teilweise: H03, H78
- **Operatoren:** O03, O06 · **Quelle:** freie Ableitung · **Sicherheit:** D – freie Ableitung

### M20 · Halbtonkreis

- **Ausdruck / Rolle:** Verführung, Beklemmung · Gegenstimme · XY 0.16/0.24
- **Skala:** chromatisch (0,1,2,3,4,5,6,7,8,9,10,11) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** G𝅗𝅥 A♭♩ G♩ F♯♩ G𝅗𝅥.
- **Intervalle:** +1, -1, -1, +1 · Ambitus 2 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 7 | G | 0 | 8 | 0:m |
| 8 | A♭ | 8 | 4 | 8:m |
| 7 | G | 12 | 4 | 8:m |
| 6 | F♯ | 16 | 4 | 11:m |
| 7 | G | 20 | 12 | 11:m |

- **Stützharmonik:** 0–8: `0:m` (Cm) · 8–16: `8:m` (A♭m) · 16–24: `11:m` (Bm) · 24–32: `0:m` (Cm)
- **Kompatible Modelle:** – (Stütze als eigene Folge spielbar) · teilweise: H01, H02, H04, H05, H06, H08, H10, H27
- **Operatoren:** O06, O12 · **Quelle:** Q5 (Halbtonbewegung des Ring-Materials, nur Prinzip), freie Ableitung · **Sicherheit:** D – freie Ableitung

### M21 · Sekundpfahl

- **Ausdruck / Rolle:** Bedrohung, Starre · Gegenstimme · XY 0.08/0.50
- **Skala:** chromatisch (0,1,2,3,4,5,6,7,8,9,10,11) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** C♩ D♭♩ C♪ D♭♪ C♩ B♩ C𝅗𝅥.
- **Intervalle:** +1, -1, +1, -1, -1, +1 · Ambitus 2 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 0 | C | 0 | 4 | 0:m |
| 1 | D♭ | 4 | 4 | 0:m |
| 0 | C | 8 | 2 | 0:m |
| 1 | D♭ | 10 | 2 | 0:m |
| 0 | C | 12 | 4 | 0:m |
| -1 | B | 16 | 4 | 7:M |
| 0 | C | 20 | 12 | 7:M |

- **Stützharmonik:** 0–16: `0:m` (Cm) · 16–24: `7:M` (G) · 24–32: `0:m` (Cm)
- **Kompatible Modelle:** H31, H34, H51, H53, H63, H68 · teilweise: H01, H02, H04, H05, H06, H08, H10, H22
- **Operatoren:** O06, O12 · **Quelle:** freie Ableitung · **Sicherheit:** D – freie Ableitung

### M22 · Schmiedestoß (5er-Zyklus)

- **Ausdruck / Rolle:** Maschine · Stich · XY 0.06/0.78
- **Skala:** chromatisch (0,1,2,3,4,5,6,7,8,9,10,11) · Raster 16 · Länge 20 Schritte · unabhängiger 5/4-Zyklus
- **Tonfolge in C:** C♪ E♭♪ D♭♩ C♩ C♪ B♪ C♩
- **Intervalle:** +3, -2, -1, +0, -1, +1 · Ambitus 4 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 0 | C | 0 | 2 | 0:m |
| 3 | E♭ | 2 | 2 | 0:m |
| 1 | D♭ | 4 | 4 | 0:m |
| 0 | C | 8 | 4 | 0:m |
| 0 | C | 12 | 2 | 0:m |
| -1 | B | 14 | 2 | 0:m |
| 0 | C | 16 | 4 | 0:m |

- **Stützharmonik:** 0–20: `0:m` (Cm)
- **Kompatible Modelle:** H01, H02, H04, H05, H06, H08, H10, H27, H28, H29, H31, H32, H33, H34, H36, H43, H46, H48, H49, H50, H51, H52, H53, H54, H58, H60, H63, H65, H67, H68, H69, H75, H77, H78, H79, H80
- **Operatoren:** O06, O12 · **Quelle:** Q2 (Five Beat Pattern), freie Ableitung · **Sicherheit:** D – freie Ableitung
- **Hinweis:** Unabhängiger 5/4-Zyklus; Schwerpunkte Viertel 1 und 4 (Schritt 0 und 12).

### M23 · Abstiegsfluch

- **Ausdruck / Rolle:** Abgrund · Hauptmelodie · XY 0.18/0.56
- **Skala:** chromatisch (0,1,2,3,4,5,6,7,8,9,10,11) · Raster 16 · Länge 16 Schritte
- **Tonfolge in C:** G♩ C♩ F♯𝅗𝅥
- **Intervalle:** -7, +6 · Ambitus 7 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 7 | G | 0 | 4 | 0:5 |
| 0 | C | 4 | 4 | 0:5 |
| 6 | F♯ | 8 | 8 | 6:tt |

- **Stützharmonik:** 0–8: `0:5` (C5) · 8–16: `6:tt` (F♯–C (Tritonus))
- **Kompatible Modelle:** H45 · teilweise: H01, H03, H13, H35, H61, H76, H79
- **Operatoren:** O02, O06 · **Quelle:** Q9 [FAN] (Quinte → Tritonus als Prinzip), freie Ableitung · **Sicherheit:** D – freie Ableitung

### M24 · Aufbruchsprung

- **Ausdruck / Rolle:** Aufbruch, Mut · Hauptmelodie · XY 0.80/0.58
- **Skala:** mixolydisch (0,2,4,5,7,9,10) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** C♩. G♪ A♪ B♭♪ C♩ D♩. C♪ B♭𝅗𝅥
- **Intervalle:** +7, +2, +1, +2, +2, -2, -2 · Ambitus 14 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 0 | C | 0 | 6 | 0:M |
| 7 | G | 6 | 2 | 0:M |
| 9 | A | 8 | 2 | 5:M |
| 10 | B♭ | 10 | 2 | 5:M |
| 12 | C | 12 | 4 | 5:M |
| 14 | D | 16 | 6 | 10:M |
| 12 | C | 22 | 2 | 10:M |
| 10 | B♭ | 24 | 8 | 10:M |

- **Stützharmonik:** 0–8: `0:M` (C) · 8–16: `5:M` (F) · 16–32: `10:M` (B♭)
- **Endung „ankunft“ (ab Schritt 16, geprüft):** D♩ E♩ G𝅗𝅥 · Stütze `10:M`, `0:M`
- **Endung „rueckzug“ (ab Schritt 16, geprüft):** B♭♩ A♩ G𝅗𝅥 · Stütze `10:M`, `0:M`
- **Kompatible Modelle:** H42, H44, H58, H59, H71 · teilweise: H18, H22, H24, H25, H39, H41, H43, H49
- **Operatoren:** O03, O08, O02 · **Quelle:** freie Ableitung · **Sicherheit:** D – freie Ableitung

### M25 · Bannerlinie

- **Ausdruck / Rolle:** Heroik, Fanfare · Hauptmelodie · XY 0.82/0.70
- **Skala:** ionisch (0,2,4,5,7,9,11) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** C♪. C𝅘𝅥𝅯 G𝅗𝅥 F♪ E♪ F♩ A♩ G𝅗𝅥
- **Intervalle:** +0, +7, -2, -1, +1, +4, -2 · Ambitus 9 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 0 | C | 0 | 3 | 0:M |
| 0 | C | 3 | 1 | 0:M |
| 7 | G | 4 | 8 | 0:M |
| 5 | F | 12 | 2 | 0:M |
| 4 | E | 14 | 2 | 0:M |
| 5 | F | 16 | 4 | 5:M |
| 9 | A | 20 | 4 | 5:M |
| 7 | G | 24 | 8 | 0:M |

- **Stützharmonik:** 0–16: `0:M` (C) · 16–24: `5:M` (F) · 24–32: `0:M` (C)
- **Kompatible Modelle:** H22, H24, H25, H41, H42, H43, H44, H52, H57, H58, H59, H71, H72, H73 · teilweise: H09, H10, H14, H16, H18, H19, H20, H21
- **Operatoren:** O02, O08, O07 · **Quelle:** freie Ableitung · **Sicherheit:** D – freie Ableitung

### M26 · Krönungsplateau

- **Ausdruck / Rolle:** Triumph · Hauptmelodie · XY 0.90/0.90
- **Skala:** mixolydisch (0,2,4,5,7,9,10) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** C♩ C♪ D♪ E𝅗𝅥 D♩ C𝅗𝅥.
- **Intervalle:** +0, +2, +2, -2, -2 · Ambitus 4 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 12 | C | 0 | 4 | 0:M |
| 12 | C | 4 | 2 | 0:M |
| 14 | D | 6 | 2 | 0:M |
| 16 | E | 8 | 8 | 0:M |
| 14 | D | 16 | 4 | 10:M |
| 12 | C | 20 | 12 | 10:M |

- **Stützharmonik:** 0–16: `0:M` (C) · 16–24: `10:M` (B♭) · 24–32: `0:M` (C)
- **Kompatible Modelle:** H18, H39, H42, H44, H56, H58, H59, H71 · teilweise: H06, H09, H10, H14, H16, H20, H22, H24
- **Operatoren:** O06, O08 · **Quelle:** freie Ableitung (Phase-1-Zelle M16 überarbeitet) · **Sicherheit:** D – freie Ableitung

### M27 · Heldenwende (Moll → Dur)

- **Ausdruck / Rolle:** Wende zum Licht · Hauptmelodie · XY 0.64/0.62
- **Skala:** dur-moll (0,2,3,4,5,7,8,9,10,11) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** C♩ E♭♩ G𝅗𝅥 C♩ E♩ G𝅗𝅥
- **Intervalle:** +3, +4, -7, +4, +3 · Ambitus 7 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 0 | C | 0 | 4 | 0:m |
| 3 | E♭ | 4 | 4 | 0:m |
| 7 | G | 8 | 8 | 0:m |
| 0 | C | 16 | 4 | 0:M |
| 4 | E | 20 | 4 | 0:M |
| 7 | G | 24 | 8 | 0:M |

- **Stützharmonik:** 0–16: `0:m` (Cm) · 16–32: `0:M` (C)
- **Kompatible Modelle:** H10, H43, H52, H54, H58, H69 · teilweise: H01, H02, H04, H05, H06, H08, H09, H14
- **Operatoren:** O04, O05 · **Quelle:** Q5 (Moll→Dur-Erlösung als Prinzip), freie Ableitung · **Sicherheit:** D – freie Ableitung

### M28 · Innere Stimme

- **Ausdruck / Rolle:** Wärme, Gegenbewegung · Gegenstimme · XY 0.82/0.30
- **Skala:** ionisch (0,2,4,5,7,9,11) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** E𝅗𝅥 F𝅗𝅥 G𝅗𝅥 F𝅗𝅥
- **Intervalle:** +1, +2, -2 · Ambitus 3 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 4 | E | 0 | 8 | 0:M |
| 5 | F | 8 | 8 | 5:M |
| 7 | G | 16 | 8 | 0:M/4 |
| 5 | F | 24 | 8 | 2:m7 |

- **Stützharmonik:** 0–8: `0:M` (C) · 8–16: `5:M` (F) · 16–24: `0:M/4` (C/E) · 24–32: `2:m7` (Dm7)
- **Kompatible Modelle:** H25, H41 · teilweise: H09, H10, H14, H16, H18, H20, H22, H24
- **Operatoren:** O07 · **Quelle:** Q2 (Holzbläser-Gegenstimmen), freie Ableitung · **Sicherheit:** D – freie Ableitung

### M29 · Klarinettenlinie

- **Ausdruck / Rolle:** Melancholie, Innenleben · Gegenstimme · XY 0.36/0.30
- **Skala:** äolisch (0,2,3,5,7,8,10) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** E♭♩ D♩ C𝅗𝅥 B♭𝅗𝅥 A♭♩ G♩
- **Intervalle:** -1, -2, -2, -2, -1 · Ambitus 8 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 3 | E♭ | 0 | 4 | 0:m |
| 2 | D | 4 | 4 | 0:m |
| 0 | C | 8 | 8 | 8:M |
| -2 | B♭ | 16 | 8 | 10:M |
| -4 | A♭ | 24 | 4 | 8:M |
| -5 | G | 28 | 4 | 8:M |

- **Stützharmonik:** 0–8: `0:m` (Cm) · 8–16: `8:M` (A♭) · 16–24: `10:M` (B♭) · 24–32: `8:M` (A♭)
- **Kompatible Modelle:** H50, H51, H79 · teilweise: H01, H05, H06, H10, H16, H33, H39, H46
- **Operatoren:** O07, O11 · **Quelle:** freie Ableitung · **Sicherheit:** D – freie Ableitung

### M30 · Wellenlinie

- **Ausdruck / Rolle:** Natur, Reinheit · Hauptmelodie · XY 0.86/0.18
- **Skala:** pentatonik-dur (0,2,4,7,9) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** C♪ D♪ E♪ G♪ A♩ G♪ E♪ D♩ E♪ D♪ C𝅗𝅥
- **Intervalle:** +2, +2, +3, +2, -2, -3, -2, +2, -2, -2 · Ambitus 9 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 0 | C | 0 | 2 | 0:add9 |
| 2 | D | 2 | 2 | 0:add9 |
| 4 | E | 4 | 2 | 0:add9 |
| 7 | G | 6 | 2 | 0:add9 |
| 9 | A | 8 | 4 | 9:m7 |
| 7 | G | 12 | 2 | 9:m7 |
| 4 | E | 14 | 2 | 9:m7 |
| 2 | D | 16 | 4 | 2:7sus4 |
| 4 | E | 20 | 2 | 2:7sus4 |
| 2 | D | 22 | 2 | 2:7sus4 |
| 0 | C | 24 | 8 | 0:add9 |

- **Stützharmonik:** 0–8: `0:add9` (Cadd9) · 8–16: `9:m7` (Am7) · 16–24: `2:7sus4` (D7sus4) · 24–32: `0:add9` (Cadd9)
- **Kompatible Modelle:** H23 · teilweise: H19, H22, H24, H74
- **Operatoren:** O06, O10 · **Quelle:** Q2 (Nature’s Reclamation: stufiges Auf- und Absteigen, nur Prinzip), freie Ableitung · **Sicherheit:** D – freie Ableitung

### M31 · Trauerruf

- **Ausdruck / Rolle:** Totenklage, Würde · Hauptmelodie · XY 0.30/0.30
- **Skala:** dorisch (0,2,3,5,7,9,10) · Raster 16 · Länge 32 Schritte
- **Tonfolge in C:** G𝅗𝅥 E♭♩ D♩ C𝅗𝅥 G𝅗𝅥
- **Intervalle:** -4, -1, -2, -5 · Ambitus 12 HT

| Offset | in C | Einsatz | Dauer | Stütze |
|---|---|---|---|---|
| 7 | G | 0 | 8 | 0:m |
| 3 | E♭ | 8 | 4 | 0:m |
| 2 | D | 12 | 4 | 0:m |
| 0 | C | 16 | 8 | 5:M/0 |
| -5 | G | 24 | 8 | 0:m |

- **Stützharmonik:** 0–8: `0:m` (Cm) · 8–16: `0:m` (Cm) · 16–24: `5:M/0` (F/C) · 24–32: `0:m` (Cm)
- **Kompatible Modelle:** H32, H36, H43, H49, H52, H58, H68, H75, H80 · teilweise: H01, H02, H04, H05, H06, H08, H10, H19
- **Operatoren:** O02, O06, O10 · **Quelle:** freie Ableitung · **Sicherheit:** D – freie Ableitung
