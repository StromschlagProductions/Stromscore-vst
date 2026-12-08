# 09 · UNRUHE und bedrohte Zwillinge

## Prinzip

Ein heller, geborgener Zustand soll durch UNRUHE zu einer bedrohten oder unheimlichen Variante **derselben** Welt werden. Vorbild ist der Doppelgebrauch derselben Farbe in Home Alone: Celesta und Glocken dienen einmal dem Zauber, einmal dem Spuk [BELEGT, Q8/Q11].

**Umsetzung:**

- Zu 16 hellen Modellen gibt es vorberechnete **Zwillinge** mit identischem Register, identischer Rolle und identischem Rhythmus.
- Verschoben werden nur einzelne Töne um einen Halbton (5→♯5, 5→♭5, 9→♭9, 3→♭3). Der Bass bleibt immer unverändert.
  - „leicht“: je Akkord ein Ton;
  - „stark“: je Akkord bis zu zwei Töne.
- Gemeinsame Tonmengen und Bewegungen sind berechnet und in `daten/zwillinge.csv` abgelegt.
- Die Engine blendet zwischen Original und Zwilling. Es braucht kein neues harmonisches Echtzeitverfahren, die Varianten sind statische Daten.

## Grundsätze

- **Entkopplung:** UNRUHE verändert Stabilität, nicht Färbung (X) oder Intensität (Y).
- **Auch in Ruhe:** Bei Y < 0,2 wirken die Zwillinge nur in Fläche und Arpeggio – leise Beklemmung statt Lärm.
- **Keine Tempo-Drift, keine erzwungene Rollenaktivierung, keine zusätzlichen Sperren.** Operatoren, die eine Schicht hinzufügen (XU10, XU11), wirken nur auf Rollen, die das Texturprofil ohnehin aktiv hat.
- **RISS** bleibt die vorhandene Funktion der Engine für UNRUHE 80–100 %; empfohlen wird, ihr Tonmaterial aus dem Zwilling „stark“ zu beziehen.

## Operatoren

| ID | Operator | Band | Regel | Färbung (X) | Intensität (Y) | Stufe | Vorbild |
|---|---|---|---|---|---|---|---|
| XU01 | Farbton-Trübung | 5–25 | Zwilling „leicht“ eines hellen Modells wird mit wachsendem Anteil eingeblendet (je Akkord genau ein verschobener Ton: 5→♯5, 5→♭5, 9→♭9 oder 3→♭3, siehe Zwillingsdaten). | hell: Ziel-Zwilling „leicht“ bleibt bis UNRUHE 40 vorherrschend. | bei Y < 0,2 nur in Langer Fläche und Arpeggio. | A | Q8/Q11 (Celesta-Doppelgebrauch: Zauber und Spuk) |
| XU02 | Offener Schluss | 10–30 | Die letzte Akkordposition jeder Periode wird durch ♭VI(maj7) bzw. IV ersetzt (vorberechnete Variante); kein Grundton auf der letzten Zählzeit der Melodie. | unabhängig | unabhängig | A | K46 (Q19 Elfman [FAN]) |
| XU03 | Driftende Innenstimme | 15–40 | Eine Innenstimme der Langen Fläche wandert chromatisch (3–♭3–2 oder 5–♯5) über die Periode und kehrt nicht zurück. | hell: 5–♯5; dunkel: 3–♭3–2. | bei Y < 0,2 in Ganzen. | A | K33/K34, Q8 (Schurkenmotiv) |
| XU04 | Bedrohter Zwilling „stark“ | 30–60 | Zwilling „stark“ (zwei verschobene Töne je Akkord) wird eingeblendet; Register, Rolle und Rhythmus bleiben identisch. | — | — | A | Grundlagenbericht Abschnitt 11 |
| XU05 | Spieluhr verstimmt sich | 30–55 | Arpeggio-Rolle wechselt auf einen unabhängigen Zyklus (spieluhr_3achtel bzw. spieluhr_5achtel), Tonfunktionen bleiben; Quinte wird Tritonus über den Zwilling. | — | nur wenn Arpeggio aktiv ist. | B | R2/R19, Ableitung |
| XU06 | Tritonus-Glocke | 40–65 | Tupfer/Stich erhalten zusätzlich den Ton Tonika+6 (♯4) in hoher Lage über dem Pedal. | hell: erst ab UNRUHE 55. | bei Y < 0,2 einmal pro 2 Takte. | B | Q4 (Murphy 2006), Gremlins [FAN] |
| XU07 | Hexatonischer Pol-Einschub | 45–70 | Ein Akkord der Periode (nie der erste) wird durch seinen hexatonischen Pol ersetzt (Dur ↔ Moll eine große Terz tiefer: C → a♭-Moll, c-Moll → E-Dur). | hell: höchstens einmal je zwei Perioden. | unabhängig | B | Q4 (Murphy 2014) |
| XU08 | Verfremdete Carol-Kadenz | 50–75 | V⁷ der Kadenz wird durch ♭II⁷ (Tritonus-Vertreter) oder vii°7 ersetzt; Auflösung in die Moll-Variante der Tonika. | — | — | B | Q23 (A Christmas Carol: Carol-Kadenzen unheimlich umgedeutet) |
| XU09 | Instabiler Bass | 55–80 | Kurzer Bass: NX-Hinführungen chromatisch, zusätzlicher Tritonus-Sprung je Takt; Pedal kann auf ♭2 wechseln (nur Langer Bass, Oberstimmen unverändert). | — | nur bei aktivem Bass. | A | Grundlagenbericht Abschnitt 11 |
| XU10 | Dreier gegen Vierer | 60–85 | Wenn Bass oder Tupfer aktiv sind: walzer_zyklus bzw. spieluhr_3achtel läuft mit halber Velocity zusätzlich. Keine neue Rolle wird erzwungen. | — | — | B | Gremlins/Grinch [FAN] |
| XU11 | Bitonale Schicht | 70–90 | Kurze Fläche (falls aktiv) spielt einen Dur-Dreiklang auf Grundton+6 parallel. | hell: erst ab UNRUHE 85. | bei Y < 0,3 nur ein gehaltener Klang pro Periode. | C | Ableitung |
| XU12 | RISS (vorhandene Engine-Funktion) | 80–100 | Bestehende RISS-Funktion der Engine (extreme dissonante Streichereinwürfe) bleibt unverändert. Empfehlung: Tonmaterial aus dem Zwilling „stark“ beziehen. | — | — | A | STROMSCORE-Bestand |

## Zwillinge (Tonmengen in C)

| Modell | Operationen | Original (C) | Zwilling leicht (Tonmengen) | Zwilling stark (Tonmengen) |
|---|---|---|---|---|
| H07 Magische Nacht | 9>b9, 5>#5 | Cadd9 · A♭/C · Cadd9 · A♭maj7/C | {C D♭ E G} · {C E A♭} · {C D♭ E G} · {C E G A♭} | {C D♭ E A♭} · {C E A♭} · {C D♭ E A♭} · {C E G A♭} |
| H08 Mondglanz | 5>#5, 9>b9 | Cmaj7 · D/C · C6/9 · D/C | {C E A♭ B} · {D F♯ B♭} · {C D E A♭ A} · {D F♯ B♭} | {C E A♭ B} · {D F♯ B♭} · {C D♭ E A♭ A} · {D F♯ B♭} |
| H10 Funkelnder Stern | 5>b5, 9>b9 | C · C°7 · C · Cadd9 | {C E F♯} · {C E♭ F♯ A} · {C E F♯} · {C D E F♯} | {C E F♯} · {C E♭ F♯ A} · {C E F♯} · {C D♭ E F♯} |
| H11 Schneefeld | 9>b9, 5>b5 | Csus2 · Cadd9 · Fsus2/C · C6/9 | {C D♭ G} · {C D♭ E G} · {C F F♯} · {C D♭ E G A} | {C D♭ F♯} · {C D♭ E F♯} · {C F F♯} · {C D♭ E F♯ A} |
| H12 Aufziehende Spieluhr | 5>b5, 3>b3 | C · C+ · C6 · C7 · F · Fm | {C E F♯} · {C E A♭} · {C E F♯ A} · {C E F♯ B♭} · {F A B} · {F A♭ B} | {C E F♯} · {C E A♭} · {C E F♯ A} · {C E F♯ B♭} · {F A B} · {F A♭ B} |
| H14 Kerzenlicht | 5>#5, 9>b9 | Cmaj7 · C6 · Cadd9 · Fmaj9/C | {C E A♭ B} · {C E A♭ A} · {C D E A♭} · {C E F F♯ A} | {C E A♭ B} · {C E A♭ A} · {C D♭ E A♭} · {C E F F♯ A} |
| H15 Stilles Zuhause | 5>#5, 9>b9 | C · F/C · Dm7/C · B♭/C · Fm/C · Cadd9 | {C E A♭} · {C F A} · {C D F B♭} · {D F♯ B♭} · {C F A♭} · {C D E A♭} | {C E A♭} · {C F A} · {C D F B♭} · {D F♯ B♭} · {C F A♭} · {C D♭ E A♭} |
| H16 Amen-Heimat | 5>#5, 9>b9 | C6 · Fadd9/C · C · F6 · C | {C E A♭ A} · {C F F♯ A} · {C E A♭} · {D♭ D F A} · {C E A♭} | {C E A♭ A} · {C F F♯ A} · {C E A♭} · {D♭ D F A} · {C E A♭} |
| H17 Moll-Plagal-Seufzer | 5>#5, 3>b3 | Cadd9 · F · Fm · C | {C D E A♭} · {D♭ F A} · {D♭ F A♭} · {C E A♭} | {C D E A♭} · {D♭ F A} · {D♭ F A♭} · {C E A♭} |
| H18 Kirchenlicht | 5>b5, 3>b3 | C · Fm/A♭ · C/G · G7 | {C E F♯} · {F A♭ B} · {C E G} · {D♭ F G B} | {C E F♯} · {F A♭ B} · {C E G} · {D♭ F G B} |
| H19 Kaminzimmer-Kreis | 5>b5, 9>b9 | Cmaj7 · A7 · Dm7 · G7 | {C E F♯ B} · {D♭ E♭ G A} · {C D F A♭} · {D♭ F G B} | {C E F♯ B} · {D♭ E♭ G A} · {C D F A♭} · {D♭ F G B} |
| H27 Zauberwalzer | 5>b5, 3>b3 | C · E♭ · F · G7 | {C E F♯} · {E♭ G A} · {F A B} · {D♭ F G B} | {C E F♯} · {E♭ G A} · {F A B} · {D♭ F G B} |
| H28 Glanzschleife | 5>#5, 9>b9 | Cmaj7 · A♭maj7 · Fmaj7 · G7sus4 | {C E A♭ B} · {C E G A♭} · {D♭ E F A} · {C E♭ F G} | {C E A♭ B} · {C E G A♭} · {D♭ E F A} · {C E♭ F G} |
| H36 Familien-Scherzo | 5>b5, 3>b3 | C · G7/B · C · F/A · C/G · Dm7 · G7 | {C E F♯} · {D♭ F G B} · {C E F♯} · {F A B} · {C E G} · {C D F A♭} · {D♭ F G B} | {C E F♯} · {D♭ F G B} · {C E F♯} · {F A B} · {C E G} · {C D F A♭} · {D♭ F G B} |
| H47 Hymnenbass | 5>b5, 3>b3 | C · G/B · Am · Em/G · F · C/E · Dm · G | {C E F♯} · {D♭ G B} · {C E♭ A} · {E G B♭} · {F A B} · {C E F♯} · {D F A♭} · {D♭ G B} | {C E F♯} · {D♭ G B} · {C E♭ A} · {E G B♭} · {F A B} · {C E F♯} · {D F A♭} · {D♭ G B} |
| H49 Carol-Tutti | 5>#5, 3>b3 | C · F/A · G/B · C · Am · Dm7 · G7 | {C E A♭} · {D♭ F A} · {E♭ G B} · {C E A♭} · {C F A} · {C D F B♭} · {E♭ F G B} | {C E A♭} · {D♭ F A} · {E♭ G B} · {C E A♭} · {C F A} · {C D F B♭} · {E♭ F G B} |

## Verlauf

| UNRUHE | Charakter | Hauptmittel |
|---|---|---|
| 0–10 | stabil | Original |
| 5–30 | unterschwellige Unsicherheit | Zwilling „leicht“, offener Schluss |
| 15–40 | chromatische Verunsicherung | driftende Innenstimme |
| 30–60 | bedrohliche Winteratmosphäre, verzauberte Spieluhr | Zwilling „stark“, Spieluhr im Zyklus |
| 40–75 | dissonante Märchenfarben | Tritonus-Glocke, hexatonischer Pol, verfremdete Carol-Kadenz |
| 55–90 | instabiler Bass, rhythmische Unruhe, Schichtung | instabiler Bass, Dreier gegen Vierer, bitonale Schicht |
| 80–100 | extreme Reibung | RISS (Bestand) |

## Einordnung

- **Stufe A:** XU01–XU04, XU09, XU12 (Zwillinge sind reine Daten).
- **Stufe B:** XU05–XU08, XU10.
- **Stufe C:** XU11.
