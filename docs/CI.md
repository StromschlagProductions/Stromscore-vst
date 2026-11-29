# CI-Nutzung (GitHub Actions)

Alle Plugin-Repos sind öffentlich, die Actions-Minuten spielen keine Rolle. Deshalb laufen die Prüfungen bei jeder Änderung automatisch. Das Veröffentlichen bleibt eine bewusste Freigabe.

| Workflow | Runner | Läuft bei | Inhalt |
|---|---|---|---|
| `build.yml` Windows-VST3 bauen | Windows | Push auf `main`, Pull Request, **Run workflow** von Hand (alles außer reinen Doku-Änderungen) | Hersteller-Prüfung, Build, Regressionstests (DSP und Prozessor), pluginval Strictness 8, ZIP als Artefakt |
| `tests.yml` DSP and memory safety | Linux | Push auf `main` und Pull Request bei Änderungen an `Source/`, `Tests/`, `tools/`, `CMakeLists.txt`, `VERSION` | Noten-Engine mit AddressSanitizer/UndefinedBehaviorSanitizer; zusätzlich vollständige JUCE-Prozessortests unter Xvfb mit malloc/realloc/calloc-Überwachung |
| `screenshots.yml` Screenshots erzeugen | Windows | nur von Hand | Oberflächen-Bilder (Hell und Dunkel) aus der echten JUCE-Oberfläche nach `docs/` |

## Ablauf

1. Lokal oder im Branch entwickeln. Die Versionsnummer in `VERSION` bei jeder Änderung hochzählen.
2. Nach dem Merge in `main` baut und prüft GitHub automatisch; das Plugin liegt als Artefakt („Stromscore-VST3-Windows“) zum Herunterladen bereit.
3. Bei geänderter Oberfläche oder neuer Version: **Screenshots erzeugen** starten. Die Bilder werden mit der einkompilierten Versionsnummer neu aufgenommen und eingecheckt.
4. Zur Veröffentlichung: GitHub > Actions > „Windows-VST3 bauen“ > „Run workflow“ (Branch `main`) mit Haken **publish**. Das erstellt das Release `v<VERSION>` mit `Stromscore-v<VERSION>-Windows-VST3.zip` und setzt den Download-Link der README („latest“) auf die neue Version. Dafür muss `docs/releases/<VERSION>.md` (Release-Hinweise) vorhanden sein; fehlt sie, bricht der Lauf nach Sekunden ab.

Ohne manuellen publish-Haken oder ausdrücklich gekennzeichneten Release-Commit wird kein Release erstellt.

## Lokal bauen und prüfen

```
# nur Noten-Engine und Tests (ohne JUCE, überall)
cmake -S . -B build/dsp -DENGINE_ONLY=ON && cmake --build build/dsp && ctest --test-dir build/dsp --output-on-failure

# komplettes Plugin
cmake -S . -B build && cmake --build build --config Release && ctest --test-dir build -C Release --output-on-failure
```

Verbindliches öffentliches Versionsschema: `docs/VERSIONING.md` (ohne Build-Suffix).

## Expliziter Release-Auftrag per Commit

Neben dem manuellen Workflow kann ein ausdrücklich freigegebener Push auf `main` mit der ersten Commitzeile `release: Stromscore <VERSION> <Beschreibung>` die Veröffentlichung beauftragen. Die Nummer muss exakt zur Datei `VERSION` passen. Normale Pushes veröffentlichen weiterhin nichts. Der Release-Auftrag durchläuft dieselben Versions-, Screenshot-, Build-, Regressionstest- und pluginval-Prüfungen wie der manuelle publish-Lauf. Diese Alternative ermöglicht eine vom Auftraggeber autorisierte Veröffentlichung über den GitHub-Connector ohne zusätzliche Browseranmeldung.

## Zusätzliche Absicherung ab 1.9

Der Linux-Prozessorlauf prüft zusätzlich zu `operator new` die C-Allokatoren `malloc`, `realloc` und `calloc` für vorbereitete MIDI-Durchleitung, Vorhör- und Controller-Blöcke. Die MIDI-Ausgabepuffer werden für diese Echtzeitprüfung vorab reserviert; Hosts bleiben für die Kapazität ihres eigenen MIDI-Puffers verantwortlich.

Vor dem Release prüft `scripts/validate_release.py` die direkt installierbare ZIP-Struktur, unsichere/doppelte Pfade (ohne Beachtung der Groß-/Kleinschreibung), verschachtelte ZIPs, CRC, Windows-AMD64-Binärformat und VST3-Version. Die SHA-256-Datei wird gemeinsam mit Bildern und Dokumentation als Release-Anhang bereitgestellt. Ein fehlgeschlagener Prüfschritt veröffentlicht nichts; ältere Releases bleiben bestehen.

## Abschlussabsicherung 3.0

Die gewachsene Linux-Suite erhält bis zu 60 Minuten pro Job. Der Windows-Release-Lauf prüft vor dem Upload zusätzlich die erfolgreiche Linux-Abnahme exakt desselben main-Commits. Bei einer manuellen Veröffentlichung ohne passenden Linux-Lauf zunächst `DSP and memory safety` auf demselben main-Stand starten. Ein fehlgeschlagener oder abgebrochener Linux-Lauf blockiert das Release. Der frühere 2.2-DEV-Workflow ist mit dem Entwicklungsabschluss stillgelegt.
