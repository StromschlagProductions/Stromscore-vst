# Getrennte Morphing-Versuche B1/B2 – 4.1

Arbeitsgrundlage: Runtime a2358685, Morphingaudit 2cc6bc4a. Keine Übernahme in die Performanceentwicklung oder deren Windowspaket. Keine N01/N02-Korrektur, kein Eingriff in Goldsmith U01. Die installierbare 4.1-Rückfallreferenz bleibt unverändert.

## B1: Dauerkonflikte und musikalische Rollen

Alle 23 Konfliktquellen wurden gegen Originalabsicht, tatsächliche importierte Figur, Rollenvertrag und vorhandene Alternativen geprüft. Einzelfälle und Originalereignisse: `B1_SOURCE_REVIEW.md`, `evidence/SOURCE_REVIEW_23.json`.

Die 13 Goldsmith-Konflikte sind tatsächlich zu lang gehaltene Akkordfiguren auf KF. Ein monophoner Bass ist dafür kein gleichwertiger Ersatz. Bei mehreren Quellen existieren bereits dauerngültige LF-Fassungen (91120,91130,91180,91190,91360) oder rhythmisch entsprechende Bassfassungen. Diese bleiben erhalten. Sie ersetzen nicht stillschweigend den Akkordsatz. Für die übrigen Quellen würde eine LF-Neuzuweisung teilweise auch von den kanonischen Rollen abweichen. Kein Goldsmith-Patch und keine großzügigeren Dauergrenzen.

Shore R09 bleibt als vollständiger ternärer Wiegebass zunächst zurückgestellt. R13/R16/R35 enthalten klingende Nachklänge oder Harfenfiguren; eine vollständige AR-Neuzuweisung verändert Instrumentierung und Vordergrundkoordination. X-MAS R12 enthält echte 160-Tick-Verzierungen: weder Verlängerung noch globale TU-Untergrenzenabsenkung ist eine zulässige Reparatur.

### Lokaler, voneinander isoliert reproduzierbarer Versuch

Nur die fünf priorisierten Shore-Quellen werden anders geroutet:

| Quelle | Absicht | Versuch | Musikalisches Risiko |
|---|---|---|---|
| 101111 / HS-R11 | Hymnenpuls, ausdrücklich Viertel ohne Pause/legato | KF → LF | Lange Patches müssen Viertelpulse natürlich artikulieren können; hörbare Neuanschläge entstehen |
| 101193 / HS-R19 | Prozession in halben Noten, Grundton/Quinte | KB → LB | Wechsel von kurzem zu langem Basspatch, keine neue Bassstimme |
| 101211 / HS-R21 | Langsamer Trauermarsch mit punktierten Halteklängen | KF → LF | Rhythmischer Akkordträger übernimmt LF; ändert Textur und Begleitung |
| 101261 / HS-R26 | Punktierte Heldengeste mit anschließendem Halteklang | KF → LF | Gemischte 720/240/960/1920-Tick-Figur kann einem realen Long-Patch zu schnell sein |
| 101283 / HS-R28 | Vier Takte Entwicklung von Halben bis Achteln | KB → LB | Ganze Figur bleibt 15360 Ticks lang; spätere Achtel können für einen Long-Basspatch ungeeignet sein |

Kein neuer Quellinhalt, kein neuer Parallelverbraucher. Es ändern sich ausschließlich fünf `part`-Zuordnungen und deren korrespondierende Plätze in den bestehenden Morphing-Bündeln. Alle Notenanfänge, Dauern, Tonabsichten, Velocities, Perioden und Gruppierungen bleiben identisch. `B1_CONTRACT_COMPARISON.json` belegt exakt fünf veränderte Verträge, alle ohne Dauerkonflikt; Diffs und Buildherkunft liegen daneben. Alle normalen Harmonie-, Register-, Polyphonie-, Mute-/Solo- und Eignungsprüfungen bleiben wirksam. Kein erzwungener Katalogindex.

35 reale Plugin-Eingabeverläufe: 22 vollständige geordnete MIDI-/CC-Ausgaben unverändert, 13 Shore-Verläufe verändert. Sämtliche zehn Nicht-Shore-Kontrollen einschließlich Goldsmith und beider abgenommenen Barry-Referenzen bleiben bytegleich. Keine hängenden Noten, verwaisten Note-offs oder physischen Doppelbelegungen in diesen Aufzeichnungen. Vorhandene Null-Gates werden weder nachträglich gefiltert noch als Zielgröße behandelt.

### Die acht priorisierten Familien im normalen XY-Spiel

| Familie | Tatsächlich neu hörbare priorisierte Quellen | Note-ons vorher → Versuch (alle Rollen) |
|---|---|---|
| MF07 | 101193 | 154 → 161 |
| MF11 | 101111 | 258 → 219 |
| MF12 | 101283 auf diesem Weg weiterhin nicht zugelassen | 87 → 75 |
| MF22 | 101111 und 101261 | 247 → 217 |
| MF26 | 101283 | 177 → 186 |
| MF28 | 101111 | 124 → 139 |
| MF29 | 101211 | 199 → 171 |
| MF30 | 101193 (vorgesehene Quelle) | 207 → 200 |

Alle fünf Quellen werden in mindestens einem gewöhnlichen Feldweg tatsächlich zugelassen und ausgegeben. Ein gültiger Dauervertrag erzwingt jedoch keine bestimmte Quelle: Harmonie, vollständiges Bündel und natürliche Auswahl bleiben maßgeblich. MF12 wird ausdrücklich nicht durch eine erzwungene Quellenauswahl „repariert“. Bei MF30 ist101193 die tatsächlich deklarierte Zielquelle;101211 gehört zu MF29.

**Konkrete Grenze des Rollenversuchs bei MF12:** Auf q12 wird Gruppe28 und Harmonie100062 gewählt,101283 aber nicht als LB-Figur ausgeführt. Diese Harmonie besitzt ausdrücklich `pedal=0`. Der bestehende Verbraucher reserviert LB für dieses unabhängige Pedal und unterdrückt dort alternative LB-Figuren. Der ursprüngliche KB-Verbraucher hätte die bewegte Figur grundsätzlich neben dem Pedal spielen können; die bloße vollständige Verlagerung nach LB ist für diese Nachbarschaft daher musikalisch ungeeignet. Die Schutzregel wird nicht gelockert. Die Figur ist damit nicht „repariert“, obwohl ihr Dauervertrag nun passt. Dagegen wird sie auf MF26 und anderen normalen Feldfahrten tatsächlich ausgegeben. Beleg: `B1_MF12_PEDAL_CONFLICT.json`.

**Konkretes MF22-Beispiel:** Bei q9 erklingt zuvor KF 55/59/62/67 mit Velocity58 bis q9,5 über dem gehaltenen Klang. Im Versuch ist Gruppe11 aktiv: LF 55/59/67 wird auf q9, q10, q11 neu artikuliert, mit Velocity50/56/50 und Vierteldauern. Auf q12 wird Gruppe26/Quelle101261 erreicht: unter anderem LF54 mit Velocity100, erneuter LF54-Anschlag auf q12,75 mit76, anschließend LF62/66 auf q13 mit92. Die komponierten Werte sind unverändert; ihre neue Instrumentenrolle ändert aber die hörbare Balance. Insbesondere die Velocity100 auf LF ist ein Grund für akustische Vorsicht. Mehr Morphing-Zulassung bedeutet hier nicht automatisch bessere Musik.

**Bewertung:** R11/R19 sind die am klarsten begründeten Rollenversuche. R21 ist plausibel, R26/R28 benötigen ausdrücklich eine Prüfung mit den tatsächlich verwendeten Instrumenten. Keine pauschale Übernahme dieses Fünferpakets empfohlen. Gespeicherte Shore-Spielarten in CUSTOM könnten bei einer späteren Datenübernahme ebenfalls von der geänderten Rolle betroffen sein; dafür liegt hier keine musikalische Freigabe vor. Die lokalen Rollenversuche sind keine flächendeckende Instrumenten-/Transport-/Zwölftonartenabnahme. Die MIDI-A/B-Dateien dienen der späteren musikalischen Entscheidung. Es wurde keine akustische Patchfreigabe behauptet.

## B2: Barry-Korridor2 bei q52

Der isolierte Codeversuch erhält eine bereits laufende Harmoniephase ausschließlich beim Eintritt in eine nichtkontextuelle Artikulationsfamilie, wenn dieselbe mehrakkordige Wendung und ihre Zeitleiste bereits laufen. Neue Ideen, Ersteintritte, Farb- und andere Übergangsfamilien behalten die ursprünglichen Regeln. Keine q52-Sonderkonstante und keine neue Phase/Zeitverwaltung. B2 enthält keinen B1-Rollenpatch.

Im reproduzierten Verlauf `s1-diagonal` läuft H07/30007 seit q49. Beim Eintritt in Korridor2 auf q52 setzt die Ausgangsversion den Ursprung von Tick47040 (q49) auf Tick30720 (q32) und springt von Slot0 auf Slot1. Der Versuch behält Tick47040 und Slot0.

Tatsächliche Note-ons auf q52:

| Rolle | Ausgangsversion | Phasenerhalt |
|---|---|---|
| LF | zusätzlicher Ton58, Velocity56 | kein zusätzlicher58-Anschlag; gemeinsame vorhandene Töne bleiben |
| LB | 58, Velocity72 | 50, Velocity72 |
| AR | 81, Velocity69 | 77, Velocity69 |

Auf q53 setzt LB entsprechend mit58 bzw.50 fort. Es handelt sich um einen tatsächlichen anderen harmonischen Verlauf, keine neutrale Fehlerbereinigung. Im Gesamtbeispiel entstehen232 gegenüber231 Note-ons; beide Notenbilanzen sind vollständig. Die bewährten geführten Farbnoten und rhythmischen Eintrittsartikulationen der direkten Barry-Referenzwege müssen geordnet MIDI-/CC-bytegleich bleiben; **alle 220 Auditverläufe wurden dafür wiederholt: 219 bleiben geordnet MIDI-/CC-bytegleich, ausschließlich `s1-diagonal` ändert sich. Beide abgenommenen direkten Barry-Referenzwege sowie alle anderen Profile und CUSTOM bleiben vollständig bytegleich.** Keine hängenden Noten, verwaisten Note-offs oder physischen Doppelbelegungen. Die vollständige Kontrollmatrix liegt unter `RESULTS_b2.json`.

**Bewertung:** Der Phasenerhalt vermeidet hier einen künstlichen Sprung innerhalb bereits laufenden Materials. Ob dieser konkrete Zusammenhang beim Spielen musikalisch bevorzugt wird, ist anhand des Hörbelegs zu entscheiden. Keine allgemeine Phasen- oder Eintrittsregel und keine Produktübernahme.

## Hörbelege und Reproduktion

`MORPHING_EXPERIMENTE_MIDI.zip`: zehn vollständige SMFs, fünf A/B-Paare (Shore MF07,MF22,MF26,MF29 und Barry q52). Hinweise und Cuepunkte in `listening/README.md`. `LISTENING_AND_EVENTS.json` enthält Hashes, tatsächliche Ereignisfolgen und rollenbezogene Gatezeiten.

B1 baut a2358685 plus `tools/B1_SOURCE_ROLES.json`, B2 baut den eigenen Commit4453621f ohne diesen Overlay. Die vollständigen Eingaben und geordneten Rohereignisse liegen in `recordings/`. Die dabei erfassten Zeiten entstehen teilweise bei parallelen Korrektheitsläufen und sind **keine Performance-Abnahme**. Keine Runtime-Musik aus diesen Versuchen gelangt in den A-Performancebuild.

Klarstellung der Arbeitsnotiz: MF30 referenziert101193, nicht101211. Versuchsoverlay und Messungen hatten bereits die korrekte Zuordnung; korrigiert ist die Benennung im Ergebnistext.
