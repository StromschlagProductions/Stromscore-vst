# Start, Stop, Fortsetzen und musikalischer Neubeginn

Untersuchung vom 5. Dezember 2026. Produktreferenz: Windows-DEV `89c3a07`; lokaler Dokumentationsstand `2f39771` hat denselben Quell- und Katalogbaum. Ausschließlich Analyse, lokale Diagnoseprogramme und Dokumentation. Keine Produktänderung, kein neuer Plugin-Build, kein Push und keine Änderung am offiziellen Release.

**Nachtrag:** Die beiden hier dokumentierten Fehler sind inzwischen gezielt [korrigiert und getestet](TRANSPORT_RESTART_FIXES.md). Die weitergehende [Transportsemantik](TRANSPORT_SEMANTICS_DECISION.md) bleibt eine Entscheidungsvorlage. Die folgenden Originalmessungen beziehen sich weiterhin auf `89c3a07`.

## Erklärung für den Anwender

**STOP/PLAY ist derzeit keine vollständige musikalische Pause/Fortsetzung.** STOP beendet die klingenden MIDI-Noten. PLAY startet eine neue Szene und rekonstruiert mit `chase()` Musik für die vom Host gemeldete Projektposition. Motivgedächtnis, Wiederkehrplanung und die Erfahrung der automatischen Materialentwicklung beginnen dabei regulär neu. Ein bekannter ausgewählter harmonischer Gedanke kann erhalten bleiben; seine bisherige Aufführungsposition wird aber nicht einheitlich behandelt.

Die Szene und die Harmonie besitzen unterschiedliche Bezugspunkte: Die Szene beginnt am Taktanfang der neuen Startposition. Die normale harmonische Phrase ist überwiegend an den absoluten Phrasengrenzen des Projekts ausgerichtet. Deshalb bedeutet „neue Szene“ nicht „erster Akkord der Wendung“. Bei einem Start mitten in einer achtaktigen Phrase kann auch frisch ausgewähltes Material sofort in einem späteren Slot erklingen. Carpenter und Goldsmith können stattdessen einen bestehenden unabhängigen Harmoniezyklus behalten; HARMONIE HALTEN kann den alten harmonischen Eintrittszeitpunkt ebenfalls erhalten.

Ein unveränderter Wurf verhindert nicht jede Veränderung beim Wiederanlauf: Die vorherige Materialerfahrung entfällt, die neue Auswahl erfolgt für die aktuelle Projektphrase und die aktuellen Einstellungen. Das ist deterministisches Verhalten, kein heimliches Neuwürfeln. Es kann trotzdem eine andere Wendung als unmittelbar vor STOP entstehen.

**ZURÜCK ist eine Materialhistorie, keine Transport-Rückspulfunktion.** ALTERNATIVE und ZURÜCK wählen eine musikalische Interpretation. Sie stellen weder eine alte DAW-Position noch die gesamte damalige Motiv-/Sequencerentwicklung wieder her. HARMONIE HALTEN bindet die Akkordfolge und ihre Farben; es hält nicht nur einen Akkord an und definiert keinen neuen Anfang.

Der erste Akkord meint hier stets Slot 1 der konkreten Wendung. Er muss weder den Tonartgrundton als Grundton noch als Basston besitzen.

## Was der Host dem Plugin tatsächlich mitteilt

[`processBlock()`](../../../Source/PluginProcessor.cpp#L550) liest `isPlaying`, PPQ-Position, Tempo und Taktart. `Transport` enthält keinen „erster/zweiter STOP“-Befehl, keinen benannten Rücksprung zum Wiedergabeanfang und keine ausdrückliche musikalische Neustartabsicht. Die Transportposition ist eine absolute Anzahl Viertelnoten; PPQ 0 entspricht hier dem Projektanfang.

Ein zweiter STOP bei unveränderter Position ist vom weiteren Stillstand nicht unterscheidbar. Verschiebt Studio One dabei den Cursor, kann das Plugin die neue Position sehen. Ob der Cursor durch STOP, eine Taste, einen Mausklick oder einen Locator bewegt wurde, erfährt es nicht. Ein Loop wird ebenfalls als Positionsdiskontinuität behandelt; der Generator wertet keine gesonderten Loop-Absichten aus.

Zusätzlich kann ein Host `reset()`, `releaseResources()` oder `prepareToPlay()` aufrufen. Das hat stärkere Folgen als ein normales gestopptes Audioblock-Signal. **Es liegt hier keine native Studio-One-Aufzeichnung dieser Callbackfolge vor.** Die Untersuchung prüft die tatsächliche Plugin-Verarbeitung mit kontrollierten Hostinformationen und getrennt den Reset-Pfad; sie behauptet keine verifizierte Standardbelegung der STOP-Taste in Studio One. Liefert der Host überhaupt keinen gestoppten Block und keinen Reset, kann das Plugin eine dazwischenliegende kurze Unterbrechung nicht erkennen.

## Der derzeitige Ablauf im Code

### STOP

In [`Generator::process()`](../../../Source/ScoreEngine.h#L650) endet der gestoppte Pfad vor der regulären Planung:

- Alle aktiven Notenansprüche werden freigegeben; unabhängige Pedalansprüche und laufende Bassübergaben enden ebenfalls.
- Unvollständige Motivaufnahmen werden verworfen. Ein bereits fertiges Motiv kann bis zum nächsten PLAY noch im Speicher liegen.
- Eine noch nicht übernommene ALTERNATIVE wird abgebrochen, `running=false`, die sichtbare Akkordposition ungültig und die Szene als stehend markiert.
- Es findet keine neue Akkord- oder Phrasenauswahl statt.
- Aktuelle Wendung, `wendungTime`, `chordBase`, die gehaltene Harmonie, eine übernommene Interpretation und die CUSTOM-Identität werden dabei nicht pauschal gelöscht. Auch `previousSettings` wird im normalen Stoppzweig nicht fortgeschrieben.

Stil-/Genrewechsel und CUSTOM-Auflösung liegen allerdings **vor** diesem Rücksprung: Ein Stilwechsel kann bereits im Stillstand Material ungültig machen und abhängige Zustände löschen. Ein anderer CUSTOM-Punkt kann ebenfalls schon übernommen werden. Stopp ist somit kein einheitlicher vollständiger Reset und auch kein eingefrorener vollständiger Spielstand.

Der Prozessor sichert die physische Notenfreigabe zusätzlich über [`flushSounding()`](../../../Source/PluginProcessor.cpp#L725) ab. Die Akkord-/Wendungsanzeige wird ohne Vorhören im Stillstand absichtlich auf „nicht spielend“ gesetzt; einzelne interne zuletzt gehörte Grundtonwerte sind keine weiter klingenden Noten.

### PLAY und Positionssprung

[`process()` ab Zeile 692](../../../Source/ScoreEngine.h#L692) erkennt während laufender Wiedergabe einen Sprung gegenüber `lastPpqEnd` mit ungefähr einer Sampleposition Toleranz. Jedes PLAY nach beobachtetem STOP geht unabhängig von dieser Toleranz durch den Wiederanlauf-/Chase-Zweig.

Bei einem neuen PLAY werden unter anderem Materialerfahrung, Motivkatalog und Stimmenzustände, Sequencer, Bassphrase, Echo-/Figurengeschichte und harmonische Eintrittshistorie gelöscht. `sceneTime` wird auf den Taktanfang der neuen Position gesetzt. Voicing- und Ausdruckscaches werden neu begonnen; die Rollenaktivierung wird für den Einstieg frisch ausgewertet. Das ist der Grund, weshalb ein fertiges Motiv zwar direkt nach STOP noch lesbar sein kann, bei PLAY aber nicht als vollständiger pausierter Gedanke weiterläuft. CUSTOM kann anschließend gespeichertes Motivmaterial erneut einsäen.

Ein **warmer Sprung während der Wiedergabe** behält mehr musikalische Absichten und Vorgeschichte. Erst ein Ziel vor `sceneTime` setzt diese Szene weitgehend neu auf. Auch ein warmer Rücksprung innerhalb derselben Szene ist deshalb nicht gleichbedeutend mit STOP und neuem PLAY am gleichen Ziel.

[`chase()`](../../../Source/ScoreEngine.h#L3604) ruft `ensurePhrase()` und `locate()` auf, rekonstruiert gehaltene Träger und zum Zielzeitpunkt noch gültige Figuren. Dafür werden MIDI-Noten neu angeschlagen. Es wird keine vollständige vergangene Aufführung abgespielt. Die akzeptierte Einschränkung fehlender Vorgeschichte beim kalten Seek bleibt bestehen.

### Woher der Akkordslot kommt

[`ensurePhrase()`](../../../Source/ScoreEngine.h#L2149) setzt für den normalen neuen Phrasenplan `chordBase=0` und `wendungTime` auf den **absoluten** Phrasenanfang. [`locate()`](../../../Source/ScoreEngine.h#L2112) läuft von diesem Bezugspunkt über die notierten Akkorddauern bis zur aktuellen DAW-Position. `chordBase=0` allein bedeutet daher nicht, dass zu diesem Zeitpunkt Slot 1 gespielt wird.

Beispiel mit einer regulär eingegebenen eigenen Folge Dm–Fm–Am–Gm, jeweils ein Takt: Start bei PPQ 5,5 liegt im zweiten Takt der Folge und ergibt Fm, also Slot 2. Die Szene beginnt dagegen bei PPQ 4. Rückkehr auf PPQ 0 ergibt Dm, Slot 1. Das gilt im geprüften Fall sowohl mit als auch ohne HARMONIE HALTEN. „Eigene Folge“ ist dabei die vorhandene Akkordfolgenfunktion, nicht das CUSTOM-Feld.

Ausnahmen:

- Mit gültiger gehaltener Harmonie kehrt `ensurePhrase()` zurück, ohne den bisherigen Eintrittszeitpunkt neu zu setzen.
- Bei unabhängiger Harmonie kann die vorhandene Quelle noch vor ihrer vollständigen Zyklusgrenze weitergelten. Diese Entscheidung berücksichtigt bisher nicht ausreichend, ob ein neuer Start inzwischen **vor** diesem alten Eintritt liegt.
- Eine explizite Interpretation kann ihr Material behalten, wird beim Wiederanlauf aber gewöhnlich wieder an der absoluten Phrase platziert. Materialerhalt ist kein Erhalt ihrer letzten Aufführungsphase.
- Ein tatsächlicher Live-Materialwechsel kann über `harmonicEntranceOffset()` einen musikalisch begründeten Einstieg in ein schon etabliertes harmonisches Feld erhalten. Dessen Ergebnis `wendungTime/chordBase` kann bei späterem STOP teilweise bestehen bleiben.

Die eigentliche `harmonicEntries`-Historie ab [Zeile 2870](../../../Source/ScoreEngine.h#L2870) wird bei neuem PLAY gelöscht. Sie ist **nicht** die Ursache des nachgewiesenen alten Zukunftsankers. Der stammt aus `wendungTime` und den frühen Rückgaben in `ensurePhrase()`. Bei warmem Seek darf vorhandene passende historische Stimmführung weiterhin berücksichtigt werden.

## Übersicht der Bedienfälle

| Eingriff | Tatsächliches Verhalten |
|---|---|
| STOP, PLAY am selben Ort | Noten beendet; neue Szene/Chase. Weder vollständiges Resume noch garantierter Beginn der bisherigen Wendung. Material kann neu ausgewählt werden. |
| Zweiter STOP ohne Positions-/Resetänderung | Kein eigener musikalischer Befehl. Wiederholte gestoppte Blöcke erzeugten keine weiteren Note-ons/offs. |
| Zweiter STOP mit Cursor-Rücksprung | Folgendes PLAY benutzt die neue PPQ-Position. Die Bedeutung der Taste selbst wird nicht erkannt. |
| Zurück zum Projektanfang | Im normalen frischen Pfad Slot 1. Alte gehaltene/ unabhängige Eintrittsanker können dieses Ergebnis zeitlich verfälschen; siehe Fehler unten. |
| Zurück zum früheren Start mitten im Projekt | Erneute positionsbezogene Rekonstruktion. Das ist kein automatischer Slot-1-Befehl. Bei statischer Konfiguration oft reproduzierbar, aber kein universeller Erhalt der später ausgewählten Idee. |
| Cursor im Stillstand versetzen | Keine musikalische Zeitleiste wird hörbar vorab abgespielt. Chase erfolgt beim folgenden PLAY. |
| Sprung/Loop während PLAY | Aktive Ansprüche werden beendet und am Ziel rekonstruiert. Warme Vorgeschichte und teilweise Material-/Zyklusabsicht bleiben erhalten. |
| Stilwechsel im Stillstand | Stil-/Katalogbindung wird vor der Stopprückgabe aktualisiert und altes Material gegebenenfalls ungültig. Auswahl und Akkordslot entstehen beim nächsten PLAY. |
| Tonartwechsel im Stillstand | Hostparameter gilt beim nächsten PLAY. Katalogmaterial wird transponiert, absolute eigene Akkordgrundtöne bleiben gemäß vorhandener Funktion absolut. Kein automatischer Slot-1-Befehl. |
| XY/UNRUHE im Stillstand | Aktuelle Werte werden beim nächsten PLAY verwendet. Gewöhnlich neue positionsbezogene Auswahl; gehaltene Harmonie bleibt gebunden. Unabhängige Quellen können zunächst erhalten bleiben. |
| CUSTOM-Punkt-/Palettenwechsel im Stillstand | Ohne Hold kann die neue Identität vorab übernommen werden. Mit Hold bleibt die gehaltene aktive Idee. Ein leeres Feld ohne gebundene Idee bleibt absichtlich stumm. |
| ALTERNATIVE/ZURÜCK im Stillstand | Ohne Vorhören keine ausführbare Suche; Status „gestoppt“. Eine bereits übernommene Idee ist etwas anderes und kann beim folgenden PLAY erhalten bleiben. |
| ALTERNATIVE/ZURÜCK bei PLAY | Passendes Material wird geprüft und geplant übernommen. Bei identischer Harmonie kein verpflichtender harmonischer Neustart. ZURÜCK stellt keine frühere Transportposition wieder her. |
| Vorhören | Separater Generator ab eigener PPQ 0; nur interner Testklang, keine Notenausgabe an die Instrumentenspuren. Ausschalten/einschalten beginnt diese Vorschau neu. |
| Vorhören, dann DAW-Start | DAW-Generator übernimmt die Hostposition. Eine gültige explizite Interpretation kann übertragen werden, die Vorschauphase und ihre komplette Motivgeschichte werden nicht übertragen. |
| Host-Reset/Bypass/Neuinitialisierung | Stärkerer Reset als STOP; Alternative-Sitzung und Laufzeitzustände werden gelöscht. Gültiges explizites Material kann über die vorhandenen Zustandsansichten wieder eingesetzt werden. |
| Plugin-/Projektzustand neu laden | Parameter, CUSTOM-Bibliothek, gehaltenes Material und gegebenenfalls explizite Interpretation werden restauriert. Laufende Noten, Motivgeschichte, bisherige Aufführungsphase und ZURÜCK-Sitzungshistorie werden nicht als Spielstand gespeichert. |

## Nachgewiesene Befunde

### 1. STOP/PLAY verliert die aktuelle harmonische Aufführungsphase

Nach einer definierten Feldfahrt liegt bei Neutral Wendung **1017, Moll-Marsch**, bei PPQ 29,5167 noch in Slot 1, mit Eintritt bei PPQ 25. Ohne STOP läuft dieser Slot regulär weiter. STOP/PLAY am selben Ort behält in diesem Fall die ID, setzt den gewöhnlichen Bezug aber wieder auf PPQ 0: nun wird **Slot 4** gespielt. Williams kann zusätzlich die ID wechseln: im Engine-Fall von **40057, Slot 2**, auf **40056, Slot 7**.

Der echte Prozessor bestätigt die Neueinordnung beziehungsweise Neuauswahl; im statischen Barry-Prozessorfall wechselt bereits einfaches STOP/PLAY bei PPQ 13,5 vom Katalogindex 35/Slot 2 zu Index 7/Slot 1. Wurf und Benutzerparameter bleiben gleich. Eine neue Materialwahl nach Reset der automatischen Erfahrung ist nicht von sich aus ein Zufallsfehler. Sie erklärt aber, weshalb STOP für den Anwender derzeit keine verlässliche Pause derselben Idee ist.

### 2. Ein alter Eintritt kann nach Rücksprung in der Zukunft liegen

**Nachgewiesener relevanter Zeitfehler.** Nach der dokumentierten Feldfahrt, STOP und Rückkehr auf PPQ 0 bleibt der frühere Eintritt bei PPQ 20, 24 oder 25 erhalten. `locate()` kann damit einen Akkordanfang berechnen, der nach dem aktuellen Zeitpunkt liegt. Die notierte Dauer des ersten Akkords wird dadurch verfälscht. Ein warmer Rücksprung ohne STOP kann denselben Zustand erzeugen.

| Fall | Geerbter Eintritt | Notierte Dauer von Slot 1 | Tatsächliches Erreichen von Slot 2 nach Rückkehr auf 0, Engine-Messung |
|---|---:|---:|---:|
| Neutral 1017, Hold EIN | PPQ 25 | 2 Takte / 8 Viertel | PPQ 40 / nach 10 Takten |
| Williams 40057, Hold EIN | PPQ 20 | 2 Takte / 8 Viertel | PPQ 28 / nach 7 Takten |
| Carpenter 60033, Hold AUS | PPQ 24 | 2 Takte / 8 Viertel | PPQ 32 / nach 8 Takten |
| Goldsmith 90061, Hold AUS | PPQ 24 | 2 Takte / 8 Viertel | PPQ 32 / nach 8 Takten |

Gemeint ist der Eintritt in den zweiten **Katalogslot**, nicht die Behauptung, dass keinerlei andere Rolle oder harmonische Artikulation dazwischen stattfinden kann. Der Plugin-Prozessor bestätigt in denselben Rücksprungfällen, dass der zweite Slot auch nach zwei gespielten Takten noch nicht erreicht ist. Die vollständigen 40-Viertel-Verläufe und exakten internen Anker stehen im separaten Engine-Datensatz.

Ursachen: der Hold-Frührücksprung sowie die Ausnahme für `sourceHarmonyStrategy + independentHarmony` in `ensurePhrase()`, kombiniert mit nicht neu bezogenem `wendungTime`. Ein Projekt-/Host-Reset löscht diesen alten Laufzeitanker und kann deshalb einen weiteren hörbaren Unterschied gegenüber normalem STOP auslösen. Keine neue Ruhezone und kein Fehler der jüngsten musikalischen Öffnung sind hierfür erforderlich.

### 3. Alter nächster Akkordtyp beeinflusst den ersten Ausdruckswert

Im eingegrenzten Morricone-Fall **50014, EM-H014**, Start bei PPQ 5,5, danach Wiedergabe bis 21,5 und Rückkehr zu 5,5: Noten, Einsatzzeiten und Harmonie der ersten Viertelnote sind gleich. Der erste **CC1 auf Kanal 1** lautet jedoch beim kalten Start **41**, beim Wiederanlauf **51**. Das Beispiel verwendet die unveränderten direkten Engine-Diagnosebereiche; daraus werden keine Werte für den individuellen DAW-Kanalbereich abgeleitet.

`chase()` setzt zunächst aktuellen Akkord und Tonmaske und gibt bereits gehaltene Töne aus. Der kommende Akkordtyp `curNextType` stammt zu diesem Zeitpunkt noch aus dem vorherigen Durchlauf. `noteOn()` nutzt ihn für die Ausdrucksrichtung der Fläche. Erst `render()` aktualisiert den kommenden Akkord. Auch `Generator::reset()` setzt diesen einzelnen Cachewert derzeit nicht ausdrücklich zurück; der kalte Anfangswert einer neu konstruierten Instanz ist zudem noch keine Berechnung des tatsächlichen Folgeakkords. Ein isolierter Diagnoseeingriff nur in diesen Cache stellt den vollständigen ursprünglichen Ereignisausschnitt wieder her. **Dieser Eingriff gehört ausschließlich zum Diagnoseprogramm, nicht zum Plugin.** Die korrekte spätere Reparatur wäre, den tatsächlichen kommenden Kontext vor der ersten Ausgabe zu bestimmen; nicht pauschal Moll als kommenden Akkord einzusetzen.

### 4. Was nicht als Fehler nachgewiesen wurde

- Keine hängenden Noten und keine verletzte physische Note-on/off-Zuordnung in den geprüften vollständigen Processor-Szenarien.
- Keine weitere Note-on/off-Ausgabe bei unverändertem zweiten gestopptem Block.
- Keine zufällige Veränderung bei wiederholt identischem vollständigem Testablauf: beide Hauptmatrizen sind bei Wiederholung bytegleich.
- Keine reguläre externe MIDI-Notenausgabe des Vorhörgenerators. Alle acht Vorschauprüfungen erzeugen internen Klang, aber null externe Note-ons vor DAW-Start.
- Keine pauschale Wiederverwendung einer alten harmonischen Eintrittshistorie beim neuen PLAY: diese wird gelöscht. Der relevante alte Zeitanker ist davon zu unterscheiden.

## Ist ein eindeutiger Neustart schon vorhanden?

**Teilweise, aber nicht universell und nicht als verlässlicher Befehl „diese Idee jetzt wieder ab Slot 1“.**

- Frische Instanz beziehungsweise frischer Laufzeitzustand, unveränderter Wurf und Start auf Projektposition 0 ergeben den Anfang der dafür gewählten Wendung. Das ist keine Garantie für die zuletzt automatisch gehörte Wendung.
- MERKEN/CUSTOM oder HARMONIE HALTEN können das gewünschte harmonische Material binden. Sie sind keine Transport-Neustartbefehle und umgehen den nachgewiesenen alten Eintrittsanker nicht zuverlässig.
- Eine gespeicherte explizite Idee kann nach Neuinitialisierung beziehungsweise Zustandsladung von Position 0 beginnen. Das ist ein umständlicher Material-/Reset-Umweg, kein empfehlenswerter Ersatz für klares Transportverhalten.
- Vorhören AUS/EIN beginnt bei eigener Position 0, betrifft aber den internen Testklang. Der folgende DAW-Start verwendet wieder die DAW-Position.
- ALTERNATIVE, ZURÜCK und NEU WÜRFELN sind keine geeigneten Ersatzbefehle: sie betreffen Material beziehungsweise Auswahl, nicht ausschließlich dessen Anfang. Ein musikalischer Neubeginn sollte keinen neuen Wurf benötigen.

## Kleinste sinnvolle nächste Schritte – nur Vorschläge

1. **Zuerst die beiden konkreten Zustandsfehler isoliert korrigieren:** kein zukünftiger alter Eintrittsanker nach Neustart/Rücksprung; kommenden Akkordkontext vor der ersten Chase-Ausgabe korrekt aufbauen. Material-ID, Farben, lokale Bindungen und Sequencerregeln dabei erhalten. Gezielte Vorher-/Nachher-Prüfungen der hier gespeicherten Fälle reichen als erster Entwicklungsumfang; kein Architekturumbau.
2. **Danach die drei musikalischen Absichten bewusst festlegen:** PLAY an exakt der gestoppten Position ohne relevante Einstellungsänderung als Fortsetzung behandeln; Positionswechsel als Seek; einen eindeutig vereinbarten vorhandenen Rücksprung, etwa zum Projektanfang, als Neubeginn derselben gebundenen Idee verwenden. Die letzte Variante muss erst auf eine fachlich klare Bedienregel festgelegt werden und ist hier nicht implementiert.
3. Für eine Fortsetzung vorhandene gültige Motiv-/Zyklusabsichten nicht automatisch als neue Szene verwerfen. Physische Noten dürfen bei STOP selbstverständlich enden und beim Resume sicher rekonstruiert werden. Änderungen von Stil, Tonart, CUSTOM-Inhalt oder anderen wesentlichen Einstellungen müssen diese Fortsetzung gezielt neu bewerten.
4. Ein Neustart an **beliebiger unveränderter Projektposition** lässt sich nicht zuverlässig aus einem zusätzlichen STOP ableiten. Ohne vorhandenen unterscheidbaren Host-/Benutzerbefehl wären dafür zusätzliche Absichten nötig. Zunächst kein neuer Parameter und kein versteckter Tastenzähler.

Keine pauschale Rücknahme der musikalischen Öffnung, keine Erhöhung der Wechselhäufigkeit, keine neuen Materialerhaltungs- oder Kompensationsschichten. Eine Änderung der Stop-/Resume-Semantik sollte getrennt von den nachgewiesenen Zeit-/Cachefehlern hörbar verglichen werden.

## Reproduktion und Nachweise

4/4, D, 100 BPM, 48 kHz, nächste-Schlag-Wechsel, DICHTE 100 %, alle acht regulären Stile, Melodie und Motivfunktionen aktiviert, ohne Aufbau/Fahrt/begrenzte Szene, Wurf 7. Hauptpunkt X=.5/Y=.8/Z=.3; Bewegung sieben Abschnitte à vier Viertel mit X abwechselnd .1/.9 und Z 0/.4/.8. Keine erzwungenen Katalogindizes. Eingeschaltete CC-Ausgabe; echte Prozessorparameter und reale gespeicherte Acht-Punkte-CUSTOM-Palette aus Auftrag 08.

- [Engine-Matrix](transport-audit/engine.csv): 460 Zustandsbeobachtungen; normale Starts, Stopps, Wiederanlauf, Tonart-/XYZ-/Stilwechsel, Sprünge, Hold, gebundene Interpretation und eigene Akkordfolge. [Bytegleiche Wiederholung](transport-audit/engine-repeat.csv).
- [Lange Ankerverläufe](transport-audit/future.csv): acht gezielte 40-Viertel-Nachläufe mit und ohne Hold. Snapshot-Zeiten liegen jeweils einen Diagnoseblock nach dem beobachteten Slotwechsel; `chord_start` enthält dessen exakte 960-PPQ-Position.
- [Zusatzfälle](transport-audit/supplement.csv): Rückkehr zu einem ursprünglichen Start mitten im Projekt bei PPQ 5,5 sowie warme Rücksprünge nach Feldfahrt, alle acht Stile.
- [Echter Plugin-Prozessor](transport-audit/processor.csv): 480 Beobachtungen, davon 72 STOP/PLAY-Szenarien mit wiederholtem Stillstand, reale Alternative-/ZURÜCK-Anfragen, Zustandsladung, Vorhören, alte Anker und CUSTOM-Punkt-/Feldwechsel. [Bytegleiche Wiederholung](transport-audit/processor-repeat.csv). Beide Durchläufe enden ohne diagnostischen Besitzfehler; alle vollständigen Stopps werden auf offene Noten geprüft.
- Die CSV-Checkpointnamen `alternative-applied`/`back-applied` sind historische Harness-Bezeichnungen, **keine Erfolgsbehauptung**: maßgeblich sind Status und History. Innerhalb des begrenzten Fensters übernehmen sechs Stile eine Alternative, Carpenter wartet noch und wird beim Stop korrekt abgebrochen, Goldsmith findet hier keine geeignete Alternative. Der Test erzwingt keine Auswahl.
- [Ereignisgenauer CC-Fall](transport-audit/detail.csv) und [Cachebefund](transport-audit/detail.stderr). Der dritte Vergleich ist eine isolierte Diagnoseintervention an einer lokalen Generator-Kopie. Die produktive Quelle bleibt unverändert.
- Quellcode der Diagnoseprogramme und [Reproduktionshinweise](transport-audit/README.md) liegen daneben. Friend-Zugriff wird ausschließlich in temporären Headerkopien hergestellt; tatsächliche Produktionsregeln bleiben unverändert. Der Prozessorharness linkt die vorhandene lokale SharedCode-Bibliothek, nicht einen nachgebauten MIDI-Generator.

Dies ist eine gezielte Ursachenuntersuchung, keine erneute vollständige Windows-/Linux-/Sanitizer-Abnahme. Kein neuer Installationsbuild. Native Studio-One-Callbackaufzeichnungen wären nötig, um exakt zu bestimmen, welche Cursor-/Reset-Sequenz dessen einzelne STOP-Bedienungen im konkreten Projekt liefern.
