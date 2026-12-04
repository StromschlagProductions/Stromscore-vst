# Reproduktion der Feld-/UNRUHE-Untersuchung

Diese Werkzeuge dienen ausschließlich der Untersuchung des Produktstands 9c4022c. Sie ändern weder `Source/` noch produktive Daten. Die Öffnungsvarianten sind keine Pluginänderungen und keine musikalische Freigabe.

## Vorhandene Ergebnisse auswerten

Vom Repositorywurzelverzeichnis aus, mit Python 3, pandas, numpy und matplotlib:

```bash
python3 docs/development/4.0/field-distribution/analyse.py
python3 docs/development/4.0/field-distribution/analyse_unrest.py
python3 docs/development/4.0/field-distribution/analyse_opening.py
MPLCONFIGDIR=/tmp/stromscore-field-audit/mpl XDG_CACHE_HOME=/tmp/stromscore-field-audit/cache python3 docs/development/4.0/field-distribution/plots.py
python3 docs/development/4.0/field-distribution/listening.py
```

Dies liest die archivierten Roh-/Summendaten und erzeugt CSV, Diagramme und MIDI-Hörpaare erneut. Es sind keine neuen Renderings erforderlich. `listening.py` liest die geschriebenen MIDI-Dateien zurück und vergleicht alle Ereignisse mit den CSV-Originalen.

## Offline-Diagnoseprogramme

C++17-Compiler; keine JUCE-/VST3-Kompilierung. Standardmäßige temporäre Pfade der vorhandenen Prüfprotokolle:

```bash
python3 Tests/ExecutionFixtures.py /tmp/stromscore-field-audit/headers
c++ -std=c++17 -O2 -I/tmp/stromscore-field-audit/headers docs/development/4.0/field-distribution/probe.cpp -o /tmp/stromscore-field-audit/probe
python3 docs/development/4.0/field-distribution/prepare_unrest.py /tmp/stromscore-field-audit/observed --variant observed
c++ -std=c++17 -O2 -I/tmp/stromscore-field-audit/observed docs/development/4.0/field-distribution/probe.cpp -o /tmp/stromscore-field-audit/unrest-probe
```

Analog wird mit `prepare_unrest.py DEST --variant VARIANT` eine gesonderte Headerkopie erstellt und mit `-IDEST` kompiliert. Benötigte Zuordnung:

| Header-Variante | Binärdatei | Ergebnislabel / CLI |
|---|---|---|
| `observed` | `unrest-probe` | `unrest` (Standard) |
| `open_riss_guard` | `guard-probe` | `--label guard-only --diagnostic` |
| `neutral_riss_cell` | `cell-probe` | `--label neutral-cell --diagnostic` |
| `templates_open` | `open-probe` | `--label templates-open --diagnostic` |
| dieselbe `templates_open` | `open-probe` | `--label open-release --diagnostic --policy-variant 3` |
| `templates_custom_open` | frei wählbar, z. B. `custom-open-probe` | `--label templates-custom-open --custom-diagnostic` |
| `active_open` | `active-probe` | `--label active-open --active-diagnostic --policy-variant 1` |

Die Labels werden an `unrest.py BINARY ...` übergeben. Sämtliche Programme sind unabhängig vom Plugin. Eine Quelle mit dem Diagnoseflag darf nicht in ein Plugin-Paket gelangen.

## Katalog und Auswahlraster

```bash
/tmp/stromscore-field-audit/probe catalog > docs/development/4.0/field-distribution/results/CATALOG.csv
```

Für die Rasterkomprimierung muss die Ausgabe über eine Pipe in den Python-Gzip-Writer laufen. Ein an den Subprozess weitergereichter Dateideskriptor eines `gzip.open()` schreibt sonst unkomprimierte Daten am Writer vorbei:

```python
import gzip,subprocess
with subprocess.Popen(['/tmp/stromscore-field-audit/probe','grid'],stdout=subprocess.PIPE) as proc:
    with gzip.open('docs/development/4.0/field-distribution/results/SELECTION_GRID.csv.gz','wb') as target:
        while data := proc.stdout.read(1024*1024):
            target.write(data)
    assert proc.wait()==0
```

## Reguläre und diagnostische Renderings

```bash
python3 docs/development/4.0/field-distribution/run.py /tmp/stromscore-field-audit/probe --cohort all
python3 docs/development/4.0/field-distribution/unrest.py /tmp/stromscore-field-audit/unrest-probe
python3 docs/development/4.0/field-distribution/unrest.py /tmp/stromscore-field-audit/guard-probe --label guard-only --diagnostic
python3 docs/development/4.0/field-distribution/unrest.py /tmp/stromscore-field-audit/cell-probe --label neutral-cell --diagnostic
python3 docs/development/4.0/field-distribution/unrest.py /tmp/stromscore-field-audit/open-probe --label templates-open --diagnostic
python3 docs/development/4.0/field-distribution/unrest.py /tmp/stromscore-field-audit/open-probe --label open-release --diagnostic --policy-variant 3
python3 docs/development/4.0/field-distribution/unrest.py /tmp/stromscore-field-audit/custom-open-probe --label templates-custom-open --custom-diagnostic
python3 docs/development/4.0/field-distribution/unrest.py /tmp/stromscore-field-audit/active-probe --label active-open --active-diagnostic --policy-variant 1
python3 docs/development/4.0/field-distribution/verify.py
```

`run.py` übernimmt bereits vollständig vorhandene reguläre Kohorten. `unrest.py` schreibt die angegebene Kohorte neu; deshalb nur bei beabsichtigter Neumessung ausführen. Die aktive Öffnung wurde ursprünglich über dieselben CLI-Aufrufe gerendert; der Runner archiviert dafür jetzt zusätzlich dieselben UNRUHE-Zähler wie bei den übrigen Gegenproben. MIDI-Ereignisse und Fallnamen bleiben gleich.

CLI eines Einzelfalls:

```
BINARY render STYLE SEED SCENARIO GRID Z BARS POLICY_VARIANT X Y [BLOCK=7200] [LEG=16] [CC=0] [CUSTOM=-1]
```

Stile: 0 Neutral, 1 Barry, 2 Herrmann, 3 Williams, 4 Morricone, 5 Carpenter/Dark Synth, 6 Goldsmith, 7 Pop/Rock. GRID: 0 Schlag, 1 Takt, 3 vier Takte. POLICY_VARIANT: 0 Ist, 1 Ruhezone aus, 2 Retention global 1, 3 beides, 4 Kontinuitätsbonus 1.

SCENARIO:

- 0: statische X/Y.
- 1/2/3: von 0/0 nach .2/0, 0/.2, .2/.2.
- 4/10: Rechteck .02–.30 bzw. .02–.18.
- 5/6/11: X 0–1 bei Y=.08/.18/.30.
- 7: Y 0–1 bei X=.08.
- 8/9: Rechtecke .40–.68 bzw. .70–.98.
- 14: zuerst 0/0, nach acht Viertelnoten statisches X/Y-Ziel.
- 16: X/Y statisch, Z nach acht Viertelnoten von 0 nach 1.

Einwegfahrten halten acht Viertelnoten, fahren bis zur Mitte des gesamten Renderings und halten danach die Zielposition. Bei 64 Takten endet die Fahrt an Viertelnote 128. Rechtecke verwenden `LEG` Viertelnoten pro Seite. Das Eingabesignal ist an festen 3.600-Sample-Punkten definiert; andere Blockgrößen verändern deshalb nicht die Automationszeitpunkte.

CUSTOM ≥0: Aufnahme einer tatsächlich automatisch gespielten Identität während 16 Viertelnoten, anschließend dieselbe Identität bei `customUnrest=CUSTOM/100`. Anzeige im Custom-Feld = 80+20·customUnrest. Kein künstliches Erzwingen einer Harmonie-ID.

## Rohdatenformat

- `E,sample,type,channel,key,value,output`: tatsächliches MIDI-Ereignis. `type=0` Note, `value=0` Note-off; `type=1` CC.
- `S,...`: beobachteter Zustand alle 7.200 Samples (250/1000 Viertelnoten); musikalische Zeitwerte in 960-PPQ-Ticks. Feldnamen stehen in `metrics.py`.
- `D,sample,tag,output,key,velocity`: physischer Riss- (`-1001`) oder Fremdton- (`-1002`) Anschlag. Zusätzliche Provenienz, kein weiteres MIDI-Ereignis.
- `A,...`: acht Zähler: Riss-Aufruf, Start zugelassen, Rhythmusprüfung passiert, Tonprüfung passiert, physische Riss-Noten, Fremdton-Aufruf, dessen Vorprüfung passiert, physische Fremdtonnoten.
- `F,sourceID,identityID,heard`: tatsächlich gespeicherte CUSTOM-Identität.

Bei Datenvergleichen D-Zeilen nicht zusätzlich zu E als Noten zählen. ZIP-Container-/Gzip-Zeitstempel sind kein musikalischer Vergleich; dafür die E-Ereignisse und `event_sha256` verwenden. Der breite Färbungswechsel verändert den vorhandenen Inhaltshash; isolierte Riss-Gegenproben trennen diesen Effekt von der eigentlichen Sperre.
