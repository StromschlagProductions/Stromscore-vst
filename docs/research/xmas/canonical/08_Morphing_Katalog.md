# 08 · Morphing-Katalog X-MAS

26 Familien (davon 8 ausdrücklich geforderte), 5 Intensitätsleitern, 8 Rhythmus-Morphs, berechnete Nachbarschaften aller Modelle.

## Regeln

- **Zwischenzustände sind optional.** Jede Familie enthält den berechneten **Direktsprung** vom Start- zum Zielklang. Der Anwender kann jederzeit springen, umkehren oder abbrechen – es gibt keine Pflichtsequenz.
- **Gemeinsame Töne klingen physisch weiter** (gleiche Tonhöhe in derselben Stimme). Hinzukommende Farbtöne setzen als neue Stimme ein, statt eine liegende Stimme zu verdrängen.
- **Rhythmus:** Phasenerhalt statt Warten auf das Zyklusende (siehe 04).
- **Ungeeignete Nachbarschaften:** regulärer Wechsel an der nächsten Akkord- bzw. Taktgrenze, ohne erzwungene Zwischenharmonie und ohne Pause.
- Alles funktioniert bei **UNRUHE 0**.
- Alle Angaben (gehalten, bewegt, endet, setzt ein, gemeinsame Tonklassen) sind aus den tatsächlichen Tonhöhen berechnet und werden von `pruefe_export.py` aus den Exportdateien erneut nachgerechnet.

## Übersicht

| ID | Name | von | nach | Zustände (in C) | Direktsprung: gehalten | Plausibilität |
|---|---|---|---|---|---|---|
| XF01 | Melancholie → Geborgenheit ★ | H03 Leere Straße | H14 Kerzenlicht | Cm(add9) → Cadd9 | D, G, C | sehr hoch |
| XF02 | Mystik → Weihnachtszauber ★ | H22 Eulenruf | H28 Glanzschleife | A♭ → A♭maj7 | C, A♭, C, E♭ | hoch |
| XF03 | Einsamkeit → Hoffnung ★ | H06 Einsame Laterne | H46 Heimkehr | C5 → Csus2 → Cadd9 | C, G, G | sehr hoch |
| XF04 | Spieluhr → orchestrales Scherzo ★ | H10 Funkelnder Stern | H36 Familien-Scherzo | Cadd9 → C | G, E, C | hoch |
| XF05 | Pastorale Ruhe → lyrische Bewegung ★ | H11 Schneefeld | H33 Standardbogen | C6/9 → Cmaj7 → C7 | C, G, E | hoch |
| XF06 | Ruhige Wärme → große Festlichkeit ★ | H16 Amen-Heimat | H48 Festliche Ankunft | C → A♭ → B♭ → C | G, C, E, G | hoch |
| XF07 | Bedrohung → Rettung ★ | H25 Einbrecher-Schleichen | H44 Rettung | A♭ → B♭ → C | C, C | sehr hoch |
| XF08 | Nostalgie → emotionale Heimkehr ★ | H32 Goldene Leinwand | H46 Heimkehr | Dm7 → Dø7 → G7 → Cadd9 | C, D | sehr hoch |
| XF09 | Wintermärchen → Spuk | H21 Wintermärchen | H24 Schleichende Celesta | Cm → Cm(maj7) → Cm7 | E♭, G, C, G | hoch |
| XF10 | Magische Nacht → Sternenkette | H07 Magische Nacht | H09 Sternenkette | A♭/C → E/C | A♭ | hoch |
| XF11 | Kerzenlicht → Moll-Plagal-Seufzer | H14 Kerzenlicht | H17 Moll-Plagal-Seufzer | Cadd9 → F → Fm | C | hoch |
| XF12 | Schneestille → Magische Nacht | H01 Schneestille | H07 Magische Nacht | Csus2 → Cadd9 | C, G, D, G | sehr hoch |
| XF13 | Frostlinie → Kirchenlicht | H04 Frostlinie | H18 Kirchenlicht | Cm6 → Fm/A♭ → C/G | G, C | mittel |
| XF14 | Wunderwende → Sternenwunder | H29 Wunderwende | H45 Sternenwunder | G7 → A♭maj7 → A♭ | – | hoch |
| XF15 | Dominantpedal → Festlichkeit | H43 Wunder über der Dominante | H49 Carol-Tutti | C/G → G7 → C | G, E, G, C | sehr hoch |
| XF16 | Scherzo → Abenteuer | H36 Familien-Scherzo | H42 Kindliches Abenteuer | C → E♭ → B♭ | – | hoch |
| XF17 | Abenteuer → Wintersturm | H42 Kindliches Abenteuer | H38 Wintersturm | C → Cm → B♭ → A♭ | C | hoch |
| XF18 | Wintersturm → Rettung | H38 Wintersturm | H44 Rettung | A♭ → B♭ → C | C | sehr hoch |
| XF19 | Nachtzug → festliche Ankunft | H41 Nachtzug | H48 Festliche Ankunft | A♭/C → B♭/C → C | C, C | hoch |
| XF20 | Bittersüß → Heimkehr | H31 Bittersüßer Stich | H46 Heimkehr | F → Fm → C/G → Gsus4 → G7 | F | hoch |
| XF21 | Mondglanz → Kerzenlicht | H08 Mondglanz | H14 Kerzenlicht | D/C → Cmaj7 → C6 | A, A | sehr hoch |
| XF22 | Tin-Pan-Wärme → Zauberwalzer | H35 Tin-Pan-Wärme | H27 Zauberwalzer | G7 → C → E♭ | G | hoch |
| XF23 | Gefrorener See → Nordlicht | H02 Gefrorener See | H23 Nordlicht | Cm(add9) → Cm → A♭m | E♭ | hoch |
| XF24 | Kaminzimmer → Vorfreude | H19 Kaminzimmer-Kreis | H34 Schritt ins Licht | G7 → C → C♯°7 | G | hoch |
| XF25 | Heimkehr → Hymnenbass | H46 Heimkehr | H47 Hymnenbass | G7 → C → G/B | B, D, G | sehr hoch |
| XF26 | Stilles Zuhause → Spukhaus (dunkle Nachbarschaft) | H15 Stilles Zuhause | H24 Schleichende Celesta | Fm/C → Cm → Cm(maj7) | C | mittel |

★ = ausdrücklich geforderte Beziehung.

### XF01 · Melancholie → Geborgenheit

- **Ausgang:** H03 Leere Straße, Akkord 4 · **Ziel:** H14 Kerzenlicht, Akkord 3
- **Typ:** Moll → Dur mit None-Polster · Pedal C

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:madd9` | Cm(add9) | 8 | 36 (C) ‖ 50 55 60 63  [D G C E♭] |
| `0:add9` | Cadd9 | 8 | 36 (C) ‖ 50 55 60 64  [D G C E] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Cm(add9) → Cadd9 | D, G, C | E♭→E (+1) | – | – | C, D, G | liegt |

- **Direktsprung** Cm(add9) → Cadd9: gehalten D, G, C · bewegt E♭→E (+1)
- **Kommentar:** Nur die Terz steigt (E♭ → E); Grundton, None und Quinte klingen weiter. Pedal C bleibt.
- **Rhythmische Entwicklung:** R01 Atemfläche bleibt → R14 Klavier-Arpeggio blendet ein
- **Motivisch / textural:** M27 Einsame Solostimme → M07 Kerzenlicht-Melodie (gleicher Anfangston-Bereich)
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### XF02 · Mystik → Weihnachtszauber

- **Ausgang:** H22 Eulenruf, Akkord 4 · **Ziel:** H28 Glanzschleife, Akkord 2
- **Typ:** Farbton hinzufügen

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `8:M` | A♭ | 4 | 32 (A♭) ‖ 48 56 60 63  [C A♭ C E♭] |
| `8:maj7` | A♭maj7 | 4 | 32 (A♭) ‖ 48 56 60 63 67  [C A♭ C E♭ G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | A♭ → A♭maj7 | C, A♭, C, E♭ | – | – | G | C, E♭, A♭ | liegt |

- **Direktsprung** A♭ → A♭maj7: gehalten C, A♭, C, E♭ · bewegt – · setzt ein G
- **Kommentar:** Der dunkle A♭-Dreiklang erhält die große Septime G und wird zur Glanzfarbe; keine Stimme springt.
- **Rhythmische Entwicklung:** R01 Atemfläche → R23 Schneller Walzer im Triolenraster
- **Motivisch / textural:** M19 Eulenruf → M18 Walzerzauber (3/4-Zyklus) (Fragment, dann Walzer)
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### XF03 · Einsamkeit → Hoffnung

- **Ausgang:** H06 Einsame Laterne, Akkord 4 · **Ziel:** H46 Heimkehr, Akkord 1
- **Typ:** terzlos → ausformuliert

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:5` | C5 | 8 | 36 (C) ‖ 48 55 60 67  [C G C G] |
| `0:sus2` | Csus2 | 4 | 36 (C) ‖ 48 50 55 60 67  [C D G C G] |
| `0:add9` | Cadd9 | 4 | 36 (C) ‖ 48 50 52 55 60 67  [C D E G C G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | C5 → Csus2 | C, G, C, G | – | – | D | C, G | liegt |
| 2 | Csus2 → Cadd9 | C, D, G, C, G | – | – | E | C, D, G | liegt |

- **Direktsprung** C5 → Cadd9: gehalten C, G, G · bewegt C→D (+2) · setzt ein E
- **Kommentar:** Aus der leeren Quinte wächst erst die None, dann die große Terz.
- **Rhythmische Entwicklung:** R06 Stille Glocke → R14 Klavier-Arpeggio
- **Motivisch / textural:** M28 Einsame Frage → M29 Antwort der Hoffnung (Call-and-Response)
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### XF04 · Spieluhr → orchestrales Scherzo

- **Ausgang:** H10 Funkelnder Stern, Akkord 4 · **Ziel:** H36 Familien-Scherzo, Akkord 1
- **Typ:** Textur- und Rhythmuswechsel bei gemeinsamer Tonika

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:add9` | Cadd9 | 4 | 36 (C) ‖ 55 62 64 72  [G D E C] |
| `0:M` | C | 4 | 36 (C) ‖ 55 60 64 72  [G C E C] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Cadd9 → C | G, E, C | D→C (-2) | – | – | C, E, G | liegt |

- **Direktsprung** Cadd9 → C: gehalten G, E, C · bewegt D→C (-2)
- **Kommentar:** Harmonisch fast identisch (None fällt in den Grundton); die Verwandlung geschieht in Register, Artikulation und Rhythmus.
- **Rhythmische Entwicklung:** R08 Spieluhr-Ostinato → R11 Celesta-Figur → R19 Scherzo-Holz
- **Motivisch / textural:** M01 Schneeflocke → M23 Kichern (Diminution, Oktav-Echo)
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### XF05 · Pastorale Ruhe → lyrische Bewegung

- **Ausgang:** H11 Schneefeld, Akkord 4 · **Ziel:** H33 Standardbogen, Akkord 2
- **Typ:** Farbtonwanderung über gleichem Grundton

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:69` | C6/9 | 8 | 36 (C) ‖ 48 67 74 76 81  [C G D E A] |
| `0:maj7` | Cmaj7 | 4 | 36 (C) ‖ 48 67 72 76 83  [C G C E B] |
| `0:7` | C7 | 4 | 36 (C) ‖ 48 67 72 76 82  [C G C E B♭] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | C6/9 → Cmaj7 | C, G, E | D→C (-2), A→B (+2) | – | – | C, E, G | liegt |
| 2 | Cmaj7 → C7 | C, G, C, E | B→B♭ (-1) | – | – | C, E, G | liegt |

- **Direktsprung** C6/9 → C7: gehalten C, G, E · bewegt D→C (-2), A→B♭ (+1)
- **Kommentar:** Sexte und None weichen der großen Septime (A → B, D → C), dann sinkt diese zur kleinen (B → B♭); Grundton, Terz und Quinte klingen weiter.
- **Rhythmische Entwicklung:** R33 Pastoraler Bass → R14 Klavier-Arpeggio
- **Motivisch / textural:** M31 Weite (pentatonisch) → M07 Kerzenlicht-Melodie
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### XF06 · Ruhige Wärme → große Festlichkeit

- **Ausgang:** H16 Amen-Heimat, Akkord 3 · **Ziel:** H48 Festliche Ankunft, Akkord 1
- **Typ:** modale Kadenz, Lage öffnen

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:M` | C | 4 | 36 (C) ‖ 55 60 64 67  [G C E G] |
| `8:M` | A♭ | 2 | 32 (A♭) ‖ 56 60 63 68  [A♭ C E♭ A♭] |
| `10:M` | B♭ | 2 | 34 (B♭) ‖ 58 62 65 70  [B♭ D F B♭] |
| `0:M` | C | 4 | 36 (C) ‖ 60 64 67 72  [C E G C] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | C → A♭ | C | G→A♭ (+1), E→E♭ (-1), G→A♭ (+1) | – | – | C | C→A♭ |
| 2 | A♭ → B♭ | – | A♭→B♭ (+2), C→D (+2), E♭→F (+2), A♭→B♭ (+2) | – | – | – | A♭→B♭ |
| 3 | B♭ → C | – | B♭→C (+2), D→E (+2), F→G (+2), B♭→C (+2) | – | – | – | B♭→C |

- **Direktsprung** C → C: gehalten G, C, E, G · bewegt –
- **Kommentar:** Dieselbe Tonika; ♭VI–♭VII als festlicher Anlauf, die Schichten kommen additiv hinzu.
- **Rhythmische Entwicklung:** R31 Choral-Puls → R29 Festliche Steigerung → R28 Festliche Glocken
- **Motivisch / textural:** M12 Hymnischer Schritt → M15 Festfanfare (instrumentaler Aufbau O08)
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### XF07 · Bedrohung → Rettung

- **Ausgang:** H25 Einbrecher-Schleichen, Akkord 5 · **Ziel:** H44 Rettung, Akkord 4
- **Typ:** Endungstausch (Moll → Dur)

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `8:M` | A♭ | 4 | 32 (A♭) ‖ 48 51 56 60  [C E♭ A♭ C] |
| `10:M` | B♭ | 4 | 34 (B♭) ‖ 46 53 58 62  [B♭ F B♭ D] |
| `0:M` | C | 8 | 36 (C) ‖ 48 55 60 64  [C G C E] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | A♭ → B♭ | – | C→B♭ (-2), E♭→F (+2), A♭→B♭ (+2), C→D (+2) | – | – | – | A♭→B♭ |
| 2 | B♭ → C | – | B♭→C (+2), F→G (+2), B♭→C (+2), D→E (+2) | – | – | – | B♭→C |

- **Direktsprung** A♭ → C: gehalten C, C · bewegt E♭→E (+1), A♭→G (-1)
- **Kommentar:** Der äolische Anlauf ♭VI–♭VII landet auf Dur statt auf Moll – der Umschwung in einem Akkord.
- **Rhythmische Entwicklung:** R17 Pizzicato-Schleichen → R30 Heroischer Auftakt
- **Motivisch / textural:** M21 Schleichmotiv → M30 Vorfreude-Auftakt (Endung „jubel“)
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### XF08 · Nostalgie → emotionale Heimkehr

- **Ausgang:** H32 Goldene Leinwand, Akkord 1 · **Ziel:** H46 Heimkehr, Akkord 1
- **Typ:** retrospektive Kadenz

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `2:m7` | Dm7 | 4 | 38 (D) ‖ 57 60 62 65 69  [A C D F A] |
| `2:ø7` | Dø7 | 4 | 38 (D) ‖ 56 60 62 65 68  [A♭ C D F A♭] |
| `7:7` | G7 | 4 | 31 (G) ‖ 55 59 62 65 67  [G B D F G] |
| `0:add9` | Cadd9 | 4 | 36 (C) ‖ 55 60 62 64 67  [G C D E G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Dm7 → Dø7 | C, D, F | A→A♭ (-1), A→A♭ (-1) | – | – | C, D, F | liegt |
| 2 | Dø7 → G7 | D, F | A♭→G (-1), C→B (-1), A♭→G (-1) | – | – | D, F | D→G |
| 3 | G7 → Cadd9 | G, D, G | B→C (+1), F→E (-1) | – | – | D, G | G→C |

- **Direktsprung** Dm7 → Cadd9: gehalten C, D · bewegt A→G (-2), F→E (-1), A→G (-2)
- **Kommentar:** Dm⁷ trübt sich zu Dø⁷, G⁷ löst in Cadd9: Rückblick wird Ankunft.
- **Rhythmische Entwicklung:** R14 Klavier-Arpeggio → R31 Choral-Puls
- **Motivisch / textural:** M09 Bittersüße Wendung → M14 Heimkehr-Bogen
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### XF09 · Wintermärchen → Spuk

- **Ausgang:** H21 Wintermärchen, Akkord 1 · **Ziel:** H24 Schleichende Celesta, Akkord 3
- **Typ:** chromatische Innenstimme

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:m` | Cm | 4 | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| `0:mMaj7` | Cm(maj7) | 4 | 36 (C) ‖ 47 51 55 60 67  [B E♭ G C G] |
| `0:m7` | Cm7 | 4 | 36 (C) ‖ 46 51 55 60 67  [B♭ E♭ G C G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Cm → Cm(maj7) | E♭, G, C, G | – | – | B | C, E♭, G | liegt |
| 2 | Cm(maj7) → Cm7 | E♭, G, C, G | B→B♭ (-1) | – | – | C, E♭, G | liegt |

- **Direktsprung** Cm → Cm7: gehalten E♭, G, C, G · bewegt – · setzt ein B♭
- **Kommentar:** Die Moll-Tonika bleibt; die große Septime B setzt als neue Stimme ein und sinkt dann nach B♭.
- **Rhythmische Entwicklung:** R22 Walzer (3/4-Zyklus über 4/4) → R17 Pizzicato-Schleichen
- **Motivisch / textural:** M20 Märchenbeginn → M21 Schleichmotiv
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### XF10 · Magische Nacht → Sternenkette

- **Ausgang:** H07 Magische Nacht, Akkord 2 · **Ziel:** H09 Sternenkette, Akkord 3
- **Typ:** Großterz-Mediante über Pedal · Pedal C

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `8:M/0` | A♭/C | 8 | 36 (C) ‖ 51 56 60 63  [E♭ A♭ C E♭] |
| `4:M/0` | E/C | 8 | 36 (C) ‖ 52 56 59 64  [E A♭ B E] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | A♭/C → E/C | A♭ | E♭→E (+1), C→B (-1), E♭→E (+1) | – | – | A♭ | liegt |

- **Direktsprung** A♭/C → E/C: gehalten A♭ · bewegt E♭→E (+1), C→B (-1), E♭→E (+1)
- **Kommentar:** A♭ und G♯ sind derselbe Ton und bleiben liegen; C → B und E♭ → E im Halbtonschritt.
- **Rhythmische Entwicklung:** R09 Spieluhr gegen den Takt (3er-Zyklus) → R15 Harfen-Triolen
- **Motivisch / textural:** M04 Funkeln → M16 Lydisches Staunen
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### XF11 · Kerzenlicht → Moll-Plagal-Seufzer

- **Ausgang:** H14 Kerzenlicht, Akkord 3 · **Ziel:** H17 Moll-Plagal-Seufzer, Akkord 3
- **Typ:** Moll-Plagal

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:add9` | Cadd9 | 4 | 36 (C) ‖ 50 52 55 60 67  [D E G C G] |
| `5:M` | F | 4 | 41 (F) ‖ 48 53 57 60 65  [C F A C F] |
| `5:m` | Fm | 4 | 41 (F) ‖ 48 53 56 60 65  [C F A♭ C F] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Cadd9 → F | C | D→C (-2), E→F (+1), G→A (+2), G→F (-2) | – | – | C | C→F |
| 2 | F → Fm | C, F, C, F | A→A♭ (-1) | – | – | C, F | liegt |

- **Direktsprung** Cadd9 → Fm: gehalten C · bewegt D→C (-2), E→F (+1), G→A♭ (+1), G→F (-2)
- **Kommentar:** Von der Tonika zur IV; beim Wechsel zu deren Moll-Variante trübt sich genau ein Ton (A → A♭).
- **Rhythmische Entwicklung:** R01 Atemfläche → R14 Klavier-Arpeggio
- **Motivisch / textural:** M07 Kerzenlicht-Melodie (Endung „getruebt“)
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### XF12 · Schneestille → Magische Nacht

- **Ausgang:** H01 Schneestille, Akkord 2 · **Ziel:** H07 Magische Nacht, Akkord 1
- **Typ:** Farbton hinzufügen · Pedal C

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:sus2` | Csus2 | 8 | 36 (C) ‖ 48 55 62 67  [C G D G] |
| `0:add9` | Cadd9 | 8 | 36 (C) ‖ 48 55 62 64 67  [C G D E G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Csus2 → Cadd9 | C, G, D, G | – | – | E | C, D, G | liegt |

- **Direktsprung** Csus2 → Cadd9: gehalten C, G, D, G · bewegt – · setzt ein E
- **Kommentar:** Die Terz kommt zum Sekundklang hinzu; die Stille wird zur magischen Nacht.
- **Rhythmische Entwicklung:** R01 Atemfläche → R09 Spieluhr gegen den Takt (3er-Zyklus)
- **Motivisch / textural:** M27 Einsame Solostimme → M04 Funkeln
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### XF13 · Frostlinie → Kirchenlicht

- **Ausgang:** H04 Frostlinie, Akkord 4 · **Ziel:** H18 Kirchenlicht, Akkord 3
- **Typ:** Moll-Sextklang → iv⁶ → I⁶₄

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:m6` | Cm6 | 8 | 36 (C) ‖ 45 55 60 63  [A G C E♭] |
| `5:m/8` | Fm/A♭ | 4 | 32 (A♭) ‖ 44 53 60 65  [A♭ F C F] |
| `0:M/7` | C/G | 4 | 31 (G) ‖ 43 52 60 67  [G E C G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Cm6 → Fm/A♭ | C | A→A♭ (-1), G→F (-2), E♭→F (+2) | – | – | C | C→A♭ |
| 2 | Fm/A♭ → C/G | C | A♭→G (-1), F→E (-1), F→G (+2) | – | – | C | A♭→G |

- **Direktsprung** Cm6 → C/G: gehalten G, C · bewegt A→G (-2), E♭→E (+1)
- **Kommentar:** C bleibt liegen, A sinkt nach A♭ (Moll-Subdominante), danach öffnet sich über I⁶₄ der Choral.
- **Rhythmische Entwicklung:** R13 Lyrische Welle → R31 Choral-Puls
- **Motivisch / textural:** M10 Seufzer-Gegenstimme → M13 Carol-Zeile
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** mittel · **Stufe:** A – Grundmaterial

### XF14 · Wunderwende → Sternenwunder

- **Ausgang:** H29 Wunderwende, Akkord 3 · **Ziel:** H45 Sternenwunder, Akkord 3
- **Typ:** umgelenkte Kadenz → Mediante

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `7:7` | G7 | 4 | 31 (G) ‖ 50 53 59 67  [D F B G] |
| `8:maj7` | A♭maj7 | 4 | 32 (A♭) ‖ 51 55 60 68  [E♭ G C A♭] |
| `8:M` | A♭ | 4 | 32 (A♭) ‖ 51 56 60 68  [E♭ A♭ C A♭] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | G7 → A♭maj7 | – | D→E♭ (+1), F→G (+2), B→C (+1), G→A♭ (+1) | – | – | G | G→A♭ |
| 2 | A♭maj7 → A♭ | E♭, C, A♭ | G→A♭ (+1) | – | – | C, E♭, A♭ | liegt |

- **Direktsprung** G7 → A♭: gehalten – · bewegt D→E♭ (+1), F→A♭ (+3), B→C (+1), G→A♭ (+1)
- **Kommentar:** G⁷ wird nach A♭ umgelenkt; das maj7 fällt weg und A♭ wird zum Glied der Medianten-Kette.
- **Rhythmische Entwicklung:** R15 Harfen-Triolen → R28 Festliche Glocken
- **Motivisch / textural:** M18 Walzerzauber (3/4-Zyklus) → M17 Wunder-Aufstieg
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### XF15 · Dominantpedal → Festlichkeit

- **Ausgang:** H43 Wunder über der Dominante, Akkord 4 · **Ziel:** H49 Carol-Tutti, Akkord 1
- **Typ:** Auflösung des Dominantpedals

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:M/7` | C/G | 4 | 31 (G) ‖ 55 64 67 72  [G E G C] |
| `7:7` | G7 | 4 | 31 (G) ‖ 55 62 65 67 71  [G D F G B] |
| `0:M` | C | 4 | 36 (C) ‖ 55 60 64 67 72  [G C E G C] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | C/G → G7 | G, G | E→F (+1), C→B (-1) | – | D | G | liegt |
| 2 | G7 → C | G, G | D→C (-2), F→E (-1), B→C (+1) | – | – | G | G→C |

- **Direktsprung** C/G → C: gehalten G, E, G, C · bewegt –
- **Kommentar:** I⁶₄ – V⁷ – I: die aufgebaute Spannung löst sich in den Choral.
- **Rhythmische Entwicklung:** R29 Festliche Steigerung → R31 Choral-Puls
- **Motivisch / textural:** M12 Hymnischer Schritt (Endung „halbschluss“ → Grundform)
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### XF16 · Scherzo → Abenteuer

- **Ausgang:** H36 Familien-Scherzo, Akkord 1 · **Ziel:** H42 Kindliches Abenteuer, Akkord 3
- **Typ:** modale Färbung

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:M` | C | 2 | 36 (C) ‖ 48 55 60 64  [C G C E] |
| `3:M` | E♭ | 2 | 39 (E♭) ‖ 46 55 58 63  [B♭ G B♭ E♭] |
| `10:M` | B♭ | 4 | 34 (B♭) ‖ 46 53 58 62  [B♭ F B♭ D] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | C → E♭ | G | C→B♭ (-2), C→B♭ (-2), E→E♭ (-1) | – | – | G | C→E♭ |
| 2 | E♭ → B♭ | B♭, B♭ | G→F (-2), E♭→D (-1) | – | – | B♭ | E♭→B♭ |

- **Direktsprung** C → B♭: gehalten – · bewegt C→B♭ (-2), G→F (-2), C→D (+2), E→F (+1)
- **Kommentar:** Die Dur-Tonika öffnet sich zu ♭III und ♭VII: aus Trubel wird Abenteuer.
- **Rhythmische Entwicklung:** R19 Scherzo-Holz → R27 Schlittengalopp
- **Motivisch / textural:** M23 Kichern → M24 Abenteuerruf
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### XF17 · Abenteuer → Wintersturm

- **Ausgang:** H42 Kindliches Abenteuer, Akkord 1 · **Ziel:** H38 Wintersturm, Akkord 3
- **Typ:** Dur → Moll (P), äolische Kette

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:M` | C | 2 | 36 (C) ‖ 52 55 60 67  [E G C G] |
| `0:m` | Cm | 2 | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| `10:M` | B♭ | 2 | 34 (B♭) ‖ 50 53 58 65  [D F B♭ F] |
| `8:M` | A♭ | 2 | 32 (A♭) ‖ 48 51 56 63  [C E♭ A♭ E♭] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | C → Cm | G, C, G | E→E♭ (-1) | – | – | C, G | liegt |
| 2 | Cm → B♭ | – | E♭→D (-1), G→F (-2), C→B♭ (-2), G→F (-2) | – | – | – | C→B♭ |
| 3 | B♭ → A♭ | – | D→C (-2), F→E♭ (-2), B♭→A♭ (-2), F→E♭ (-2) | – | – | – | B♭→A♭ |

- **Direktsprung** C → A♭: gehalten C · bewegt E→E♭ (-1), G→A♭ (+1), G→A♭ (+1)
- **Kommentar:** Nur die Terz kippt (E → E♭), dann fällt der Bass in den Sturm.
- **Rhythmische Entwicklung:** R27 Schlittengalopp → R36 Sturmwirbel
- **Motivisch / textural:** M24 Abenteuerruf → M25 Sturmmotiv
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### XF18 · Wintersturm → Rettung

- **Ausgang:** H38 Wintersturm, Akkord 3 · **Ziel:** H44 Rettung, Akkord 4
- **Typ:** äolischer Anlauf → Dur

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `8:M` | A♭ | 2 | 32 (A♭) ‖ 44 51 60 63  [A♭ E♭ C E♭] |
| `10:M` | B♭ | 2 | 34 (B♭) ‖ 46 50 58 65  [B♭ D B♭ F] |
| `0:M` | C | 4 | 36 (C) ‖ 48 52 60 67  [C E C G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | A♭ → B♭ | – | A♭→B♭ (+2), E♭→D (-1), C→B♭ (-2), E♭→F (+2) | – | – | – | A♭→B♭ |
| 2 | B♭ → C | – | B♭→C (+2), D→E (+2), B♭→C (+2), F→G (+2) | – | – | – | B♭→C |

- **Direktsprung** A♭ → C: gehalten C · bewegt A♭→G (-1), E♭→E (+1), E♭→E (+1)
- **Kommentar:** Derselbe Anlauf ♭VI–♭VII wie im Sturm, aber die Tonika erscheint in Dur.
- **Rhythmische Entwicklung:** R36 Sturmwirbel → R30 Heroischer Auftakt
- **Motivisch / textural:** M25 Sturmmotiv → M30 Vorfreude-Auftakt
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### XF19 · Nachtzug → festliche Ankunft

- **Ausgang:** H41 Nachtzug, Akkord 3 · **Ziel:** H48 Festliche Ankunft, Akkord 1
- **Typ:** Pedal löst sich

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `8:M/0` | A♭/C | 4 | 36 (C) ‖ 48 56 60 63  [C A♭ C E♭] |
| `10:M/0` | B♭/C | 4 | 36 (C) ‖ 46 58 62 65  [B♭ B♭ D F] |
| `0:M` | C | 4 | 36 (C) ‖ 48 60 64 67  [C C E G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | A♭/C → B♭/C | – | C→B♭ (-2), A♭→B♭ (+2), C→D (+2), E♭→F (+2) | – | – | – | liegt |
| 2 | B♭/C → C | – | B♭→C (+2), B♭→C (+2), D→E (+2), F→G (+2) | – | – | – | liegt |

- **Direktsprung** A♭/C → C: gehalten C, C · bewegt A♭→G (-1), E♭→E (+1)
- **Kommentar:** Die äolischen Stufen über dem Pedal münden in die Dur-Tonika; das Ostinato wird zum Glockenjubel.
- **Rhythmische Entwicklung:** R34 Lokomotiv-Ostinato → R28 Festliche Glocken
- **Motivisch / textural:** M24 Abenteuerruf → M15 Festfanfare
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### XF20 · Bittersüß → Heimkehr

- **Ausgang:** H31 Bittersüßer Stich, Akkord 4 · **Ziel:** H46 Heimkehr, Akkord 8
- **Typ:** Moll-Plagal → Kadenz

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `5:M` | F | 2 | 29 (F) ‖ 45 57 60 65  [A A C F] |
| `5:m` | Fm | 2 | 29 (F) ‖ 48 56 60 65  [C A♭ C F] |
| `0:M/7` | C/G | 4 | 31 (G) ‖ 48 55 60 64  [C G C E] |
| `7:sus4` | Gsus4 | 2 | 31 (G) ‖ 48 55 60 62  [C G C D] |
| `7:7` | G7 | 2 | 31 (G) ‖ 50 53 55 59 62  [D F G B D] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | F → Fm | C, F | A→C (+3), A→A♭ (-1) | – | – | C, F | liegt |
| 2 | Fm → C/G | C, C | A♭→G (-1), F→E (-1) | – | – | C | F→G |
| 3 | C/G → Gsus4 | C, G, C | E→D (-2) | – | – | C, G | liegt |
| 4 | Gsus4 → G7 | G, D | C→D (+2), C→B (-1) | – | F | D, G | liegt |

- **Direktsprung** F → G7: gehalten F · bewegt A→G (-2), A→G (-2), C→B (-1) · setzt ein D
- **Kommentar:** IV–iv führt über I⁶₄ und den Quartvorhalt in die Heimkehr-Kadenz.
- **Rhythmische Entwicklung:** R14 Klavier-Arpeggio → R31 Choral-Puls
- **Motivisch / textural:** M09 Bittersüße Wendung → M14 Heimkehr-Bogen
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### XF21 · Mondglanz → Kerzenlicht

- **Ausgang:** H08 Mondglanz, Akkord 2 · **Ziel:** H14 Kerzenlicht, Akkord 2
- **Typ:** lydisch → ionisch über Pedal · Pedal C

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `2:M/0` | D/C | 8 | 36 (C) ‖ 50 57 62 66 69  [D A D F♯ A] |
| `0:maj7` | Cmaj7 | 8 | 36 (C) ‖ 48 52 55 60 67 71  [C E G C G B] |
| `0:M6` | C6 | 8 | 36 (C) ‖ 48 52 55 60 67 69  [C E G C G A] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | D/C → Cmaj7 | – | D→C (-2), A→G (-2), D→C (-2), F♯→G (+1), A→B (+2) | – | E | – | liegt |
| 2 | Cmaj7 → C6 | C, E, G, C, G | B→A (-2) | – | – | C, E, G | liegt |

- **Direktsprung** D/C → C6: gehalten A, A · bewegt D→C (-2), D→C (-2), F♯→G (+1) · setzt ein E
- **Kommentar:** F♯ löst sich nach G auf, die D-Dur-Töne sinken in die Tonika, E setzt ein; danach sinkt die Septime B nach A: vom Schweben ins Kerzenlicht.
- **Rhythmische Entwicklung:** R15 Harfen-Triolen → R01 Atemfläche
- **Motivisch / textural:** M16 Lydisches Staunen → M07 Kerzenlicht-Melodie
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### XF22 · Tin-Pan-Wärme → Zauberwalzer

- **Ausgang:** H35 Tin-Pan-Wärme, Akkord 4 · **Ziel:** H27 Zauberwalzer, Akkord 2
- **Typ:** Kadenz → Mediante

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `7:7` | G7 | 2 | 31 (G) ‖ 53 59 67 74  [F B G D] |
| `0:M` | C | 2 | 36 (C) ‖ 52 60 67 72  [E C G C] |
| `3:M` | E♭ | 4 | 39 (E♭) ‖ 51 58 67 70  [E♭ B♭ G B♭] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | G7 → C | G | F→E (-1), B→C (+1), D→C (-2) | – | – | G | G→C |
| 2 | C → E♭ | G | E→E♭ (-1), C→B♭ (-2), C→B♭ (-2) | – | – | G | C→E♭ |

- **Direktsprung** G7 → E♭: gehalten G · bewegt F→E♭ (-2), B→B♭ (-1), D→E♭ (+1)
- **Kommentar:** V⁷–I, dann die Mediante ♭III als Märchen-Ausflug.
- **Rhythmische Entwicklung:** R14 Klavier-Arpeggio → R22 Walzer (3/4-Zyklus über 4/4)
- **Motivisch / textural:** M30 Vorfreude-Auftakt → M18 Walzerzauber (3/4-Zyklus)
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### XF23 · Gefrorener See → Nordlicht

- **Ausgang:** H02 Gefrorener See, Akkord 1 · **Ziel:** H23 Nordlicht, Akkord 2
- **Typ:** Farbton weg, Tarnhelm-Schritt

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:madd9` | Cm(add9) | 8 | 36 (C) ‖ 51 55 60 62  [E♭ G C D] |
| `0:m` | Cm | 4 | 36 (C) ‖ 51 55 60 63  [E♭ G C E♭] |
| `8:m` | A♭m | 4 | 32 (A♭) ‖ 51 56 59 63  [E♭ A♭ B E♭] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Cm(add9) → Cm | E♭, G, C | D→E♭ (+1) | – | – | C, E♭, G | liegt |
| 2 | Cm → A♭m | E♭, E♭ | G→A♭ (+1), C→B (-1) | – | – | E♭ | C→A♭ |

- **Direktsprung** Cm(add9) → A♭m: gehalten E♭ · bewegt G→A♭ (+1), C→B (-1), D→E♭ (+1)
- **Kommentar:** Die None fällt weg, dann rückt c-Moll nach a♭-Moll (gemeinsamer Ton E♭).
- **Rhythmische Entwicklung:** R05 Schneetupfer → R15 Harfen-Triolen
- **Motivisch / textural:** M27 Einsame Solostimme → M19 Eulenruf
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### XF24 · Kaminzimmer → Vorfreude

- **Ausgang:** H19 Kaminzimmer-Kreis, Akkord 4 · **Ziel:** H34 Schritt ins Licht, Akkord 2
- **Typ:** Kadenz → chromatischer Aufstieg

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `7:7` | G7 | 4 | 31 (G) ‖ 47 55 62 65  [B G D F] |
| `0:M` | C | 4 | 36 (C) ‖ 48 55 60 64  [C G C E] |
| `1:o7` | C♯°7 | 4 | 37 (D♭) ‖ 46 49 55 61 64  [B♭ D♭ G D♭ E] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | G7 → C | G | B→C (+1), D→C (-2), F→E (-1) | – | – | G | G→C |
| 2 | C → C♯°7 | G, E | C→D♭ (+1), C→D♭ (+1) | – | B♭ | E, G | C→D♭ |

- **Direktsprung** G7 → C♯°7: gehalten G · bewegt B→B♭ (-1), D→D♭ (-1), F→E (-1)
- **Kommentar:** G⁷–C, dann C♯°7: der Bass beginnt zu steigen.
- **Rhythmische Entwicklung:** R14 Klavier-Arpeggio → R18 Tuba-Tapsen
- **Motivisch / textural:** M07 Kerzenlicht-Melodie → M30 Vorfreude-Auftakt
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### XF25 · Heimkehr → Hymnenbass

- **Ausgang:** H46 Heimkehr, Akkord 8 · **Ziel:** H47 Hymnenbass, Akkord 2
- **Typ:** Kadenz → Romanesca-Bass

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `7:7` | G7 | 2 | 31 (G) ‖ 53 59 62 67  [F B D G] |
| `0:M` | C | 2 | 36 (C) ‖ 55 60 64 67  [G C E G] |
| `7:M/11` | G/B | 4 | 35 (B) ‖ 55 59 62 67  [G B D G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | G7 → C | G | F→G (+2), B→C (+1), D→E (+2) | – | – | G | G→C |
| 2 | C → G/B | G, G | C→B (-1), E→D (-2) | – | – | G | C→B |

- **Direktsprung** G7 → G/B: gehalten B, D, G · bewegt F→G (+2)
- **Kommentar:** V⁷–I und I–V⁶: der stufig fallende Hymnenbass beginnt aus der Auflösung heraus.
- **Rhythmische Entwicklung:** R31 Choral-Puls → R32 Feierliches Bassostinato
- **Motivisch / textural:** M14 Heimkehr-Bogen → M12 Hymnischer Schritt
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### XF26 · Stilles Zuhause → Spukhaus (dunkle Nachbarschaft)

- **Ausgang:** H15 Stilles Zuhause, Akkord 5 · **Ziel:** H24 Schleichende Celesta, Akkord 2
- **Typ:** Pedal bleibt, Oberstruktur trübt

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `5:m/0` | Fm/C | 4 | 36 (C) ‖ 48 56 60 65  [C A♭ C F] |
| `0:m` | Cm | 4 | 36 (C) ‖ 48 55 60 63  [C G C E♭] |
| `0:mMaj7` | Cm(maj7) | 4 | 36 (C) ‖ 47 55 60 63 67  [B G C E♭ G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Fm/C → Cm | C, C | A♭→G (-1), F→E♭ (-2) | – | – | C | liegt |
| 2 | Cm → Cm(maj7) | G, C, E♭ | C→B (-1) | – | G | C, E♭, G | liegt |

- **Direktsprung** Fm/C → Cm(maj7): gehalten C · bewegt C→B (-1), A♭→G (-1), F→E♭ (-2) · setzt ein G
- **Kommentar:** C bleibt liegen, A♭ sinkt nach G und F nach E♭; danach setzt die große Septime B als neue Stimme ein. Mittlere Plausibilität: großer Farbsprung von Geborgenheit zu Spuk.
- **Rhythmische Entwicklung:** R04 Atmender Bass → R17 Pizzicato-Schleichen
- **Motivisch / textural:** M07 Kerzenlicht-Melodie → M21 Schleichmotiv
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** mittel · **Stufe:** A – Grundmaterial

## Intensitätsleitern

Jedes Modell einer Leiter enthält den Ankerkern (Tonmenge) – er bleibt beim Wechsel zur nächsten Stufe als Drehpunkt liegen.

- **XL1 Geborgenheit → Fest** (Ankerkern {C, E, G}): H14 Kerzenlicht (Y 0,04) → H16 Amen-Heimat (Y 0,09) → H15 Stilles Zuhause (Y 0,12) → H18 Kirchenlicht (Y 0,20) → H19 Kaminzimmer-Kreis (Y 0,25) → H35 Tin-Pan-Wärme (Y 0,40) → H34 Schritt ins Licht (Y 0,48) → H46 Heimkehr (Y 0,66) → H49 Carol-Tutti (Y 0,76) → H48 Festliche Ankunft (Y 0,92)
- **XL2 Einsamkeit → Hoffnung → Heimkehr** (Ankerkern {C, G}): H01 Schneestille (Y 0,03) → H03 Leere Straße (Y 0,06) → H06 Einsame Laterne (Y 0,07) → H04 Frostlinie (Y 0,14) → H31 Bittersüßer Stich (Y 0,26) → H34 Schritt ins Licht (Y 0,48) → H46 Heimkehr (Y 0,66) → H48 Festliche Ankunft (Y 0,92)
- **XL3 Zauber → Spuk → Rettung** (Ankerkern {C, G}): H07 Magische Nacht (Y 0,05) → H21 Wintermärchen (Y 0,30) → H24 Schleichende Celesta (Y 0,46) → H25 Einbrecher-Schleichen (Y 0,54) → H38 Wintersturm (Y 0,80) → H44 Rettung (Y 0,86)
- **XL4 Vorfreude → Fest** (Ankerkern {C, E, G}): H19 Kaminzimmer-Kreis (Y 0,25) → H35 Tin-Pan-Wärme (Y 0,40) → H34 Schritt ins Licht (Y 0,48) → H36 Familien-Scherzo (Y 0,60) → H42 Kindliches Abenteuer (Y 0,74) → H50 Glockenjubel (Y 0,94)
- **XL5 Magie wächst** (Ankerkern {C, E, G}): H08 Mondglanz (Y 0,12) → H09 Sternenkette (Y 0,16) → H12 Aufziehende Spieluhr (Y 0,17) → H30 Lichtwechsel (Y 0,34) → H28 Glanzschleife (Y 0,44) → H45 Sternenwunder (Y 0,92)

## Nachbarschaften aller Modelle

| Modell | Nachbar 1 | Nachbar 2 | Nachbar 3 | Nachbar 4 |
|---|---|---|---|---|
| H01 Schneestille | H02 (2→4, 0 HT, Morph) | H03 (2→4, 1 HT, Morph) | H06 (2→3, 0 HT, Morph) | H04 (2→1, 1 HT, Morph) |
| H02 Gefrorener See | H03 (1→4, 0 HT, Morph) | H01 (4→2, 0 HT, Morph) | H05 (3→4, 0 HT, Morph) | H06 (4→3, 0 HT, Morph) |
| H03 Leere Straße | H02 (3→3, 0 HT, Morph) | H04 (1→1, 0 HT, Morph) | H06 (2→2, 0 HT, Morph) | H05 (3→4, 0 HT, Morph) |
| H04 Frostlinie | H03 (1→1, 0 HT, Morph) | H05 (1→1, 0 HT, Morph) | H22 (1→1, 0 HT, Morph) | H21 (1→1, 0 HT, Morph) |
| H05 Offener Winterschluss | H04 (1→1, 0 HT, Morph) | H07 (4→4, 0 HT, Morph) | H03 (4→3, 0 HT, Morph) | H06 (1→3, 1 HT, Morph) |
| H06 Einsame Laterne | H09 (1→4, 0 HT, Morph) | H07 (1→1, 0 HT, Morph) | H03 (2→2, 0 HT, Morph) | H05 (3→1, 1 HT, Morph) |
| H07 Magische Nacht | H09 (1→4, 0 HT, Morph) | H05 (4→4, 0 HT, Morph) | H10 (1→4, 0 HT, Morph) | H06 (1→1, 0 HT, Morph) |
| H08 Mondglanz | H11 (3→4, 0 HT, Morph) | H10 (1→1, 1 HT, Morph) | H09 (1→1, 1 HT, Morph) | H12 (1→1, 1 HT, Morph) |
| H09 Sternenkette | H07 (4→1, 0 HT, Morph) | H06 (4→1, 0 HT, Morph) | H05 (2→4, 1 HT, Morph) | H13 (4→1, 0 HT, Morph) |
| H10 Funkelnder Stern | H13 (4→1, 0 HT, Morph) | H11 (4→2, 0 HT, Morph) | H12 (1→1, 0 HT, Morph) | H07 (4→1, 0 HT, Morph) |
| H11 Schneefeld | H17 (2→1, 0 HT, Morph) | H10 (2→4, 0 HT, Morph) | H13 (2→1, 0 HT, Morph) | H15 (2→6, 0 HT, Morph) |
| H12 Aufziehende Spieluhr | H31 (1→1, 0 HT, Morph) | H10 (1→1, 0 HT, Morph) | H13 (2→2, 1 HT, Morph) | H33 (4→2, 0 HT, Morph) |
| H13 Schneekugel | H10 (1→4, 0 HT, Morph) | H11 (1→2, 0 HT, Morph) | H31 (2→3, 0 HT, Morph) | H17 (1→1, 0 HT, Morph) |
| H14 Kerzenlicht | H16 (2→1, 0 HT, Morph) | H15 (3→6, 0 HT, Morph) | H17 (3→1, 0 HT, Morph) | H11 (3→2, 0 HT, Morph) |
| H15 Stilles Zuhause | H17 (6→1, 0 HT, Morph) | H14 (6→3, 0 HT, Morph) | H32 (3→1, 0 HT, Morph) | H18 (1→1, 0 HT, Morph) |
| H16 Amen-Heimat | H14 (1→2, 0 HT, Morph) | H15 (4→3, 0 HT, Morph) | H19 (4→3, 0 HT, Morph) | H18 (3→1, 0 HT, Morph) |
| H17 Moll-Plagal-Seufzer | H15 (1→6, 0 HT, Morph) | H11 (1→2, 0 HT, Morph) | H14 (1→3, 0 HT, Morph) | H10 (1→4, 0 HT, Morph) |
| H18 Kirchenlicht | H19 (4→4, 0 HT, Morph) | H15 (1→1, 0 HT, Morph) | H17 (1→4, 0 HT, Morph) | H30 (1→1, 0 HT, Morph) |
| H19 Kaminzimmer-Kreis | H18 (4→4, 0 HT, Morph) | H20 (4→5, 0 HT, Morph) | H16 (3→4, 0 HT, Morph) | H33 (1→1, 0 HT, Morph) |
| H20 Tritonus-Wärme | H19 (5→4, 0 HT, Morph) | H34 (5→4, 0 HT, Morph) | H35 (5→4, 0 HT, Morph) | H30 (1→1, 0 HT, Morph) |
| H21 Wintermärchen | H22 (1→1, 0 HT, Morph) | H23 (1→1, 0 HT, Morph) | H04 (1→1, 0 HT, Morph) | H24 (1→1, 0 HT, Morph) |
| H22 Eulenruf | H21 (1→1, 0 HT, Morph) | H04 (1→1, 0 HT, Morph) | H23 (1→1, 0 HT, Morph) | H03 (1→1, 0 HT, Morph) |
| H23 Nordlicht | H24 (1→1, 0 HT, Morph) | H21 (1→1, 0 HT, Morph) | H26 (1→1, 0 HT, Morph) | H25 (1→1, 0 HT, Morph) |
| H24 Schleichende Celesta | H25 (6→3, 0 HT, Morph) | H23 (1→1, 0 HT, Morph) | H26 (6→6, 0 HT, Morph) | H29 (6→3, 0 HT, Morph) |
| H25 Einbrecher-Schleichen | H24 (3→6, 0 HT, Morph) | H26 (3→6, 0 HT, Morph) | H41 (1→1, 0 HT, Morph) | H29 (3→3, 0 HT, Morph) |
| H26 Knarrende Treppe | H24 (6→6, 0 HT, Morph) | H25 (6→3, 0 HT, Morph) | H41 (1→1, 0 HT, Morph) | H23 (1→1, 0 HT, Morph) |
| H27 Zauberwalzer | H29 (4→3, 0 HT, Morph) | H31 (1→1, 0 HT, Morph) | H09 (1→1, 0 HT, Morph) | H28 (1→1, 1 HT, Morph) |
| H28 Glanzschleife | H29 (2→4, 0 HT, Morph) | H33 (1→1, 0 HT, Morph) | H27 (1→1, 1 HT, Morph) | H37 (1→1, 1 HT, Morph) |
| H29 Wunderwende | H28 (4→2, 0 HT, Morph) | H27 (3→4, 0 HT, Morph) | H25 (3→3, 0 HT, Morph) | H24 (3→6, 0 HT, Morph) |
| H30 Lichtwechsel | H35 (1→3, 0 HT, Morph) | H33 (1→1, 1 HT, Morph) | H18 (1→1, 0 HT, Morph) | H34 (1→1, 0 HT, Morph) |
| H31 Bittersüßer Stich | H12 (1→1, 0 HT, Morph) | H13 (3→2, 0 HT, Morph) | H27 (1→1, 0 HT, Morph) | H10 (1→1, 0 HT, Morph) |
| H32 Goldene Leinwand | H15 (1→3, 0 HT, Morph) | H33 (2→4, 0 HT, Morph) | H18 (3→4, 1 HT, Morph) | H13 (4→1, 1 HT, Morph) |
| H33 Standardbogen | H32 (4→2, 0 HT, Morph) | H30 (1→1, 1 HT, Morph) | H19 (1→1, 0 HT, Morph) | H12 (2→4, 0 HT, Morph) |
| H34 Schritt ins Licht | H35 (4→4, 0 HT, Morph) | H20 (4→5, 0 HT, Morph) | H36 (3→6, 0 HT, Morph) | H37 (4→3, 0 HT, Morph) |
| H35 Tin-Pan-Wärme | H34 (4→4, 0 HT, Morph) | H30 (3→1, 0 HT, Morph) | H20 (4→5, 0 HT, Morph) | H19 (4→4, 0 HT, Morph) |
| H36 Familien-Scherzo | H46 (2→8, 0 HT, Morph) | H37 (2→3, 0 HT, Morph) | H34 (2→4, 0 HT, Morph) | H47 (1→1, 0 HT, Morph) |
| H37 Schelmenkadenz | H36 (3→2, 0 HT, Morph) | H46 (3→8, 0 HT, Morph) | H34 (3→4, 0 HT, Morph) | H35 (3→4, 0 HT, Morph) |
| H38 Wintersturm | H40 (1→1, 0 HT, Morph) | H39 (1→1, 0 HT, Morph) | H41 (1→1, 0 HT, Morph) | H26 (1→1, 0 HT, Morph) |
| H39 Eisige Jagd | H38 (1→1, 0 HT, Morph) | H41 (1→1, 0 HT, Morph) | H43 (4→2, 0 HT, Morph) | H40 (1→1, 0 HT, Morph) |
| H40 Frostklirren | H38 (1→1, 0 HT, Morph) | H26 (1→1, 0 HT, Morph) | H41 (1→1, 0 HT, Morph) | H39 (1→1, 0 HT, Morph) |
| H41 Nachtzug | H25 (1→1, 0 HT, Morph) | H42 (4→3, 0 HT, Morph) | H26 (1→1, 0 HT, Morph) | H24 (1→1, 0 HT, Morph) |
| H42 Kindliches Abenteuer | H43 (1→4, 0 HT, Morph) | H41 (3→4, 0 HT, Morph) | H44 (1→4, 0 HT, Morph) | H29 (1→1, 0 HT, Morph) |
| H43 Wunder über der Dominante | H42 (3→4, 0 HT, Morph) | H44 (2→2, 0 HT, Morph) | H46 (5→8, 0 HT, Morph) | H45 (5→5, 0 HT, Morph) |
| H44 Rettung | H45 (2→3, 0 HT, Morph) | H43 (2→2, 0 HT, Morph) | H47 (4→1, 0 HT, Morph) | H46 (4→6, 0 HT, Morph) |
| H45 Sternenwunder | H44 (1→4, 0 HT, Morph) | H48 (1→1, 0 HT, Morph) | H47 (1→1, 0 HT, Morph) | H43 (5→5, 0 HT, Morph) |
| H46 Heimkehr | H36 (8→2, 0 HT, Morph) | H37 (8→3, 0 HT, Morph) | H47 (2→4, 0 HT, Morph) | H43 (8→5, 0 HT, Morph) |
| H47 Hymnenbass | H46 (1→6, 0 HT, Morph) | H36 (1→1, 0 HT, Morph) | H49 (1→1, 0 HT, Morph) | H44 (1→4, 0 HT, Morph) |
| H48 Festliche Ankunft | H50 (1→1, 0 HT, Morph) | H45 (1→1, 0 HT, Morph) | H49 (1→1, 0 HT, Morph) | H47 (1→1, 0 HT, Morph) |
| H49 Carol-Tutti | H50 (7→8, 0 HT, Morph) | H47 (1→1, 0 HT, Morph) | H48 (1→1, 0 HT, Morph) | H36 (6→6, 0 HT, Morph) |
| H50 Glockenjubel | H48 (1→1, 0 HT, Morph) | H49 (8→7, 0 HT, Morph) | H45 (8→5, 0 HT, Morph) | H47 (1→1, 0 HT, Morph) |

## Regulärer Wechsel empfohlen

5 weit entfernte Paare ohne glatten Drehpunkt (Liste in `daten/morphing.json`). Beispiele: H04 Frostlinie ↔ H32 Goldene Leinwand; H22 Eulenruf ↔ H32 Goldene Leinwand; H23 Nordlicht ↔ H32 Goldene Leinwand; H24 Schleichende Celesta ↔ H32 Goldene Leinwand; H32 Goldene Leinwand ↔ H40 Frostklirren
