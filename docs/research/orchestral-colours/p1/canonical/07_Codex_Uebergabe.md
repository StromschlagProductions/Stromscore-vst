# Übergabe an Codex

## Datenvertrag

- `daten/piano_module.json`: Module → Zellen → `haende.RH/LH` → Ereignisse `{at, dauer, vel, ref{basis, oktave, diatonisch}, absicht, ziel, herkunft, quelle}`.
  `periode` in Ticks (960 PPQ), `zyklisch`, optional `unruhe_zwilling`, `lh_nur_bei_uebernahme`, `bindungsform_morricone`.
- `daten/blechsaetze.json`: Sätze → Formen → Sektionen mit `stimmen`, `plan` (Rollenalternativen je Stimme), `register`, `zentrum`, `gebunden`,
  `angriffe` (mit `quelle` und `quell_dauer`), Sonderfelder `linie`, `bass_linie`, `posaune`, `halte_plan`, `quellstimmen`, `staffel`, `auswahl`.
- `daten/piano_ereignisse.csv`, `daten/blech_angriffe.csv`: symbolische Tabellen derselben Daten.
- `daten/studien.json` + `daten/studien_noten.csv` + `midi/`: Referenzrealisierungen (zweite Darstellung desselben Satzes, kein zusätzliches Material),
  jede mit vollständiger Harmoniezeitachse.

## Abbildung auf bestehende Verträge (LayerPlan.h, 600748d)

| P1 | LayerPlan |
|---|---|
| `ref.basis` B / Q / A1…A3, A* / V / V- | `PitchReference::bass` / `nearestBassFifth` / `voicingTone` (Index 0,1,2,−1) / `chord` / `chordWithoutTop` |
| `ref.oktave` | Tonhöhenversatz in Halbtönen ×12 (z. B. B+12 = `bass`, pitch 12 – wie Figur 111144) |
| `ref.diatonisch` | **neu**: Schritt im Modelltonvorrat (A*+1 aus der AM-Konvention); bisher kein PitchReference – für OC-P06 nötig |
| `absicht` A/V + `ziel` | `ToneIntent{function, targetEvent}`; V-Ziele liegen innerhalb `duration + quarter` wie in `valid()` |
| Hände | **neu**: zwei Teilspuren eines FigurePart mit gemeinsamer Periode; Note-offs je Hand unabhängig |
| Blech-Funktionsplan | **neu**: Rollenauswahl aus dem gemeinsamen Voicing + Stimmführung je Sektion; keine zweite Harmonieauswahl |
| NX | Bass-Schritt im Modelltonvorrat zum Bass am Ende der Note; A, wenn Akkordton, sonst V mit Ziel |

Bestehende Laufzeit-IDs bleiben die Quelle: 121084, 121094/121093 (+ Zwillinge 121594/121593), 121101/121102, 121114 (+121614), 121224, 111144,
101261 (HS-R26-Projektion), 80180 (HE-R18). Die PIANO-/BRASS-Verbraucher lesen dieselben Daten; AR/KB/KF/LB schweigen nur für den übernommenen Gedanken.

## Empfohlene Integrationsreihenfolge

1. Layout 9 → 13 Ausgänge, Farben standardmäßig aus, Nachweis identischer Ausgabe bei AUS (alle elf Profile, CUSTOM).
2. PIANO-Verbraucher mit Handvertrag: zuerst P01, P02a/P02b, P03 (reine Quellprojektionen), dann P04 (LH-Übernahmeform), P05 (eigene Periode), P07.
3. Tastenbesitz und Griffweitenregel aus 05 als feste Ausführungsregel im Performer.
4. Blech: B08 (exakter Quellsatz), B05, B01, B07, dann B03/B04 (kurze Trompeten), B02 (Hornruf statt zurückgestellter ST-Spur), B06 (zwei Komponenten).
5. P06 und P08 zuletzt: sie brauchen HM-Antwortfenster bzw. Gedankenbeginn als Ereignis.
6. Prüfer und Mutationstest als Regressionswerkzeuge übernehmen; die Studien sind Referenzrealisierungen für Vergleiche mit dem Prozessor-MIDI.

## Offen / zurückgestellt

- XM-R18 (Zielauflösung), JW-R10 (keine Tonhöhen), Trompeten als Haltestimme/Ruf (benötigt Long/Legato → P2), HE-R09 auf Low Brass (kein Satzauftrag),
  JG-Q-003 Reihenklavier, Pop-Bläserantworten, Morricone-Blech.
- Griffweite über einer Dezime in AM-H06 (siehe 06).
- Registerprüfung am Patch: B06 obere Komponente MIDI 78–85.
- CC64, Keyswitches, Swell/SFZ, Tremolo, Glissando: nicht Teil von P1.
