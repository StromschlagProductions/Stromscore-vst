# 11 · Technischer Übergabebericht für Codex

Dieses Paket definiert **kein** proprietäres STROMSCORE-Format und keine Katalog-IDs der Engine. Die Dateien in `daten/` sind ein **Forschungsformat**: eindeutig, transponierbar und vollständig geprüft. Die Abbildung auf die interne Datenstruktur übernimmt Codex.

## 1 · Dateien

| Datei | Inhalt |
|---|---|
| `harmonische_modelle.json` | {{N_MODELLE}} Modelle: XY, σ, Harmoniesystem, Modus, Pedal, Akkorde (Start, Dauer, Code, Tonklassen, Bass, Voicing), Stimmbewegung, Rhythmus- und Profilverweise, berechnete Nachbarn, Quellen, Sicherheit, Stufe |
| `harmonische_modelle.csv`, `harmonische_akkorde.csv` | dieselben Daten tabellarisch (eine Zeile pro Modell bzw. pro Akkord) |
| `rhythmische_modelle.json` / `.csv`, `rhythmus_ereignisse.csv` | {{N_RHYTHMEN}} Modelle mit Spuren, Ereignissen (Einsatz, Dauer, Velocity, Tonfunktion), Zyklusangaben |
| `motive.json` / `.csv`, `motiv_noten.csv`, `motiv_stuetzen.csv` | {{N_MOTIVE}} Motive, Endungen, Reharmonisierungen, Operatoren O01–O12, kompatible Modelle |
| `morphing.json`, `morphing_familien.csv`, `morphing_schritte.csv`, `modell_nachbarn.csv` | {{N_MORPH}} Familien mit Zuständen und Schrittanalyse, Leitern, Rhythmus-Morphs, reguläre Wechsel, Nachbartabelle |
| `xy_feld.json`, `xy_regionen.csv` | Regionen, Modellkoordinaten, σ, Statistik |
| `unruhe.json`, `unruhe_operatoren.csv` | Operatoren U01–U14 mit Bändern und Regeln, berechnete Beispiele |
| `texturprofile.json` / `.csv` | neun Profile mit weichen Ein-/Ausblendkurven je Rolle |
| `midi/` | Hörproben: jedes Modell (2 Perioden), jedes Motiv (mit Stütze und Endungen), jeder Rhythmus (über c-Moll, Drums auf Kanal 10), jede Morph-Familie |

CSV: UTF-8 mit BOM, Trennzeichen Semikolon. JSON: UTF-8.

`werkzeuge/` enthält die Materialdefinitionen (`data_*.py`) und das Prüfskript. Änderungen am Material sollten dort erfolgen und anschließend mit `python3 build.py && python3 gen_docs.py` neu geprüft und exportiert werden – so bleiben Daten, Berichte und MIDI-Hörproben synchron.

## 2 · Konventionen (verbindlich für alle Dateien)

- **Tonhöhe:** Offset in Halbtönen zum Tonzentrum (0). Transposition = Addition. Beispieltonart C, Beispiel-MIDI: Offset 0 = MIDI 48.
- **Akkord:** `grundton` (0–11) + `qualitaet` (Code mit festen Intervallen, siehe `konventionen.qualitaeten`) + `bass_tonklasse`. `CL` (Cluster) und `POLY` (Polyakkord) tragen ihre Tonklassen explizit in `tonklassen`.
- **Voicing:** `voicing_bass` (eine Tonhöhe) + `voicing_ober` (aufsteigend). Die Voicings sind **Vorschläge mit minimaler Stimmbewegung**. Die Engine kann eigene Voicings bilden, muss dann aber Tonklassen und Bass einhalten.
- **Pedal:** `pedal_tonklassen` liegen über die ganze Periode. Bei Pedalmodellen ist der Bass jedes Akkords gleich dem Pedal.
- **Dauern:** harmonisch in Vierteln (4/4). Rhythmisch in Rasterschritten (16 = Sechzehntel, 12 = Achteltriolen im 4/4).
- **Tonfunktionen** in Rhythmen: `B, B±12, Q, T, A1…A6, A*, P, NX, V, V-, DR:*` (Definition in `rhythmische_modelle.json → konventionen`).
- **Zyklen:** `taktbezug ≠ "4/4"` bedeutet unabhängige Periode. Die Phase läuft über Taktgrenzen weiter; `wiederkehr_nach_takten` gibt an, wann die Eins wieder zusammenfällt. Nicht auf den Takt kürzen.

## 3 · Einordnung nach Umsetzbarkeit

### A · Grundmaterial für eine erste spielbare Version

Mit vorhandenen Verfahren direkt nutzbar:

- alle Harmoniemodelle mit Stufe A (Folgen, Pedale, Voicings),
- 4/4-Rhythmen der Stufe A,
- Motive mit Stütze,
- Texturprofile (als Dichtekurven),
- Morph-Familien der Stufe A,
- Leitern,
- UNRUHE U01–U05, U07, U14.

**Mapping-Vorschlag:**

| STROMSCORE-Bestand | Material aus diesem Paket |
|---|---|
| Lange Fläche | `voicing_ober` |
| Langer Bass | Pedal bzw. `voicing_bass` |
| Kurze Fläche / Kurzer Bass | Rhythmusspuren mit Tonfunktion |
| Arpeggio | A1…A* über `voicing_ober` |
| Hauptmelodie / Gegenstimme | Motive mit Operatoren |
| Musical Morphing | `morph_nachbarn` (Pivot-Akkorde) + Familien-Zustände |

### B · Erweiterungen mit vorhandenen Verfahren (wahrscheinlich umsetzbar)

- **Unabhängige Zyklen** (5/4, 7/8, 6/4, 5/8) als Sequenzen mit eigener Periodenlänge. STROMSCORE besitzt laut Auftrag bereits unabhängige Sequenzperioden.
- **Polymeter** `poly35`: zwei Spuren mit Perioden 12 und 20.
- **Additive Modelle** (Pedal-Pyramide): Haltetöne mit gestaffelten Einsätzen – als mehrschichtiges musikalisches Objekt abbildbar.
- **Endungstausch und Reharmonisierung** bei Motiven: Varianten sind vorberechnet und geprüft.
- **UNRUHE U06, U08–U12** als vorberechnete Modellvarianten.
- **Morph-Familien mit wechselnder Stimmenzahl** (MF10): endende Stimmen sind explizit ausgewiesen.

### C · Experimentell (Machbarkeit prüfen)

- U13 bitonale Schicht in der Kurzen Fläche,
- Tremolo- und Glissando-Rollen (06),
- eine Ähnlichkeitsprüfung generierter Melodien gegen eine vom Anwender gepflegte Sperrliste (Kontur + Rhythmus) als Schutz vor zufälligen Zitaten. Das Paket enthält **keine** Sperrliste mit Originalmelodien und behauptet keine durchgeführte Prüfung.

**Keine dieser Positionen ist Voraussetzung** für das Stilprofil. Es werden keine neuen Engine-Funktionen zwingend gefordert.

## 4 · Performance und Live-Spielbarkeit

- **Alles Teure ist vorberechnet:** Voicings, Stimmbewegungen, Morph-Zustände, Nachbarschaften (inklusive Pivot-Akkord) und UNRUHE-Varianten. Zur Laufzeit bleiben Gewichtung (80 Gauß-Werte), Hysterese und Ereignisauswahl.
- **Nachbarschaften** sind pro Modell auf vier begrenzt. Für Wechsel außerhalb der Nachbarschaft gilt der reguläre Wechsel an Takt- bzw. Akkordgrenze.
- **Kein Zustand** erfordert Tempo- oder Taktartänderungen der DAW.
- **Speicher:** grob 80 Modelle × ⌀ 4,5 Akkorde × ≤ 6 Töne; vernachlässigbar.

## 5 · Offene Fragen an die Integration

1. **Tonfunktion `NX`:** Soll die Hinführung diatonisch (Skala des Modells) oder chromatisch erfolgen? Vorschlag: diatonisch bei UNRUHE < 60, chromatisch über U11.
2. **Voicing-Hoheit:** Übernimmt die Engine die vorgeschlagenen Voicings oder nur Tonklassen und Bass? (Für die Morph-Familien sind die Voicings Teil der Aussage.)
3. **Auflösung der Y-Achse unten:** Reicht die Controller-Auflösung für ΔY ≈ 0,03? (Bei 7-Bit-MIDI-CC ≈ 4 Schritte.)
4. **Zyklen und Akkordwechsel:** Sollen Harmoniewechsel in Zyklusmodellen auf die 4/4-Taktgrenze oder auf die Zyklus-Eins fallen? Empfehlung des Materials: 4/4-Taktgrenze, Zyklus läuft unabhängig.
5. **Modellwechsel bei Sequenzmodellen** (`sequenzmodell: true`): Transposition bei Wiederholung zulassen oder Rücksprung per Registerwechsel?
6. **Hysterese-Schwelle und Schnellbewegungsgrenze** (Vorschlag 15 % bzw. 0,3 Einheiten in 0,25 s) – im Spieltest kalibrieren.
7. **Texturprofil-Dichte:** Wie bildet die Engine Teil-Dichten ab (Ereignisausdünnung, Velocity, beides)?
