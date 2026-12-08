# 06 · Musikalische Texturen und Rollen

## 1 · Von Shores Klangschichten zu STROMSCORE-Rollen

| Shore-Schicht | Beleg | Musikalische Funktion | STROMSCORE-Rolle | instrumentenunabhängige Regel |
|---|---|---|---|---|
| Bordun / Pedal | [BELEGT] Lórien, Gondor-Pedal (Q2, Q4) | Anker, Zeitlosigkeit | Langer Bass, Lange Fläche | Grundton (+ Quinte) über die ganze Periode; Wechsel nur an Periodengrenzen |
| Schwebende Streicherfläche, Divisi-Cluster | [BELEGT] „Howard Divisi“ (Q2) | Farbe, Spannung | Lange Fläche | Voicing in Mittellage, Spreizung vom Unisono zum Akkord zum Cluster (U12) |
| Summchor / chorartige Harmonik | [BELEGT] Ring-Summchor (Q2) | Archaik, Unaussprechliches | Lange Fläche, Kurze Fläche | enge Lage, langsamer Wechsel, Oktavverdopplung des Grundtons |
| Bewegte Streicherfiguren, Arpeggien | [BELEGT] Bruchtal (Q2) | Leben in statischer Harmonie | Arpeggio | nur Akkordtöne der aktuellen Voicing (A1…A*), keine Leittöne auf Schwerpunkten |
| Hörnerlinie | [BELEGT] Gemeinschaft (Q2) | Erinnerung, Heroik | Hauptmelodie, Gegenstimme | Mittellage (MIDI 53–72 im Beispiel C), Quart-/Quintsprünge, lange Endtöne |
| Holzbläser-Gegenstimme | [ANALYSE] | Innenleben, Melancholie | Gegenstimme | stufig, Gegenbewegung zur Hauptmelodie, unterhalb der Melodie |
| Harfen-/Celesta-Glanz | [BELEGT] (Q2) | Funkeln, Magie | Tupfer, Arpeggio | einzelne Akkordtöne in hoher Lage, nie auf jedem Schlag |
| Einzelereignisse (Tamtam, Glocke, tiefe Trommel) | [BELEGT] ferne Störung (Q2) | Zäsur, Zeichen | Stich, Tupfer | auf Harmoniewechsel oder isoliert; Abstand ≥ 1 Takt |
| Metallperkussion, Taiko, Amboss | [BELEGT] Isengart (Q2) | Maschine | Drums, Kurzer Bass | ungerade Zyklen über 4/4, Akzente klar |
| Massive Blöcke | [ANALYSE] | Kulmination | alle; Kurze Fläche akzentuiert | Tutti-Akkord auf 1, danach Halteklang in der Langen Fläche |

**Grundsatz [ABLEITUNG]:** Die Grammatik soll auch mit fremden Instrumenten tragen. Deshalb definiert das Material Funktionen über **Register, Dichte, Bewegungstyp und Tonfunktion**, nie über Klangfarben. Wer der Hauptmelodie ein Synthesizer-Pad zuweist, erhält dieselbe Linienführung; wer der Langen Fläche Chor-Samples gibt, bekommt automatisch den Summchor-Charakter.

## 2 · Texturprofile statt pauschaler Schwellen

Phase 1 nutzte eine Y-Band-Tabelle („ab 0,15 Arpeggio, ab 0,30 Puls …“) – das sind globale Aktivierungsschwellen. Phase 2 ersetzt sie durch **neun Texturprofile**. Jedes Harmoniemodell verweist auf ein Profil, und jedes Profil blendet jede Rolle **weich** über die Intensität ein und gegebenenfalls aus:

`Gewicht(Y) = max · smoothstep(ein_von, ein_voll, Y) · (1 − smoothstep(aus_von, aus_weg, Y))`

Ein Gewicht ist eine **Dichte**, kein An/Aus: Bei 0,3 spielt eine Rolle etwa ein Drittel ihrer Ereignisse (z. B. nur Akzent-Ereignisse zuerst) oder mit reduzierter Velocity. Weil die Kurven je Profil verschieden liegen, gibt es keine Stelle im Feld, an der global „eine Rolle anspringt“.

| Profil | Name | Beschreibung | Modelle |
|---|---|---|---|
| T_still | Atmende Stille | Fläche und Bass tragen; Einzelereignisse und Arpeggio kommen sehr früh, aber dünn. | H01, H02, H03, H11, H13, H20, H21, H26, H76, H77 |
| T_pastoral | Pastorale Wärme | Bordun wird mit steigender Intensität zum Tanzbass; Melodie früh präsent. | H22, H23, H25, H41, H42 |
| T_mystisch | Schwebende Mystik | Arpeggien und Tupfer statt Puls; Melodik nur fragmentarisch. | H04, H07, H08, H09, H10, H12, H15, H27 |
| T_lyrisch | Lyrische Begleitung | Gegenstimme ist zentral; Bass bewegt sich dezent. | H05, H06, H14, H16, H17, H18, H19, H24, H29, H32, H33, H34, H36, H37, H38, H43, H75, H78 |
| T_schwer | Schwere Archaik | Tiefe Bordune, Einzelschläge, langsamer Puls; Melodie in tiefer Lage. | H28, H30, H31, H35, H40, H45, H46, H47, H48, H64 |
| T_marsch | Marsch und Mobilisierung | Pulsierender Bass und Fläche, Drums tragend. | H50, H63, H79 |
| T_heroisch | Heroische Entwicklung | Melodie im Vordergrund, Gegenstimme in Gegenbewegung, Bass schreitend. | H39, H44, H49, H51, H52, H53, H54, H55, H56, H57, H58, H59, H70, H74, H80 |
| T_maschine | Maschine | Ostinato-Schichten; Melodik reduziert auf Stiche und Signale. | H60, H61 |
| T_tutti | Massive Klangblöcke | Alle Rollen; Kurze Fläche akzentuiert, Lange Fläche als Halteklang. | H62, H65, H66, H67, H68, H69, H71, H72, H73 |

### Kurven je Profil und Rolle

| Profil | Rolle | Einblendung Y | Ausblendung Y | max. Dichte |
|---|---|---|---|---|
| T_still | Lange Fläche | 0.00–0.00 | – | 1.0 |
| T_still | Langer Bass | 0.00–0.00 | – | 0.9 |
| T_still | Tupfer | 0.02–0.12 | – | 0.5 |
| T_still | Stich | 0.05–0.20 | – | 0.3 |
| T_still | Arpeggio | 0.08–0.25 | – | 0.5 |
| T_still | Gegenstimme | 0.12–0.30 | – | 0.6 |
| T_still | Hauptmelodie | 0.16–0.34 | – | 0.5 |
| T_still | Kurze Fläche | 0.30–0.50 | – | 0.4 |
| T_still | Kurzer Bass | 0.32–0.50 | – | 0.5 |
| T_still | Drums | 0.38–0.60 | – | 0.3 |
| T_pastoral | Lange Fläche | 0.00–0.00 | 0.45–0.70 | 0.9 |
| T_pastoral | Langer Bass | 0.00–0.00 | 0.20–0.38 | 0.9 |
| T_pastoral | Kurzer Bass | 0.15–0.32 | – | 0.9 |
| T_pastoral | Kurze Fläche | 0.22–0.40 | – | 0.8 |
| T_pastoral | Hauptmelodie | 0.05–0.18 | – | 0.8 |
| T_pastoral | Gegenstimme | 0.18–0.36 | – | 0.6 |
| T_pastoral | Arpeggio | 0.10–0.28 | – | 0.5 |
| T_pastoral | Tupfer | 0.04–0.14 | 0.40–0.60 | 0.4 |
| T_pastoral | Drums | 0.20–0.45 | – | 0.6 |
| T_pastoral | Stich | 0.50–0.70 | – | 0.3 |
| T_mystisch | Lange Fläche | 0.00–0.00 | – | 1.0 |
| T_mystisch | Langer Bass | 0.00–0.00 | – | 0.8 |
| T_mystisch | Arpeggio | 0.05–0.20 | – | 0.7 |
| T_mystisch | Tupfer | 0.02–0.10 | – | 0.6 |
| T_mystisch | Hauptmelodie | 0.12–0.30 | – | 0.4 |
| T_mystisch | Gegenstimme | 0.20–0.38 | – | 0.5 |
| T_mystisch | Stich | 0.15–0.35 | – | 0.3 |
| T_mystisch | Drums | 0.30–0.55 | – | 0.3 |
| T_mystisch | Kurzer Bass | 0.40–0.60 | – | 0.5 |
| T_mystisch | Kurze Fläche | 0.45–0.65 | – | 0.4 |
| T_lyrisch | Lange Fläche | 0.00–0.00 | – | 0.9 |
| T_lyrisch | Langer Bass | 0.00–0.00 | 0.30–0.50 | 0.8 |
| T_lyrisch | Gegenstimme | 0.06–0.20 | – | 0.8 |
| T_lyrisch | Hauptmelodie | 0.10–0.26 | – | 0.8 |
| T_lyrisch | Arpeggio | 0.10–0.30 | – | 0.6 |
| T_lyrisch | Kurzer Bass | 0.22–0.42 | – | 0.7 |
| T_lyrisch | Kurze Fläche | 0.28–0.48 | – | 0.6 |
| T_lyrisch | Tupfer | 0.04–0.15 | – | 0.4 |
| T_lyrisch | Drums | 0.35–0.60 | – | 0.5 |
| T_lyrisch | Stich | 0.30–0.50 | – | 0.3 |
| T_schwer | Langer Bass | 0.00–0.00 | – | 1.0 |
| T_schwer | Lange Fläche | 0.00–0.05 | – | 0.9 |
| T_schwer | Stich | 0.10–0.25 | – | 0.5 |
| T_schwer | Drums | 0.18–0.40 | – | 0.8 |
| T_schwer | Kurzer Bass | 0.30–0.50 | – | 0.8 |
| T_schwer | Hauptmelodie | 0.25–0.45 | – | 0.6 |
| T_schwer | Gegenstimme | 0.35–0.55 | – | 0.5 |
| T_schwer | Kurze Fläche | 0.45–0.65 | – | 0.6 |
| T_schwer | Arpeggio | 0.55–0.75 | – | 0.4 |
| T_schwer | Tupfer | 0.10–0.30 | – | 0.3 |
| T_marsch | Kurzer Bass | 0.30–0.45 | – | 1.0 |
| T_marsch | Kurze Fläche | 0.35–0.50 | – | 0.9 |
| T_marsch | Drums | 0.32–0.50 | – | 1.0 |
| T_marsch | Lange Fläche | 0.00–0.00 | 0.60–0.85 | 0.8 |
| T_marsch | Langer Bass | 0.00–0.00 | 0.40–0.55 | 0.8 |
| T_marsch | Hauptmelodie | 0.40–0.58 | – | 0.8 |
| T_marsch | Gegenstimme | 0.50–0.68 | – | 0.7 |
| T_marsch | Stich | 0.55–0.75 | – | 0.6 |
| T_marsch | Arpeggio | 0.58–0.78 | – | 0.6 |
| T_marsch | Tupfer | 0.40–0.60 | 0.80–0.95 | 0.3 |
| T_heroisch | Hauptmelodie | 0.30–0.45 | – | 1.0 |
| T_heroisch | Gegenstimme | 0.40–0.55 | – | 0.8 |
| T_heroisch | Kurzer Bass | 0.35–0.50 | – | 0.9 |
| T_heroisch | Kurze Fläche | 0.40–0.55 | – | 0.8 |
| T_heroisch | Lange Fläche | 0.00–0.00 | – | 0.8 |
| T_heroisch | Langer Bass | 0.00–0.00 | 0.45–0.60 | 0.8 |
| T_heroisch | Arpeggio | 0.42–0.60 | – | 0.7 |
| T_heroisch | Drums | 0.45–0.62 | – | 0.8 |
| T_heroisch | Stich | 0.55–0.75 | – | 0.6 |
| T_heroisch | Tupfer | 0.30–0.45 | 0.75–0.90 | 0.3 |
| T_maschine | Drums | 0.55–0.65 | – | 1.0 |
| T_maschine | Kurzer Bass | 0.55–0.65 | – | 1.0 |
| T_maschine | Kurze Fläche | 0.60–0.72 | – | 0.8 |
| T_maschine | Stich | 0.60–0.75 | – | 0.8 |
| T_maschine | Langer Bass | 0.00–0.00 | – | 0.7 |
| T_maschine | Lange Fläche | 0.00–0.00 | 0.75–0.95 | 0.6 |
| T_maschine | Arpeggio | 0.65–0.80 | – | 0.7 |
| T_maschine | Hauptmelodie | 0.70–0.85 | – | 0.5 |
| T_maschine | Gegenstimme | 0.75–0.90 | – | 0.4 |
| T_maschine | Tupfer | 0.60–0.75 | – | 0.3 |
| T_tutti | Lange Fläche | 0.00–0.00 | – | 1.0 |
| T_tutti | Langer Bass | 0.00–0.00 | – | 1.0 |
| T_tutti | Kurze Fläche | 0.62–0.75 | – | 1.0 |
| T_tutti | Kurzer Bass | 0.60–0.72 | – | 1.0 |
| T_tutti | Drums | 0.60–0.72 | – | 1.0 |
| T_tutti | Hauptmelodie | 0.65–0.78 | – | 0.9 |
| T_tutti | Gegenstimme | 0.68–0.82 | – | 0.8 |
| T_tutti | Stich | 0.66–0.80 | – | 0.8 |
| T_tutti | Arpeggio | 0.70–0.85 | – | 0.7 |
| T_tutti | Tupfer | 0.70–0.85 | – | 0.4 |

*Startwerte, klanglich nicht kalibriert. Empfehlung für die Ereignisauswahl bei Teil-Dichte: zuerst Ereignisse mit der höchsten Velocity, dann solche auf Schwerpunkten, zuletzt Nebenzeiten.*

## 3 · Register als Bedeutungsträger [ABLEITUNG]

- **Reinheit** (Knabensopran-Prinzip, Natur): Hauptmelodie ≥ MIDI 72 (Beispiel C), Velocity ≤ 70, wenige Sprünge.
- **Hornlage** (Erinnerung, Heroik): Hauptmelodie MIDI 53–72.
- **Schärfe** (Rhaita-Prinzip, Mordor): Hauptmelodie MIDI 62–79 mit Halbton-Vorschlägen (Operator O12 im milden Bereich).
- **Tiefe Archaik:** Modelle mit negativer Lage (`lage` −2 bis −4) setzen die Oberstimmen tiefer; Bordune ab MIDI 31.

## 4 · Ausblick: Tremolo und Glissando (nur dokumentiert, keine Voraussetzung)

- **Tremolo** [ANALYSE]: Shores dünne, hohe Haltecluster und gezupfte bzw. geschlagene Tremoli (Cimbalom, Gollum – nur [FAN]) wären eine eigene Rolle „Tremolo-Fläche“: Lange-Fläche-Tonmaterial mit schnellen Repetitionen (32tel) und Dynamikwelle. Naheliegende Kopplung an UNRUHE 25–70.
- **Glissando** [BELEGT, Q4]: Adams beschreibt ein gläsern wirkendes Portamento im Tremolo als Einleitung von Visionen. Eine Rolle „Glissando“ könnte Übergänge zwischen Morph-Zuständen markieren (Start- und Zielton = bewegte Stimme aus dem Morphing-Katalog).
- Beide Rollen sind **Stufe C** und für das Stilprofil nicht erforderlich.
