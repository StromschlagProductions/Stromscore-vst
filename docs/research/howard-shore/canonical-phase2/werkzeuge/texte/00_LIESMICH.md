# STROMSCORE · Stilprofil „Shore / Mittelerde“ · Forschungspaket Phase 2

Vollständig überarbeitetes, in sich konsistentes Forschungs- und Materialpaket für ein STROMSCORE-Stilprofil auf Grundlage der kompositorischen Grammatik von Howard Shores Musik zur Herr-der-Ringe-Trilogie. Es ersetzt das Phase-1-Paket vollständig.

## Inhalt auf einen Blick

| Bereich | Phase 1 | Phase 2 |
|---|---|---|
| Harmonische Modelle | 30 | **{{N_MODELLE}}** (alle mit Voicing, Bass, Dauern, geprüft) |
| Rhythmische Modelle | 18 | **{{N_RHYTHMEN}}** (4/4 und unabhängige Zyklen getrennt) |
| Motivformen | 16 | **{{N_MOTIVE}}** + 12 Operatoren, Endungen, Reharmonisierungen |
| Morphing-Familien | 14 | **{{N_MORPH}}** + 6 Intensitätsleitern + 6 Rhythmus-Morphs + Nachbarschaften aller Modelle |
| Modelle unter Y 0,20 | 8 | **25** (14 davon unter Y 0,10) |
| Automatische Konsistenzprüfung | – | ja, ohne Befund (Bericht 10) |
| MIDI-Hörproben | – | für jedes Modell, Motiv, jeden Rhythmus und jede Morph-Familie |

## Dokumente

| Datei | Inhalt |
|---|---|
| `01_Hauptbericht.md` | überarbeiteter musikwissenschaftlicher Bericht |
| `02_Quellenverzeichnis.md` | Quellen mit Fundstellen und Belastbarkeit |
| `03_Harmonischer_Materialkatalog.md` | alle Harmoniemodelle mit Akkordtabellen, Voicings, Stimmbewegung, Nachbarn |
| `04_Rhythmischer_Materialkatalog.md` | alle Rhythmusmodelle mit Rasterbild und Ereignistabellen, Rhythmus-Morphs |
| `05_Motivischer_Materialkatalog.md` | Motive, Operatoren, Endungen, kompatible Modelle |
| `06_Texturen_und_Rollen.md` | Rollenfunktionen, Texturprofile mit weichen Kurven, Ausblick Tremolo/Glissando |
| `07_XY_Feld.md` | Feldlogik, Gewichtung, Regionen, Verteilungsstatistik, Abbildung |
| `08_Morphing_Katalog.md` | Morph-Familien mit berechneter Schrittanalyse, Leitern, Nachbarschaften, reguläre Wechsel |
| `09_UNRUHE_Konzept.md` | Operatoren U01–U14, Bänder, Wechselwirkung mit X/Y, berechnete Beispiele |
| `10_Konsistenzpruefbericht.md` | Prüfungen, Ergebnisse, Korrekturen gegenüber Phase 1, ungeprüfte Eigenschaften |
| `11_Codex_Uebergabe.md` | Datenformat, Konventionen, Stufen A/B/C, Performance, offene Fragen |
| `daten/` | JSON- und CSV-Dateien aller Kataloge |
| `midi/` | Hörproben (Tempo 72 bzw. 84 BPM, Beispieltonart C) |
| `abbildungen/xy_feld.png` | Karte aller Modelle im XY-Feld |
| `werkzeuge/` | Python-Quelltext der Materialdaten, des Prüfskripts und des Generators (`python3 build.py && python3 gen_docs.py` erzeugt Daten, MIDI, Abbildung und Berichte neu; benötigt `mido`, `matplotlib`, `numpy`) |

## Kennzeichnung

- **[BELEGT] / [FAN] / [ANALYSE] / [ABLEITUNG] / [VERMUTUNG]** im Bericht.
- Im Material: **Sicherheit** B (Klasse belegt) / A (eigene Analyse) / D (freie Ableitung) und **Stufe** A (Grundmaterial) / B (Erweiterung) / C (experimentell).

## Wichtige Hinweise

- Keine Partitur- oder Audioanalyse. Keine Melodie, kein Leitmotiv und keine Passage aus den Filmen wird reproduziert. Belegt sind Verfahren und Progressionsklassen, nicht konkrete Modelle.
- Die Klangwirkung ist nicht vorgehört: Die MIDI-Dateien sind zum Abhören und Aussortieren gedacht.
- Tonnamen in den Dokumenten stehen beispielhaft in C und mit ♯/♭; die Daten selbst sind transponierbar (Offsets).
- Dateinamen der MIDI-Dateien sind aus technischen Gründen ohne Umlaute geschrieben.
