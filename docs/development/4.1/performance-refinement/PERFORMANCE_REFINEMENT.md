# Performance Refinement4.1 – Ergebnis

Basis: Runtime a2358685, Performanceaudit e18b409c, Morphingaudit2cc6bc4a, Goldreferenz600748d. Der bisher installierbare4.1-Stand bleibt als Rückfallreferenz gesichert. Kein Eingriff in das offizielle Release4.0 oder die pausierte5.0-Entwicklung.

## Übernommener Umfang

Ausschließlich **A2**, Runtimecommit0f95979a: eine bestehende `PlanningQueryScope` kapselt genau einen `prepareLayers()`-Aufruf. Wiederholte Passing-Harmony-Fragen derselben unveränderten Zeitleiste und desselben Settingsobjekts verwenden den vorhandenen Stack-Scratch. Am Ende des Aufrufs – auch bei früher Rückgabe – wird die vorherige Scratchreferenz wiederhergestellt. Kein persistenter oder blockübergreifender Cache.

Wurzeln, Akkordtypen, Slash-Bässe, Dauern, Coloration, Locks, Passing-/Follow-/Entwicklungsoptionen und die unveränderlichen Quellen-/Policy-Verträge bleiben innerhalb dieser Phase konstant. Die dortige Claim- und Gruppenverwaltung gehört nicht zu den Eingaben des Passing-Prädikats. Abweichende Settingsreferenzen und Generator-Kopien behalten die bestehende Besitzerprüfung und den uncached-Fallback. `A2_VALIDITY.md` dokumentiert die Abhängigkeiten.

Keine musikalische Prüfung entfällt; Kandidaten-, Zufalls- und Ereignisreihenfolge bleiben gleich. Keine Änderung an Harmonik, XY-Auswahl, Morphing, UNRUHE, Motiven, Transport oder CC-Gestaltung. Der Source-Diff enthält nur diese lokale Scope und einen aktualisierten Scratch-Kommentar. Keine neuen Heap-Allokationen, Dateioperationen, Locks oder Wartezeiten im Audiopfad.

## Verworfene Kandidaten

* **A1:** Kurzschluss bereits ungültiger Gruppen ist semantisch neutral; alle1869 Vergleiche bestanden. Isoliert sind die realen Einsparungen aber zu begrenzt/uneinheitlich. Teilweise wurden Kontrollfälle teurer. Deshalb vollständig aus der endgültigen Runtime entfernt, obwohl die Kombination A1+A2 günstiger war. Patch, vollständige Abnahme und alle Messungen bleiben erhalten (`A1_REJECTED.md`).
* **A3, statische Indizes:** `layerFigureGroup()` ist bereits ein direkter Feldzugriff mit kontextabhängiger Wahl. Source-/Gruppenindizes bräuchten exakte dynamische/CUSTOM-Fallbacks und unveränderte Reihenfolgen. Die seltenen App-Endpunktsuchen erklären keine mehrstelligen Millisekunden-Spitzen. Kein isolierter Produktionsgewinn nachgewiesen; keine zusätzlichen Indizes eingebaut (`A3_STATIC_INDEX_REVIEW.md`).
* **A3, Motivnoten-Scratch:** privater Acht-Einträge-Versuch innerhalb der vorhandenen Abfragescope,120 wechselnde uninstrumentierte Pilotläufe. Gemischte Ergebnisse einschließlich Mehrkosten bei Neutral/Barry; kein ausreichend allgemeiner Nutzen. Keine Übernahme und kein persistenter Ersatzcache (`A3_NOTE_MEMO_REJECTED.md`). Begrenzte Hashkontrollen sind ausdrücklich keine vollständige1869-Fälle-Freigabe dieses verworfenen Kandidaten.

## Messverfahren

Alte und neue Source wurden eingefroren und mit identischen Releaseoptionen in getrennte tatsächliche Plugin-Prozessor-Werkzeuge übersetzt. Link-Maps schließen die versehentliche Verwendung alter Produktobjekte aus. Die Messläufe enthalten keine Funktionszähler, keine internen Snapshot-Abfragen und keine Datei-/CSV-Ausgabe innerhalb der gemessenen Callbacks. MIDI-/CC-Hashes werden nach dem Callback gebildet.

Drei abwechselnde Wiederholungen je Konfiguration; alle elf Profile und CUSTOM, statisch und schnelle Feldfahrt,64/128 Samples bei48kHz, zusätzliche44,1kHz-Fälle, minimale/extreme UNRUHE,128-Takt-Langläufe, vier Prozessorinstanzen im gemeinsamen seriellen Callback, Transport- und Profilwechsel. Die Viertelgrenzen sind wie im vorhandenen Werkzeug reproduzierbar ausgerichtet; das berichtete Blockbudget ist das nominelle Pufferbudget. Ein erster einzelner Callback wird getrennt als Startlast gemessen. Keine parallel laufenden lokalen Builds/Korrektheitstests; Idle-Nachweise liegen bei.

`main`:567 Läufe für Ausgangsversion/A1/A1+A2. `a3-pilot`:120 Läufe. `final-a2`:378 Läufe für die endgültige reine A2-Fassung gegen a2358685. Zusätzliche fokussierte Kontrollen binden beide Varianten an dieselbe verfügbare CPU und wiederholen Startlasten häufiger. Alle Messserien bleiben getrennt. Dies sind Linux-Gastmessungen; die native Windows-Funktionsprüfung und pluginval ersetzen keine Studio-One-/Laptop-Performancemessung.

## Endgültige Fassung – alle Stile

CPU-µs/Callback, Median der drei gemessenen Lauf-Mittelwerte. Schnelle identische XY-Fahrt,64 Samples/48kHz, UNRUHE0. Kleine Abweichungen werden nicht als garantierte Verbesserung ausgelegt.

| Stil | aktuelle4.1 | nur A2 | Änderung |
|---|---:|---:|---:|
| Neutral | 14.061 | 13.939 | -0.9 % |
| John Barry | 16.937 | 16.448 | -2.9 % |
| Bernard Herrmann | 41.814 | 37.267 | -10.9 % |
| John Williams | 19.871 | 18.550 | -6.6 % |
| Ennio Morricone | 16.673 | 16.777 | +0.6 % |
| Dark Synth | 11.076 | 10.818 | -2.3 % |
| Jerry Goldsmith | 42.056 | 38.824 | -7.7 % |
| 80s Pop/Rock | 9.008 | 8.842 | -1.8 % |
| Howard Shore | 33.900 | 34.267 | +1.1 % |
| X-MAS | 28.638 | 27.518 | -3.9 % |
| CUSTOM | 5.746 | 5.952 | +3.6 % |
| Cinematic Americana | 36.756 | 33.534 | -8.8 % |

Die belasteten schnellen Verläufe profitieren, besonders Herrmann. Keine Behauptung einer pauschalen Beschleunigung jedes Profils oder jedes einzelnen Blocks. Die kleinen Mehrkosten einzelner Kontrollen und die Startlasten sind in den vollständigen Tabellen sichtbar.

### Perzentile und Spitzen ausgewählter Verläufe

Mittelwert/Median/p95/p99/p99,9/max sind jeweils der Median der drei Laufstatistiken, **keine gepoolten Perzentile aller Wiederholungen**. „Schlimmster“ enthält dagegen das absolute Maximum aller drei Läufe. Überschreitungen sind die Summe tatsächlicher nomineller Budgetüberschreitungen. CPU- und Wandzeit werden getrennt erfasst. Vollständige63×2-Tabelle: `evidence/FINAL_TIMING_TABLE.csv`; jeder einzelne Lauf einschließlich seiner64 höchsten Peaks, Kontext, User-/Systemzeit, Kontextwechsel und Seitenfehler: `measurements/final-a2/`.

| Fall / Variante | Mittel | Median | p95 | p99 | p99,9 | max | Schlimmster CPU | CPU über Budget | Schlimmste Wandzeit | Wandzeit über Budget |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| s2-64-p5 / baseline | 41.81 | 36.03 | 94.02 | 152.00 | 453.98 | 2280.64 | 2489.90 | 38 | 3251.67 | 41 |
| s2-64-p5 / a2-only | 37.27 | 31.35 | 92.44 | 122.35 | 390.65 | 2362.54 | 28062.00 | 7 | 31288.23 | 7 |
| s3-64-p5 / baseline | 19.87 | 10.54 | 56.16 | 105.82 | 432.23 | 3617.78 | 5927.11 | 21 | 5927.79 | 21 |
| s3-64-p5 / a2-only | 18.55 | 10.49 | 51.43 | 77.01 | 279.94 | 1861.02 | 2811.64 | 8 | 2812.69 | 8 |
| s6-64-p5 / baseline | 42.06 | 40.62 | 75.89 | 141.87 | 352.75 | 2313.12 | 19041.29 | 16 | 19043.88 | 21 |
| s6-64-p5 / a2-only | 38.82 | 37.77 | 64.99 | 133.74 | 336.02 | 2227.57 | 2267.76 | 21 | 3313.30 | 23 |
| s2-64-extreme / baseline | 29.34 | 26.01 | 46.71 | 94.32 | 212.26 | 2973.53 | 3796.12 | 21 | 4074.64 | 24 |
| s2-64-extreme / a2-only | 27.53 | 24.05 | 45.05 | 100.49 | 234.26 | 2076.45 | 14837.29 | 7 | 14839.25 | 8 |
| s6-64-extreme / baseline | 39.11 | 33.78 | 70.58 | 140.47 | 323.33 | 3126.64 | 5412.80 | 30 | 5789.14 | 33 |
| s6-64-extreme / a2-only | 35.25 | 30.26 | 57.18 | 119.41 | 277.42 | 1277.13 | 2148.82 | 1 | 2149.68 | 1 |
| s2-128-fast / baseline | 31.32 | 26.30 | 53.70 | 105.39 | 292.71 | 4675.34 | 6796.18 | 6 | 14335.94 | 6 |
| s2-128-fast / a2-only | 26.28 | 23.66 | 40.83 | 88.78 | 159.33 | 1215.28 | 3508.67 | 2 | 4457.88 | 3 |
| four-instances / baseline | 152.10 | 116.12 | 391.37 | 545.11 | 1652.98 | 3822.09 | 6799.54 | 112 | 6818.24 | 117 |
| four-instances / a2-only | 142.73 | 107.92 | 397.03 | 532.24 | 1779.08 | 4552.55 | 7146.07 | 132 | 7148.82 | 137 |

## Startlast und verbleibende Grenzen

Die erstmalige vollständige Motiv-/Kontextplanung bleibt vorhanden. Sie wird nicht durch kleinere musikalische Prüfungen oder verzögerten Einstieg ersetzt. A2 ist keine zuverlässige Beseitigung der bekannten Startlasten oder sämtlicher seltener Linux-Ausreißer. Ein einzelner großer Wandzeitwert bei kleiner CPU-Zeit belegt vor allem Verdrängung; große Userzeitwerte ohne Kontextwechsel bleiben ohne natives Sampling ungeklärt. Seitliche CPU-Bindung und wiederholte Starts dienen der Abgrenzung, nicht einer pauschalen Entwarnung.

### confirm-pinned

| Fall | aktuelle4.1 Mittel / absoluter Max | A2 Mittel / absoluter Max |
|---|---:|---:|
| s0-z0.0 | 13.916 / 3079.79 | 13.654 / 2475.48 |
| s2-z0.0 | 40.038 / 3612.90 | 38.332 / 3273.84 |
| s2-z1.0 | 30.359 / 2901.99 | 27.176 / 3116.49 |
| s3-z0.0 | 19.047 / 3063.32 | 18.385 / 3656.35 |
| s6-z0.0 | 41.198 / 7685.59 | 37.911 / 12948.96 |
| s6-z1.0 | 38.271 / 6665.61 | 36.082 / 6162.60 |
| s8-z0.0 | 32.443 / 4014.53 | 32.349 / 12019.40 |
| s10-z0.0 | 5.320 / 3930.47 | 5.269 / 599.37 |

Die Tabelle zeigt Wiederholungsmediane und den absoluten Maximalwert, nicht garantierte Echtzeitgrenzen. Die Startreihe enthält20 neue Prozessorstarts je Variante und Profil; sie trägt keine belastbare seltene p99,9-Aussage.

### confirm-start

| Fall | aktuelle4.1 Mittel / absoluter Max | A2 Mittel / absoluter Max |
|---|---:|---:|
| s2-startup | 1031.592 / 3047.97 | 974.471 / 3184.96 |
| s3-startup | 1098.917 / 1546.12 | 1094.525 / 1359.67 |
| s8-startup | 1837.182 / 2301.64 | 1944.137 / 2276.10 |

Die Tabelle zeigt Wiederholungsmediane und den absoluten Maximalwert, nicht garantierte Echtzeitgrenzen. Die Startreihe enthält20 neue Prozessorstarts je Variante und Profil; sie trägt keine belastbare seltene p99,9-Aussage.

### Einordnung der verbleibenden Ausreißer

Auch mit fester CPU-Zuordnung bleiben seltene hohe Werte: Goldsmith einmal12948,964 µs CPU auf Sample972672/q33,7733, ohne Seitenfehler oder Kontextwechsel; Shore einmal12019,397 µs CPU/14193,830 µs Wandzeit auf Sample1053888/q36,5933 mit27 unfreiwilligen Kontextwechseln. Diese Werte werden nicht verschwiegen und nicht allein aufgrund der Wandzeit als „extern“ erklärt.

Die identischen vollständigen Abläufe wurden bereits je fünfmal mit beiden Varianten wiederholt. Am betreffenden Goldsmith-Sample bleiben die vier anderen A2-Läufe unter den Top64-Grenzen161–342 µs, sämtliche Baseline-Läufe unter226–1207 µs. Beim Shore-Sample bleiben die anderen neun Läufe unter173–266 µs. Alle geordneten MIDI-/CC-Hashes sind jeweils identisch. Die großen Werte sind somit keine zuverlässig wiederkehrende Arbeitsspitze an derselben musikalischen Stelle. Ihre genaue Instruktions-/Virtualisierungsursache ist weiterhin ungeklärt; keine Deadlinegarantie daraus ableiten. Einzelbelege: `PINNED_SPIKE_REPLAYS.json`.

Die Shore-Startreihe ist mittig etwas teurer: Median der Einzelstarts1837,182 →1944,137 µs; im direkt gepaarten Vergleich beträgt der Medianunterschied dagegen+29,770 µs und der mittlere Unterschied+49,222 µs.13/20 Starts sind teurer, bei Paarunterschieden von−522,506 bis+517,469 µs. Kein behaupteter Startgewinn und keine allgemeine Überlegenheit über jeden Kontext. Das absolute Maximum dieser20 Shore-Starts steigt nicht (2301,6 →2276,1 µs). Laufende Shore-/CUSTOM-Kontrollen zeigen auf derselben CPU keinen nachhaltigen Mehrbedarf.

## Musikalische und technische Neutralität

Für A1 und A1+A2 je1869 geordnete Ereignis-/Zustandsvergleiche vollständig bestanden. Die endgültige reine A2-Fassung wird unabhängig gegen dieselben1649 vorhandenen Prozessorverläufe plus220 Auditfälle geprüft. Verglichen werden vollständige geordnete MIDI-/CC-Ereignisse mit Samplepositionen, protokollierte musikalische Zustände/Claims, Motiv- und Sequencerentscheidungen sowie sämtliche vorhandenen Referenz-SMFs.

Wichtig zur Zählweise: Die vorhandene1649-Verlauf-Sammlung enthält **36 gespeicherte SMF-Exportreferenzen**. Diese werden tatsächlich Datei für Datei verglichen. Bei den übrigen Fällen liegt ein vollständiges Live-Ereignisprotokoll, aber keine SMF-Referenzdatei vor. Der ältere allgemeine `export_equal`-Status bedeutet dort nur „kein Exportfehler“; die neue Zusammenfassung weist die echte Zahl der Datei-Vergleiche separat aus. Kein erfundener1869-facher Exportnachweis.

Lokale Schicht-, PlanningQuery- und TransportRestart-Tests bestanden. Der tatsächliche Prozessorbestandstest mit A2 im kombinierten Kandidaten bestand einschließlich C- und C++-Heap-Wachen und bestehender Live-/Exportprüfungen (Commit80354aed). Die reine A2-Fassung entfernt danach ausschließlich A1 und stellt damit schon bestehende, unveränderte vollständige Prüfaufrufe wieder her. Die neue Scope selbst enthält ausschließlich Stack-Daten. Die native Windows-Prozessorprüfung gilt für die endgültige Fassung. Finaler Windowsnachweis wird gesondert abgelegt. N01/N02 und Goldsmith U01 werden nicht bearbeitet; ihre vorhandenen Ereignisse bleiben Bestandteil der unveränderten Referenzen.

## Getrennte musikalische Versuche

Branch `experiment/musical-painter-4.1-morphing-refinement`, Abschlussabgleich46bf315b. Alle23 Dauerkonflikte einzeln archiviert; fünf vollständige Shore-Quellen lediglich als Rollenversuch, ohne Verkürzungen oder globale Grenzenänderung.35 normale Pluginverläufe und zehn vollständige MIDI-Hördateien. Kein Paketimport und keine musikalische Qualitätsfreigabe daraus abgeleitet.

Barry-Phasenerhalt separat:219/220 Auditverläufe bytegleich, nur der dokumentierte diagonale q52-Fall ändert sich. Beide abgenommenen direkten Barry-Referenzen sowie andere Profile/CUSTOM bleiben gleich. **Keiner dieser musikalischen Versuche ist im A2-Windowsbuild enthalten.** Bericht und Hörbelege: `docs/research/musical-painter-morphing-refinement/ERGEBNISSE.md` auf dem experimentellen Branch.

## Erfolgreiche Windows-Abnahme

Der reguläre DEV-Workflow48502840785 für Runtime0f95979a ist erfolgreich:86/86 Windows-Funktionstests,9/9 tatsächliche bidirektionale LIVE-Prüfgruppen, pluginval Strictness8 mit SUCCESS, Versions-/Paketprüfung bestanden. Das heruntergeladene Installations-ZIP wurde erneut geprüft; native Sourcebaum-Metadaten und Artefaktdigests stimmen. Details, SHA256 und Download: [WINDOWS_VALIDATION.md](WINDOWS_VALIDATION.md). Vollständige Protokolle sind dauerhaft archiviert. Kein B1/B2-Code im Paket.

## Reproduktion und Sicherung

`tools/build_variant.py` erstellt eingefrorene Source-Werkzeuge; `BUILD_*.json` dokumentiert Source-/Binärhashes, Compilerargumente und ausgeschlossene alte Produktobjekte. `tools/verify_variant.py` vergleicht Referenzen ohne Notenfilter oder Toleranzerweiterung. `tools/measure.py` enthält sämtliche unveränderten Eingaben und Wiederholungsreihenfolgen. Erfolgreiche Rohreferenzen werden wiederverwendet; Kandidatenhashes und Vergleichsergebnisse sind vollständig gespeichert. Verworfene Source-Overlays und deren Daten werden nicht als Runtime aktiviert.

Das installierbare aktuelle4.1-Paket und die Goldreferenz bleiben unabhängig gesichert. Der Entwicklungsbranch enthält ausschließlich die nach Prüfung beibehaltene Performanceänderung. Kein Tag und kein offizielles Release. Nach diesem Paket keine Fortsetzung musikalischer Entwicklung ohne weiteren Auftrag.

Endgültiger Vergleich: `{"phase": "a2-only", "cases": 1869, "events_equal": 1869, "states_equal": 1869, "export_equal": 1869, "export_file_comparisons": 36, "export_files_equal": 36, "failures": []}`.
