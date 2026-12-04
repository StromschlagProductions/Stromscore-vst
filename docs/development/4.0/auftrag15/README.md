# Reproduktion Auftrag 15

Hauptbericht: [IMPLEMENTATION_15.md](../IMPLEMENTATION_15.md).
Grundlage `c59ccbd`, vollständiger unveränderter Auftrag in `REQUEST.md`.

## Offline-Produktionsvergleich

Vom Repository-Root aus, Python 3, C++17 und matplotlib:

```bash
python3 Tests/ExecutionFixtures.py /tmp/transition15-headers
c++ -std=c++17 -O2 -I/tmp/transition15-headers docs/development/4.0/auftrag15/probe.cpp -o /tmp/transition15-probe
mkdir -p /tmp/transition15-raw
python3 docs/development/4.0/auftrag14/render.py /tmp/transition15-probe /tmp/transition15-raw
for grid in 0 1 2 3; do
  /tmp/transition15-probe 18 "$grid" "/tmp/transition15-raw/c18-g$grid" 480
done
python3 docs/development/4.0/auftrag15/analyse.py /tmp/transition15-raw docs/development/4.0/auftrag15/validation
MPLCONFIGDIR=/tmp/stromscore-mpl python3 docs/development/4.0/auftrag15/compare.py
```

`ExecutionFixtures.py` kopiert Header und ergänzt nur Friend-Sichtbarkeit; keine
Änderung der produktiven Algorithmik. `probe.cpp` liest den tatsächlichen Generator-
und Notenbesitzzustand. Dateischreiben geschieht im Offline-Helfer außerhalb von
`process()`. Ereignispufferüberlauf/Dateifehler führen zum Abbruch. Material wird
aus tatsächlich gespielter Musik erfasst, kein erzwungener Katalogindex.

Die unveränderten ursprünglichen 75 BEFORE-Traces liegen bereits im gesicherten
Auftrag-14-Archiv `auftrag14/validation/RAW_TRACES.zip`. Die vier zusätzlichen
BEFORE-Fälle liegen in `validation/before/ADDITIONAL_RAW.zip`.
Für eine Neuberechnung dieser vier Fälle: Header aus `git show c59ccbd:Source/...`
in einen separaten temporären Ordner schreiben, dieselben Friend-Deklarationen
wie in `ExecutionFixtures.py` ergänzen, denselben `probe.cpp` dagegen kompilieren
und ausschließlich Fall 18 mit allen vier Rastern rendern. Auswertung:

```bash
python3 docs/development/4.0/auftrag15/analyse.py /tmp/before-extra docs/development/4.0/auftrag15/validation/before --reference-zip docs/development/4.0/auftrag14/validation/RAW_TRACES.zip
```

Der Baseline-ZIP-Leser vermeidet das erneute Entpacken mehrerer hundert MB.
`compare.py` prüft alle 79 Paare, vollständige Materialgleichheit, festgelegte
Übernahmetermine, physische Bilanzen und die 33 unveränderten normalen Streams.
Er schreibt neun MIDI-A/B-Paare und die zugehörigen Noten-/Controllergrafiken.

`stationary.cpp` rendert unabhängig davon jeden Stil 128 Takte bei
XYZ=.4/.78/.65, Seed0, Hauptmelodie AUS, CC EIN. Aufruf mit Stilindex 0–7,
kompiliert gegen BEFORE-/AFTER-Header; stdout vollständig byteweise vergleichen.
Beide Seiten und SHA-256 sind in `STATIONARY128_RAW.zip`/`STATIONARY128.json` gesichert.

## Gezielte Tests

CMake-Targets `MaterialHandoverTests CustomIdentityTests BassTransitionTests
ProcessorTests`; die endgültigen CTest-Auswahlen und Ergebnisse stehen vollständig
in `validation/local/targeted-final.log`, `processor-final.log` und XML.
GUI unter Linux über das bestehende `scripts/headless_realtime.py` auf einem
X-Display starten. Das Skript initialisiert benötigte Standard-X11-Atoms.
Die Screenshots unter `validation/gui/` stammen aus beiden vorhandenen Themes.

Windows: vorhandener Workflow `build.yml`, Branch `develop/stromscore-4.0`,
`publish=false`, `test_scope=dev_targeted`. Genau 33 gezielte CTests, neun echte
LIVE-Gruppen, pluginval Strictness 8, Paketprüfung. Kein Release/Tag und keine
zusätzliche vollständige Linux-/Sanitizer-Abnahme.

`validation/FILES.json` enthält Hashes der lokal archivierten Nachweise. Später
hinzukommende Windows-Ergebnisse werden im eigenen Windows-Ergebnis dokumentiert.
MIDI-/Notendaten sind technische Nachweise, keine akustische Qualitätsfreigabe.
