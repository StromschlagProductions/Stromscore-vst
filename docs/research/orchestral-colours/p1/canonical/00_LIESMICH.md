# STROMSCORE 5.0 – Orchestral Colours P1: Piano und Blechbläser

Musikalische Materialproduktion zu den Codex-Aufträgen A (Piano) und B (differenziertes Blech) aus
`docs/research/orchestral-colours/CLAUDE_FOLGEAUFTRAEGE.md`, Repository-Stand `a3b7b2e`
(Branch develop/orchestral-colours-study). Zeitbasis **960 PPQ**, Sechzehntel = 240 Ticks, 4/4-Takt = 3840 Ticks.
Bestehende Quell-IDs bleiben unverändert; neue Objekte tragen das Präfix `OC-`.

**Hörprüfung: nicht durchgeführt.** Alle Aussagen sind aus den Daten abgeleitet und maschinell geprüft;
nichts wurde gerendert oder angehört.

## Inhalt

| Datei | Inhalt |
|---|---|
| 01_Quellenlage.md | gelesene Dokumente und Quelldaten, Zugänglichkeit, Prüfsummen, Abgrenzungen |
| 02_Piano_Module.md | 8 Piano-Module mit 9 Zellen: Ereignistabellen, Handverträge, Übernahmen |
| 03_Blechsaetze.md | 8 Blechsätze für HORNS / TRUMPETS / LOW BRASS: Stimmverteilung, Farbträger, Bindung, Atem |
| 04_Stilregeln.md | Nutzung in allen elf Profilen und CUSTOM |
| 05_Aufgabenuebernahmen_und_Uebergaenge.md | Ergänzen / Übernehmen / Schweigen, Übergänge, Tastenbesitz, Transport |
| 06_Konsistenzbericht.md | Ergebnis der unabhängigen Prüfung und des Mutationstests |
| 07_Codex_Uebergabe.md | Datenvertrag, Abbildung auf LayerPlan, offene Punkte, Integrationsreihenfolge |
| daten/ | JSON/CSV: Module, Sätze, Stilregeln, Studien, alle Studiennoten, Quellenauszug mit SHA256 |
| midi/piano, midi/blech | 52 Studien (Format 1, 960 PPQ) |
| werkzeuge/ | Generator, unabhängiger Prüfer, Mutationstest, Dokumentgenerator |

## Kanäle der Studien (Voreinstellung, frei konfigurierbar)

Bestehende Rollen 1–10 unverändert (Kontextspuren: LF 1, KF 2, LB 3, KB 4, HM 9). Neue Träger: **PIANO 11, HORNS 12, TRUMPETS 13, LOW BRASS 14**.
Feste P1-Artikulationen: Piano Konzertflügel; Horns Long; Trumpets Short Marcato; Low Brass Long. Keine Keyswitches, keine CC.

## Neu erzeugen und prüfen

```
python3 werkzeuge/bauen.py <ausgabe>            # benötigt das Repository (STROMSCORE_REPO)
python3 werkzeuge/doku.py <ausgabe>
python3 werkzeuge/pruefe_export.py <ausgabe> [<repository>]
python3 werkzeuge/mutationstest.py <ausgabe> [<repository>]
```
Der Prüfer importiert keinen Generatorcode und besitzt einen eigenen MIDI-Parser und eine eigene Tonauflösung.
