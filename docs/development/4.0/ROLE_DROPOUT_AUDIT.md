# Musikalische Aussetzer bei Materialübergaben

Stand: 4. Dezember 2026. Ausgang e407a07, Dokumentationsstand da11be8.
Arbeitsbranch `analysis/role-dropouts-e407a07`, Korrekturcommit **770b274**. Das veröffentlichte Release 4.0 wird nicht verändert.

## Ergebnis

Der Hörbefund hat eine nachweisbare technische Grundlage. Die harmonische Eintrittskorrektur e407a07 erlaubt einen Einstieg mitten in ein harmonisches Feld. Der gehaltene Standardverbraucher setzte jedoch weiterhin voraus, dass ein Materialneustart zugleich ein Akkordanfang ist. Diese Annahme war danach falsch. Alte Töne wurden beendet, der neue gehaltene Einsatz wurde nicht aufgerufen. Eine korrekte Note-on/off-Bilanz verbarg diese Lücke.

Die vorherige Abnahme der harmonischen Korrektur war dafür zu eng: Sie belegte harmonische Vielfalt, Zeitverhalten und Notensicherheit, aber keine durchgehende musikalische Übergabe jeder Rolle. Die hier ergänzten Messungen untersuchen deshalb tatsächliche klingende Intervalle, letzte/nächste Anschläge, Pausen und die Ausführung des eingehenden Verbrauchers.

Auf die ausdrückliche Auftragserweiterung des Anwenders wurden gleichartige Fehler auch außerhalb des konkreten CUSTOM-Falls gesucht und gezielt korrigiert. Es wurden weder Aktivitätswahrscheinlichkeiten erhöht noch neue Auffüllstimmen, Mindestquoten oder Kompensationsplaner eingeführt.

## Reproduzierter Anwenderfall

Rekonstruierte Palette aus tatsächlich automatisch ausgewähltem und gespieltem Material:

| Anwenderbezeichnung | Stabile ID |
|---|---:|
| JG-H-065, modaler Moll-Choral | 90065 |
| JW-H14, Tritonus-Mollwechsel | 40014 |
| JG-H-018 | 90018 |
| JG-H-074 | 90074 |
| JW-H10 | 40010 |

D, 4/4, 100 BPM, Dichte 100 %, Melodie/Motive/Legato aktiv, keine Fahrt und kein begrenztes Szenenende. CC1 und CC11 aktiv, je 60–127. Stich fester Trigger. Die Aufnahmen werden im normalen Generatorpfad gewonnen; keine Katalogindizes werden zur Laufzeit erzwungen. F-Zeilen dokumentieren sämtliche tatsächlich gespeicherten Material- und Rhythmusreferenzen.

Beim einzelnen Wechsel 90065 → 40014:

- Wunsch q17,5 = 10,5 s; tatsächliche Übernahme q18 = 10,8 s.
- LF ist aktiviert; der neue gehaltene Verbraucher wird trotzdem nicht aufgerufen.
- Erst q24 = 14,4 s erzeugt wieder LF-Note-ons: MIDI 59/68/75.
- Es entsteht eine unbeabsichtigte **3,6-s-Lücke**.
- Die isolierte Wiedereinstiegskorrektur erzeugt bereits bei q18 die vorgesehenen MIDI-Töne **62/69/77**; bei q24 folgen weiterhin 59/68/75.
- Der Bass spielt in genau dieser automatisch aufgenommenen Williams-Interpretation kurze KB-Impulse. In der ersten Zielpassage beträgt ihre klingende Zeit nur rund 12,5 %. Das ist eine rhythmische Figur, kein vollständig verlorener Basskanal. Vorzeitig unterdrückte alte KB-Impulse vor der Übernahme sind ein weiterer, separat korrigierter Sachverhalt.
- AR wartet nach der Übernahme 2,4 s, GS 3,6 s; gleichzeitig beginnt HM. Diese Fenster bleiben bei der isolierten Reparatur identisch. Sie wurden nicht pauschal als Aussetzer beseitigt.
- Tatsächlich erzeugte CC1/CC11 bleiben in diesem Durchlauf zwischen 60 und 127. Ein ungewolltes Nullsetzen erklärt diese konkrete Notenlücke nicht.

Die original gespeicherte Anwenderpalette liegt nicht vor. Gleiche Harmonienamen reichen für eine exakte Reproduktion nicht aus: gespeicherte Rhythmus-, Sequenz-, Motiv- und Ausführungsreferenzen, Seed und Koordinaten gehören ebenfalls dazu. Dafür wären die `.stromscore-field`-Datei und der Plugin-Preset/Projektzustand mit Routing, Oktaven, Tonumfängen und CC-Einstellungen erforderlich. Die Rekonstruktion beweist den Fehler, aber nicht jede Einzelheit des gehörten Projekts.

## Korrigierte Fehler und Grenzen der Korrektur

### 1. Gehaltener Wiedereinstieg mitten im Akkord

`ScoreEngine.h`: `prepareAt`, `render`, `sustained`.

Ein tatsächlicher Materialneustart löst jetzt auch zwischen Akkordanfängen den bestehenden gehaltenen Verbraucher aus. Dessen ursprüngliche Eignungsprüfungen bleiben maßgeblich: automatische/ausdrückliche Spielweise, Basslosigkeit, unabhängiger Pedalbesitz, Schicht-/Sequencerbesitz, Rhythmusvorlage, Aktivität, Register und Instrumentenfähigkeiten.

Es werden keine Töne nachträglich erfunden. Nur ein bisher ausgelassener Ausführungsaufruf wird nachgeholt. Unverändert überlebende physische Bassnoten werden bei einem reinen Figurenneustart verlängert, statt unnötig neu angeschlagen. Am regulären Akkordanfang gilt weiterhin die bisherige Artikulationsentscheidung.

### 2. Gleichartige Kontrollwechsel

`ScoreEngine.h`: `process`, `updateScene`, `releaseSilencedLayers`, `prepareAt`.

Der gemeinsame gehaltene Verbraucher wird auch bei folgenden bisher unvollständigen Übergaben wieder betreten:

- Rückkehr aus Mute/Solo ohne Szenenaufbau und ohne Trägheit.
- Kanalwechsel einer gehaltenen Rolle: alter Kanal erhält sein Note-off, der neue seinen gültigen Einsatz.
- Manuelle rhythmische Spielweise → gehaltene Spielweise.
- Profil-/Genrewechsel und Wechsel zwischen freier/eigener Harmonik während laufender Wiedergabe.
- Geänderter gehaltener Träger zwischen zwei CUSTOM-Interpretationen derselben Harmonik.

Eine kleine, blocklokale Rollenmaske übermittelt ausschließlich die erforderliche Wiedereinstiegsabsicht an den vorhandenen nominalen Planungsaufruf. Kein neuer Zeitgeber und keine dauerhafte Parallelplanung. Chase übernimmt bei Start/Seek selbst die Rekonstruktion; die Maske wird dort nicht zusätzlich ausgeführt.

Die bestehende Gleichheitsprüfung für erhaltene CUSTOM-Träger wird in `sameFavoriteCarrier` gemeinsam benutzt. Dadurch entscheiden Freigabe und Wiederaufnahme nach denselben Kriterien. Unveränderte Träger bleiben erhalten.

### 3. Vorzeitige Unterdrückung noch gültiger CUSTOM-Begleitung

`CustomIdentityAdapter.h`: `resolveFavoriteInput`; `ScoreEngine.h`: `noteOn`.

Bisher war der Standard-Retirementzeitpunkt bereits der Zeitpunkt des Wunsches. Wenn im gerade betrachteten musikalischen Zellfenster noch kein physischer Anschlag registriert war, blieb dieser frühe Standard bestehen. Damit konnte noch gültige Begleitung während der gesamten Wartezeit bis zum eingestellten Wechselraster unterdrückt werden – auch ohne tatsächlich erfolgte Materialübernahme.

Begleitrollen bleiben nun grundsätzlich bis zur vereinbarten Übernahme gültig. Die vorhandenen Regeln für tatsächlich betretene vollständige Zellen können sie weiterhin früher beenden. Für GS, HM und TU bleibt der vorsichtige Standard für einen neuen Vordergrundgedanken beziehungsweise Echo erhalten; laufende, passende Gedanken verwenden weiterhin ihre vorhandenen Fenster. Kein pauschales Entfernen der Retirement-Sperre.

Eine diagnostische vollständige Abschaltung dieser Sperre ist ausdrücklich **nicht** das Produktverhalten. Sie dient nur dem Ursachenvergleich.

## Rollenübergreifende Prüfung

| Ausgang/Pfad | Eintritt und Besitz | Ergebnis / Abgrenzung |
|---|---|---|
| LF, gehaltener Standard | `render` → `sustained` → `padChord` | Fehlender Zwischenakkord-Einstieg korrigiert; bestehende Gemeinsamtonbindung bleibt. |
| KF, rhythmischer Standard | `templateOnset` / `nextOnset` → `render` | Wiederaufnahme am nächsten eigenen Einsatz; keine zusätzlichen Schläge zwischen Musterpositionen. Vorzeitige CUSTOM-Sperre korrigiert. |
| LB, gehaltener Standard | `sustained`, `releaseHeld` | Gleiche Wiedereinstiegskorrektur; kein unnötiger Neuanschlag eines unveränderten Trägers. |
| KB, Rhythmus/Bassphrase | eigene Einsatzermittlung, `render`, `prepareBassPhrase` | Vollständige bestehende Figuren behalten ihre Noten und Pausen. CUSTOM-Wartefenster sperrt sie nicht grundlos vorzeitig. |
| Unabhängiges Pedal | `preparePedal` / `prepareSequencePedal` | Eigene Lebensdauer und explizite Dissonanzautorisierung; wird nicht durch den gehaltenen Fallback ersetzt. |
| AR | Stock-, Schicht- oder Sequencerverbraucher | Unterschiedliche Besitzer geprüft; keine globale Freigabe über ein Vordergrundfenster hinweg. Noch gültige Begleitung bis zum Wechsel geschützt. |
| TU | Akzente beziehungsweise `FigureEventPlan` | Ereignis-/Echocharakter bleibt; kein erzwungener Impuls beim Wiedereinschalten. |
| ST | Akzent-/Ereignispfad | Fester Trigger bleibt untransponiert; kein künstlicher Mindestanschlag. |
| GS | Motiv-/Linienpfad oder unabhängiger Sequencer | Eigener Einsatzplan; kein Auffüllen jeder Pause. Rollenfenster und Sequencerphase bleiben wirksam. |
| HM | Motiv-/Lead-Event-Pfad | Optional und koordiniert; Aktivierung allein erzwingt weiterhin keinen beliebigen Note-on. |
| Harmonie-Schichten | `renderLayers` → `prepareLayers` / `renderLayerHarmony` | Gehaltene Komponenten werden bereits bei nominalen Strukturaufrufen abgeglichen; kein zweiter Standardverbraucher beansprucht sie. |
| Transport | `chase`, `releaseAt`, Stop/Loop | Vorhandene Rekonstruktion und sichere Freigabe weiterverwenden; kein zusätzlicher Chase durch Kontrollmaske. |

Oktaven und Tonumfänge wurden als Eignungs- und Transportbedingungen mitgeprüft. Eine Änderung des Registers soll nicht pauschal eine noch absichtlich klingende Phrase neu starten. Ungültige Tonlagen werden weiterhin abgelehnt. Gemeinsame Kanäle behalten die bestehenden Ownership- und Eignungsregeln; diese wurden nicht zugunsten höherer Aktivität gelockert.

## Historische Einordnung

| Referenz | Bedeutung für den Vergleich |
|---|---|
| ce495783 | Früher 3.0-Kern, musikalische Vergleichsreferenz; nicht unverändert als Ersatz für den heutigen Funktionsumfang geeignet. |
| 26627c8 | Vor automatischer Materialentwicklung. |
| d09c358 | Nach automatischer Entwicklung/Bedienbereinigung. |
| 18e4438 | Früher CUSTOM-Produktionspfad. |
| 47ac36e | Vor Auftrag 15; sinnvoller zusätzlicher Hörvergleich für vorhandene moderne Funktionen. |
| 2d03a89 | Organische Materialübergaben aus Auftrag 15. |
| ba1a059 | Korrektur identischer Wendungsneuwahl, isolierter Schritt A. |
| e407a07 | Kontextueller harmonischer Eintritt, Schritt B; macht den fehlenden gehaltenen Wiedereinstieg im normalen Stilbetrieb deutlich sichtbar. |

Die Voraussetzung „Neustart nur am Akkordanfang“ ist älter als die Scheduler-Migration. Sie ist nicht durch eine neue allgemeine Zeitbasis repariert worden. CUSTOM-Übergaben und anschließend der kontextuelle Eintritt machten sie unzulässig. Eine pauschale Rücknahme der 960-PPQ-Zeitbasis würde die Ursache nicht gezielt beheben.

Frühere CUSTOM-Ausgaben mit höherer klingender Zeit sind nicht automatisch die richtige Referenz. Beispiel aus der vorhandenen identischen Vierpunktpalette: rasche Barry-Wünsche, 64 Takte, Seed 0, Schlagraster. Vor Auftrag 15 nur **eine** tatsächliche Übernahme, klingende Harmonie/Bass jeweils rund **95,3 %**; danach **238** Übernahmen, nur **24,2 %** klingende Harmonie/Bass. Allein die isolierte gehaltene Wiedereinstiegskorrektur erreicht bei denselben **238** Übernahmen rund **64,8 %**, längste Lücke 0,45 statt 1,65 s. Der alte Stand verdeckte einen Teil des Problems dadurch, dass er Wünsche nicht ausführte.

Ein weiterer historischer Unterschied betrifft Goldsmith: Die Ausnahme für einen bewegungsbedingten Harmoniewechsel an der Phrasengrenze wurde bereits in d20adcb eingeführt und betrifft auch Goldsmiths unabhängige Harmonik. In den breiteren Vergleichsfahrten ändern sich dadurch ab q32 ausgewählte Harmonien und geeignete Motive. Der gesunkene GS-Anteil ist deshalb nicht pauschal dem jüngsten Bass-/Flächenfehler zuzurechnen. Hier wurde keine musikalische Auswahlregel vorsorglich zurückgenommen.

## Tatsächlich klingende Ausgabe

`role-activity-audit/results/NORMAL_GATE_TABLE.md` enthält die vollständige Tabelle aller acht Stile. Je 64 Takte, identische schnelle Rechteckfahrt, drei Seeds 0/7/23, Median der physischen klingenden Zeit, CC für diesen historischen Kernvergleich aus.

Auszug e407a07 → Korrektur:

| Stil | Harmonie | Bass |
|---|---:|---:|
| Neutral | 60,7 → 82,1 % | 82,3 → 89,0 % |
| Barry | 30,6 → 51,7 % | 63,4 → 74,1 % |
| Williams | 62,8 → 77,2 % | 58,8 → 68,1 % |
| Carpenter | 65,2 → 100,0 % | 60,8 → 60,8 % |
| Pop/Rock | 43,3 → 67,8 % | 87,0 → 93,6 % |

Diese Zahlen sind **kein Abnahmeziel**. Eine gehaltene Schicht kann sinnvoll nahezu durchgehend klingen, ein rhythmischer Bass absichtlich kurze Gates besitzen. Detaillierte JSON-Dateien enthalten je Rolle Note-ons, initiale/interne/längste Stille, Zeitpunkt des letzten/nächsten Anschlags, Wiederaufnahmezeit und klingende Rollenbelegung vor/nach tatsächlichen Übernahmen.

Im rekonstruierenden Fünfpunkt-CUSTOM-Durchlauf bleiben **110 Übernahmen** erhalten. Die klingende Harmonie steigt von **58,2 auf 77,1 %**, ihre längste Lücke sinkt von **1,2 auf 0,45 s**. AR steigt von **25,9 auf 27,5 %**, seine längste Lücke sinkt von **7,2 auf 5,4 s**. Das ist keine neue Aktivitätsquote, sondern das Ergebnis wieder ausgeführter Begleitung und erhaltener gültiger Wartefenster.

Wichtig: Bei freier automatischer Entwicklung müssen nach einer Reparatur nicht alle späteren Rollenereignisse bytegleich bleiben. `DevelopmentAdapter.h::developmentHeard` registriert tatsächliche Flächenausgabe als hörbar gewordene Harmonik; `developmentPick` berücksichtigt diese Erfahrung. Wiederhergestellte Einsätze können deshalb später andere, weiterhin zulässige Entscheidungen erzeugen. Das ist im Datensatz bei Neutral, Carpenter und Pop/Rock sichtbar, einschließlich veränderter späterer AR-/GS-Anteile. Es wurde keine Auswahlformel, Profilgewichtung oder Koordinationsregel geändert. In den acht statischen Kontrollrenderings bleiben sämtliche MIDI-Ereignisse exakt gleich.

## Kritische Bewertung der Mechanismen

- **Behalten:** sichere physische Tonbindung, explizite Besitzverhältnisse, unabhängige Pedale, gemeinsame Zeitbasis, harmonische Eignungsprüfung. Ein fehlender Aufruf rechtfertigt nicht deren pauschale Entfernung.
- **Vereinfacht/korrigiert:** die zu frühe generelle Begleit-Retirementannahme. Der Wunsch ist noch kein vollzogener Materialwechsel.
- **Kontextgebunden sinnvoll:** phasentreue Sequencer. Eine neue Figur kann bis zu ihrem nächsten wirklichen Einsatz warten; das darf nicht als universeller Wiedereinstieg für eine gehaltene Rolle missbraucht werden. Es wurde kein pauschaler Phasenreset eingebaut.
- **Weiter kritisch:** `enterFavorite` setzt Motiv-/Wiederkehrzustände auch bei gleicher Harmonik weitreichend zurück. Wiederholte Wechsel zwischen verwandten gespeicherten Interpretationen können damit musikalische Gedanken neu beginnen. Der konkrete gleiche-Motiv-Vergleich ist archiviert. Eine pauschale Mitnahme wäre ebenfalls falsch, weil neue Motive, Quellkontexte und voneinander unabhängige Stimmen auseinandergehalten werden müssen. Hier ist eine gezielte Entscheidung pro tatsächlich identischem Material geeigneter als eine zusätzliche Überbrückungsschicht.
- **Weiter kritisch:** Die GS-/HM-Vordergrundlogik kann bei häufigen wirklichen Identitätswechseln absichtlich viele Pausen erzeugen. Das ist keine universelle verlorene Note, aber musikalisch eventuell zu restriktiv. Keine Wahrscheinlichkeiten wurden angehoben, keine Stille mit erfundenen Tönen gefüllt.
- **CUSTOM/JAM:** Beide verwenden denselben CUSTOM-Materialadapter; JAM ist keine zweite Kompositionsengine. Die zusätzlichen CUSTOM-Unruhezustände und gespeicherten Quellen unterscheiden sich aber vom normalen interpolierten Stilfeld. Ein kompletter Rollenwechsel zwischen zwei gespeicherten Texturen darf eine andere Wirkung haben als eine kleine Änderung in einem Stil. Die vorliegende Reparatur erhält diesen Unterschied.

Eine globale Rücknahme von Auftrag 15 wäre keine saubere Lösung: Sie würde auch die Nutzerreaktion und das Fertigspielen gültiger Zellen zurücknehmen. Zuerst sollten die wiederhergestellten Übergaben angehört werden. Erst danach ist zu entscheiden, ob insbesondere der Umfang des CUSTOM-Motivneustarts reduziert werden soll. Dafür wird kein neues allgemeines Planungssystem benötigt.

## Reproduktion und Hörmaterial

- `role-activity-audit/run.py`: finale 56 normale 64-Takt-Vergleiche und 19 rekonstruierte 32-Takt-CUSTOM-Fälle aus dem Arbeitsstand; Header-SHA256 und genaue Argumente in `FINAL_MANIFEST.json`.
- `activity.py`: physische Note-on/off-Paarung, klingende Intervalle und Rollenübergaben; kein Beobachteraufruf wählt Material oder mutiert Planer.
- `user_pair.cpp`: echte Quellaufnahmen, CC und zusätzliche rein lesende Plan-/Besitzbeobachtung.
- `prepare.py`: historische Offline-Kopien und ausdrücklich bezeichnete Diagnosevarianten; diese werden nicht als Produkt eingebaut.
- Historische Quellen/Argumente zusätzlich im bestehenden `response-audit/MANIFEST.json`. Wiederverwendete Rohdaten sind getrennt von neuen Renderings ausgewiesen.
- `results/MIDI_LISTENING.zip`: vier A/B-Paare, tatsächliche Ausgaben e407a07 gegen Korrektur; keine Synthese von Reparaturnoten im Export. Ein Paar behandelt den konkreten Goldsmith→Williams-Fall, ein weiteres das lange Wechselraster.

Sample-genaue MIDI-Ereignisse werden als SMF mit 960 PPQ geschrieben (maximal 0,5 Tick Rundung). Zustandsbeobachtung im Audit erfolgt alle 0,25 Viertelnoten; bei allgemeinen Tabellen kann der beobachtete Übernahmezeitpunkt deshalb um höchstens 0,15 s bei 100 BPM gerastert sein. Die gezielten Eintrittstests prüfen die exakten Ereigniszeitpunkte.

## Technische Prüfung und verbleibende Grenzen

Die fokussierte neue Suite prüft Mute/Solo, Kanal- und manuelle Musterwechsel für gehaltene Rollen in allen acht Stilen, jeweils mit/ohne Trägheit und identischen 127-/1024-Sample-Partitionen. Hinzu kommen alle 56 gerichteten Profilwechsel, derselbe Harmonieinhalt mit geänderter automatischer Fläche, der konkrete Goldsmith/Williams-Übergang, fortlaufende Begleitung vor einer ausstehenden Übernahme sowie der unveränderte gehaltene Träger bei einem reinen Figurenneustart. Stop, Neustart, Vor-/Rücksprung und Loop werden mit physischer Notenbuchführung geprüft. Keine Heap-Allokationen im geprüften Audiopfad.

Die neuen Verträge scheitern an e407a07 gezielt bei gleicher Harmonik/neuem Träger, Profilwechsel und unterdrückter wartender Begleitung; der unveränderte Träger ist dort bereits korrekt. Die Baseline-Fehlerausgaben sind in `BASELINE_CONTRACTS.json` festgehalten. Sie sind erwartete Reproduktionen, keine übergangenen Fehler des korrigierten Standes.

Der tatsächliche Plugin-Prozessor wird zusätzlich mit APVTS-Edits, Hosttransport und eingeschalteter CC-Ausgabe geprüft. Live-/Export-Gleichheit wird über den vorhandenen tatsächlichen Prozessor-/SMF-Test kontrolliert, nicht durch zwei gleiche Offline-Wrapper. Die endgültigen gezielten Testergebnisse stehen unter `role-activity-audit/results/TESTS.txt`: **8/8 bestanden**. Die acht erzeugten SMF-Hördateien wurden zusätzlich eingelesen und auf 960 PPQ sowie vollständige physische Notenfreigabe geprüft (`MIDI_READBACK.json`).

Keine allgemeine CI-, Windows- oder Sanitizer-Gesamtabnahme und kein neues Installationspaket in diesem Untersuchungsschritt. Die lokale Prozessor-Testanwendung ist kein neuer VST3-Hörtestbuild. Externe Library-Artikulation, CC-Klangwirkung und die originale Anwenderpalette sind dadurch nicht abschließend musikalisch abgenommen.

**Musikalische Bewertung:** Die ungewollten Lücken sind messbar kleiner und der spezifische fehlende Einsatz ist behoben. Ob die Gesamtheit wieder lebendig und spielerisch genug wirkt, entscheidet die praktische Hörabnahme. Die verbleibenden absichtlichen Rollenwechsel und Motivpausen werden nicht mit technischen Erfolgszahlen als musikalisch erledigt erklärt.
