# Reproduktion und Hörvergleich – harmonische Reaktionsfähigkeit

Bericht: [HARMONIC_RESPONSIVENESS_STEP1.md](../HARMONIC_RESPONSIVENESS_STEP1.md).

`reproduce.py REVISION TEMP OUTPUT` erstellt historische Header ohne Änderung
der produktiven Quellen und rendert dieselben Eingaben mit A, B und A+B.
B entfernt in der temporären Kopie ausschließlich die A-Sperre; eine erneute
identische Auswahl behält dort das alte Neustartverhalten. Die Eintrittsregel
für tatsächlich **neues** Material bleibt isoliert aktiv.

Beispiel vom Repository-Root:

```bash
python3 docs/development/4.0/responsiveness-step1/reproduce.py HEAD /tmp/response-step1-reproduction docs/development/4.0/responsiveness-step1/results
python3 docs/development/4.0/responsiveness-step1/compare.py
```

Die Ausgangsdaten werden aus dem bereits gesicherten Audit wiederverwendet:
`../response-audit/results/current_RAW.zip` und `xonly_current_RAW.zip`.
Kein erneutes vollständiges historisches Rendering erforderlich.

Je Variante 360 Läufe: alle acht Stile, drei Seeds, Szenarien 0/1/2/3/4/5/6/9/10/11
und statische Gegenläufe 101/102/103/104/111. WECHSEL Schlag.
Zu anderen Wechselrastern, Transport, ungeraden Taktarten und Swing gibt es
zusätzlich gezielte C++- und tatsächliche Plugin-/Exportprüfungen.

`COMPARISON.json/.csv`: jeder Einzelvergleich einschließlich MIDI-Prüfsumme,
erreichter Slots, Akkordwechsel und tatsächlich klingender Flächenbesetzungen.
`MEDIANS.json`: zusammengefasste drei Seeds; keine musikalischen Zielquoten.
`STATIC_REGRESSION.json`: unveränderte musikalische Entwicklung ohne Eingriff.
`MUSICAL_EXAMPLES.json`: konkrete Akkord-, Bass- und MIDI-Notenfolgen.
`MIDI_LISTENING.zip`: tatsächliche Engineausgabe in getrennten Rollenspuren.
Vier Versionen pro musikalischer Situation erlauben A, B und ihren gemeinsamen
Effekt getrennt anzuhören. Gleiche Instrumente und Pegel verwenden.

`E`/`S`-Rohdaten entsprechen dem im Audit dokumentierten Format. Die Beobachtung
des Zustands erfolgt alle 0,25 Viertelnoten; die MIDI-Ereignisse sind samplegenau.
Zustandsanteile sind keine Messung akustischer Klangqualität. Eine angezeigte
Wendung oder ein erreichter Slot wird nicht automatisch als hörbarer Kontrast
gezählt: zusätzlich werden die tatsächlich ausgegebenen Noten ausgewertet.

Weitere Nachweise: `grids.py BINARY` ergänzt die drei langsameren Wechselraster
mit kausal passenden statischen Gegenläufen. `static_clock.py BASELINE_CLOCK`
prüft alle acht geänderten statischen Kontrollen anhand der tatsächlichen alten
identischen Neustarts. Das CLOCK-Prüfprogramm wird mit dem vorhandenen
`prepare.py 2d03a89 TEMP --ablation clock` und `probe.cpp` gebaut.

Die abschließend bewahrte CUSTOM-Eintrittsregel ist nur in CUSTOM aktiv.
Der endgültige Produktquellstand e407a07 wurde zusätzlich in 24 vollständigen
Normalspuren (alle acht Stile, statisch/großer Sprung/X-Fahrt) erneut gegen die
Vergleichsserie geprüft: `FINAL_SOURCE_REPRO.json`, alle Daten exakt gleich.
Die getrennte CUSTOM-Serie verwendet den endgültigen Quellstand und entspricht
in 24 Fällen exakt dem gesicherten Ausgangsstand. In der Hauptserie bleibt
`chordBase` vor dem ersten Eingriff 0; die B-Diagnose bewahrt bei identischen
Auswahlen außerdem die frühere, etwa nach Ruhephasen mögliche Basis.
