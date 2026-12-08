# 12 · Technische Übergabe an Codex

Dieses Paket definiert **kein** proprietäres STROMSCORE-Format und keine Katalog-IDs der Engine. Die Dateien in `daten/` bilden ein eindeutiges, geprüftes Forschungsformat. Der Aufbau entspricht dem X-MAS-Paket, ergänzt um wenige neue Felder. Abbildung auf die Engine und Kompatibilitätsprüfung übernimmt Codex. Danach kann die Implementierung unmittelbar beginnen.

## Dateien

| Datei | Inhalt |
|---|---|
| `harmonische_modelle.json` | {{N_H}} Modelle mit: Profil (A/XA), XY, σ, System, Modus, Pedal, Akkorde (Start, Dauer, Code, Qualität, Tonklassen, Bass, Voicing), Stimmbewegung, Rhythmen, Texturprofil, zeitlich kompatible Motive mit Taktversatz, Morph-Nachbarn, Zwillinge, Priorität, Stufe, Sicherheit, Begründung, Quellenbezug |
| `harmonische_modelle.csv`, `harmonische_akkorde.csv`, `zwillinge.csv` | tabellarisch |
| `rhythmische_modelle.json/.csv`, `rhythmus_ereignisse.csv` | {{N_R}} Modelle mit Zeitart, Raster, Periode, Wiederkehr, Spuren, Ereignissen, Hauptakzenten und unverbindlicher Tempoempfehlung (`tempo_empfehlung_bpm`) |
| `motive.json/.csv`, `motiv_noten.csv`, `motiv_stuetzen.csv` | {{N_M}} Motive, Endungen, Paare, Risikomuster, zeitliche Verträglichkeit; Operatoren O01–O16 mit berechneten Beispielen (`operator_beispiele`) |
| `morphing.json`, `morphing_familien.csv`, `morphing_schritte.csv` | {{N_F}} Familien mit Zuständen, Schrittanalyse, Direktsprung und MIDI-Kanalbelegung des Hörbeispiels; Leitern; Rhythmus-Morphs; Nachbarschaften; reguläre Wechsel |
| `xy_feld_americana.json`, `xy_regionen_americana.csv` | Regionen, Koordinaten, σ, Statistik |
| `unruhe.json`, `unruhe_operatoren.csv` | Operatoren AU01–AU14, harmonische Zwillinge, rhythmische Zwillinge (`rhythmische_zwillinge`), bedrohte Varianten BV01–BV06 (`bedrohte_varianten`) |
| `texturprofile.json/.csv` | zehn Profile mit Rollenkurven und Instrumentierungsempfehlungen |
| `szenen.json` | Szenen (A/B) und UNRUHE-A/B-Reihen |

## Konventionen (gegenüber X-MAS erweitert)

- **Tonhöhe:** Offset zum Tonzentrum, das der globalen Tonart des Anwenders entspricht. Es wird nie dauerhaft verschoben. Beispiel-MIDI: Offset 0 = MIDI 48.
- **Neue Qualitäten:** `9sus4`, `sus24`, `m11`, `m69`, `maj7sus2`, `add4` sowie die Quartenklänge `Q3` und `Q4` (Grundton = tiefster Quartton). Die Intervalle stehen in `konventionen.qualitaeten`.
- **Polyakkord:** Code `POLY[a:q+b:q]`, zwei Dreiklänge mit dem unteren zuerst. Die Tonmenge ist die Vereinigung beider. Das Voicing ist fest vorgegeben: unterer Dreiklang eng, oberer Dreiklang darüber.
- **Symmetrische Qualitäten** (aug, o7) stehen immer mit Grundton = Bass. `o7` (vollvermindert) und `ø7` (halbvermindert) sind getrennt.
- **Dauern:** harmonisch in Vierteln (4/4), rhythmisch in Rasterschritten (16/12 je Takt).
- **Zeitarten:** „4/4“, „Triolen“, „6/8-Gefühl“ und „Zyklus n“ sind verschiedene Dinge (siehe 04).
- **Perkussion:** neue Funktionscodes `DR:besen`, `DR:rim`, `DR:shaker`.
- **Morphing:** Zwischenzustände sind optional. Direktsprung, gehaltene Töne und Phasenerhalt sind vorberechnet bzw. als Regel festgelegt.

## Stufen

Die Einordnung je Element steht in **10**.

- **A (Grundmaterial):** sofort spielbar. Dazu gehören:
  - Modelle der Stufe A;
  - 4/4-, Triolen- und 6/8-Rhythmen;
  - Texturkurven;
  - Morph-Familien;
  - Zwillinge;
  - Motive mit Verträglichkeitsliste.
- **B (weiterführend):**
  - Polyakkord- und Quartenmodelle, falls die Engine Voicings selbst wählt (dann die mitgelieferten Voicings übernehmen);
  - unabhängige Zyklen (3/4, 5/8);
  - die 8-taktige „Langsame Verdichtung“ mit Phasenerhalt;
  - Prärie-Galopp (nur punktuell);
  - UNRUHE AU05, AU07, AU08, AU10, AU12;
  - rhythmische Zwillinge (vorberechnete Ereignislisten, Umschaltung an der aktuellen Phase).
- **C (experimentell):** AU11 Bitonale Schicht, AU13 Jahrmarktsschatten.

**Keine neue Engine-Funktion ist Voraussetzung.**

## Echtzeit und Performance

- Alles Statische ist vorberechnet:
  - Tonmengen und Voicings;
  - Stimmbewegungen und Gemeinsamtöne;
  - Nachbarschaften mit Pivot-Akkord;
  - Morph-Zustände und Direktsprünge;
  - Zwillinge;
  - Verträglichkeitslisten;
  - Operatorbeispiele.
- Zur Laufzeit bleiben nur Gewichtung, Auswahl und Ereignisausgabe. Im Audiothread läuft keine Analyse.
- Es gibt keine Wartezeiten. Rhythmuswechsel erfolgen mit Phasenerhalt; Modellwechsel finden an der nächsten Akkord- bzw. Taktgrenze statt oder sofort, wenn die Engine das vorsieht.
- Speicherbedarf: vernachlässigbar.

## Werkzeuge

`werkzeuge/` enthält:
- Materialdefinitionen (`data_*.py`);
- Theorie und Voicing (`theory.py`, `harm.py`, `proc.py`);
- Generator (`build.py`) und Dokumenterzeugung (`gen_docs.py`);
- die **unabhängige Exportprüfung** (`pruefe_export.py`);
- den **Mutationstest** (`mutationstest.py`), der 20 absichtliche Fehlerarten einbaut und deren Erkennung nachweist (11c).

`pruefe_export.py` verwendet keine Generatormodule und liest MIDI mit einem eigenen Minimal-Parser. Damit eignet sich das Skript auch zur Prüfung von Codex-eigenen Konvertierungen. Benötigt werden `mido`, `matplotlib` und `numpy` (nur für den Generator).

## Offene Fragen an die Integration

1. **Voicing-Hoheit:** Übernimmt die Engine die Voicings? Für Polyakkorde, Quartenklänge, Morph-Familien und Zwillinge wird das empfohlen.
2. **Pedal auf der Dominante bzw. dem Tritonus** (z. B. {{IDN:erinnerung_sommer}}, {{IDN:unheimliches_kinderlied}}): Bleibt der Langer-Bass-Ausgang auf dem Pedal, während die Kurzer-Bass-Funktionen dem Akkordbass folgen?
3. **Rolle je Rhythmus:** In den Hörbeispielen spielt jede Rolle nur ein Rhythmusmodell (das erste der Liste). Stimmt das mit der Engine überein?
4. **Tonfunktionen** `NX`, `A*±1`, `T+12`: Stimmen die hier dokumentierten Realisierungsregeln mit der Engine überein?
5. **Zwilling-Überblendung:** tonweise (Empfehlung) oder per Velocity?
6. **Rhythmische Zwillinge:** Schaltet die Engine zwischen Original- und Zwillings-Ereignisliste phasenerhaltend um (empfohlen), oder interpoliert sie die Einsätze?
