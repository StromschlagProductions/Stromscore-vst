# 12 · Technische Übergabe an Codex

Das Paket definiert **kein** proprietäres STROMSCORE-Format und keine Katalog-IDs der Engine. Die Dateien in `daten/` sind ein eindeutiges, geprüftes Forschungsformat. Die Abbildung auf die Engine und die Kompatibilitätsprüfung übernimmt Codex.

## Dateien

| Datei | Inhalt |
|---|---|
| `harmonische_modelle.json` | {{N_H}} Modelle: Profil, XY, σ, System, Pedal, Akkorde (Start, Dauer, Code, Qualität, Tonklassen, Bass, Voicing), Stimmbewegung, Rhythmen, Texturprofil, zeitlich kompatible Motive mit Taktversatz, Nachbarn, Zwillinge, Priorität |
| `harmonische_modelle.csv`, `harmonische_akkorde.csv`, `zwillinge.csv` | tabellarisch |
| `rhythmische_modelle.json/.csv`, `rhythmus_ereignisse.csv` | {{N_R}} Modelle mit Zeitart, Raster, Periode, Wiederkehr, Spuren, Ereignissen |
| `motive.json/.csv`, `motiv_noten.csv`, `motiv_stuetzen.csv` | {{N_M}} Motive, Endungen, Operatoren O01–O12, Risikomuster, zeitliche Verträglichkeit |
| `morphing.json`, `morphing_familien.csv`, `morphing_schritte.csv` | {{N_F}} Familien mit Zuständen, Schrittanalyse und Direktsprung; Leitern; Rhythmus-Morphs; Nachbarschaften; reguläre Wechsel |
| `xy_feld_xmas.json`, `xy_regionen_xmas.csv` | Regionen, Koordinaten, σ, Statistik |
| `unruhe.json`, `unruhe_operatoren.csv` | Operatoren XU01–XU12 und Zwillinge |
| `texturprofile.json/.csv` | neun Profile mit Rollenkurven und Instrumentierungsempfehlungen |
| `szenen.json` | Zuordnung der Szenen-Hörproben |

## Konventionen

- **Tonhöhe:** Offset zum Tonzentrum. Tonzentrum = globale Tonart des Anwenders; sie wird nie dauerhaft verschoben. Beispiel-MIDI: Offset 0 = MIDI 48.
- **Akkord:** Grundton + Qualität (feste Intervalle) + Bass-Tonklasse. Symmetrische Qualitäten (aug, o7) stehen immer mit Grundton = Bass.
- **Dauern:** harmonisch in Vierteln (4/4); rhythmisch in Rasterschritten (16/12/24 je Takt).
- **Zeitarten:** „Triolen“, „6/8-Gefühl“ und „Zyklus n“ sind verschiedene Dinge (siehe 04).
- **Morphing:** Zwischenzustände sind optional. Direktsprung, gehaltene Töne und Phasenerhalt sind vorberechnet bzw. als Regel festgelegt.

## Stufen

**A · Grundmaterial für eine unmittelbar spielbare Version**

- Modelle der Stufe A (vor allem Priorität 1, siehe 10);
- 4/4-, Triolen- und 6/8-Rhythmen;
- Texturprofile als Dichtekurven;
- Nachbarschaften und Morph-Familien;
- Zwillinge;
- Motive mit Verträglichkeitsliste.

**B · Wahrscheinlich mit vorhandenen Verfahren umsetzbar**

- Unabhängige Zyklen (3/4-Walzer, 3/8, 5/8) als Sequenzen mit eigener Periode – die Engine besitzt laut Anwender unabhängige rhythmische Perioden.
- Stufe-B-Modelle: umgelenkte Kadenz, Medianten-Ketten.
- UNRUHE XU05–XU08 und XU10.

**C · Experimentell**

- Bitonale Schicht (XU11);
- Tremolo- und Glissando-Rolle.

**Keine neue Engine-Funktion ist Voraussetzung.**

## Echtzeit und Performance

- Alles Statische ist vorberechnet: Tonmengen, Voicings, Stimmbewegungen, Gemeinsamtöne, Nachbarschaften mit Pivot-Akkord, Morph-Zustände, Direktsprünge, Zwillinge und Verträglichkeitslisten.
- Zur Laufzeit bleiben nur Gewichtung, Auswahl und Ereignisausgabe. Es gibt keine Analyse im Audiothread.
- Keine Wartezeiten: Rhythmuswechsel erfolgen mit Phasenerhalt; Modellwechsel an der nächsten Akkord- bzw. Taktgrenze oder sofort, wenn die Engine das vorsieht.
- Speicherbedarf vernachlässigbar ({{N_H}} Modelle mit je 2–8 Akkorden und ≤ 6 Tönen).

## Werkzeuge

`werkzeuge/` enthält:

- die Materialdefinitionen (`data_*.py`);
- den Generator (`build.py`);
- die Dokumenterzeugung (`gen_docs.py`);
- die **unabhängige Exportprüfung** (`pruefe_export.py`).

Ablauf nach Änderungen: `python3 build.py && python3 pruefe_export.py && python3 gen_docs.py`. Benötigt werden `mido`, `matplotlib` und `numpy`. `pruefe_export.py` verwendet keine Generatormodule und eignet sich auch zur Prüfung von Codex-eigenen Konvertierungen, solange das Exportformat gleich bleibt.

## Offene Fragen an die Integration

1. **Voicing-Hoheit:** Übernimmt die Engine die Voicings (empfohlen für Morph-Familien und Zwillinge) oder nur Tonmengen und Bass?
2. **Tonfunktionen** `NX`, `A*±1`, `T+12`: Stimmen die hier dokumentierten Realisierungsregeln mit der Engine überein?
3. **Walzer-Zyklus und Harmonie:** Akkordwechsel bleiben auf 4/4-Taktgrenzen, der Walzer läuft unabhängig (Empfehlung). Motive im Walzer-Zyklus sind nur zu Modellen verträglich, für die die Zeitprüfung das bestätigt.
4. **Zwilling-Überblendung:** Tonweise umschalten (ein Ton pro Akkord wechselt) oder Velocity-Überblendung zweier Stimmen? Empfehlung: tonweise, weil die Stimmenzahl gleich bleibt.
5. **Szenen-Hörproben** nutzen bewusst einfache Realisierungsregeln; maßgeblich sind die Daten.
