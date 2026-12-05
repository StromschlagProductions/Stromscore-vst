# V9: Feldreaktion und tatsächliche Bedeutung des Wechselrasters

> Ergänzung aus dem Folgeauftrag: Der Cachefehler ist isoliert in 126155d korrigiert. Die genauere Goldsmith-Prüfung relativiert die frühere positive Lesart einer direkten Schichtreaktion: Im konkreten Kontrollfall beginnt nach der Auswahl eine acht Schläge lange Basspause. Eine frühe MIDI-Abweichung ist damit keine Abnahme des Übergangs. Siehe [WITHIN_WENDUNG_FEASIBILITY.md](WITHIN_WENDUNG_FEASIBILITY.md).

5. Dezember 2026. **Ausschließlich Ursachenanalyse und Entscheidungsvorlage.**

## Abnahme und untersuchter Stand

Die Anwender-Hörabnahme bevorzugt **V9** gegenüber V9+V11. V11 erbringt keinen ausreichend wahrnehmbaren praktischen Zusatznutzen und wird **nicht übernommen**. V9 ist die weitere Grundlage; stationäre Farben bleiben legitimes Material. Die bisherige Empfehlung, V11 zusätzlich zu prüfen, ist damit entschieden.

Untersucht wird der tatsächlich gebaute A-Stand `f1c9ba6`, Source-Baum `ea9c03ee0b85ee32b76241975bbac20c8a77faa6`, Datenbaum `afaf8d9efcf6e83b33326c1ed2be837bef2e82be`. Er enthält die zuvor erfolgreichen Transport-, Öffnungs-, Rollen- und Tooltipkorrekturen. Die Analyse arbeitet auf `analysis/barry-grid-response-v9`, ausgehend von A. Die B-Prüfdokumentation ist als historische Evidenz übernommen, **keine V11-Implementierung**. `Source/`, `data/`, GUI, Produktparameter und Release 4.0 werden nicht geändert. Kein Plugin-Testbuild, kein Push.

## Befund

**WECHSEL – NÄCHSTER SCHLAG ist derzeit keine Zusage einer musikalischen Reaktion bis zum nächsten Schlag.** Es ist vor allem das Raster, an dem `maybeSwitch()` einen möglichen harmonischen Materialwechsel zulässt. Ein vorgelagerter geometrischer Bestandsschutz kann die Neuauswahl bei jedem dieser Zeitpunkte abweisen. Weitere musikalische Eigenschaften besitzen eigene Aktualisierungszeitpunkte oder werden aus groben Schwellen abgeleitet. Es gibt keine gemeinsame Bedeutung „neue Feldabsicht innerhalb dieses Rasters hörbar ausführen“.

Der geschilderte Barry-Stillstand ist reproduzierbar. Er beruht weder auf einer verschwundenen XY-Eingabe noch auf einem zu spät laufenden Dispatcher. Vier Ursachen wirken zusammen:

1. Die rohe XYZ-Passung erlaubt eine sehr große Beibehaltungsregion um das vorhandene Material.
2. Auch eine unabhängige Neuauswahl liefert beim konkreten Wurf auf fast dem gesamten kleinen Quadrat dieselbe Wendung.
3. Die unterschiedlichen verfügbaren Wendungen beginnen vielfach mit demselben tonalen Feld und entfalten ihre eigentliche Bewegung später.
4. Barry vereinheitlicht in diesem Bereich die hörbare Besetzung weitgehend zu gehaltenen Flächen und gehaltenem Bass; die übrigen Rollen liegen unter ihren Einsatzschwellen. Die kleinen Y-Unterschiede erreichen während langer Haltetöne häufig weder neue Artikulationen noch eine neue CC-Geste.

**V9 ist eine bessere Vokabularverteilung, aber keine Behebung dieser gemeinsamen Interaktionssemantik.** Eine weitere Barry-Retentionskonstante oder noch mehr Akkordwechsel im Mittel wäre keine hinreichende Antwort.

## Kausale Versuchsanordnung

[Reproduktion und Szenarien](grid-response-audit/README.md), [vollständige Messdaten](grid-response-audit/results/RESULTS.json), [Rohströme](grid-response-audit/results/RAW.zip), [kompakte Tabelle](grid-response-audit/results/SUMMARY.csv).

Je Fall zwei Abläufe mit identischem Seed und **identischer Zeitachse**: A ohne Benutzereingriff bei 0/0; B mit der angegebenen Änderung ab Viertelnote 8, also ab Beginn des dritten Takts. Keine erzwungenen Katalogindizes. D, 4/4, 100 BPM, 48 kHz, UNRUHE 0, DICHTE 100 %, alle Stimmen/Motive/Legato ein, Auto/Follow, Trägheit ein, kein Aufbau, keine Fahrt, keine begrenzte Szene, Hold aus, Standardregister; CC ein, Bereiche 60–127. Die besondere Bedeutung höher eingestellter Rollenintensitäten ist hier nicht mit dem gemeldeten Standardfall vermischt.

118 ausgewertete Fälle über alle acht Stile, Barry zusätzlich mit Seeds 0/7/23, 32- und 64-Takt-Läufen; 126 instrumentierte/gewöhnliche Kontrollrenderings einschließlich Blockgrößenkontrollen. Die Diagnose ergänzt ausschließlich Protokollierung in einer kopierten Header-Fixture. Ihre vollständigen Noten- und CC-Ereignisse stimmen für jeden Fall mit der uninstrumentierten Fixture überein. Der frühere tatsächliche V9-Seed-23-Diagonallauf ist zusätzlich **ereignisgenau reproduziert**. Keine experimentelle Retentionsregel oder Katalogmutation.

Physische Pitch-/Tonklassendifferenzen werden aus tatsächlich offenen MIDI-Noten berechnet. Eine andere ID, Velocity oder ein autonomer Akkordwechsel ist jeweils separat ausgewiesen. Zustandsbeobachtungen liegen alle 0,25 Viertel; die Tabellen mit physisch klingenden Noten verwenden die exakten MIDI-Zeitpunkte. Bei 100 BPM dauert eine Viertelnote 0,6 Sekunden, ein Takt 2,4 Sekunden.

## Seed 23: Was tatsächlich erklingt

[Physisch klingende Noten](grid-response-audit/results/NOTE_EXAMPLES.json).

| Eingriff ab Viertelnote 8 | Erste unterschiedliche Flächen-Tonklassen gegenüber Nichtstun | Einordnung |
|---|---|---|
| 0/0 → 5/5 %, dann halten | Viertelnote 64 = 38,4 s ab Start | Erst autonome Phrasenwahl nach 16 Takten; 14 Takte nach Eingriff |
| 0/0 → 10/10 %, dann halten | Viertelnote 32 = 19,2 s | Erst autonome Phrasenwahl nach 8 Takten; 6 Takte nach Eingriff |
| Langsam 0/0 → 20/20 % bis Viertelnote 128 | Viertelnote 64 = 38,4 s | Bis dahin kein wirksamer harmonischer Eingriff; Wechsel an autonomer Grenze |
| Vorherige langsame Route 0/0 → 35/35 % | Viertelnote 64 = 38,4 s | Reproduziert den dokumentierten 16-Takt-Fall; bei Wechsel ungefähr 16,3/16,3 % |
| Sprung 0/0 → 20/20 %, dann halten | Viertelnote 8 = 4,8 s | Wirklicher Eingriff am zugelassenen Schlag; H01 wird zu H10 |

Der letzte Fall ist wichtig: **Das Raster selbst kann unmittelbar funktionieren.** Der direkte Sprung an die obere Ecke des kleinen Quadrats verlässt die Beibehaltungsregion; kleinere Schritte tun dies meist nicht.

Zu Beginn wählt die Engine **30001 / JB-H01**, einziger Slot: acht Takte Moll-Major7 auf der Tonika. In D klingt die Fläche tatsächlich mit MIDI **50/57/65/73** (D–A–F–C♯), der Bass mit **50/D**. Bei der langsamen 0→20-Fahrt bleibt dieser physische Flächenklang bis unmittelbar vor Viertelnote 64 erhalten. An Viertelnote 32 wird H01 an einer autonomen Acht-Takt-Grenze erneut gewählt; der Bass kann dabei D erneut artikulieren, ohne dass dadurch eine neue Harmonie entsteht.

An Viertelnote 64 wählt der bewegte Lauf **30026 / H26**. Slot 0 ist Dm7; tatsächlich liegen nun **57/62/72/77** (A–D–C–F) in der Fläche, Bass weiterhin **D50**. An Viertelnote 80 folgt Slot 1, Gm7: tatsächlich **55/62/70/77**, Bass **G55**. Der unbewegte Vergleich bleibt bei H01. Die Veränderung wird also durch die andere Feldlage bei der **autonomen** Wahl beeinflusst; sie wurde aber nicht zum nächsten Schlag der früheren Bewegung ausgeführt. Diese beiden Aussagen dürfen nicht gleichgesetzt werden.

Beim unmittelbaren 20/20-Sprung tritt H10 dagegen an Viertelnote 8 ein: D-Moll, tatsächliche Fläche **53/62/69**, Bass zunächst D50. Die bereits akzeptierte Eintrittsentscheidung rechnet das zuvor gehörte Tonikafeld an. Deshalb erreicht der Lauf G-Moll bereits an Viertelnote 16, anschließend wieder D-Moll an 24. Diese vorhandene Eintrittslogik funktioniert; sie verursacht nicht den langen Stillstand vor der Auswahlprüfung.

Die 5-%-Änderung bleibt harmonisch zunächst wirkungslos. Ein anderer Bass-Velocitywert an Viertelnote 32 und andere CC-Werte nach späteren Anschlägen werden ausdrücklich **nicht** als harmonischer oder rhythmischer Erfolg gewertet. Dass bei anderen Stilen kleine Velocityunterschiede schon an regulären bestehenden Anschlägen auftreten, beweist ebenfalls keine neue musikalische Gestaltung.

## Die konkreten Auswahlhürden

### Ein großzügiger Passungs-Veto vor den Präferenzen

[`ScoreEngine.h`, `weight()`](../../../Source/ScoreEngine.h#L504):

`fit = exp(-(dx² + 0,49·dy² + 0,64·dz²)/0,05)`

[`maybeSwitch()`](../../../Source/ScoreEngine.h#L2275) behält vor jeder eigentlichen Auswahl das aktuelle Material, solange:

`fit(current) / bestFit >= movementRetention`

[`DevelopmentAdapter.h`, `movementRetention()`](../../../Source/DevelopmentAdapter.h#L103) ergibt für die normale automatische Entwicklung **0,5**. Barry-Präferenzen und tatsächliche Unterschiede von Akkorden/Spielweisen gehen in diesen Veto nicht ein. `sourceHarmonicMove` merkt einen tatsächlichen Eingriff, wird am zugelassenen Wechselzeitpunkt konsumiert und beeinflusst später die Eintrittsberechnung. Es verleiht dem Benutzereingriff **keinen Vorrang gegenüber dem Veto**. Auch wiederholte echte Eingriffe können daher unbegrenzt abgewehrt werden.

| Diagonalposition X/Y | H01-Passung relativ zum besten Anker | Kandidaten für Neuauswahl | Ergebnis des Veto |
|---|---:|---:|---|
| 0/0 % | 1,000 | 2 | behalten |
| 5/5 % | 1,000 | 4 | behalten |
| 10/10 % | 1,000 | 5 | behalten |
| 15/15 % | 0,787 | 5 | behalten |
| 18/18 % | 0,561 | 5 | behalten |
| 20/20 % | 0,447 | 4 | Auswahl darf erfolgen |

Im 1-%-Raster des Quadrats 0–20 % erfüllt H01 an **437/441 Punkten** die 0,5-Regel. Diese Zahl ist eine Auswertung der bestehenden Formel mit exportierten Float-Ankern, keine neue Zielquote. Sie erklärt die besonders große praktisch unveränderte Fläche. An zwei Punkten darf ein bestehendes H01 sogar bleiben, obwohl es nicht mehr im dortigen Neuauswahlpool liegt: Zulassung und Beibehaltung verwenden unterschiedliche Schwellen.

Bei der alten langsamen Seed-23-Fahrt finden zwischen dem ersten tatsächlichen Eingriff und Viertelnote 64 **54 protokollierte Schlagprüfungen** statt. Alle 54 behalten H01; die geringste relative Passung beträgt noch ungefähr 0,700. Zusätzlich erfolgt an Viertelnote 32 die autonome Wahl desselben H01. Es fehlt also kein geplanter Dispatcher-Aufruf.

### Auch eine erlaubte Neuauswahl ist noch keine neue hörbare Absicht

[`candidates()` / `keepRatio()`](../../../Source/ScoreEngine.h#L460) bilden eine lokale räumliche Wolke. [`developmentPick()`](../../../Source/DevelopmentAdapter.h#L84) wählt darin deterministisch aus räumlicher Passung, Profilpräferenz, Hörerfahrung und einer Kontinuitätspräferenz von 1,12 für das aktuelle Material. Der Rang lautet sinngemäß `-log(unit(seed, recipe, position))/weight`.

Der Seed stabilisiert den Zufallsrang über benachbarte Koordinaten. Das ist für Wiedererkennbarkeit nützlich, lässt aber große Gewinnerregionen entstehen. Im gleichen Quadrat hat Barry sechs verschiedene Kandidatenmengen und zwei bis fünf Kandidaten. Trotzdem liefert **Seed 23 bei einer unabhängigen Kaltstartwahl an 435/441 Punkten wieder H01**, an sechs Punkten H22. Das ist kein universeller Anteil aller Seeds und kein Langzeitanteil; es ist die konkrete Wurfabhängigkeit dieses Falls.

Schon bei 5/5 kann H10 einschließlich seines Profilfaktors 1,6 ein höheres einfaches Auswahlgewicht als H01 besitzen. Der deterministische Zufallsrang kann dennoch H01 gewinnen lassen. Nur Gewichte zu erhöhen oder den Veto zu entfernen garantiert deshalb keine sinnvolle kleine Feldreaktion.

Außerdem wird der Rang bei tatsächlichen Auswahlaufrufen mit einer zeitabhängigen Positionskennung gebildet. Ein naives „bei jeder kleinen Bewegung einfach neu ziehen“ würde dadurch einen **anderen Zufallsversuch** auslösen, anstatt zuverlässig die Richtung der musikalischen Absicht abzubilden. Dies wird nicht empfohlen.

### Autonome Phrasenwahl umgeht die Bewegungsschranke

[`ensurePhrase()`](../../../Source/ScoreEngine.h#L2183) wählt für normale Acht-Takt-Phrasen unabhängig vom genannten Bewegungs-Veto neu. Direkt am Phrasenanfang kehrt `maybeSwitch()` anschließend zurück. Damit kann eine große Lücke an Schlagreaktionen bestehen und trotzdem alle acht Takte ein neuer Klang entstehen. Die Verbesserung einer Gesamtzahl an Akkordwechseln kann dieses Problem verdecken.

Nach einer autonomen Wahl kann die nächste Schlagprüfung ein geometrisch schlechter passendes neues Material sogar ohne neue Bewegung wieder ablösen. Im 5-%-Fall geschieht dies nach H26 an Viertelnote 64 bereits an 65 zurück zu H01. Das ist eine weitere Inkonsistenz zwischen autonomer Wahl und nachlaufender Bestandsschutzprüfung; hier dokumentiert, nicht repariert.

## Warum auch die Spielweise im unteren Barry-Feld stehen bleibt

[`rawBassPattern()`](../../../Source/ScoreEngine.h#L2399) gibt für Barrys Feldbegleitung bei effektiver Bassintensität unter **0,30** unmittelbar `BassHeld` zurück. [`choosePad()`](../../../Source/ScoreEngine.h#L2599) bleibt bei geringer Y-/Z-Lage bei `PadHeld`; rhythmische Alternativen werden erst in wesentlich höheren Bereichen wirksam. Dies überschreibt in diesem Bereich die sonst aus dem Material verfügbaren Grundmuster.

Bei Standard-Rollenintensitäten und Z=0 bleiben im ganzen Quadrat 0–20 % außerdem AR unter 0,30, beide melodischen Rollen unter 0,25 und Akzente unter 0,45 deaktiviert. Die gemessene Ebenenmaske ist durchgehend Fläche+Bass. **Ein aktivierter Motivschalter ist keine zusätzliche Einsatzfreigabe.** Hier blockieren weder komplexe Motivübernahmen noch gegenseitige Vordergrundreservierungen die Reaktion: Die betreffenden Rollen erreichen ihre Aktivierungsschwellen gar nicht.

Die vorhandenen Barry-Rhythmusstudien liefern ebenfalls keine passende Z=0-Auswahl im geschlossenen kleinen Quadrat: Die nächstgelegene ruhige Studie R01 liegt bei 45/15/10, außerhalb des zugelassenen Radius. R01 ist darüber hinaus ein einfacher Zweier-Bassanschlag, keine neue Fläche oder Melodie. Das rechtfertigt nicht das erzwungene Einschalten entfernter Figuren; es benennt die tatsächliche Lücke an differenzierter leiser **Ausgestaltung**.

Sustained-Voicing, Registergrenzen und Farbwahl können grundsätzlich andere musikalische Eigenschaften derselben ID liefern. Sie sind aber überwiegend diskret und werden physisch vor allem bei einem Akkord-/Einsatz-/Neustarttermin ausgeführt. Eine neue berechnete Voicing-Möglichkeit bedeutet noch keine Veränderung der bereits gehaltenen Noten. X steuert weiche, gerundete Registerpräferenzen; Z-Farberweiterungen greifen an Schwellen und sind bei Z=0 nicht verfügbar. Y ändert bei zukünftigen Anschlägen unter anderem Velocity; die laufende Ausdrucksgeste wird aus den bisherigen Anschlägen abgeleitet und nicht einfach durch laufendes Y ersetzt. Beim langen unveränderten Klang ist deshalb auch CC keine verlässliche unmittelbar reagierende Ersatzdimension. Eine globale Lautstärke- oder CC-Skalierung wäre ohnehin keine Lösung der musikalischen Aufgabe.

Tonbindungen halten gemeinsame Tonhöhen nach einem gültigen Wechsel. Sie verhindern im 20/20-Sprung nicht die Ablösung von C♯ durch die neue Farbe. Die aktuelle Evidenz rechtfertigt **keine** erneute Änderung von Ownership, Bindungen, Motivgedächtnis oder Basswiedereinstieg.

### Separater nachgewiesener Cache-Effekt

[`authoredRhythm()`](../../../Source/ScoreEngine.h#L2453) berechnet eine Wahl mit X/Y/Z, speichert sie aber nur unter Eintrittszeit, Szene, Harmonie-ID, Taktart und stabiler Harmoniezeit. **X/Y/Z fehlen in der Auswahl-Cache-Abhängigkeit.** Eine reine Feldänderung kann deshalb eine frühere Rhythmuswahl einschließlich „keine Studie“ erhalten, bis ein anderer Schlüssel wechselt.

In der exakt wiederholten 0→35-Fahrt wäre R01 ab ungefähr Viertelnote 82,75 passend. Die bestehende Cacheauswahl bleibt jedoch leer und wird erst an der Phrasengrenze 96 neu berechnet: 53 Beobachtungsintervalle, ungefähr **13,25 Schläge bzw. 7,95 Sekunden**. Das liegt bei ungefähr 22/22 %, also unmittelbar außerhalb des eigentlichen 0–20-Problems. Im geschlossenen 0–20-Quadrat wäre auch die frisch ausgewertete Rhythmuswahl leer. Diese eingefrorene Auswahl darf daher nicht als alleinige Erklärung des 16-Takt-Stillstands ausgegeben werden.

Diese Cachebindung besteht bereits seit der Barry-Vokabularintegration `24f3c13`; sie wurde nicht erst durch die letzte V9-Ankeränderung eingeführt. Unter der gewünschten neuen Wechselraster-Semantik ist sie eine konkrete Aktualisierungslücke. Dies ist eine Folgeaufgabe zur Aktualisierung einer bestehenden Auswahl, kein Anlass für eine weitere Barry-Sonderregel. Die tatsächlich laufende Figur und ihre nächste mögliche Artikulation bleiben dabei von einer bloßen Cacheberechnung zu unterscheiden. **In diesem Auftrag keine Korrektur vorgenommen.**

## Gilt das Wechselraster in allen Stilen gleich?

Die Hostparameter erreichen `Settings` in [`PluginProcessor.cpp`](../../../Source/PluginProcessor.cpp#L344). Eine geänderte Einstellung führt in `Generator::process()` sofort zu einer Planungsprüfung. `nextBoundary()` registriert unswingbare metrische Gruppen, `isChangePoint()` bestimmt daraus das Wechselraster. Die technische Eingangsübermittlung ist von der musikalischen Zulassung zu unterscheiden.

| Bereich | Tatsächliche Semantik |
|---|---|
| Harmonie normaler Stile | Am Wechselraster prüfen, anschließend rohe Beibehaltung; neue Wahl nicht garantiert |
| Normale autonome Phrasen | Eigene Phrasenzeitpunkte, unabhängig vom Bewegungs-Veto |
| Dark Synth / Goldsmith mit unabhängiger Harmonie | Zusätzlich eigene Quellzyklusgrenzen; nicht alle Ablösungen folgen der normalen Acht-Takt-Regel |
| Rollenaktivierung mit Trägheit | Neue Einsätze grundsätzlich am Taktanfang; Abschaltung zusätzlich Mindestspielzeit/Hysterese |
| Barry-Quellrhythmik | Auswahlcache an Harmonie-/Phrasenkontext gebunden, XYZ-Änderung derzeit keine Cacheinvalidierung |
| Herrmann-/Goldsmith-Schichten | Bestehende Gruppe bis Gruppenende; passende Figur oft bis zum eigenen Periodenende; andere Eigenschaften teils ohne neue Harmonie erreichbar |
| Dark-Synth-/Goldsmith-Sequencer | Gültige bestehende Quellen werden weitergeführt; Domänen-/Harmonieprüfung und vollständige Zyklen haben eigene Regeln |
| AUTO-Stock-Arp/Bass | Teilweise Material-/Phrasenwahl, teilweise direkte Schwellen; kein gemeinsamer Feld-Commit für alle Spielweisen |
| Ausdruck, Velocity, Tonbindungen | Eigene Ausführungsbedingungen; keine garantierte neue Harmonie oder neue Figur |
| CUSTOM | Eigener quantisierter Favoritenwechsel über `changeDeadline()`, mit Einheitenübergabe; das normalisierte Lieblingsmaterial fixiert zudem seine Quellkoordinaten |
| ALTERNATIVE / ZURÜCK / Hold | Bewusste Ideenbindungen und jeweilige Validierung; in den Kernmessungen nicht aktiv |

Quellen: [`prepareLayers()`](../../../Source/LayerAdapter.h#L163), [`prepareSequences()`](../../../Source/SequenceAdapter.h#L442), [`InterpretationAdapter.h`](../../../Source/InterpretationAdapter.h#L73), [`CustomIdentityAdapter.h`](../../../Source/CustomIdentityAdapter.h#L171).

Die stärkeren Erhaltungsregeln der speziellen Quellen sind fachlich teils berechtigt, etwa für vollständige Figuren oder unabhängige Pedale. Ihre **Auswahlgültigkeit** darf aber nicht mit einem pauschalen Vorrang vor jedem neuen Benutzerziel gleichgesetzt werden. Sie besitzen derzeit keine gemeinsame Zusage bezüglich WECHSEL. Eine globale Abschaffung dieser Regeln oder Tonbindungen folgt aus dieser Untersuchung nicht.

### Kausaler Kontrollvergleich aller acht Stile

Seed 23, 32 Takte; einmaliger Sprung 0/0→10/10 % an Viertelnote 8. „Keine“ bedeutet keine solche Differenz gegenüber dem gleichzeitigen Nichtstun innerhalb dieses Versuchs, nicht dauerhafte generelle Unfähigkeit des Stils. Alle Angaben sind Viertelnoten ab Transportstart.

| Stil | Harmonie-/Materialreaktion vor erster Phrasengrenze 32? | Erste physische Flächen-Tonklassendifferenz | Erste Bass-Tonhöhendifferenz |
|---|---|---:|---:|
| Neutral | Nein, alle 24 regulären Prüfungen 8–31 behalten | keine | keine |
| Barry | Nein, alle 24 behalten | 32 | 32 |
| Herrmann | Ja, Auswahl an 8 | 8 | 8 |
| Williams | Nein, alle 24 behalten | keine | keine |
| Morricone | Nein, alle 24 behalten | 40 | 40 |
| Dark Synth | Nein, alle 24 protokollierten Prüfungen behalten | keine | keine |
| Goldsmith | Harmonie bleibt; unabhängige Schichtreaktion an 8 | 8 | 8 |
| 80s Pop-Rock | Nein, alle 24 behalten | 97 | 98 |

Die 23 statt 24 regulären Goldsmith-Prüfungen im Rohprotokoll erklären sich durch einen eigenen Quellenzykluspfad. Seine tatsächliche direkte Reaktion ohne neue Harmonie ist gerade ein Gegenbeleg zur Annahme „nur vollständiger Wendungswechsel kann musikalisch reagieren“.

Auch die Materialdichte ist unterschiedlich: Bei diesem Wurf und Z=0 besitzt Neutral im gesamten 1-%-Quadrat nur einen zugelassenen Katalogkandidaten (1004); Williams ein bis zwei, die Kaltstartwahl bleibt überall 40034; Dark Synth zwei, die Wahl bleibt überall 61035. Ein schärferes Harmonie-Veto kann bei nur einem Kandidaten oder demselben Gewinner allein keine neue leise Zielausprägung schaffen. Die spezifischen späteren Klangverläufe und ihre Qualität sind davon zu unterscheiden.

Bei Barry ändern die Raster Schlag/Takt/zwei/vier Takte nichts an der ersten Pitchreaktion des 10-%-Eingriffs: jeweils erst an 32. Das spricht gegen die falsche Erklärung, die DAW habe schlicht das falsche Raster geliefert. Beim deutlichen 20-%-Sprung funktioniert der Unterschied: Schlag/Takt/zwei Takte lassen an 8 zu; das Vier-Takt-Raster erst an 16. Die Werte hängen hier bewusst von der gewählten Eingabezeit ab.

## Eignung des bisherigen Auswahlprinzips

Als Auswahl eines passenden musikalischen **Zustands** und für autonome Entwicklung ist die XYZ-Wolke mit deterministischer Materialwahl brauchbar. Als alleiniger Mechanismus eines feinfühlig spielbaren Instruments ist sie **nicht ausreichend**. Die Nachteile sind strukturell:

- Große stabile Voronoi-/Zufallsgewinnergebiete besitzen keine eigene innere Gestaltung.
- Unterschiedliche räumliche Ziele bleiben bei der Bestandsschutzprüfung praktisch gleichwertig.
- Das System bewertet vor allem die komplette Vorlage, nicht die **jetzt hörbar gewünschte Veränderung** ihrer Ausgestaltung.
- Der identische Benutzerregler WECHSEL trifft auf mehrere nicht abgestimmte Ausführungsregeln.

Endliches Vokabular und quantisierte MIDI-Tonhöhen können nicht für jedes Pixel einen neuen Akkord bereitstellen. Das ist auch kein musikalisches Ziel. Es braucht jedoch sinnvolle unterschiedliche Ausprägungen innerhalb einer Region und eine nachvollziehbare Übernahme **tatsächlich unterschiedlicher** Absichten. Die vorliegenden Anker definieren im unteren Bereich zu oft dieselbe hörbare Kombination: dunkles Tonikafeld, gehaltene Fläche, gehaltener Bass. Mehrere vorhandene Folgeakkorde allein lösen das nicht.

## Möglichst einfache Lösungsrichtung – noch nicht implementiert

**Empfohlen ist ein gemeinsamer, begrenzter Folgeschritt zur Bedeutung des vorhandenen Wechselrasters, keine V12-Barry-Regel.**

1. **Benutzerabsicht und autonome Weiterentwicklung im bestehenden Pfad sauber trennen.** Die bereits vorhandene Bewegungserkennung und das bestehende Deadline-Raster verwenden. Bei einer tatsächlich geänderten musikalischen Absicht darf der starre 0,5-Veto nicht ungeprüft dieselbe Entscheidung wie bei autonomem Erhalt erzwingen. Autonome Phrasenwahl bleibt separat. Keine neue Uhr oder allgemeine Planungsplattform.
2. **Am zugelassenen Zeitpunkt die hörbaren Eigenschaften vergleichen, nicht zwingend eine andere ID fordern.** Der aktuelle Kontext kann bleiben, während eine vorhandene andere Besetzung, Registerverteilung, passende Bass-/Bewegungsfigur oder harmonische Färbung wirksam wird. Wo dafür vorhandene Werte keinen Unterschied vorsehen, genügt eine andere Zufallswahl nicht. Für die leise Region müssen unterschiedliche musikalische Ausprägungen ausdrücklich aus vorhandenem Material abgeleitet werden. Welche Ausprägung stilistisch richtig ist, bleibt eine begrenzte musikalische Entscheidung und benötigt einen kontrollierten Hörvergleich.
3. **Kein neuer Wurf pro Bewegung.** Dasselbe musikalische Grundmaterial und derselbe Seed sollen einen vergleichbaren Zielzustand ergeben. Zeitabhängiges Ziehen an jedem Schlag ist keine verlässliche Richtungsteuerung. Die bestehende Rangbildung muss für explizite Bewegung hinsichtlich dieser Bedeutung geprüft werden, statt einfach häufiger aufgerufen zu werden.
4. **Gültigkeitsprüfung von Aufführungsbesitz trennen.** Der Rhythmuscache muss eine geänderte Auswahlabsicht erkennen können; gehaltene gültige Töne brauchen deshalb keinen Neuanschlag. Vollständige Motiv-/Sequencerzellen behalten ihren fachlichen Schutz, dürfen aber nicht die bloße Prüfung des nächsten geeigneten Ziels auf unbegrenzte Zeit verhindern. Vorhandene Übergangs- und Eigentümerpfade verwenden, keine weitere Kompensationsschicht.
5. **Den ersten Versuch eng halten.** Zuerst ein gemeinsam verwendeter Eingriffspfad und wenige vorhandene, tatsächlich unterschiedliche leise Ausprägungen; Nachweis an Barry und mindestens einem Nicht-Barry-Stil. Keine gleichzeitige Überarbeitung aller Motive, Bindungen, Schichten oder Klangbibliotheken. Den getrennten Barry-Cachefehler als gezielte Korrektur prüfen; keine neuen Harmonien nötig, solange die vorhandenen Möglichkeiten nicht wirksam erreichbar sind.

Nicht empfohlen: Retention pauschal auf 1 setzen; bei jeder minimalen Bewegung eine andere ID erzwingen; Akkorddauern global kürzen; jeden Akkord neu anschlagen; dauerhaft mehr Rollen aktivieren; CC/Velocity als Ersatzreaktion; nachträgliche Aktivitätsquoten; weitere Schutz- oder Warteebenen; profilweise Kopien derselben Reaktionslogik. Die früheren V7/V8-Vergleiche mit zerlegten Mehrakkordverläufen bleiben Gegenbelege für „mehr Wechsel = bessere Spielbarkeit“.

### Abnahmekriterien eines solchen Folgeversuchs

- Gepaarte Abläufe mit identischer Zeitachse und identischem Seed bleiben die Grundlage. Autonome Akkordwechsel werden getrennt markiert.
- Das am eingestellten Wechselzeitpunkt vorgesehene **hörbare Ziel** ist benennbar und seine tatsächliche MIDI-Ausführung nachweisbar. Ein neuer Name oder eine andere ID genügt nicht.
- Kleine und große, an- und absteigende Bewegungen, Richtungswechsel und anschließendes Halten prüfen. Stationäres Spielen muss weiter eigenständig musikalisch leben können.
- Keine Auswahl allein wegen eines neuen Zeit-Zufallswerts; kein periodisches Hin-und-her-Wechseln ohne Benutzerziel.
- Bleibt ein vollständiger gültiger musikalischer Gedanke bewusst erhalten, muss trotzdem erklärt sein, welche passende Eigenschaft die neue Absicht am Raster hörbar aufnimmt. Andernfalls erfüllt dieser Fall die gewünschte Bedienungssemantik nicht.
- Mute/Solo, manuelle Spielweisen, echte Pedale, gehaltene Gemeinsamtöne, vollständige Figuren, Custom-Identität und feste Trigger respektieren. Bei einer tatsächlich unzulässigen Alternative nicht beliebige Töne erzwingen.
- Anschließend praktische Studio-One-Abnahme auf Spielbarkeit, nicht auf eine möglichst hohe Wechselzahl.

## Prüfstand und Grenzen

126/126 Protokollierungs-Neutralitätsvergleiche bestanden; acht Stile mit 512/3600 Samples bei identisch vorgegebenen Eingabezeitpunkten: identische Ereigniswerte, maximal ein Sample Zeitrundungsabweichung. Alle tatsächlichen MIDI-Notenbilanzen geschlossen, acht exportierte SMFs vollständig rückgelesen. [Kausale MIDI-Paare](grid-response-audit/results/CAUSAL_MIDI_PAIRS.zip).

Das sind **gezielte Diagnoseprüfungen**, keine erneute Windows-/Sanitizer-/Live-/Export-Gesamtabnahme. Die Fixture nutzt den echten Generatorpfad, aber keinen neuen Windows-Pluginbuild und keine Studio-One-Automation. Die aktuelle Parameterweitergabe und die allgemeinen CUSTOM-/Sequencerpfade sind zusätzlich im Quellcode geprüft. Eine neue umfassende CUSTOM-Messmatrix, sämtliche Instrumentenbeschränkungen, CC-Library-Akustik und alle Transpositionen sind nicht Gegenstand dieser Ursachenklärung. Kein neues Produktverhalten wurde eingeführt. Eine endgültige Aussage zur musikalischen Qualität einer erst vorgeschlagenen Lösung wird nicht vorweggenommen.
