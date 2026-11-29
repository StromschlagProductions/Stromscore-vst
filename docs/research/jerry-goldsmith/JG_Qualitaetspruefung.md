# STROMSCORE – Jerry Goldsmith: Qualitätsprüfung

Prüfbericht zu `STROMSCORE_Jerry_Goldsmith_Vokabular.md`, `JG_Studien_Ereignisse.csv`, `JG_Studien_MIDI.zip` und `JG_Vokabular.json` (Version 1.0, 29.11.2026).

## 1. Ergebnis in Kürze

- **Formale Datenprüfung:** alle Prüfungen bestanden. Geprüft wurden 77 Harmonievorlagen, 36 Rhythmus-, 26 Bass-, 22 Figur-, 22 Tupfer- und 32 Melodievorlagen, 18 Schichtmodelle, 16 Entwicklungsoperationen und 36 Studien mit zusammen 9252 Noten.
- **Harmonische Prüfung:** Für jede einzelne Note aller Vorlagen und Studien ist die Tonabsicht (A/T/V/F/U) automatisch gegen den deklarierten Klang, den lokalen Tonvorrat und die Autorisierungen bestimmt worden. Es gibt 0 nicht autorisierte Töne.
- **MIDI/CSV:** Alle 36 MIDI-Dateien wurden wieder eingelesen und Note für Note (Kanal, Einsatz, Dauer, Tonhöhe, Velocity) mit der CSV verglichen. Die Übereinstimmung ist vollständig, die Note-on/off-Bilanz ist in jeder Datei 0.
- **Hörprüfung:** **Nicht durchgeführt.** Es wurde nichts angehört, gerendert oder akustisch beurteilt. Alle musikalischen Aussagen in Abschnitt 4 sind analytisch aus den Daten abgeleitet. Abschnitt 5 enthält die Checkliste für die Hörprüfung.
- **Korrekturen gegenüber den Recherchen:** Die unabhängige Prüfung fand eine falsche Stimmführungsangabe (G3 im Grundlagenbericht), eine vertauschte Stufenzuordnung (G9), eine mehrdeutige Akkordbezeichnung (G8, Patton/Hospital), eine nicht prüfbare Schemadefinition (Downstep) und einen fehlenden Hinweis auf Quintparallelen (G9 in Grundstellung). Dazu kommen vier Bewertungen des Grundlagenberichts, die durch die Vertiefung bzw. die Vorgaben überholt sind (TU, Dichtequote, Barry, Lehman-Status). Alle übrigen Aussagen zu Tonmengen, Gemeinsamtönen und Sammlungen sind korrekt (Abschnitt 6).

## 2. Methode

| Prüfart | Umfang | Werkzeug |
|---|---|---|
| Formale Datenprüfung | IDs, Referenzen, Tonmengen, Bass, gehaltene Töne, Tonvorräte, Perioden, Tonabsichten, MIDI-Struktur, MIDI = CSV | automatisiert (Prüfskripte über dieselbe Datenquelle, aus der alle Lieferdateien erzeugt werden) |
| Musikalisch-analytische Prüfung | Stimmführung (Parallelen), Register, Dichteverläufe, Rollenaktivität, XYZ-Abdeckung, Motividentität | automatisierte Kennzahlen + manuelle Durchsicht der Tabellen |
| Hörprüfung | — | **nicht durchgeführt** |

## 3. Formale Datenprüfung

| Prüfpunkt | Ergebnis | Details |
|---|---|---|
| Eindeutige IDs | bestanden | JG-B: 26, JG-E: 16, JG-H: 77, JG-M: 32, JG-P: 18, JG-Q: 22, JG-R: 36, JG-S: 36, JG-TU: 22; Dubletten: keine |
| Auflösbare Querverweise | bestanden | Fortsetzungen, Schichtmodell-Materialien, Studienquellen, Harmoniezuordnung der Melodien; offene Verweise: keine |
| Akkordbezeichnung = Tonmenge | bestanden | Jedes Voicing gegen die aus dem Symbol berechnete Tonmenge geprüft; Fremdtöne nur bei ausdrücklicher Autorisierung. Erlaubte Auslassung nur der Quinte in Vier- und Mehrklängen: JG-H-015 F♯7 (ohne C♯); JG-H-056 E7 (ohne B); JG-H-059 C7sus4 (ohne G) |
| Verbindlicher Bass | bestanden | Tiefster Voicing-Ton = Grundton bzw. Slash-Bass bzw. Basis-Bass bei Polychords (77 Vorlagen) |
| Gehaltene Töne | bestanden | 107 Akkordübergänge mit physisch gehaltenen Tönen. Identität bedeutet gleiche MIDI-Nummer; in den Studien als eine durchgehende Note ohne neues Note-on realisiert (z. B. JG-S-002: F♯5 über 30 Takte, JG-S-011: F5 über 24 Takte) |
| Tonvorrat-Konformität | bestanden | Alle Voicings im deklarierten (bei 7 Vorlagen abschnittsweise lokalen) Tonvorrat oder autorisiert |
| Vollständige Perioden | bestanden | Kein Ereignis von JG-R, JG-B, JG-Q, JG-TU überschreitet seine Periode; Melodien enden innerhalb ihres Kontextes |
| Tonabsichten der Vorlagen | bestanden | A: 458, F: 3, T: 39, U: 2, V: 46 |
| Tonabsichten der Studien | bestanden | A: 7441, F: 4, T: 1196, U: 64, V: 531, —: 16 (— = fester Stich) |
| Überlappungen gleicher Tonhöhe | bestanden | Gleiche Tonhöhe im selben Kanal wird vor dem nächsten Anschlag beendet; kein doppeltes Note-on |
| Stich | bestanden | Feste Stich-Ereignisse ausschließlich MIDI-Note 36, nie transponiert |
| MIDI-Format | bestanden | Standard-MIDI-Datei Typ 1, 960 PPQ, eine Taktartangabe 4/4 je Datei, Tempo als Meta-Ereignis, eine Spur je aktiver Rolle mit genau einem Kanal: ja |
| Note-on/off-Bilanz | bestanden | Je Datei Bilanz 0; keine offenen Noten; 9252 Note-on gesamt |
| MIDI = CSV | bestanden | 9252 CSV-Zeilen = 9252 Noten in den MIDI-Dateien; Abgleich je Studie nach Kanal, Einsatz, Dauer, Tonhöhe, Velocity |
| Keine externe CC-Modulation | bestanden | Die Dateien enthalten nur Note-Ereignisse und Meta-Ereignisse |
| Quellen-IDs | bestanden | 25 Quellen-IDs definiert; jede Vorlage nennt Evidenzstatus und Quelle |

### Kanalzuordnung und Registerumfang in den Studien

| Kanal | Rolle | tiefster Ton | höchster Ton | Bewertung |
|---|---|---|---|---|
| 1 | LF | D2 | F♯5 | plausibel |
| 2 | KF | D4 | C♯6 | plausibel |
| 3 | LB | D1 | F3 | plausibel |
| 4 | KB | F♯1 | F♯3 | plausibel |
| 5 | AR | A♯2 | A♯5 | plausibel |
| 6 | TU | C1 | F♯6 | plausibel |
| 7 | ST | C2 | C2 | plausibel |
| 8 | GS | F3 | F5 | plausibel |
| 9 | HM | D3 | E6 | plausibel |

TU nutzt bewusst Registerextreme (Leere-Mitte-Prinzip). Das ST-Ereignis C2 (36) ist ein fester Trigger, keine Tonhöhe.

### Stimmführung: Parallelen

Geprüft wurden alle Akkordübergänge einschließlich der Rückkehr am Zyklusende auf parallele reine Quinten und Oktaven in gleicher Richtung. Unbeabsichtigte Parallelen: **keine**. Während dieser Prüfung wurden JG-H-013, -014, -025, -028, -039, -043 und -065 neu gesetzt; JG-H-014 und -029 sind seither ausdrücklich als nicht zyklisch markiert. Beabsichtigte Parallelführung (als Klangfarbe deklariert):

- JG-H-040: Mixtur (G9 in Grundstellung)
- JG-H-042: Mixtur der Rahmenstimmen, Oberstimme liegt
- JG-H-044: Halbtonrückung
- JG-H-045: Halbtonrückung
- JG-H-058: Klangverschiebung (Planing)
- JG-H-066: Quartenmixtur
- JG-H-068: Quintenmixtur
- JG-H-072: Dyadenfeld ohne Stimmführung
- JG-H-073: pantriadisches Gleiten

## 4. Musikalisch-analytische Prüfung (ohne Hören)

### 4.1 Vielfalt

- **Harmonische Modelle:** DS (1), G1 (7), G10a (1), G10b (1), G11a (1), G11b (1), G11c (1), G12a (1), G12b (1), G2a (1), G2b (1), G2c (1), G2d (1), G2e (1), G3 (1), G3/G2 (1), G3a (2), G3b (1), G3c (1), G4 (8), G5 (8), G7c (3), G8a (1), G8b (1), G8c (1), G8d (1), G8e (1), G8f (1), G9a (1), G9b (1), G9c (1), G9d (1), HS (2), LY (9), PT (3), RI (5), SF (2), WT (1)
- **Tonvorratsarten der Harmonievorlagen:** Dur (4), Ganzton (1), Mischung (1), Moll (2), chromatisch (22), dorisch (3), harmonisch (4), hexatonisch (11), ionisch (3), lydisch (2), mixolydisch (2), oktatonisch (11), phrygisch (2), äolisch (9)
- **Rhythmuskategorien:** 1 (4×), 2 (11×), 3 (10×), 4 (9×), 5 (2×), 6 (5×), 7 (4×)
- **Periodenlängen (Ticks) der Rhythmus-, Bass- und Figurvorlagen:** 1200, 1440, 1920, 2160, 2400, 2880, 3120, 3360, 3840, 5280, 5760, 6720, 7200, 7680, 8640, 15360, 30720, 46080, 61440
- **Lyrische/melancholische Vorlagen:** JG-H-028, -032, -041, -042, -043, -049 bis -060, -062; JG-M-001, -002, -005, -011, -012, -013, -014, -015, -021, -024, -030, -031 – Goldsmiths lyrische Seite ist gleichwertig zu Oktatonik und asymmetrischer Rhythmik vertreten.
- **Keine reinen Transpositionsdubletten:** Vorlagen gleichen Modells unterscheiden sich in Akkordqualität, Richtung, Gemeinsamtonlage, Stimmenzahl oder Funktion (z. B. JG-H-019 bis -024: sechs verschiedene Mediantentypen).

### 4.2 Dialogtauglichkeit

| Studie | aktive Rollen | Ereignisse je Takt (ohne LF/LB) | HM aktiv | Bewertung |
|---|---|---|---|---|
| JG-S-001 | LF TU ST | 0.3 | nein | sehr dialogtauglich |
| JG-S-002 | LF LB KB TU | 0.3 | nein | sehr dialogtauglich |
| JG-S-003 | LF LB TU ST HM | 1.3 | ja | dialogtauglich bei niedriger Velocity |
| JG-S-004 | LF KF LB TU ST HM | 8.0 | ja | für Dialogpausen/Action gedacht |
| JG-S-005 | LF LB TU HM | 1.4 | ja | dialogtauglich bei niedriger Velocity |
| JG-S-006 | LF KF LB TU HM | 1.2 | ja | dialogtauglich bei niedriger Velocity |
| JG-S-007 | LF LB TU GS HM | 1.3 | ja | dialogtauglich bei niedriger Velocity |
| JG-S-008 | LF KF LB KB AR ST HM | 21.7 | ja | für Dialogpausen/Action gedacht |
| JG-S-009 | LF KF LB GS HM | 3.3 | ja | dialogtauglich bei niedriger Velocity |
| JG-S-010 | LF TU HM | 0.2 | ja | sehr dialogtauglich |
| JG-S-011 | LF LB GS | 0.2 | nein | sehr dialogtauglich |
| JG-S-012 | LF LB GS HM | 1.3 | ja | dialogtauglich bei niedriger Velocity |
| JG-S-013 | LF LB AR HM | 8.1 | ja | für Dialogpausen/Action gedacht |
| JG-S-014 | LF LB TU | 0.7 | nein | sehr dialogtauglich |
| JG-S-015 | LF KB AR TU | 3.2 | nein | dialogtauglich bei niedriger Velocity |
| JG-S-016 | LF LB TU | 0.1 | nein | sehr dialogtauglich |
| JG-S-017 | LF LB AR TU ST | 2.8 | nein | dialogtauglich bei niedriger Velocity |
| JG-S-018 | LF LB AR TU | 12.9 | nein | für Dialogpausen/Action gedacht |
| JG-S-019 | LF LB TU ST | 0.1 | nein | sehr dialogtauglich |
| JG-S-020 | LF LB AR TU | 14.3 | nein | für Dialogpausen/Action gedacht |
| JG-S-021 | LF KB AR GS HM | 16.0 | ja | für Dialogpausen/Action gedacht |
| JG-S-022 | LF LB TU GS HM | 1.4 | ja | dialogtauglich bei niedriger Velocity |
| JG-S-023 | LF LB TU GS HM | 0.3 | ja | dialogtauglich bei niedriger Velocity |
| JG-S-024 | LF LB TU GS HM | 0.5 | ja | dialogtauglich bei niedriger Velocity |
| JG-S-025 | LF KF LB KB AR TU | 13.7 | nein | für Dialogpausen/Action gedacht |
| JG-S-026 | LF LB TU GS | 0.4 | nein | sehr dialogtauglich |
| JG-S-027 | LF KF LB KB AR ST | 20.0 | nein | für Dialogpausen/Action gedacht |
| JG-S-028 | LF LB KB AR TU | 3.9 | nein | dialogtauglich bei niedriger Velocity |
| JG-S-029 | LF LB | 0.0 | nein | sehr dialogtauglich |
| JG-S-030 | LF LB TU GS HM | 1.2 | ja | dialogtauglich bei niedriger Velocity |
| JG-S-031 | LF LB TU GS | 0.7 | nein | sehr dialogtauglich |
| JG-S-032 | LF KF LB ST | 4.0 | nein | dialogtauglich bei niedriger Velocity |
| JG-S-033 | LF | 0.0 | nein | sehr dialogtauglich |
| JG-S-034 | LF LB KB AR TU ST | 6.9 | nein | für Dialogpausen/Action gedacht |
| JG-S-035 | LF LB KB AR HM | 18.3 | ja | für Dialogpausen/Action gedacht |
| JG-S-036 | LF LB AR TU GS | 3.6 | nein | dialogtauglich bei niedriger Velocity |

Ohne Hauptmelodie: 20 Studien; ohne Hauptmelodie und Gegenstimme: 16; ohne Arpeggio: 23; ohne LB und KB (ohne eigenen Bass): 3. JG-S-033 besteht aus einer einzigen Rolle, JG-S-029 aus zwei Rollen, JG-S-016 (XYZ 0/0/0) aus drei Rollen mit insgesamt 12 Noten in 32 Takten.

### 4.3 Langzeitstudien bei unveränderter XYZ-Position

Ereignisdichte je 16-Takt-Abschnitt (alle Rollen). Zweck: nachweisen, dass Entwicklung nicht als kontinuierlicher Anstieg erfolgt.

| Studie | Dichte je 16-Takt-Abschnitt (Noten pro Takt) | Verlauf |
|---|---|---|
| JG-S-018 | 17.0 · 8.4 · 16.9 · 11.5 | nicht monoton: Wechsel aus Verdichtung, Reduktion, Rückkehr |
| JG-S-023 | 1.4 · 1.9 · 2.1 · 1.8 · 1.9 · 0.8 · 1.4 · 1.3 | nicht monoton: Wechsel aus Verdichtung, Reduktion, Rückkehr |
| JG-S-024 | 2.8 · 2.4 · 1.6 · 2.2 | nicht monoton: Wechsel aus Verdichtung, Reduktion, Rückkehr |
| JG-S-025 | 6.1 · 17.5 · 6.8 · 18.9 · 20.7 · 14.8 · 18.7 · 19.8 | nicht monoton: Wechsel aus Verdichtung, Reduktion, Rückkehr |

### 4.4 Motivische Wiedererkennbarkeit (Datenbefund)

- Alle Echo-Ableitungen in den Studien behalten Rhythmusverhältnis und Intervallprofil der Quelle bei: Die Kopien entstehen durch Verschiebung, Oktavierung, Diminution mit festem Faktor oder Transposition um +4 Halbtöne.
- JG-M-006 (additive Enthüllung) wiederholt in jedem Schritt den Kopf G–A♭ mit gleichem Rhythmusverhältnis; die Erweiterung erfolgt nur am Ende.
- Reihenvorlagen (JG-Q-003/-004, JG-H-070/-071, JG-M-019) behalten die Ordnung der Reihe A; Transposition ist der einzige Langzeitparameter (JG-S-018: P0 → P1).
- JG-TU-016 (Erinnerungsfragment) übernimmt zur Laufzeit Intervall und Rhythmus der ersten zwei Töne des gespeicherten Motivs. In den Studien ist es mit einer kleinen Terz realisiert. Ob die Wiedererkennung tatsächlich hörbar ist, kann erst die Hörprüfung zeigen.

## 5. Hörprüfung – nicht durchgeführt, Checkliste für die Abnahme

- [ ] Dialogtest: JG-S-001, -010, -011, -016, -023, -029, -033 unter einer typischen Hörspiel-Dialogspur; Verständlichkeit, Maskierung im Sprachband (ca. 200 Hz–4 kHz).
- [ ] Fremdschichten: Wirken JG-S-015 (Idee A in E♭ über D-Äolisch) und JG-S-017 (Em7 über E♭) als beabsichtigte Bedrohung oder als Fehler? Ggf. Velocity der Fremdschicht senken, nicht den Abstand ändern.
- [ ] Asymmetrie im 4/4: Ist die 7-, 5- und 11-Achtel-Phasendrift in JG-S-008, -025, -027 als Unruhe hörbar, ohne dass sie hektisch wirkt?
- [ ] Mixturen: JG-H-040/-042/-068/-073 auf gewünschte Mixturwirkung hören (Instrumentierung beeinflusst stark).
- [ ] Langzeit: JG-S-023 und JG-S-025 vollständig anhören; entsteht Entwicklung ohne Steigerungsdruck, und ist die Rückkehr (JG-E-013) erkennbar?
- [ ] Lyrik: JG-S-012, -024, -030, -031 auf emotionale Wirkung und mögliche Sentimentalität prüfen.
- [ ] Register und Instrumentierung: Die Registerangaben setzen orchestrale Lagen voraus; bei Synthesizer-Instrumentierung LB- und TU-Extreme gegenprüfen.

## 6. Unabhängige Prüfung der musiktheoretischen Ableitungen

Alle Aussagen der Grundlagen- und Vertiefungsrecherche zu Tonmengen, Gemeinsamtönen, Stufen und Stimmführung wurden rechnerisch nachgeprüft (Tonklassenarithmetik, eigene Implementierung).

| Nr. | Aussage | Ergebnis | Prüfung | Korrektur / Konsequenz |
|---|---|---|---|---|
| G1-a | Dm und F♯m haben genau einen Gemeinsamton (A). | korrekt | Gemeinsam: A | — |
| G1-b | Übrige Stimmen gegenläufig je Halbton: D→C♯, F→F♯. | korrekt | D(62)→C♯(61) = −1, F(65)→F♯(66) = +1, A liegt. | — |
| G1-c | Neo-riemannsch als PL beschreibbar. | korrekt | Dm –P→ D-Dur (D F♯ A) –L→ F♯m (F♯ A C♯). Reihenfolge: erst P, dann L. | — |
| G1-d | Beide Klänge liegen in derselben hexatonischen Sammlung (nicht Oktatonik). | korrekt | Hexatonische Sammlung C♯ D F F♯ A A♯; oktatonisch: Dm ∈ OCT[2], F♯m ∈ OCT[0] (verschiedene Sammlungen) | — |
| G2-C7/F♯7 | C7 ↔ F♯7: Gemeinsamtöne E und B♭/A♯. | korrekt | Gemeinsam: E A♯ | — |
| G2-Cø7/F♯ø7 | Cø7 ↔ F♯ø7: Gemeinsamtöne C und G♭/F♯. | korrekt | Gemeinsam: C F♯ | — |
| G2-C7/F♯ø7 | C7 ↔ F♯ø7: Gemeinsamtöne C und E. | korrekt | Gemeinsam: C E | — |
| G2-Cm7/F♯m7 | Cm7 ↔ F♯m7: Gemeinsamtöne keine. | korrekt | Gemeinsam: — | — |
| G2-Cmaj7/F♯maj7 | Cmaj7 ↔ F♯maj7: Gemeinsamtöne keine. | korrekt | Gemeinsam: — | — |
| G2-°7 | Verminderte Septakkorde im Tritonusabstand: identischer Tonvorrat. | korrekt | C°7 = C D♯ F♯ A, F♯°7 = C D♯ F♯ A | — |
| G2-mix | Ergänzung: C7 ↔ F♯m7 (nicht in der Vertiefung genannt). | ergänzt | Gemeinsam: E (nur ein Gemeinsamton) | — |
| G2-oct | C7 und F♯7 liegen in derselben oktatonischen Sammlung. | korrekt | beide in OCT[0] | — |
| G2-vl | Stimmführung C7→F♯7: C→C♯, G→F♯ chromatisch, E und B♭ liegen. | korrekt | Voicing C3 E3 G3 B♭3 → C♯3 E3 F♯3 A♯3: [1, 0, -1, 0] | — |
| G3-a | Alle acht Dur-/Molldreiklänge auf den Grundtönen eines °7 liegen in einer Sammlung. | korrekt | {"C": [0], "Cm": [0], "E♭": [0], "E♭m": [0], "F♯": [0], "F♯m": [0], "A": [0], "Am": [0]} | — |
| G3-b | Jeder Dur- oder Molldreiklang gehört genau einer oktatonischen Sammlung an. | korrekt | alle 24 Dreiklänge geprüft | — |
| G3-c | Dominantseptakkorde auf den Grundtönen eines °7 bleiben in einer Sammlung. | korrekt | C7, E♭7, F♯7, A7 ⊂ OCT0 | — |
| G3-d | Sammlungswechsel nur über Rückung oder gemeinsame Töne, nicht über gemeinsamen Dreiklang. | korrekt | Je zwei Sammlungen teilen genau [4, 4, 4] Töne (= ein verminderter Septakkord), aber keinen Dur-/Molldreiklang. | — |
| G3-e | Grundlagenbericht: „Bass in Kleinterzen, Oberstimmen in Halbtonschritten“ (G3). | falsch | C→A (C E G → C♯ E A): C→C♯ Halbton, G→A Ganzton. Nicht alle Oberstimmen bewegen sich in Halbtönen. | Formulierung ersetzen: „Oberstimmen bewegen sich in Halb- und Ganztonschritten mit einem Gemeinsamton (bei gleichem Geschlecht)“. |
| G4-CE | Gleichgeschlechtliche Terzverwandte C→E: genau ein Gemeinsamton. | korrekt | Gemeinsam: E | — |
| G4-CA♭ | Gleichgeschlechtliche Terzverwandte C→A♭: genau ein Gemeinsamton. | korrekt | Gemeinsam: C | — |
| G4-CA | Gleichgeschlechtliche Terzverwandte C→A: genau ein Gemeinsamton. | korrekt | Gemeinsam: E | — |
| G4-CE♭ | Gleichgeschlechtliche Terzverwandte C→E♭: genau ein Gemeinsamton. | korrekt | Gemeinsam: G | — |
| G4-CE♭m | Doppelt chromatischer Mediant C→E♭m: kein Gemeinsamton. | korrekt | Gemeinsam: — | — |
| G4-CA♭m | Doppelt chromatischer Mediant C→A♭m: kein Gemeinsamton. | korrekt | Gemeinsam: — | — |
| G6 | D-Dorisch teilt Dm und F-Dur mit der oktatonischen Sammlung, die D, F, A enthält. | korrekt | Gemeinsame Dreiklänge: Dm, F, B° (OCT2 = C D D♯ F F♯ G♯ A B) | Präzisierung: außerdem B° gemeinsam; Am, C, G, Em liegen nicht in der Sammlung. |
| G8-a | G♯m7 über G-Dur: Halbtonabstand, ein Gemeinsamton. | korrekt | Gemeinsam: B; Reibungen G♯/G, D♯/D, F♯/G | — |
| G8-b | F♯m7 über F-Dur. | korrekt | Gemeinsam: A | — |
| G8-c | „As-Moll-Dur-Dreiklang“ über C-Sextakkord (Patton/Hospital). | unklar | Bezeichnung in der Vertiefung mehrdeutig. A♭-Dur über C6 (C E G A): Gemeinsam C; A♭-Moll über C6: Gemeinsam —. | Für die Bibliothek wird A♭-Dur über C6 verwendet und als Lesart (I) gekennzeichnet; Großterzabstand A♭–C stimmt. |
| G9-a | Fm ↔ E♭m: kein Gemeinsamton, alle Stimmen schrittweise. | korrekt | Gemeinsam: —; Grundstellung F A♭ C → E♭ G♭ B♭: [-2, -2, -2]; Parallelen: [(0, 2, 'Quinte')] | Ergänzung: In Grundstellung entsteht zwingend eine Parallelverschiebung (Mixtur, parallele Quinten). Das ist als Klangfarbe legitim; für Satz mit Gegenbewegung Umkehrungen nutzen (siehe JG-H-G9). |
| G9-b | „Beide als iv und v in B♭-Moll (bzw. ii und iii in D♭-Dur)“. | teilweise | In B♭-Moll ist E♭m = iv und Fm = v; in D♭-Dur ist E♭m = ii und Fm = iii. | Zuordnung präzisieren: Fm = v (bzw. iii), E♭m = iv (bzw. ii). Die Vertiefung nannte die Stufen in umgekehrter Reihenfolge zu „Fm↔E♭m“. |
| G10 | D♭-Moll → D-Dur: Halbtonrückung mit Aufhellung. | korrekt | D♭m = D♭ F♭(E) A♭; D = D F♯ A; Gemeinsam: —. Alle Stimmen steigen um Halbton bzw. Ganzton (E→F♯). | — |
| HS | Heartstring: Durtonika mit ♭6-Färbung (iv, iv add6). | korrekt | In C: iv = Fm (F A♭ C), iv6 = Fm6 (F A♭ C D); ♭6 = A♭, wirkt als Leitton abwärts zu G (5̂). | — |
| DS | Downstep-Modulation als Quintfallvariante (Schneller/Motazedian). | nicht prüfbar | Nur Abstract/Suchausschnitt; konkrete Schemadefinition nicht eingesehen. | In der Bibliothek als eigene Ableitung (E/H) mit expliziter Definition: Tonika → über Quintfall auf die Dur-Tonika einen Ganzton tiefer, mit Moll-Subdominante als Brücke. |
| R-7/8 | Grundlagenbericht: 7-Achtel-Ostinato kehrt im 4/4 nach 7 Takten an den Taktanfang zurück. | korrekt | kgV(7 Achtel, 8 Achtel) = 56 Achtel = 7 Takte. | — |
| R-16 | Grundlagenbericht: 16 Sechzehntel als 3+3+3+3+4. | korrekt | Summe 16. | — |
| R-11 | Vertiefung: „11/8 oder 3/4 + 5/8“ (Capricorn One, Fanquelle). | korrekt | 3/4 = 6 Achtel + 5/8 = 11 Achtel; arithmetisch identisch, Notation ungeklärt (H). | — |
| TU | Grundlagenbericht: TU schweigt „nie ganz“. | falsch | Widerspricht Vorgabe und Goldsmith-Praxis (Coma). | TU darf vollständig und lange schweigen. |
| DICHTE | Grundlagenbericht: „max. 1–2 TU-Ereignisse pro Takt“, „LF nicht öfter als alle 2 Takte“. | falsch | Starre Quote, nach Vorgabe unzulässig. | Ersetzt durch kontextabhängige Präferenzen ohne globale Obergrenze. |
| BARRY | Grundlagenbericht: Barry „beschränkt sich auf langsame Melancholie“. | falsch | Vertiefung belegt rhythmisch-jazzige Seite (The Ipcress File, Ostinati in Lücken). | Differenzierte Abgrenzung im Konsolidat. |
| LEHMAN | Lehman-Kernthesen (Default-Oktatonik, Dm↔F♯m, Dorisch-Wechsel) als N. | falsch | Nur über nicht autorisierte Kopien auffindbar; rechtmäßig nur Lage der Passagen und Heine-Paraphrase belegt. | Status Sekundärzitat; Modelle G1/G3/G6 werden als in sich schlüssige E/H-Modelle geführt. |

## 7. Quellenstatus und verbleibende Unsicherheiten

| ID | Quelle | Status |
|---|---|---|
| Q-STEIN | Michael Bryan Stein: Three Distinct Approaches to Scoring a War Film (Patton, Saving Private Ryan, 1917). Diss. UCLA 2021, eScholarship. | teilweise eingesehen (bis ca. S. 28) |
| Q-FAIR | Elizabeth Fairweather: Jerry Goldsmith and the Sonification of the Monstrous-Feminine in his Science Fiction Scores. Divergence Press 2014, DOI 10.5920/divp.2014.25. | weitgehend eingesehen (Text bricht im Alien-Teil ab) |
| Q-RICH | Mark Richards: Film Music Themes: Analysis and Corpus Study. Music Theory Online 22.1 (2016). | Ausschnitte |
| Q-MINN | Jonathan Minnick: Distant Ecologies (Diss. UC Davis 2022), Goldsmith-Kapitel. | Suchausschnitte / Zusammenfassung |
| Q-GASSI | Vincent Paul Gassi: Doktorarbeit York University 2019 zu Planet of the Apes. | Abstract |
| Q-INDR | Indrawan/Julio/Van Ness: Analyse von „Ave Satani“, Resital (ISI Yogyakarta) 2024. | teilweise eingesehen; kleinere Fachzeitschrift, eigene Transkription |
| Q-SCHN | Schneller/Motazedian: Tugging at Heartstrings: Bittersweet Harmonies in the Classic Hollywood Love Theme. Journal of Film Music 10.2 (2022), S. 7–48. | Abstract, Literaturliste, Suchausschnitt |
| Q-SCHW | Daniel Schweiger: A Conversation with Jerry Goldsmith. Soundtrack Magazine 11/42 (1992). | vollständig eingesehen (Grundlagenrecherche) |
| Q-LEHM-S | Frank Lehman: Hollywood Harmony (OUP 2018), Kernthesen zu Oktatonik, Dm↔F♯m, Kleinterzzyklen, Dorisch-Wechsel. | Sekundärzitat, rechtmäßig NICHT verifiziert |
| Q-LEHM-V | Frank Lehman: Hollywood Harmony, offizielle Verlagsvorschau (S. i–13) und Inhaltsverzeichnis. | vollständig eingesehen (nur Vorschau) |
| Q-HEINE | Erik Heine: Rezension zu Lehman, Journal of Film Music 7(2), 2019, S. 54–56, DOI 10.1558/jfm.38981. | Sekundärzitat |
| Q-MURPHY-S | Scott Murphy (über Lehman referiert): Star Trek TMP-Liebesthema, chromatische Medianten. | Sekundärzitat |
| Q-OMNI | Omni Music Publishing: Jerry Goldsmith – Total Recall, Full Orchestral Score (321 S., transkribiert von Tim Rodier), Produktseite. | Produktseite vollständig; Partitur nicht eingesehen |
| Q-OMNI-R | Verifizierte Käuferrezensionen auf der Omni-Produktseite (Total Recall). | eingesehen; Rezensionen |
| Q-CAIRNS | Cairns: Analyse des „switched backbeat“, Music Theory Online 28.1 (Hoosiers-Cues 2m1, 7m2). | Suchausschnitt |
| Q-JGO-C1 | Jerry Goldsmith Online: Rezension Capricorn One. | Fanrezension, Suchausschnitt |
| Q-ASK | askwillonline: Analyse „The Hunt“ (Planet of the Apes). | Fananalyse, Suchausschnitt |
| Q-HOLLOW | Rezensionen Hollow Man (FSM, Renovatio, Movie Wave). | Rezensionen |
| Q-RUNAWAY-R | Rezensionen und Credits Runaway (AllMusic, Filmtracks, Varèse-Deluxe-Credits); Keyboard-Interview Tom Darter 1985 nur bibliografisch. | Rezensionen; Primärinterview nicht eingesehen |
| Q-RH | Rezensionen und Produktionsangaben The Russia House. | Rezensionen |
| Q-CRICH | Michael Crichton, Coma-Liner-Notes (zitiert bei FilmFanatic.org, 2015). | Sekundärzitat |
| Q-OCALL | John O'Callaghan: Simians and Serialism (2015, erweiterte 2. Aufl. 2020). | Abstract |
| Q-MCG | McGinney: Dissertation University of North Texas 2009 (Logan's Run). | Ausschnitte |
| Q-LEHM-MTO | Frank Lehman: Hollywood Cadences. Music Theory Online 19.4 (2013). | Suchausschnitt |
| Q-REZ | Sammelposten Rezensionen (Filmtracks, MovieMusicUK, Movie Wave, mfiles u. a.) zu Poltergeist, Alien, Magic, The Other, Omen, Basic Instinct, Total Recall. | ergänzend, als Rezensionen gekennzeichnet |

**Verbleibende Unsicherheiten, die die Bibliothek betreffen:**

- Lehmans Kernthesen (Default-Oktatonik, Dm↔F♯m, Kleinterzzyklen in verschiedenen Sammlungen, Dorisch-Wechsel) sind rechtmäßig nicht verifiziert. G1, G3 und G6 gelten daher als theoretisch schlüssige E/H-Modelle. Sie sind nicht als nachgewiesene Goldsmith-Verfahren ausgewiesen.
- Konkrete Taktarten sind nur für Patton (6/8→2/4, Stein) und allgemein für Total Recall (Omni-Rezensionen) belegt. Die 11-Achtel-Periode (JG-R-009, JG-B-013, JG-S-027) bleibt Hypothese H.
- Die Patton/Hospital-Angabe „As-Moll-Dur-Dreiklang“ ist mehrdeutig. JG-H-036 verwendet die Lesart A♭-Dur (I).
- Die Downstep-Modulation ist nur aus Abstract und Suchausschnitt bekannt. JG-H-053 und JG-M-030 beruhen auf einer eigenen, explizit definierten Ableitung (E/H).
- Zur elektronischen Satztechnik in Runaway gibt es weder Partitur noch eingesehenes Interview. Das Hybrid-Material (JG-Q-010, -011, -021, JG-P-014) stützt sich auf Rezensionen (I).
- Halbverminderte Klänge, Quartenschichtungen und Cluster sind bei Goldsmith rechtmäßig nicht werkspezifisch belegt (nur allgemein bzw. Patton-Cluster). Sie sind enthalten, weil fehlende Belege kein Stilverbot bedeuten, und als H/E gekennzeichnet.
- Booklets (Intrada Alien, La-La Land Star Trek TMP, Varèse The Other u. a.) und die Total-Recall-Partitur wurden nicht eingesehen. Partiturgestützte Präzisierungen stehen aus.

## 8. Umsetzbarkeit im gemeinsamen Kompositionskern

Einstufung auf Basis der in der Auftragsbeschreibung genannten vorhandenen Kernfähigkeiten. Es wird keine zweite Engine vorausgesetzt.

| Bereich | Elemente der Bibliothek | Einstufung |
|---|---|---|
| Harmonievorlagen mit Voicing, Bass, Dauer | alle JG-H; harmonische Komponenten und Polychorde (JG-H-017, -034 bis -038) | mit vorhandenen Fähigkeiten voraussichtlich umsetzbar |
| Physisch gehaltene Oberstimmen bei wechselnder Harmonik | JG-H-028, -029, -039, -042, -052, -055; JG-M-010, -025 | vorhanden |
| Unabhängige Pedale / Drone in LB | JG-B-001, -002, -018; JG-P-004 | vorhanden |
| Unabhängige Ton- und Rhythmusperioden, lange/asymmetrische Harmonieperioden | JG-R-006 bis -013, JG-B-011 bis -014, JG-Q-003 bis -008, JG-H-076 (6-Viertel-Periode) | vorhanden |
| Motivgedächtnis, Wiederkehr, Transformation, Frage–Antwort | JG-E-001, -002, -006; JG-M-022/-023; JG-TU-008/-009/-016 | vorhanden |
| Tupfer-Echoantworten | JG-TU-007, -010; JG-R-017, -035 | vorhanden; Rollenwechsel und Großterz-Transposition siehe ERW-4 |
| Gate-Atmung, Freeze, Mutation | JG-R-024, JG-E-014 | vorhanden |
| Fester Stich Note 36 / harmonischer Stich | ST in allen Studien | vorhanden |
| Akzentmasken mit eigener Periode (ERW-3) | JG-R-002, -005, -014 bis -016, -028; JG-Q-010, -011, -016 | durch begrenzte Erweiterung des Kerns umsetzbar (Velocity-/Auslassungsmaske je Rhythmusvorlage) |
| Autorisierungsdeklaration F/U (ERW-1) | alle Vorlagen mit „Autorisiert“; Drone, Liegeton, Cluster, Fremdschicht | durch begrenzte Erweiterung umsetzbar (Kontext erhält Liste {Tonklasse, Grund, Zeitspanne}) |
| Superpositionsregel (ERW-2) | JG-H-034 bis -038, JG-Q-022, JG-P-002, JG-E-015 | durch begrenzte Erweiterung umsetzbar |
| Echo mit Transformationswahl und Rollenwechsel (ERW-4) | JG-P-007, JG-E-011, JG-M-007/-016/-029 | durch begrenzte Erweiterung umsetzbar |
| Zustandsgedächtnis für Rückkehr/Verschmelzung (ERW-5) | JG-E-010, -013 | durch begrenzte Erweiterung umsetzbar |
| Geordnete Reihe + Langzeit-Transposition (NEU-1) | JG-Q-003 bis -005, JG-H-070 bis -072, JG-M-019, JG-E-003, JG-P-005 | neu, aber klein (Ordnungsliste + Transpositionsparameter mit Pausen-Auslöser) |
| Additive Einsatzstaffelung (NEU-2) | JG-H-046 bis -048, JG-P-017 | neu, aber klein (Einsatzliste je Ton, Töne bleiben liegen) |
| Seltene Liegetonhebung (NEU-3) | JG-H-030, -031, JG-B-002, JG-M-010, JG-E-004 | neu, aber klein (Einzelereignis mit Mindestabstand, nicht periodisch) |
| Kontraktion/Extension einer Ostinatoperiode | JG-R-026, -027, JG-B-026, JG-Q-017, -018, JG-E-007 | noch nicht eindeutig spezifiziert: Auslöser (zufällig vs. phrasengebunden) und Rückkehrverhalten festlegen |
| Schichtrotation nach Patton-Prinzip | JG-P-001, JG-E-012, JG-S-015 | vorhanden (Schichtrotation); Gewichtungslogik noch nicht eindeutig spezifiziert |
| Triller, Glissandi, Pitch-Bend, Flageoletts, col legno, Echoplex-Klang, Blaster Beam, Chorklang | bewusst nicht als MIDI-Ersatz enthalten | instrumenten-/klangabhängig – zurückzustellen bzw. der externen Instrumentierung überlassen |
| Mixturwirkung (Parallelführung) | JG-H-040, -042, -066, -068, -073 | umsetzbar; Klangwirkung stark instrumentierungsabhängig (Hörprüfung) |

## 9. Technische Anforderungen (Präzisierung für Codex)

- **ERW-1 Autorisierung im harmonischen Kontext:** Datenfeld `authorized: [{pc, reason, from_tick, to_tick}]`. Drone/Pedal, Liegeton, Fremdschicht, Cluster und unaufgelöste Tupfer erzeugen Einträge automatisch. Die Tonabsicht F gilt bei Gründen wie Orgelpunkt/Liegeton/Fremdton, U bei Fremdschicht/Cluster/unaufgelöst. Ein Ton ohne Eintrag und außerhalb von Klang und Tonvorrat ist unzulässig.
- **ERW-2 Superposition:** Basisschicht (LF/LB) + Fremdschicht (KF/AR/GS/TU) mit Parameter `offset_semitones ∈ {+1, −1, +4, −4}` und Qualität der Fremdschicht (m7, Moll-/Durdreiklang, Quinte). Ein-/Ausblenden nur an Phrasengrenzen oder pulslos; höchstens eine Fremdschicht als Präferenz.
- **ERW-3 Akzentmasken:** Rhythmusvorlage = `{period_ticks, events:[{on, dur, vel}]}`. Die Vorlage startet bei Harmoniewechsel nicht neu; Phase = (Startposition) mod Periode. Die Tonhöhenauflösung erfolgt pro Anschlag gegen den aktuell gültigen Kontext.
- **ERW-4 Echo:** `echo(source_events, delay_ticks, target_role, transform ∈ {octave(±12), diminution(factor), transpose(+4), fragment(n), none}, vel_factor)`. Jede verzögerte Note wird gegen den Kontext zum Erklingenszeitpunkt geprüft: Ist sie dort nicht A/T/V, wird sie auf den nächsten gültigen Ton projiziert, als Großterz-Fremdtransposition (U) deklariert oder ausgelassen.
- **ERW-5 Zustandsgedächtnis:** Speichert {aktive Rollen, Harmonievorlage, Motiv-IDs, Schichtmodell} je Phrase; Rückkehrwahrscheinlichkeit steigt mit dem Abstand, ohne feste Intervalle.
- **NEU-1 Reihenordnung:** Vorlage mit geordneter Tonklassenliste; erlaubte Operationen sind Transposition und Umkehrung, Permutation ist ausgeschlossen. Die Transposition wird nur nach einer Pause/Ausdünnung derselben Rolle von mindestens 4 Takten wirksam.
- **NEU-2 Additive Staffelung:** Harmonievorlage mit `stagger: additive`: Jeder Klangschritt fügt Töne hinzu, vorhandene Töne laufen ohne neues Note-on weiter.
- **NEU-3 Liegetonhebung:** Ereignis `raise(+1)` für eine liegende Note (LF/GS/LB): Mindestdauer davor 8 Schläge, nicht periodisch, Anzahl je Zustand begrenzt (Präferenz 1–3). Der Zielton muss im Kontext autorisiert sein.

## 10. Bekannte Grenzen

- Die Studien wurden mit einem Referenz-Kompositionsskript erzeugt, das nur der Datenerzeugung dient. Sie zeigen Kombinationsmöglichkeiten und sind keine Vorgabe für das Laufzeitverhalten der Engine.
- Velocity-Werte sind relativ zu verstehen; die endgültige Lautheit hängt von der externen Instrumentierung ab.
- Die XYZ-Eignungsbereiche der Vorlagen sind Gestaltungsentscheidungen (E) und nicht aus Quellen abgeleitet.
- Die harmonische Prüfung ist regelbasiert (A/T/V/F/U). Sie garantiert harmonische Zulässigkeit, aber keine musikalische Qualität; die bewertet erst die Hörprüfung.

*Ende des Prüfberichts.*
