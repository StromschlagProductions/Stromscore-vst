# Konsistenzbericht

**Ergebnis:** Befunde: 0 · Mutationen erkannt: 26/26 · Hörprüfung: **nicht durchgeführt**.

| Größe | Wert |
|---|---|
| Piano-Module | 8 |
| Piano-Zellen | 9 |
| Blechsätze | 8 |
| Studien | 52 |
| Noten | 4576 |
| davon PIANO / HORNS / TRUMPETS / LOW BRASS | 1487 / 549 / 384 / 490 |
| Tonabsichten der Farbspuren | A: 2895, V: 15 |

## Was der unabhängige Prüfer kontrolliert

Struktur (IDs, Ordner ↔ Verzeichnis, PPQ), Quellen (SHA256 und Inhalt gegen das Repository), Quelltreue jeder Piano-Zelle gegen kanonische Rhythmen
und Laufzeitprojektionen einschließlich UNRUHE-Zwillingen, Blech-Angriffe gegen Quellrhythmen bzw. Forschungsraster, vollständiger Quellrhythmus in der
Trägersektion, ≤ 64 Anschläge, MIDI ↔ CSV Note für Note mit eigenem Parser, Notenbilanz, überlappende gleiche Tasten, Kanäle, unabhängige Tonauflösung
jeder Klaviernote, Vollständigkeit zyklischer Zellen, Perioden (5/8 ohne Rücksetzung), Tonabsichten A/V mit Zielauflösung, Harmoniegrenzen,
Polyphonie und Griffweite, Übernahmen (ersetzte Rollen schweigen, unabhängige klingen), Funktionspläne des Blechs (unabhängig nachgerechnet),
Stimmkreuzung, Atem, Trompetendauern, keine gleichzeitige vollständige Akkordverdopplung in zwei Trägern, charakteristische Töne im Gesamtsatz,
Polychord-Komponenten, Antwort-/Ruffenster gegen HM, Transposition, A/B-Paare, Stilregeln und die Zahlen dieses Berichts.

## Prüfprotokoll

```
HINWEIS [Griffweite] P03_AM-H06_minimal: RH Spannweite 17 bei 25440 (über einer Dezime)
HINWEIS [Griffweite] P03_AM-H06_minimal: RH Spannweite 18 bei 29280 (über einer Dezime)
HINWEIS [Griffweite] P03_AM-H06_koordiniert: RH Spannweite 17 bei 25440 (über einer Dezime)
HINWEIS [Griffweite] P03_AM-H06_koordiniert: RH Spannweite 18 bei 29280 (über einer Dezime)
Studien geprüft: 52, Noten: 4576, Hinweise: 4
Befunde: 0
```

Die Hinweise betreffen Griffweiten über einer Dezime in AM-H06 (G7sus4/G7♭9 mit tiefem Bass), die sich nicht auf die LH verlagern lassen. Ein virtuelles Klavier spielt sie; für eine streng greifbare Fassung wäre ein gebrochener Anschlag nötig (P2-Prüfpunkt, keine stille Änderung).

## Mutationstest

Jede Mutation verändert eine Kopie des Pakets. Sie gilt nur als erkannt, wenn der Prüfer mit Exitcode 1 endet, „Befunde: n > 0“ meldet
**und** der Befund aus der dafür vorgesehenen Prüfkategorie stammt.

```
ERKANNT: MIDI-Byte (Tonhöhe) nur in der MIDI | BEFUND [MIDI] P01_AM-H03_minimal.mid: Note-off ohne Note-on 51
ERKANNT: CSV-Velocity nur in der CSV | BEFUND [CSV] P01_AM-H03_minimal: MIDI ≠ CSV (1 nur MIDI, 1 nur CSV)
ERKANNT: MIDI-Datei gelöscht | BEFUND [Struktur] gelistete MIDI fehlt: midi/blech/B05_JW-H56_minimal.mid
ERKANNT: zusätzliche MIDI-Datei | BEFUND [Struktur] MIDI nicht im Verzeichnis: midi/blech/B05_Kopie.mid
ERKANNT: doppelte Studien-ID | 
ERKANNT: 5/8-Phase auf die Takteins zurückgesetzt | BEFUND [Periode] P05_AM-H13_minimal_10Takte: Einsatz 3840 passt nicht zur Periode 2400 (Ereignis RH#4)
ERKANNT: falscher Klavierton (MIDI und CSV konsistent) | BEFUND [Harmonik] P01_AM-H03_minimal: PIANO E♭3@0 als A, aber nicht in Cm
ERKANNT: Trompetennote länger als Short-Marcato | BEFUND [Artikulation] B03_HS-H44_minimal: Trompetennote > 480 Ticks
ERKANNT: vollständiger Akkord in zwei Sektionen | BEFUND [Verdopplung] B03_HS-H44_minimal: vollständiger Akkord C gleichzeitig in ['HORNS', 'TRUMPETS'] bei 0
ERKANNT: Terz aus dem Hornchoral entfernt | BEFUND [Farbtöne] B01_AM-H42_voll_minimal: C ohne charakteristische Töne [4] im Gesamtsatz
ERKANNT: gleiche Taste überlappt | BEFUND [MIDI] P04_AM-H18_minimal_LH_Uebernahme.mid: Überlappung gleicher Taste 36 auf Kanal 11 bei 120
ERKANNT: Klavierton über Harmoniegrenze ohne Lizenz | BEFUND [Harmoniegrenze] P01_AM-H03_minimal: PIANO E♭3@0 klingt in G/B ohne Lizenz
ERKANNT: Quellvelocity im Modul verändert | BEFUND [Quelltreue] OC-P01 RH#2 weicht von AM-R08 Arpeggio[2] ab
ERKANNT: UNRUHE-Zwilling identisch mit Original | BEFUND [A/B] P02a: Zwilling identisch mit Original
ERKANNT: falscher MIDI-Kanal | BEFUND [Kanal] P03_AM-H06_minimal: PIANO auf Kanal 12 statt 11
ERKANNT: Transposition gebrochen | BEFUND [Transposition] B07_AM-H70_transponiert_D ist keine exakte Transposition von B07_AM-H70_minimal
ERKANNT: Atem im Low Brass entfernt | BEFUND [Atem] B06_HE-H51_minimal: LOW BRASS Stimme 1 ohne Atem länger als 4 Takte ab 0
ERKANNT: LH übernimmt Bass, LB klingt zusätzlich | BEFUND [Übernahme] P02a_AM-H19_minimal: ersetzte Rolle LB klingt trotzdem
ERKANNT: Antwort überlappt die Hauptmelodie | BEFUND [Antwort] P06_AM-H15_koordiniert: Antwort überlappt HM bei 0
ERKANNT: Prüfsumme im Quellenauszug verfälscht | BEFUND [Quelle] SHA256 weicht ab: docs/research/americana/canonical/daten/rhythmische_modelle.json
ERKANNT: Stilprofil Shore entfernt | BEFUND [Stile] Profil-IDs [0, 1, 2, 3, 4, 5, 6, 7, 9, 11] ≠ 0–9, 11
ERKANNT: obere Polychord-Komponente setzt mit der unteren ein | BEFUND [Polychord] B06_HE-H51_minimal: obere Komponente setzt mit der unteren ein (0)
ERKANNT: RH-Griff über zwei Oktaven | BEFUND [Spannweite] P03_AM-H06_minimal: RH Spannweite 26 bei 0
ERKANNT: Minimalvariante mit Hauptmelodie | BEFUND [Variante] P01_AM-H03_koordiniert: Minimalvariante enthält HM
ERKANNT: Zahl im Konsistenzbericht verfälscht | BEFUND [Text] Bericht nennt Studien 53, Daten 52
ERKANNT: Blech-Angriff weicht von der Quelle ab | BEFUND [Quelltreue] OC-B03 TRUMPETS: Angriff weicht von HS-R26 ab
Mutationen erkannt: 26/26
```

## Nicht geprüft

Klangbalance, tatsächliche Patchumfänge (z. B. Trompeten in MIDI 78–85 bei B06), Lautstärkeverhältnisse und die musikalische Qualität im Spiel –
das bleibt der Hörabnahme in Studio One vorbehalten.
