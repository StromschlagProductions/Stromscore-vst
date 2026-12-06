# Kritische Echtzeit-Performance-Regression – Untersuchung und begrenzte Korrektur

Stand: 6. Dezember 2026. Musikalische Referenz: **ebc9dac** (M6). Laufzeitkorrektur: **bce7152**, eingefrorener Windows-/Vergleichsstand: **71d9673**. Nachfolgende Commits enthalten ausschließlich Untersuchungsdaten und Dokumentation.

## Ergebnis und Abnahmegrenze

Der Anwender hat musikalische Entwicklung und organisches Spielgefühl von ebc9dac positiv bewertet. Diese musikalische Referenz bleibt erhalten. Die gemeldeten Studio-One-Aussetzer sind damit ausdrücklich **nicht** abgenommen. M6.2, M7 und weitere musikalische Erweiterungen bleiben gestoppt; Release4.0 und alle bisherigen Referenzstände bleiben unangetastet.

Nachgewiesen ist erhebliche redundante Arbeit im realen Audioprozessor: Eine einzige Suche nach dem nächsten musikalischen Einsatz prüft dieselben vollständigen Motivquellen und harmonischen Voraussetzungen wiederholt. Ein eng begrenzter Abfragespeicher beseitigt einen großen Teil dieser Mehrfacharbeit. Es wurden weder Motive, Morphing-Beziehungen noch Auswahlgewichte reduziert oder musikalische Abläufe verändert.

Die Optimierung verbessert die gemessenen Ausreißer und Budgetüberschreitungen deutlich. Sie ist **keine Garantie einer aussetzerfreien Wiedergabe in Studio One**: Kleine Puffer, Initialisierung und einzelne weitere Spitzen benötigen weiterhin Aufmerksamkeit. Windows-DEV-Build und praktische Studio-One-Prüfung sind der nächste Abnahmeschritt, keine neue musikalische Entwicklungsphase.

## Reproduktion und Messverfahren

[ProcessorProbe.cpp](ProcessorProbe.cpp) steuert öffentliche APVTS-Parameter eines tatsächlichen `StromscoreProcessor` und ruft dessen `processBlock()` auf. Keine erzwungenen Katalogindizes. AUTO, Follow, Dichte100, Hauptmelodie/Gegenstimme/Motive und MIDI/CC aktiv, unbegrenzte Wiedergabe ohne Fahrt/Aufbau, D, 4/4, 100BPM. CUSTOM lädt das unveränderte, gespeicherte M6-Feld `../morph-m6/listening/M6-vorbereitet.stromscore-field`; fehlende/ungültige Dateien brechen den Test ab.

Nur der tatsächliche Audiocallback wird gemessen. Parameteränderungen, GUI-Ausgabe, Sortierung, MIDI-Hash und Dateiausgabe liegen außerhalb. MIDI-Puffer und Messvektoren werden vorher reserviert. Der erste Callback einschließlich musikalischer Initialisierung wird **nicht** aus der Statistik entfernt; Plugin-Konstruktion und `prepareToPlay` liegen außerhalb. Abschließender STOP gehört zum MIDI-Vergleich, nicht zur Laufzeitstatistik. Kein Plugin-Editor, keine externen Instrumente, kein künstliches Echtzeit-Pacing; deshalb keine Gleichsetzung mit einem vollständigen Studio-One-Projekt.

- Linux: optimiertes GCC14/O3/LTO, monotone Wandzeit und `CLOCK_THREAD_CPUTIME_ID` getrennt. Die Cloud hat ein CPU-Kontingent von zwei Kernen; Details unter [ENVIRONMENT.json](results/ENVIRONMENT.json).
- Windows: optimierter regulärer MSVC-Release-/LTO-Build auf GitHub Actions. `GetThreadTimes` liefert für einzelne kurze Blöcke grob quantisierte 0-/15,625ms-Werte. Diese werden archiviert, **nicht als verlässliche CPU-Deadline-Messung verwendet**. Für Windows werden hochauflösende Wandzeit und zusätzlich tatsächliche Thread-Zyklen (`QueryThreadCycleTime`) ausgewertet. Zyklen sind keine Mikrosekunden; aus ihnen wird kein erfundenes Zeitbudget abgeleitet.
- Die Reihenfolge vor/nach wechselt zwischen Fällen. Während der abschließenden lokalen Zeitmessungen liefen keine parallelen Builds oder Funktionstests. Frühere `*_FIRST.jsonl`-Sondierungen überlappten teilweise Kompilierung und dienen nur der Exploration, nicht als sauberer quantitativer Vorher-/Nachher-Nachweis.
- Ein Maximum wird nicht mit p99,9 verwechselt. CPU-Zeit und Wandzeit werden nicht vermischt. Eine große Wandzeit allein beweist keine Plugin-Rechenlast; eine seltene CPU-Spitze wird umgekehrt nicht automatisch als externe Scheduling-Störung abgetan.

### Feldwege und Umfang

`q` bezeichnet Viertelnoten ab Start. Die Formeln machen alle Richtungswechsel reproduzierbar:

| Weg | Öffentliche XY-Steuerung |
|---|---|
| 0 | statisch X=.17/Y=.335 |
| 1 | X=.17+.008·sin(.7q), Y=.335+.035·sin(.4q), wiederholte kleine Bewegungen um den gemeldeten Bereich |
| 2 | X=.2+.195·sin(3.1q), Y=.225+.22·sin(2.7q), hektische untere Fahrt mit Richtungswechseln |
| 3 | X=.4·frac(q/32), Y=.225+.22·sin(.2q), langsame Fahrt; in der ersten Sondierung verfügbar |
| 4 | X=.17, Y=.30/.37 im Wechsel alle vier Viertelnoten |
| 5 | X=.5+.49·sin(.73q), Y=.5+.49·sin(.51q), weites Feld für Kontrollprofile |

Die endgültige Matrix [matrix.py](matrix.py) enthält je Betriebssystem **170 gepaarte Fälle**: Herrmann/Williams ×44,1/48kHz ×64/128/256/512/1024 Samples ×UNRUHE0/.5/1 ×Wege1/2 (120 Fälle); übrige sechs Profile und CUSTOM ×UNRUHE0/.5/1 ×64/512 Samples bei48kHz auf Weg5 (42); statische/kleine Sprungfälle der beiden Hauptprofile mit Seeds0/71 bei128/48kHz (8). Normal16Takte, die Zusatzfälle32Takte. Ergänzend24 gepaarte64-Takt-Läufe mit beiden Hauptprofilen, Wegen1/2, Seeds0/71 und allen drei Unruhewerten bei128/48kHz. Insgesamt384 Paare, also768 tatsächliche Pluginläufe über beide Betriebssysteme einschließlich der längeren Läufe; Wiederholungsdiagnosen zusätzlich.

Der langsame Weg3 ist nicht Teil der endgültigen170-Fälle-Matrix. Die Nähefahrt1 prüft langsame lokale Bewegung, deckt jedoch keine beliebige handgespielte Fahrt ab. Kontrollprofile wurden bewusst weniger breit als Herrmann/Williams untersucht. Editor-/Host-Threadkonkurrenz und mehrere externe VSTi sind nicht durch diese Messung nachgebildet.

## Historische Eingrenzung

Vier eingefrorene Quellstände, jeweils alle eigenen Prozessor-/Editor-/Bridge-/Drum-C++-Module passend zu ihrem Stand kompiliert; gemeinsame JUCE-/Assetbasis identisch. Keine Vermischung alter Prozessorobjekte mit neuer Klassenstruktur. [build_probe.py](build_probe.py) dokumentiert den reproduzierbaren Aufbau. Der frühe M4-Lauf verwendete Console- statt Shared-Target-Definitionen für die eigenen Objekte; dort gibt es keine betroffenen bedingten Produktpfade. Dennoch sind diese Linux-Historienproben keine Messung der damals installierten Windows-Binärdateien.

48 kontrollierte Läufe: vier Stände ×zwei Profile ×statisch/Nähe/hektisch ×zwei Wiederholungen, zweite Wiederholung in umgekehrter Versionsreihenfolge. Vollständige CPU-/Wandzeitdaten in [HISTORY_CONTROLLED.jsonl](results/HISTORY_CONTROLLED.jsonl), Tabellen in [MEASUREMENTS.md](MEASUREMENTS.md).

Bei Williams verschlechtert sich die hektische untere Fahrt von M4 zu M5/M6: CPU-p99,9 ungefähr2,44ms in M4,3,21–3,28ms in M5 und3,33–3,77ms in M6 bei2,67ms Budget. Herrmann zeigt einen anderen Verlauf; hier sind M3/M4 in dieser Fahrt teurer als M5/M6. Bereits **M3** enthält überbudgetige Zustände. Ein ausschließlich in M6 eingeführter Fehler oder CUSTOM als alleinige Ursache ist somit **nicht nachgewiesen**. Noch frühere Stände wurden hier nicht untersucht; der früheste Ursprung lässt sich daraus nicht bestimmen. Unterschiedliche historische Musikresultate bedeuten zudem unterschiedliche tatsächliche Arbeitslast trotz identischer Steuereingaben.

## Nachgewiesener Rechenpfad

Unveränderte optimierte Prozessorausgabe wurde separat per CPU-Sampling untersucht. [SAMPLING_RAW.zip](results/SAMPLING_RAW.zip), [Symboltabelle](results/SAMPLING_SYMBOLS.zip) und [Samplerquelle](SAMPLING_DIAGNOSTIC.c) erhalten den Nachweis. Die Diagnosebibliothek wird ausschließlich in einen eigenen Offline-Prozess geladen, niemals ins ausgelieferte Plugin. Ihre Laufzeiten sind keine Deadline-Messung.

Der dominante Pfad lautet:

`processBlock → processSlice → Generator::process → nextOnset → melodicRoleWindow/dialogueMayLead → motifVoiceWindow/planMotifNote → authoredMotif → locate/chordFor/allowsPassingHarmony`.

Die Suche nach einem künftigen Einsatz fragt mehrere Motivpositionen und Vordergrundfenster ab. Dabei wird eine komplette Quellen-/Register-/Harmonieprüfung oft wiederholt, obwohl die Antwort innerhalb derselben unveränderten Suchabfrage identisch bleibt. Vor Aufnahme eines realen Motivpräfixes hängt die vollständige Eignungsprüfung nicht vom laufenden Abfragecursor ab. Mit einem aufgenommenen Präfix ist der Cursor dagegen musikalisch relevant und muss erhalten bleiben.

Zusätzliche Funktionszähler wurden nur in wegwerfbare Quellkopien eingefügt, nie in Produktquellen. [COUNTS.json](results/counts/COUNTS.json), [count_probe.py](count_probe.py), [Counter.h](Counter.h). Beispiel32Takte, Weg2,128/48kHz, Seed23, Z0:

| Tatsächliche Aufrufe/Berechnungen | Herrmann vor → nach | Williams vor → nach |
|---|---:|---:|
| `nextOnset` |144.465 →144.465|144.170 →144.170|
| vollständige `authoredMotif`-Prüfung |433.532 →59.129|367.086 →42.142|
| vollständige `allowsPassingHarmony`-Prüfung |18.811.113 →6.820.079|26.235.108 →487.466|
| `layerFits` |304.374 →304.374|0 →0|

Die instrumentierte inklusive `nextOnset`-CPU-Zeit sank in diesem Beispiel von4,10 auf1,24s beziehungsweise5,88 auf1,47s. Verschachtelte Zeiten dürfen nicht addiert werden; sie sind Belege für Mehrfacharbeit, keine ungestörten Blockzeitmessungen. Die Zahl der musikalischen Schedulerabfragen und Schichteignungsprüfungen wurde nicht vermindert.

Morphing und Quellenwechsel können bestimmen, welche aufwendigen musikalischen Kontexte erreicht werden. Als unmittelbar gemessener Hauptengpass erwiesen sich jedoch diese mehrfachen Motivvorprüfungen. Kein Nachweis einer CUSTOM-Publikationssperre, Heap-Allokation oder neuen Morphing-Synchronisation als Ursache der nativen Herrmann-/Williams-Spitzen. `currentSettings()` betritt die CUSTOM-Dokumentabfrage für native Profile gar nicht. Das ist keine pauschale Behauptung, sämtliche anderen Rechenpfade seien kostenfrei.

### Konkrete musikalische Zustände

Die Peakdatensätze speichern Zeitpunkt, XY, Katalogindex und Akkordslot. `harmony` bezeichnet dort den **Profil-Katalogindex**, keine stabile ID. Die Auflösung steht in [CATALOG_INDEX_MAP.csv](results/CATALOG_INDEX_MAP.csv).

- Frühe Herrmann-Sondierung:96,32ms Thread-CPU bei98,64ms Wandzeit, q126,609, X.241/Y.347, Index37 = **70046 / HE-H46 „Mollfolge mit offenem Ausgang“**, Slot1. Diese Sondierung überlappte Kompilierung; der Wert wird nicht als kontrolliertes Verbesserungsergebnis verwendet.
- Kontrollierte Linux-Matrix nach Korrektur:18,69ms bei q48,278, X.1755/Y.3506, ebenfalls70046, Slot0. Siehe Wiederholungsprüfung unten.
- Höchster Windows-Herrmann-Block nach Korrektur:2,386ms bei q0, X.17/Y.30,70046, Slot0. Williams:1,858ms bei q0, Index10 = **40012 / JW-H12 „Kleinterzzyklus“**, Slot0. Der Einstieg bleibt somit eine sichtbare Einzelbelastung.

## Laufzeitkorrektur und Echtzeitsicherheit

Einzige geänderte Produktdatei: [Source/ScoreEngine.h](../../../../Source/ScoreEngine.h), Funktionen `authoredMotif`, `allowsPassingHarmony`, `nextOnset`.

`PlanningQueryScope` hält auf dem Stack einen festen, kleinen Abfragespeicher für **genau einen** `nextOnset`-Aufruf. Die ursprünglichen vollständigen Berechnungen bleiben als `authoredMotifUncached`/`allowsPassingHarmonyUncached` unverändert erhalten. Schlüssel berücksichtigen Generatorbesitz, Settingsobjekt, Phrasenanfang/-ende, Phrasennummer, Ausgaberolle und gegebenenfalls den genauen Cursor. Nur vor einem aufgenommenen Autorenpräfix wird der nachweislich irrelevante Cursor normalisiert. Bei voller16-Einträge-Tabelle wird regulär neu berechnet, niemals eine Prüfung übersprungen oder ein ungefährer Treffer eingesetzt.

Kein Cache über Dispatches, tatsächliche MIDI-/Motivaufnahme oder Parameteränderungen hinweg. RAII stellt den vorherigen temporären Zeiger wieder her. Synchrone Vorschaukopien dürfen den Speicher eines anderen Generators nicht nutzen. Kein zusätzlicher Worker, keine Sperre, Heap-Allokation, Dateioperation, dauerhafte Zeitrepräsentation oder musikalische Verzögerung. Harmonie, Quellenvalidierung, Registerregeln und Autorisierung von Dissonanzen bleiben unverändert.

**Nicht geändert:** Morphing-Familien und Beziehungen, Harmonie-/Figurenkataloge, Auswahlgewichte, XYZ-Reaktion/Wechselraster, Rollenaktivität, Motive, Notenlängen, Velocity und CC-Ausdrucksmodell. Es gibt keine neuen Haltesperren, Totzonen oder kompensierenden Wahrscheinlichkeitsregeln.

## Vorher-/Nachher-Ergebnisse

Vollständige Mittel-/Median-/p95-/p99-/p99,9-/Maximum-/Überschreitungswerte pro Fall, Uhr und Version stehen in [BLOCK_METRICS.csv](results/BLOCK_METRICS.csv). Alle Rohdaten einschließlich der128 langsamsten musikalischen Zustände pro Lauf bleiben erhalten. [MEASUREMENTS.md](MEASUREMENTS.md) zeigt lesbare Tabellen; deren Gruppenperzentile sind ausdrücklich Mediane der Laufperzentile, keine gepoolten Perzentile. [analyze.py](analyze.py) erzeugt sie erneut.

### Windows, tatsächlicher optimierter Prozessor

| Profil | Gepaarte Fälle | Größtes Einzelblockmaximum vor → nach | Budgetüberschreitungen vor → nach |
|---|---:|---:|---:|
| Herrmann |64|6,994 →2,386ms|9.323 →10|
| Williams |64|9,705 →1,858ms|9.114 →16|
| Barry |6|4,306 →1,062ms|29 →0|
| CUSTOM |6|2,632 →1,091ms|24 →0|

Alle übrigen Kontrollprofile ohne Überschreitung in dieser Windows-Matrix. **Alle verbleibenden26 Überschreitungen liegen bei64Samples**. Herrmann: sämtliche10 beim ersten Callback. Williams:12 beim Einstieg,4 während der Wiedergabe um q37/39. Bei128–1024Samples wurden hier nach Korrektur keine Überschreitungen gemessen. Das ist ein Ergebnis dieser Eingaben auf diesem Runner, keine Garantie für andere Projekte oder CPUs. Gerade der Herrmann-Einstieg mit2,386ms verbraucht bei128/48kHz noch einen großen Teil des2,667ms-Gesamtbudgets.

Auch Thread-Zyklen bestätigen die Entlastung: Median der paarweisen Mittelwertquotienten nach/vor etwa0,65 für Herrmann und0,86 für Williams; p99,9-Quotienten etwa0,37 beziehungsweise0,89. Windows-CPU-Zeitquantisierung wurde nicht als scheinbare15,625ms-Regression ausgegeben.

### Linux und längere Wiedergabe

In der170-Fälle-Matrix sinken CPU-Budgetüberschreitungen bei Herrmann6.259→89 und Williams9.235→38; bei den24 längeren64-Takt-Vergleichen231→73 beziehungsweise288→6. Die Verbesserung ist nicht in jedem Kontrollprofil und jeder Einzelstatistik gleich groß: etwa Goldsmith/Morricone zeigen in einigen lokalen Fällen höhere Tailwerte, Windows bestätigt dort keine entsprechende Verschlechterung. Daraus wird keine globale Beschleunigung sämtlicher Pfade behauptet.

Seltene Linux-Maxima bleiben deutlich: Herrmann79,55→18,69ms in der Hauptmatrix und62,12→25,06ms in den längeren Läufen. CUSTOM enthält nach Korrektur einen einzelnen43,36ms-Wert, obwohl Mittel/Tail und Überschreitungszahl ansonsten deutlich sinken. Diese Werte wurden **nicht aussortiert**.

Gezielte Wiederholung identischer Eingaben:

- Herrmann18,69ms-Fall: zehn Wiederholungen, jeweilige Maxima1,51–3,14ms; derselbe Zeitpunkt nicht erneut auffällig.
- CUSTOM43,36ms-Fall: sechs Wiederholungen, Maxima0,782–1,050ms; identische MIDI-/CC-Digests.
- Herrmann25,06ms-Langlauf: sechs Wiederholungen, Maxima3,23–5,31ms an unterschiedlichen Stellen; identische Digests. Es bleiben damit auch ohne den großen Ausreißer relevante kleine-Puffer-Spitzen.

Rohdaten: `OUTLIER_RECHECK.jsonl` und `SECOND_OUTLIER_RECHECK.jsonl`. Die seltenen großen Werte sind nicht stabil an exakt demselben musikalischen Punkt reproduzierbar. Ihre konkrete Ursache ist damit **offen**, nicht als bloße externe Scheduling-Störung bewiesen. CPU-/Wallnähe ist ein Grund, sie weiterhin ernst zu nehmen.

## Musikalische Neutralität und technische Prüfung

- **1.215 exakte Note-on/off-/CC-Referenzen** gegen eingefrorenes ebc9dac, mit17-stelliger Ereigniszeit; alle unverändert. Alle acht Profile und gespeichertes CUSTOM-Feld, [LOCAL_CORE_REFERENCE.json](results/LOCAL_CORE_REFERENCE.json), [MIDI_CC_REFERENCE.json](results/MIDI_CC_REFERENCE.json).
- **384 gepaarte tatsächliche Pluginfälle** (170Linux +170Windows +24Langläufe): jeweils identischer vollständiger MIDI-/CC-Digest einschließlich zeitgestempelter MIDI-Bytes und STOP-Freigaben. Instrumentierte Vorher-/Nachher-Diagnosen ebenfalls identisch.
- Neue `PlanningQueryNeutrality`:96 Stil-/Tonartkontexte über alle zwölf Tonarten; Vergleich gespeicherter/ursprünglicher Berechnung, Settings-Isolation, kopierte Generatoren, Retirement und Generatorprozessierung unter Heap-Allokationswache. Der Testtext nennt historisch „processBlock“, tatsächlich prüft diese Wache den Generator; die separaten Prozessortests prüfen den echten Pluginpfad.
- Sieben gezielte lokale CTests bestanden: neue Abfrageprüfung, tatsächlicher Prozessor für Ownership, Rollenwiedereinstieg, Transport, M6-Morphing, Ausdruck und CC. [Protokoll](results/LOCAL_TARGETED.log), [JUnit](results/LOCAL_TARGETED.xml).
- Windows: gemeinsamer DEV-Prüfmeilenstein auf71d9673, Workflow47697338414 **erfolgreich abgeschlossen**. 68/68 native CTests ohne Fehler oder ausgelassene Tests, neun echte LIVE-Prüfgruppen, sieben Paketprüfer-Tests, pluginval Strictness8 bestanden. Heruntergeladenes Installations-ZIP zusätzlich auf CRC, Struktur, AMD64, Version und SHA-256 geprüft. Produkt-/Prüfquellbäume stimmen mit dem Buildcommit überein. Nachweise: [windows/VERIFICATION.json](windows/VERIFICATION.json), Download/Anleitung: [windows/README.md](windows/README.md).

Keine absichtliche musikalische Abweichung, daher keine neuen komponierten A/B-Hörstücke als vermeintlicher Performancebeleg. Die abgenommenen M6-Hörreferenzen bleiben unverändert; der reale DEV-Build ermöglicht denselben musikalischen Inhalt mit reduziertem Rechenaufwand zu prüfen.

## Studio-One-Prüfung und verbleibende Grenzen

Zum Vergleich denselben Projektzustand, dieselben Instrumente, Routing, Seeds, CC und Puffer verwenden. Zuerst Herrmann X17/Y30–37, UNRUHE0, AUTO, unbegrenzt; langsam kreisen, verweilen, dann hektisch im unteren Quadranten und über Materialgrenzen fahren. Anschließend Williams und die zuvor auffälligen eigenen Situationen bei UNRUHE50/100. Wiedergabestart separat von längerer Wiedergabe beurteilen. CUSTOM mit demselben eigenen gespeicherten Feld vergleichen. Samplerate/Puffer und Zeitpunkt jedes neuen Aussetzers notieren; ein Screenshot der durchschnittlichen CPU allein genügt nicht.

Es gibt keinen neuen Schalter. Der DEV-Build verändert die musikalische Bedienung nicht. Release4.0 wird nicht ersetzt. Zunächst den vom Anwender tatsächlich verwendeten Puffer testen;64Samples bewusst zusätzlich als Extremfall behandeln. Die aktuell noch unbekannten Studio-One-Einstellungen wurden erfragt, blockieren aber nicht die unabhängig durchgeführte Matrix.

Die Optimierung ist nachgewiesen musikalisch neutral und beseitigt einen wesentlichen Rechenengpass. **Eine vollständige technische Echtzeitgarantie ist nicht erreicht**: verbleibende64-Sample-Überschreitungen, sichtbare Startlast und vereinzelte lokale Spitzen sind ausdrücklich dokumentiert. Die Entscheidung, ob die praktische Regression im Anwenderprojekt ausreichend behoben ist, erfordert den erneuten Studio-One-Test. Bis dahin keine Fortsetzung von M6.2/M7 und keine Veröffentlichung.
