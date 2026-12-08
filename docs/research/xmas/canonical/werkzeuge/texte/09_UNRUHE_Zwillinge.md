# 09 · UNRUHE und bedrohte Zwillinge

## Prinzip

Ein heller, geborgener Zustand soll durch UNRUHE zu einer bedrohten oder unheimlichen Variante **derselben** Welt werden. Vorbild ist der Doppelgebrauch derselben Farbe in Home Alone: Celesta und Glocken dienen einmal dem Zauber, einmal dem Spuk [BELEGT, Q8/Q11].

**Umsetzung:**

- Zu {{N_TW}} hellen Modellen gibt es vorberechnete **Zwillinge** mit identischem Register, identischer Rolle und identischem Rhythmus.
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

{{UNRUHE_OPS}}

## Zwillinge (Tonmengen in C)

{{ZWILLINGE}}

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
