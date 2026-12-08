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

{{PROFILE_UEBERSICHT}}

### Kurven je Profil und Rolle

{{PROFILE_KURVEN}}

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
