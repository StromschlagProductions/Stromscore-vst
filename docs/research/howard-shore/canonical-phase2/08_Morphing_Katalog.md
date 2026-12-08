# 08 · Morphing-Katalog

30 harmonische Morphing-Familien, 6 Intensitätsleitern, 6 Rhythmus-Morphs, berechnete Nachbarschaften aller 80 Modelle und eine Liste empfohlener regulärer Wechsel.

## Prinzip

Alle Voicings dieses Katalogs sind **berechnet und geprüft**, nicht beschrieben: Der Startklang ist das tatsächliche Voicing aus dem Quellmodell, jeder Folgezustand wird mit minimaler Stimmbewegung gesetzt, und für jeden Schritt werden gehaltene Töne, bewegte Stimmen (mit Halbtonwert), endende Stimmen und gemeinsame Tonklassen aus den echten Tonhöhen ermittelt. Jeder Endklang muss als Akkord (Tonklassen *und* Bass) im Zielmodell vorkommen.

Morphing funktioniert bei **UNRUHE 0**: keine Familie benötigt Dissonanz oder Instabilität als Brücke. Wo keine organische Verbindung besteht, wird ein **regulärer Wechsel** empfohlen – ohne erzwungene Zwischenharmonie und ohne automatische Generalpause.

### Korrekturen gegenüber Phase 1

- **MF1 (jetzt MF01):** Phase 1 nannte „pro Schritt nur 2 Stimmen“ – beim Schritt I → IV/1 bewegen sich tatsächlich drei Oberstimmen (G→F, E→F, G→A). Die Angaben werden jetzt aus den echten Tonhöhen berechnet.
- **MF3 (jetzt MF03):** Phase 1 bezeichnete `[0,10,15,19]` als „3:m“ – diese Töne (C, B♭, E♭, G) ergeben jedoch E♭-Dur über C bzw. Cm7, nicht e♭-Moll. Außerdem ist der R-Partner von a-Moll C-Dur, nicht E♭. Neu: C → c (P) → E♭ (R) → e♭ (P) mit tatsächlich G♭ im Zielklang.
- MF14 aus Phase 1 („kein Morph: harter Schnitt oder Generalpause“) entfällt; reguläre Wechsel erfolgen an der Takt- oder Periodengrenze ohne automatische Pause.

## Übersicht der Familien

| ID | Name | Typ | von | nach | Zustände (in C) | Takte | Plausibilität |
|---|---|---|---|---|---|---|---|
| MF01 | Heimat → Nostalgie | Moll-Dur / Moll-Plagal | H22 Herdfeuer-Bordun | H24 Erinnerungsdämmerung | C → F/C → Fm/C → C | 6 | sehr hoch |
| MF02 | Nostalgie → Elbenwehmut | Neo-Riemann L, P | H24 Erinnerungsdämmerung | H16 Ferne Mediante | C → Em → E | 4 | hoch |
| MF03 | Wunder → Fremdheit (korrigiert) | Neo-Riemann P, R, P | H16 Ferne Mediante | H08 Kleinterz-Rotation | C → Cm → E♭ → E♭m | 8 | hoch |
| MF04 | Mystik → Bedrohung | Neo-Riemann L, P (Tarnhelm-Klasse) | H08 Kleinterz-Rotation | H04 Tarnhelm-Dämmer | Cm → A♭ → A♭m | 6 | hoch |
| MF05 | Bedrohung → Aktion | Neo-Riemann R, P + Rhythmusaufbau | H27 Halbton-Sog | H60 Hammer-Wechsel | Cm → E♭ → E♭m | 4 | hoch |
| MF06 | Landschaft → Monument | modal → Dur, Oberstimme steigt | H36 Dorischer Horizont | H71 Äolische Krönung | Cm → F → A♭ → B♭ → C | 8 | sehr hoch |
| MF07 | Melancholie → Hoffnung | Vorhalt, Moll-v → Dur-V | H32 Edle Trauer | H54 Dur-Erlösung | Cm → Gsus4 → G → C | 4 | hoch |
| MF08 | Mobilisierung ↔ Maschine | Kleinterz-Rückung + Metrumwechsel als Überlagerung | H50 Äolischer Schub | H60 Hammer-Wechsel | Cm → E♭m | 4 | mittel |
| MF09 | Würde → Abgrund | Parallelität, Quinte → Tritonus | H35 Grenzwacht-Quintsäulen | H45 Abgrund-Abstieg | B♭5 → A♭5 → G5 → F♯–C (Tritonus) | 3 | hoch |
| MF10 | Niedergang → Verzweiflung | Cluster kollabiert in Mollklang | H64 Pedal-Pyramide | H65 Untergang | Cluster{D♭ E♭ F G A♭ B♭}/C → Cm → Bm/C | 2 | hoch |
| MF11 | Hymne ↔ Wandern | P, R | H41 Hymnische Wärme | H42 Ländliches Kreisen | G → Gm → B♭ | 2 | sehr hoch |
| MF12 | Alte Fremde → Übermacht | additive Sekunden | H09 Hijaz-Bordun | H62 Sekundmacht | C → D♭/C → Cluster{C D♭ E G} → Cluster{C D♭ E♭ G} | 4 | hoch |
| MF13 | Elbenlicht → Zwielicht | hexatonische Brücke | H16 Ferne Mediante | H10 Hexatonischer Zyklus | C → Em → E | 4 | hoch |
| MF14 | Terzlos → Dur | offen → ausformuliert | H13 Terzlose Schwebe | H22 Herdfeuer-Bordun | Csus2 → Cadd9 → C | 4 | sehr hoch |
| MF15 | Terzlos → Moll | offen → ausformuliert | H03 Leere Ebene | H01 Versunkene Halle | C5 → Csus4 → Cm | 6 | hoch |
| MF16 | Quarten → Dreiklang | quartal → tertial | H11 Quartenturm | H20 Lydische Lichtung | C7sus4 → Csus4 → C | 6 | hoch |
| MF17 | Moll → Dur mit None-Polster | P mit Farbton | H37 Sehnsuchtsweite | H23 Pentatonische Weide | Cm(add9) → Cadd9 | 4 | sehr hoch |
| MF18 | Modale Verdunkelung (dorisch → äolisch → phrygisch) | modale Umfärbung | H36 Dorischer Horizont | H02 Aschenatem | Cm → F/C → Fm/C → D♭/C | 8 | hoch |
| MF19 | Modale Aufhellung (ionisch → mixolydisch → lydisch) | modale Umfärbung | H42 Ländliches Kreisen | H20 Lydische Lichtung | C → B♭/C → C → D/C | 4 | hoch |
| MF20 | Pedal mit wandernder Oberstruktur | Pedaltransformation | H22 Herdfeuer-Bordun | H21 Mondlicht-Pedal | C → Em/C → Am/C → F/C | 8 | sehr hoch |
| MF21 | Chromatische Innenstimme → dorische Öffnung | chromatische Innenstimme | H29 Chromatische Innenstimme | H36 Dorischer Horizont | Cm → Cm(maj7) → Cm7 → Cm6 → F | 5 | hoch |
| MF22 | Lyrisch → heroisch | Texturwechsel bei gemeinsamer Harmonik | H41 Hymnische Wärme | H44 Aufbruchsfanfare | Gsus4 → G → C → B♭ | 3 | hoch |
| MF23 | Verdunkelung durch Terzentzug | Dur → terzlos → Moll | H24 Erinnerungsdämmerung | H06 Verlassene Kapelle | C → C5 → Cm | 4 | hoch |
| MF24 | Hexatonischer Pol-Umweg (Dunkel → Licht) | Neo-Riemann L, P, L | H08 Kleinterz-Rotation | H16 Ferne Mediante | Cm → A♭ → A♭m → E | 8 | hoch |
| MF25 | Sekundreibung wächst | Farbton → Sekundklang | H01 Versunkene Halle | H30 Ringgeister-Sekunden | Cm → Cm(add9) → Fm(add9) | 4 | hoch |
| MF26 | Krieg → Triumph (Endungstausch) | gleicher Anlauf, andere Endung | H50 Äolischer Schub | H71 Äolische Krönung | A♭ → B♭ → C | 4 | sehr hoch |
| MF27 | Weite → Angriff | Intensivierung innerhalb dorischer Farbe | H80 Weite der Reiter | H58 Reiter im Morgenlicht | F → Cm → B♭ → F → C | 3 | hoch |
| MF28 | Natur → monumentale Erhabenheit | Farbton weg, L, P | H23 Pentatonische Weide | H72 Lichtdurchbruch | Cadd9 → C → Em → E | 4 | hoch |
| MF29 | Bedrängnis → Klage | Auflösung verminderter Spannung | H31 Verminderte Schlinge | H34 Neapolitanische Klage | B°7 → Cm → Fm → D♭/F | 4 | hoch |
| MF30 | Fremdheit → Würde (Hijaz → dorisch) | modale Umfärbung | H47 Wüstenzug | H32 Edle Trauer | C → Fm → Cm → F | 4 | mittel |

### MF01 · Heimat → Nostalgie

- **Ausgangsmaterial:** H22 Herdfeuer-Bordun (L05, X 0.90 / Y 0.05)
- **Zielmaterial:** H24 Erinnerungsdämmerung (L05, X 0.76 / Y 0.07)
- **Typ:** Moll-Dur / Moll-Plagal · Pedal C

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:M` | C | 8 | 36 (C) ‖ 55 60 64 67  [G C E G] |
| `5:M/0` | F/C | 4 | 36 (C) ‖ 53 60 65 69  [F C F A] |
| `5:m/0` | Fm/C | 4 | 36 (C) ‖ 53 60 65 68  [F C F A♭] |
| `0:M` | C | 8 | 36 (C) ‖ 55 60 64 67  [G C E G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | C → F/C | C | G→F (-2), E→F (+1), G→A (+2) | – | 5 | C |
| 2 | F/C → Fm/C | F, C, F | A→A♭ (-1) | – | 1 | C, F |
| 3 | Fm/C → C | C | F→G (+2), F→E (-1), A♭→G (-1) | – | 4 | C |

- **Gemeinsame Eigenschaften / Veränderung:** Nur die Terz der IV sinkt um einen Halbton; Bass und Grundton liegen durchgehend.
- **Rhythmische Entwicklung:** R07 Herzschlag dünnt aus → R01 Atemfläche; Quinte im Bordun tritt zurück
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### MF02 · Nostalgie → Elbenwehmut

- **Ausgangsmaterial:** H24 Erinnerungsdämmerung (L05, X 0.76 / Y 0.07)
- **Zielmaterial:** H16 Ferne Mediante (L04, X 0.66 / Y 0.14)
- **Typ:** Neo-Riemann L, P

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:M` | C | 8 | 36 (C) ‖ 52 55 60 67  [E G C G] |
| `4:m` | Em | 4 | 40 (E) ‖ 52 55 59 67  [E G B G] |
| `4:M` | E | 4 | 40 (E) ‖ 52 56 59 68  [E A♭ B A♭] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | C → Em | E, G, G | C→B (-1) | – | 1 | E, G |
| 2 | Em → E | E, B | G→A♭ (+1), G→A♭ (+1) | – | 2 | E, B |

- **Gemeinsame Eigenschaften / Veränderung:** L-Schritt (C→B) macht aus C-Dur e-Moll, P-Schritt (G→G♯) hellt zu E-Dur auf: Mediante ohne Sprung.
- **Rhythmische Entwicklung:** R01 Atemfläche → R14 Langsame Wellenarpeggien (halbe Dichte)
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### MF03 · Wunder → Fremdheit (korrigiert)

- **Ausgangsmaterial:** H16 Ferne Mediante (L04, X 0.66 / Y 0.14)
- **Zielmaterial:** H08 Kleinterz-Rotation (L02, X 0.32 / Y 0.12)
- **Typ:** Neo-Riemann P, R, P

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:M` | C | 8 | 36 (C) ‖ 55 60 64 67  [G C E G] |
| `0:m` | Cm | 8 | 36 (C) ‖ 55 60 63 67  [G C E♭ G] |
| `3:M` | E♭ | 8 | 39 (E♭) ‖ 55 58 63 67  [G B♭ E♭ G] |
| `3:m` | E♭m | 8 | 39 (E♭) ‖ 54 58 63 66  [F♯ B♭ E♭ F♯] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | C → Cm | G, C, G | E→E♭ (-1) | – | 1 | C, G |
| 2 | Cm → E♭ | G, E♭, G | C→B♭ (-2) | – | 2 | E♭, G |
| 3 | E♭ → E♭m | B♭, E♭ | G→F♯ (-1), G→F♯ (-1) | – | 2 | E♭, B♭ |

- **Gemeinsame Eigenschaften / Veränderung:** Korrektur zu Phase 1: Zielklang E♭-Moll wirklich als E♭–G♭–B♭; jeder Schritt bewegt genau eine Tonklasse.
- **Rhythmische Entwicklung:** R14 Langsame Wellenarpeggien → R01 Atemfläche, Arpeggio zieht sich zurück
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### MF04 · Mystik → Bedrohung

- **Ausgangsmaterial:** H08 Kleinterz-Rotation (L02, X 0.32 / Y 0.12)
- **Zielmaterial:** H04 Tarnhelm-Dämmer (L01, X 0.14 / Y 0.13)
- **Typ:** Neo-Riemann L, P (Tarnhelm-Klasse)

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:m` | Cm | 8 | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| `8:M` | A♭ | 8 | 32 (A♭) ‖ 51 56 60 68  [E♭ A♭ C A♭] |
| `8:m` | A♭m | 8 | 32 (A♭) ‖ 51 56 59 68  [E♭ A♭ B A♭] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | Cm → A♭ | E♭, C | G→A♭ (+1), G→A♭ (+1) | – | 2 | C, E♭ |
| 2 | A♭ → A♭m | E♭, A♭, A♭ | C→B (-1) | – | 1 | E♭, A♭ |

- **Gemeinsame Eigenschaften / Veränderung:** c-Moll → A♭-Dur (G→A♭) → a♭-Moll (C→C♭/B): Großterz-Moll-Paar über zwei Einzelschritte.
- **Rhythmische Entwicklung:** R01 Atemfläche + R18 Ferne Störung kommt hinzu
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### MF05 · Bedrohung → Aktion

- **Ausgangsmaterial:** H27 Halbton-Sog (L06, X 0.14 / Y 0.24)
- **Zielmaterial:** H60 Hammer-Wechsel (L13, X 0.06 / Y 0.78)
- **Typ:** Neo-Riemann R, P + Rhythmusaufbau

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:m` | Cm | 8 | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| `3:M` | E♭ | 4 | 39 (E♭) ‖ 46 55 58 63  [B♭ G B♭ E♭] |
| `3:m` | E♭m | 4 | 39 (E♭) ‖ 46 54 58 63  [B♭ F♯ B♭ E♭] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | Cm → E♭ | G, E♭ | C→B♭ (-2), C→B♭ (-2) | – | 4 | E♭, G |
| 2 | E♭ → E♭m | B♭, B♭, E♭ | G→F♯ (-1) | – | 1 | E♭, B♭ |

- **Gemeinsame Eigenschaften / Veränderung:** Das Pedal löst sich; harmonisch nur zwei Einzelschritte, die eigentliche Verwandlung leistet der Rhythmus (additive Schichten).
- **Rhythmische Entwicklung:** R18 Ferne Störung → R22 Lauernde Lücke → R29 Schmiede 3+2 (5er-Zyklus)
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### MF06 · Landschaft → Monument

- **Ausgangsmaterial:** H36 Dorischer Horizont (L07, X 0.48 / Y 0.26)
- **Zielmaterial:** H71 Äolische Krönung (L16, X 0.90 / Y 0.90)
- **Typ:** modal → Dur, Oberstimme steigt

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:m` | Cm | 8 | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| `5:M` | F | 8 | 41 (F) ‖ 53 57 60 65  [F A C F] |
| `8:M` | A♭ | 4 | 32 (A♭) ‖ 51 56 60 63  [E♭ A♭ C E♭] |
| `10:M` | B♭ | 4 | 34 (B♭) ‖ 53 58 62 65  [F B♭ D F] |
| `0:M` | C | 8 | 36 (C) ‖ 55 60 64 67  [G C E G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | Cm → F | C | E♭→F (+2), G→A (+2), G→F (-2) | – | 6 | C |
| 2 | F → A♭ | C | F→E♭ (-2), A→A♭ (-1), F→E♭ (-2) | – | 5 | C |
| 3 | A♭ → B♭ | – | E♭→F (+2), A♭→B♭ (+2), C→D (+2), E♭→F (+2) | – | 8 | – |
| 4 | B♭ → C | – | F→G (+2), B♭→C (+2), D→E (+2), F→G (+2) | – | 8 | – |

- **Gemeinsame Eigenschaften / Veränderung:** Dorisches Pendel öffnet sich in die äolische Kadenz mit Dur-Schluss; der Grundton C bleibt in einer Stimme bis zum ♭VI.
- **Rhythmische Entwicklung:** R25 Reiterpuls → R27 Marsch → R28 Kriegsverdichtung
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### MF07 · Melancholie → Hoffnung

- **Ausgangsmaterial:** H32 Edle Trauer (L07, X 0.37 / Y 0.30)
- **Zielmaterial:** H54 Dur-Erlösung (L12, X 0.66 / Y 0.62)
- **Typ:** Vorhalt, Moll-v → Dur-V

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:m` | Cm | 4 | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| `7:sus4` | Gsus4 | 2 | 31 (G) ‖ 50 55 60 67  [D G C G] |
| `7:M` | G | 2 | 31 (G) ‖ 50 55 59 67  [D G B G] |
| `0:M` | C | 8 | 36 (C) ‖ 52 55 60 67  [E G C G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | Cm → Gsus4 | G, C, G | E♭→D (-1) | – | 1 | C, G |
| 2 | Gsus4 → G | D, G, G | C→B (-1) | – | 1 | D, G |
| 3 | G → C | G, G | D→E (+2), B→C (+1) | – | 3 | G |

- **Gemeinsame Eigenschaften / Veränderung:** Der Quartvorhalt entscheidet sich zur Dur-Terz (Leitton) statt zur Moll-Terz; die Tonika wird als Dur erreicht.
- **Rhythmische Entwicklung:** R19 Prozession → R11 Hymnenpuls
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### MF08 · Mobilisierung ↔ Maschine

- **Ausgangsmaterial:** H50 Äolischer Schub (L11, X 0.46 / Y 0.62)
- **Zielmaterial:** H60 Hammer-Wechsel (L13, X 0.06 / Y 0.78)
- **Typ:** Kleinterz-Rückung + Metrumwechsel als Überlagerung

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:m` | Cm | 8 | 36 (C) ‖ 55 60 63 67  [G C E♭ G] |
| `3:m` | E♭m | 8 | 39 (E♭) ‖ 54 58 63 70  [F♯ B♭ E♭ B♭] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | Cm → E♭m | E♭ | G→F♯ (-1), C→B♭ (-2), G→B♭ (+3) | – | 6 | E♭ |

- **Gemeinsame Eigenschaften / Veränderung:** Zwei Stimmen bewegen sich (C→B♭, G→G♭); der 5er-Zyklus wird überlagert, nicht in den 4/4-Takt gepresst.
- **Rhythmische Entwicklung:** R27 Marsch → R27 Marsch + R29 Schmiede 3+2 (5er-Zyklus) (leise) → R29 Schmiede 3+2 (5er-Zyklus)
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** mittel · **Stufe:** A – Grundmaterial

### MF09 · Würde → Abgrund

- **Ausgangsmaterial:** H35 Grenzwacht-Quintsäulen (L07, X 0.34 / Y 0.47)
- **Zielmaterial:** H45 Abgrund-Abstieg (L10, X 0.18 / Y 0.56)
- **Typ:** Parallelität, Quinte → Tritonus

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `10:5` | B♭5 | 4 | 34 (B♭) ‖ 46 53 58 65  [B♭ F B♭ F] |
| `8:5` | A♭5 | 4 | 32 (A♭) ‖ 44 51 56 63  [A♭ E♭ A♭ E♭] |
| `7:5` | G5 | 2 | 31 (G) ‖ 43 50 55 62  [G D G D] |
| `6:tt` | F♯–C (Tritonus) | 2 | 30 (F♯) ‖ 42 48 54 60  [F♯ C F♯ C] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | B♭5 → A♭5 | – | B♭→A♭ (-2), F→E♭ (-2), B♭→A♭ (-2), F→E♭ (-2) | – | 8 | – |
| 2 | A♭5 → G5 | – | A♭→G (-1), E♭→D (-1), A♭→G (-1), E♭→D (-1) | – | 4 | – |
| 3 | G5 → F♯–C (Tritonus) | – | G→F♯ (-1), D→C (-2), G→F♯ (-1), D→C (-2) | – | 6 | – |

- **Gemeinsame Eigenschaften / Veränderung:** Parallele Quinten fallen stufig; der letzte Schritt verkleinert die Quinte zum Tritonus.
- **Rhythmische Entwicklung:** R20 Archaischer Puls 3+3+2 bleibt, R18 Ferne Störung kommt hinzu
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### MF10 · Niedergang → Verzweiflung

- **Ausgangsmaterial:** H64 Pedal-Pyramide (L14, X 0.26 / Y 0.70)
- **Zielmaterial:** H65 Untergang (L14, X 0.12 / Y 0.96)
- **Typ:** Cluster kollabiert in Mollklang · Pedal C

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `CL[1,3,5,7,8,10]/0` | Cluster{D♭ E♭ F G A♭ B♭}/C | 4 | 36 (C) ‖ 49 51 53 55 56 58  [D♭ E♭ F G A♭ B♭] |
| `0:m` | Cm | 2 | 36 (C) ‖ 48 51 55 60  [C E♭ G C] |
| `11:m/0` | Bm/C | 2 | 36 (C) ‖ 47 50 54 59  [B D F♯ B] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | Cluster{D♭ E♭ F G A♭ B♭}/C → Cm | E♭, G | D♭→C (-1), B♭→C (+2) | F, A♭ | 3 | E♭, G |
| 2 | Cm → Bm/C | – | C→B (-1), E♭→D (-1), G→F♯ (-1), C→B (-1) | – | 4 | – |

- **Gemeinsame Eigenschaften / Veränderung:** Sechs gehaltene Clustertöne ziehen sich auf c-Moll zusammen; zwei Stimmen enden dabei (Schichtabbau), danach chromatischer Fall.
- **Rhythmische Entwicklung:** R18 Ferne Störung → R28 Kriegsverdichtung
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** B – Erweiterung

### MF11 · Hymne ↔ Wandern

- **Ausgangsmaterial:** H41 Hymnische Wärme (L09, X 0.82 / Y 0.30)
- **Zielmaterial:** H42 Ländliches Kreisen (L09, X 0.80 / Y 0.41)
- **Typ:** P, R

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `7:M` | G | 4 | 31 (G) ‖ 50 55 59 67  [D G B G] |
| `7:m` | Gm | 2 | 31 (G) ‖ 50 55 58 67  [D G B♭ G] |
| `10:M` | B♭ | 2 | 34 (B♭) ‖ 50 53 58 65  [D F B♭ F] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | G → Gm | D, G, G | B→B♭ (-1) | – | 1 | D, G |
| 2 | Gm → B♭ | D, B♭ | G→F (-2), G→F (-2) | – | 4 | D, B♭ |

- **Gemeinsame Eigenschaften / Veränderung:** Dur-V trübt sich zu Moll-v und kippt per R-Schritt zur ♭VII: vom Choral zum Volkston.
- **Rhythmische Entwicklung:** R11 Hymnenpuls → R08 Dorfschritt
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### MF12 · Alte Fremde → Übermacht

- **Ausgangsmaterial:** H09 Hijaz-Bordun (L02, X 0.36 / Y 0.05)
- **Zielmaterial:** H62 Sekundmacht (L13, X 0.04 / Y 0.92)
- **Typ:** additive Sekunden · Pedal C

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:M` | C | 4 | 36 (C) ‖ 52 55 60 67  [E G C G] |
| `1:M/0` | D♭/C | 4 | 36 (C) ‖ 53 56 61 68  [F A♭ D♭ A♭] |
| `CL[0,1,4,7]` | Cluster{C D♭ E G} | 4 | 36 (C) ‖ 52 60 61 67  [E C D♭ G] |
| `CL[0,1,3,7]` | Cluster{C D♭ E♭ G} | 4 | 36 (C) ‖ 51 60 61 67  [E♭ C D♭ G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | C → D♭/C | – | E→F (+1), G→A♭ (+1), C→D♭ (+1), G→A♭ (+1) | – | 4 | – |
| 2 | D♭/C → Cluster{C D♭ E G} | D♭ | F→E (-1), A♭→C (+4), A♭→G (-1) | – | 6 | D♭ |
| 3 | Cluster{C D♭ E G} → Cluster{C D♭ E♭ G} | C, D♭, G | E→E♭ (-1) | – | 1 | C, D♭, G |

- **Gemeinsame Eigenschaften / Veränderung:** ♭2 der Hijaz-Skala bleibt liegen und wird zum Clusterbestandteil; zuletzt sinkt die Dur-Terz.
- **Rhythmische Entwicklung:** R16 Harfen-Tupfer → R32 Hemiolen-Trommel (3er-Zyklus) → R28 Kriegsverdichtung
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** B – Erweiterung

### MF13 · Elbenlicht → Zwielicht

- **Ausgangsmaterial:** H16 Ferne Mediante (L04, X 0.66 / Y 0.14)
- **Zielmaterial:** H10 Hexatonischer Zyklus (L02, X 0.42 / Y 0.18)
- **Typ:** hexatonische Brücke

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:M` | C | 8 | 36 (C) ‖ 55 60 64 67  [G C E G] |
| `4:m` | Em | 4 | 40 (E) ‖ 55 59 64 67  [G B E G] |
| `4:M` | E | 4 | 40 (E) ‖ 56 59 64 68  [A♭ B E A♭] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | C → Em | G, E, G | C→B (-1) | – | 1 | E, G |
| 2 | Em → E | B, E | G→A♭ (+1), G→A♭ (+1) | – | 2 | E, B |

- **Gemeinsame Eigenschaften / Veränderung:** Tritt in den hexatonischen Kreis ein, ohne einen Ton zu springen.
- **Rhythmische Entwicklung:** R14 Langsame Wellenarpeggien bleibt
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### MF14 · Terzlos → Dur

- **Ausgangsmaterial:** H13 Terzlose Schwebe (L03, X 0.48 / Y 0.04)
- **Zielmaterial:** H22 Herdfeuer-Bordun (L05, X 0.90 / Y 0.05)
- **Typ:** offen → ausformuliert · Pedal C

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:sus2` | Csus2 | 4 | 36 (C) ‖ 48 60 62 67  [C C D G] |
| `0:add9` | Cadd9 | 4 | 36 (C) ‖ 50 60 64 67  [D C E G] |
| `0:M` | C | 8 | 36 (C) ‖ 48 60 64 67  [C C E G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | Csus2 → Cadd9 | C, G | C→D (+2), D→E (+2) | – | 4 | C, D, G |
| 2 | Cadd9 → C | C, E, G | D→C (-2) | – | 2 | C, E, G |

- **Gemeinsame Eigenschaften / Veränderung:** Die Terz tritt neben die None, dann löst die None in die Terz.
- **Rhythmische Entwicklung:** R01 Atemfläche → R06 Musette-Bordun
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### MF15 · Terzlos → Moll

- **Ausgangsmaterial:** H03 Leere Ebene (L01, X 0.16 / Y 0.02)
- **Zielmaterial:** H01 Versunkene Halle (L01, X 0.08 / Y 0.04)
- **Typ:** offen → ausformuliert · Pedal C

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:5` | C5 | 8 | 36 (C) ‖ 48 55 60 67  [C G C G] |
| `0:sus4` | Csus4 | 8 | 36 (C) ‖ 48 53 60 67  [C F C G] |
| `0:m` | Cm | 8 | 36 (C) ‖ 48 51 60 67  [C E♭ C G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | C5 → Csus4 | C, C, G | G→F (-2) | – | 2 | C, G |
| 2 | Csus4 → Cm | C, C, G | F→E♭ (-2) | – | 2 | C, G |

- **Gemeinsame Eigenschaften / Veränderung:** Quartvorhalt sinkt zur kleinen Terz: dunkle Färbung ohne Sprung.
- **Rhythmische Entwicklung:** R01 Atemfläche bleibt
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### MF16 · Quarten → Dreiklang

- **Ausgangsmaterial:** H11 Quartenturm (L02, X 0.40 / Y 0.07)
- **Zielmaterial:** H20 Lydische Lichtung (L04, X 0.70 / Y 0.05)
- **Typ:** quartal → tertial · Pedal C

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:7sus4` | C7sus4 | 8 | 36 (C) ‖ 55 60 65 70  [G C F B♭] |
| `0:sus4` | Csus4 | 8 | 36 (C) ‖ 55 60 65 72  [G C F C] |
| `0:M` | C | 8 | 36 (C) ‖ 55 60 64 72  [G C E C] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | C7sus4 → Csus4 | G, C, F | B♭→C (+2) | – | 2 | C, F, G |
| 2 | Csus4 → C | G, C, C | F→E (-1) | – | 1 | C, G |

- **Gemeinsame Eigenschaften / Veränderung:** Septime fällt weg, dann löst der Quartvorhalt zur großen Terz: Stein wird Licht.
- **Rhythmische Entwicklung:** R13 Glockenschläge → R16 Harfen-Tupfer
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### MF17 · Moll → Dur mit None-Polster

- **Ausgangsmaterial:** H37 Sehnsuchtsweite (L08, X 0.55 / Y 0.24)
- **Zielmaterial:** H23 Pentatonische Weide (L05, X 0.84 / Y 0.12)
- **Typ:** P mit Farbton

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:madd9` | Cm(add9) | 8 | 36 (C) ‖ 51 55 60 62  [E♭ G C D] |
| `0:add9` | Cadd9 | 8 | 36 (C) ‖ 52 55 60 62  [E G C D] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | Cm(add9) → Cadd9 | G, C, D | E♭→E (+1) | – | 1 | C, D, G |

- **Gemeinsame Eigenschaften / Veränderung:** Nur die Terz bewegt sich; None und Quinte bleiben als Polster.
- **Rhythmische Entwicklung:** R14 Langsame Wellenarpeggien bleibt
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### MF18 · Modale Verdunkelung (dorisch → äolisch → phrygisch)

- **Ausgangsmaterial:** H36 Dorischer Horizont (L07, X 0.48 / Y 0.26)
- **Zielmaterial:** H02 Aschenatem (L01, X 0.04 / Y 0.08)
- **Typ:** modale Umfärbung · Pedal C

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:m` | Cm | 8 | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| `5:M/0` | F/C | 8 | 36 (C) ‖ 53 57 60 65  [F A C F] |
| `5:m/0` | Fm/C | 8 | 36 (C) ‖ 53 56 60 65  [F A♭ C F] |
| `1:M/0` | D♭/C | 8 | 36 (C) ‖ 53 56 61 65  [F A♭ D♭ F] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | Cm → F/C | C | E♭→F (+2), G→A (+2), G→F (-2) | – | 6 | C |
| 2 | F/C → Fm/C | F, C, F | A→A♭ (-1) | – | 1 | C, F |
| 3 | Fm/C → D♭/C | F, A♭, F | C→D♭ (+1) | – | 1 | F, A♭ |

- **Gemeinsame Eigenschaften / Veränderung:** Pro Schritt ändert sich genau eine Skalenstufe: A → A♭ (dorisch → äolisch), D → D♭ (äolisch → phrygisch).
- **Rhythmische Entwicklung:** R15 Triolische Welle → R01 Atemfläche
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### MF19 · Modale Aufhellung (ionisch → mixolydisch → lydisch)

- **Ausgangsmaterial:** H42 Ländliches Kreisen (L09, X 0.80 / Y 0.41)
- **Zielmaterial:** H20 Lydische Lichtung (L04, X 0.70 / Y 0.05)
- **Typ:** modale Umfärbung · Pedal C

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:M` | C | 4 | 36 (C) ‖ 52 55 60 67  [E G C G] |
| `10:M/0` | B♭/C | 4 | 36 (C) ‖ 50 53 58 65  [D F B♭ F] |
| `0:M` | C | 4 | 36 (C) ‖ 48 52 60 67  [C E C G] |
| `2:M/0` | D/C | 4 | 36 (C) ‖ 50 54 62 69  [D F♯ D A] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | C → B♭/C | – | E→D (-2), G→F (-2), C→B♭ (-2), G→F (-2) | – | 8 | – |
| 2 | B♭/C → C | – | D→C (-2), F→E (-1), B♭→C (+2), F→G (+2) | – | 7 | – |
| 3 | C → D/C | – | C→D (+2), E→F♯ (+2), C→D (+2), G→A (+2) | – | 8 | – |

- **Gemeinsame Eigenschaften / Veränderung:** Über liegendem Grundton erst ♭7, dann ♯4 als Farbstufe.
- **Rhythmische Entwicklung:** R08 Dorfschritt → R01 Atemfläche
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### MF20 · Pedal mit wandernder Oberstruktur

- **Ausgangsmaterial:** H22 Herdfeuer-Bordun (L05, X 0.90 / Y 0.05)
- **Zielmaterial:** H21 Mondlicht-Pedal (L04, X 0.58 / Y 0.03)
- **Typ:** Pedaltransformation · Pedal C

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:M` | C | 8 | 36 (C) ‖ 55 60 64 67  [G C E G] |
| `4:m/0` | Em/C | 8 | 36 (C) ‖ 55 59 64 67  [G B E G] |
| `9:m/0` | Am/C | 8 | 36 (C) ‖ 57 60 64 69  [A C E A] |
| `5:M/0` | F/C | 8 | 36 (C) ‖ 57 60 65 69  [A C F A] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | C → Em/C | G, E, G | C→B (-1) | – | 1 | E, G |
| 2 | Em/C → Am/C | E | G→A (+2), B→C (+1), G→A (+2) | – | 5 | E |
| 3 | Am/C → F/C | A, C, A | E→F (+1) | – | 1 | C, A |

- **Gemeinsame Eigenschaften / Veränderung:** Grundton liegt; die Oberstruktur wandert stufenweise mit 1–2 Tönen pro Schritt.
- **Rhythmische Entwicklung:** R06 Musette-Bordun → R01 Atemfläche
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### MF21 · Chromatische Innenstimme → dorische Öffnung

- **Ausgangsmaterial:** H29 Chromatische Innenstimme (L06, X 0.26 / Y 0.30)
- **Zielmaterial:** H36 Dorischer Horizont (L07, X 0.48 / Y 0.26)
- **Typ:** chromatische Innenstimme

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:m` | Cm | 4 | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| `0:mMaj7` | Cm(maj7) | 4 | 36 (C) ‖ 51 55 60 71  [E♭ G C B] |
| `0:m7` | Cm7 | 4 | 36 (C) ‖ 51 55 60 70  [E♭ G C B♭] |
| `0:m6` | Cm6 | 4 | 36 (C) ‖ 51 55 60 69  [E♭ G C A] |
| `5:M` | F | 4 | 41 (F) ‖ 48 53 60 69  [C F C A] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | Cm → Cm(maj7) | E♭, G, C | G→B (+4) | – | 4 | C, E♭, G |
| 2 | Cm(maj7) → Cm7 | E♭, G, C | B→B♭ (-1) | – | 1 | C, E♭, G |
| 3 | Cm7 → Cm6 | E♭, G, C | B♭→A (-1) | – | 1 | C, E♭, G |
| 4 | Cm6 → F | C, A | E♭→C (-3), G→F (-2) | – | 5 | C, A |

- **Gemeinsame Eigenschaften / Veränderung:** Die sinkende Linie C–B–B♭–A endet als Terz der Dur-IV.
- **Rhythmische Entwicklung:** R10 Lyrische Begleitung → R15 Triolische Welle
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### MF22 · Lyrisch → heroisch

- **Ausgangsmaterial:** H41 Hymnische Wärme (L09, X 0.82 / Y 0.30)
- **Zielmaterial:** H44 Aufbruchsfanfare (L09, X 0.84 / Y 0.54)
- **Typ:** Texturwechsel bei gemeinsamer Harmonik

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `7:sus4` | Gsus4 | 2 | 31 (G) ‖ 50 55 60 67  [D G C G] |
| `7:M` | G | 2 | 31 (G) ‖ 50 55 59 67  [D G B G] |
| `0:M` | C | 4 | 36 (C) ‖ 52 55 60 67  [E G C G] |
| `10:M` | B♭ | 4 | 34 (B♭) ‖ 50 53 58 65  [D F B♭ F] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | Gsus4 → G | D, G, G | C→B (-1) | – | 1 | D, G |
| 2 | G → C | G, G | D→E (+2), B→C (+1) | – | 3 | G |
| 3 | C → B♭ | – | E→D (-2), G→F (-2), C→B♭ (-2), G→F (-2) | – | 8 | – |

- **Gemeinsame Eigenschaften / Veränderung:** Harmonisch fast identisch; der Charakter wechselt über Rhythmus und Register.
- **Rhythmische Entwicklung:** R11 Hymnenpuls → R26 Heldengeste
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### MF23 · Verdunkelung durch Terzentzug

- **Ausgangsmaterial:** H24 Erinnerungsdämmerung (L05, X 0.76 / Y 0.07)
- **Zielmaterial:** H06 Verlassene Kapelle (L01, X 0.27 / Y 0.05)
- **Typ:** Dur → terzlos → Moll

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:M` | C | 4 | 36 (C) ‖ 52 55 60 67  [E G C G] |
| `0:5` | C5 | 4 | 36 (C) ‖ 48 55 60 67  [C G C G] |
| `0:m` | Cm | 8 | 36 (C) ‖ 48 55 63 67  [C G E♭ G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | C → C5 | G, C, G | E→C (-4) | – | 4 | C, G |
| 2 | C5 → Cm | C, G, G | C→E♭ (+3) | – | 3 | C, G |

- **Gemeinsame Eigenschaften / Veränderung:** Die Dur-Terz verschwindet, der neutrale Quintklang erlaubt die Moll-Terz ohne hörbaren Halbtonschritt.
- **Rhythmische Entwicklung:** R01 Atemfläche bleibt
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### MF24 · Hexatonischer Pol-Umweg (Dunkel → Licht)

- **Ausgangsmaterial:** H08 Kleinterz-Rotation (L02, X 0.32 / Y 0.12)
- **Zielmaterial:** H16 Ferne Mediante (L04, X 0.66 / Y 0.14)
- **Typ:** Neo-Riemann L, P, L

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:m` | Cm | 8 | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| `8:M` | A♭ | 8 | 32 (A♭) ‖ 51 56 60 68  [E♭ A♭ C A♭] |
| `8:m` | A♭m | 8 | 32 (A♭) ‖ 51 56 59 68  [E♭ A♭ B A♭] |
| `4:M` | E | 8 | 40 (E) ‖ 52 56 59 68  [E A♭ B A♭] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | Cm → A♭ | E♭, C | G→A♭ (+1), G→A♭ (+1) | – | 2 | C, E♭ |
| 2 | A♭ → A♭m | E♭, A♭, A♭ | C→B (-1) | – | 1 | E♭, A♭ |
| 3 | A♭m → E | A♭, B, A♭ | E♭→E (+1) | – | 1 | A♭, B |

- **Gemeinsame Eigenschaften / Veränderung:** c-Moll erreicht seinen hexatonischen Pol E-Dur in drei Einzelschritten.
- **Rhythmische Entwicklung:** R01 Atemfläche → R14 Langsame Wellenarpeggien
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### MF25 · Sekundreibung wächst

- **Ausgangsmaterial:** H01 Versunkene Halle (L01, X 0.08 / Y 0.04)
- **Zielmaterial:** H30 Ringgeister-Sekunden (L06, X 0.08 / Y 0.40)
- **Typ:** Farbton → Sekundklang

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:m` | Cm | 4 | 36 (C) ‖ 48 55 63 67  [C G E♭ G] |
| `0:madd9` | Cm(add9) | 4 | 36 (C) ‖ 48 51 62 67  [C E♭ D G] |
| `5:madd9` | Fm(add9) | 8 | 41 (F) ‖ 44 53 60 67  [A♭ F C G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | Cm → Cm(add9) | C, G | G→E♭ (-4), E♭→D (-1) | – | 5 | C, E♭, G |
| 2 | Cm(add9) → Fm(add9) | G | C→A♭ (-4), E♭→F (+2), D→C (-2) | – | 8 | C, G |

- **Gemeinsame Eigenschaften / Veränderung:** None tritt hinzu und bleibt als gemeinsamer Ton im Sekundklang der iv liegen.
- **Rhythmische Entwicklung:** R01 Atemfläche → R22 Lauernde Lücke
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### MF26 · Krieg → Triumph (Endungstausch)

- **Ausgangsmaterial:** H50 Äolischer Schub (L11, X 0.46 / Y 0.62)
- **Zielmaterial:** H71 Äolische Krönung (L16, X 0.90 / Y 0.90)
- **Typ:** gleicher Anlauf, andere Endung

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `8:M` | A♭ | 4 | 32 (A♭) ‖ 51 56 60 63  [E♭ A♭ C E♭] |
| `10:M` | B♭ | 4 | 34 (B♭) ‖ 53 58 62 65  [F B♭ D F] |
| `0:M` | C | 8 | 36 (C) ‖ 55 60 64 67  [G C E G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | A♭ → B♭ | – | E♭→F (+2), A♭→B♭ (+2), C→D (+2), E♭→F (+2) | – | 8 | – |
| 2 | B♭ → C | – | F→G (+2), B♭→C (+2), D→E (+2), F→G (+2) | – | 8 | – |

- **Gemeinsame Eigenschaften / Veränderung:** Derselbe Anlauf ♭VI–♭VII endet in Dur statt Moll – das Gondor-Prinzip „Niedergang/Aufstieg durch die Endung“ als Harmoniemodell.
- **Rhythmische Entwicklung:** R27 Marsch → R28 Kriegsverdichtung
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### MF27 · Weite → Angriff

- **Ausgangsmaterial:** H80 Weite der Reiter (L11, X 0.60 / Y 0.66)
- **Zielmaterial:** H58 Reiter im Morgenlicht (L12, X 0.66 / Y 0.76)
- **Typ:** Intensivierung innerhalb dorischer Farbe

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `5:M` | F | 4 | 41 (F) ‖ 53 57 60 65  [F A C F] |
| `0:m` | Cm | 2 | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| `10:M` | B♭ | 2 | 34 (B♭) ‖ 50 53 58 65  [D F B♭ F] |
| `5:M` | F | 2 | 29 (F) ‖ 48 53 57 65  [C F A F] |
| `0:M` | C | 2 | 36 (C) ‖ 48 52 55 67  [C E G G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | F → Cm | C | F→E♭ (-2), A→G (-2), F→G (+2) | – | 6 | C |
| 2 | Cm → B♭ | – | E♭→D (-1), G→F (-2), C→B♭ (-2), G→F (-2) | – | 7 | – |
| 3 | B♭ → F | F, F | D→C (-2), B♭→A (-1) | – | 3 | F |
| 4 | F → C | C | F→E (-1), A→G (-2), F→G (+2) | – | 5 | C |

- **Gemeinsame Eigenschaften / Veränderung:** Harmonischer Rhythmus halbiert sich; Picardie-Schluss als Durchbruch.
- **Rhythmische Entwicklung:** R25 Reiterpuls → R28 Kriegsverdichtung
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### MF28 · Natur → monumentale Erhabenheit

- **Ausgangsmaterial:** H23 Pentatonische Weide (L05, X 0.84 / Y 0.12)
- **Zielmaterial:** H72 Lichtdurchbruch (L16, X 0.86 / Y 0.80)
- **Typ:** Farbton weg, L, P

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:add9` | Cadd9 | 8 | 36 (C) ‖ 55 60 62 64  [G C D E] |
| `0:M` | C | 4 | 36 (C) ‖ 55 60 64 67  [G C E G] |
| `4:m` | Em | 2 | 40 (E) ‖ 55 59 64 67  [G B E G] |
| `4:M` | E | 2 | 40 (E) ‖ 56 59 64 68  [A♭ B E A♭] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | Cadd9 → C | G, C | D→E (+2), E→G (+3) | – | 5 | C, E, G |
| 2 | C → Em | G, E, G | C→B (-1) | – | 1 | E, G |
| 3 | Em → E | B, E | G→A♭ (+1), G→A♭ (+1) | – | 2 | E, B |

- **Gemeinsame Eigenschaften / Veränderung:** Aus der pentatonischen Ruhe wird die Dur-III der Erhabenheit, ohne dass eine Stimme springt.
- **Rhythmische Entwicklung:** R14 Langsame Wellenarpeggien → R17 Sanftes Anschwellen → R26 Heldengeste
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### MF29 · Bedrängnis → Klage

- **Ausgangsmaterial:** H31 Verminderte Schlinge (L06, X 0.22 / Y 0.44)
- **Zielmaterial:** H34 Neapolitanische Klage (L07, X 0.29 / Y 0.38)
- **Typ:** Auflösung verminderter Spannung

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `11:o7` | B°7 | 4 | 35 (B) ‖ 50 53 59 68  [D F B A♭] |
| `0:m` | Cm | 4 | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| `5:m` | Fm | 4 | 41 (F) ‖ 53 56 60 65  [F A♭ C F] |
| `1:M/5` | D♭/F | 4 | 41 (F) ‖ 53 56 61 65  [F A♭ D♭ F] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | B°7 → Cm | – | D→E♭ (+1), F→G (+2), B→C (+1), A♭→G (-1) | – | 5 | – |
| 2 | Cm → Fm | C | E♭→F (+2), G→A♭ (+1), G→F (-2) | – | 5 | C |
| 3 | Fm → D♭/F | F, A♭, F | C→D♭ (+1) | – | 1 | F, A♭ |

- **Gemeinsame Eigenschaften / Veränderung:** Vollverminderter Akkord löst regulär in die Tonika, dann subdominantische Klage.
- **Rhythmische Entwicklung:** R22 Lauernde Lücke → R21 Trauermarsch
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### MF30 · Fremdheit → Würde (Hijaz → dorisch)

- **Ausgangsmaterial:** H47 Wüstenzug (L10, X 0.30 / Y 0.54)
- **Zielmaterial:** H32 Edle Trauer (L07, X 0.37 / Y 0.30)
- **Typ:** modale Umfärbung

| Zustand | in C | Dauer (Viertel) | Voicing (MIDI) |
|---|---|---|---|
| `0:M` | C | 4 | 36 (C) ‖ 48 55 60 64  [C G C E] |
| `5:m` | Fm | 4 | 41 (F) ‖ 48 56 60 65  [C A♭ C F] |
| `0:m` | Cm | 4 | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| `5:M` | F | 4 | 41 (F) ‖ 48 57 60 65  [C A C F] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | Σ HT | gemeinsame Tonklassen |
|---|---|---|---|---|---|---|
| 1 | C → Fm | C, C | G→A♭ (+1), E→F (+1) | – | 2 | C |
| 2 | Fm → Cm | C, C | A♭→G (-1), F→E♭ (-2) | – | 3 | C |
| 3 | Cm → F | C, C | G→A (+2), E♭→F (+2) | – | 4 | C |

- **Gemeinsame Eigenschaften / Veränderung:** Hijaz-Dur wird zu Moll; die iv wird zur dorischen Dur-IV. Zwei Schritte mit je einem Halbton.
- **Rhythmische Entwicklung:** R20 Archaischer Puls 3+3+2 → R19 Prozession
- **Dauern vereinbar:** ja (Zustandsdauern ≥ kleinster harmonischer Rhythmus beider Modelle)
- **Plausibilität:** mittel · **Stufe:** A – Grundmaterial

## Intensitätsleitern (gleiche Grundfarbe, steigende Intensität)

Jede Leiter verbindet Modelle, die denselben Ankerakkord enthalten (geprüft). Zwischen benachbarten Stufen genügt ein Morph über den Anker: der Ankerakkord wird zum Drehpunkt, Rhythmus und Textur wechseln über die Texturprofile.

- **LE1 Heimat-Leiter** (Anker `0:M` = C): H22 Herdfeuer-Bordun (Y 0.05) → H25 Hobbit-Pastorale (Y 0.20) → H41 Hymnische Wärme (Y 0.30) → H42 Ländliches Kreisen (Y 0.41) → H44 Aufbruchsfanfare (Y 0.54) → H57 Gefährten-Sammlung (Y 0.64) → H73 Triumph-Mediante (Y 0.96)
- **LE2 Bedrohungs-Leiter** (Anker `0:m` = Cm): H01 Versunkene Halle (Y 0.04) → H27 Halbton-Sog (Y 0.24) → H28 Schattenplagal (Y 0.34) → H46 Phrygische Drohung (Y 0.50) → H60 Hammer-Wechsel (Y 0.78) → H65 Untergang (Y 0.96)
- **LE3 Hijaz-/Phrygisch-Leiter** (Anker `1:M` = D♭): H09 Hijaz-Bordun (Y 0.05) → H46 Phrygische Drohung (Y 0.50) → H47 Wüstenzug (Y 0.54) → H67 Belagerung (Y 0.90)
- **LE4 Dorische Würde-Leiter** (Anker `0:m` = Cm): H36 Dorischer Horizont (Y 0.26) → H32 Edle Trauer (Y 0.30) → H49 Dorischer Aufstieg (Y 0.52) → H80 Weite der Reiter (Y 0.66) → H58 Reiter im Morgenlicht (Y 0.76) → H68 Verzweifelter Widerstand (Y 0.84)
- **LE5 Elbenlicht-Leiter** (Anker `0:M` = C): H20 Lydische Lichtung (Y 0.05) → H16 Ferne Mediante (Y 0.14) → H18 Abschiedsglanz (Y 0.16) → H55 Pantriadische Brücke (Y 0.58) → H72 Lichtdurchbruch (Y 0.80) → H73 Triumph-Mediante (Y 0.96)
- **LE6 Trauer-Leiter** (Anker `0:m` = Cm): H05 Grabgesang (Y 0.09) → H33 Ruinenkönig (Y 0.26) → H34 Neapolitanische Klage (Y 0.38) → H53 Edles Opfer (Y 0.72) → H63 Dunkler Marsch (Y 0.76)

## Berechnete Nachbarschaften aller Modelle

Für jedes Modell die vier nächsten Partner nach kombiniertem Maß (XY-Abstand × 10 + Stimmführungsdistanz × 0,8 − gemeinsame Töne × 0,3). „Pivot“ nennt die Akkordpositionen, über die der Übergang am glattesten gelingt. Empfehlung: Morph (Distanz ≤ 3 HT und ≥ 1 gemeinsamer Ton), Morph über Zwischenstufe (≤ 5 HT) oder regulärer Wechsel.

| Modell | Nachbar 1 | Nachbar 2 | Nachbar 3 | Nachbar 4 |
|---|---|---|---|---|
| H01 Versunkene Halle | H02 (2→1, 0 HT, Morph) | H04 (2→1, 0 HT, Morph) | H03 (1→1, 0 HT, Morph) | H05 (2→1, 0 HT, Morph) |
| H02 Aschenatem | H01 (1→2, 0 HT, Morph) | H04 (1→1, 0 HT, Morph) | H77 (1→1, 0 HT, Morph) | H05 (1→1, 0 HT, Morph) |
| H03 Leere Ebene | H01 (1→1, 0 HT, Morph) | H07 (2→1, 0 HT, Morph) | H77 (4→2, 0 HT, Morph) | H76 (1→1, 0 HT, Morph) |
| H04 Tarnhelm-Dämmer | H77 (1→1, 0 HT, Morph) | H05 (1→1, 0 HT, Morph) | H75 (1→1, 0 HT, Morph) | H01 (1→2, 0 HT, Morph) |
| H05 Grabgesang | H75 (1→1, 0 HT, Morph) | H76 (3→3, 0 HT, Morph) | H06 (1→1, 0 HT, Morph) | H04 (1→1, 0 HT, Morph) |
| H06 Verlassene Kapelle | H76 (4→2, 0 HT, Morph) | H05 (1→1, 0 HT, Morph) | H75 (1→1, 0 HT, Morph) | H08 (1→1, 0 HT, Morph) |
| H07 Sumpflicht | H78 (1→4, 0 HT, Morph) | H03 (1→2, 0 HT, Morph) | H75 (1→1, 1 HT, Morph) | H04 (1→1, 1 HT, Morph) |
| H08 Kleinterz-Rotation | H75 (1→1, 0 HT, Morph) | H06 (1→1, 0 HT, Morph) | H05 (1→1, 0 HT, Morph) | H10 (1→1, 0 HT, Morph) |
| H09 Hijaz-Bordun | H10 (1→6, 0 HT, Morph) | H14 (1→1, 0 HT, Morph) | H08 (1→1, 1 HT, Morph) | H06 (1→1, 1 HT, Morph) |
| H10 Hexatonischer Zyklus | H36 (1→1, 0 HT, Morph) | H08 (1→1, 0 HT, Morph) | H14 (5→2, 0 HT, Morph) | H33 (1→1, 0 HT, Morph) |
| H11 Quartenturm | H13 (1→2, 2 HT, Morph) | H15 (2→1, 2 HT, Morph) | H09 (1→1, 3 HT, Morph) | H12 (1→2, 2 HT, Morph) |
| H12 Moos und Stein | H33 (1→1, 1 HT, Morph) | H77 (1→2, 0 HT, Morph) | H08 (1→1, 1 HT, Morph) | H78 (1→1, 1 HT, Morph) |
| H13 Terzlose Schwebe | H21 (1→1, 0 HT, Morph) | H15 (1→1, 0 HT, Morph) | H14 (2→1, 1 HT, Morph) | H09 (2→1, 1 HT, Morph) |
| H14 Necker-Würfel | H21 (2→2, 0 HT, Morph) | H10 (1→6, 0 HT, Morph) | H16 (1→1, 0 HT, Morph) | H19 (2→2, 0 HT, Morph) |
| H15 Nebelmediante | H13 (1→1, 0 HT, Morph) | H10 (1→1, 1 HT, Morph) | H21 (1→1, 0 HT, Morph) | H32 (1→4, 0 HT, Morph) |
| H16 Ferne Mediante | H18 (1→1, 0 HT, Morph) | H17 (2→2, 0 HT, Morph) | H20 (1→1, 0 HT, Morph) | H24 (1→1, 0 HT, Morph) |
| H17 Sternenlicht über Ruinen | H20 (1→3, 0 HT, Morph) | H16 (2→2, 0 HT, Morph) | H21 (1→2, 1 HT, Morph) | H37 (4→2, 0 HT, Morph) |
| H18 Abschiedsglanz | H16 (1→1, 0 HT, Morph) | H24 (1→1, 0 HT, Morph) | H20 (1→1, 0 HT, Morph) | H38 (1→1, 0 HT, Morph) |
| H19 Wehmütiger Abstieg | H38 (3→3, 0 HT, Morph) | H14 (2→2, 0 HT, Morph) | H24 (1→5, 0 HT, Morph) | H36 (4→2, 0 HT, Morph) |
| H20 Lydische Lichtung | H24 (1→1, 0 HT, Morph) | H17 (3→1, 0 HT, Morph) | H16 (1→1, 0 HT, Morph) | H18 (1→1, 0 HT, Morph) |
| H21 Mondlicht-Pedal | H13 (1→1, 0 HT, Morph) | H14 (2→2, 0 HT, Morph) | H17 (2→1, 1 HT, Morph) | H15 (1→1, 0 HT, Morph) |
| H22 Herdfeuer-Bordun | H23 (4→1, 0 HT, Morph) | H24 (4→5, 0 HT, Morph) | H25 (1→1, 0 HT, Morph) | H20 (1→1, 0 HT, Morph) |
| H23 Pentatonische Weide | H22 (1→4, 0 HT, Morph) | H24 (1→5, 0 HT, Morph) | H26 (2→1, 0 HT, Morph) | H19 (1→1, 0 HT, Morph) |
| H24 Erinnerungsdämmerung | H20 (1→1, 0 HT, Morph) | H23 (5→1, 0 HT, Morph) | H18 (1→1, 0 HT, Morph) | H22 (5→4, 0 HT, Morph) |
| H25 Hobbit-Pastorale | H41 (6→5, 0 HT, Morph) | H22 (1→1, 0 HT, Morph) | H18 (1→1, 0 HT, Morph) | H24 (1→1, 0 HT, Morph) |
| H26 Kaminglut | H23 (1→2, 0 HT, Morph) | H22 (1→1, 2 HT, Morph) | H25 (1→1, 2 HT, Morph) | H24 (1→1, 2 HT, Morph) |
| H27 Halbton-Sog | H77 (1→1, 0 HT, Morph) | H78 (1→1, 0 HT, Morph) | H04 (1→1, 0 HT, Morph) | H28 (1→2, 0 HT, Morph) |
| H28 Schattenplagal | H29 (2→1, 0 HT, Morph) | H78 (2→1, 0 HT, Morph) | H34 (2→1, 0 HT, Morph) | H31 (2→1, 0 HT, Morph) |
| H29 Chromatische Innenstimme | H78 (1→1, 0 HT, Morph) | H28 (1→2, 0 HT, Morph) | H33 (1→1, 0 HT, Morph) | H34 (1→1, 0 HT, Morph) |
| H30 Ringgeister-Sekunden | H28 (2→1, 0 HT, Morph) | H77 (1→2, 0 HT, Morph) | H46 (1→1, 1 HT, Morph) | H31 (1→1, 1 HT, Morph) |
| H31 Verminderte Schlinge | H34 (1→1, 0 HT, Morph) | H28 (1→2, 0 HT, Morph) | H46 (1→1, 0 HT, Morph) | H29 (1→1, 0 HT, Morph) |
| H32 Edle Trauer | H33 (1→1, 0 HT, Morph) | H29 (1→1, 0 HT, Morph) | H34 (1→1, 0 HT, Morph) | H36 (1→1, 0 HT, Morph) |
| H33 Ruinenkönig | H32 (1→1, 0 HT, Morph) | H29 (1→1, 0 HT, Morph) | H78 (1→1, 0 HT, Morph) | H10 (1→1, 0 HT, Morph) |
| H34 Neapolitanische Klage | H29 (1→1, 0 HT, Morph) | H31 (1→1, 0 HT, Morph) | H28 (1→2, 0 HT, Morph) | H32 (1→1, 0 HT, Morph) |
| H35 Grenzwacht-Quintsäulen | H79 (1→1, 0 HT, Morph) | H45 (1→1, 0 HT, Morph) | H47 (1→1, 3 HT, Morph) | H61 (1→1, 0 HT, Morph) |
| H36 Dorischer Horizont | H10 (1→1, 0 HT, Morph) | H32 (1→1, 0 HT, Morph) | H33 (1→1, 0 HT, Morph) | H37 (1→1, 1 HT, Morph) |
| H37 Sehnsuchtsweite | H17 (2→4, 0 HT, Morph) | H36 (1→1, 1 HT, Morph) | H19 (1→1, 1 HT, Morph) | H18 (5→2, 0 HT, Morph) |
| H38 Lydische Weite | H19 (3→3, 0 HT, Morph) | H41 (1→1, 0 HT, Morph) | H39 (1→1, 0 HT, Morph) | H42 (1→1, 0 HT, Morph) |
| H39 Würdiges Ankommen | H43 (1→4, 0 HT, Morph) | H42 (1→1, 0 HT, Morph) | H38 (1→1, 0 HT, Morph) | H55 (1→1, 0 HT, Morph) |
| H40 Tritonus-Pendel | H10 (1→6, 0 HT, Morph) | H47 (1→1, 0 HT, Morph) | H32 (1→1, 1 HT, Morph) | H52 (1→1, 0 HT, Morph) |
| H41 Hymnische Wärme | H25 (5→6, 0 HT, Morph) | H42 (1→1, 0 HT, Morph) | H38 (1→1, 0 HT, Morph) | H39 (1→1, 0 HT, Morph) |
| H42 Ländliches Kreisen | H39 (1→1, 0 HT, Morph) | H41 (1→1, 0 HT, Morph) | H43 (1→4, 0 HT, Morph) | H44 (1→1, 0 HT, Morph) |
| H43 Morgengrauen | H39 (4→1, 0 HT, Morph) | H51 (1→1, 0 HT, Morph) | H42 (2→3, 0 HT, Morph) | H55 (4→1, 0 HT, Morph) |
| H44 Aufbruchsfanfare | H55 (1→1, 0 HT, Morph) | H57 (1→1, 0 HT, Morph) | H42 (1→1, 0 HT, Morph) | H39 (1→1, 0 HT, Morph) |
| H45 Abgrund-Abstieg | H61 (1→1, 0 HT, Morph) | H35 (1→1, 0 HT, Morph) | H79 (1→1, 0 HT, Morph) | H46 (1→1, 3 HT, Morph) |
| H46 Phrygische Drohung | H31 (1→1, 0 HT, Morph) | H48 (1→1, 0 HT, Morph) | H28 (1→2, 0 HT, Morph) | H47 (2→3, 0 HT, Morph) |
| H47 Wüstenzug | H34 (2→2, 0 HT, Morph) | H46 (3→2, 0 HT, Morph) | H40 (1→1, 0 HT, Morph) | H79 (1→2, 1 HT, Morph) |
| H48 Bedrohte Wacht | H63 (1→1, 0 HT, Morph) | H31 (4→4, 0 HT, Morph) | H79 (1→2, 0 HT, Morph) | H46 (1→1, 0 HT, Morph) |
| H49 Dorischer Aufstieg | H52 (1→4, 0 HT, Morph) | H51 (1→1, 0 HT, Morph) | H50 (1→3, 0 HT, Morph) | H43 (1→1, 0 HT, Morph) |
| H50 Äolischer Schub | H79 (1→6, 0 HT, Morph) | H53 (1→2, 0 HT, Morph) | H49 (2→2, 0 HT, Morph) | H52 (3→4, 0 HT, Morph) |
| H51 Hoffnung im Moll | H49 (1→1, 0 HT, Morph) | H43 (1→1, 0 HT, Morph) | H52 (1→4, 0 HT, Morph) | H39 (3→3, 0 HT, Morph) |
| H52 Fall und Erlösung | H49 (3→4, 0 HT, Morph) | H80 (3→2, 0 HT, Morph) | H54 (1→2, 0 HT, Morph) | H51 (4→1, 0 HT, Morph) |
| H53 Edles Opfer | H50 (1→3, 0 HT, Morph) | H68 (1→1, 0 HT, Morph) | H80 (1→1, 0 HT, Morph) | H56 (2→5, 0 HT, Morph) |
| H54 Dur-Erlösung | H55 (2→1, 0 HT, Morph) | H80 (1→1, 0 HT, Morph) | H56 (2→1, 0 HT, Morph) | H52 (1→4, 0 HT, Morph) |
| H55 Pantriadische Brücke | H54 (1→2, 0 HT, Morph) | H57 (1→1, 0 HT, Morph) | H44 (1→1, 0 HT, Morph) | H43 (1→4, 0 HT, Morph) |
| H56 Ganztonbund | H58 (1→4, 0 HT, Morph) | H54 (1→2, 0 HT, Morph) | H52 (1→1, 0 HT, Morph) | H53 (5→2, 0 HT, Morph) |
| H57 Gefährten-Sammlung | H59 (1→1, 0 HT, Morph) | H55 (1→1, 0 HT, Morph) | H54 (1→2, 0 HT, Morph) | H44 (1→1, 0 HT, Morph) |
| H58 Reiter im Morgenlicht | H56 (2→6, 0 HT, Morph) | H70 (4→1, 0 HT, Morph) | H80 (1→1, 0 HT, Morph) | H54 (1→1, 0 HT, Morph) |
| H59 Aufsteigender Bass zum Licht | H57 (1→1, 0 HT, Morph) | H72 (1→1, 0 HT, Morph) | H55 (1→1, 0 HT, Morph) | H74 (6→4, 0 HT, Morph) |
| H60 Hammer-Wechsel | H63 (1→1, 0 HT, Morph) | H65 (1→1, 0 HT, Morph) | H62 (1→1, 1 HT, Morph) | H48 (1→1, 0 HT, Morph) |
| H61 Eisenschritt | H45 (1→1, 0 HT, Morph) | H79 (1→1, 0 HT, Morph) | H60 (1→1, 3 HT, Morph) | H35 (1→1, 0 HT, Morph) |
| H62 Sekundmacht | H65 (1→1, 1 HT, Morph) | H60 (1→1, 1 HT, Morph) | H63 (1→1, 1 HT, Morph) | H67 (1→1, 1 HT, Morph) |
| H63 Dunkler Marsch | H48 (1→1, 0 HT, Morph) | H60 (1→1, 0 HT, Morph) | H67 (1→1, 0 HT, Morph) | H65 (1→1, 0 HT, Morph) |
| H64 Pedal-Pyramide |
| H65 Untergang | H62 (1→1, 1 HT, Morph) | H60 (1→1, 0 HT, Morph) | H67 (1→1, 0 HT, Morph) | H63 (1→1, 0 HT, Morph) |
| H66 Bitonale Mauer | H67 (1→1, 4 HT, Morph über Zwischenstufe) | H62 (1→1, 3 HT, Morph) | H63 (1→1, 4 HT, Morph über Zwischenstufe) | H65 (1→1, 4 HT, Morph über Zwischenstufe) |
| H67 Belagerung | H68 (1→1, 0 HT, Morph) | H63 (1→1, 0 HT, Morph) | H65 (1→1, 0 HT, Morph) | H53 (1→1, 0 HT, Morph) |
| H68 Verzweifelter Widerstand | H53 (1→1, 0 HT, Morph) | H69 (1→1, 0 HT, Morph) | H67 (1→1, 0 HT, Morph) | H50 (1→3, 0 HT, Morph) |
| H69 Wende (Konvergenz) | H68 (1→1, 0 HT, Morph) | H70 (4→1, 0 HT, Morph) | H58 (1→1, 0 HT, Morph) | H53 (1→1, 0 HT, Morph) |
| H70 Sieg mit Narben | H58 (1→4, 0 HT, Morph) | H69 (1→4, 0 HT, Morph) | H72 (1→1, 0 HT, Morph) | H56 (1→1, 0 HT, Morph) |
| H71 Äolische Krönung | H73 (3→1, 0 HT, Morph) | H72 (3→1, 0 HT, Morph) | H70 (3→1, 0 HT, Morph) | H59 (2→5, 0 HT, Morph) |
| H72 Lichtdurchbruch | H74 (5→4, 0 HT, Morph) | H71 (1→3, 0 HT, Morph) | H59 (1→1, 0 HT, Morph) | H70 (1→1, 0 HT, Morph) |
| H73 Triumph-Mediante | H71 (1→3, 0 HT, Morph) | H72 (1→1, 0 HT, Morph) | H70 (1→1, 0 HT, Morph) | H59 (1→1, 0 HT, Morph) |
| H74 Krönungsglocken | H72 (4→5, 0 HT, Morph) | H59 (4→6, 0 HT, Morph) | H57 (4→4, 0 HT, Morph) | H44 (4→6, 0 HT, Morph) |
| H75 Einsamer Wanderer | H05 (1→1, 0 HT, Morph) | H06 (1→1, 0 HT, Morph) | H08 (1→1, 0 HT, Morph) | H04 (1→1, 0 HT, Morph) |
| H76 Nebelhorn | H05 (2→4, 0 HT, Morph) | H06 (2→4, 0 HT, Morph) | H75 (3→1, 1 HT, Morph) | H78 (3→3, 0 HT, Morph) |
| H77 Lauernde Stille | H27 (1→1, 0 HT, Morph) | H04 (1→1, 0 HT, Morph) | H02 (1→1, 0 HT, Morph) | H78 (1→1, 0 HT, Morph) |
| H78 Ahnung | H29 (1→1, 0 HT, Morph) | H27 (1→1, 0 HT, Morph) | H28 (1→2, 0 HT, Morph) | H07 (4→1, 0 HT, Morph) |
| H79 Trotzige Wacht | H50 (2→3, 0 HT, Morph) | H49 (2→1, 0 HT, Morph) | H35 (1→1, 0 HT, Morph) | H53 (2→1, 0 HT, Morph) |
| H80 Weite der Reiter | H54 (1→1, 0 HT, Morph) | H52 (1→4, 0 HT, Morph) | H58 (1→1, 0 HT, Morph) | H53 (1→1, 0 HT, Morph) |

## Regulärer Wechsel empfohlen

118 Modellpaare liegen im Feld weit auseinander (XY-Abstand ≥ 0,45) und haben keinen Drehpunkt mit Stimmführungsdistanz unter 4 HT (geprüft über die ersten drei Akkorde beider Modelle). Bei schnellen Bewegungen zwischen solchen Paaren: Wechsel an der nächsten Taktgrenze (bei sehr ruhigen Modellen an der nächsten Akkordgrenze), Haltetöne dürfen ausklingen, keine eingefügte Zwischenharmonie, keine Pause. Vollständige Liste: `daten/morphing.json` → `regulaere_wechsel`.

Beispiele: H01 Versunkene Halle ↔ H66 Bitonale Mauer; H02 Aschenatem ↔ H64 Pedal-Pyramide; H02 Aschenatem ↔ H66 Bitonale Mauer; H03 Leere Ebene ↔ H26 Kaminglut; H03 Leere Ebene ↔ H66 Bitonale Mauer; H04 Tarnhelm-Dämmer ↔ H64 Pedal-Pyramide; H04 Tarnhelm-Dämmer ↔ H66 Bitonale Mauer; H05 Grabgesang ↔ H64 Pedal-Pyramide; H05 Grabgesang ↔ H66 Bitonale Mauer; H06 Verlassene Kapelle ↔ H64 Pedal-Pyramide; H06 Verlassene Kapelle ↔ H66 Bitonale Mauer; H07 Sumpflicht ↔ H26 Kaminglut
