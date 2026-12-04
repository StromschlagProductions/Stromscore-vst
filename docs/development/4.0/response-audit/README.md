# Reproduktion der Ursachenanalyse

Hauptbericht: [MUSICAL_RESPONSIVENESS_AUDIT.md](../MUSICAL_RESPONSIVENESS_AUDIT.md).
Der unveränderte Auftrag steht in `REQUEST.md`. Untersuchung vom4.12.2026.

## Grenzen und Trennung

Keine produktiven Source-, Daten-, GUI- oder Teständerungen. Kein Plugin-Build,
keine CI-Ausführung, kein Release-Eingriff. Kleine Offline-C++-Helfer werden
gegen temporäre historische Header kompiliert. Diagnosevarianten sind keine
freigegebenen Reparaturen. Die Klanginstrumente des Anwenders und seine konkrete
CUSTOM-Palette lagen nicht vor.

Kernbedingungen:64Takte,4/4,100BPM,48kHz,480Samples,TonartD, Seeds0/7/23,
Melodie/Legato/Motiv EIN, Auto/Follow, Dichte100, unbegrenzt ohne Fahrt/Aufbau,
Nutzer-Hold AUS. Normalserie CC AUS und Stich Akkordmodus, ausdrücklich getrennt
vom festen Plugin-Standard. CC-Zusatzserie mit gleichem Kernsetting/CC EIN.
Ein reale-Prozessor-Nachweis nutzt daneben das vorhandene unveränderte Testhost-
Programm und echte APVTS-/LIVE-Kommunikation; es ersetzt keinen Sampletrace.

`E`: Sample,Typ,Kanal,Taste,Wert,Ausgang. Typ0=Note,1=CC.
`S`: Blockanfangs-Sample,Profil,X,Y,Z,Harmonie-ID,Slot,Root,Typ,Maske,
Kandidaten,relativePassung,Kandidatengrenze,Ruhe,GS-ID/Anzahl/Plan/Beginn/Ende,
HM-ID/Anzahl/Plan/Beginn/Ende,ganze definierte Folge.
`M`: gespeicherte Motividentität/Quelle und tatsächliche Intervalle/PPQ-Zeiten.
`R/C/F`: CUSTOM-Anfragen, übernommene Identität/Termin und tatsächlich erfasste Quellen.
`H/D`: beobachtete Zeitverankerung / direkter Nachweis einer erneuten Wahl derselben ID.
Zustandsbeobachtung alle0,25Viertelnoten; Note-/Controllerereignisse samplegenau.

## Normale und historische Produktionsläufe

Vom Repository-Root aus, Python3,C++17 und matplotlib:

```bash
python3 docs/development/4.0/response-audit/prepare.py 2d03a89 /tmp/response-audit/current
c++ -std=c++17 -O2 -I/tmp/response-audit/current docs/development/4.0/response-audit/probe.cpp -o /tmp/response-audit/current-probe
python3 docs/development/4.0/response-audit/run.py /tmp/response-audit/current-probe current --output docs/development/4.0/response-audit/results
```

Historisch dieselben Schritte mit den Referenzen:

| Label | Git-Stand | Kohorte |
|---|---|---|
|v3|ce495783|history|
|preauto|26627c8|history|
|auto06|d09c358|history|
|pre15|47ac36e|history|
|current|2d03a89|full|

Bei den historischen `run.py`-Aufrufen `--cohort history` ergänzen.
Die3.0-Abbildung wählt Pop/Rock über dessen damalige Genre-Strategie und alle
anderen Stile über ihre tatsächliche damalige Profilidentität. Keine erzwungenen
Wendungsindizes oder neuen musikalischen Tonregeln.

Szenarien0statisch,1klein,2mittel,3gegenüberliegend,4warm→bedrohlich,
5langsame/6schnelleRechteckfahrt,7Richtungswechsel,8Stilwechsel,
9statischmaximal,10statischniedrig. Die Nummer+100 ist das unveränderte
Gegenrendering derselben Anfangslage. Sprünge bei q17,5; Rechteckfahrten ab q16.
Zusätzlich Szenario11: ausschließlich X hin/zurück, Y=.8/Z=.5 konstant,
Start q17,5, vierViertelnoten je Richtung.111ist sein statischer Kontrolllauf.

Für `xonly_current`/`xonly_v3` neu kompilieren und
`run.py BINARY LABEL --scenarios 11,111,106 --output .../results` aufrufen.
Diese Kontrollserie bleibt von der großen Kontextübersicht getrennt.

## Isolierte Diagnosevarianten

`prepare.py 2d03a89 TEMP --ablation NAME`, denselben `probe.cpp` dagegen kompilieren.
Anschließend `run.py BINARY NAME --cohort ablation --output .../results`.

- `entry_off`: nur zusätzliche Eintrittsstimmführung aus.
- `anchors`: weiche gewöhnliche Stimmführung ohne zusätzliche Eintrittsoptimierung;
  verfasste Voicings und explizite Bindungen bleiben geschützt.
- `lf_rearticulate`: grobe physische Neuartikulation bei vorhandenem LF-Angriff.
  Diese Diagnose kann ausdrücklich komponierte Bindungen verletzen, deshalb
  keine produktionsgeeignete Lösung.
- `same_id`: keine neue Verankerung, wenn `maybeSwitch()` denselben Index wählt;
  hier `--cohort history` verwenden.

Ohne neue Headerkopie laufen vier reine Policy-Diagnosen mit dem aktuellen
Binary und `--cohort ablation --mode N`:2Beibehaltungsgrenze1,
3Kontinuitätsbonus1,4Wiederverwendungsgewicht1,5Hauptmelodie AUS.
Die Ergebnisse werden als `policy2` bis `policy5` benannt.

`--ablation clock` ergänzt ausschließlich einen beobachtenden Ausdruck im
betroffenen Gleich-ID-Pfad; `-DAUDIT_CLOCK_DETAIL` zeichnet seine Zeitverankerung
auf. Die16beobachteten Stile/Fahrten behalten exakt dieselben E-Zeilen wie die
unbeobachtete Referenz. Die Auswertung zählt keine regulären Periodenenden als Fehler.

`-DAUDIT_MOTIF_DETAIL` ergänzt M-Zeilen; die beiden gespeicherten konkreten
Beispiele stehen in `BARRY_MOTIFS.json`/`WILLIAMS_MOTIFS.json`.

## CUSTOM, Kandidaten und echter Prozessor

`custom-run.py` baut gegen `pre15`/`current` und rendert je180Fälle.
Vier Favoriten stammen jeweils aus16tatsächlich gespielten Takten; es werden
vorgegebene Zielregionenfolgen übergeben. Das ist keine neue Voronoi-Simulation.
Das separate echte Plugin benutzt seine vorhandene Feldgeometrie.

`catalog.cpp` gegen aktuelle Header bauen und stdout nach
`results/XYZ_CANDIDATES.csv` schreiben: tatsächlicher Kandidatenalgorithmus,
11³Punkte je Stil. Kein neuer Auswahlalgorithmus.

```bash
DISPLAY=:97 XDG_CACHE_HOME=/tmp/response-cache python3 scripts/headless_realtime.py node docs/development/4.0/response-audit/processor.mjs PROCESSOR_TESTS_BINARY docs/development/4.0/response-audit/results/PROCESSOR.json
```

Der zusätzliche Aufruf mit letztem Argument `alternative` schreibt die gesonderte
ALTERNATIVE-Beobachtung. Der existierende Testhost spielt zwei echte Instanzen
beschleunigt; Credentials/Deskriptoren bleiben temporär und sind nicht archiviert.
Geordneter Stop prüft seine tatsächlichen MIDI-Notenbilanzen.

`cc.py` führt18CC-Läufe je Referenz3.0/06B/aktuell durch. Das letzte zusätzliche
Probe-Argument1 aktiviert CC. Historische Unterschiede der Notenereignisse
werden gemessen und nicht durch einen Gleichheitstest unterschlagen.

## Auswertung und Hördateien

```bash
python3 docs/development/4.0/response-audit/analyse.py
MPLCONFIGDIR=/tmp/response-mpl python3 docs/development/4.0/response-audit/present.py
```

Ergebnisse: ursprüngliche Summaries, ZIPs mit vollständigen Traces,
`REACTION_PAIRS.json`, `COMPARISON_TABLES.json`, `ABLATIONS.json`,
`HISTORICAL_REGRESSION.json`, `CUSTOM_ANALYSIS.json`, `CONSTANT_INTENSITY.json`,
`CATALOG_COVERAGE.json`, `BARRY_WILLIAMS.json`, Rollenstatistik und zusätzliche
Prozessor-/CC-/Clocknachweise. `MANIFEST.json` dokumentiert Sourcehashes,
Kohorten, Werkzeugstand und Integrität. Diagramme und neun MIDI-Paare sind
technische Vergleiche, keine akustische Freigabe oder neue Testversion.
