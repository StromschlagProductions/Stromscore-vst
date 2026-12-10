# STROMSCORE 4.1 – Performance Deep Audit

## Ergebnis und geschützter Stand

Die verbliebene Arbeit konzentriert sich auf vollständige Schichtprüfungen während fortlaufender Parameteränderungen sowie auf wiederholte Motiv-/Einsatzabfragen. Seltene hohe Linux-Spitzen sind erneut vorhanden. Ein Teil enthält nachweisbare Scheduling-Unterbrechungen oder erhöhte Kernelzeit; andere Spitzen besitzen überwiegend belastete Thread-Userzeit. Eine vollständige Erklärung sämtlicher Ausreißer liegt weiterhin nicht vor. Sie werden ausdrücklich **nicht pauschal der virtuellen Umgebung zugeschrieben**.

Es wurde keine Optimierung in die Produkt-Runtime übernommen. Runtime **a2358685**, Produktbranch **e23ce2fb**, Goldreferenz **600748d**, Windows-Paket und Versionsangaben bleiben unverändert. Auch N01/N02 und der ausgeschlossene Goldsmith-Effekt U01 wurden nicht verändert. Private Konsolenprogramme sind Mess-/Diagnosewerkzeuge, keine neuen Plugin-Builds.

## 1. Nachweise, Methode und Grenzen

- Wiederverwendet: die 408 gepaarten Messläufe aus `docs/development/4.1/musical-painter/validation/performance/`, deren 32 Ausreißerwiederholungen, Phase-1-/Phase-2-Berichte und Diagnosewerkzeuge unter `docs/development/4.0/realtime-*`.
- Neu: **82 uninstrumentierte Läufe, 3.298.692 Audiocallbacks**. Elf Stile plus CUSTOM, 64/128 Samples durchgängig; 256/512/1024 Samples gezielt für Herrmann, Williams und POP/ROCK; 48 kHz sowie gezielte 44,1-kHz-Wiederholungen; je 256 Takte statische Langzeitläufe für Herrmann, Williams, POP/ROCK und CUSTOM; vier seriell im selben Block verarbeitete Instanzen als Summenlastprüfung; ein kombinierter Transport-/Stilwechselverlauf.
- Weitere **24 Wiederholungen mit dem unveränderten bisherigen RealtimeRegressionProbe**. Sie behalten insbesondere dessen ursprüngliche Callback-Grenzen bei 44,1 kHz bei. Dies verhindert, dass eine Änderung des Diagnose-Steuerverlaufs mit einem Runtime-Unterschied verwechselt wird.
- Separat: **28 instrumentierte Vergleichsläufe** mit Funktionszählern und verschachtelten Thread-CPU-Timern. Alle 28 MIDI-/CC-Digests entsprechen dem jeweiligen uninstrumentierten Kontrolllauf. Zusätzlich prüft der Morphing-Bericht vollständige geordnete Ereignisdateien. Ein Digest allein ersetzt keinen zukünftigen vollständigen Bytevergleich.
- Rechenintensive Arbeiten und Compiler waren während der beiden eigentlichen Timingserien beendet. Die Läufe erfolgten seriell. Funktionsprofiling und Morphing-Renderings erfolgten danach. Ihre Diagnosezeiten sind **keine Audiodeadline-Messungen**.
- Tatsächlich aufgerufen wird `StromscoreProcessor::processBlock()` der eingefrorenen Release-Implementierung, einschließlich Settings, Generator, Notenverwaltung und CC. Es handelt sich nicht nur um einen isolierten Core-Benchmark. GUI-Fenster, externe Instrumente und ein echter Studio-One-Audiotreiber sind in dieser neuen Serie nicht enthalten.
- 100 BPM, 4/4, D, Seed 23, Aufbau/Fahrt/Szenenlänge aus, Motive/Hauptmelodie und CC an. Statisch X=.17/Y=.335; schnelle Fahrt X=.5+.49·sin(.73q), Y=.5+.49·sin(.51q). Weitere Einstellungen stehen vollständig in `measurements/CASES.json`. CUSTOM nutzt die unveränderte gespeicherte Palette CUSTOM-Mix8.
- Der neue Messläufer teilt an Viertelgrenzen und Abschnittsenden. Bei 48 kHz und 64/128 Samples ist dies mit dem ursprünglichen Raster vereinbar; bei 44,1 kHz entstehen zusätzliche Teilblöcke und Parameterstützpunkte. Die 24 Original-Wiederholungen sind deshalb die direkte Kontrolle alter 44,1-kHz-Ausreißer. Unterschiedliche Steuerverläufe dürfen nicht als MIDI-Regression bewertet werden.
- `getrusage(RUSAGE_THREAD)` liegt außerhalb des gemessenen `processBlock`-Intervalls. Seine User-/Systemzeit umfasst zusätzlich die unmittelbar angrenzenden Uhrenabfragen; sehr kleine Blockwerte besitzen entsprechende Abgrenzungs-/Auflösungsgrenzen. Die Ressourcenwerte erklären Kategorien, nicht einzelne C++-Instruktionen.
- Vier Instanzen werden konservativ seriell aufs gleiche Blockbudget bezogen. Das ist keine Messung der tatsächlichen parallelen DAW-Lastverteilung und kein Laptop-Leistungsversprechen.

Reproduktion: `tools/build_laboratory.py timing`, `tools/run_measurements.py`, `tools/repeat_original_probe.py`; danach getrennt `tools/build_laboratory.py diagnostic`, `tools/run_diagnostics.py`. Vollständige Compiler-/Linkrezepte, Quell- und Binärhashes liegen in `evidence/BUILD_*.json`. Die private Instrumentierung steht ausschließlich in `tools/DIAGNOSTIC_ONLY.patch`; kein entsprechender Patch liegt unter Produkt-Source.

## 2. Uninstrumentierte Laufzeitwerte

Die frühere identische 4.1-Runtime erreichte in 204 Läufen bis **16.412,706 µs Thread-CPU**, 220 CPU- und 228 Wandzeit-Budgetüberschreitungen. Die Medianwerte der damaligen Fallstatistiken waren 7,593 µs Mittelwert und 148,425 µs p99.9. Das sind Mediane über unterschiedliche Fälle, keine gepoolten Perzentile.

Die neue Serie enthält **241 CPU- und 258 Wandzeitüberschreitungen**. Diese Summe umfasst unterschiedliche Laufdauern, Puffer und Vierinstanzlasten; sie ist weder eine Fehlerrate für einen einzelnen Modus noch direkt mit 220/228 vergleichbar. Alle neuen Fallstatistiken einschließlich Median/p95/p99/p99.9/Maximum stehen in `evidence/TIMING_TABLE.csv` und den jeweiligen `timing.json`.

### 2.1 Elf Stile und CUSTOM: 64 Samples / 48 kHz / UNRUHE 0

Budget: **1.333,333 µs**. Statisch und schnelle Fahrt jeweils 16 Takte. Keine Optimierung zwischen den Spalten.

| Stil | statisch Ø µs | Fahrt Ø µs | Fahrt p99 µs | Fahrt p99.9 µs | Fahrt Maximum µs | Fahrt CPU > Budget |
|---|---:|---:|---:|---:|---:|---:|
| Neutral | 3.886 | 12.919 | 74.751 | 159.297 | 479.432 | 0 |
| Barry | 7.989 | 16.199 | 58.807 | 113.219 | 1766.722 | 1 |
| Herrmann | 4.959 | 40.290 | 130.985 | 391.872 | 14490.818 | 3 |
| Williams | 4.763 | 20.150 | 109.643 | 377.641 | 15563.457 | 3 |
| Morricone | 4.390 | 16.474 | 71.977 | 202.221 | 987.266 | 0 |
| Dark Synth | 3.601 | 10.870 | 41.232 | 120.218 | 509.526 | 0 |
| Goldsmith | 3.914 | 42.116 | 158.816 | 388.027 | 4253.987 | 5 |
| POP/ROCK | 5.063 | 9.761 | 98.316 | 225.145 | 2066.228 | 1 |
| Shore | 7.700 | 33.750 | 138.215 | 285.744 | 1603.861 | 1 |
| X-MAS | 8.498 | 29.172 | 127.760 | 329.819 | 1721.536 | 3 |
| CUSTOM | 6.172 | 6.373 | 40.630 | 192.265 | 4397.118 | 5 |
| Americana | 8.506 | 36.329 | 149.692 | 362.748 | 3457.262 | 11 |

Die erhöhte Arbeit während schneller Eingaben betrifft auch Goldsmith, Shore, X-MAS und Americana. Eine ausschließliche Herrmann-Optimierung würde wichtige Kontrollgruppen übersehen. Gleichzeitig liegen die üblichen Blockzeiten weit unter dem Budget; allein eine Verbesserung des Durchschnitts wäre kein ausreichender Abschlussnachweis.

### 2.2 Konkrete hohe Blöcke und Ressourcen

| Fall | Viertelposition | CPU µs | Wand µs | User/System µs | invol. Wechsel | Seitenfehler |
|---|---:|---:|---:|---:|---:|---:|
| all-s3-b64-p5 | 21.240000 | 15563.457 | 19445.120 | 15540/29 | 31 | 0/0 |
| all-s2-b64-p5 | 14.044444 | 14490.818 | 17689.255 | 14250/242 | 28 | 0/0 |
| repeat-s2-48000-z1-r2 | 13.244444 | 8108.979 | 8109.806 | 8096/15 | 0 | 0/0 |
| long-s2 | 767.248889 | 4102.170 | 5224.519 | 207/3896 | 2 | 0/0 |
| all-s10-b64-p5 | 2.091111 | 4397.118 | 4397.906 | 4103/296 | 0 | 0/0 |
| instances4-s3 | 0.000000 | 4963.399 | 4965.233 | 3825/1586 | 0 | 19/0 |

Befund:

1. Williams bei q=21,24 enthält 31 unfreiwillige Kontextwechsel und etwa 3,88 ms zusätzliche Wandzeit. Herrmann bei q=14,0444 enthält 28 Wechsel. Ein äußerer Scheduling-Anteil ist hier messbar.
2. Herrmann bei q=13,2444 erreicht dagegen 8,109 ms Thread-CPU bei null beobachteten Kontextwechseln und null Seitenfehlern. Dies ist **kein Beleg für bloßes Warten auf die CPU**. Die hoch belastete Userzeit bleibt erklärungsbedürftig.
3. Im statischen Herrmann-Langlauf liegt bei q=767,2489 fast die gesamte 4,102-ms-Spitze in der Systemzeit (3,896 ms). Sie ist anders zu bewerten als eine reine musikalische Suchspitze. Daraus folgt noch keine konkrete blockierende Pluginoperation; entsprechende neue Datei-/Lockoperationen wurden nicht eingeführt.
4. Beim Start mehrerer Instanzen treten kleinere Seitenfehler und erstmals benötigte Speicher-/Codepfade auf. Im gezeigten Vierinstanz-Williams-Start wurden 19 Minor Faults gemessen. Keine Major Faults in diesen Spitzen.
5. Die Cgroup wurde während der neuen Timingserie **nicht zusätzlich gedrosselt** (`nr_throttled` 54.518 vor/nach unverändert). Ihr Limit beträgt zwei CPU-Zeitäquivalente. Dies schließt andere VM-/Kernel-/Frequenzeinflüsse nicht aus.

Die Peaks speichern `harmony` als veröffentlichten **Katalogindex**, nicht als stabile Wendungs-ID. Stabile IDs und tatsächlich klingende Claims werden separat im instrumentierten Replay protokolliert. Der musikalische Kontext darf nicht aus einer Indexzahl wie 26 als angebliche H26 abgeleitet werden.

### 2.3 Leerkontrolle der Zeitmessung und Umgebung

Zwei zusätzliche, seriell ausgeführte Kontrollen enthalten jeweils **eine Million leere Intervalle**, ohne überhaupt ein Plugin zu instanziieren. Identische Thread-CPU-/Wanduhren und Ressourcenklammern, reservierter Ergebnisspeicher, keine musikalische Berechnung. Compiler und andere Rechenjobs waren beendet.

| Kontrolle | CPU-Median µs | CPU-p99.9 µs | CPU-Maximum µs | Wand-Maximum µs | CPU/Wand über 64-Sample-Budget |
|---|---:|---:|---:|---:|---:|
| 1 | 0,120 | 0,371 | 422,537 | 423,510 | 0 / 0 |
| 2 | 0,120 | 0,480 | 1.172,841 | 2.956,792 | 0 / 1 |

Der größte CPU-Kontrollpeak enthält etwa 327 µs User- und 847 µs Systemzeit. Ein anderer leerer Kontrollpeak enthält sogar rund 930 µs Userzeit bei null protokollierten Kontextwechseln. Damit ist belegt, dass relevante numerische Ausschläge dieser Uhren-/Umgebungskombination **auch ohne musikalische Arbeit und ohne Plugin** auftreten können. Es wäre fachlich falsch, jeden hohen Thread-CPU-Wert automatisch einer Kompositionsfunktion zuzuschreiben.

Die Leerkontrolle erreicht aber nicht die 8–15-ms-Produktspitzen. Sie erklärt diese nicht vollständig und erlaubt keine nachträgliche pauschale Entlastung des Plugins. **Keine Subtraktion eines Kontrollmaximums von einem anderen Produktpeak.** Die üblichen Messkosten sind sehr klein; die seltenen Ausreißer müssen weiterhin anhand passender nativer Samples und wiederholbarer konkreter Programmkontexte bewertet werden. Rohdaten: `evidence/EMPTY_CLOCK_CONTROL_1.json`, `_2.json`; eigener rein diagnostischer Quelltext `tools/EmptyClockControl.cpp`.

### 2.4 Exakte Wiederholungen des bisherigen Messwerkzeugs

| Fall | Wiederholungen | CPU-Maxima µs | Position des jeweiligen Maximums |
|---|---:|---|---|
| Herrmann / 64 / 48000 | 8 | 2103.2, 1456.1, 9182.4, 2228.7, 1955.5, 2405.1, 1921.4, 2963.7 | 26.5467, 32.5000, 32.9022, 62.5489, 45.4089, 63.5978, 4.8689, 59.2822 |
| Williams / 64 / 48000 | 8 | 2117.5, 2102.5, 3602.1, 1796.2, 2245.8, 1332.3, 6922.3, 8845.5 | 63.8133, 8.0000, 62.4644, 10.8444, 9.6578, 0.0000, 43.8800, 15.1200 |
| POP/ROCK / 64 / 44100 | 4 | 557.2, 1872.6, 658.8, 1805.5 | 4.4989, 8.9615, 1.9979, 28.0212 |
| Shore / 128 / 44100 | 4 | 1974.9, 1877.6, 2170.2, 1963.6 | 0.0000, 0.0000, 0.0000, 0.0000 |

In jeder dieser vier Gruppen bleibt der MIDI-/CC-Digest identisch. Bei den Fahrten wandert die maximale Last stark zwischen musikalischen Positionen. Der frühere POP/ROCK-Ausreißer von 16,4 ms bei q≈1,115 wird hier nicht identisch reproduziert. Das erklärt ihn nicht nachträglich weg. Shore besitzt dagegen einen reproduzierbaren Startschwerpunkt bei q=0; bei 128 Samples/44,1 kHz bleibt dieser konkrete Original-Wiederholungstest innerhalb seines 2,902-ms-Budgets. Die zusätzlichen 64-Sample-Starttests überschreiten ihr kleineres Budget teilweise.

### 2.5 Langzeit und mehrere Instanzen

| Fall | Takte/Instanzen | Ø µs | p99.9 µs | Maximum µs | CPU > Budget |
|---|---|---:|---:|---:|---:|
| long-s2 | 256 / 1 | 4.838 | 104.395 | 4102.170 | 21 |
| instances4-s2 | 16 / 4 seriell | 157.681 | 2196.340 | 9447.556 | 68 |
| long-s3 | 256 / 1 | 5.415 | 85.517 | 3243.315 | 25 |
| instances4-s3 | 16 / 4 seriell | 65.425 | 623.766 | 4963.399 | 11 |
| long-s7 | 256 / 1 | 3.500 | 64.776 | 4902.272 | 9 |
| instances4-s7 | 16 / 4 seriell | 35.198 | 534.634 | 3709.267 | 7 |
| long-s10 | 256 / 1 | 4.554 | 58.897 | 2404.520 | 10 |
| instances4-s10 | 16 / 4 seriell | 22.123 | 321.928 | 1814.164 | 5 |

Die Langläufe zeigen weiterhin seltene Spitzen, aber keine im Mittel fortlaufend ansteigende Verarbeitungszeit als belegten Speicher-/Suchwachstumseffekt. Eine vollständige Leak- oder Audiotreiberprüfung ist damit nicht ersetzt. Vier Herrmann-Instanzen können bereits in der Summenlast das 64-Sample-Budget überschreiten; der unauffällige Durchschnitt ist daher kein Freibrief für beliebige Instanzzahlen.

## 3. Verursachende Pfade und wiederholte Arbeit

### 3.1 Schichtpfad – Herrmann und Goldsmith

Beleg: `diagnostics/all-s2-b64-p5/` und `all-s6-b64-p5/`, jeweils 16 Takte bei schneller Eingabe, UNRUHE 0.

| Abfrage | Herrmann | Goldsmith |
|---|---:|---:|
| `prepareAt` | 28,864 | 28,862 |
| `render` | 29,041 | 29,031 |
| `prepareLayers` | 28,864 | 28,862 |
| `layerFits` | 305,639 | 1,010,146 |
| `locate` | 9,327,692 | 11,696,461 |
| `allowsPassingHarmony` | 4,272,504 | 4,991,400 |
| `allowsPassingHarmonyUncached` | 3,458,973 | 4,742,043 |
| `nextOnset` | 86,564 | 86,568 |

Quellkette: `processBlock → processSlice → Generator::process → prepareAt → render → prepareLayers → layerFits → locate/chordFor → allowsPassingHarmony`. `prepareLayers` prüft zunächst ein angefordertes Morphing-Bündel, danach vollständige Kandidatengruppen und schließlich die Figuren der einzelnen Ausgänge. Die fortlaufende tatsächliche Eingabe erzeugt zusätzlich zu musikalischen Ereignissen Kontrollarbeit; ein konstanter harmonischer Katalogindex bedeutet dabei nicht, dass die gesamte Prüfung konstant wäre.

`layerFits` betrachtet die vollständige Figur, Registerplatzierung, Polyphonie, Notenlängen, Akkordgrenzen während eines Gates, A/T/V/F/U-Tonabsicht, konkrete harmonische Komponenten und gegebenenfalls Auflösungstöne. Das ist echte musikalische Sicherheitsarbeit. Sie darf nicht durch Prüfung nur der ersten Note oder durch eine gröbere musikalische Entscheidung ersetzt werden.

**Konkrete unnötige Auswertung im Quellcode:** In der Kandidatengruppe steht `fits &= layerFits(...)`. Dadurch werden weitere komplette Mitglieder auch dann geprüft, wenn die Gruppe bereits sicher durchgefallen ist – gegebenenfalls schon aufgrund ihrer X-/UNRUHE-Zulässigkeit. Diese Information beeinflusst keine spätere Freigabe einer bereits ungültigen Gruppe. Eine lokale Kurzschlussprüfung ist ein eng begrenzter Kandidat; ihre konkrete Einsparung ist in diesem Audit noch nicht als uninstrumentierter Vorher-/Nachher-Gewinn gemessen. Auch const-Abfragen dürfen nicht ohne Prüfung ihrer indirekten Cachewirkungen verändert werden.

Die instrumentierten Eigen-/Inklusivzeiten in `evidence/PROFILE_SUMMARY.json` stützen diese Pfadzuordnung, sind wegen Millionen zusätzlicher Uhrenabfragen keine belastbare Millisekunden-Prognose für eine Optimierung. Inklusivzeiten dürfen wegen Verschachtelung nicht aufsummiert werden.

### 3.2 Williams, Barry und allgemeine Motiv-/Einsatzplanung

| Abfrage, schnelle Fahrt | Williams | Barry | Neutral |
|---|---:|---:|---:|
| `nextOnset` | 86,535 | 86,446 | 86,544 |
| `motifOccurrence` | 497,499 | 426,097 | 499,209 |
| `planMotifNote` | 545,385 | 656,444 | 396,579 |
| `authoredMotif` | 611,744 | 528,823 | 86,926 |
| `authoredMotifUncached` | 67,075 | 178,654 | 21,966 |
| `locate` | 1,953,911 | 2,816,573 | 687,540 |

`nextOnset` muss nominale und rhythmische Termine sowie Noten-/Antwort-/Motivfenster berücksichtigen. Derselbe Cursor wird bereits innerhalb einer Dispatcheriteration wiederverwendet. Dennoch beginnen neue Audioblöcke und veränderte Einstellungen neue Abfragen. Diese fragen unter anderem Vordergrundfenster, Wiederkehr und die einzelnen geplanten Motivnoten erneut ab. Bei statischem Neutral sinkt die Zahl auf 29.116 `nextOnset`-Aufrufe; bei schneller Fahrt sind es 86.544.

Es wäre falsch, jede `motifOccurrence`-Abfrage als vollständige neue Komposition zu zählen. Der bestehende Wiederkehrcache kann sehr früh zurückkehren. Es wäre ebenso falsch, nur die hohe Aufrufzahl von `locate` zur Ursache zu erklären: Der Aufrufer vervielfacht eine überwiegend kleine Positionsberechnung. Vorrang hat das Vermeiden unnötiger vollständiger Verbraucherprüfungen.

### 3.3 Gezieltes Replay exakt derselben auffälligen Blöcke

Der zusätzliche Fokusläufer protokolliert jeden Callback separat; vollständige Zählerdateien liegen unter `focused/`, Zusammenfassungen unter `evidence/FOCUSED_BLOCKS.json`. Er verwendet denselben eingefrorenen Prozessor mit Diagnosetimern. Alle vier MIDI-/CC-Digests bleiben identisch zur uninstrumentierten Kontrolle.

| Ursprünglicher Peakblock | Tatsächlicher musikalischer Kontext | nextOnset / locate / layerFits | Ergebnis im instrumentierten Replay |
|---|---|---|---|
| Herrmann sample 404480, q=14,044444 | HE-H78, ID 70078, Slot 0, Moll-add9, Schichtgruppe 8 | 3 / 349 / 10 | Gleiche Aufrufzahlen in beiden direkten Nachbarblöcken; 328 µs Diagnose-CPU statt der ursprünglichen 14,49-ms-Spitze |
| Williams sample 611712, q=21,24 | JW-H36, ID 40036, Slot 0, add9 | 3 / 40 / 0 | Nachbarn ebenfalls 3 / 40 / 0; rund 47 µs Diagnose-CPU. Kein an diesem Punkt reproduzierbarer großer Auswahl-/Motivsuchlauf |
| CUSTOM sample 770368, q=26,748889 | gespeicherter Neutral-Gedanke 1012, Slot 3, Dur | 3 / 51 / 0 | Hier tatsächlich ein musikalischer Dispatch (Nachbarn nur je eine nextOnset-Abfrage); 94 µs Diagnose-CPU. Das erklärt mehr Arbeit als im Nachbarblock, aber nicht die ursprünglichen 3,10 ms vollständig |
| Shore sample 0 | HS-H31, ID 100031, Slot 0, Moll, Gruppe 22 | 5 / 17.413 / 35 | 136 vollständige Motivprüfungen im Startblock; in den nächsten beiden Blöcken jeweils nur drei. Reproduzierbar größerer musikalischer Vorbereitungsumfang |

Die angegebenen Diagnosezeiten illustrieren ausschließlich das Replay und dürfen weder als Produktionszeiten noch als gemessene Beschleunigung gelesen werden. Die Zustandsaufnahme ist eine nach dem Callback gelesene letzte gültige Projektion; tatsächliche MIDI-Zeitpunkte stehen samplegenau in der Ereignisdatei. Dass zwei hohe Peaks bei identischer Musik nicht mit auffällig vielen Funktionen am selben Punkt wiederkehren, begrenzt die konkrete algorithmische Ursachenzuordnung. Es beweist weder einen Pluginfehler noch eine bestimmte VM-Ursache.

### 3.4 Start, Stilwechsel, Seek

Shore statisch (`diagnostics/all-s8-b64-p0/counts.jsonl.gz`, sample 0): 305 authoredMotif-Abfragen, davon 136 vollständige Prüfungen, 17.413 Positionsabfragen und 176 einzelne Motivnotenberechnungen bereits im ersten Callback. Die Wiederkehr-/Einführungsabfragen treffen auf noch nicht etabliertes Material; außerdem werden erstmals Rollen und hörbarer Einstieg vorbereitet. Diese Zähler erklären einen tatsächlich größeren Startarbeitsumfang.

Stilwechsel/Seek müssen bereits vorhandene harmonische Historie, aktuelle Rollen, sichere Freigaben und musikalische Neueinstiege berücksichtigen. Im kombinierten Lauf werden STOP/PLAY an bekannter Position, Rücksprünge und mehrere Profile ausgeführt. Der Messlauf ist kein Ersatz für die bereits nachgewiesenen semantischen Transportregressionen; er zeigt, dass solche vorbereitenden Pfade echte Lastspitzen haben können. Ein Profilwechsel darf nicht durch Stummschalten oder verzögertes Wirksamwerden billiger gemacht werden.

### 3.5 Zusätzlicher statischer Ansatzpunkt aus dem Morphing-Audit

Die getrennte Quellvertragsprüfung findet 23 von 227 Layerfiguren mit Dauern außerhalb ihres derzeitigen effektiven Rollenvertrags (13 Goldsmith, neun Shore, eine X-MAS). Diese werden bereits von der bestehenden musikalischen Eignungsprüfung verworfen. Bei mehreren Figuren erfolgt vorher dennoch Polyphonie-/Harmoniearbeit.

Ein möglicher rein technischer Kandidat ist eine vorberechnete unveränderliche Min-/Max-Dauermetadatenprüfung **gegen den jeweils aktuellen echten Rollenvertrag** vor der teuren vollständigen Prüfung. Das darf keine neue Mindestdauer, keine verkürzte Figur und keine zusätzlich ausgeschlossene Quelle erzeugen. Dynamische/unbekannte Sources brauchen einen korrekten Fallback; eine spätere Änderung des Rollenvertrags muss sofort berücksichtigt werden. Der Gewinn wurde hier noch nicht uninstrumentiert gemessen.

Dies ist ausdrücklich von der musikalischen Frage zu trennen, ob einzelne gegenwärtige Quellen-/Rollenwidersprüche später korrigiert werden sollen. Eine Performanceoptimierung muss zunächst deren **bisheriges Ablehnungsergebnis** exakt erhalten und darf nicht heimlich Vokabular aktivieren. Quelle und tatsächliche MIDI-Belege: [Morphing-Bericht, C01](https://github.com/StromschlagProductions/Stromscore-vst/blob/research/musical-painter-4.1-morphing-deep/docs/research/musical-morphing-deep-audit-4.1/MUSICAL_MORPHING_DEEP_AUDIT.md).

## 4. Vorhandene Wiederverwendung und ihre Grenzen

| Mechanismus | Bereits vorhandener Nutzen | Korrekte Gültigkeitsgrenze |
|---|---|---|
| Statischer Harmony-Binding-Index | Vermeidet lineare Suche in bekannten constexpr-Listen | Exakte Arrayadresse **und** vollständige Anzahl; dynamische/gekürzte Listen behalten den alten Suchpfad |
| Identischer nextOnset-Cursor | Spart zweite identische Abfrage | Nur dieselbe Dispatcheriteration vor einer dazwischenliegenden musikalischen Zustandsänderung |
| PlanningQueryMemo | Authored-Ergebnis und Passing-Zulässigkeit innerhalb einer Abfrage | Generatorbesitzer, dasselbe Settings-Objekt, Cursor-/Phrasen-/Rollenschlüssel; Lebensende vor echtem Dispatch/Recording |
| Motivwiederkehrcache | Verwendet dieselbe geplante Wiederkehr erneut | Identität, Ursprung, Epoche, Fenster, harmonischer Bezug, Beginn-/Suffixzustand und verfügbare Zeit |
| Harmonie-/Stimmführungsplan | Wiederverwendet den erarbeiteten Satz | Bestehender vollständiger planKey einschließlich Eintrittshistorie/Benutzerregister und Harmonie; dessen Aufbau kann dennoch wiederholt Arbeit verursachen |
| CUSTOM-Vorbereitung | Teure Nachbarschafts-/Farbanalyse außerhalb Audio | Vollständiger Fingerprint des gespeicherten Inhalts und der Positionen; unbekannte/veraltete Ableitung fällt auf regulären Übergang zurück |

Die vorhandene Memoization wirkt: Williams hat 611.744 authoredMotif-Aufrufe, aber nur 67.075 vollständige authoredMotifUncached-Aufrufe. Bei Goldsmith bleiben dagegen von 4.991.400 Passing-Abfragen 4.742.043 vollständige Prüfungen. Diese stammen vor allem aus Verbraucherprüfungen außerhalb des engen nextOnset-Scratchbereichs. Der Unterschied ist ein gezielter Ansatzpunkt, kein Anlass zu einem pauschalen dauerhaften Cache.

### Abhängigkeiten für mögliche spätere lokale Wiederverwendung

- **Passing-Zulässigkeit:** gesamtes tatsächlich wirksames W einschließlich Klangfarben, Wurzeln, Bassvorgaben/Dauern; locked/harmonyLock; automatische Entwicklung versus explizites Passing; Follow-Fläche/Bass; vollständige `contextualEntrance`-Eignung einschließlich Profil/Genre und Quellstruktur. Während einer nachweislich unveränderten reinen Prüfphase kann der bestehende kurze Scratchbereich wiederverwendbar sein. Nicht über Morphing-/W-/Settings-Änderungen hinweg.
- **layerFits einschließlich Placement:** Sourceinhalt, Start/Cycle, Rolle, komplette zukünftige Harmonieprojektion bis zum Gateende, Quelle/Bass-/Oberkomponenten/Pedale, modal/autorisiert/fused/Stufe, Tonart, tatsächliche Instrumentenfähigkeit/Route/Range/Oktave/Polyphonie/Dauern. Nur ID und XYZ sind **kein vollständiger Schlüssel**.
- **authoredMotif/planMotifNote:** zusätzlich Identität und Inhalt des bereits gehörten Präfixes, Aufnahme-/Abschlusszustand, Cursor, vollständiges Zeit-/Harmonie-/Antwortfenster, gewählte Figur/Variation, Reservierungen und die tatsächlich wirksamen Rollenfähigkeiten. Gleiche Note und gleiche Wendungs-ID genügen nicht.
- **nextOnset über Abfragen hinweg:** zusätzlich alle an-/ausstehenden Events, Aufnahmeveröffentlichung, geänderte Rollen, Ausdrucks-/Transport-/Loop-Epoche und jeder Zustand, der einen neuen frühesten Termin erlauben kann. Dafür liegt hier **kein vollständiger Gültigkeitsbeweis** vor.

Kein abfrageübergreifender Cache wurde eingebaut oder als freigegeben bezeichnet. Die `inspect*`-Hilfen mit Generator-Kopie sind Offline-Diagnostik; ein belegter heißer Audiopfad über diese Kopien wurde nicht festgestellt. `outputDescription()` selektiert bereits direkt einen Ausgang; die vermeintliche Optimierung eines angeblich jedes Mal erzeugten Neuner-Katalogs wäre hier gegenstandslos.

## 5. Priorisierter Maßnahmenplan – keine Implementierungsfreigabe

| Priorität | Konkreter Schritt | Erwarteter Nutzen | Aufwand | Musikalisches Risiko / zwingender Nachweis |
|---|---|---|---|---|
| P1 | Nachweislich aussichtslose Gruppenmitglieder lokal kurzschließen; Prüf-Reihenfolge nur bei identischem Ergebnis ändern | Spart vollständige layerFits-/locate-Ketten für schon ungültige Gruppen; Größenordnung noch zu messen | klein | gering bis mittel wegen indirekter Caches; dieselben gewählten Gruppen, Placements, MIDI/CC in allen Referenzen nachweisen |
| P2 | Bestehende Passing-Scratch-Wiederverwendung auf eine klar abgeschlossene, unveränderte Verbraucher-Prüfphase prüfen | Millionen kleiner Wiederholungen im Layerpfad; tatsächlichen Runtimegewinn erst messen | klein–mittel | nur nach vollständigem oben genanntem Gültigkeitsbeweis; keine Wiederverwendung über W-/Settings-/Ownership-Änderungen |
| P3 | Statische Indizes für Source-Rolle/Gruppe und app-Endpunktmitgliedschaft vorbereiten | Weniger lineare Metadatensuche und nested scans, ohne musikalische Kandidaten zu verlieren | mittel | Reihenfolge/Tie-Breaks müssen exakt bleiben; dynamische/custom Arrays brauchen korrekten Fallback; geringer erwarteter Gewinn als komplette Prüfungen |
| P4 | Reine Motivnotenberechnung zunächst nur innerhalb der vorhandenen Abfragescope auf echte identische Eingaben untersuchen | Hohe wiederholte planMotifNote-/Vordergrundarbeit, besonders Williams | mittel | Präfix/Suffix, aktuelle Harmonie und tatsächliche Reservierungen schützen; keine pauschale ID-basierte Memoization |
| P5 | Persistente Einsatz-/layerFits-Caches erst nach geschlossenem Schlüssel und Ereignisbeweis | Potenziell größer, derzeit nicht sicher quantifizierbar | hoch | hohes Risiko für verpasste Einsätze, falsche Harmonie und kalten Seek; aktuell zurückstellen |
| P6 | Native Windows-/Laptop-Spitzen mit geeignetem Sampling und Treiberkontext reproduzieren | Erklärt Restspitzen und echte kleine Puffer besser als weitere virtuelle Mittelwerte | begrenzt, abhängig vom Zielgerät | kein musikalischer Eingriff; keine pauschale Entwarnung aus Linux-Wandzeiten |

Für jeden späteren Runtimekandidaten: zuerst Einzelursache isolieren, dann vollständige **geordnete** aktuelle-4.1-MIDI-/CC-Bytevergleiche einschließlich 1.649 vorhandener Produktionsverläufe, Transport/CUSTOM/Morphing und N01/N02/unverändertem U01-Kontrollfall. Danach wiederholte uninstrumentierte Spitzenmessungen im Wechsel vorher/nachher, ohne gleichzeitige Last. Keine weiteren Prüfungen unveränderter Komponenten nur zur Zahlenvermehrung.

## 6. Verbleibende Unsicherheiten und nächste Entscheidung

Die genaue Instruktionsursache sämtlicher seltener hohen Linux-Userzeitspitzen ist nicht bewiesen. Gleiches MIDI und wechselnde Peakpositionen widerlegen eine pauschale feste musikalische Ursache, beweisen aber nicht automatisch externes Scheduling. Funktionsinstrumentierung lokalisiert Arbeit, verändert deren Kosten und kann seltene ursprüngliche Störungen nicht nachträglich samplen. Vorhandenes Hardware-Sampling war in dieser Umgebung nicht nutzbar; eine native Zielplattform bleibt der passende Folgeschritt.

Die günstigste technische Richtung ist daher das gezielte Entfernen bereits bewiesener Mehrfach-/Aussichtslosigkeitsarbeit. Weder die musikalische Prüfungstiefe noch die XY-Reaktion, UNRUHE, das Vokabular oder Musical Morphing sollten zur CPU-Einsparung reduziert werden. Dieser Audit schließt die Untersuchung mit einem priorisierten Plan ab; er erklärt die Runtime nicht für auf jedem Zielgerät deadlinesicher.

## Datenzugang

- `measurements/CASES.json`, `ENVIRONMENT.json`, je Fall `input.json` und `timing.json`.
- `original-repeats/RESULTS.json`: direkte alte Werkzeug-/Callback-Kontrollen.
- `evidence/TIMING_TABLE.csv`, `PROFILE_SUMMARY.json`, `DIAGNOSTIC_PARITY.json`.
- `diagnostics/*/counts.jsonl.gz`, `states.jsonl.gz`, `profile-total.json`.
- `focused/` und `evidence/FOCUSED_BLOCKS.json`: gezielte vollständige Block-Replays und tatsächliche harmonische Zustände.
- `evidence/BUILD_*.json` und `tools/`: eingefrorene Quellen, Instrumentierung und reproduzierbare Compiler-/Ausführungsrezepte.
