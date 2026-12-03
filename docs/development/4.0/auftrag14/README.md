# Auftrag 14 – Forschungsstand und Reproduktion

Basis47ac36e, Branch `develop/stromscore-4.0`. [Hauptbericht](../INVESTIGATION_14.md), [Quellen/Evidenz](SOURCES.md), [Höranleitung](validation/midi/README.md), [Hör-ZIP](validation/MIDI_LISTENING.zip), [zwölf Zeitdiagramme](validation/TRANSITION_TIMELINES.pdf).

## Umfang

Nur Dokumentation und Offline-Diagnostik in `docs/`. Produktcode, GUI, Datenkataloge, Ausdruck, DICHTE, CUSTOM, LIVE und Partnerrepository unverändert. Kein neuer Plugin-Build. Keine vollständigen Tests oder Windows-/Sanitizerzyklen. Auftrag13 ist grundsätzlich positiv musikalisch abgenommen. Umsetzung des Folgekonzepts bleibt einer gemeinsamen Entscheidung vorbehalten.

## Reproduzieren

Vom Repositoryhauptverzeichnis auf dem unveränderten Basisstand aus; Python3, g++17 und für die Diagramme Matplotlib3 benötigt. Keine JUCE-/Plugin-Neukompilierung. Die Tests-Hilfsdatei wird nur zur Sichtbarkeit interner Zustände wiederverwendet, es wird kein Testzyklus gestartet.

```sh
python3 Tests/ExecutionFixtures.py /tmp/transition14-headers
g++ -std=c++17 -O2 -I/tmp/transition14-headers docs/development/4.0/auftrag14/probe.cpp -pthread -o /tmp/transition14-probe
python3 docs/development/4.0/auftrag14/render.py /tmp/transition14-probe /tmp/transition14-raw
python3 docs/development/4.0/auftrag14/analyse.py /tmp/transition14-raw docs/development/4.0/auftrag14/validation
python3 docs/development/4.0/auftrag14/recheck_units.py /tmp/transition14-probe /tmp/transition14-raw
python3 docs/development/4.0/auftrag14/present.py
python3 docs/development/4.0/auftrag14/verify.py
```

`ExecutionFixtures.py` kopiert vorhandene Source-Header nach `/tmp` und fügt ausschließlich `friend struct ExecutionTestAccess` in `Generator` und `AlternativeSearch` ein. Keine Produktfunktion wird ersetzt, gemockt oder verändert. Der Probehelfer liest Zustände und Claims, ruft aber für die Ausführung den wirklichen `Generator::process()` auf. Die zusätzliche Warteinheitenbeobachtung arbeitet ausschließlich auf einer Kopie; die fünf gespeicherten Gleichheitsnachweise bestätigen unveränderte Ereignisse.

`record()` gewinnt CUSTOM-Material nach16Takten realer Ausgabe. Danach startet ein neuer Generator für den24taktigen Forschungsclip. Dadurch sind gespeicherte Identität und unabhängiger Aufführungszustand getrennt. Hauptmelodie standardmäßig AUS, im benannten Zusatzfall EIN. Kein absichtlicher Fehler oder erzwungener Wendungsindex wird eingeführt.

Der Originaldatensatz in `RAW_TRACES.zip` enthält75×5CSV-Dateien: Events, Zustände, physische Claims, Wünsche und gespeicherte Materialien. Die später ergänzten fünf Warteinheiten-Spuren liegen separat unter `unit_recheck/`. Ein frischer Lauf mit der endgültigen Probe erzeugt zusätzlich eine `units.csv` je Render; damit kann das frisch erzeugte ZIP mehr Dateien enthalten. **Die ursprünglichen 375CSV-Dateien und ihre Ereignisse bleiben dieselbe Referenz.** ZIP-Kompressions-/PDF-Metadaten und Zeitstempel sind keine musikalischen Regressionseigenschaften.

## Leseschlüssel

- Rollenindex0–8: LF, KF, LB, KB, AR, TU, ST, GS, HM; Standardkanäle1–9. MIDI-Events `type=0`: `value>0` Note-on, `value=0` Note-off; `type=1`: `note`=Controller, `value`=CC-Wert.
- `sample` ist absolut bei48kHz. 1q=28.800Samples, 1Tick=30Samples; PPQ960. Motivreferenz/Quell-ID/Sequencer-Ursprung sind Beobachtungen, kein Beweis, dass alle Plannoten erklungen sind. `claims` kann am Wunschzeitpunkt doppelte identische Snapshots enthalten; das sind **keine doppelten MIDI-Note-ons**.
- `states` ist nach einem Block aufgenommen, mit dessen Anfang beschriftet; außerhalb ausgerichteter Grenzen begrenzte Beobachtungsunschärfe. Im Gegensatz dazu sind Events exakt datiert. `pending_tick=-1` bedeutet kein CUSTOM-Übernahmetermin.
- CUSTOM `adopt_sample`: tatsächliche beobachtete Übernahme der gespeicherten Ziel-ID. Normal: erste folgende Harmonie-ID-Änderung, kein garantierter kausaler Übergang bei kleinem Wunsch.
- `ended_before_claim_deadline` ist eine nominelle Verkürzung, **kein automatisches Fehlerurteil**. Eine neue Harmonie kann das erfordern. `lf_common_pcs` meint Tonklassen, `lf_common_keys` dieselben physischen LF-Noten; diese dürfen nicht verwechselt werden.
- SMF960PPQ, zehn Tracks: Dirigent+neunRollen. Ableitung aus Sample-Ereignissen, höchstens0,5Tick Rundung; kein erneuter Test des Plugin-Exporters. End-Stop nach24Takten nicht als musikalische Ablösung auswerten.

## Situationen

| Code | Eingriff |
|---|---|
| c00 | Neutral kleine XYZ-Bewegung |
| c01 | Neutral kontrastierende Bewegung |
| c02 | Dark Synth gehalten→nervös, unabhängige lange Harmoniequelle |
| c03 | Williams ruhig→bewegt |
| c04 | Pop/Rock kontrastierende Bewegung |
| c05 | Morricone dunkel→hell |
| c06 | CUSTOM Barry→Herrmann |
| c07 | CUSTOM Williams→Goldsmith |
| c08 | CUSTOM getragene Spielart→Dark Synth |
| c09 | CUSTOM dramatischer Williams→ruhiger Neutral |
| c10 | Zwei Adressen, identisches Morricone-Material |
| c11 | CUSTOM A/B-Richtungswechsel, zuletzt B |
| c12 | CUSTOM HARMONIE HALTEN |
| c13 | CUSTOM Rücknahme vor Übernahme, zuletzt A |
| c14 | Goldsmith ruhig→bewegt |
| c15 | Barry ruhig→bewegt |
| c16 | Herrmann ruhig→angespannt |
| c17 | CUSTOM drei Regionen: Neutral/Herrmann/Williams |

g0=Schlag, g1=Takt, g2=zweiTakte, g3=vierTakte. Der erste Wunsch liegt beiq17,5; c11/13/17 haben weitere Eingaben beiq18/18,5/19 und bei c11/17 nochmalsq21. Exakte XYZ-Werte im Quelltext und `requests.csv`, tatsächlich gespeicherte Quellen in `material.csv`.

## Gesicherter Abschluss

`validation/ARTIFACT_CHECK.json`: ausschließlich Dateiintegrität, Datensatzkonsistenz, MIDI-Bilanz und der gezielte Blockvergleich. `validation/MANIFEST.json`: Basis-Commit, unveränderte Produktverzeichnisse und SHA256 der Forschungsdateien/interner Quellen. Keine akustische Freigabe und keine neue gesamte Plugin-Qualifikation.

Nach Forschungssicherung und Push endet dieser Auftrag. Kein Folgekonzept wurde implementiert.
