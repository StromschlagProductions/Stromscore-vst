# STROMSCORE 4.0 – Auftrag 14: Organische Übergänge in Echtzeit

**Untersuchungsbasis:** `47ac36e`, `develop/stromscore-4.0`, Version4.0DEV. Ausschließlich Forschung, Produktionsrenderings und Umsetzungsempfehlung. **Keine Implementierung, kein neuer Build.**

## 1. Ergebnis und akzeptierte Grundlage

Auftrag13 wurde vom Anwender **grundsätzlich positiv musikalisch abgenommen**. CUSTOM/JAM, Materialidentitäten, zusätzliche Custom-Unruhe und die zuvor akzeptierte Ausdrucksgestaltung bilden die unveränderte Grundlage. Das ist keine exhaustive Abnahme jeder Parameterkombination. Diese Untersuchung widerruft nicht die positiven Ergebnisse.

Die Engine besitzt bereits mehrere brauchbare Übergangsverfahren. Insbesondere bleiben in normalen Harmonieübergängen tatsächlich gemeinsame MIDI-Noten liegen; Dark Synth besitzt eine begrenzte Bassübergabe; automatische Materialentwicklung kann geeignete Figuren behalten; Motiv- und Arpeggiofenster arbeiten koordiniert. Ein Neubau dieser Fähigkeiten wäre unnötig.

**Die zentrale Lücke liegt zwischen diesen Verfahren:** CUSTOM wartet auf den längsten bereits begonnenen Materialabschnitt und ersetzt danach bei unterschiedlicher Harmonie die gesamte physische Notenbasis. Das schützt vollständige Figuren, ist aber kein gemeinsamer musikalischer Übergangsplan. Die Einstellung WECHSEL wird in diesem Pfad nicht ausgewertet. Auch im normalen Feld können Bassübergabe, Harmonieentscheidung und selbständige Schichten verschiedenen Zeitregeln folgen.

Empfehlung ist deshalb ein **begrenztes gemeinsames Übergabepaket**: einen klaren metrischen Übernahmetermin mit vorhandenen Rollenplänen verbinden, geeignete tatsächlich klingende Träger weiterführen und nur die nötigen Bestandteile ablösen. Keine neue Harmonieengine, kein obligatorischer Übergangsakkord, keine zusätzliche Bedienung. Ein solcher Übergabeplan bleibt außerhalb der unveränderlichen gespeicherten Zielidentität.

## 2. Untersuchungsumfang und Nachweisgrenzen

### Reproduzierbare reale Ausgabe

- 18 musikalische Situationen × vier WECHSEL-Einstellungen =72 Renderings; dazu derselbe CUSTOM-Fall mit127 statt480Samples, Swing0,4 und Hauptmelodie EIN: **75 Renderings, jeweils24Takte, insgesamt1800Takte**.
- Aktueller unveränderter `stromscore::Generator`,48kHz,100BPM,4/4, Seed0, DICHTE100%, unbegrenzte Wiedergabe ohne Fahrt, Aufbau, Szenenlänge oder Endblende. Hauptmelodie standardmäßig AUS, vorhandene Motivschalter bleiben aktiv. Finale Stop-Freigabe nach57,6s ist nicht Teil der Übergangsbewertung.
- Gespeicherte CUSTOM-Spielarten entstehen durch **16Takte tatsächlich ausgeführter Musik** und `captureCustomIdentity()`. Keine erzwungenen Katalogindizes, keine manuell erfundenen favorisierten Figuren.
- Im normalen Feld werden echte Settings-XYZ-Änderungen eingegeben. CUSTOM bekommt tatsächlich gespeicherte Zielidentitäten an zwei beziehungsweise drei Feldadressen. Das ist ein Offline-Eingabehelfer am gemeinsamen Produktionskern, **kein erneuter Maus-/GUI-/Host-/LIVE-Test**.
- Zusätzlich fünf rein beobachtende Wiederholungen zur Zuordnung der Wartegründe. Die Beobachtung erfolgt auf einer Kopie des Generatorzustands; alle fünf geordneten Ereignisdateien bleiben bytegleich. Keine Produktänderung und kein neuer Performer.

Die normalen Ausgangs-/Zielkoordinaten und alle Eingaben sind im [Probequelltext](auftrag14/probe.cpp) und in den `requests`-/`material`-Spuren erhalten. Die 18Fälle decken alle acht Stile ab: Neutral, Barry, Herrmann, Williams, Morricone, Dark Synth, Goldsmith und Pop/Rock. Die Stichrolle bleibt fester Trigger. Dies ist eine repräsentative Übergangsuntersuchung, **keine Vollraster-Abnahme sämtlicher Vorlagen, Tonarten oder Taktarten**.

### Was gemessen wird

Zeitbasis der Rohdaten: absolute Samples und64-Bit-Musikticks mit960PPQ. Bei100BPM sind1Viertelnote(q)=0,6s und1Tick=30Samples. Der erste Wunsch entsteht bei **q17,5 /10,5s**, bewusst zwischen metrischen Grenzen. Zustände werden nach dem jeweiligen Prozessblock aufgenommen und mit dessen Anfang gekennzeichnet: außerhalb ausgerichteter Grenzen höchstens10ms Beobachtungsunsicherheit bei480Samples; Notenereignisse selbst besitzen exakte Samplepositionen. Die relevanten Beat-/Takttermine sind hier an Blockgrenzen ausgerichtet.

Bei CUSTOM sind Ziel-ID-Übernahme und Ende alter physischer Claims messbar. Im normalen Feld existiert dagegen kein entsprechender expliziter XYZ-„Zielauftrag“: eine kleine Bewegung kann absichtlich dieselbe Idee erhalten. Dort wird die **erste nachfolgende Harmonieänderung** ausgewiesen, nicht fälschlich eine zwingend durch den Wunsch verursachte Übernahme. Neue Noten aller neun Rollen müssen auch nach einer gültigen Übernahme nicht gleichzeitig einsetzen.

Der Beginn einer musikalischen Überleitung ist ein eigener Begriff. Der aktuelle CUSTOM-Pfad setzt bei der Anforderung Warte-/Auslaufgrenzen, besitzt aber keine gemeinsame hörbare Überleitungsphase. Eine Parameteränderung kann auch sofortige Ausdrucksänderungen hervorrufen. Ohne zusätzliches stationäres Gegenrendering jeder Situation darf der früheste zufällig folgende Note-on nicht als kausaler Übergangsbeginn ausgegeben werden. Beim Dark-Synth-Beispiel wird die konkrete Bassplanänderung dagegen ausdrücklich getrennt gemessen.

MIDI zeigt Tonhöhe, Einsatz, Dauer, Besitz und CC; nicht Sample-Hüllkurven, Klangfarbenfusion oder subjektive Geschlossenheit. **Kein akustischer Hörtest und keine erneute Live-/Exporter-Gleichheitsabnahme werden behauptet.** Die Forschungs-SMFs sind aus den tatsächlichen Generator-Ereignissen geschrieben, nicht aus einer neuen Exporter-Prüfung.

## 3. Vorhandener Produktionspfad – weiterverwenden statt ersetzen

| Fähigkeit / Code | Tatsächlich wirksam | Grenze für Auftrag14 |
|---|---|---|
| [MusicalTransition.h](../../../Source/MusicalTransition.h), `SequenceTransition`, `transitionBoundary()`; [SequenceAdapter.h](../../../Source/SequenceAdapter.h), `prepareBassTransition()` | Auftrag03: Auto-Bass kann kurze Zelle einschließlich Pause beenden, bei Dringlichkeit früher wechseln, geeignete lange Bassnote behalten, brauchbaren Phasenbezug übernehmen. Ein bestehender Termin wird nicht fortlaufend nach hinten verschoben. | Erster Verbraucher ist Dark-Synth-Auto-Bass; kein gemeinsamer Beschluss für LF/AR/GS/HM und nicht generell durch `s.change` begrenzt. |
| [MaterialDevelopment.h](../../../Source/MaterialDevelopment.h), [DevelopmentAdapter.h](../../../Source/DevelopmentAdapter.h) | Auftrag06A: Erfahrung tatsächlich gehörten Materials; Entwicklung innerhalb einer Idee, Beibehaltung geeigneter Figuren statt ständigem Neuwürfeln. | Keine gemeinsame Aus-/Eintrittsplanung über beliebige Favoriten und Komponistenwechsel. |
| [ScoreEngine.h](../../../Source/ScoreEngine.h), `ensurePhrase()`, `maybeSwitch()`, `isChangePoint()` (um2125–2200) | Normale Harmonieauswahl mit Hysterese, metrischer Wechselprüfung, selbständiger Phrasenentwicklung. Kleine XYZ-Bewegung muss keine neue Wendung erzwingen. | Sonderpfad unabhängiger langer Harmoniequellen und Phrasenprioritäten können die Reaktionszeit verändern; Rollen haben zusätzlich eigene Grenzen. |
| [CompositionCore.h](../../../Source/CompositionCore.h), `TransitionIntent`, `freeTransition()`, `placeTransition()`, `ResolutionIntent`; `ScoreEngine::allowsPassingHarmony()` | Auftrag06B: kontextuell geeignete funktionale Durchgänge, keine pauschale Dominante vor jedem Farbakkord. Geschützte Harmonik und explizite Bässe werden berücksichtigt. | Vorbereitung innerhalb der vorhandenen harmonischen Folge. Keine Erlaubnis, beliebige CUSTOM-Ziele über eine erfundene Dominante zu verbinden. |
| [VoiceLeading.h](../../../Source/VoiceLeading.h), `VoiceBinding`; `CompositionCore::planHarmony()`, `leadEntry()`; `ScoreEngine::prepareVoicingPlan()` / `padChord()` | Verbindliche und bevorzugte Gemeinsamtöne, aufgezeichnete tatsächlich erklungene Lage, Stimmführung, offene Register; bei langen Flächen Abgleich einzelner MIDI-Mitglieder und Fortsetzung passender Schlüssel. | Autorisierte Bindungen nur in passendem Kontext. Aufwendige Klänge nicht pauschal auf engste Lage minimieren. CUSTOM mit neuer harmonischer Identität nutzt diese Eintrittshistorie nicht durchgängig. |
| `ScoreEngine::releaseHeld()` (um2564), `rememberHarmonicEntry()` (um2799), unabhängiger Pedal-/Schicht-/Sequencerbesitz | Geeignete tatsächliche Flächentöne/Pedale und besondere Claims können normale Wechsel überstehen. Die physische Note wird nicht mit bloß gleicher Tonklasse verwechselt. | Gemeinsamer Ton im neuen Akkord ist nicht automatisch derselbe gehaltene MIDI-Schlüssel; Bassfunktion/Slash, Kanal, Register und Tonabsicht bleiben maßgeblich. |
| [CustomIdentityAdapter.h](../../../Source/CustomIdentityAdapter.h), `resolveFavoriteInput()` / `enterFavorite()` | Auftrag08/13: Zielmaterial bleibt unveränderlich; begonnene Figuren dürfen ausspielen; alte neue Zellen werden begrenzt. Gleiche Grundlage kann LF/LB samt Akkordphase erhalten. Rücknahme und jüngster Zielwunsch funktionieren. | Bei unterschiedlicher Grundlage `allNotesOff()` und neuer Eintritt. Vergleich verlangt gleiche Profil-/Quellen-/Signatur-/Akkorddaten. Eine musikalisch mögliche Gemeinsamtonbrücke über verschiedene Identitäten fehlt. |
| [DensityAdapter.h](../../../Source/DensityAdapter.h), `densityUse()` | Vollständige musikalische Einheiten statt zufälligem Notenlöschen. CUSTOM verwendet deren Enden zum Ausspielen. | Ein Dichte-Einheitenende ist **nicht automatisch der passende späteste Übergabetermin** bei einem neuen Live-Wunsch. Gemeinsame Gruppen können deutlich länger sein als aktuell klingende Noten. |
| [InterpretationAdapter.h](../../../Source/InterpretationAdapter.h), `applyInterpretation()` | ALTERNATIVE/ZURÜCK kann unveränderte Komponenten/Phasen erhalten und geänderte Teile harmonisch prüfen; vorhandene Eintrittsstimmführung nutzen. | Nicht blind für beliebige Favoriten wiederverwenden: deren Eigentum, Quellabsichten und Zielharmonik müssen erhalten bleiben. Gute Bausteine sind aber bereits vorhanden. |
| Motivkern, Wiederkehr-/Antwortplanung und Auto-Arp-Reservierungen im `ScoreEngine` | Harmonieangepasste Wiederkehr, Fragmente, unabhängige Stimmenzustände, explizite Antworten und Vordergrundfenster. | Kein globaler Abschlusssatz über zwei beliebige gespeicherte Stile. Ein Rohfragment ohne musikalische Eignung ist keine Überleitung. |
| `ScoreEngine::playArpeggio()` | Williams-Auto-Arp-Phrasierung, vollständige Figuren/Pausen; andere Stile dürfen kontinuierlich bleiben. Follow bestimmt Akkord- gegenüber Phrasenanker. | Neuer Akkord kann rhythmischen Phasenanker verändern. Ein universal taktweises Zurücksetzen unabhängiger Zyklen wäre musikalisch falsch. |
| [MusicalExpression.h](../../../Source/MusicalExpression.h) und Ausdrucksadapter | Auftrag12: reale quellenbezogene Gesten und Fortführung, keine Standardwelle für alle Rollen; gebundene Akkordmitglieder starten nicht je Akkord eine globale Einblendung. | Kein Audio-Crossfade zwischen unbekannten Instrumenten. Ein globales CC-Absenken würde keine fehlende harmonische Übergabe reparieren. Unverändert erhalten. |

Der [MasterplanC](MASTERPLAN.md) verlangt genau diese musikalische Kontinuität und zugleich keine unnötige Verzögerung drastischer Wünsche. Auftrag03 hat den konkreten Bassfall verbessert; Auftrag08 schützt ganze gespeicherte Figuren. Die heutige Lücke ist somit eine **Koordinations- und Zeitvertragslücke**, nicht fehlende musikalische Grundsubstanz.

Die tatsächliche Instrumentenfähigkeit bleibt eine Grenze: neun Ausgänge, Lang/Kurz für Harmonie/Bass, tonal geeignete AR/GS/HM, ST als fester Trigger. Extern geladener Patch, Release, Legato-Übergänge oder Sustain/Tremolo sind nicht bekannt. Ein vorhandener MIDI-Ausgang ist keine nachgewiesene Artikulationsfähigkeit.

## 4. Zeitliche Messergebnisse

### Normaler XYZ-Betrieb

Zeit vom Wunsch bis zur ersten folgenden Harmonie-ID-Änderung, Sekunden. Nächste Sollrastergrenze ab q17,5: Schlagq18=0,3s; Taktq20=1,5s; zweiTakteq24=3,9s; vierTakteq32=8,7s.

| Fall | Schlag | Takt | 2Takte | 4Takte |
|---|---:|---:|---:|---:|
| Neutral, kleine Bewegung | 8,7 | 8,7 | 8,7 | 8,7 |
| Neutral, starker Kontrast | 0,3 | 1,5 | 3,9 | 8,7 |
| Barry, ruhig→bewegt | 0,3 | 1,5 | 3,9 | 8,7 |
| Herrmann, ruhig→angespannt | 0,3 | 1,5 | 3,9 | 8,7 |
| Williams, ruhig→bewegt | 0,3 | 1,5 | 3,9 | 8,7 |
| Morricone, dunkel→hell | 0,3 | 1,5 | 3,9 | 8,7 |
| Goldsmith, ruhig→bewegt | 0,3 | 1,5 | 3,9 | 8,7 |
| Pop/Rock, deutliche Änderung | 0,3 | 1,5 | 3,9 | 8,7 |
| Dark Synth, gehalten→nervös | 0,3 | 1,5 | 3,9 | **18,3** |

Neutral klein ist **kein nachgewiesener Latenzfehler**: die aktuelle Idee bleibt zunächst geeignet; spätere autonome Entwicklung darf sie ändern. WECHSEL bedeutet dort keine Pflicht, nach jeder kleinen Mausbewegung eine andere Harmonie zu erzwingen.

Dark Synth ist anders: Bei vierTakten wechselt die Basssequenz bereits **q18**, die erste neue Harmonie aber erst **q48 /28,8s**. Die alte Quelle61035 enthält zwei16taktige Akkorde und besitzt unabhängige Harmoniedauer. `ensurePhrase()` lässt sie deshalb an q32 bestehen; `maybeSwitch()` schließt zugleich den nominellen Phrasenanfang aus. Der nächste passende Vier-Takt-Punkt außerhalb dieses Phrasenanfangs ist q48. Dies ist eine konkrete Prioritätskollision der Zeitregeln, keine Behauptung eines Scheduler-Jitters. Die Bassübergabe und die spätere harmonische Auswahl sind getrennte Vorgänge. Nicht pauschal lange Quellen kürzen oder ganze unabhängige Zyklen auf8Takte zurücksetzen.

### CUSTOM / CUSTOM JAM

| Fall | Schlag | Takt | 2Takte | 4Takte | Übernahme |
|---|---:|---:|---:|---:|---|
| Barry→Herrmann | **8,7** | **8,7** | **8,7** | **8,7** | q32 |
| Williams→Goldsmith | **3,9** | **3,9** | **3,9** | **3,9** | q24 |
| Getragene Spielart→Dark Synth | **3,9** | **3,9** | **3,9** | **3,9** | q24 |
| Dramatischer Williams→ruhiger Neutral | **3,9** | **3,9** | **3,9** | **3,9** | q24 |

Alle neun untersuchten CUSTOM-Szenarien einschließlich Kontrollen und Richtungswechseln liefern über die vier Rasterstellungen jeweils **identische vollständige Ereignisdateien**. `resolveFavoriteInput()` liest `s.change` nicht. Die Tabellen sind damit keine bloßen statistischen Zufälle.

Die aktuelle Warteformel ist: Maximum aus bereits klingenden GS/HM-Gateenden, **tatsächlich betretenen** Dichte-/Figureneinheiten und gestarteter Motivwiederkehr, anschließend Aufrundung auf den nächsten Takt. Sie schützt Gehörtes, besitzt aber kein zur Benutzerwahl passendes Höchstbudget. [Zusatzbeobachtung](auftrag14/validation/unit_recheck/RESULT.json):

| Fall | Entscheidende schon begonnene Einheit | Andere reale Grenze | Ergebnis |
|---|---|---|---|
| Barry→Herrmann | GS q16–32 | aktueller GS-Ton endet q23,25; kein aktiver Wiederkehrplan | q32, nicht durch komplettes Motiv bedingt |
| Derselbe Fall mit HM EIN | HM q16–24 | aktueller HM-Ton endet q18 | q24; andere Rollenverteilung, nicht „mehr Stimmen = längere Wartezeit“ |
| Williams→Goldsmith | KF q16–24 | GS-Gate bis q18,25 | q24 |
| Getragen→Dark Synth | GS q16–24 | GS-Gate bis q19,25 | q24 |
| Drama→Ruhe | KB q16–24 | GS-Gate bis q18,25 | q24 |

Die Wartezeit ist nicht notwendig Vollstille: Barry→Herrmann besitzt durchgehend LF. Williams→Goldsmith hat im Wartefenster keine LF, aber andere Rollen. Die größte **gemeinsame MIDI-Gate-Stille** beträgt in diesen vier Fällen0/0/0,6/0,15s. Das kann eine zulässige Atempause sein; externe Sample-Releases sind nicht gemessen. Aus LF-Stille allein darf kein Gesamtloch behauptet werden. Vollständige Werte: [WAIT_GATES.json](auftrag14/validation/WAIT_GATES.json).

### Rücknahme und schnelle Bewegungen – erhalten

Die Rückkehr zur aktiven Identität verwirft den wartenden Wechsel. Bei A→B→A→B→A wird kein überholtesB nachgeholt. Beim Drei-Regionen-Fall wird zuletzt angezieltes Williams bei q24 übernommen; das zuvor gewünschte Herrmann wird nicht verspätet dazwischengeschaltet. Letzter Wunschq21, Übernahmeq24:1,8s. HARMONIE HALTEN verhindert den CUSTOM-Wechsel absichtlich. Zwei Adressen mit identischer Material-ID erzeugen keine künstliche Neuinitialisierung.

Diese positiven Eigenschaften dürfen durch eine neue musikalische Vorbereitung **nicht** verloren gehen. Schon hörbar gemachte Überleitungstöne lassen sich bei einer Umkehr jedoch nicht rückwirkend unspielen; auch das ist eine Echtzeitgrenze.

## 5. Konkrete Noten, Bindungen und hörbare Risiken

MIDI60=C4, TranspositionbasisC, tatsächlicher Tonvorrat am jeweiligen Messzeitpunkt. Kein Rückschluss allein aus dem Namen der Wendung.

| Situation | LF unmittelbar vorher → danach | Tatsächliche Verbindung |
|---|---|---|
| Normal Morricone, q18 | B5/C5/E4/A5 → B4/E4/A5/C#6 | **E4 und A5 ohne OFF+ON gehalten**, außerdem GS E5. LB A3 wird neu angeschlagen. Ein funktionierender gemeinsamer Träger ist bereits vorhanden. |
| Normal Dark Synth, q18 | D4/A3/E4 → A3/C4/E4 | **A3/E4 und LB A1 gehalten**. Nur unpassende Mitglieder wechseln. Klangkontrast entsteht ohne globales Abreißen. |
| CUSTOM Barry→Herrmann, q32 | F3/E5/A4/C4 → A4/F#5/Eb5/C5 | Gemeinsamer physischer LF-Ton **A4 wird OFF+ON neu angeschlagen**; kein alter Claim bleibt. C ist nur gemeinsame Tonklasse in verschiedener Oktave. |
| Derselbe CUSTOM-Fall, HM EIN, q24 | F3/E5/A4/C4 → Bb4/G5/E5/C#5 | Gemeinsamer LF-Ton **E5 wird OFF+ON neu angeschlagen**. Vier alte LF-Claims hatten noch8q nominelle Restdauer. |

Die CUSTOM-Quellidentitäten lauten im ersten Fall30007 JB-H07→70021 HE-H21. Diese IDs geben die gespeicherten Quellen an; die reale Lage am Wechsel kann durch Transposition, Akkordphase und vorherige Stimmführung anders als die erste Akkordzeile aussehen. Williams→Goldsmith verwendet40038→90018. Der Dark-Synth-Vergleich verwendet61035→61058 beim Schlagraster und61035→61062 beim Vier-Takt-Raster. Ein späterer Zeitpunkt kann aufgrund normaler Auswahlentwicklung auch eine andere neue Quelle ergeben.

Der bei CUSTOM gefundene Neuanschlag ist ein **konkretes Verbesserungspotenzial**, aber noch kein Beweis eines störenden Höreindrucks bei jedem Patch. Er entsteht durch das globale Freigeben bei ungleicher harmonischer Identität, nicht durch fehlende Gemeinsamtonberechnung im allgemeinen Voice-Leading-Solver. Ein gehaltener Ton muss an seinem bisherigen Kanal und in seinem bisherigen Register gültig sein; die neue Zielvoicierung darf nicht beliebig verbogen werden, nur um einen Gleichstand zu erzwingen.

Vor nominellem Claimende entfernte Noten sind nicht automatisch Fehler: Bei normalem Dark Synth wird der alte LF-TonD4 vor seinem langen ursprünglichen Ende entfernt, weil er in der neuen Harmonie nicht mehr als gebundener Ton vorgesehen ist. Diese notwendige harmonische Ablösung ist von unnötigem Neuanschlag desselben gültigen Tons zu trennen.

### Rhythmik und Melodik

Die Rohdaten zeichnen auch AR-/KB-/GS-Ursprung, vollständigen Zyklus und Phase auf. Im normalen Dark-Synth-Schlagfall liegt der alte8q-Zyklus bei der Übernahme in Phase2q. Ein gewünschter Harmonie-/Dringlichkeitswechsel darf also mitten in einer Zelle eintreten. Daraus folgt nicht, dass jede Figur falsch abgebrochen wird: der vorhandene Basspfad prüft Fortsetzbarkeit und übernimmt nötigenfalls einen geeigneten Einstieg. Ein gemeinsames Rollenbudget fehlt aber weiterhin.

CUSTOM schützt vorhandene Einheiten stärker und schaltet anschließend mehrere Quellen gemeinsam um. Dadurch fehlen je nach Fall ein fortgeführter Puls oder eine rollenspezifische Staffelung. Der Melodie-EIN-Vergleich zeigt außerdem, dass sich die Wartequelle mit der tatsächlichen Rollenplanung ändert. Man darf diese Wartezeit nicht pauschal mit „Motiv muss ausspielen“ begründen.

Vollständige konkrete Note-on-Folgen mit Rhythmusposition, Velocity, Ton und Dauer für zwölf ausgewählte Situationen: [EXAMPLES.md](auftrag14/validation/EXAMPLES.md), [NOTE_EXAMPLES.json](auftrag14/validation/NOTE_EXAMPLES.json). Die Daten enthalten auch bewusste Rollenpausen. Beispielketten sind echte Ausgabe, keine zur Demonstration neu komponierten Übergänge.

### Ausdruck und orchestrale Wirkung

Gemeinsame MIDI-Noten und eine zusammenhängende CC-Geste können einen überzeugenden Träger bilden. Die [zusammenhängenden Übergangszeitfenster](auftrag14/validation/TRANSITION_TIMELINES.pdf) zeigen LF/LB, alle Rollengates und CC1/CC11 auf LF-Kanal1; die kompletten24Takte liegen zusätzlich als Ereignisspuren vor. Es wurde **keine** neue Kurve berechnet oder der akzeptierte Ausdruckspfad optimiert. Unterschiedliche Kanäle können unterschiedlich reagieren; ein einziger Kanalfader kann nicht jedes Akkordmitglied unabhängig formen.

Ein konkreter Unterschied ist messbar: Bei normalem Morricone werden im ersten halben Sekundenfenster nach der gebundenen Übernahme keine neuen LF-CC1/CC11-Werte gesendet; die vorhandenen Zustände bleiben bestehen. Bei CUSTOM Barry→Herrmann folgen dagegen auf LF-CC1=47 beziehungsweise CC11=127 unmittelbar42/120 und im nächsten halben Sekundenfenster Minima26/50. Die komplette Kurve steht im PDF, nicht nur diese Stützwerte. Das ist **kein expliziter Controller-Reset** durch `allNotesOff()`, sondern tatsächlich ausgegebene Ausdrucksgestaltung beim neuen Noteneintritt. Ihr akustischer Effekt ist patchabhängig. Ein zukünftiger gebundener Besitzwechsel sollte daher auch den gültigen Gestenbezug bewahren, statt die akzeptierte Ausdrucksautomatik pauschal zu ändern.

Aus dem MIDI allein ist kein Sustain→Tremolo-Wechsel belegbar. Zwei getrennte Ausgänge können den gleichen Instrumentalcharakter besitzen oder völlig verschiedene Patches. Die spätere Artikulations-/Keyswitch-Aufgabe muss deklarierte Fähigkeiten, Rollenbesitz und externe Patchbelegung berücksichtigen. Sie ist keine Voraussetzung, die hier schon nachgewiesenen Neuanschläge und Wartezeiten zu verbessern.

## 6. Musikalische Forschung – konkrete nutzbare Verfahren

Die ausführliche Evidenz- und Quellenliste steht in [SOURCES.md](auftrag14/SOURCES.md). Archivierte Vorlagen sind neue Modellkompositionen, sofern nicht ausdrücklich als Werkbefund belegt; keine Behauptung neuer Filmtranskriptionen oder eigener akustischer Analyse der referenzierten Filmmusik.

| Forschung | Konkreter Übergangsgedanke | Verwendung / Grenze in STROMSCORE |
|---|---|---|
| Williams JW-T01/T05/T06/T08–T10 | Pedal oder Motivkontur bewahren, Harmonie und rhythmische Bewegung darum ändern; starke Zielkontraste zulassen | Original-/Reprisenkern und vorhandene Pedale/Antwortfenster nutzen. Achtaktige Modellübergänge nicht als Mindestwartezeit behandeln. Kein obligatorischer heroischer Kadenzschluss. |
| Barry, kurze Motive/Pedal/Ostinato; warme wie dunkle Säule | Unverwechselbarer Kopf oder gehaltene Farbe kann bleiben, während Puls, Bass oder Außenstimme wechseln | The-Black-Hole-Motorik darf bestehen; nicht jedes Barry-Ziel zur statischen Fläche machen. Der bestehende Barry-Rhythmus bleibt vielfältig. |
| Goldsmith G1–G12 | Exakte chromatische Stimmverbindung oder bewusster Nicht-Gemeinsamton-Kontrast; unterschiedliche Pedallagen | Dm→F#m: A bleibt, zwei Stimmen gehen Halbton. Keine falsche Universalregel „Tritonusakkorde teilen Töne“; tatsächliche Qualitäten und Tonvorräte prüfen. |
| Herrmann HE-T07/T08/T11/T13 | Rollenwanderung, Synchronisierung/Verschmelzung, gezielter Bruch mit Reprise, spätere Entflechtung | Getrennte Polychord-Komponenten und geschützte Dissonanzen erhalten. Gemeinsamer Puls oder Register kann verbinden, ohne dissonanten Klang funktional zu „korrigieren“. |
| Morricone, add9/plagale Bindung, EM-S052 | Liegeton bekommt neue harmonische Funktion; Außenstimmen und Bass bewegen sich, Einsätze dürfen gestaffelt sein | Bereits vorhandene `VoiceBinding` und Claims nutzen. EM-S052 ist ausdrücklich kein Lolita-Zitat. Ein Bindeton kann allein genügen; kein Zusatzmotiv nötig. |
| Carpenter F1–F9, S1–S8 | Stasis, Rotation, Atmung, Wanderung, Umfärbung, Ereignisfeld, Blockverschiebung, Reduktion/Reprise | Zyklusidentität und mechanischer Puls dürfen länger bleiben. Ein elektronischer Übergang braucht weder obligatorischen Taktreset noch obligatorische Pause/Crescendo. |

Die zusätzliche Fachlektüre ergänzt zwei wichtige Grenzen: Verbindungen können über mehrere wahrnehmungsrelevante Eigenschaften entstehen, aber ein beabsichtigter filmischer Kontrast ist nicht automatisch schlechter als möglichst kleine Tonbewegung. Belkins Lehrtexte und Lehmans konkrete Hollywood-Analysen liefern hierfür unterschiedliche Perspektiven. Phillips beschreibt anhand eigener interaktiver Kompositionen sowohl bewusst segmentierte als auch nahtlose Zielsetzungen. Die Quellenaussagen und unsere Softwareableitung sind in [SOURCES.md](auftrag14/SOURCES.md) getrennt und direkt verlinkt.

Ein fachlicher Detailfehler im Archiv wurde nur dokumentiert: JW-T05 Fmaj7→Fm6 verändert **zwei** Töne, nicht einen. F/C bleiben; A→Ab und E→D. Keine Originaldatei oder Musikdefinition wurde verändert. Das verdeutlicht, warum auch eine kanonische Bibliothek musikalisch geprüft und nicht allein anhand ihrer Beschreibung in eine Übergangsregel übersetzt werden darf.

## 7. Empfohlenes begrenztes Umsetzungskonzept

**Dies ist ein Vorschlag zur gemeinsamen Festlegung des Folgeauftrags, keine bereits implementierte Funktion und keine ungefragt getroffene neue Bedienentscheidung.**

### Ein gemeinsamer Beschluss, vorhandene Ausführer

Die bestehende Übergabeabsicht um einen kleinen Wertplan für die vorhandenen Rollen ergänzen. Er hält Anfragezeit, gültigen Zielbezug, vorgesehenen metrischen Termin, Quellclaims/-zellen und je Rolle eine begrenzte Entscheidung: **behalten, passend beenden, ablösen oder später innerhalb des Budgets ergänzen**. Tonwahl, Motivtransformer, Sequencer, harmonischer Solver und MIDI-Ownership bleiben ihre bisherigen Ausführer. Kein zusätzlicher Performer und keine neue Engine pro Stil.

Nicht jede Rolle muss einen eigenen dekorativen Übergang erzeugen. Ein geeigneter tatsächlich klingender gemeinsamer Ton oder Puls kann die gesamte Brücke tragen. Alle anderen Rollen können schlicht geordnet abgeben oder pausieren. Ein zentraler Plan entscheidet dabei, welche Eigenschaft die Kontinuität trägt und welche den Kontrast vermittelt.

### Vorgeschlagener Zeitvertrag

Vier Zeitpunkte ausdrücklich unterscheiden:

1. **Anfrage:** tatsächliche neue Anwenderabsicht; keine Vorbereitung vor diesem Zeitpunkt erfinden.
2. **Beginn:** erste hörbare, vom Plan verursachte Verbindung oder Ablösung. Darf nach Anfrage und vor Zieltermin liegen; muss nicht durch eine zusätzliche Note markiert werden.
3. **Zielübernahme:** neue harmonische/materialbezogene Entscheidung gilt am gewählten nächsten metrischen Termin. „Zwei/vierTakte“ als vorhandene absolute Rasterpunkte, nicht erneut zwei/vierTakte nach jeder Mausbewegung addieren.
4. **Nachklang:** kompatibel übernommener Ton oder externer Sample-Release. Eine in das Ziel übertragene gültige gehaltene Note ist kein verspätet weiterlaufendes altes Motiv. Externe Releasezeit kann STROMSCORE nicht garantieren.

Für CUSTOM soll die Wahl WECHSEL damit tatsächlich das Übernahmebudget bestimmen. Für normale XYZ-Bewegung bleibt Hysterese legitim: kein ungeeignetes neues Material nur deshalb wählen, weil eine Frist abläuft. Wenn aber eine neue harmonische Entscheidung erforderlich ist, darf eine lange Quelle den vorgesehenen Punkt nicht widersprüchlich blockieren. „Nächster Schlag“ bedeutet die vorhandene metrische Gruppe; in zusammengesetzten Taktarten ist das nicht automatisch eine Viertelnote.

Begonnene sehr lange Figuren dürfen das gewählte Budget nicht beliebig verlängern. Zunächst vorhandene sichere Teilgrenzen oder eine geeignete Schluss-/Kopffigur verwenden, andernfalls musikalisch klar beenden. **Keine neue allgemeine Langphrasengrammatik** dafür bauen. Es kann legitim sein, bei einem drastischen Wunsch früher zu unterbrechen; die bisherige Figur muss nicht um jeden Preis zu Ende laufen.

### Kleine Strategiemenge, kontextuell ausgewählt

| Situation | Bevorzugte vorhandene Mittel | Kein Automatismus |
|---|---|---|
| Kleine Entwicklung | Geeignete Quelle, Phase und gehaltene Claims behalten; nur wechselnde Mitglieder neu führen | Nicht jede Bewegung erzeugt neue Harmonie oder zusätzliche Note. |
| Verwandte harmonische Lage | Tatsächlicher gemeinsamer Ton, weiche Außenstimmen, ggf. sichere Bassfortführung | Gemeinsame Tonklasse allein genügt nicht. Verbindliche Bass-/Tonabsichten und Oktavlage bleiben gültig. |
| Rhythmischer Wechsel | Metrischen Träger erhalten; eine passende alte Teilzelle schließen, neuen vollständigen Kopf beginnen; andere Rolle kann Bewegung übernehmen | Keine globale Sperre AR bei Bass; unabhängige Zyklen nicht pauschal neu starten. |
| Vordergrundgedanke läuft | Vorhandene harmonisch geeignete Schluss-/Fragmentmöglichkeit innerhalb des Budgets nutzen; Antwortfenster schützen | Keine unvermittelte zweite Melodie über der alten, keine erzwungene Motivübernahme aus fremdem Favoriten. |
| Größerer Stimmungswechsel | Eine passende Bindung plus geordnete Rollenablösung, notfalls kurze bewusste Atmung | Nicht alle Rollen müssen gleichzeitig neu anschlagen; nicht beliebig viele alte Schichten auslaufen lassen. |
| Beabsichtigt abrupter Kontrast / sehr wenig Zeit | Klarer gemeinsamer Schnitt oder unmittelbarer Zieleinstieg bei sicherem Besitz | Keine obligatorische Übergangsfloskel, kein Zwang zu zusätzlichen Akkorden oder CC-Fade. |

Chromatische Verbindung, Vorhalt oder Funktionstausch nur mit vorhandener harmonischer Berechtigung: geschützte Farben, Polychordkomponenten, autorisierte Dissonanzen, Modalvorrat und expliziter Slashbass gelten weiterhin. Ein neuer allgemeiner Fremdton-Freibrief wäre falsch. Bestehende unabhängige Pedale behalten ihre eigene autorisierte Lebensdauer; ein beliebiger alter Basston wird nicht nachträglich zum Dissonanzpedal erklärt.

### Drei konkrete mögliche Entscheidungen, noch nicht gerendert oder implementiert

- **Barry→Herrmann am untersuchten q32:** Die neue reale LF-Lage enthält bereits dasselbe A4. Bei passendem Langklang kann dessen physischer Claim vor der Freigabe in den Zielbesitz übertragen werden. Die drei übrigen Zielmitglieder bleiben ihre vorgesehenen Töne. Kein zusätzlicher Akkord und keine erfundene Überleitungsmelodie wären dafür erforderlich. Bei einem früher gewünschten Schlagtermin muss die dort tatsächliche Zielharmonie erneut geprüft werden; das q32-Ergebnis darf nicht ungeprüft vorgezogen werden.
- **Williams→Goldsmith:** Unmittelbar vor der hier gemessenen Übernahme gibt es keine LF. Eine angeblich „gehaltene gemeinsame Fläche“ wäre daher erfunden. Einen tatsächlich vorhandenen geeigneten rhythmischen Träger oder Bass verwenden, falls er zum Ziel passt; andernfalls die alte Figur verständlich schließen und den neuen Kopf setzen. Nicht nachträglich einen Liegeton nur für eine Diagrammverbesserung erzeugen.
- **Dark Synth, Vier-Takt-Wahl:** Der gemessene Basswechselq18 und Harmonieeintrittq48 brauchen einen bewussten gemeinsamen Beschluss. Ein passender alter Puls kann bis zum vereinbarten harmonischen Termin fortlaufen; eine unpassende Basszelle muss innerhalb des Budgets abgeben. Weder bloß alle Rollen aufq48 verzögern noch jede unabhängige Periode anq32 neu starten wäre eine allgemeine musikalische Lösung.

### Identität, Eingabewechsel und Prioritäten

Der temporäre Übergabeplan referenziert Quell- und Zielwerte, **schreibt sie aber nicht um**. Nach Abschluss bleibt die gespeicherte Zielspielart sie selbst. Keine dauerhafte Hybrididentität und kein verstecktes neues Katalogmaterial.

Schnelle Eingaben werden zum jüngsten gültigen Ziel zusammengefasst. Noch nicht erklungene alte Zielpläne verwerfen; tatsächliche hörbare Präfixe und gültige Träger berücksichtigen. Bei Rückkehr zur aktiven Identität möglichst ohne Neuansatz fortsetzen. Bereits begonnene Übergaben nicht durch fortlaufendes Neusetzen ihres Termins endlos verlängern. Eine wichtige bestehende Eigenschaft von Auftrag03/08 wird damit gemeinsam genutzt.

Explizite Benutzerentscheidungen bleiben vorrangig: Mute/Solo, manuelle Spielweise, Follow, Bereich/Oktave/Kanal, eigene Akkorde und HARMONIE HALTEN. CUSTOM-Lock hält derzeit die ganze Identität; das darf ein Übergangsplan nicht stillschweigend umdeuten. DICHTE muss weiterhin vollständige passende Einheiten behandeln. Ein Übergang ist keine Gelegenheit, alle Rollen kurz zwangszuaktivieren. ST bleibt nicht transponierter Effekttrigger; ein fakultativer Akzent ist kein Pflichtsignal bei jedem Wechsel.

Die akzeptierte CC-Ausdrucksgestaltung bleibt unverändert. Tatsächliche gehaltene Claims sollen ihren gültigen Gestenbezug mitführen; ein Materialwechsel allein ist kein Anlass für globales Ausblenden. Keine neue periodische Kurve, kein Lautstärke-Crossfade als Ersatz für musikalische Koordination.

### Stilpräferenzen, keine stilistischen Verbote

Williams kann motivisch/rhythmisch verzahnen und klare Zielkontraste besitzen; Barry kann Farbträger **oder** Motorik behalten; Herrmann kann getrennte dissonante Klangobjekte verschmelzen oder auseinanderführen; Morricone kann einen Ton funktional umdeuten; Goldsmith kann chromatische Außenstimmen oder einen bewussten Schnitt verwenden; Dark Synth kann zyklisch und mechanisch präzise fortsetzen. Neutral und Pop/Rock benötigen dieselben allgemein brauchbaren Mittel. Diese sind flexible Präferenzen nach realem Kontext, keine neuen fest verdrahteten Künstlerzwänge.

## 8. Empfohlener zusammenhängender nächster Auftrag

**Zuerst CUSTOM-Übergabe zwischen unterschiedlichen harmonischen Identitäten verbessern und den Zeitvertrag mit normalem Betrieb vereinheitlichen.** Der hörbare Nutzen liegt in nachvollziehbarer Reaktionszeit und dem Erhalt geeigneter real klingender LF-/Bass-/Puls-Träger statt einer weiteren Bibliotheksvergrößerung.

Innerhalb eines gemeinsam abgenommenen Pakets:

1. Anfrage/Termin/Ziel und aktuelle Quellclaims in einer begrenzten gemeinsamen Übergabeentscheidung zusammenführen. Vorhandenen `SequenceTransition`-Gedanken wiederverwenden; `s.change` konsistent berücksichtigen; den nachgewiesenen Dark-Synth-Phrasenkonflikt gezielt behandeln.
2. Übertragung geeigneter realer Claims über unterschiedliche CUSTOM-Harmonik ermöglichen. Zunächst Gemeinsamton-/Pedalsicherheit, Bass-/Slashregeln und begrenzte Rollenablösung; neue Zielvoicierung nicht pauschal umkomponieren. Bisherige Ownership und Eintrittsstimmführung nutzen.
3. Tatsächliche Figuren innerhalb des Budgets sinnvoll beenden/einführen und mit Vordergrundreservierungen abstimmen. Keine neue Motivkomposition, keine langen neuen Formpläne. Die vorhandenen positiven Rücknahme-/Latest-target-Eigenschaften erhalten.

Dies sind innere Arbeitsschritte **eines hörbar überprüfbaren Übergabepakets**, keine Aufforderung, jetzt mehrere isolierte Zwischenprototypen zu implementieren. Artikulation/Keyswitch, neue Akkordvorlagen, umfassende Orchestrierung und expressive CC-Neuentwicklung bleiben getrennt.

### Prüfkriterien für einen später freigegebenen Implementierungsauftrag

- Nachweisbare gemeinsame physische Note läuft nur bei geeignetem Kanal, Register, Polyphonie und harmonischer Absicht ohne OFF+ON weiter; sichere Besitzübergabe und eindeutige finale Freigabe.
- Zielmaterial, geschützte Farben, Slashbass, Polychordkomponenten und gespeicherte IDs bleiben korrekt. Ein verworfener Wunsch darf später nicht wieder auftauchen.
- Gewählte metrische Übernahme auch bei langen Zellen, Richtungswechseln, stationärem XYZ und mehreren Regionen; Unterbrechung/Fragment nur fachlich berechtigt, keine zufälligen Einzeltöne.
- Normale gute Bindungen und unabhängige Zyklen bewahren. Nicht berührte Begleitung/CC und Benutzerentscheidungen durch konkrete Regression absichern.
- Gemeinsame Beispiele mit/ohne Hauptmelodie, orchestralen/Synth-Patches, 3/8/5/8/7/8 und12Tonarten; Seek/Loop/Stop, geteilte Kanäle, echte Prozessor-/LIVE-/Exporterpfade separat prüfen. Das ist zukünftige Prüfung, kein in Auftrag14 absolvierter Testzyklus.
- Akustische A/B-Abnahme unter Sprache: Zusammengehörigkeit, Zielcharakter, natürliche Rollenablösung, kein pumpender Pseudo-Crossfade. Nicht möglichst viele Bindungen, möglichst wenig Aktivität oder kürzeste Zeit als alleinige Qualitätsmetrik verwenden.

## 9. Artefakte, technische Kontrollen und offene Grenzen

- [Hörmaterial ZIP](auftrag14/validation/MIDI_LISTENING.zip) und [deutsche Höranleitung](auftrag14/validation/midi/README.md):16SMFs, jeweils24Takte; alle tatsächlichen Ereignisse des aktuellen Stands, keine implementierte Verbesserung.
- [Zwölf zusammenhängende Übergangsdiagramme](auftrag14/validation/TRANSITION_TIMELINES.pdf), [konkrete Notenfolgen](auftrag14/validation/EXAMPLES.md).
- [75 vollständige Auswertungen](auftrag14/validation/SUMMARY.json), [kompakte Messwerte](auftrag14/validation/METRICS.json), [komprimierte Originalspuren](auftrag14/validation/RAW_TRACES.zip), [Wartegründe](auftrag14/validation/unit_recheck/RESULT.json).
- **75/75** physische MIDI-Notenbilanzen ausgeglichen: keine doppelten Note-ons derselben Kanal/Ton-Kombination, keine verwaisten Note-offs, nach finalem Stop keine hängenden Noten in diesen Renderings. Das ist keine allgemeine Sicherheitszertifizierung aller Zustände.
- [480/127Samples-Vergleich](auftrag14/validation/BLOCK_CHECK.json):3108 geordnete Ereignisse, gleiche Payload und Samplepositionen, maximale Abweichung0. Weitere Blockgrößen, Hosttempo-/Tonartenraster oder komplette Testzyklen wurden hier nicht wiederholt.
- Vorhandene erfolgreiche Auftrag13-Prüfungen werden als dokumentierter Hintergrund wiederverwendet, nicht als neu ausgeführt gemeldet. Keine Windows-/Sanitizer-/Vollregression, keine neue LIVE-/Partnerprüfung.
- [Reproduktion und Dateihashes](auftrag14/README.md), [Abschluss-/Unverändertheitsnachweis](auftrag14/validation/MANIFEST.json).

Ein unmittelbar neuer Wunsch kann nicht vor seinem Eintreten vorbereitet werden. Bei einem Schlag Restzeit, unvereinbaren Tonvorräten und unveränderlichem Ziel gibt es keine Garantie einer unhörbaren Naht. Ein musikalisch sinnvoller klarer Kontrast kann dann besser sein als erfundenes Mischmaterial. Externe Instrumenten-Hüllkurven, tatsächliche Artikulation und Hörwahrnehmung bleiben offen. Kalter Seek hat weiterhin keine vollständige reale Aufführungsvorgeschichte. Quellenmodelle und MIDI-Diagramme ersetzen diese Grenzen nicht.

**Abschluss:** Forschung und Entscheidungsvorlage; akzeptierte Engine und sämtliche Produktfunktionen unverändert. Ergebnisse werden auf dem Entwicklungsbranch gesichert und gepusht. Anschließend Entwicklungsstopp zur gemeinsamen Bewertung, keine selbständige Implementierung des Folgekonzepts.
