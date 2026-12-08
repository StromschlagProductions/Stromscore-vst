# 04 · Rhythmischer Materialkatalog

37 vollständige rhythmische Modelle. Jedes Modell enthält eine oder mehrere Spuren (STROMSCORE-Rollen) mit exakten Einsätzen, Dauern, Velocities und Tonfunktionen.

## Konventionen

- **Raster 16** = Sechzehntel im 4/4-Takt. **Raster 12** = Achteltriolen im 4/4-Takt (12/8-Gefühl ohne Taktartwechsel).
- **Taktbezug 4/4**: Periode ist ein Vielfaches eines Takts. **Zyklus**: unabhängige Periode (z. B. 20 Sechzehntel = 5/4), die *nicht* auf 4/4 gekürzt wird, sondern phasenverschoben weiterläuft und nach der angegebenen Zahl von 4/4-Takten wieder auf der Eins landet. DAW-Tempo und -Taktart bleiben unverändert.
- **Raster-Darstellung:** `X` Akzent (Velocity ≥ 90) · `x` normal (60–89) · `g` leise (< 60) · `-` Haltedauer · `.` Pause · `|` Taktstrich. Bei Zyklen trennt ein Leerzeichen die Viertel (bzw. Triolen-Viertel).

### Tonfunktionen

| Code | Bedeutung |
|---|---|
| B | Basston des aktuellen Akkords |
| B+12 / B-12 | Bass eine Oktave höher/tiefer |
| Q | Quinte über dem Bass (fehlt sie im Akkord: nächster Akkordton über Bass+7) |
| T | Terz (bei terzlosen Klängen: None bzw. Vorhaltston) |
| A1 … A6 | Oberstimmen des aktuellen Voicings von unten |
| A* | höchste Oberstimme |
| P | tiefster Pedalton |
| NX | Skalenschritt zum Basston des nächsten Akkords (nächstgelegen); ohne Akkordwechsel = B |
| V / V- | alle Oberstimmen / alle außer der höchsten |
| DR:tief, DR:fell, DR:mittel, DR:hoch, DR:metall | Drum-Funktionsspuren; Instrument wählt der Anwender |

## Übersicht

| ID | Name | Raster | Taktbezug | Periode | Wiederkehr (Takte) | Spuren | Stufe | Sich. |
|---|---|---|---|---|---|---|---|---|
| R01 | Atemfläche | 16 | 4/4 | 32 | 2 | Lange Fläche | A | B |
| R02 | Spät einsetzende Fläche | 16 | 4/4 | 32 | 2 | Lange Fläche, Langer Bass | A | D |
| R03 | Liegender Bass | 16 | 4/4 | 32 | 2 | Langer Bass | A | B |
| R04 | Bass mit Auftakt | 16 | 4/4 | 16 | 1 | Langer Bass | A | D |
| R05 | Wandernder Bass | 16 | 4/4 | 16 | 1 | Kurzer Bass | A | D |
| R06 | Musette-Bordun | 16 | 4/4 | 32 | 2 | Langer Bass, Tupfer | A | A |
| R07 | Herzschlag | 16 | 4/4 | 16 | 1 | Drums | A | A |
| R08 | Dorfschritt | 16 | 4/4 | 16 | 1 | Kurzer Bass, Kurze Fläche | A | A |
| R09 | Pastorale im 12/8-Gefühl | 12 | 4/4 | 12 | 1 | Kurzer Bass, Kurze Fläche | A | A |
| R10 | Lyrische Begleitung | 16 | 4/4 | 16 | 1 | Kurze Fläche | A | D |
| R11 | Hymnenpuls | 16 | 4/4 | 16 | 1 | Kurze Fläche | A | A |
| R12 | Schreitbass | 16 | 4/4 | 16 | 1 | Kurzer Bass | A | D |
| R13 | Glockenschläge | 16 | 4/4 | 64 | 4 | Stich, Tupfer | A | A |
| R14 | Langsame Wellenarpeggien | 16 | 4/4 | 16 | 1 | Arpeggio | A | A |
| R15 | Triolische Welle | 12 | 4/4 | 12 | 1 | Arpeggio | A | D |
| R16 | Harfen-Tupfer | 16 | 4/4 | 32 | 2 | Tupfer | A | A |
| R17 | Sanftes Anschwellen | 16 | 4/4 | 64 | 4 | Arpeggio | A | D |
| R18 | Ferne Störung | 16 | 4/4 | 32 | 2 | Drums, Stich | A | B |
| R19 | Prozession | 16 | 4/4 | 16 | 1 | Drums, Kurzer Bass | A | A |
| R20 | Archaischer Puls 3+3+2 | 16 | 4/4 | 16 | 1 | Drums, Kurzer Bass | A | D |
| R21 | Trauermarsch | 16 | 4/4 | 16 | 1 | Drums, Kurze Fläche | A | A |
| R22 | Lauernde Lücke | 16 | 4/4 | 16 | 1 | Kurzer Bass | A | A |
| R23 | Achtel-Ostinato | 16 | 4/4 | 16 | 1 | Kurzer Bass | A | D |
| R24 | Machina | 16 | 4/4 | 16 | 1 | Arpeggio | A | A |
| R25 | Reiterpuls | 12 | 4/4 | 12 | 1 | Kurzer Bass, Drums | A | B |
| R26 | Heldengeste | 16 | 4/4 | 16 | 1 | Kurze Fläche, Drums | A | D |
| R27 | Marsch | 16 | 4/4 | 16 | 1 | Drums, Kurzer Bass, Kurze Fläche | A | A |
| R28 | Kriegsverdichtung | 16 | 4/4 | 64 | 4 | Drums, Kurzer Bass | A | A |
| R29 | Schmiede 3+2 (5er-Zyklus) | 16 | Zyklus 5/4 über 4/4 | 20 | 5 | Drums, Kurzer Bass | B | B |
| R30 | Schmiede 2+3 (5er-Zyklus) | 16 | Zyklus 5/4 über 4/4 | 20 | 5 | Drums, Kurzer Bass | B | D |
| R31 | Hinkender Zug (7er-Zyklus) | 16 | Zyklus 7/8 über 4/4 | 14 | 7 | Kurzer Bass, Drums | B | D |
| R32 | Hemiolen-Trommel (3er-Zyklus) | 16 | Zyklus 6/4 über 4/4 | 24 | 3 | Drums | B | B |
| R33 | Polymeter 3:5 | 16 | Zyklus 3:5 über 4/4 | 60 | 15 | Drums, Gegenstimme | C | B |
| R34 | Fünfer-Arpeggio | 16 | Zyklus 5/8 über 4/4 | 10 | 5 | Arpeggio | B | D |
| R35 | Tropfen | 16 | 4/4 | 48 | 3 | Tupfer | A | D |
| R36 | Sanfter Pendelbass | 16 | 4/4 | 32 | 2 | Langer Bass | A | D |
| R37 | Wiegenfigur | 12 | 4/4 | 12 | 1 | Arpeggio | A | D |

## 4/4 · ruhige Flächen, Bässe, Pastorales, Arpeggien, Pulse, Marsch

### R01 · Atemfläche

- **Raster / Taktbezug:** 16 · 4/4 · Periode 32 Schritte · Wiederkehr nach 2 Takt(en) 4/4
- **Funktion:** Gehaltene Fläche über 2 Takte; Lautstärkeverlauf (Swell) per CC oder Velocity-Kurve der DAW.
- **Ausdruck:** Ruhe, Atem
- **Harmonische Voraussetzung:** Akkordwechsel nicht öfter als alle 2 Takte
- **Variation:** Dauer 64 (4 Takte) bei Y<0,05; Einsatz auf Schritt 8 als „spät atmende“ Variante (siehe atem_spaet).
- **Quelle / Sicherheit / Stufe:** Q2 (Atem-/Swell-Flächen, FOTR CR D3/T6) · B – Klasse belegt · A – Grundmaterial

```
Lange Fläche  x---------------|----------------
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Lange Fläche | 0 | 32 | 60 | V |

### R02 · Spät einsetzende Fläche

- **Raster / Taktbezug:** 16 · 4/4 · Periode 32 Schritte · Wiederkehr nach 2 Takt(en) 4/4
- **Funktion:** Fläche setzt erst auf Zählzeit 3 ein, Bass trägt allein den Anfang.
- **Ausdruck:** Zögern, Nachklang
- **Harmonische Voraussetzung:** Akkordwechsel alle 2 Takte
- **Quelle / Sicherheit / Stufe:** freie Ableitung · D – freie Ableitung · A – Grundmaterial

```
Lange Fläche  ........g-------|----------------
Langer Bass   g---------------|----------------
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Lange Fläche | 8 | 24 | 54 | V |
| Langer Bass | 0 | 32 | 58 | B |

### R03 · Liegender Bass

- **Raster / Taktbezug:** 16 · 4/4 · Periode 32 Schritte · Wiederkehr nach 2 Takt(en) 4/4
- **Funktion:** Ganze Doppeltakt-Note im Bass; bei Pedalmodellen identisch mit dem Pedal.
- **Ausdruck:** Grund, Bordun
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** Q2/Q4 (Bordune, Pedale) · B – Klasse belegt · A – Grundmaterial

```
Langer Bass   x---------------|----------------
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Langer Bass | 0 | 32 | 62 | B |

### R04 · Bass mit Auftakt

- **Raster / Taktbezug:** 16 · 4/4 · Periode 16 Schritte · Wiederkehr nach 1 Takt(en) 4/4
- **Funktion:** Halteton mit leiser Achtel-Hinführung zum nächsten Basston.
- **Ausdruck:** sanfte Bewegung
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Variation:** Hinführung nur vor Akkordwechsel aktiv; sonst Halteton über 16.
- **Quelle / Sicherheit / Stufe:** freie Ableitung · D – freie Ableitung · A – Grundmaterial

```
Langer Bass   x-------------g-
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Langer Bass | 0 | 14 | 66 | B |
| Langer Bass | 14 | 2 | 48 | NX |

### R05 · Wandernder Bass

- **Raster / Taktbezug:** 16 · 4/4 · Periode 16 Schritte · Wiederkehr nach 1 Takt(en) 4/4
- **Funktion:** Halbe auf Grundton, Halbe auf Quinte, Achtel-Hinführung: dezent unabhängige Bassbewegung.
- **Ausdruck:** Gehen, Erzählen
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Variation:** Q durch B+12 ersetzen (Oktave) für hellere Farbe.
- **Quelle / Sicherheit / Stufe:** freie Ableitung · D – freie Ableitung · A – Grundmaterial

```
Kurzer Bass   x-------g-----g-
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Kurzer Bass | 0 | 8 | 64 | B |
| Kurzer Bass | 8 | 6 | 56 | Q |
| Kurzer Bass | 14 | 2 | 46 | NX |

### R06 · Musette-Bordun

- **Raster / Taktbezug:** 16 · 4/4 · Periode 32 Schritte · Wiederkehr nach 2 Takt(en) 4/4
- **Funktion:** Bordun mit zwei leisen Farbtupfern pro Doppeltakt.
- **Ausdruck:** ländliche Ruhe
- **Harmonische Voraussetzung:** Pedalmodell empfohlen
- **Quelle / Sicherheit / Stufe:** Q2 (Musette, Bordun, Auenland-Instrumente) · A – eigene Analyse · A – Grundmaterial

```
Langer Bass   x---------------|----------------
Tupfer        ......g-........|......g-........
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Langer Bass | 0 | 32 | 60 | P |
| Tupfer | 6 | 2 | 46 | A* |
| Tupfer | 22 | 2 | 42 | A3 |

### R07 · Herzschlag

- **Raster / Taktbezug:** 16 · 4/4 · Periode 16 Schritte · Wiederkehr nach 1 Takt(en) 4/4
- **Funktion:** Doppelschlag auf 1 und 3 (Rahmentrommel-Funktion), zweiter Schlag leiser.
- **Ausdruck:** Wärme, Leben
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** Q2 (Bodhrán-Funktion), eigene Analyse · A – eigene Analyse · A – Grundmaterial

```
Drums         X.g.....x.g.....
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Drums | 0 | 1 | 104 | DR:fell |
| Drums | 2 | 1 | 50 | DR:fell |
| Drums | 8 | 1 | 80 | DR:fell |
| Drums | 10 | 1 | 50 | DR:fell |

### R08 · Dorfschritt

- **Raster / Taktbezug:** 16 · 4/4 · Periode 16 Schritte · Wiederkehr nach 1 Takt(en) 4/4
- **Funktion:** Bass auf 1 und 3, Akkord auf 2 und 4 – Two-Step-Typ ohne Synkopen.
- **Ausdruck:** Alltag, Tanz
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Variation:** Achtel-Auftakt im Bass auf Schritt 14 (NX).
- **Quelle / Sicherheit / Stufe:** Q2 (keine Synkopen), eigene Analyse · A – eigene Analyse · A – Grundmaterial

```
Kurzer Bass   x--.....x--.....
Kurze Fläche  ....g-......g-..
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Kurzer Bass | 0 | 3 | 82 | B |
| Kurzer Bass | 8 | 3 | 72 | Q |
| Kurze Fläche | 4 | 2 | 58 | V |
| Kurze Fläche | 12 | 2 | 54 | V |

### R09 · Pastorale im 12/8-Gefühl

- **Raster / Taktbezug:** 12 · 4/4 · Periode 12 Schritte · Wiederkehr nach 1 Takt(en) 4/4
- **Funktion:** Wiegende Viertel-Achtel-Bewegung im Triolenraster des 4/4-Takts.
- **Ausdruck:** Wiegen, Landschaft
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** Q3 (Rohan 6er-Lilt), eigene Ableitung · A – eigene Analyse · A – Grundmaterial

```
Kurzer Bass   x----.x----.
Kurze Fläche  ...g-....g-.
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Kurzer Bass | 0 | 5 | 70 | B |
| Kurzer Bass | 6 | 5 | 60 | Q |
| Kurze Fläche | 3 | 2 | 50 | V- |
| Kurze Fläche | 9 | 2 | 46 | V- |

### R10 · Lyrische Begleitung

- **Raster / Taktbezug:** 16 · 4/4 · Periode 16 Schritte · Wiederkehr nach 1 Takt(en) 4/4
- **Funktion:** Akkord und hineingesetzter Oberton im Wechsel; keine Synkope, nur Nachschlag der Oberstimme.
- **Ausdruck:** Lyrik, Innigkeit
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** freie Ableitung · D – freie Ableitung · A – Grundmaterial

```
Kurze Fläche  g-----g-g-----g-
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Kurze Fläche | 0 | 6 | 56 | V- |
| Kurze Fläche | 6 | 2 | 48 | A* |
| Kurze Fläche | 8 | 6 | 52 | V- |
| Kurze Fläche | 14 | 2 | 44 | A* |

### R11 · Hymnenpuls

- **Raster / Taktbezug:** 16 · 4/4 · Periode 16 Schritte · Wiederkehr nach 1 Takt(en) 4/4
- **Funktion:** Choralartige Viertel ohne Pause (legato).
- **Ausdruck:** Feierlichkeit
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** Q2 (Hymn-Setting) · A – eigene Analyse · A – Grundmaterial

```
Kurze Fläche  x---g---g---g---
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Kurze Fläche | 0 | 4 | 62 | V |
| Kurze Fläche | 4 | 4 | 50 | V |
| Kurze Fläche | 8 | 4 | 56 | V |
| Kurze Fläche | 12 | 4 | 50 | V |

### R12 · Schreitbass

- **Raster / Taktbezug:** 16 · 4/4 · Periode 16 Schritte · Wiederkehr nach 1 Takt(en) 4/4
- **Funktion:** Vierteln im Bass mit Hinführung auf 4.
- **Ausdruck:** Schreiten, Zuversicht
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** freie Ableitung · D – freie Ableitung · A – Grundmaterial

```
Kurzer Bass   x---x---x---g---
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Kurzer Bass | 0 | 4 | 76 | B |
| Kurzer Bass | 4 | 4 | 60 | B |
| Kurzer Bass | 8 | 4 | 70 | Q |
| Kurzer Bass | 12 | 4 | 58 | NX |

### R13 · Glockenschläge

- **Raster / Taktbezug:** 16 · 4/4 · Periode 64 Schritte · Wiederkehr nach 4 Takt(en) 4/4
- **Funktion:** Ein Stich alle 4 Takte, ein Nachklang-Tupfer in Takt 3.
- **Ausdruck:** Zeremonie, Zeit
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** Q2 (Einzelereignisse Glocke/Tamtam) · A – eigene Analyse · A – Grundmaterial

```
Stich         X---------------|................|................|................
Tupfer        ................|................|........g-------|................
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Stich | 0 | 16 | 92 | B+12 |
| Tupfer | 40 | 8 | 56 | A* |

### R14 · Langsame Wellenarpeggien

- **Raster / Taktbezug:** 16 · 4/4 · Periode 16 Schritte · Wiederkehr nach 1 Takt(en) 4/4
- **Funktion:** Achtel auf- und abwärts durch die Oberstimmen; Kontur als Welle.
- **Ausdruck:** Fluss, Magie
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Variation:** Halbe Dichte (nur gerade Achtel 0,4,8,12) bei sehr geringer Intensität.
- **Quelle / Sicherheit / Stufe:** Q2 (Bruchtal-Arpeggien) · A – eigene Analyse · A – Grundmaterial

```
Arpeggio      x-g-g-g-g-g-g-g-
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Arpeggio | 0 | 2 | 60 | A1 |
| Arpeggio | 2 | 2 | 52 | A2 |
| Arpeggio | 4 | 2 | 56 | A3 |
| Arpeggio | 6 | 2 | 52 | A4 |
| Arpeggio | 8 | 2 | 58 | A* |
| Arpeggio | 10 | 2 | 52 | A4 |
| Arpeggio | 12 | 2 | 54 | A3 |
| Arpeggio | 14 | 2 | 50 | A2 |

### R15 · Triolische Welle

- **Raster / Taktbezug:** 12 · 4/4 · Periode 12 Schritte · Wiederkehr nach 1 Takt(en) 4/4
- **Funktion:** Achteltriolen; zweite Takthälfte mit veränderter Kontur gegen Gleichförmigkeit.
- **Ausdruck:** Glanz, Wasser, Elben
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** freie Ableitung · D – freie Ableitung · A – Grundmaterial

```
Arpeggio      gggggggggggg
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Arpeggio | 0 | 1 | 58 | A1 |
| Arpeggio | 1 | 1 | 50 | A2 |
| Arpeggio | 2 | 1 | 52 | A3 |
| Arpeggio | 3 | 1 | 56 | A* |
| Arpeggio | 4 | 1 | 50 | A3 |
| Arpeggio | 5 | 1 | 48 | A2 |
| Arpeggio | 6 | 1 | 56 | A1 |
| Arpeggio | 7 | 1 | 48 | A3 |
| Arpeggio | 8 | 1 | 50 | A* |
| Arpeggio | 9 | 1 | 54 | A4 |
| Arpeggio | 10 | 1 | 48 | A3 |
| Arpeggio | 11 | 1 | 46 | A2 |

### R16 · Harfen-Tupfer

- **Raster / Taktbezug:** 16 · 4/4 · Periode 32 Schritte · Wiederkehr nach 2 Takt(en) 4/4
- **Funktion:** Wenige gebrochene Einzeltöne pro Doppeltakt.
- **Ausdruck:** Funkeln, Geheimnis
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** Q2 (Harfe, Celesta als Glanzfarbe) · A – eigene Analyse · A – Grundmaterial

```
Tupfer        ......g---g-....|..........g-----
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Tupfer | 6 | 4 | 52 | A* |
| Tupfer | 10 | 2 | 44 | A3 |
| Tupfer | 26 | 6 | 48 | A4 |

### R17 · Sanftes Anschwellen

- **Raster / Taktbezug:** 16 · 4/4 · Periode 64 Schritte · Wiederkehr nach 4 Takt(en) 4/4
- **Funktion:** Vier Takte Verdichtung: Halbe → Viertel → Achtel → Sechzehntel, ohne Tempoänderung.
- **Ausdruck:** sanfte rhythmische Entwicklung
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** freie Ableitung (Q2: Schichtdramaturgie statt Synkopen) · D – freie Ableitung · A – Grundmaterial

```
Arpeggio      g---....g---....|g---g---g---g---|g-g-g-g-x-g-x-x-|xxxxxxxxxxxxxxxx
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Arpeggio | 0 | 4 | 48 | A1 |
| Arpeggio | 8 | 4 | 50 | A3 |
| Arpeggio | 16 | 4 | 52 | A1 |
| Arpeggio | 20 | 4 | 52 | A2 |
| Arpeggio | 24 | 4 | 54 | A3 |
| Arpeggio | 28 | 4 | 54 | A* |
| Arpeggio | 32 | 2 | 56 | A1 |
| Arpeggio | 34 | 2 | 56 | A2 |
| Arpeggio | 36 | 2 | 58 | A3 |
| Arpeggio | 38 | 2 | 58 | A* |
| Arpeggio | 40 | 2 | 60 | A3 |
| Arpeggio | 42 | 2 | 58 | A2 |
| Arpeggio | 44 | 2 | 60 | A1 |
| Arpeggio | 46 | 2 | 60 | A2 |
| Arpeggio | 48 | 1 | 62 | A1 |
| Arpeggio | 49 | 1 | 60 | A2 |
| Arpeggio | 50 | 1 | 62 | A3 |
| Arpeggio | 51 | 1 | 64 | A* |
| Arpeggio | 52 | 1 | 62 | A3 |
| Arpeggio | 53 | 1 | 64 | A2 |
| Arpeggio | 54 | 1 | 66 | A1 |
| Arpeggio | 55 | 1 | 64 | A2 |
| Arpeggio | 56 | 1 | 66 | A3 |
| Arpeggio | 57 | 1 | 68 | A* |
| Arpeggio | 58 | 1 | 66 | A3 |
| Arpeggio | 59 | 1 | 68 | A2 |
| Arpeggio | 60 | 1 | 70 | A1 |
| Arpeggio | 61 | 1 | 70 | A2 |
| Arpeggio | 62 | 1 | 72 | A3 |
| Arpeggio | 63 | 1 | 74 | A* |

### R18 · Ferne Störung

- **Raster / Taktbezug:** 16 · 4/4 · Periode 32 Schritte · Wiederkehr nach 2 Takt(en) 4/4
- **Funktion:** Ein tiefer Schlag pro Doppeltakt, ein verschobener leiser Stich.
- **Ausdruck:** ferne Bedrohung
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** Q2 (tiefe, ferne Störung als Einzelereignis) · B – Klasse belegt · A – Grundmaterial

```
Drums         g-..............|................
Stich         ................|...........g---.
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Drums | 0 | 2 | 58 | DR:tief |
| Stich | 27 | 4 | 40 | B-12 |

### R19 · Prozession

- **Raster / Taktbezug:** 16 · 4/4 · Periode 16 Schritte · Wiederkehr nach 1 Takt(en) 4/4
- **Funktion:** Halbe-Puls, schwer und gleichmäßig.
- **Ausdruck:** Würde, Trauerzug
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** Q4 (Trauermarsch, ROTK D2/T4) · A – eigene Analyse · A – Grundmaterial

```
Drums         x-......x-......
Kurzer Bass   x-------x-------
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Drums | 0 | 2 | 84 | DR:tief |
| Drums | 8 | 2 | 62 | DR:tief |
| Kurzer Bass | 0 | 8 | 72 | B |
| Kurzer Bass | 8 | 8 | 60 | Q |

### R20 · Archaischer Puls 3+3+2

- **Raster / Taktbezug:** 16 · 4/4 · Periode 16 Schritte · Wiederkehr nach 1 Takt(en) 4/4
- **Funktion:** 3+3+2-Gruppierung im 4/4-Takt: archaisch, ohne Taktartwechsel.
- **Ausdruck:** Archaik, Stein
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Variation:** Akzente nur auf Schritt 0 und 8 (ruhigere Stufe).
- **Quelle / Sicherheit / Stufe:** freie Ableitung · D – freie Ableitung · A – Grundmaterial

```
Drums         X..x..x.X..x..x.
Kurzer Bass   x--x--x-x--x--x-
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Drums | 0 | 1 | 104 | DR:fell |
| Drums | 3 | 1 | 80 | DR:fell |
| Drums | 6 | 1 | 80 | DR:fell |
| Drums | 8 | 1 | 104 | DR:fell |
| Drums | 11 | 1 | 80 | DR:fell |
| Drums | 14 | 1 | 80 | DR:fell |
| Kurzer Bass | 0 | 3 | 80 | B |
| Kurzer Bass | 3 | 3 | 62 | B |
| Kurzer Bass | 6 | 2 | 66 | Q |
| Kurzer Bass | 8 | 3 | 76 | B |
| Kurzer Bass | 11 | 3 | 60 | B |
| Kurzer Bass | 14 | 2 | 64 | Q |

### R21 · Trauermarsch

- **Raster / Taktbezug:** 16 · 4/4 · Periode 16 Schritte · Wiederkehr nach 1 Takt(en) 4/4
- **Funktion:** Punktierte Marschfigur, langsam.
- **Ausdruck:** Trauer, Opfer
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** Q4 (Faramirs Ritt als Trauermarsch) · A – eigene Analyse · A – Grundmaterial

```
Drums         X.....x.X...x.x.
Kurze Fläche  x-----..g---....
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Drums | 0 | 1 | 104 | DR:fell |
| Drums | 6 | 1 | 80 | DR:fell |
| Drums | 8 | 1 | 104 | DR:fell |
| Drums | 12 | 1 | 80 | DR:fell |
| Drums | 14 | 1 | 80 | DR:fell |
| Kurze Fläche | 0 | 6 | 64 | V |
| Kurze Fläche | 8 | 4 | 58 | V |

### R22 · Lauernde Lücke

- **Raster / Taktbezug:** 16 · 4/4 · Periode 16 Schritte · Wiederkehr nach 1 Takt(en) 4/4
- **Funktion:** Puls ohne Downbeat: Erwartung ohne Halt.
- **Ausdruck:** Lauern
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Variation:** Dichte steigt: Takt 1 nur Schritt 2 und 10, Takt 2 vollständig.
- **Quelle / Sicherheit / Stufe:** Q9 [FAN] (Prinzip des ausgelassenen Schlags), eigene Ableitung · A – eigene Analyse · A – Grundmaterial

```
Kurzer Bass   ..x.x.x...x.x.x.
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Kurzer Bass | 2 | 1 | 80 | B |
| Kurzer Bass | 4 | 1 | 80 | B |
| Kurzer Bass | 6 | 1 | 80 | B |
| Kurzer Bass | 10 | 1 | 80 | B |
| Kurzer Bass | 12 | 1 | 80 | B |
| Kurzer Bass | 14 | 1 | 80 | B |

### R23 · Achtel-Ostinato

- **Raster / Taktbezug:** 16 · 4/4 · Periode 16 Schritte · Wiederkehr nach 1 Takt(en) 4/4
- **Funktion:** Durchgehende Achtel mit Quinte und Oktave; Reisepuls.
- **Ausdruck:** Reise, Entschlossenheit
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** freie Ableitung · D – freie Ableitung · A – Grundmaterial

```
Kurzer Bass   x-x-x-x-x-x-x-g-
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Kurzer Bass | 0 | 2 | 84 | B |
| Kurzer Bass | 2 | 2 | 62 | B |
| Kurzer Bass | 4 | 2 | 70 | Q |
| Kurzer Bass | 6 | 2 | 62 | B+12 |
| Kurzer Bass | 8 | 2 | 78 | B |
| Kurzer Bass | 10 | 2 | 62 | Q |
| Kurzer Bass | 12 | 2 | 66 | B |
| Kurzer Bass | 14 | 2 | 58 | NX |

### R24 · Machina

- **Raster / Taktbezug:** 16 · 4/4 · Periode 16 Schritte · Wiederkehr nach 1 Takt(en) 4/4
- **Funktion:** Durchgehende Sechzehntel, Akzente 3+3+2 / 3+3+2.
- **Ausdruck:** Maschinenhaftigkeit, Drängen
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** Q4 (Leuchtfeuer: maschinenartige Bewegung) · A – eigene Analyse · A – Grundmaterial

```
Arpeggio      XxxXxxXxXxxXxxXx
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Arpeggio | 0 | 1 | 100 | A1 |
| Arpeggio | 1 | 1 | 66 | A2 |
| Arpeggio | 2 | 1 | 66 | A3 |
| Arpeggio | 3 | 1 | 100 | A2 |
| Arpeggio | 4 | 1 | 66 | A1 |
| Arpeggio | 5 | 1 | 66 | A2 |
| Arpeggio | 6 | 1 | 100 | A3 |
| Arpeggio | 7 | 1 | 66 | A2 |
| Arpeggio | 8 | 1 | 100 | A1 |
| Arpeggio | 9 | 1 | 66 | A2 |
| Arpeggio | 10 | 1 | 66 | A3 |
| Arpeggio | 11 | 1 | 100 | A2 |
| Arpeggio | 12 | 1 | 66 | A1 |
| Arpeggio | 13 | 1 | 66 | A2 |
| Arpeggio | 14 | 1 | 100 | A3 |
| Arpeggio | 15 | 1 | 66 | A2 |

### R25 · Reiterpuls

- **Raster / Taktbezug:** 12 · 4/4 · Periode 12 Schritte · Wiederkehr nach 1 Takt(en) 4/4
- **Funktion:** Galopp im Triolenraster (lang-kurz).
- **Ausdruck:** Ritt, Angriff
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** Q3 (Rohan 6er-Takt) · B – Klasse belegt · A – Grundmaterial

```
Kurzer Bass   X-xx-xX-xx-x
Drums         X..x..x..x..
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Kurzer Bass | 0 | 2 | 92 | B |
| Kurzer Bass | 2 | 1 | 64 | B |
| Kurzer Bass | 3 | 2 | 82 | Q |
| Kurzer Bass | 5 | 1 | 62 | Q |
| Kurzer Bass | 6 | 2 | 90 | B |
| Kurzer Bass | 8 | 1 | 64 | B |
| Kurzer Bass | 9 | 2 | 80 | B+12 |
| Kurzer Bass | 11 | 1 | 60 | NX |
| Drums | 0 | 1 | 92 | DR:tief |
| Drums | 3 | 1 | 70 | DR:fell |
| Drums | 6 | 1 | 88 | DR:tief |
| Drums | 9 | 1 | 70 | DR:fell |

### R26 · Heldengeste

- **Raster / Taktbezug:** 16 · 4/4 · Periode 16 Schritte · Wiederkehr nach 1 Takt(en) 4/4
- **Funktion:** Punktierte Fanfarenfigur, dann Halteklang.
- **Ausdruck:** Heroik
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** freie Ableitung (Q2: heroische Blechgesten) · D – freie Ableitung · A – Grundmaterial

```
Kurze Fläche  X--xX---x-------
Drums         X...x...X.......
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Kurze Fläche | 0 | 3 | 100 | V |
| Kurze Fläche | 3 | 1 | 76 | V |
| Kurze Fläche | 4 | 4 | 92 | V |
| Kurze Fläche | 8 | 8 | 86 | V |
| Drums | 0 | 1 | 100 | DR:tief |
| Drums | 4 | 1 | 84 | DR:tief |
| Drums | 8 | 1 | 92 | DR:metall |

### R27 · Marsch

- **Raster / Taktbezug:** 16 · 4/4 · Periode 16 Schritte · Wiederkehr nach 1 Takt(en) 4/4
- **Funktion:** Gerader Marsch mit Nachschlag auf 2 und 4.
- **Ausdruck:** Mobilisierung
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** Q2 (keine Synkopen), eigene Analyse · A – eigene Analyse · A – Grundmaterial

```
Drums         X...x.x.X...x.x.
Kurzer Bass   x---....x---....
Kurze Fläche  ....x-......x-..
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Drums | 0 | 1 | 104 | DR:fell |
| Drums | 4 | 1 | 80 | DR:fell |
| Drums | 6 | 1 | 80 | DR:fell |
| Drums | 8 | 1 | 104 | DR:fell |
| Drums | 12 | 1 | 80 | DR:fell |
| Drums | 14 | 1 | 80 | DR:fell |
| Kurzer Bass | 0 | 4 | 88 | B |
| Kurzer Bass | 8 | 4 | 80 | Q |
| Kurze Fläche | 4 | 2 | 64 | V- |
| Kurze Fläche | 12 | 2 | 62 | V- |

### R28 · Kriegsverdichtung

- **Raster / Taktbezug:** 16 · 4/4 · Periode 64 Schritte · Wiederkehr nach 4 Takt(en) 4/4
- **Funktion:** Vier Takte Verdichtung: Ganze → Halbe → Viertel → Sechzehntel (Drums) / Achtel (Bass).
- **Ausdruck:** Krieg, Steigerung
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** Q2 (Schichtverdichtung) · A – eigene Analyse · A – Grundmaterial

```
Drums         X...............|X.......x.......|X...x...X...x...|XxxxXxxxXxxxXxxx
Kurzer Bass   X-------........|X---....x---....|X-..x-..X-..x-..|X-x-X-x-X-x-X-x-
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Drums | 0 | 1 | 100 | DR:tief |
| Drums | 16 | 1 | 100 | DR:tief |
| Drums | 24 | 1 | 88 | DR:tief |
| Drums | 32 | 1 | 104 | DR:tief |
| Drums | 36 | 1 | 78 | DR:fell |
| Drums | 40 | 1 | 96 | DR:tief |
| Drums | 44 | 1 | 78 | DR:fell |
| Drums | 48 | 1 | 110 | DR:fell |
| Drums | 49 | 1 | 74 | DR:fell |
| Drums | 50 | 1 | 74 | DR:fell |
| Drums | 51 | 1 | 74 | DR:fell |
| Drums | 52 | 1 | 110 | DR:fell |
| Drums | 53 | 1 | 74 | DR:fell |
| Drums | 54 | 1 | 74 | DR:fell |
| Drums | 55 | 1 | 74 | DR:fell |
| Drums | 56 | 1 | 110 | DR:fell |
| Drums | 57 | 1 | 74 | DR:fell |
| Drums | 58 | 1 | 74 | DR:fell |
| Drums | 59 | 1 | 74 | DR:fell |
| Drums | 60 | 1 | 110 | DR:fell |
| Drums | 61 | 1 | 74 | DR:fell |
| Drums | 62 | 1 | 74 | DR:fell |
| Drums | 63 | 1 | 74 | DR:fell |
| Kurzer Bass | 0 | 8 | 90 | B |
| Kurzer Bass | 16 | 4 | 92 | B |
| Kurzer Bass | 24 | 4 | 86 | B |
| Kurzer Bass | 32 | 2 | 96 | B |
| Kurzer Bass | 36 | 2 | 84 | B |
| Kurzer Bass | 40 | 2 | 94 | B |
| Kurzer Bass | 44 | 2 | 84 | B |
| Kurzer Bass | 48 | 2 | 104 | B |
| Kurzer Bass | 50 | 2 | 82 | B |
| Kurzer Bass | 52 | 2 | 104 | B |
| Kurzer Bass | 54 | 2 | 82 | B |
| Kurzer Bass | 56 | 2 | 104 | B |
| Kurzer Bass | 58 | 2 | 82 | B |
| Kurzer Bass | 60 | 2 | 104 | B |
| Kurzer Bass | 62 | 2 | 82 | B |

### R35 · Tropfen

- **Raster / Taktbezug:** 16 · 4/4 · Periode 48 Schritte · Wiederkehr nach 3 Takt(en) 4/4
- **Funktion:** Drei Einzeltöne in drei Takten, unregelmäßig wirkend, aber quantisiert.
- **Ausdruck:** Stille, Tau, Einsamkeit
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** freie Ableitung · D – freie Ableitung · A – Grundmaterial

```
Tupfer        g---............|......g---......|......g-----....
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Tupfer | 0 | 4 | 44 | A* |
| Tupfer | 22 | 4 | 40 | A2 |
| Tupfer | 38 | 6 | 42 | A3 |

### R36 · Sanfter Pendelbass

- **Raster / Taktbezug:** 16 · 4/4 · Periode 32 Schritte · Wiederkehr nach 2 Takt(en) 4/4
- **Funktion:** Grundton und Quinte im Ganztaktwechsel.
- **Ausdruck:** ruhige Bewegung, Landschaft
- **Harmonische Voraussetzung:** Akkordwechsel alle 2 Takte
- **Quelle / Sicherheit / Stufe:** freie Ableitung · D – freie Ableitung · A – Grundmaterial

```
Langer Bass   x---------------|g---------------
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Langer Bass | 0 | 16 | 60 | B |
| Langer Bass | 16 | 16 | 52 | Q |

### R37 · Wiegenfigur

- **Raster / Taktbezug:** 12 · 4/4 · Periode 12 Schritte · Wiederkehr nach 1 Takt(en) 4/4
- **Funktion:** Lang-kurz-Wiegen im Triolenraster, sehr leise.
- **Ausdruck:** Geborgenheit, Schlaf
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** freie Ableitung · D – freie Ableitung · A – Grundmaterial

```
Arpeggio      g-gg-gg-gg--
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Arpeggio | 0 | 2 | 50 | A1 |
| Arpeggio | 2 | 1 | 42 | A2 |
| Arpeggio | 3 | 2 | 48 | A3 |
| Arpeggio | 5 | 1 | 40 | A2 |
| Arpeggio | 6 | 2 | 50 | A1 |
| Arpeggio | 8 | 1 | 42 | A2 |
| Arpeggio | 9 | 3 | 46 | A* |

## Unabhängige Zyklen (getrennt dokumentiert)

### R29 · Schmiede 3+2 (5er-Zyklus)

- **Raster / Taktbezug:** 16 · Zyklus 5/4 über 4/4 · Periode 20 Schritte · Wiederkehr nach 5 Takt(en) 4/4
- **Funktion:** Fünf Viertel als unabhängiger Zyklus, Akzente auf Viertel 1 und 4 (3+2). Läuft gegen den 4/4-Takt und trifft nach 5 Takten wieder die 1.
- **Ausdruck:** mechanische Bedrohung, Isengart-Prinzip
- **Harmonische Voraussetzung:** statische oder pedalgebundene Harmonik (Akkordwechsel nicht an den Zyklus koppeln)
- **Quelle / Sicherheit / Stufe:** Q2 (Five Beat Pattern, Akzente 1 und 4; FOTR CR D2/T2) · B – Klasse belegt · B – Erweiterung

```
Drums         X... x... x... X... x...
Kurzer Bass   X--- .... .... x--- ....
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Drums | 0 | 1 | 108 | DR:metall |
| Drums | 4 | 1 | 72 | DR:fell |
| Drums | 8 | 1 | 72 | DR:fell |
| Drums | 12 | 1 | 104 | DR:metall |
| Drums | 16 | 1 | 72 | DR:fell |
| Kurzer Bass | 0 | 4 | 92 | B |
| Kurzer Bass | 12 | 4 | 88 | B |

### R30 · Schmiede 2+3 (5er-Zyklus)

- **Raster / Taktbezug:** 16 · Zyklus 5/4 über 4/4 · Periode 20 Schritte · Wiederkehr nach 5 Takt(en) 4/4
- **Funktion:** Gegenform 2+3; zusammen mit schmiede32 im Wechsel ergibt sich ein rotierender Akzent.
- **Ausdruck:** Maschine
- **Harmonische Voraussetzung:** statische Harmonik
- **Quelle / Sicherheit / Stufe:** freie Ableitung · D – freie Ableitung · B – Erweiterung

```
Drums         X... x... X... x... x...
Kurzer Bass   X--. .... x--. .... x-..
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Drums | 0 | 1 | 108 | DR:metall |
| Drums | 4 | 1 | 70 | DR:fell |
| Drums | 8 | 1 | 100 | DR:metall |
| Drums | 12 | 1 | 70 | DR:fell |
| Drums | 16 | 1 | 70 | DR:fell |
| Kurzer Bass | 0 | 3 | 90 | B |
| Kurzer Bass | 8 | 3 | 86 | B |
| Kurzer Bass | 16 | 2 | 70 | NX |

### R31 · Hinkender Zug (7er-Zyklus)

- **Raster / Taktbezug:** 16 · Zyklus 7/8 über 4/4 · Periode 14 Schritte · Wiederkehr nach 7 Takt(en) 4/4
- **Funktion:** 7/8 als Achtel-Zyklus (2+2+3) über 4/4; Wiederkehr nach 7 Takten.
- **Ausdruck:** Unruhe, Fremdheit in Bewegung
- **Harmonische Voraussetzung:** statische Harmonik oder Akkordwechsel ≥ 2 Takte
- **Quelle / Sicherheit / Stufe:** freie Ableitung · D – freie Ableitung · B – Erweiterung

```
Kurzer Bass   X-.. x-.. x--. ..
Drums         X... x... x... ..
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Kurzer Bass | 0 | 2 | 92 | B |
| Kurzer Bass | 4 | 2 | 76 | B |
| Kurzer Bass | 8 | 3 | 84 | Q |
| Drums | 0 | 1 | 96 | DR:tief |
| Drums | 4 | 1 | 80 | DR:fell |
| Drums | 8 | 1 | 88 | DR:fell |

### R32 · Hemiolen-Trommel (3er-Zyklus)

- **Raster / Taktbezug:** 16 · Zyklus 6/4 über 4/4 · Periode 24 Schritte · Wiederkehr nach 3 Takt(en) 4/4
- **Funktion:** Halbe Noten in 2×3/4 (24 Sechzehntel) gegen 4/4: Hemiole; Wiederkehr nach 3 Takten.
- **Ausdruck:** Fremdheit, Ritual
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** Q1 (Hemiole der großen Trommel, Abschied von Lórien) · B – Klasse belegt · B – Erweiterung

```
Drums         x... .... x... .... x... ....
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Drums | 0 | 1 | 76 | DR:tief |
| Drums | 8 | 1 | 60 | DR:tief |
| Drums | 16 | 1 | 66 | DR:tief |

### R33 · Polymeter 3:5

- **Raster / Taktbezug:** 16 · Zyklus 3:5 über 4/4 · Periode 60 Schritte · Wiederkehr nach 15 Takt(en) 4/4
- **Funktion:** Spur A wiederholt eine 3/4-Periode (12 Sechzehntel), Spur B eine 5/4-Periode (20); gemeinsamer Zyklus 60 Sechzehntel = 3,75 Takte 4/4.
- **Ausdruck:** Kollision zweier Welten
- **Harmonische Voraussetzung:** statische Harmonik
- **Quelle / Sicherheit / Stufe:** Q2 (Balins Grab: 3/4 gegen 5/4, FOTR CR D2/T14) · B – Klasse belegt · C – experimentell

```
Drums         X... g... g...   (Spurperiode 12)
Gegenstimme   x--- ---- .... x--- --..   (Spurperiode 20)
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Drums | 0 | 1 | 92 | DR:fell |
| Drums | 4 | 1 | 58 | DR:fell |
| Drums | 8 | 1 | 58 | DR:fell |
| Gegenstimme | 0 | 8 | 70 | A* |
| Gegenstimme | 12 | 6 | 60 | A3 |

### R34 · Fünfer-Arpeggio

- **Raster / Taktbezug:** 16 · Zyklus 5/8 über 4/4 · Periode 10 Schritte · Wiederkehr nach 5 Takt(en) 4/4
- **Funktion:** 5/8-Achtelzyklus als Arpeggio-Ostinato über 4/4; Wiederkehr nach 5 Takten.
- **Ausdruck:** Unruhe ohne Gewalt
- **Harmonische Voraussetzung:** beliebiger Akkordwechsel
- **Quelle / Sicherheit / Stufe:** freie Ableitung · D – freie Ableitung · B – Erweiterung

```
Arpeggio      x-x- x-x- x-
```

| Spur | Einsatz | Dauer | Velocity | Funktion |
|---|---|---|---|---|
| Arpeggio | 0 | 2 | 80 | A1 |
| Arpeggio | 2 | 2 | 62 | A3 |
| Arpeggio | 4 | 2 | 66 | A2 |
| Arpeggio | 6 | 2 | 62 | A* |
| Arpeggio | 8 | 2 | 64 | A3 |

## Rhythmus-Morphs (Übergangsketten innerhalb einer Rolle)

### MR01 · Bass: liegend → bewegt (Bass)

Kette: R03 Liegender Bass → R04 Bass mit Auftakt → R05 Wandernder Bass → R12 Schreitbass → R23 Achtel-Ostinato

| Schritt | gemeinsame Taktpositionen (16tel) | neu | entfallen |
|---|---|---|---|
| R03→R04 | 0 | 14 | – |
| R04→R05 | 0,14 | 8 | – |
| R05→R12 | 0,8 | 4,12 | 14 |
| R12→R23 | 0,4,8,12 | 2,6,10,14 | – |

### MR02 · Fläche: Atem → Geste (Fläche)

Kette: R01 Atemfläche → R02 Spät einsetzende Fläche → R10 Lyrische Begleitung → R11 Hymnenpuls → R26 Heldengeste

| Schritt | gemeinsame Taktpositionen (16tel) | neu | entfallen |
|---|---|---|---|
| R01→R02 | 0 | 8 | – |
| R02→R10 | 0,8 | 6,14 | – |
| R10→R11 | 0,8 | 4,12 | 6,14 |
| R11→R26 | 0,4,8 | 3 | 12 |

### MR03 · Arpeggio: Tupfer → Machina (Arpeggio/Tupfer)

Kette: R35 Tropfen → R16 Harfen-Tupfer → R14 Langsame Wellenarpeggien → R17 Sanftes Anschwellen → R24 Machina

| Schritt | gemeinsame Taktpositionen (16tel) | neu | entfallen |
|---|---|---|---|
| R35→R16 | 6 | 10 | 0 |
| R16→R14 | 6,10 | 0,2,4,8,12,14 | – |
| R14→R17 | 0,2,4,6,8,10,12,14 | 1,3,5,7,9,11,13,15 | – |
| R17→R24 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15 | – | – |

### MR04 · Drums: Ferne → Krieg (Drums)

Kette: R18 Ferne Störung → R19 Prozession → R21 Trauermarsch → R27 Marsch → R28 Kriegsverdichtung

| Schritt | gemeinsame Taktpositionen (16tel) | neu | entfallen |
|---|---|---|---|
| R18→R19 | 0 | 8 | 11 |
| R19→R21 | 0,8 | 6,12,14 | – |
| R21→R27 | 0,6,8,12,14 | 4 | – |
| R27→R28 | 0,4,6,8,12,14 | 1,2,3,5,7,9,10,11,13,15 | – |

### MR05 · Triolisch: Wiege → Galopp (Arpeggio/Bass (12er-Raster))

Kette: R37 Wiegenfigur → R09 Pastorale im 12/8-Gefühl → R25 Reiterpuls

| Schritt | gemeinsame Taktpositionen (16tel) | neu | entfallen |
|---|---|---|---|
| R37→R09 | 0,4,8,12 | – | 3,7,11 |
| R09→R25 | 0,4,8,12 | 3,7,11,15 | – |

### MR06 · 4/4 → 5er-Zyklus (Überlagerung) (Drums)

Kette: R19 Prozession → R29 Schmiede 3+2 (5er-Zyklus)

| Schritt | gemeinsame Taktpositionen (16tel) | neu | entfallen |
|---|---|---|---|
| R19→R29 | 0,8 | 4,12 | – |

*Gemeinsame Taktpositionen sind auf das Sechzehntelraster eines 4/4-Takts normiert (Triolenpositionen gerundet). Sie zeigen, welche Einsätze beim Übergang liegen bleiben – der Morph fügt Ereignisse hinzu oder nimmt sie weg, statt das Muster auszutauschen.*
