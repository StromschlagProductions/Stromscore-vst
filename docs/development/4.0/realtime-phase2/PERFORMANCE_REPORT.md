# Performance-Optimierung Phase 2

7. Dezember 2026. Vergleich gegen den praktisch abgenommenen Build **71d9673**. Abschließender Laufzeitstand **121671b**; spätere Commits sichern ausschließlich Dokumentation und Messdaten.

## Praktische Ausgangsbasis

Der Anwender hat71d9673 in Studio One Pro8 bei64Samples und Dropout-SchutzNiedrig sehr positiv bewertet: keine erneuten massiven CPU-Spitzen, keine aufgefallenen Knackser oder Wiedergabeunterbrechungen. Meiste Profile ungefähr0–1%, Williams/Herrmann gelegentlich etwa5%, auch bei statischem XY während autonomer Entwicklung. Das sind Anwenderbeobachtungen, keine Messwerte des hier verwendeten Testrechners.

Phase2 erschließt weitere Reserven für schwächere Live-Rechner. Musik, Morphing, Instrumentenfähigkeiten, Auswahlgewichte, Vokabular und Bedienung bleiben unverändert. Release4.0 und sämtliche bisherigen Referenzstände bleiben erhalten. M6.2/M7 wurden nicht begonnen.

## Drei begrenzte Optimierungen

### Unveränderliche harmonische Bindungen vorberechnen

[HarmonyBindingLookup.h](../../../../Source/HarmonyBindingLookup.h) bereitet die vorhandenen, unveränderlichen Schicht-/Sequencer-Bindungslisten **zur Compilezeit** als sortierte Indizes vor. `contextualEntrance` und `layerBinding` verwenden sie für den direkten Zugriff auf dieselben Bindungsobjekte. Die ursprünglichen Listen und deren musikalische Auswahlreihenfolge bleiben unverändert.

Es handelt sich um statische Datensuche, nicht um einen gespeicherten musikalischen Plan. Nur die bekannten `constexpr`-Listen mit exakt passender Adresse **und vollständiger Anzahl** werden indiziert. Unbekannte, verkürzte oder dynamische Policy-Arrays verwenden weiterhin den ursprünglichen vollständigen Suchpfad. Dadurch bleiben auch doppelte IDs und deren bisherige Reihenfolge bei dynamischen Testdaten korrekt. Die indizierten Originaldaten besitzen geprüfte eindeutige IDs. Kein Heap, kein Initialisierungs-Worker und keine Audiothread-Validierung.

### Identische unmittelbar aufeinanderfolgende Einsatzabfragen zusammenfassen

Der Dispatcher berechnete den nächsten Einsatz für nominalen und geswingten Cursor separat, auch wenn beide Cursor exakt identisch waren. Jetzt wird in diesem Fall das unmittelbar berechnete Ergebnis verwendet. Zwischen diesen beiden Stellen gibt es weder Vorbereitung noch Aufnahme, Parameteränderung oder musikalischen Zustandswechsel. Unterschiedliche Cursor erhalten weiterhin eigene Abfragen. Nach tatsächlicher Vorbereitung eines Ereignisses wird wie bisher erneut geplant.

Dies ist eine lokale Wiederverwendung innerhalb derselben Dispatcheriteration; kein Cache über Audioblöcke oder musikalische Ereignisse hinweg. Ein zusätzlicher Test vergleicht wiederholte Resultate und die vollständige Byte-Repräsentation des Generators nach der zweiten Abfrage. Er umfasst96 Stil-/Tonartkontexte,24 warme32-Takt-Kontexte und separat54 weitere64-Takt-Fahrten über das gesamte Feld einschließlich CUSTOM und Swing. Reale MIDI-/CC-Vergleiche ergänzen diesen Zustandsnachweis.

### Unwirksame Zwischenharmonie-Prüfungen nicht vorab ausführen

`locate` berechnete die harmonische Eignung, bevor `freeTransition` anschließend aufgrund seiner **bereits bestehenden** Intensitätsregel ohnehin einen direkten Übergang verlangte. Nun wird die unveränderte musikalische Absicht zuerst ausgewertet. Für die Bedingung wird `freeTransition` selbst verwendet; es gibt keine zweite lokale musikalische Schwelle. Auch der entsprechende boolesche Bestandteil des Motiv-Harmonieschlüssels wird in dieser Kurzschlussreihenfolge ausgewertet.

Die Funktion `allowsPassingHarmony` wird **nicht global an niedrige Intensität gebunden**: Andere Verbraucher, insbesondere unabhängige Pedalregeln, benötigen weiterhin ihre ursprüngliche strukturelle Aussage. Alle tatsächlich relevanten Eignungs-, Tonfunktions-, Register- und Dissonanzprüfungen bleiben erhalten. Die Auswertung derselben Regeln kostet weniger; es gibt keine andere Musik unterhalb eines neuen Grenzwerts.

## Nachgewiesene Mehrfacharbeit

Offline instrumentierter tatsächlicher Pluginprozessor,32Takte, hektische untere Fahrt,128/48kHz, Seed23, UNRUHE0. Instrumentierte Zeiten sind keine Deadline-Messung. Die gültigen Baseline-Aufrufzahlen wurden wiederverwendet; Prozentvergleiche der Laufzeit beruhen auf den frischen, uninstrumentierten Vergleichspaaren.

| Aufrufe/Berechnungen | Herrmann71d9673 →121671b | Williams71d9673 →121671b |
|---|---:|---:|
| `nextOnset` |144.465 →86.677|144.170 →86.506|
| volle Autorenmotivprüfung |59.129 →35.680|42.142 →25.506|
| volle Zwischenharmonie-Eignungsprüfung |6.820.079 →104.942|487.466 →30.245|
| vollständiges `layerFits` |304.374 →304.374|0 →0|

[Zählerdaten](results/counts/COUNTS.json). Die Zahl tatsächlich notwendiger vollständiger Figurenprüfungen wird nicht gesenkt. Die Zwischenharmonie-Prüfungen bei Herrmann sinken in diesem Fall um rund98,5%, die Einsatzabfragen bei beiden Profilen um rund40%.

Der Zwischenstand mit den ersten beiden Optimierungen (`bd5c037`) bleibt unter [TWO_FIXES](results/TWO_FIXES) vollständig nachvollziehbar. Seine Messungen zeigten noch6,72Millionen volle Zwischenharmonie-Prüfungen bei Herrmann. Daraus entstand die dritte gezielte Optimierung. Workflow47875798487 wurde vor einem Paketabschluss abgebrochen; er wird nicht als geprüfter finaler Build ausgegeben.

## Welche Ergebnisse dürfen wiederverwendet werden?

| Berechnung | Tatsächliche Abhängigkeiten und Entscheidung |
|---|---|
| Harmonie-Bindung nach ID | Unveränderliche Quelldaten: Compilezeit-Index übernommen. Dynamische Listen vollständig auswerten. |
| Unmittelbar identische Einsatzabfrage | Exakt gleicher Cursor und unveränderte Eingaben/Zustand: einmal berechnen. Nach Vorbereitung, Aufnahme oder anderem Cursor neu abfragen. |
| Zwischenharmonie-Eignung | Nur auswerten, wenn ihr Ergebnis die bereits definierte Übergangsabsicht beeinflussen kann. Keine globale Änderung der Eignungsaussage. |
| Autorenmotiv und Wiederkehr | Aufnahmepräfix, Harmonie-/Eintrittsposition, Phrasenfenster, Register, Rollenfenster und Motivzustand können sich auch bei statischem XY ändern. Keine pauschale abfrageübergreifende Speicherung hinzugefügt. |
| Schicht-/Figureneignung | Ganze Notendauern über aktuelle/geplante Harmonik, Registerplatzierung, Fähigkeiten, Routing, Pedale und Schichtstufe prüfen. Die statischen Zugriffe wurden beschleunigt; die vollständige dynamische Zulässigkeitsprüfung bleibt. |
| Wiedergabestart | Statische Indizes benötigen keine Vorbereitung im Audiothread. Tatsächliche aktuelle Host-/Benutzereinstellungen werden weiterhin beim Start berücksichtigt; kein spekulativ vorgefertigter Plan und keine Wartephase. |

Unverändertes XY ist somit **kein vollständiger Cache-Schlüssel**. Ein langlebiger Motiv-/Figurencache würde eine nachweislich vollständige Erfassung und Invalidierung dieser Zustände benötigen. Für den hier erreichten Nutzen war diese zusätzliche Zustandsverwaltung nicht erforderlich. Die vorhandene auf eine reine Abfrage begrenzte Phase1-Zwischenspeicherung bleibt erhalten.

## Messaufbau und Ergebnisse

Optimierter tatsächlicher `StromscoreProcessor`, öffentliche APVTS-Steuerung und echte `processBlock`-Aufrufe; keine erzwungenen Katalogindizes. Unbegrenzt, ohne Fahrt/Aufbau, AUTO, Follow, Dichte100, Melodie/Gegenstimme/Motive und CC aktiv, D,4/4,100BPM. CUSTOM lädt dasselbe gespeicherte M6-Feld. Originaler [Probetreiber](../realtime-regression/ProcessorProbe.cpp), [Matrix](../realtime-regression/matrix.py), [Langläufe](continuation.py).

194 Vergleichspaare je Betriebssystem: bisherige170-Fälle-Matrix plus24 statische Fälle. Herrmann/Williams:44,1/48kHz,64/128/256/512/1024Samples, UNRUHE0/.5/1, Nähefahrt X17/Y30–37, hektischer unterer Quadrant, zusätzliche statische/sprunghafte Abläufe und Seeds0/23/71. Alle übrigen sechs Profile und CUSTOM als Kontrollgruppen mit weiten Feldfahrten. Zusätzlich24 gepaarte128-Takt-Läufe mit64Samples/48kHz, beiden Hauptprofilen, statischen/hektischen Verläufen, Seeds23/71 und allen drei Unruhewerten. Gezielte Matrix, kein vollständiger Parameterraum; der statische Performance-Schwerpunkt liegt im zuvor auffälligen unteren Feldbereich.

Der Messrahmen umfasst den tatsächlichen Audiocallback samt notwendigem Uhren-/API-Aufwand; dieser wird nicht künstlich herausgerechnet. Keine Kompilierung oder parallel laufenden Funktionstests während der abschließenden lokalen Zeitmessungen. Konstruktion, Parameteränderung, Statistik, Hash und Dateiausgabe liegen außerhalb; der erste Callback einschließlich musikalischer Initialisierung bleibt enthalten. Kein Editor, keine externen Instrumente, keine vollständige DAW-Simulation. Die ungetakteten Offlineaufrufe und die Cloud-CPU mit Zwei-Kern-Kontingent sind als Messgrenzen zu berücksichtigen.

Linux: monotone Wandzeit und Thread-CPU getrennt. Windows: hochauflösende Wandzeit sowie `QueryThreadCycleTime`; die grob quantisierten `GetThreadTimes`-Werte werden **nicht** als verlässliche Einzelblock-CPU-Zeit oder Budgetüberschreitung ausgegeben. Keine Vermischung verschiedener Uhren oder gepoolten Perzentile aus unterschiedlichen Blockgrößen.

### Gemessene Entlastung auf Windows

194 gepaarte Fälle, sämtliche MIDI-/CC-Digests identisch. Folgende Angaben stammen ausschließlich aus der hochauflösenden Windows-Wandzeit; „typisch“ bezeichnet den Median der **gepaarten Mittelwertquotienten**, kein gepooltes Perzentil.

| Profil | Fälle | Typisch weniger Verarbeitungszeit | Größtes Einzelblockmaximum vor → nach | Budgetüberschreitungen vor → nach |
|---|---:|---:|---:|---:|
| Herrmann |76|50,1%|3,859 →1,727ms|30 →7|
| Williams |76|37,3%|2,886 →2,560ms|45 →11|

Thread-Zyklen bestätigen die Entlastung: im Median rund49,9% beziehungsweise36,9% weniger. Der Median der paarweisen p99,9-Quotienten sinkt auf0,508 beziehungsweise0,746. Alle sieben Kontrollgruppen einschließlich CUSTOM haben geringere typische Mittelwerte und keine Budgetüberschreitung nach der Korrektur. Das ist keine Behauptung, jedes einzelne Maximum müsse kleiner sein: einzelne Kontrollmaxima schwanken weiterhin.

**Sämtliche18 verbleibenden Windows-Überschreitungen liegen beim ersten Callback mit64Samples.** In den gemessenen laufenden Abschnitten und bei128–1024Samples trat nach der Korrektur keine Überschreitung auf. Der größte Williams-Nachherblock von2,560ms bei q36,997 lag mit512Samples/44,1kHz innerhalb seines11,61ms-Budgets. Aus diesen gezielten Fällen folgt keine Garantie für beliebige Projekte oder schwächere CPUs. Startlast bleibt ausdrücklich eine Grenze; es wurde keine musikalische Wartezeit eingeführt.

Linux bestätigt die typische Entlastung mit rund40,4% bei Herrmann und36,9% bei Williams; die128-Takt-Läufe liegen bei42,7% beziehungsweise41,8%. Seltene Maxima werden dabei vollständig mitgezählt. So verbleiben im endgültigen Datensatz etwa58,7ms bei Morricone und57,7ms bei Herrmann; Williams enthält im Langlauf einen35,99ms-Wert. Auch Baseline-Maxima bis131,1ms kommen vor. Diese Werte werden nicht als reproduzierbare feste Laufzeitgrenze oder vollständig behobene Linux-Spitze dargestellt.

[Windows-Grafik](results/windows/COMPARISON.svg), [Linux-Grafik](results/linux/COMPARISON.svg). Die rechte Grafik verwendet ausschließlich64Samples/48kHz, damit der eingezeichnete Budgetwert für sämtliche Balken gilt.

**Vollständige Ergebnisse:** [MEASUREMENTS.md](MEASUREMENTS.md), [jede Einstellung/Uhr/Version mit Mittel, Median, p95, p99, p99,9, Maximum und Überschreitungen](results/BLOCK_METRICS.csv). Rohdaten speichern zusätzlich die128 langsamsten musikalischen Zustände jedes Laufs, einschließlich Zeit, XYZ, Katalogindex und Akkordslot. Die Index-/ID-Zuordnung bleibt [gegenüber Phase1 unverändert](../realtime-regression/results/CATALOG_INDEX_MAP.csv).

Windows-Prüflauf47881336983 auf121671b vollständig erfolgreich abgeschlossen:68/68 native CTests ohne Fehler oder ausgelassene Tests, neun echte LIVE-Gruppen, sieben Paketprüfer-Tests und pluginval Strictness8 bestanden. Das heruntergeladene Installations-ZIP wurde zusätzlich auf CRC, Struktur, AMD64, Version und SHA-256 geprüft. Source-/Daten-/Prüfquellbäume entsprechen dem eingefrorenen Build. [Prüfnachweis](windows/VERIFICATION.json), [Download und Anleitung](windows/README.md).

## Seltene Linux-Spitzen: weiter offen ausweisen

Die Untersuchung zählt sämtliche Ausreißer mit. Bereits der Zwei-Korrekturen-Stand zeigte einzelne große Werte an wechselnden Positionen, beispielsweise83,75ms CPU bei Goldsmith gegenüber kleineren Maxima in Wiederholungen derselben Eingaben. Diese Zwischenwerte werden nicht mit den endgültigen Messungen vermischt.

Zusätzliche Diagnose erfasste Thread-Benutzer-/Kernelzeit, kleine/große Seitenfehler und freiwillige/unfreiwillige Kontextwechsel pro langsamem Callback. Gepinnte und ungepinnte Wiederholungen wurden getrennt erhalten. CPU-Sampling des eigenen Offlineprozessors lokalisierte verbleibende Arbeit unter anderem in `renderLayers → layerFits → locate`; die vollständigen Figurenprüfungen wurden nicht umgangen. Instrumentierte Zeiten dienen ausschließlich der Ursachensuche.

Ein38ms-Block der Baseline enthielt etwa35ms verbuchte Benutzerzeit und2,9ms Kernelzeit ohne Seitenfehler oder Threadwechsel. Daraus lässt sich keine pauschale Erklärung sämtlicher Spitzen durch gewöhnliche Preemption oder Paging ableiten; die kurze Benutzer-/Kernelzeitaufteilung ist zudem kein Hardware-Instruktionszähler. Derselbe große Wert ließ sich nicht stabil an exakt demselben musikalischen Punkt wiederholen. Hardware-Cycle-Zugriff über Linux `perf_event_open` war in dieser Umgebung nicht erlaubt; Kernel-/Systemberechtigungen wurden nicht verändert. Ursachen wie verbleibende variable Rechenarbeit oder virtuelle CPU-Zeitbuchung sind damit nicht abschließend getrennt. **Keine unbewiesene Entwarnung und keine spekulative Produktreparatur.**

Diagnose des Zwischenstands: [Stapel, Symboltabellen und Ressourcenwerte](results/TWO_FIXES/LINUX_DIAGNOSTICS.zip), [aufgelöste Spitzen](results/TWO_FIXES/LINUX_DIAGNOSTICS_ANALYSIS.json), [Zählerverfügbarkeit](results/PERF_COUNTER_AVAILABILITY.json). Abschließende Wiederholungen: [RUSAGE_RECHECK.jsonl](results/RUSAGE_RECHECK.jsonl). Als Deadline-Nachweis gelten ausschließlich die uninstrumentierten Standard-/Langläufe. Der58,7ms-Kontrollfall wurde zehnmal mit identischen Eingaben wiederholt: Nachher-Maxima0,66–2,40ms, sämtliche MIDI-/CC-Ausgaben unverändert ([Kontrollwiederholung](results/CONTROL_OUTLIER_RECHECK.jsonl)). Zwei Langlaufspitzen wurden zusätzlich in identischen unbegrenzten Eingabepräfixen nachgeprüft ([Rohdaten](results/LONG_OUTLIER_RECHECK.jsonl)); auch dabei bleiben vereinzelte größere Werte an anderen Zeitpunkten. Keine pauschale Entwarnung für den ganzen Linux-Datensatz.

## Musikalische Neutralität und technische Sicherheit

- **1.620 vollständige Noten-/CC-Vergleiche gegen71d9673:** direkte Byte-Gleichheit vor SHA-256,17-stellige Ereigniszeit, acht Profile und dasselbe tatsächlich gespeicherte CUSTOM-Material, verschiedene Feldwege/Wechselraster, Swing0/.37. Zusätzlich direkte Nachbarn der vorhandenen0,6-Floatgrenze, auf/unter/über der Grenze. [Nachweis](results/EXACT_MIDI_CC.json).
- **412 uninstrumentierte tatsächliche Plugin-Vergleichspaare** (194Linux,194Windows,24Langläufe): jeweils gleicher vollständiger MIDI-/CC-Digest einschließlich zeitgestempelter Bytes und STOP-Freigaben. Vier64-Takt-Plugintraces außerdem vollständig Byte für Byte verglichen: [EXACT_PROCESSOR_TRACES.zip](results/EXACT_PROCESSOR_TRACES.zip).
- Exhaustive Prüfung der statischen Indizes gegen die ursprüngliche Suche über sämtliche Katalog-IDs; dynamische, verkürzte und doppelte Testbindungen behalten den vollständigen alten Pfad.96 Stil-/Tonartkontexte über alle zwölf Tonarten;24 warme32-Takt-Kontexte; zusätzliche54 weite64-Takt-Kontexte einschließlich CUSTOM und Swing. [Abfragenachweis](results/QUERY_TEST.log), [weitere Zustandsprüfung](results/QUERY_STRESS.log).
- Zehn gezielte lokale tatsächliche Prozessortests: Ownership, Rollenwiedereinstieg, Transport, M6, Ausdruck, CC, CUSTOM, harmonische Reaktion, Herrmann und Williams-Motive einschließlich der dortigen Live-/Export-, Register- und Note-on/off-Prüfungen. Keine Fehler oder ausgelassenen Tests. [JUnit](results/LOCAL_TARGETED.xml), [Protokoll](results/LOCAL_TARGETED.log).
- Keine neuen Heap-Allokationen, Dateioperationen, Locks oder musikalischen Datenvalidierungen im Audiothread. Die Ressourcen-/Samplinginstrumente werden ausschließlich in eigenen Offlineprozessen verwendet und nicht ins Plugin eingebaut.

## Abschluss und praktischer Vergleich

Die übernommenen Änderungen entfernen nachgewiesene Mehrfacharbeit und unnötige Berechnungen. Es gibt keinen neuen Parameter, keine musikalische Vereinfachung und keinen neuen dauerhaften Cache mit unvollständiger Invalidierung. Weitere Mikrooptimierungen sind in diesem Paket nicht vorgesehen.

Für den praktischen Test dieselben Studio-One-Einstellungen beibehalten:64Samples, Dropout-SchutzNiedrig, gleiches Projekt/Instrumentarium/CC. Williams und Herrmann zunächst an unveränderter Position mehrere Minuten laufen lassen, dann dieselben ruhigen und schnellen Fahrten vergleichen. Wiedergabestart getrennt von laufender autonomer Entwicklung beurteilen. Erwartet wird dieselbe Musik mit weiteren CPU-Reserven; ein konkreter Prozentwert auf einem anderen Laptop wird aus den Cloudmessungen nicht versprochen.

Download, geprüfter Commit, Prüfsumme und endgültiger Windows-Nachweis: [windows/README.md](windows/README.md). Release4.0 bleibt unverändert. Keine Fortsetzung musikalischer Entwicklung ohne weiteren Auftrag.
