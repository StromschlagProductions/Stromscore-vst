# Musikalische Ursachenanalyse: dynamische Spielbarkeit

4. Dezember 2026. **Untersuchung, keine Produktkorrektur.** Basis `54a568a`,
Produktquellen `2d03a89`, Ausgangsbranch `develop/stromscore-4.0`. Das bestehende Release
bleibt unberührt. Keine neue GUI, musikalische Funktion oder Veröffentlichung.

## 1. Ergebnis

Der Anwenderbefund hat eine konkrete musikalische Grundlage. **Eine neue
Wendungs-ID ist häufig keine neue hörbare harmonische Situation.** Im normalen
Feld können kontinuierliche Eingriffe die Harmonie immer wieder an den Anfang
einer anderen Folge setzen. Viele dieser Anfänge haben denselben Bezugsgrundton
und ähnliche Akkordfarben. Die interessanteren späteren Akkorde werden dann
kaum erreicht. Gemeinsame Lagen, fortgesetzte Töne und dasselbe Motivmaterial
verstärken diesen Eindruck, sind aber nicht dessen alleinige Ursache.

Die Untersuchung rechtfertigt **keinen pauschalen Rollback von Auftrag15**:
Barry und Williams liefern in den vergleichbaren normalen Fällen exakt dieselben
Notenstreams wie vor diesem Auftrag. Das Problem mit ersten Akkordslots ist
bereits im untersuchten3.0-Kern vorhanden. Die automatische Auswahl ab06A
verändert Verteilungen und schafft zusätzlich einen nachgewiesenen unnötigen
Neustart derselben Wendung. Eine generelle Abschwächung oder Gleichschaltung
aller Profile durch die jüngsten Tonbindungen ist damit nicht bewiesen.

Für CUSTOM gelten andere Ursachen und Bedeutungen: Feldadressen wählen
gespeicherte Zielidentitäten, keine stufenlose neue harmonische Komposition.
Der geprüfte Beat-Wechsel übernimmt neue Ziele tatsächlich. In den rekonstruierten
Feldern steigt die harmonische Vielfalt gegenüber dem alten Wartepfad teilweise
sogar. Der konkrete negative CUSTOM-Anwenderfall ist ohne seine gespeicherte
Palette deshalb **nicht vollständig reproduziert**. Dies wird nicht durch eine
statistische Erfolgsmeldung ersetzt.

## 2. Bedingungen und Nachweise

Anwenderbestätigung: normales Feld **und** CUSTOM/JAM; HARMONIE HALTEN AUS,
DICHTE100%, Hauptmelodie, Legato und beide Motivfunktionen EIN.

Getestet:48kHz,100BPM,4/4,TonartD, unbegrenzt ohne Fahrt/Aufbau/Szenenende,
Auto-Spielweisen, Follow EIN, Standardrouting1–9, Seeds0/7/23. Hauptmelodie
aktiv, außer in einer ausdrücklich benannten Diagnose. Standard-Kernregister,
keine individuellen DAW-Patches oder Anwenderbibliotheken simuliert.

- **792 aktuelle normale64-Takt-Renderings**: elf Eingriffssituationen,
  passende Gegenrenderings ohne Eingriff, alle acht Stile, drei Seeds und
  repräsentative Fälle aller vier Wechselraster.
- **864 historische64-Takt-Renderings**, vier Vergleichsstände.
- **1.098 kontrollierte64-Takt-Diagnoserenderings**, acht Varianten.
- **360 CUSTOM64-Takt-Renderings**, vor/nach15; drei Paletten, drei Seeds,
  fünf Zielverläufe und alle vier Wechselraster. Die vier Favoriten jeder
  Palette stammen jeweils aus16 tatsächlich gespielten Takten. Ihre erfassten
  IDs sind vor/nach15 identisch; keine erzwungenen Katalogpositionen.
- **10.648 XYZ-Punkte**,11×11×11 je Stil einschließlich aller Ränder, mit
  dem tatsächlichen aktuellen Kandidatenalgorithmus.
- Beobachtende Zusatztraces zu versteckten Neustarts und konkreten Motiven.
- Weitere144gepaarte64-Takt-Kontrollrenderings bei konstanter hoher Intensität
  beziehungsweise unveränderter Anfangslage, aktuell/3.0;54CC-Zusatzrenderings.
- Zwei fokussierte Durchläufe des **echten lokalen Plugin-Prozessors** über
  seine vorhandene LIVE-Anbindung/APVTS mit zwei Instanzen, einschließlich
  normalem Feld, Stilwechsel, CUSTOM und tatsächlicher ALTERNATIVE.

Alle3.114 regulär ausgewerteten Kern-/CUSTOM-Renderings besitzen ausgeglichene
physische Notenbilanzen. Das ist Sicherheit, **kein musikalisches Qualitätsmaß**.
Historische Helfer wurden gegen unveränderte Git-Header gebaut. Varianten und
Friend-Sichtbarkeit liegen ausschließlich in temporären Diagnosekopien.
Kein produktiver Source-/Test-/Datenpfad wurde geändert.

Ereignisse sind samplegenau gespeichert, Planungszustände alle0,25Viertelnoten
beobachtet; bei100BPM entspricht das höchstens150ms Beobachtungsauflösung.
Die untersuchten Beat-/Taktgrenzen liegen auf diesen Punkten. Direkte Eingriffe
bei q17,5=10,5s; Rechteckfahrten beginnen bei q16=9,6s. Jeder Lauf umfasst64Takte=153,6s, nicht nur einen isolierten
Vorlagenanlauf. Vergleiche kleiner/mittlerer/großer Sprünge besitzen identische
Gegenrenderings ohne Eingriff; deren Ereignisse vor dem Eingriff sind bytegleich.

Die Hauptserie isoliert Noten/Gates/Velocity bei **CC AUS**. Stich steht in
diesen Kernfixtures auf Akkordmodus; das weicht vom festen Plugin-Standard ab.
Diese Rolle ist kein Beleg für die harmonischen Hauptbefunde. Eine separate
CC-Ergänzung und echte Prozessorbeobachtung sind mit ihren Grenzen archiviert.
Kein erneuter vollständiger CI-/Sanitizer-Zyklus und kein Plugin-Testbuild.

Dateien: [Diagnosewerkzeuge und Reproduktion](response-audit/README.md),
[Messdaten](response-audit/results), [neun MIDI-A/B-Paare](response-audit/results/MIDI_LISTENING.zip),
[Noten-/Akkordslot-Grafiken](response-audit/results/MUSICAL_EXAMPLES.pdf).

## 3. Signalweg und konkrete Eingriffsstellen

| Stufe | Tatsächliche Implementierung | Wirkung / mögliche Beharrung |
|---|---|---|
| GUI/Host/LIVE→Settings | `PluginProcessor::currentSettings()`, `PluginProcessor.cpp:332`; `processBlock()` um620 | Achsen werden übernommen. Im echten Prozessor reagieren Parameter und ausgeführter Stil; keine allgemeine verlorene GUI-Übertragung reproduziert. Annahme eines Befehls und musikalische Übernahme sind unterschiedliche Zustände. |
| XYZ-Kandidaten | `ScoreEngine.h:460` `keepRatio()`, `candidates()`, `weight()` | Gewicht `exp(-(dx²+.49dy²+.64dz²)/.05)`. Automatische lokale Kandidatenwolke; kein ehemaliger Variety-Regler. Ein guter Katalogumfang bedeutet nicht viele tatsächlich zulässige Anfänge an jeder Position. |
| Laufende Harmonie behalten | `DevelopmentAdapter.h` `movementRetention()`; `ScoreEngine::maybeSwitch()` um2208 | Laufende Folge bleibt, solange ihr relatives XYZ-Gewicht mindestens0,5 des besten ist. Das ist unabhängig von der Kandidatenzulassung; laufende und neu auswählbare Materialien folgen verschiedenen Grenzen. |
| Auswahl/Erfahrung | `DevelopmentAdapter.h:84` `developmentPick()`; `MaterialDevelopment.h` | Auswahl aus derselben Wolke, Profilgewichte, Wiederverwendungsgewicht bis0,82, Kontinuitätsbonus1,12. Keine universelle Bindung an den alten Akkord, aber Vorzugsbehandlung bestehender Inhalte. |
| Eintritt/Zeitverlauf | `ScoreEngine::maybeSwitch()`, `ensurePhrase()` um2141, `locate()` um2100 | Neuer Wendungswunsch setzt `wendungTime=time`; der neue zeitliche Verlauf beginnt erneut. `ensurePhrase()` bearbeitet zusätzlich8-Takt-Grenzen. Unabhängige Quellen haben eigene Dauern. Genau hier entstehen viele Neustarts erster Slots. |
| Harmonie halten/eigene Folgen | `HarmonyLockAdapter.h`, `InterpretationAdapter.h`, `chordFor()` | Explizite Nutzerharmonik hat Vorrang. Beim bestätigten Normalfall war Hold AUS; er wird nicht als Erklärung vorgeschoben. |
| Voicing | `CompositionCore::planHarmony()/leadEntry()`; `VoiceLeading.h:130` | Vollständige Tonklassen bleiben harte Bedingung, bei geschützten/verfassten Klängen zusätzliche Regeln. Gemeinsame konkrete Töne bekommen im weichen Suchscore je48Punkte Vorteil; Register, Satzweite und Außenstimmen kosten zusätzlich. Das kann ähnliche Lagen bevorzugen, ersetzt aber nicht beliebig Akkordfarben. |
| Physische Tonbindung | `ScoreEngine::releaseHeld()` um2600, `padChord()` um3043, `noteOn()` um2678 | Lange Fläche wird abgeglichen, passende physische Schlüssel weitergeführt. Pedal-/Layer-/Sequencerbesitz hat eigene Schutzregeln. Kurze Fläche und melodisches Legato sind davon zu unterscheiden. |
| Motiv | `CompositionCore.h:216` `MotifCatalog`/`MotifUse`; `ScoreEngine::motifOccurrence()` um1501 | Drei unveränderliche Katalogplätze; getrennte Stimmenzustände. Eine abgeschlossene Materialreferenz wird nicht bei normaler XYZ-Bewegung durch ein neues Motiv ersetzt. Begonnene Wiederkehr wird bei neuer Harmonik möglichst angepasst/fortgesetzt. |
| Sequencer | `SequenceAdapter.h:442` `prepareSequences()` | Geeignete Quelle wird innerhalb ihrer Domains beibehalten, nicht bei jeder neuen näheren XYZ-Präferenz gewechselt. Außerhalb der Domain kann noch die laufende Zyklusgrenze maßgeblich sein. Das ist **Quellenbeibehaltung**, nicht bloß Erhaltung einer rhythmischen Phase. |
| Schichten | `LayerAdapter.h:141` `prepareLayers()` | Gruppenlaufzeit und vollständige Figuren schützen den Zusammenhang. Ein gültiger alter Layer kann weiterlaufen; passendere Alternativen bekommen nicht automatisch Vorrang bei jeder Bewegung. |
| ALTERNATIVE/Rückkehr | `InterpretationAdapter.h`, `SequenceAdapter.h`, `LayerAdapter.h` | Zeitlich fokussierte Harmonie; gespeicherte Komponenten erhalten teils Faktor10.000. Kontextgültigkeit begrenzt das. Im echten Plugin wurde eine gültige Alternative übernommen und bei großer unpassender Bewegung auch wieder freigegeben. Keine permanente allgemeine Blockade nachgewiesen. |
| Physische Ausgabe→Erfahrung | `MusicalStateAdapter.h:75` `AdmissionReceipt`, insbesondere97; `DevelopmentAdapter::developmentHeard()` | Erfahrung wird **nur bei physischem Neuanschlag** aktualisiert, nicht bei bloß gültig fortgesetztem Anspruch. Dadurch können Artikulation/Voicing auf spätere Materialgewichte zurückwirken. Siehe Abschnitt7. |
| CUSTOM | `CustomIdentityAdapter::resolveFavoriteInput()/applyCustomMaterialSettings()/enterFavorite()` | Adresse wählt unveränderliches Material. Gespeicherte Quelle, Figuren und Harmonie werden durchgesetzt; interne Harmoniefixierung ist nicht gleich dem vom Nutzer eingeschalteten Hold-Button. WECHSEL begrenzt jetzt tatsächlich die Übernahme. |

## 4. Hauptbefund: viele Wendungen, zu wenig ausgespielter Verlauf

Schnelle Fahrt: Rechteck (.1/.25)→(.1/.9)→(.9/.9)→(.9/.25), vier
Viertelnoten je Seite, Unruhe passend zwischen.2 und.8. Langsame Fahrt:
16Viertelnoten je Seite. Bewegung beginnt nach vier Takten.

Aktueller Stand, Median aus drei Seeds, jeweils64Takte. Die statische
Referenz liegt bei(.35/.72/.35), die Rechteckfahrt erfasst verschiedene
Intensitäten. Diese Tabelle ist eine Kontextübersicht, kein isolierter
Nachweis einer reinen Bewegungswirkung:

| Stil | Akkordidentitäten statisch→schnell | Wendungs-IDs schnell | Zeit in Slot0 schnell | Bezugsgrundton0 schnell |
|---|---:|---:|---:|---:|
| Neutral |17→10|22|94,5%|91,8%|
| John Barry |8→8|17|100%|93,4%|
| Bernard Herrmann |10→12|26|96,1%|95,3%|
| John Williams |12→8|26|96,1%|96,9%|
| Ennio Morricone |8→4|10|96,5%|96,5%|
| Dark Synth |10→7|32|100%|99,2%|
| Jerry Goldsmith |17→23|32|96,5%|45,7%|
| Pop/Rock |11→13|21|96,5%|83,2%|

„Akkordidentität“ bedeutet hier relatives Grundton-/Typ-Paar, nicht Voicing.
Bezugsgrundton0 ist bei dieser TranspositionD; daraus folgt **nicht**, dass jeder
Bass D spielt oder ein nichtfunktionales Klangobjekt funktional eine Tonika ist.
Polychord-Oberkomponenten und tatsächliche ausgegebene Tonklassen sind zusätzlich
in den MIDI-/Maskendaten erfasst. Die Tabelle ersetzt keine Funktionsanalyse
durch bloße Akkordnamen.

Die Fahrt kann also mehr Wendungen auswählen und trotzdem weniger unterschiedliche
Akkordzustände ausspielen. Goldsmith ist ein wichtiges Gegenbeispiel zur pauschalen
Behauptung, alle Profile seien gleichermaßen vereinheitlicht: sein Material bietet
auch an den Eingängen deutlich andere Grundtonverteilungen.

**Kontrolle ohne Intensitätswechsel:** Zusätzlich wurde ausschließlich X zwischen
.1 und.9 bewegt, Y=.8 und Z=.5 blieben konstant. Das Gegenrendering bleibt
bei derselben Anfangslage(.1/.8/.5). Aktueller Median: Williams verbringt
statisch12,5%, bei der X-Fahrt93,8% der Zeit im ersten Slot; BezugsgrundtonD
45,3%→96,9%, Akkordidentitäten6→5. Bei Barry Slot0 62,5%→98,8%, während
die Zahl der Akkordidentitäten6→7 steigt. Damit ist die Erstslot-Konzentration
auch ohne Ausdünnung durch geringere Intensität belegt; selbst die zusätzliche
Akkordzahl kann den Verlust ausgespielter Verläufe verdecken. MIDI-Paare01/02
verwenden genau diese kontrollierten Eingaben. Daten: `CONSTANT_INTENSITY.json`.

Die Kandidatengeometrie verstärkt diese Eingangskonzentration. Bei Williams bieten
an **1.263/1.331 Rasterpunkten** alle zulässigen Kandidaten denselben ersten
Grundton; bei Barry1.027/1.331. Der Median beträgt jeweils drei Kandidaten.
Das bedeutet nicht drei verschiedene hörbare harmonische Einstiege. Bei Williams
haben562Punkte sogar nur einen unterschiedlichen ersten Grundton-/Typ-Klang,
bei Barry347. An108 beziehungsweise69Punkten gibt es insgesamt nur einen Kandidaten.
Die vollständigen acht Stilwerte stehen in `CATALOG_COVERAGE.json`.

**Ursache ist hier die Verbindung aus Auswahl und neuer Zeitverankerung**, nicht
ein nachgewiesenes Entfernen charakteristischer Akkordtöne durch Voice Leading.

## 5. Reaktionszeit: technische Übernahme versus musikalischer Kontrast

Ein mittlerer oder großer Sprung ist nicht allgemein im Scheduler verschwunden.
Für Barry/Williams bei Schlag wurden in den untersuchten mittleren und großen
Sprüngen neue Wendungs-IDs regelmäßig nach0,3s übernommen: genau der nächste
Schlag nach q17,5. Erste abweichende Noten/Gates reagieren teils sofort.

Ein konkreter Gegenfall zeigt trotzdem das musikalische Problem:

**Williams, Seed7, warm/ruhig(.85/.3/.15)→dunkel/intensiv(.12/.92/.9):**

- Vorher `40003`, Slot2: D-Dur, ausgegebene harmonische Maske580={D,Fis,A}.
- Nach0,3s `40017`, Slot0: erneut D-Dur, dieselbe Maske.
- Erst nach3,9s weicht der harmonische Zustand vom Gegenrendering ohne Eingriff ab.
- Noten/Gates unterscheiden sich bereits nach0,3s. Die Eingabe ist also angekommen,
  aber der neue harmonische Kontrast lässt länger auf sich warten.

Kleine Bewegungen dürfen ohne neue Wendung bleiben. Barry behält im geprüften
kleinen Schritt über den ganzen Ausschnitt dieselbe Harmonieauswahl wie das
Gegenrendering. Das ist für sich genommen kein Fehler. Solche Ergebnisse werden
nicht als Begründung verwendet, jede Mausbewegung musikalisch erzwingen zu müssen.

Die vorhandene Hysterese erlaubt auch laufende Wendungen außerhalb der strengeren
momentanen Kandidatenwolke. Bei der schnellen Fahrt betrifft das im Median etwa
34,6% der Barry- und30,2% der Williams-Zustände. Das ist musikalische Beharrung,
kein Nachweis ignorierter Parameter und keine automatische Empfehlung für Grenzwert1.

## 6. Nachgewiesener zusätzlicher Neustart derselben ID

Im normalen `maybeSwitch()` fehlt nach `interpretationPick()` die Unterscheidung,
ob tatsächlich eine andere Wendung ausgewählt wurde. Anschließend werden dennoch
Eintritt und `wendungTime` behandelt, als wäre ein Wechsel erfolgt.

Die automatische Kandidatenwolke kann bis zum Verhältnis0,367879 reichen,
während die Wechselhysterese0,5 verlangt. Eine laufende Wendung kann damit bereits
„wechselwürdig“ sein und trotzdem erneut zur Auswahl stehen.

Direkt beobachtete Beispiele der langsamen Fahrt, Seed0:

- Neutral `1012`, q36, relatives Gewicht0,479266, Kandidatengrenze0,457289.
- Barry `30031`, q168, Gewicht0,411478, Grenze0,367879.
- Williams `40017`, q233, Gewicht0,427201, Grenze0,367879.

Hier wird **dieselbe** ID neu verankert. Der beobachtende Diagnoseaufdruck verändert
die geordneten MIDI-Ereignisse in16Vergleichsläufen nicht. Reguläre abgeschlossene
Quellenperioden werden nicht als Fehler mitgezählt. Bei schnellen Pop/Rock-Fahrten
wurden im Seed0-Durchlauf zehn solche unnötigen Neustarts beobachtet.

Eine isolierte Diagnosekopie mit einem Gleichheitsabbruch ändert32/216Notenstreams,
aber nur11/216harmonische Zustandstimelines. **Das ist eine kleine nachgewiesene
Korrekturmöglichkeit, keine ausreichende Reparatur der gesamten Spielbarkeit.**
Der bereits ältere Neustart *anderer*, aber gleich beginnender Folgen bleibt bestehen.

## 7. Tonbindungen, Voicings und Rückkopplungen

Physische Bindung, ähnliches Voicing und dieselbe Tonklasse sind drei verschiedene
Dinge. Die vorliegenden Spuren erfassen tatsächliche Note-ons/-offs pro Kanal.

Der hypothetische Diagnoseeingriff „LF bei vorhandenem Angriff erneut artikulieren“
ändert109/126MIDI-Streams. Auf den langsamen/schnellen Fahrten entstehen im Median
108,5 zusätzliche LF-Anschläge, aber **keine zusätzliche Akkordidentität im Median**.
Das kann eine neue Harmonie deutlicher markieren; es löst das Problem erster
Slots nicht. Diese grobe Ablation löst auch absichtlich geschützte Bindungen
und ist ausdrücklich **kein einsetzbarer Korrekturpatch**.

Nur die zusätzliche Eintrittsstimmführung abzuschalten ändert39/126Streams;
125/126harmonische Zustandstimelines bleiben gleich. Weiche gewöhnliche
Stimmführung auf Ausgangsanker zurückzunehmen ändert70/126Streams, während123/126
harmonische Timelines gleich bleiben. Verfasste Voicings und verbindliche
Bindungen bleiben in dieser Ankerdiagnose geschützt.

Es gibt tatsächlich extrem lange Träger: In einzelnen schnellen Morricone-/
Dark-Synth-Läufen bleibt eine LF-Note153,6s, also den gesamten Ausschnitt, erhalten.
Das kann als Drone/liegender Funktionston sinnvoll sein. Es darf nicht als
universell gute Reaktion auf einen aktiven dramaturgischen Eingriff gewertet werden.
Bei Barry/Williams beträgt der maximale LF-Gatewert der schnellen Beispiele
10,8/11,4s. Nicht alle Profile werden durch identische Dauerlieger blockiert.
Die vollständigen Rollen-Anschlagszahlen stehen in `ROLE_ACTIVITY.csv`.

**Messbare Rückkopplung:** Artikulationsänderung ist nicht strikt vom späteren
Auswahlverlauf getrennt. In11/126LF-Neuartikulationsdiagnosen ändert sich auch
die harmonische Zustandstimeline. `AdmissionReceipt` ruft `developmentHeard()`
nur bei physischem Angriff auf. Ein neu zugeordneter, tatsächlich klingender,
aber gebundener Materialanspruch aktualisiert diese Erfahrung nicht auf demselben
Weg. „Gehört“ und „neu angeschlagen“ sind hier praktisch gekoppelt.
Das ist vor musikalischer Gewichtstuningarbeit gezielt zu klären; ein pauschales
Beobachten sämtlicher ungeprüfter Planungsversuche wäre ebenso falsch.

## 8. Motive und melodische Beharrung

Bei normaler XYZ-Bewegung bleibt ein abgeschlossener Motivkatalogeintrag erhalten.
Die Aufnahme beginnt nicht neu, solange die Stimme eine gültige Materialreferenz
besitzt. Profil-/Szenenneustarts und besondere Konfliktpfade können zurücksetzen;
ein neuer dramaturgischer Wunsch hat dagegen keinen eigenen expliziten Status
„dieser Gedanke soll jetzt enden“.

In den schnellen Seed0-Beispielen bleibt pro Stimme über64Takte jeweils eine
Motividentität bestehen. Barry: HM vier Noten, GS zwei; Williams: HM vier, GS drei.
Dieselben Identitäten treten in den entsprechenden3.0-Vergleichen auf.
Das ist kein kaputtes Gedächtnis. Es ist eine für autonome Kohärenz starke,
für interaktives Neuorientieren bislang unzureichend differenzierte Lebensdauer.

Konkrete tatsächliche Einführungen einer langsamen Fahrt, MIDI60=C4:

| Profil / gespeicherte Quelle | Tatsächliche HM-Töne | Einsätze in Vierteln | Dauern in Vierteln |
|---|---|---|---|
| Barry / Quelle2, Identität11058183426815375284 | Cis5,D5,A5,F5 |0,1,2,3|1,1,1,1|
| Williams / Quelle50028, Identität7379211577637796397 |D5,F5,B5,A5|0,1.5,2,4|1.5,.5,2,4|

In der Williams-Zeile bezeichnet deutsches **B5 MIDI82**. Die beiden Vorlagen sind
melodisch/rhythmisch verschieden; es wäre falsch, ihre Quelle bereits als gleich
zu bezeichnen. Die flexible Wiederkehr passt die vorhandene Identität an neue
Harmonik an, statt die neue XYZ-Lage automatisch eine andere thematische Geste
vorstellen zu lassen. Laufende Pläne dürfen über `continueMotif()` weitergeführt
werden. Auch AR-/Vordergrundreservierungen erhalten ihre Herkunft.

Hauptmelodie AUS lässt in126/126entsprechenden Diagnosen die harmonische Timeline
unverändert. Ihre längere Präsenz oder motivische Beibehaltung kann den Höreindruck
prägen, blockiert in diesen Fällen aber nicht die harmonische Auswahl.

## 9. Profilunterschiede und Git-Historie

Verglichene Quellen:

| Referenz | Bedeutung |
|---|---|
| `ce495783` | regulärer3.0-main-Kern mit den vorhandenen Künstlerbibliotheken |
| `26627c8` |4.0 vor automatischer Materialentwicklung, nach Alternativen-Korrektur |
| `d09c358` | automatische Entwicklung/Bedienbereinigung06A/06B |
| `47ac36e` | vor dem Übergabepaket15 |
| `2d03a89` | aktuell untersuchter Produktstand |

Median aus drei Seeds, schneller Verlauf:

| Stand | Barry: IDs/Akkorde/Slot0 | Williams: IDs/Akkorde/Slot0 |
|---|---|---|
|3.0 und vor06A|22/9/100%|28/9/96,1%|
|06B, vor15 und aktuell|17/8/100%|26/8/96,1%|

Statisch ändern sich die Mediane Barry10→8 und Williams15→12Akkordidentitäten.
Das ist ein konkreter Unterschied dieser Eingaben, **kein Beweis einer überall
monoton abnehmenden Vielfalt**. Andere Stile/Seeds verhalten sich anders.

Vor15 und aktuell sind205/216Noten-/Gate-/Velocity-Streams bei CC AUS identisch.
Die elf Abweichungen liegen im normalen Dark-Synth-Zeitpfad. Barry/Williams sind
in dieser gemeinsamen historischen Teilmenge vollständig identisch. 3.0/vor06A
gegenüber der automatischen Auswahl sind erwartungsgemäß nicht bytegleich:
andere deterministische Auswahlverfahren sind kein Funktionsfehler an sich.

Die beiden Stilbibliotheken wurden nicht zu einer Bibliothek vereinigt. Stimmen,
Rhythmen, Motivquellen und spätere Akkorde unterscheiden sich weiterhin. Auf
der gemeinsamen tonalen Eingangsachse werden diese Unterschiede aber weniger
ausgespielt. Ein zusätzlicher Vergleich der **zeitgewichteten tatsächlich
erklingenden Flächen-Tonklassen** ergibt für Barry/Williams bei schneller Fahrt
eine mediane Jensen-Shannon-Divergenz von0,0708 in3.0 und0,0651 aktuell
(0=gleiche Verteilung,1=disjunkt). Statisch0,0794→0,0644.
Das beschreibt nur diesen harmonischen Aspekt, nicht Rhythmus, Motive,
Instrumentierung oder „Stilerkennbarkeit“ als umfassende Zahl.

**CC-Ergänzung:** 54weitere Traces für Barry/Williams, drei Seeds, statisch,
Großsprung und schnelle Fahrt. Im aktuellen Kern verändern CC EIN/AUS die
Noten-/Gate-/Velocity-Ereignisse in18/18Fällen nicht. Im historischen06B-Stand
sind es14/18; einzelne damalige Freigabezeitpunkte beziehungsweise Ereignisfolgen
hängen noch von der CC-Ausführung ab. Die Daten begründen keinen aktuellen
CC-Fehler. Alte und neue Controllerkurven unterscheiden sich tatsächlich; aus
Notenparität allein folgt deshalb keine akustische Gleichheit mit externen Patches.
Die akzeptierte Ausdrucksautomatik wurde nicht verändert. Vollständige CC-Traces
und Ergebnisse: `*_CC_RAW.zip`, `CC_SUMMARY.json`.

Die ab06A eingeführte Materialerfahrung verstärkt nicht pauschal nur Beharrung:
Kontinuitätsbonus1,12 zu entfernen lässt110/126Notenstreams gleich. Die
Wiederverwendungsbremse abzuschalten ändert deutlich mehr Fälle; sie dient gerade
der Vielfalt. Die Reaktionshysterese auf1 zu setzen erzeugt auf den Fahrten im
Median56,5weitere Wendungswechsel, aber nur eine zusätzliche Akkordidentität.
**Einfach häufiger auswählen ist deshalb keine hinreichende musikalische Lösung.**

## 10. CUSTOM und tatsächlicher Plugin-Pfad

CUSTOM enthält bewusst gespeicherte Interpretationen. `applyCustomMaterialSettings()`
setzt musikalische X/Y-Werte auf die Quelle und fixiert deren Harmonie. Der
sichtbare Feldpunkt ist eine Auswahladresse. Eine Bewegung innerhalb derselben
Voronoi-Region muss deshalb keine neue musikalische Lage erzeugen. Das ist
keine versehentlich eingeschaltete Nutzer-HARMONIE-HALTEN-Funktion.

Die rekonstruierten Barry-/Williams-/Mischpaletten liefern bei einem Ziel pro
Viertelnote und WECHSEL Schlag im Median238Übernahmen innerhalb64Takten;
vor15 war es bei diesem schnell wechselnden Verlauf nur eine Übernahme. Bei
Williams steigt die Zahl gespielter Akkordidentitäten in diesem Beispiel5→11.
Die neuere Übernahmeplanung ist hier tatsächlich reaktionsfähiger.

Bei WECHSEL vierTakte und einer Rückkehr zur aktiven Region vor jedem Termin
kann dagegen jede Übernahme entfallen. Im Verlauf mit einem Regionswunsch je
vierViertelnoten sind das beim aktuellen Stand nullÜbernahmen. Das folgt der
ausdrücklich erhaltenen Rücknahme-/Latest-target-Regel; veraltete Ziele nachzuholen
wäre kein allgemeiner Fix. Diese Variante erklärt nicht den berichteten
Schlag-Fall, zeigt aber eine reale Bedien-/Zeitsemantik.

Das echte Plugin übernimmt normale Werte und wechselt den tatsächlich
ausgeführten Stil zwischen Barry/Williams. Eine echte ALTERNATIVE wurde
ausgewählt; kleine Bewegungen konnten sie erhalten, eine große unpassende
Bewegung löste sie wieder. Es wurde keine allgemeine permanent veraltete
GUI-/Engine-Synchronisation reproduziert. Beim CUSTOM-Ausgang sind Ziel-ID,
Quellstil und vorgegebene Harmoniefixierung sichtbar.

Die Prozessorfixture läuft beschleunigt über ihren vorhandenen Timer und
liefert Beobachtungssnapshots/gezählte Rollenereignisse, **keinen neuen vollständigen
Host-MIDI-Exporttrace**. Exakte Zeiten und Noten stammen aus den getrennten
Produktionskernrenderings. Die Benutzerpalette und externen Instrumentenklänge
lagen nicht vor. Eine definitive Erklärung seines individuellen CUSTOM-Klangs
wäre daher verfrüht.

## 11. Bewertung der Mechanismen

| Einordnung | Mechanismen |
|---|---|
| Musikalisch sinnvoll beibehalten | vollständige Akkorddefinitionen, geschützte Quellabsichten, sichere Ownership, explizite Slash-/Pedalregeln, Mute/Solo/Follow/Register, korrekte Zeitausführung, getrennte Motivzustände, Latest-target/Rücknahme |
| Sinnvoll, aber kontextuell zu restriktiv | Quellenbeibehaltung trotz neuer besser passender musikalischer Absicht, lang fortgesetzte thematische Identität bei aktiver Neuorientierung, universelle Kontinuitätspräferenz innerhalb großer kompatibler Domains |
| Nur in passenden Situationen | lange Gemeinsamtöne, verbindliche Voicings, unbegrenzte Drones, phasentreue Weiterführung derselben Sequenz, Fokus einer ausdrücklich gewählten Alternative |
| In dieser Form kontraproduktiv | unnötiger Neustart derselben ID; wiederholtes Neuverankern gleich beginnender Folgen ohne ausgespielten harmonischen Verlauf; Gleichsetzung physischer Neuanschläge mit der gesamten Erfahrung tatsächlich klingenden Materials |

Keine dieser Kategorien bedeutet, dass eine Note nur wegen einer bestimmten
Rolle immer gehalten oder immer neu angeschlagen werden soll. LF, KF, Bass,
Melodie, Dialog, AR und Effektereignisse benötigen unterschiedliche Entscheidungen.
Tempo oder Anzahl der Noten allein sind keine Reaktionsqualität.

## 12. Priorisierte Korrekturvorschläge – noch nicht umgesetzt

**P0 – kleiner nachgewiesener Fehler:** Normale Wahl derselben Wendungs-ID darf
den musikalischen Zeitverlauf nicht als Materialwechsel neu starten. Abgeschlossene
autonome Wiederholungen und tatsächliche andere Ziele bleiben möglich. Der
Diagnosevergleich zeigt einen begrenzten Effekt; nicht als vollständige
musikalische Reparatur verkaufen.

**P1 – erster musikalisch wirksamer Folgeauftrag:** Die vorhandene normale
Wechselentscheidung und ihren Harmoniebeginn gemeinsam korrigieren. Wiederholte
Auswahl eines harmonisch identischen Einstiegs darf den gerade laufenden
Akkordgedanken nicht endlos verlängern. Bei echter Neuorientierung muss das
gewählte Ziel im gewählten Raster eine passende deutlich andere Gestalt
ermöglichen. Kandidaten, definierte Farben, Bassvorgaben und vollständige Folgen
erhalten; keine pauschale Transposition, kein willkürlicher Sprung zu Slot2,
keine zusätzliche Übergangsengine und keine Mindestzahl neuer Töne.

Vor Umsetzung den exakten Umgang mit bereits verstrichener Akkordzeit anhand
der vorhandenen Timeline festlegen und mit kleinen MIDI-A/B-Fällen prüfen.
Ein kompletter neuer Materialschätzer wäre unverhältnismäßig. Dies ist der
größte musikalische Hebel des beobachteten Normalfeld-Falls.

**P2 – tatsächliche Erfahrung von Artikulation trennen:** Im bestehenden
Admission-/MaterialExperience-Pfad untersuchen und begrenzt korrigieren, wann
ein neu musikalisch zugeordneter, gültig klingender Anspruch als gehört zählt.
Keine geplanten oder gemuteten Figuren beobachten und keine Note pro Akkord
als zusätzliche Materialverwendung zählen. Vor anschließendem Gewichtstuning
die Abhängigkeit von bloßer Neuartikulation absichern.

**P3 – melodische Absicht bei deutlichem Eingriff:** Bestehenden Motiv-/Antwortplan
im vorhandenen Zeitbudget sinnvoll abschließen oder lösen können. Original im
Gedächtnis behalten; nicht bei jeder XY-Bewegung löschen. Nicht automatisch
jede neue Harmonie als Themenwechsel interpretieren. Die unabhängigen Stimmen
und Pausen erhalten. Erst am korrigierten harmonischen Verlauf beurteilen.

**P4 – Bindungen/Sequencer kontextuell begrenzen:** Trennen, ob dieselbe passende
Quelle mit ihrer Phase weitergeführt wird oder ob eine neue Benutzerabsicht
die alte Quelle ablösen soll. Lange Fläche, autorisierter Pedalton, bewusste
Drone und motorische Sequenz dürfen verschiedene Antworten haben. Die
vorhandenen Quellen-/Rollen-/Übergabeentscheidungen ändern, keine zusätzliche
universelle Kontrollschicht und keine neuen kreativen Regler einführen.

**CUSTOM parallel konkretisieren:** Die tatsächlich benutzte Palette gegen
Quellharmonien, Eintritte, gespeicherte Figuren und Regionen prüfen. Gegebenenfalls
denselben musikalischen Eintritts-/Artikulationsbefund dort gezielt behandeln.
Die nachgewiesene Beat-Reaktion nicht durch Rückkehr zum alten unbeschränkten
Warten wieder verschlechtern.

## 13. Aussagekräftige musikalische Regressionen

Nach gemeinsamer Auswahl eines Korrekturschritts:

1. Identische Wiederauswahl: keine neue künstliche Zeitverankerung und keine
   unnötigen Angriffe; regulär abgeschlossene Wiederholung separat zulassen.
2. Gleicher Eingangsakkord verschiedener Folgen: unter kontrollierter Feldfahrt
   Fortschritt in die tatsächlich definierten späteren Akkorde nachweisen.
   Kein starres Ziel für eine Zahl unterschiedlicher Akkorde.
3. Warm→bedrohlich und Gegenrichtung: Eingangsparameter, Materialübernahme,
   harmonischer Eintritt und tatsächliche Note-ons getrennt gegen unveränderte
   Gegenrenderings auswerten. Kein zufälliges nächstes Ereignis als Reaktion zählen.
4. Kleine Bewegung und statisches XYZ: sinnvolle Kontinuität/Entwicklung schützen;
   keine erzwungene dauernde Neuorientierung.
5. LF-/Bass-/Sequencer-/Motivbindung einzeln: Quellabsicht, konkreter Ton,
   Artikulation und Laufzeit prüfen. Wiederholte Folgewechsel dürfen weder
   illegale Altansprüche noch eine künstlich maximal gehaltene Gesamtfläche erzeugen.
6. Materialerfahrung: gültige tatsächlich klingende Fortsetzung gegenüber
   Neuartikulation und ungeprüften/gemuteten Planungen abgrenzen.
7. Hauptmelodie/GS: passende frühere Identität darf wiederkehren, ein deutlicher
   Eingriff darf aber nicht nur durch endlose Fortsetzung desselben alten Plans
   beantwortet werden. Keine permanente Lead-Melodie als Erfolgsziel.
8. Alle acht Stile, mehrere Seeds, alle Wechselraster und echte Benutzerpalette;
   anschließend zwölf Tonarten, ungerade Takte, Swing, Blockpartitionen,
   Stop/Seek/Loop, sichere Freigaben und Live-/Export-Gleichheit der konkreten Änderung.
9. Gemeinsam gehörte A/B-Paare mit identischen Patches und CC-Zuordnungen.
   Erst danach Aussagen über wiedergewonnene Spielfreude oder Stilcharakter treffen.

## 14. Grenzen und Abschluss

Die Diagnose belegt konkrete Zusammenhänge und einen kleinen technischen Fehler,
aber keinen universellen einzelnen Verursacher aller subjektiven Höreindrücke.
Insbesondere rechtfertigt sie weder das Entfernen der gesamten Motivik noch
das Abschalten sämtlicher Tonbindungen oder pauschale höhere Aktivität.

Musikalische Qualität lässt sich nicht aus Wendungszahlen, mehr Note-ons oder
einer größeren statistischen Profildistanz ableiten. Die Daten zeigen vielmehr,
warum viele interne Entscheidungen bei gleichzeitig geringer harmonischer
Neuorientierung auftreten können. Der nächste Schritt sollte bestehende
Wechsel-/Zeitentscheidungen vereinfachen beziehungsweise korrigieren, statt
deren Nebenwirkungen mit einer weiteren Systemschicht zu kompensieren.

**Keine Produktkorrektur umgesetzt. Kein neuer Plugin-Build. Kein Eingriff in
Release oder Tag.** Bericht, Rohdaten, Diagnosekopien-Rezept und MIDI-Beispiele
bilden die Grundlage für die anschließend gemeinsam zu beauftragende Korrektur.
