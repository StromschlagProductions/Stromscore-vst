# 08 · Morphing-Katalog CINEMATIC AMERICANA

30 Familien (davon 13 ausdrücklich geforderte), 5 Intensitätsleitern, 8 Rhythmus-Morphs, berechnete Nachbarschaften aller Modelle.

## Regeln

- **Zwischenzustände sind optional.** Jede Familie enthält den berechneten **Direktsprung** vom Start- zum Zielklang. Der Anwender kann jederzeit springen, umkehren oder abbrechen – es gibt keine Pflichtsequenz.
- **Gemeinsame Töne klingen physisch weiter** (gleiche Tonhöhe in derselben Stimme). Hinzukommende Farbtöne setzen als neue Stimme ein, statt eine liegende Stimme zu verdrängen.
- **Rhythmus:** Phasenerhalt statt Warten auf das Zyklusende (siehe 04).
- **Ungeeignete Nachbarschaften:** regulärer Wechsel an der nächsten Akkord- bzw. Taktgrenze, ohne erzwungene Zwischenharmonie und ohne Pause.
- Alles funktioniert bei **UNRUHE 0**.
- Alle Angaben (gehalten, bewegt, endet, setzt ein, gemeinsame Tonklassen) sind aus den tatsächlichen Tonhöhen berechnet und werden von `pruefe_export.py` aus den Exportdateien erneut nachgerechnet.
- **Hörbeispiele** (`midi/morphing/`): Kanal 1 Zwischenzustände, Kanal 3 Bass; gemeinsame Töne sind **gebunden** (nicht neu angeschlagen) – die unabhängige Prüfung liest die MIDI-Dateien und kontrolliert jeden gehaltenen Ton. Unmittelbar danach – ohne Generalpause – folgt auf Kanal 2/4 der Direktsprung (Start, dann Ziel, je vier Viertel).

## Übersicht

| ID | Name | von | nach | Zustände (in C) | Direktsprung: gehalten | Plausibilität |
|---|---|---|---|---|---|---|
| AF01 | Einsamkeit → Geborgenheit ★ | H05 Einsame Landstraße | H22 Veranda am Abend | Cm(add9) → Cadd9 | G, C, D | sehr hoch |
| AF02 | Verlust → Hoffnung ★ | H01 Verlassene Farm | H14 Stille Sehnsucht | C5 → Csus2 → Cadd9 | G, C, G | sehr hoch |
| AF03 | Weite Landschaft → Bewegung ★ | H09 Weite Prärie | H35 Auf der Landstraße | Csus2 → Cadd9 → C | G, C, G | hoch |
| AF04 | Kindheitserinnerung → Familienidylle ★ | H41 Erinnerung an den Sommer | H24 Großmutters Küche | C/G → Gsus4 → G → C | E, G, C, G | hoch |
| AF05 | Melancholie → emotionale Wärme ★ | H06 Regen am Fenster | H21 Stiller Teich | Cm9 → Cm(add9) → Cadd9 | C, D, G | sehr hoch |
| AF06 | Pastorale Ruhe → kindliches Abenteuer ★ | H25 Sommernachmittag | H50 Baumhaus | C6/9 → Cadd9 → C | E, G | hoch |
| AF07 | Heimkehr → große emotionale Auflösung ★ | H64 Heimkehr | H71 Erfüllung | Gsus4 → G7 → C6/9 | D, G, C | sehr hoch |
| AF08 | Intime Klaviermusik → orchestrale Entwicklung ★ | H21 Stiller Teich | H70 Hymne der Ebene | Cadd9 → Fadd9 → Gsus4 → C | E, G, C, G | hoch |
| AF09 | Ruhige Bordunharmonik → lyrische Bassbewegung ★ | H18 Abendlicht am Fluss | H15 Brief von zuhause | C6 → C → G/D → C/E | C, E | hoch |
| AF10 | Offene Quinten → warme ausformulierte Akkorde ★ | H12 Fernes Gewitter | H22 Veranda am Abend | C5 → Csus2 → Cadd9 | C, G, G | sehr hoch |
| AF11 | Moll-Plagalharmonik → hymnische Erhebung ★ | H38 Bittersüße Nostalgie | H70 Hymne der Ebene | Fm6 → C/G → Gsus4 → C | C | hoch |
| AF12 | Unsicherheit → Entschlossenheit ★ | H33 Zweifel | H60 Entschlossenheit | Cm(add9) → A♭ → B♭ → C | G, C | hoch |
| AF13 | Persönliche Krise → emotionale Überwindung ★ | H52 Schicksalsschlag | H61 Überwindung | Cm → A♭ → E → C | C, G, C, G | hoch |
| AF14 | Prärie → Morgendämmerung | H09 Weite Prärie | H10 Morgen auf der Prärie | Csus2 → Cadd9 | D, G, C, D, G | sehr hoch |
| AF15 | Landstraße → Zugfenster | H05 Einsame Landstraße | H36 Am Zugfenster | Cm → Cm(add9) → Cadd9 | G, C | hoch |
| AF16 | Kleinstadt → unheimliche Kleinstadt | H45 Kleinstadt am Morgen | H28 Leere Hauptstraße bei Nacht | C → C+ → E/C | E | mittel |
| AF17 | Zweifel → innerer Konflikt | H33 Zweifel | H32 Innerer Konflikt | Fm → A♭maj7 | A♭, C | hoch |
| AF18 | Gefahr → Abenteuer | H55 Gefahr | H58 Abenteuer | Cm → B♭ → C | C, G, C, G | hoch |
| AF19 | Abenteuer → Triumph | H58 Abenteuer | H69 Triumph | B♭ → F → C | – | sehr hoch |
| AF20 | Sturm → Kampf um die Farm | H56 Sturm über den Feldern | H63 Kampf um die Farm | A♭ → B♭ → C | C, C | hoch |
| AF21 | Uhr im Flur → Verfolgung | H29 Uhr im Flur | H57 Verfolgung | Cm → E♭m | E♭ | hoch |
| AF22 | Flussnebel → Abendlicht | H20 Flussnebel am Morgen | H18 Abendlicht am Fluss | Dadd9/C → Cmaj7 → C6 | A, E, A | sehr hoch |
| AF23 | Kornfeld → Würde | H13 Wind im Kornfeld | H42 Würde | Csus2/G → Gsus4 → C | G, C, G | hoch |
| AF24 | Leere Straße → Schicksal | H28 Leere Hauptstraße bei Nacht | H52 Schicksalsschlag | Cm → A♭ → D♭/F | – | mittel |
| AF25 | Veranda → Kleinstadt | H22 Veranda am Abend | H45 Kleinstadt am Morgen | C → Am7 → Dm7 → G7 | G, G | hoch |
| AF26 | Lamento → Versöhnung | H03 Leeres Klassenzimmer | H65 Versöhnung | A♭maj7 → Fmaj9 → C/E → Cadd9 | C | hoch |
| AF27 | Würde → Heimkehr | H42 Würde | H64 Heimkehr | Am → F → Fm → C/G | C, E | sehr hoch |
| AF28 | Schaukelstuhl → Album der Großeltern | H23 Schaukelstuhl | H39 Album der Großeltern | Am → Am7 → Dm7 → G7 | – | hoch |
| AF29 | Unheimliches Kinderlied → Sommernachmittag (Rückweg) | H31 Unheimliches Kinderlied | H25 Sommernachmittag | C/F♯ → C → C6/9 | E, G, C | mittel |
| AF30 | Entdeckung → Überwindung | H49 Entdeckungsfreude | H61 Überwindung | Cmaj7 → E → A♭ → C | C, G, E | hoch |

★ = ausdrücklich geforderte Beziehung.

### AF01 · Einsamkeit → Geborgenheit

- **Ausgang:** H05 Einsame Landstraße, Akkord 1 · **Ziel:** H22 Veranda am Abend, Akkord 1
- **Typ:** Moll → Dur über Pedal (Terzwechsel) · Pedal C

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:madd9` | Cm(add9) | 8 | 36 (C) ‖ 51 55 60 62  [E♭ G C D] |
| `0:add9` | Cadd9 | 8 | 36 (C) ‖ 52 55 60 62  [E G C D] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Cm(add9) → Cadd9 | G, C, D | E♭→E (+1) | – | – | C, D, G | liegt |

- **Direktsprung** Cm(add9) → Cadd9: gehalten G, C, D · bewegt E♭→E (+1)
- **Kommentar:** Nur die Terz steigt (E♭ → E); Grundton, None und Quinte klingen weiter, das Pedal C bleibt.
- **Rhythmische Entwicklung:** R01 Prärie-Atem bleibt → R13 Gitarren-Picking blendet ein
- **Motivisch / textural:** M03 Einsames Horn → M04 Hoffnungsantwort (Frage–Antwort)
- **Geeignete Zwischenzustände:** keine nötig (ein Schritt) · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF01_Einsamkeit_-_Geborgenheit.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### AF02 · Verlust → Hoffnung

- **Ausgang:** H01 Verlassene Farm, Akkord 1 · **Ziel:** H14 Stille Sehnsucht, Akkord 1
- **Typ:** terzlos → ausformuliert

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:5` | C5 | 8 | 36 (C) ‖ 43 60 72 79  [G C C G] |
| `0:sus2` | Csus2 | 4 | 36 (C) ‖ 43 60 62 72 79  [G C D C G] |
| `0:add9` | Cadd9 | 4 | 36 (C) ‖ 43 60 62 64 72 79  [G C D E C G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | C5 → Csus2 | G, C, C, G | – | – | D | C, G | liegt |
| 2 | Csus2 → Cadd9 | G, C, D, C, G | – | – | E | C, D, G | liegt |

- **Direktsprung** C5 → Cadd9: gehalten G, C, G · bewegt C→D (+2) · setzt ein E
- **Kommentar:** Aus der leeren Quinte wächst erst die None (D), dann die große Terz (E); keine Stimme springt.
- **Rhythmische Entwicklung:** R02 Quint-Bordun → R11 Klavierteppich
- **Motivisch / textural:** M01 Weite Quinte (Fragment O01) → M08 Sehnsuchtsbogen
- **Geeignete Zwischenzustände:** Csus2 · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF02_Verlust_-_Hoffnung.mid`
- **Zeitliche Verträglichkeit:** nein · **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### AF03 · Weite Landschaft → Bewegung

- **Ausgang:** H09 Weite Prärie, Akkord 1 · **Ziel:** H35 Auf der Landstraße, Akkord 1
- **Typ:** Farbton hinzu, Bass beginnt zu gehen

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:sus2` | Csus2 | 4 | 36 (C) ‖ 50 67 72 74 79  [D G C D G] |
| `0:add9` | Cadd9 | 4 | 36 (C) ‖ 50 52 67 72 74 79  [D E G C D G] |
| `0:M` | C | 8 | 36 (C) ‖ 48 52 67 72 76 79  [C E G C E G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Csus2 → Cadd9 | D, G, C, D, G | – | – | E | C, D, G | liegt |
| 2 | Cadd9 → C | E, G, C, G | D→C (-2), D→E (+2) | – | – | C, E, G | liegt |

- **Direktsprung** Csus2 → C: gehalten G, C, G · bewegt D→E (+2), D→E (+2)
- **Kommentar:** Die Terz kommt zum Sekundklang hinzu, dann fällt die None weg; die Bewegung entsteht im Rhythmus, nicht in der Harmonie.
- **Rhythmische Entwicklung:** R01 Prärie-Atem → R12 Weiche 3+3+2-Gruppen → R28 Aufbruch-Achtel
- **Motivisch / textural:** M01 Weite Quinte → M25 Aufbruchsruf (Diminution O06)
- **Geeignete Zwischenzustände:** Cadd9 · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF03_Weite_Landschaft_-_Bewegung.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### AF04 · Kindheitserinnerung → Familienidylle

- **Ausgang:** H41 Erinnerung an den Sommer, Akkord 1 · **Ziel:** H24 Großmutters Küche, Akkord 1
- **Typ:** Dominantpedal löst sich

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:M/7` | C/G | 4 | 31 (G) ‖ 52 55 60 67  [E G C G] |
| `7:sus4` | Gsus4 | 2 | 31 (G) ‖ 50 55 60 67  [D G C G] |
| `7:M` | G | 2 | 31 (G) ‖ 50 55 59 67  [D G B G] |
| `0:M` | C | 8 | 36 (C) ‖ 52 55 60 67  [E G C G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | C/G → Gsus4 | G, C, G | E→D (-2) | – | – | C, G | liegt |
| 2 | Gsus4 → G | D, G, G | C→B (-1) | – | – | D, G | liegt |
| 3 | G → C | G, G | D→E (+2), B→C (+1) | – | – | G | G→C |

- **Direktsprung** C/G → C: gehalten E, G, C, G · bewegt –
- **Kommentar:** Der erinnerte Quartsextklang wird über den Quartvorhalt zur echten Tonika: der Bass fällt von G nach C.
- **Rhythmische Entwicklung:** R09 Klavier-Wiege bleibt → R06 Dezimenbass
- **Motivisch / textural:** M08 Sehnsuchtsbogen (Endung „heimkehr“) → M12 Klischee-Gegenstimme
- **Geeignete Zwischenzustände:** Gsus4 → G · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF04_Kindheitserinnerung_-_Familienidylle.mid`
- **Zeitliche Verträglichkeit:** nein · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### AF05 · Melancholie → emotionale Wärme

- **Ausgang:** H06 Regen am Fenster, Akkord 1 · **Ziel:** H21 Stiller Teich, Akkord 1
- **Typ:** Farbton weg, Terz hellt auf

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:m9` | Cm9 | 4 | 36 (C) ‖ 51 58 60 62 67  [E♭ B♭ C D G] |
| `0:madd9` | Cm(add9) | 4 | 36 (C) ‖ 51 55 60 62 67  [E♭ G C D G] |
| `0:add9` | Cadd9 | 8 | 36 (C) ‖ 52 55 60 62 67  [E G C D G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Cm9 → Cm(add9) | E♭, C, D, G | B♭→G (-3) | – | – | C, D, E♭, G | liegt |
| 2 | Cm(add9) → Cadd9 | G, C, D, G | E♭→E (+1) | – | – | C, D, G | liegt |

- **Direktsprung** Cm9 → Cadd9: gehalten C, D, G · bewegt E♭→E (+1), B♭→G (-3)
- **Kommentar:** Zuerst verschwindet die Septime B♭, dann steigt die Terz E♭ nach E; C, D und G klingen durch.
- **Rhythmische Entwicklung:** R10 Klavier-Ballade (synkopiert) → R09 Klavier-Wiege
- **Motivisch / textural:** M13 Regentropfen → M05 Abendlied am Fluss
- **Geeignete Zwischenzustände:** Cm(add9) · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF05_Melancholie_-_emotionale_Waerme.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### AF06 · Pastorale Ruhe → kindliches Abenteuer

- **Ausgang:** H25 Sommernachmittag, Akkord 1 · **Ziel:** H50 Baumhaus, Akkord 1
- **Typ:** Farbton weg, Textur und Rhythmus wechseln

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:69` | C6/9 | 4 | 36 (C) ‖ 50 52 55 57 60  [D E G A C] |
| `0:add9` | Cadd9 | 4 | 36 (C) ‖ 50 52 55 60 62  [D E G C D] |
| `0:M` | C | 8 | 36 (C) ‖ 48 52 55 60 64  [C E G C E] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | C6/9 → Cadd9 | D, E, G | A→C (+3), C→D (+2) | – | – | C, D, E, G | liegt |
| 2 | Cadd9 → C | E, G, C | D→C (-2), D→E (+2) | – | – | C, E, G | liegt |

- **Direktsprung** C6/9 → C: gehalten E, G · bewegt D→C (-2), A→C (+3), C→E (+4)
- **Kommentar:** Die Sexte A weicht (eine Stimme nach C, eine nach D), dann teilt sich die None D nach C und E: die Harmonie wird schlichter, das Abenteuer kommt aus Register und Artikulation.
- **Rhythmische Entwicklung:** R13 Gitarren-Picking → R24 Kinder-Pizzicato → R25 Holzbläser-Staccato
- **Motivisch / textural:** M14 Sommerflug → M15 Helles Kinderlied (Sequenz O09)
- **Geeignete Zwischenzustände:** Cadd9 · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF06_Pastorale_Ruhe_-_kindliches_Abenteuer.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### AF07 · Heimkehr → große emotionale Auflösung

- **Ausgang:** H64 Heimkehr, Akkord 6 · **Ziel:** H71 Erfüllung, Akkord 4
- **Typ:** Dominant-Vorhalte → 6/9-Tonika

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `7:sus4` | Gsus4 | 2 | 31 (G) ‖ 50 55 60 67  [D G C G] |
| `7:7` | G7 | 2 | 31 (G) ‖ 50 53 55 59 67  [D F G B G] |
| `0:69` | C6/9 | 4 | 36 (C) ‖ 50 52 55 57 60 67  [D E G A C G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Gsus4 → G7 | D, G, G | C→B (-1) | – | F | D, G | liegt |
| 2 | G7 → C6/9 | D, G, G | F→E (-1), B→C (+1) | – | A | D, G | G→C |

- **Direktsprung** Gsus4 → C6/9: gehalten D, G, C · bewegt G→A (+2) · setzt ein E
- **Kommentar:** Der Quartvorhalt löst sich in die Terz B, die Septime F tritt dazu; die Auflösung öffnet in C6/9.
- **Rhythmische Entwicklung:** R37 Choral in Halben → R39 Große Auflösung
- **Motivisch / textural:** M23 Heimkehr-Hymne (Endung „aufgeloest“) → M24 Erfüllungsbogen (Aufbau O08)
- **Geeignete Zwischenzustände:** G7 · **Dauer gesamt:** 2 Takte · **Hörbeispiel:** `AF07_Heimkehr_-_grosse_emotionale_Aufloesung.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### AF08 · Intime Klaviermusik → orchestrale Entwicklung

- **Ausgang:** H21 Stiller Teich, Akkord 1 · **Ziel:** H70 Hymne der Ebene, Akkord 1
- **Typ:** Kadenz bei gleichbleibender Tonika, Lage öffnet sich

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:add9` | Cadd9 | 4 | 36 (C) ‖ 52 55 60 62 67  [E G C D G] |
| `5:add9` | Fadd9 | 4 | 41 (F) ‖ 53 55 57 60 67  [F G A C G] |
| `7:sus4` | Gsus4 | 4 | 31 (G) ‖ 50 55 60 62 67  [D G C D G] |
| `0:M` | C | 4 | 36 (C) ‖ 48 55 60 64 67  [C G C E G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Cadd9 → Fadd9 | G, G | E→F (+1), C→A (-3), D→C (-2) | – | – | C, G | C→F |
| 2 | Fadd9 → Gsus4 | G, G | F→D (-3), A→C (+3), C→D (+2) | – | – | C, G | F→G |
| 3 | Gsus4 → C | G, C, G | D→C (-2), D→E (+2) | – | – | C, G | G→C |

- **Direktsprung** Cadd9 → C: gehalten E, G, C, G · bewegt D→E (+2)
- **Kommentar:** Harmonisch eine schlichte Kadenz mit Vorhalt; die Verwandlung geschieht durch Schichten (Rollenkurven), nicht durch neue Akkorde.
- **Rhythmische Entwicklung:** R09 Klavier-Wiege → R38 Choral in Vierteln → R39 Große Auflösung
- **Motivisch / textural:** M05 Abendlied am Fluss → M20 Prärie-Hymne (Hymnisierung O15, Aufbau O08)
- **Geeignete Zwischenzustände:** Fadd9 → Gsus4 · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF08_Intime_Klaviermusik_-_orchestrale_Entwicklung.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### AF09 · Ruhige Bordunharmonik → lyrische Bassbewegung

- **Ausgang:** H18 Abendlicht am Fluss, Akkord 1 · **Ziel:** H15 Brief von zuhause, Akkord 3
- **Typ:** Pedal löst sich in stufigen Bass

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:M6` | C6 | 4 | 36 (C) ‖ 55 57 60 64  [G A C E] |
| `0:M` | C | 4 | 36 (C) ‖ 52 55 60 64  [E G C E] |
| `7:M/2` | G/D | 4 | 38 (D) ‖ 50 55 59 62  [D G B D] |
| `0:M/4` | C/E | 4 | 40 (E) ‖ 48 55 60 64  [C G C E] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | C6 → C | C, E | G→E (-3), A→G (-2) | – | – | C, E, G | liegt |
| 2 | C → G/D | G | E→D (-2), C→B (-1), E→D (-2) | – | – | G | C→D |
| 3 | G/D → C/E | G | D→C (-2), B→C (+1), D→E (+2) | – | – | G | D→E |

- **Direktsprung** C6 → C/E: gehalten C, E · bewegt G→E (-3), A→G (-2)
- **Kommentar:** Die Sexte A sinkt nach G (eine weitere Stimme rückt von G nach E), dann beginnt der Bass zu steigen (C–D–E); G bleibt in den Oberstimmen durchgehend liegen.
- **Rhythmische Entwicklung:** R02 Quint-Bordun → R05 Pastoraler Bass → R06 Dezimenbass
- **Motivisch / textural:** M05 Abendlied am Fluss → M08 Sehnsuchtsbogen
- **Geeignete Zwischenzustände:** C → G/D · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF09_Ruhige_Bordunharmonik_-_lyrische_Bassbewegung.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### AF10 · Offene Quinten → warme ausformulierte Akkorde

- **Ausgang:** H12 Fernes Gewitter, Akkord 1 · **Ziel:** H22 Veranda am Abend, Akkord 1
- **Typ:** terzlos → add9

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:5` | C5 | 4 | 36 (C) ‖ 48 55 60 67  [C G C G] |
| `0:sus2` | Csus2 | 4 | 36 (C) ‖ 48 50 55 60 67  [C D G C G] |
| `0:add9` | Cadd9 | 8 | 36 (C) ‖ 48 50 52 55 60 67  [C D E G C G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | C5 → Csus2 | C, G, C, G | – | – | D | C, G | liegt |
| 2 | Csus2 → Cadd9 | C, D, G, C, G | – | – | E | C, D, G | liegt |

- **Direktsprung** C5 → Cadd9: gehalten C, G, G · bewegt C→D (+2) · setzt ein E
- **Kommentar:** Zur leeren Quinte treten nacheinander None und Terz; Grundton und Quinte bleiben, das Pedal bleibt.
- **Rhythmische Entwicklung:** R02 Quint-Bordun → R13 Gitarren-Picking
- **Motivisch / textural:** M02 Prärie-Ruf → M06 Veranda-Frage
- **Geeignete Zwischenzustände:** Csus2 · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF10_Offene_Quinten_-_warme_ausformulierte_Akkorde.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### AF11 · Moll-Plagalharmonik → hymnische Erhebung

- **Ausgang:** H38 Bittersüße Nostalgie, Akkord 4 · **Ziel:** H70 Hymne der Ebene, Akkord 1
- **Typ:** iv⁶ → I⁶₄ → Vorhalt → I

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `5:m6` | Fm6 | 4 | 41 (F) ‖ 53 56 60 62  [F A♭ C D] |
| `0:M/7` | C/G | 4 | 31 (G) ‖ 52 55 60 64  [E G C E] |
| `7:sus4` | Gsus4 | 4 | 31 (G) ‖ 50 55 60 62  [D G C D] |
| `0:M` | C | 4 | 36 (C) ‖ 48 55 60 64  [C G C E] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Fm6 → C/G | C | F→E (-1), A♭→G (-1), D→E (+2) | – | – | C | F→G |
| 2 | C/G → Gsus4 | G, C | E→D (-2), E→D (-2) | – | – | C, G | liegt |
| 3 | Gsus4 → C | G, C | D→C (-2), D→E (+2) | – | – | C, G | G→C |

- **Direktsprung** Fm6 → C: gehalten C · bewegt F→E (-1), A♭→G (-1), D→E (+2)
- **Kommentar:** A♭ sinkt nach G, F nach E, D nach C; C bleibt liegen. Danach Quartvorhalt D–E über dem Bass F–G–G–C: Moll-Schatten wird Choral.
- **Rhythmische Entwicklung:** R11 Klavierteppich → R38 Choral in Vierteln
- **Motivisch / textural:** M11 Chromatischer Seufzer → M20 Prärie-Hymne
- **Geeignete Zwischenzustände:** C/G → Gsus4 · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF11_Moll-Plagalharmonik_-_hymnische_Erhebung.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### AF12 · Unsicherheit → Entschlossenheit

- **Ausgang:** H33 Zweifel, Akkord 2 · **Ziel:** H60 Entschlossenheit, Akkord 1
- **Typ:** P-Wechsel → ♭VI–♭VII–I

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:madd9` | Cm(add9) | 4 | 36 (C) ‖ 51 55 60 62  [E♭ G C D] |
| `8:M` | A♭ | 4 | 32 (A♭) ‖ 51 56 60 63  [E♭ A♭ C E♭] |
| `10:M` | B♭ | 4 | 34 (B♭) ‖ 53 58 62 65  [F B♭ D F] |
| `0:M` | C | 4 | 36 (C) ‖ 55 60 64 67  [G C E G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Cm(add9) → A♭ | E♭, C | G→A♭ (+1), D→E♭ (+1) | – | – | C, E♭ | C→A♭ |
| 2 | A♭ → B♭ | – | E♭→F (+2), A♭→B♭ (+2), C→D (+2), E♭→F (+2) | – | – | – | A♭→B♭ |
| 3 | B♭ → C | – | F→G (+2), B♭→C (+2), D→E (+2), F→G (+2) | – | – | – | B♭→C |

- **Direktsprung** Cm(add9) → C: gehalten G, C · bewegt E♭→C (-3), D→E (+2)
- **Kommentar:** Der Moll-Klang wird über die äolischen Stufen A♭ und B♭ in Dur geführt; die Terz hellt sich erst im letzten Schritt auf.
- **Rhythmische Entwicklung:** R12 Weiche 3+3+2-Gruppen → R28 Aufbruch-Achtel
- **Motivisch / textural:** M03 Einsames Horn → M25 Aufbruchsruf
- **Geeignete Zwischenzustände:** A♭ → B♭ · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF12_Unsicherheit_-_Entschlossenheit.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### AF13 · Persönliche Krise → emotionale Überwindung

- **Ausgang:** H52 Schicksalsschlag, Akkord 1 · **Ziel:** H61 Überwindung, Akkord 1
- **Typ:** hexatonischer Weg Moll → Dur

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:m` | Cm | 4 | 36 (C) ‖ 48 55 60 63 67  [C G C E♭ G] |
| `8:M` | A♭ | 4 | 32 (A♭) ‖ 48 56 60 63 68  [C A♭ C E♭ A♭] |
| `4:M` | E | 4 | 40 (E) ‖ 47 56 59 64 68  [B A♭ B E A♭] |
| `0:M` | C | 4 | 36 (C) ‖ 48 55 60 64 67  [C G C E G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Cm → A♭ | C, C, E♭ | G→A♭ (+1), G→A♭ (+1) | – | – | C, E♭ | C→A♭ |
| 2 | A♭ → E | A♭, A♭ | C→B (-1), C→B (-1), E♭→E (+1) | – | – | A♭ | A♭→E |
| 3 | E → C | E | B→C (+1), A♭→G (-1), B→C (+1), A♭→G (-1) | – | – | E | E→C |

- **Direktsprung** Cm → C: gehalten C, G, C, G · bewegt E♭→E (+1)
- **Kommentar:** c-Moll – A♭ – E – C: jeder Schritt hält einen Ton (C, dann G♯/A♭, dann E); die Krise öffnet sich über das Staunen.
- **Rhythmische Entwicklung:** R33 Pauken-Drama → R39 Große Auflösung
- **Motivisch / textural:** M30 Schicksalsmotiv → M26 Triumphruf (Endung, Aufbau O08)
- **Geeignete Zwischenzustände:** A♭ → E · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF13_Persoenliche_Krise_-_emotionale_Ueberwindung.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### AF14 · Prärie → Morgendämmerung

- **Ausgang:** H09 Weite Prärie, Akkord 1 · **Ziel:** H10 Morgen auf der Prärie, Akkord 2
- **Typ:** Farbton hinzu · Pedal C

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:sus2` | Csus2 | 8 | 36 (C) ‖ 50 67 72 74 79  [D G C D G] |
| `0:add9` | Cadd9 | 8 | 36 (C) ‖ 50 52 67 72 74 79  [D E G C D G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Csus2 → Cadd9 | D, G, C, D, G | – | – | E | C, D, G | liegt |

- **Direktsprung** Csus2 → Cadd9: gehalten D, G, C, D, G · bewegt – · setzt ein E
- **Kommentar:** Die Terz E tritt als neue Stimme hinzu; alle anderen Töne bleiben.
- **Rhythmische Entwicklung:** R01 Prärie-Atem → R15 Harfenwelle
- **Motivisch / textural:** M01 Weite Quinte → M18 Lydische Entdeckung (Fragment)
- **Geeignete Zwischenzustände:** keine nötig (ein Schritt) · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF14_Praerie_-_Morgendaemmerung.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### AF15 · Landstraße → Zugfenster

- **Ausgang:** H05 Einsame Landstraße, Akkord 4 · **Ziel:** H36 Am Zugfenster, Akkord 1
- **Typ:** Moll → Dur

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:m` | Cm | 4 | 36 (C) ‖ 51 55 60 63  [E♭ G C E♭] |
| `0:madd9` | Cm(add9) | 4 | 36 (C) ‖ 48 50 55 60 63  [C D G C E♭] |
| `0:add9` | Cadd9 | 8 | 36 (C) ‖ 48 50 55 60 64  [C D G C E] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Cm → Cm(add9) | G, C, E♭ | E♭→D (-1) | – | C | C, E♭, G | liegt |
| 2 | Cm(add9) → Cadd9 | C, D, G, C | E♭→E (+1) | – | – | C, D, G | liegt |

- **Direktsprung** Cm → Cadd9: gehalten G, C · bewegt E♭→D (-1), E♭→D (-1) · setzt ein E
- **Kommentar:** Eine Stimme gleitet von E♭ zur None D, eine neue Stimme verdoppelt C; danach steigt die verbliebene Terz E♭ nach E.
- **Rhythmische Entwicklung:** R08 Einzelne Klaviertöne → R11 Klavierteppich
- **Motivisch / textural:** M03 Einsames Horn (Endung „aufgehellt“)
- **Geeignete Zwischenzustände:** Cm(add9) · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF15_Landstrasse_-_Zugfenster.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### AF16 · Kleinstadt → unheimliche Kleinstadt

- **Ausgang:** H45 Kleinstadt am Morgen, Akkord 1 · **Ziel:** H28 Leere Hauptstraße bei Nacht, Akkord 2
- **Typ:** Dur → übermäßig → hexatonischer Pol

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:M` | C | 4 | 36 (C) ‖ 52 55 60 67  [E G C G] |
| `0:aug` | C+ | 4 | 36 (C) ‖ 52 56 60 68  [E A♭ C A♭] |
| `4:M/0` | E/C | 8 | 36 (C) ‖ 52 56 59 68  [E A♭ B A♭] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | C → C+ | E, C | G→A♭ (+1), G→A♭ (+1) | – | – | C, E | liegt |
| 2 | C+ → E/C | E, A♭, A♭ | C→B (-1) | – | – | E, A♭ | liegt |

- **Direktsprung** C → E/C: gehalten E · bewegt G→A♭ (+1), C→B (-1), G→A♭ (+1)
- **Kommentar:** G steigt nach G♯, dann C nach B: aus C-Dur wird über C+ ein E-Dur-Klang über C – die vertraute Straße verfremdet sich. Mittlere Plausibilität: großer Farbsprung.
- **Rhythmische Entwicklung:** R26 Kleinstadt-Schritt → R36 Uhr im Flur
- **Motivisch / textural:** M16 Kleinstadt-Pfiff → M28 Schatten über der Hauptstraße
- **Geeignete Zwischenzustände:** C+ · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF16_Kleinstadt_-_unheimliche_Kleinstadt.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** mittel · **Stufe:** A – Grundmaterial

### AF17 · Zweifel → innerer Konflikt

- **Ausgang:** H33 Zweifel, Akkord 4 · **Ziel:** H32 Innerer Konflikt, Akkord 4
- **Typ:** Moll-Subdominante → ♭VI maj7

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `5:m` | Fm | 4 | 41 (F) ‖ 53 56 60 65  [F A♭ C F] |
| `8:maj7` | A♭maj7 | 4 | 32 (A♭) ‖ 51 56 60 63 67  [E♭ A♭ C E♭ G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Fm → A♭maj7 | A♭, C | F→E♭ (-2), F→E♭ (-2) | – | G | C, A♭ | F→A♭ |

- **Direktsprung** Fm → A♭maj7: gehalten A♭, C · bewegt F→E♭ (-2), F→E♭ (-2) · setzt ein G
- **Kommentar:** A♭ und C bleiben liegen, F sinkt nach E♭ und die große Septime G tritt als neue Stimme hinzu; der Bass geht von F nach A♭.
- **Rhythmische Entwicklung:** R05 Pastoraler Bass → R06 Dezimenbass
- **Motivisch / textural:** M11 Chromatischer Seufzer
- **Geeignete Zwischenzustände:** keine nötig (ein Schritt) · **Dauer gesamt:** 2 Takte · **Hörbeispiel:** `AF17_Zweifel_-_innerer_Konflikt.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### AF18 · Gefahr → Abenteuer

- **Ausgang:** H55 Gefahr, Akkord 1 · **Ziel:** H58 Abenteuer, Akkord 1
- **Typ:** Moll → Dur über ♭VII

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:m` | Cm | 4 | 36 (C) ‖ 48 55 60 63 67  [C G C E♭ G] |
| `10:M` | B♭ | 4 | 34 (B♭) ‖ 46 53 58 62 65  [B♭ F B♭ D F] |
| `0:M` | C | 8 | 36 (C) ‖ 48 55 60 64 67  [C G C E G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Cm → B♭ | – | C→B♭ (-2), G→F (-2), C→B♭ (-2), E♭→D (-1), G→F (-2) | – | – | – | C→B♭ |
| 2 | B♭ → C | – | B♭→C (+2), F→G (+2), B♭→C (+2), D→E (+2), F→G (+2) | – | – | – | B♭→C |

- **Direktsprung** Cm → C: gehalten C, G, C, G · bewegt E♭→E (+1)
- **Kommentar:** c-Moll über B♭-Dur nach C-Dur: kein gemeinsamer Ton, alle Stimmen gleiten in Ganz- und Halbtonschritten; die Terz kehrt als E zurück.
- **Rhythmische Entwicklung:** R32 Drama-Ostinato → R29 Copland-Akzentgruppen
- **Motivisch / textural:** M31 Gefahr → M25 Aufbruchsruf
- **Geeignete Zwischenzustände:** B♭ · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF18_Gefahr_-_Abenteuer.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### AF19 · Abenteuer → Triumph

- **Ausgang:** H58 Abenteuer, Akkord 2 · **Ziel:** H69 Triumph, Akkord 1
- **Typ:** subtonale Kadenz

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `10:M` | B♭ | 4 | 34 (B♭) ‖ 41 50 53 58  [F D F B♭] |
| `5:M` | F | 4 | 29 (F) ‖ 41 48 53 57  [F C F A] |
| `0:M` | C | 8 | 36 (C) ‖ 43 48 52 55  [G C E G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | B♭ → F | F, F | D→C (-2), B♭→A (-1) | – | – | F | B♭→F |
| 2 | F → C | C | F→G (+2), F→E (-1), A→G (-2) | – | – | C | F→C |

- **Direktsprung** B♭ → C: gehalten – · bewegt F→G (+2), D→C (-2), F→E (-1), B♭→C (+2)
- **Kommentar:** ♭VII–IV–I: dieselbe Geste, größer gesetzt.
- **Rhythmische Entwicklung:** R29 Copland-Akzentgruppen → R39 Große Auflösung
- **Motivisch / textural:** M25 Aufbruchsruf → M26 Triumphruf
- **Geeignete Zwischenzustände:** F · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF19_Abenteuer_-_Triumph.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### AF20 · Sturm → Kampf um die Farm

- **Ausgang:** H56 Sturm über den Feldern, Akkord 2 · **Ziel:** H63 Kampf um die Farm, Akkord 8
- **Typ:** äolischer Anlauf → Dur

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `8:M` | A♭ | 4 | 32 (A♭) ‖ 48 56 60 63  [C A♭ C E♭] |
| `10:M` | B♭ | 4 | 34 (B♭) ‖ 46 58 62 65  [B♭ B♭ D F] |
| `0:M` | C | 8 | 36 (C) ‖ 48 60 64 67  [C C E G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | A♭ → B♭ | – | C→B♭ (-2), A♭→B♭ (+2), C→D (+2), E♭→F (+2) | – | – | – | A♭→B♭ |
| 2 | B♭ → C | – | B♭→C (+2), B♭→C (+2), D→E (+2), F→G (+2) | – | – | – | B♭→C |

- **Direktsprung** A♭ → C: gehalten C, C · bewegt A♭→G (-1), E♭→E (+1)
- **Kommentar:** Der Anlauf ♭VI–♭VII endet diesmal in Dur statt in Moll.
- **Rhythmische Entwicklung:** R33 Pauken-Drama → R29 Copland-Akzentgruppen
- **Motivisch / textural:** M29 Gewitter → M26 Triumphruf
- **Geeignete Zwischenzustände:** B♭ · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF20_Sturm_-_Kampf_um_die_Farm.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### AF21 · Uhr im Flur → Verfolgung

- **Ausgang:** H29 Uhr im Flur, Akkord 1 · **Ziel:** H57 Verfolgung, Akkord 2
- **Typ:** Moll → Kleinterzkette

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:m` | Cm | 4 | 36 (C) ‖ 48 55 60 63 67  [C G C E♭ G] |
| `3:m` | E♭m | 4 | 39 (E♭) ‖ 46 54 58 63 66  [B♭ F♯ B♭ E♭ F♯] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Cm → E♭m | E♭ | C→B♭ (-2), G→F♯ (-1), C→B♭ (-2), G→F♯ (-1) | – | – | E♭ | C→E♭ |

- **Direktsprung** Cm → E♭m: gehalten E♭ · bewegt C→B♭ (-2), G→F♯ (-1), C→B♭ (-2), G→F♯ (-1)
- **Kommentar:** c-Moll nach es-Moll: E♭ bleibt, die anderen Stimmen gleiten.
- **Rhythmische Entwicklung:** R36 Uhr im Flur → R32 Drama-Ostinato
- **Motivisch / textural:** M28 Schatten über der Hauptstraße → M31 Gefahr
- **Geeignete Zwischenzustände:** keine nötig (ein Schritt) · **Dauer gesamt:** 2 Takte · **Hörbeispiel:** `AF21_Uhr_im_Flur_-_Verfolgung.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### AF22 · Flussnebel → Abendlicht

- **Ausgang:** H20 Flussnebel am Morgen, Akkord 2 · **Ziel:** H18 Abendlicht am Fluss, Akkord 1
- **Typ:** lydisch → ionisch über Pedal · Pedal C

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `2:add9/0` | Dadd9/C | 8 | 36 (C) ‖ 50 54 57 64 69  [D F♯ A E A] |
| `0:maj7` | Cmaj7 | 4 | 36 (C) ‖ 48 55 59 64 67  [C G B E G] |
| `0:M6` | C6 | 4 | 36 (C) ‖ 48 55 57 64 67  [C G A E G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Dadd9/C → Cmaj7 | E | D→C (-2), F♯→G (+1), A→B (+2), A→G (-2) | – | – | E | liegt |
| 2 | Cmaj7 → C6 | C, G, E, G | B→A (-2) | – | – | C, E, G | liegt |

- **Direktsprung** Dadd9/C → C6: gehalten A, E, A · bewegt D→C (-2), F♯→G (+1)
- **Kommentar:** E bleibt liegen, F♯ löst sich nach G, D sinkt nach C, A teilt sich nach B und G; danach weicht die Septime B der Sexte A.
- **Rhythmische Entwicklung:** R15 Harfenwelle → R11 Klavierteppich
- **Motivisch / textural:** M18 Lydische Entdeckung → M05 Abendlied am Fluss
- **Geeignete Zwischenzustände:** Cmaj7 · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF22_Flussnebel_-_Abendlicht.mid`
- **Zeitliche Verträglichkeit:** nein · **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### AF23 · Kornfeld → Würde

- **Ausgang:** H13 Wind im Kornfeld, Akkord 4 · **Ziel:** H42 Würde, Akkord 1
- **Typ:** gleicher Klang, neuer Bass, dann Choral

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:sus2/7` | Csus2/G | 4 | 31 (G) ‖ 50 55 60 67  [D G C G] |
| `7:sus4` | Gsus4 | 4 | 31 (G) ‖ 50 55 60 67  [D G C G] |
| `0:M` | C | 8 | 36 (C) ‖ 52 55 60 67  [E G C G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Csus2/G → Gsus4 | D, G, C, G | – | – | – | C, D, G | liegt |
| 2 | Gsus4 → C | G, C, G | D→E (+2) | – | – | C, G | G→C |

- **Direktsprung** Csus2/G → C: gehalten G, C, G · bewegt D→E (+2)
- **Kommentar:** Über G liegt die Fläche, der Quartvorhalt bündelt sie, dann der Choral auf C.
- **Rhythmische Entwicklung:** R16 Synthesizer-Puls → R37 Choral in Halben
- **Motivisch / textural:** M01 Weite Quinte → M22 Würdige Melodie
- **Geeignete Zwischenzustände:** Gsus4 · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF23_Kornfeld_-_Wuerde.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### AF24 · Leere Straße → Schicksal

- **Ausgang:** H28 Leere Hauptstraße bei Nacht, Akkord 1 · **Ziel:** H52 Schicksalsschlag, Akkord 3
- **Typ:** Moll-Medianten → Neapolitaner

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:m` | Cm | 8 | 36 (C) ‖ 51 55 60 67  [E♭ G C G] |
| `8:M` | A♭ | 4 | 32 (A♭) ‖ 51 56 60 68  [E♭ A♭ C A♭] |
| `1:M/5` | D♭/F | 4 | 29 (F) ‖ 53 56 61 68  [F A♭ D♭ A♭] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Cm → A♭ | E♭, C | G→A♭ (+1), G→A♭ (+1) | – | – | C, E♭ | C→A♭ |
| 2 | A♭ → D♭/F | A♭, A♭ | E♭→F (+2), C→D♭ (+1) | – | – | A♭ | A♭→F |

- **Direktsprung** Cm → D♭/F: gehalten – · bewegt E♭→F (+2), G→A♭ (+1), C→D♭ (+1), G→A♭ (+1)
- **Kommentar:** Vom Pedal-Moll über ♭VI in den neapolitanischen Sextakkord – die Bedrohung wird Tragödie.
- **Rhythmische Entwicklung:** R35 Tiefer Herzschlag → R33 Pauken-Drama
- **Motivisch / textural:** M28 Schatten über der Hauptstraße → M30 Schicksalsmotiv
- **Geeignete Zwischenzustände:** A♭ · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF24_Leere_Strasse_-_Schicksal.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** mittel · **Stufe:** A – Grundmaterial

### AF25 · Veranda → Kleinstadt

- **Ausgang:** H22 Veranda am Abend, Akkord 5 · **Ziel:** H45 Kleinstadt am Morgen, Akkord 4
- **Typ:** Pedal löst sich, Bass beginnt zu gehen

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:M` | C | 4 | 36 (C) ‖ 52 55 60 67  [E G C G] |
| `9:m7` | Am7 | 4 | 33 (A) ‖ 52 55 57 60 67  [E G A C G] |
| `2:m7` | Dm7 | 4 | 38 (D) ‖ 50 53 57 60 69  [D F A C A] |
| `7:7` | G7 | 4 | 31 (G) ‖ 50 53 55 59 67  [D F G B G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | C → Am7 | E, G, C, G | – | – | A | C, E, G | C→A |
| 2 | Am7 → Dm7 | A, C | E→D (-2), G→F (-2), G→A (+2) | – | – | C, A | A→D |
| 3 | Dm7 → G7 | D, F | A→G (-2), C→B (-1), A→G (-2) | – | – | D, F | D→G |

- **Direktsprung** C → G7: gehalten G, G · bewegt E→F (+1), C→B (-1) · setzt ein D
- **Kommentar:** Zur Tonika tritt A als neue Stimme (Am7 über A), dann Quintfallkette mit Sekundschritten; der Bass verlässt das Pedal.
- **Rhythmische Entwicklung:** R13 Gitarren-Picking → R26 Kleinstadt-Schritt
- **Motivisch / textural:** M06 Veranda-Frage → M16 Kleinstadt-Pfiff
- **Geeignete Zwischenzustände:** Am7 → Dm7 · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF25_Veranda_-_Kleinstadt.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### AF26 · Lamento → Versöhnung

- **Ausgang:** H03 Leeres Klassenzimmer, Akkord 5 · **Ziel:** H65 Versöhnung, Akkord 7
- **Typ:** Moll-Klage → Dur-Septnonklang

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `8:maj7` | A♭maj7 | 4 | 32 (A♭) ‖ 51 56 60 67  [E♭ A♭ C G] |
| `5:maj9` | Fmaj9 | 4 | 29 (F) ‖ 52 57 60 65 67  [E A C F G] |
| `0:M/4` | C/E | 4 | 40 (E) ‖ 52 55 60 64 67  [E G C E G] |
| `0:add9` | Cadd9 | 4 | 36 (C) ‖ 50 52 55 60 64 67  [D E G C E G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | A♭maj7 → Fmaj9 | C, G | E♭→E (+1), A♭→A (+1) | – | F | C, G | A♭→F |
| 2 | Fmaj9 → C/E | E, C, G | A→G (-2), F→E (-1) | – | – | C, E, G | F→E |
| 3 | C/E → Cadd9 | E, G, C, E, G | – | – | D | C, E, G | E→C |

- **Direktsprung** A♭maj7 → Cadd9: gehalten C · bewegt E♭→D (-1), A♭→G (-1), G→E (-3)
- **Kommentar:** A♭maj7 und Fmaj9 teilen C und G; A♭ steigt nach A, E♭ nach E – der Schmerz wird weich.
- **Rhythmische Entwicklung:** R08 Einzelne Klaviertöne → R09 Klavier-Wiege
- **Motivisch / textural:** M03 Einsames Horn → M04 Hoffnungsantwort
- **Geeignete Zwischenzustände:** Fmaj9 → C/E · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF26_Lamento_-_Versoehnung.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### AF27 · Würde → Heimkehr

- **Ausgang:** H42 Würde, Akkord 6 · **Ziel:** H64 Heimkehr, Akkord 5
- **Typ:** Choral → Hymnus mit Moll-Plagal

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `9:m` | Am | 4 | 33 (A) ‖ 48 57 64 69  [C A E A] |
| `5:M` | F | 4 | 29 (F) ‖ 48 57 65 69  [C A F A] |
| `5:m` | Fm | 4 | 29 (F) ‖ 48 56 65 68  [C A♭ F A♭] |
| `0:M/7` | C/G | 4 | 31 (G) ‖ 48 55 64 67  [C G E G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Am → F | C, A, A | E→F (+1) | – | – | C, A | A→F |
| 2 | F → Fm | C, F | A→A♭ (-1), A→A♭ (-1) | – | – | C, F | liegt |
| 3 | Fm → C/G | C | A♭→G (-1), F→E (-1), A♭→G (-1) | – | – | C | F→G |

- **Direktsprung** Am → C/G: gehalten C, E · bewegt A→G (-2), A→G (-2)
- **Kommentar:** a-Moll und F-Dur teilen A und C, E steigt nach F; dann sinkt A nach A♭ (iv) und weiter nach G (I⁶₄).
- **Rhythmische Entwicklung:** R37 Choral in Halben → R38 Choral in Vierteln
- **Motivisch / textural:** M22 Würdige Melodie → M23 Heimkehr-Hymne
- **Geeignete Zwischenzustände:** F → Fm · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF27_Wuerde_-_Heimkehr.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** sehr hoch · **Stufe:** A – Grundmaterial

### AF28 · Schaukelstuhl → Album der Großeltern

- **Ausgang:** H23 Schaukelstuhl, Akkord 3 · **Ziel:** H39 Album der Großeltern, Akkord 4
- **Typ:** Dreier bleibt, Harmonik wird jazzig

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `9:m` | Am | 4 | 33 (A) ‖ 52 57 60 69  [E A C A] |
| `9:m7` | Am7 | 4 | 33 (A) ‖ 52 55 57 60 69  [E G A C A] |
| `2:m7` | Dm7 | 4 | 38 (D) ‖ 50 53 57 60 69  [D F A C A] |
| `7:7` | G7 | 4 | 31 (G) ‖ 50 53 55 59 67  [D F G B G] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Am → Am7 | E, A, C, A | – | – | G | C, E, A | liegt |
| 2 | Am7 → Dm7 | A, C, A | E→D (-2), G→F (-2) | – | – | C, A | A→D |
| 3 | Dm7 → G7 | D, F | A→G (-2), C→B (-1), A→G (-2) | – | – | D, F | D→G |

- **Direktsprung** Am → G7: gehalten – · bewegt E→F (+1), A→G (-2), C→B (-1), A→G (-2) · setzt ein D
- **Kommentar:** Zur a-Moll-Tonika tritt die Septime G, dann führt die Quintfallkette weiter.
- **Rhythmische Entwicklung:** R19 Veranda-Walzer (3/4-Zyklus) bleibt
- **Motivisch / textural:** M09 Fragende Sexte → M10 Warme Gegenstimme
- **Geeignete Zwischenzustände:** Am7 → Dm7 · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF28_Schaukelstuhl_-_Album_der_Grosseltern.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

### AF29 · Unheimliches Kinderlied → Sommernachmittag (Rückweg)

- **Ausgang:** H31 Unheimliches Kinderlied, Akkord 1 · **Ziel:** H25 Sommernachmittag, Akkord 1
- **Typ:** Tritonus-Pedal → Tonika-Pedal

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:M/6` | C/F♯ | 4 | 30 (F♯) ‖ 52 55 60 67  [E G C G] |
| `0:M` | C | 4 | 36 (C) ‖ 52 55 60 67  [E G C G] |
| `0:69` | C6/9 | 8 | 36 (C) ‖ 50 52 55 60 69  [D E G C A] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | C/F♯ → C | E, G, C, G | – | – | – | C, E, G | F♯→C |
| 2 | C → C6/9 | E, G, C | G→A (+2) | – | D | C, E, G | liegt |

- **Direktsprung** C/F♯ → C6/9: gehalten E, G, C · bewegt G→A (+2) · setzt ein D
- **Kommentar:** Nur der Bass wechselt (F♯ → C), dann treten Sexte und None hinzu. Die Oberstimmen bleiben.
- **Rhythmische Entwicklung:** R36 Uhr im Flur → R13 Gitarren-Picking
- **Motivisch / textural:** M27 Verzerrtes Kinderlied → M14 Sommerflug
- **Geeignete Zwischenzustände:** C · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF29_Unheimliches_Kinderlied_-_Sommernachmittag_Rueckweg.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** mittel · **Stufe:** A – Grundmaterial

### AF30 · Entdeckung → Überwindung

- **Ausgang:** H49 Entdeckungsfreude, Akkord 3 · **Ziel:** H61 Überwindung, Akkord 1
- **Typ:** lydisch → Medianten

| Zustand | in C | Dauer | Voicing (MIDI) |
|---|---|---|---|
| `0:maj7` | Cmaj7 | 4 | 36 (C) ‖ 48 55 59 64  [C G B E] |
| `4:M` | E | 4 | 40 (E) ‖ 47 56 59 64  [B A♭ B E] |
| `8:M` | A♭ | 4 | 32 (A♭) ‖ 48 56 60 63  [C A♭ C E♭] |
| `0:M` | C | 4 | 36 (C) ‖ 48 55 60 64  [C G C E] |

| Schritt | Wechsel | gehalten | bewegt (HT) | endet | setzt ein | gemeinsame Tonklassen | Bass |
|---|---|---|---|---|---|---|---|
| 1 | Cmaj7 → E | B, E | C→B (-1), G→A♭ (+1) | – | – | E, B | C→E |
| 2 | E → A♭ | A♭ | B→C (+1), B→C (+1), E→E♭ (-1) | – | – | A♭ | E→A♭ |
| 3 | A♭ → C | C, C | A♭→G (-1), E♭→E (+1) | – | – | C | A♭→C |

- **Direktsprung** Cmaj7 → C: gehalten C, G, E · bewegt B→C (+1)
- **Kommentar:** Cmaj7 enthält E und B – daraus wird E-Dur; dann die Großterzkette zurück nach C.
- **Rhythmische Entwicklung:** R15 Harfenwelle → R39 Große Auflösung
- **Motivisch / textural:** M18 Lydische Entdeckung → M24 Erfüllungsbogen
- **Geeignete Zwischenzustände:** E → A♭ · **Dauer gesamt:** 4 Takte · **Hörbeispiel:** `AF30_Entdeckung_-_Ueberwindung.mid`
- **Zeitliche Verträglichkeit:** ja · **Plausibilität:** hoch · **Stufe:** A – Grundmaterial

## Intensitätsleitern

Jedes Modell einer Leiter enthält den Ankerkern (Tonmenge) – er bleibt beim Wechsel zur nächsten Stufe als Drehpunkt liegen.

- **AL1 Geborgenheit → Erfüllung** (Ankerkern {C, E, G}): H22 Veranda am Abend (Y 0,10) → H24 Großmutters Küche (Y 0,17) → H45 Kleinstadt am Morgen (Y 0,32) → H42 Würde (Y 0,48) → H64 Heimkehr (Y 0,70) → H69 Triumph (Y 0,88) → H70 Hymne der Ebene (Y 0,94)
- **AL2 Weite → Abenteuer** (Ankerkern {C, G}): H09 Weite Prärie (Y 0,03) → H10 Morgen auf der Prärie (Y 0,07) → H13 Wind im Kornfeld (Y 0,11) → H35 Auf der Landstraße (Y 0,36) → H58 Abenteuer (Y 0,76) → H59 Ritt über die Ebene (Y 0,82)
- **AL3 Einsamkeit → Überwindung** (Ankerkern {C, G}): H01 Verlassene Farm (Y 0,03) → H05 Einsame Landstraße (Y 0,10) → H32 Innerer Konflikt (Y 0,28) → H33 Zweifel (Y 0,36) → H60 Entschlossenheit (Y 0,70) → H61 Überwindung (Y 0,90)
- **AL4 Unheimlich → Gefahr → Schicksal** (Ankerkern {C, E♭, G}): H28 Leere Hauptstraße bei Nacht (Y 0,36) → H29 Uhr im Flur (Y 0,46) → H55 Gefahr (Y 0,64) → H52 Schicksalsschlag (Y 0,80) → H53 Verlust (Y 0,90)
- **AL5 Intimes Klavier → Orchester** (Ankerkern {C, E, G}): H21 Stiller Teich (Y 0,08) → H15 Brief von zuhause (Y 0,18) → H38 Bittersüße Nostalgie (Y 0,26) → H46 Zwei Freunde (Y 0,40) → H42 Würde (Y 0,48) → H64 Heimkehr (Y 0,70) → H71 Erfüllung (Y 0,80) → H70 Hymne der Ebene (Y 0,94)

## Nachbarschaften aller Modelle

| Modell | Nachbar 1 | Nachbar 2 | Nachbar 3 | Nachbar 4 |
|---|---|---|---|---|
| H01 Verlassene Farm | H04 (1→1, 0 HT, Morph) | H08 (1→8, 0 HT, Morph) | H02 (4→1, 2 HT, Morph) | H12 (4→2, 0 HT, Morph) |
| H02 Rostige Windmühle | H03 (2→6, 0 HT, Morph) | H04 (4→3, 0 HT, Morph) | H05 (2→1, 1 HT, Morph) | H34 (2→4, 0 HT, Morph) |
| H03 Leeres Klassenzimmer | H02 (6→2, 0 HT, Morph) | H05 (1→4, 0 HT, Morph) | H06 (3→2, 0 HT, Morph) | H08 (1→1, 0 HT, Morph) |
| H04 Staub und Wind | H02 (3→4, 0 HT, Morph) | H01 (1→1, 0 HT, Morph) | H08 (1→8, 0 HT, Morph) | H30 (2→2, 1 HT, Morph) |
| H05 Einsame Landstraße | H03 (4→1, 0 HT, Morph) | H07 (3→3, 0 HT, Morph) | H08 (4→1, 0 HT, Morph) | H11 (1→1, 0 HT, Morph) |
| H06 Regen am Fenster | H11 (5→3, 0 HT, Morph) | H03 (2→3, 0 HT, Morph) | H09 (5→4, 0 HT, Morph) | H17 (1→3, 0 HT, Morph) |
| H07 Verblasstes Foto | H12 (5→4, 0 HT, Morph) | H09 (1→2, 0 HT, Morph) | H05 (3→3, 0 HT, Morph) | H10 (1→2, 0 HT, Morph) |
| H08 Hügel der Ahnen | H34 (1→1, 0 HT, Morph) | H05 (1→4, 0 HT, Morph) | H03 (1→1, 0 HT, Morph) | H32 (1→1, 0 HT, Morph) |
| H09 Weite Prärie | H12 (1→4, 0 HT, Morph) | H10 (2→2, 0 HT, Morph) | H07 (2→1, 0 HT, Morph) | H11 (4→3, 0 HT, Morph) |
| H10 Morgen auf der Prärie | H13 (4→1, 0 HT, Morph) | H14 (2→1, 0 HT, Morph) | H09 (2→2, 0 HT, Morph) | H16 (3→1, 0 HT, Morph) |
| H11 Stimmen im Feld | H06 (3→5, 0 HT, Morph) | H09 (3→4, 0 HT, Morph) | H05 (1→1, 0 HT, Morph) | H07 (1→1, 1 HT, Morph) |
| H12 Fernes Gewitter | H09 (4→1, 0 HT, Morph) | H07 (4→5, 0 HT, Morph) | H10 (4→4, 0 HT, Morph) | H13 (4→1, 0 HT, Morph) |
| H13 Wind im Kornfeld | H10 (1→4, 0 HT, Morph) | H09 (1→1, 0 HT, Morph) | H07 (1→5, 0 HT, Morph) | H12 (1→4, 0 HT, Morph) |
| H14 Stille Sehnsucht | H10 (1→2, 0 HT, Morph) | H15 (2→6, 0 HT, Morph) | H19 (3→3, 0 HT, Morph) | H21 (1→1, 0 HT, Morph) |
| H15 Brief von zuhause | H41 (4→2, 0 HT, Morph) | H38 (7→3, 0 HT, Morph) | H14 (6→2, 0 HT, Morph) | H21 (6→3, 0 HT, Morph) |
| H16 Nachdenkliche Erinnerung | H10 (1→3, 0 HT, Morph) | H39 (4→8, 0 HT, Morph) | H19 (3→5, 0 HT, Morph) | H21 (4→8, 0 HT, Morph) |
| H17 Lagerfeuer | H10 (4→3, 1 HT, Morph) | H15 (4→4, 0 HT, Morph) | H14 (2→4, 1 HT, Morph) | H16 (4→1, 1 HT, Morph) |
| H18 Abendlicht am Fluss | H21 (1→3, 0 HT, Morph) | H20 (3→1, 0 HT, Morph) | H19 (1→4, 1 HT, Morph) | H15 (1→6, 0 HT, Morph) |
| H19 Morgen am See | H21 (6→8, 0 HT, Morph) | H14 (3→3, 0 HT, Morph) | H10 (1→1, 0 HT, Morph) | H16 (5→3, 0 HT, Morph) |
| H20 Flussnebel am Morgen | H18 (1→3, 0 HT, Morph) | H24 (1→1, 1 HT, Morph) | H21 (1→4, 1 HT, Morph) | H22 (1→5, 1 HT, Morph) |
| H21 Stiller Teich | H19 (8→6, 0 HT, Morph) | H18 (3→1, 0 HT, Morph) | H14 (1→1, 0 HT, Morph) | H15 (3→6, 0 HT, Morph) |
| H22 Veranda am Abend | H23 (1→8, 0 HT, Morph) | H24 (2→5, 0 HT, Morph) | H26 (1→6, 0 HT, Morph) | H25 (1→3, 0 HT, Morph) |
| H23 Schaukelstuhl | H22 (8→1, 0 HT, Morph) | H26 (8→6, 0 HT, Morph) | H25 (8→3, 0 HT, Morph) | H27 (1→1, 0 HT, Morph) |
| H24 Großmutters Küche | H22 (1→5, 0 HT, Morph) | H41 (3→3, 0 HT, Morph) | H45 (3→2, 0 HT, Morph) | H23 (1→1, 0 HT, Morph) |
| H25 Sommernachmittag | H26 (2→2, 0 HT, Morph) | H23 (2→9, 0 HT, Morph) | H27 (4→7, 0 HT, Morph) | H22 (2→4, 0 HT, Morph) |
| H26 Barfuß im Gras | H25 (2→2, 0 HT, Morph) | H23 (2→9, 0 HT, Morph) | H22 (1→3, 0 HT, Morph) | H27 (3→1, 0 HT, Morph) |
| H27 Kinderspiel im Hof | H25 (7→4, 0 HT, Morph) | H23 (1→1, 0 HT, Morph) | H26 (1→3, 0 HT, Morph) | H22 (1→5, 0 HT, Morph) |
| H28 Leere Hauptstraße bei Nacht | H30 (1→3, 0 HT, Morph) | H29 (1→1, 0 HT, Morph) | H34 (1→1, 0 HT, Morph) | H32 (1→1, 0 HT, Morph) |
| H29 Uhr im Flur | H31 (8→4, 1 HT, Morph) | H28 (1→1, 0 HT, Morph) | H57 (1→1, 0 HT, Morph) | H55 (6→8, 0 HT, Morph) |
| H30 Geheimnis hinter der Scheune | H28 (3→1, 0 HT, Morph) | H34 (3→1, 0 HT, Morph) | H29 (3→1, 0 HT, Morph) | H08 (3→1, 0 HT, Morph) |
| H31 Unheimliches Kinderlied | H29 (4→8, 1 HT, Morph) | H57 (1→1, 1 HT, Morph) | H37 (1→1, 0 HT, Morph) | H28 (1→1, 1 HT, Morph) |
| H32 Innerer Konflikt | H34 (1→1, 0 HT, Morph) | H33 (3→3, 0 HT, Morph) | H08 (1→1, 0 HT, Morph) | H05 (6→3, 0 HT, Morph) |
| H33 Zweifel | H32 (3→3, 0 HT, Morph) | H35 (3→3, 0 HT, Morph) | H37 (3→6, 0 HT, Morph) | H36 (1→1, 0 HT, Morph) |
| H34 Schlaflose Nacht | H08 (1→1, 0 HT, Morph) | H32 (1→1, 0 HT, Morph) | H05 (1→4, 0 HT, Morph) | H30 (1→3, 0 HT, Morph) |
| H35 Auf der Landstraße | H33 (2→5, 0 HT, Morph) | H37 (1→1, 0 HT, Morph) | H38 (5→7, 0 HT, Morph) | H32 (3→3, 0 HT, Morph) |
| H36 Am Zugfenster | H39 (8→8, 0 HT, Morph) | H42 (7→3, 0 HT, Morph) | H40 (5→7, 0 HT, Morph) | H33 (1→1, 0 HT, Morph) |
| H37 Flussabwärts | H35 (1→1, 0 HT, Morph) | H33 (6→3, 0 HT, Morph) | H36 (6→5, 1 HT, Morph) | H32 (6→3, 0 HT, Morph) |
| H38 Bittersüße Nostalgie | H39 (2→5, 0 HT, Morph) | H15 (3→7, 0 HT, Morph) | H41 (5→1, 0 HT, Morph) | H40 (3→7, 0 HT, Morph) |
| H39 Album der Großeltern | H38 (5→2, 0 HT, Morph) | H36 (8→8, 0 HT, Morph) | H40 (1→1, 0 HT, Morph) | H16 (8→4, 0 HT, Morph) |
| H40 Goldene Erinnerung | H39 (1→1, 0 HT, Morph) | H38 (4→4, 0 HT, Morph) | H42 (3→3, 0 HT, Morph) | H46 (3→6, 0 HT, Morph) |
| H41 Erinnerung an den Sommer | H15 (2→4, 0 HT, Morph) | H38 (1→5, 0 HT, Morph) | H40 (3→2, 0 HT, Morph) | H39 (3→2, 0 HT, Morph) |
| H42 Würde | H44 (1→1, 0 HT, Morph) | H40 (3→3, 0 HT, Morph) | H43 (1→1, 0 HT, Morph) | H36 (3→7, 0 HT, Morph) |
| H43 Der Veteran | H65 (1→2, 0 HT, Morph) | H44 (1→1, 0 HT, Morph) | H42 (1→1, 0 HT, Morph) | H66 (1→6, 0 HT, Morph) |
| H44 Stolz | H42 (1→1, 0 HT, Morph) | H43 (1→1, 0 HT, Morph) | H65 (1→2, 0 HT, Morph) | H60 (1→1, 0 HT, Morph) |
| H45 Kleinstadt am Morgen | H46 (3→6, 0 HT, Morph) | H47 (1→1, 0 HT, Morph) | H48 (1→1, 0 HT, Morph) | H24 (2→3, 0 HT, Morph) |
| H46 Zwei Freunde | H45 (6→3, 0 HT, Morph) | H40 (6→3, 0 HT, Morph) | H48 (1→1, 0 HT, Morph) | H42 (6→3, 0 HT, Morph) |
| H47 Kleinstadtkirche | H45 (1→1, 0 HT, Morph) | H48 (1→1, 0 HT, Morph) | H24 (1→1, 0 HT, Morph) | H51 (2→6, 0 HT, Morph) |
| H48 Schulweg | H49 (3→6, 0 HT, Morph) | H45 (1→1, 0 HT, Morph) | H47 (1→1, 0 HT, Morph) | H51 (2→6, 0 HT, Morph) |
| H49 Entdeckungsfreude | H51 (5→3, 0 HT, Morph) | H48 (6→3, 0 HT, Morph) | H67 (1→1, 0 HT, Morph) | H45 (5→2, 0 HT, Morph) |
| H50 Baumhaus | H67 (3→2, 0 HT, Morph) | H66 (1→6, 0 HT, Morph) | H48 (1→1, 0 HT, Morph) | H68 (3→4, 0 HT, Morph) |
| H51 Drachensteigen | H49 (2→7, 0 HT, Morph) | H48 (4→3, 0 HT, Morph) | H47 (4→4, 0 HT, Morph) | H45 (3→2, 0 HT, Morph) |
| H52 Schicksalsschlag | H54 (4→4, 0 HT, Morph) | H53 (1→1, 0 HT, Morph) | H55 (8→8, 0 HT, Morph) | H56 (1→1, 0 HT, Morph) |
| H53 Verlust | H52 (1→1, 0 HT, Morph) | H54 (1→1, 0 HT, Morph) | H59 (7→11, 0 HT, Morph) | H56 (1→1, 0 HT, Morph) |
| H54 Tragödie | H52 (4→4, 0 HT, Morph) | H57 (1→1, 0 HT, Morph) | H55 (1→1, 0 HT, Morph) | H53 (1→1, 0 HT, Morph) |
| H55 Gefahr | H57 (1→1, 0 HT, Morph) | H56 (1→1, 0 HT, Morph) | H29 (8→6, 0 HT, Morph) | H52 (8→8, 0 HT, Morph) |
| H56 Sturm über den Feldern | H55 (1→1, 0 HT, Morph) | H59 (7→11, 0 HT, Morph) | H58 (3→2, 0 HT, Morph) | H60 (2→6, 0 HT, Morph) |
| H57 Verfolgung | H55 (1→1, 0 HT, Morph) | H29 (1→1, 0 HT, Morph) | H54 (1→1, 0 HT, Morph) | H56 (1→1, 0 HT, Morph) |
| H58 Abenteuer | H59 (11→11, 0 HT, Morph) | H60 (1→1, 0 HT, Morph) | H63 (1→8, 0 HT, Morph) | H56 (2→3, 0 HT, Morph) |
| H59 Ritt über die Ebene | H58 (11→11, 0 HT, Morph) | H56 (11→7, 0 HT, Morph) | H61 (11→7, 0 HT, Morph) | H63 (8→2, 1 HT, Morph) |
| H60 Entschlossenheit | H58 (1→1, 0 HT, Morph) | H63 (1→8, 0 HT, Morph) | H44 (1→1, 0 HT, Morph) | H56 (3→3, 0 HT, Morph) |
| H61 Überwindung | H62 (1→1, 0 HT, Morph) | H63 (1→8, 0 HT, Morph) | H58 (1→1, 0 HT, Morph) | H59 (7→11, 0 HT, Morph) |
| H62 Durchbruch | H61 (1→1, 0 HT, Morph) | H63 (1→8, 0 HT, Morph) | H70 (6→6, 0 HT, Morph) | H64 (8→8, 0 HT, Morph) |
| H63 Kampf um die Farm | H61 (2→6, 0 HT, Morph) | H58 (4→2, 0 HT, Morph) | H60 (3→6, 0 HT, Morph) | H62 (8→1, 0 HT, Morph) |
| H64 Heimkehr | H65 (3→3, 0 HT, Morph) | H66 (8→1, 0 HT, Morph) | H68 (3→7, 0 HT, Morph) | H67 (8→1, 0 HT, Morph) |
| H65 Versöhnung | H64 (3→3, 0 HT, Morph) | H43 (2→1, 0 HT, Morph) | H66 (7→1, 0 HT, Morph) | H44 (2→1, 0 HT, Morph) |
| H66 Licht im Fenster | H67 (1→1, 0 HT, Morph) | H64 (1→8, 0 HT, Morph) | H68 (1→1, 0 HT, Morph) | H65 (1→7, 0 HT, Morph) |
| H67 Staunende Ankunft | H66 (1→1, 0 HT, Morph) | H50 (2→3, 0 HT, Morph) | H68 (1→1, 0 HT, Morph) | H64 (1→8, 0 HT, Morph) |
| H68 Familienfest | H71 (8→2, 0 HT, Morph) | H66 (1→1, 0 HT, Morph) | H67 (1→1, 0 HT, Morph) | H64 (1→8, 0 HT, Morph) |
| H69 Triumph | H71 (8→3, 0 HT, Morph) | H70 (1→1, 0 HT, Morph) | H68 (1→3, 0 HT, Morph) | H64 (1→1, 0 HT, Morph) |
| H70 Hymne der Ebene | H69 (1→1, 0 HT, Morph) | H71 (7→1, 0 HT, Morph) | H62 (6→6, 0 HT, Morph) | H68 (6→4, 0 HT, Morph) |
| H71 Erfüllung | H69 (3→8, 0 HT, Morph) | H68 (2→8, 0 HT, Morph) | H70 (1→7, 0 HT, Morph) | H66 (7→1, 0 HT, Morph) |

## Regulärer Wechsel empfohlen

40 weit entfernte Paare ohne glatten Drehpunkt (Liste in `daten/morphing.json`). Beispiele: H01 Verlassene Farm ↔ H14 Stille Sehnsucht; H01 Verlassene Farm ↔ H18 Abendlicht am Fluss; H01 Verlassene Farm ↔ H19 Morgen am See; H01 Verlassene Farm ↔ H20 Flussnebel am Morgen; H01 Verlassene Farm ↔ H22 Veranda am Abend; H01 Verlassene Farm ↔ H25 Sommernachmittag; H01 Verlassene Farm ↔ H36 Am Zugfenster; H01 Verlassene Farm ↔ H38 Bittersüße Nostalgie; H01 Verlassene Farm ↔ H39 Album der Großeltern; H01 Verlassene Farm ↔ H40 Goldene Erinnerung
