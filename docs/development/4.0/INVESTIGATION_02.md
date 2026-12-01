# STROMSCORE 4.0 – Auftrag 02: Musikalische Identität und gemeinsame Weiterentwicklung

Stand: 01.12.2026. Referenz: `5a17f8f`, Branch `develop/stromscore-4.0`.

## 1. Ergebnis und Untersuchungsgrenze

Die gemeinsame Engine besitzt bereits wesentlich mehr musikalisches Material und zeitliche Entwicklung, als die Bedienbegriffe **VARIATION** und **ABWECHSLUNG** verständlich ausdrücken. Es fehlt vor allem eine zusammenhängende Beschreibung der gerade gespielten musikalischen Idee und ihrer Übergänge. Diese Lücke lässt sich durch Wiederverwendung vorhandener Pläne schließen; eine neue Kompositionsengine ist dafür nicht gerechtfertigt.

Die wesentlichen Befunde:

1. VARIATION ist ein mehrfach verwendeter deterministischer Auswahlindex, kein Katalog von 16 fertigen Arrangements. Er beeinflusst neben musikalischen Entscheidungen auch Velocity-Abweichungen. Unterschiedliche MIDI-Prüfsummen beweisen deshalb keine unterschiedlichen Spielarten.
2. ABWECHSLUNG verbreitert primär den harmonischen Kandidatenraum. Sie ist weder ein allgemeiner Regler für musikalische Entwicklung noch ein einheitlicher Regler für Wechselhäufigkeit. Bei hohen Werten erlaubt die Wechselhysterese sogar längeres Beibehalten einer beim XYZ-Fahren schlechter passenden Wendung.
3. Schon ein unveränderter Variationswert erschließt über Zeit und XYZ-Bewegungen einen großen Teil des beobachteten Vokabulars. Die Begrenzung auf 16 ist keine musikalische Inventargrenze, sondern eine Begrenzung des exponierten Auswahlindex.
4. Bei Dark Synth sind Übergangsprobleme im tatsächlichen Ausführungspfad reproduzierbar. Harmonieverträglichkeit kann eine laufende Sequenz neu zulassen, ersetzen oder verwerfen; ein neu ausgewählter langer Zyklus kann spät in seiner szenenbezogenen Phase beginnen. Ein gemeinsamer musikalischer Übergabeplan zwischen Liegebass und Figur fehlt. Ein genereller Verlust des Phasenursprungs ist dagegen **nicht** nachgewiesen.
5. „Alternative“, natürliche Entwicklung, Harmony Lock und Merken benötigen denselben beschlossenen musikalischen Plan. Vier voneinander unabhängige Zufalls-/Speicherfunktionen würden die bestehende Unvorhersehbarkeit vergrößern.

**Es wurden ausschließlich Diagnosewerkzeuge, Untersuchungsdaten und dieses Konzept hinzugefügt.** Produktcode, GUI, Datenkataloge, Auswahlregeln und musikalische Ausgabe bleiben unverändert. Kein neuer Windows-Build und keine erneute vollständige technische Abnahme. Die praktische Studio-One-Abnahme von Auftrag 01 bleibt offen. Der [MASTERPLAN](MASTERPLAN.md) einschließlich Ausdruck, Custom-Feldern, Remote, separatem LIVE-Projekt und späteren Profilen bleibt verbindlich; hier wird nichts davon vorzeitig implementiert.

## 2. Belege und Reproduzierbarkeit

Vollständige Methodik, Rohdatenlegende und Aufrufe: [auftrag02/README.md](auftrag02/README.md).

| Untersuchung | Umfang | Was damit belegt wird |
|---|---:|---|
| Längere statische Renderings | 384 × 128 Takte | Acht Stile × 16 Variationen × 10/50/100 % Abwechslung; Wendungsfolgen, gespeicherte Begleitpräferenzen, Sequenzreferenzen und vollständige MIDI-Strom-Prüfsummen |
| Tatsächliche MIDI-Paarvergleiche | 32 × 32 Takte | Variation 1/2 pro Stil bei 10/100 %; Tonhöhen, Anfänge und Enden ohne Verwechslung mit Velocity-/CC-Unterschieden |
| Dichtes Auswahlsampling | 125 XYZ-Punkte × 8 × 3 × 16 | 48.000 Kandidatenabfragen und 768.000 reale Auswahlentscheidungen, jeweils 16 zeitliche Salts |
| Laufende Variationswechsel | 8 × 64 Takte | Wechsel 1↔2 alle acht Takte innerhalb derselben laufenden Szene; gespeicherte Motive und Harmoniereferenzen |
| Dark-Synth-Produktionspfad | 3 × 64 Takte | Reale Note-ons/-offs, harmonische Zustände, genaue Aufnahme-/Ablösezeitpunkte und Gründe im untersuchten Sequenzzweig |
| Diagnosekontrolle | 32 + 8 exakte Ereignisvergleiche | Beobachteter Generator gegen unveränderten Generator; Beobachter verändert den musikalischen Ereignisstrom nicht |

Gemeinsame Einstellungen: D, 4/4, 100 BPM, 48 kHz, Block 1920 Samples; unbegrenzte Wiedergabe ohne Aufbau, Fahrt oder Szenenende; Auto-/Follow-Einstellungen, Benutzeroktaven 0, Standardkanäle 1–9, beide Motivschalter und Hauptmelodie aktiv, CC-Ausgabe aus. Statische XYZ-Position: **0,45/0,65/0,45**. Abweichende Bewegungspfade stehen exakt im Diagnoseprogramm. Keine erzwungenen Wendungsindizes.

Die gewählte Blockgröße ist ein Messinstrument, keine neue Performanceempfehlung. Hier werden musikalische Entscheidungen untersucht, keine Echtzeitspitzen. Frühere umfassende technische Abnahme siehe [IMPLEMENTATION_01.md](IMPLEMENTATION_01.md); sie wird nicht nochmals als neue Prüfung ausgegeben.

Grenzen: Das 5³-Raster prüft einschließlich aller Randflächen viele, aber nicht sämtliche kontinuierlichen Positionen. 16 Salts sind keine vollständige Zufallsraum-Aufzählung. Kandidatenfreigabe garantiert nicht, dass nachgelagerte Instrumenten-/Rollenprüfungen jeden Eintrag hörbar realisieren. Wendungs-IDs können harmonisch ähnliche Materialien bezeichnen. Eine Quellenreferenz im Plan beweist keinen hörbaren Anschlag. Externe Studio-One-Patches wurden nicht gemessen; keine musikalische Qualitätsabnahme durch den Entwickler.

## 3. Tatsächliche Wirkung von VARIATION

### 3.1 Datenfluss und Entscheidungen

APVTS-Parameter `variation`, Werte 1–16, wird über `StromscoreProcessor::currentSettings()` in `Settings.variation` übernommen. Begrenzung im Generator: [ScoreEngine.h](../../../Source/ScoreEngine.h), `process()`, Zeilen 506 ff. Die GUI-Zahl ist kein eigenes Profil und keine Material-ID.

| Bereich | Tatsächlicher Verbraucher | Musikalische Bedeutung und Grenze |
|---|---|---|
| Harmonie | `Generator::pick()`, `ensurePhrase()`, `maybeSwitch()`; ScoreEngine.h:461, 1936, 1983 | Variation wird mit Phrase beziehungsweise Wechsel-Salt gehasht und zieht aus dem aktuell passenden Pool. Kein eigener Akkordvorrat je Nummer. |
| Einstieg/Aufbau | `autoEntry()`, `updateScene()`, Zeilen 345–381, 914 ff. | Seed/Variation beeinflussen den automatisch gewählten Einstieg; Reihenfolge und Ausdünnung wirken indirekt auf Rollen. Im hier vorrangigen unbegrenzten Betrieb ohne Aufbau ist dieser Effekt nicht aktiv. |
| Stock-Arpeggio | `chooseArp()`, Zeilen 2061 ff.; Bewegungsauswahl um 3535 | Wahl zwischen bevorzugten Figuren und Bewegungsphasen; manuelle Figur/Rate haben Vorrang. Kein universeller „neues Arpeggio“-Befehl. |
| Bass | `rawBassPattern()`, `chooseBass()`, `prepareBassPhrase()`, Zeilen 2070–2165 | Vorlagenpaar und Phrasenentscheidungen; Intensität, manuelle Wahl, Pedale, eigene Quellen und Follow begrenzen die Wirkung. |
| Fläche | `choosePad()` um 2250, `prepareVoicingPlan()` um 2587 | Vor allem indirekt durch die Wendung und verfasste Rhythmusquellen. Keine überall vorhandene unabhängige Variation der Fläche. Automatische Umkehrung eigener Akkorde benutzt ebenfalls einen Hash. |
| Akkordbesetzung | `chordDisposition()` um 2655 | Pop-Pfad wählt vollständige/offene/reduzierte Besetzungen aus einer Policyfolge mit Phrase und Variation. Akkordfarbe und Stimmenzahl sind verschiedene Entscheidungen. |
| Verfasste Rhythmik | `authoredRhythm()`/`authoredRhythmCache`, `roleRhythm()`, LayerAdapter.h | Barry wählt seine verfasste Rhythmusquelle aus XYZ/Metrum/harmonischer Stabilität, **nicht direkt aus Variation**. Williams benutzt unter anderem `hashInt(1447, Phrase)`. Herrmann-/Goldsmith-Schichten verwenden Quellen-/Gruppen-Hashes. Ausführung bleibt an Harmonie, Instrumente, Handwahl und Rollen gebunden. |
| Melodisches Material | `motifSeed()` um 1062, `authoredMotif()` um 1500/1559, `popHook()` um 3992 | Auswahl initialer Figuren; bereits aufgenommenes Motivmaterial wird nicht durch jede Änderung der Zahl zu einem neuen Original. |
| Freie Linien | `counterLine()` um 3919 | Variation beeinflusst die Präferenz bei der konkreten Zieltonwahl. Phrasenplanung und Harmonieprüfung bleiben maßgeblich. |
| Sequencer | [SequenceAdapter.h](../../../Source/SequenceAdapter.h):313–351, `prepareSequences()` | Quellenwertung benutzt Variation; `revision` ist derzeit diese Zahl. Änderung kann laufende Quellen sofort zur Neubewertung/Freigabe bringen. Bei jeder dritten Nummer wird ein geeignetes AR-/GS-Komplementpaar bevorzugt. |
| Einzelereignisse/Antworten | `prepareFigureEvent()`, SequenceAdapter.h:37–150 | Quellenauswahl und Echooperation; letztere verwendet auch den Verlauf und tatsächlich gehörte Töne. |
| Akzente | `tupfer()`/Stich-Pfad, ScoreEngine.h um 2775–2875 | Zeitpunkte, Auswahl und Tonentscheidungen innerhalb der vorhandenen Akzentregeln. Fest-Stich bleibt nicht transponierter Trigger. |
| Anschlagsdetails | `jitter()`, Zeile 2468 | Velocity-Abweichungen ändern MIDI-Hashes ohne notwendige Änderung der musikalischen Identität. |
| Neuplanung | `samePlanningSettings()` um 703, `prepareAt()` | Variation/Abwechslung invalidieren Planungsbezüge. Das ist kein beschlossener kompletter Identitätswechsel und kein vollständiger Neustart aller musikalischen Gedächtnisse. |

**GUI-VARIATION und Motivvariation sind verschiedene Dinge.** Rhythmische Variation, Sequenzierung, Fragmentierung und Augmentation leitet `CompositionCore.h::deriveMotif()` aus dem gespeicherten Original ab; `motifVariation()` verwendet Wiederkehrordinal und Policy. Die GUI-Zahl ist nicht „Variation 1 = Original, 2 = Fragment …“.

Die Rollenfreigaben stammen primär aus `layerY()`, `levelOn()`, `muteSoloOk()` und `updateScene()`. Variation ist kein allgemeiner direkter Aktivierungsschwellenregler. Andere Wendungen und andere tatsächlich spielbare Figuren verändern das hörbare Zusammenspiel dennoch indirekt.

Stilspezifisch bleibt die vorhandene Substanz unterschiedlich angebunden:

| Stil | Vorhandene Besonderheit für Identität/Entwicklung | Konsequenz für die Ablösung der Nummern |
|---|---|---|
| Neutral | Stock-Figuren, freie Linien, gemeinsamer Motivkern und koordinierte Vordergrundfenster | Harmonie-/Figurenwahl getrennt beschreiben; nicht Jitter als Alternative verkaufen |
| John Williams | Verfasste Motivquellen, gemeinsame Tonvorräte, unabhängige Pedale, `roleRhythm()` und Arp-Phrasierung | Schon musikalisch abgenommene Phrasen-/Atemregeln erhalten; nicht jedes Angebot komplett neu würfeln |
| John Barry | Eigener Harmoniepool, XYZ-gewählte Rhythmuszellen, Farbakkorde und passende Ostinati | Direkte Rhythmusquellenauswahl ist nicht in allen Bereichen an die Variationsnummer gekoppelt; charakteristische ruhige Felder erhalten |
| Jerry Goldsmith | Harmoniebindungen, koordinierte Layergruppen, eigene Quellen und kontextuelle Ereignisse | Zusammengehörige Gruppen und unabhängige Tonabsichten gemeinsam sichern, nicht nur den Stock-Arp-Index |
| Bernard Herrmann | Layer-/Polychordbezug, repetitive Module und geschützte Tonabsichten; sparsame Motivvarianten | Unabhängige Komponenten nicht in ein einziges „Akkord plus Begleitung“-Schema pressen |
| Ennio Morricone | Harmonie-/Stimmführungsbindung und tatsächliche Liegetöne, darüber gemeinsamer Linien-/Motivpfad | Gehaltene Töne und wechselnde Funktion sind Teil der Identität, nicht nur Oktavlage oder Zufallsauswahl |
| Dark Synth | Eigenständige KB-/AR-/GS-Zyklen, periodische Tonfolgen, Schichtentwicklung und gehörte Echofiguren | Rhythmusphase, Tonfolgenzyklus und Ereignisgedächtnis getrennt bewahren; kontinuierliche Sequenz zulassen |
| 80s Pop-Rock | Pop-Hooks mit kontinuierlicher/phrasierten Funktion, Bassphrasen, Rhythmusverzahnung und Akkordbesetzungen | Die komplette interne Pop-Strategie erhalten; kein Ersatz durch orchestrale Stock-Figuren |

Quellen: `CompositionPolicy.h::policyForProfile()` und Profileinstellungen ab Zeile 103, `LayerAdapter.h::prepareLayers()`/Quellenwertung um Zeilen 150–175, `SequenceAdapter.h` sowie die genannten Verbraucher in ScoreEngine.h. Die acht sichtbaren Stile teilen den Kern; die interne Pop-Ausführungsstrategie ist seit Auftrag 01 kein zweiter Genre-Bedienschalter.

### 3.2 Was die längeren Verläufe zeigen

In der folgenden Tabelle bedeutet `a–b / U`: minimale bis maximale Anzahl verwendeter Wendungs-IDs **innerhalb eines einzelnen 128-Takt-Laufs**; dahinter die Vereinigung aller 16 Variationen. Gleiche ID kann mehrere Akkorde enthalten. Die Zahlen sind keine Akkordwechselzahl und keine bewertete Anzahl guter Arrangements.

| Stil | 10 % | 50 % | 100 % |
|---|---:|---:|---:|
| Neutral | 1–1 / 1 | 4–4 / 4 | 8–13 / 22 |
| John Williams | 1–1 / 1 | 4–6 / 6 | 10–14 / 24 |
| John Barry | 1–1 / 1 | 2–2 / 2 | 7–12 / 19 |
| Jerry Goldsmith | 2–2 / 2 | 3–3 / 3 | 12–21 / 28 |
| Bernard Herrmann | 2–2 / 2 | 6–8 / 8 | 12–16 / 43 |
| Ennio Morricone | 1–1 / 1 | 3–4 / 4 | 7–11 / 12 |
| Dark Synth | 2–2 / 2 | 6–8 / 8 | 9–13 / 49 |
| 80s Pop-Rock | 4–4 / 4 | 5–7 / 7 | 9–14 / 22 |

Bei 10 % sind es **vier** Stile mit genau einer harmonischen ID an dieser Position: Neutral, Barry, Williams und Morricone. Herrmann und Dark Synth verwenden je zwei, Goldsmith zwei, Pop-Rock vier. Die breite MIDI-Unterschiedlichkeit kann bei engem harmonischem Pool also gerade aus Begleitfiguren, Rhythmus, Linien und Details kommen.

Alle 16 Wiedergabe-Prüfsummen pro Stil/Abwechslungswert unterscheiden sich. Der zusätzliche Paarvergleich zeigt aber auch **reale Noten-/Zeitänderungen ohne Velocity**: Neutral bei 10 % beispielsweise 192 gegenüber 128 kurzen Bassanschlägen in 32 Takten; Williams 544 gegenüber 928 kurzen Flächenanschlägen; Dark Synth 260 gegenüber 216 KB-Anschlägen und 132 gegenüber 92 AR-Anschlägen. Andere Rollen können dabei exakt gleich bleiben. Diese Zahlen sind Belege für ausgeführte Unterschiede, keine Empfehlung für höhere Dichte.

Harmonieüberschneidung: Bei 10 % ist die mittlere paarweise Jaccard-Übereinstimmung der verwendeten ID-Mengen bei **allen acht Stilen 1,00**. Bei 100 % beträgt sie Neutral 0,36; Barry 0,44; Herrmann 0,21; Williams 0,37; Morricone 0,60; Dark Synth 0,15; Goldsmith 0,43; Pop-Rock 0,40. Zeitfolge und konkrete Gestaltung können bei gleichem ID-Inventar trotzdem unterschiedlich sein. Rohwerte und komplette Folgen: [VARIATION_MATRIX.json](auftrag02/VARIATION_MATRIX.json), [VARIATION_SUMMARY.json](auftrag02/VARIATION_SUMMARY.json), [MIDI_PAIR_COMPARISON.json](auftrag02/MIDI_PAIR_COMPARISON.json).

### 3.3 Wie viel zusätzliches Vokabular erschließen die 16 Nummern?

Das gesamte gemessene XYZ-Raster liefert ein anderes Bild als eine einzige Position. Zellen unten zeigen `Variation 1 / Vereinigung 1–16` für die ausgewählten harmonischen IDs über alle 125 Positionen und 16 Salts.

| Stil | 10 % | 50 % | 100 % |
|---|---:|---:|---:|
| Neutral | 44 / 44 | 48 / 48 | 48 / 48 |
| John Williams | 40 / 40 | 49 / 49 | 49 / 49 |
| John Barry | 42 / 42 | 46 / 46 | 46 / 46 |
| Jerry Goldsmith | 51 / 51 | 63 / 63 | 62 / 63 |
| Bernard Herrmann | 41 / 41 | 54 / 54 | 54 / 54 |
| Ennio Morricone | 13 / 13 | 14 / 14 | 14 / 14 |
| Dark Synth | 63 / 65 | 89 / 94 | 92 / 94 |
| 80s Pop-Rock | 37 / 37 | 39 / 39 | 39 / 39 |

Die 16 Nummern erschließen im gemessenen Harmonieinventar überwiegend **keine exklusiven großen Teilbibliotheken**. Bei Dark Synth finden sie einige zusätzliche IDs, bei Goldsmith einen weiteren Eintrag bei 100 %. Der wesentliche Gewinn ist eine andere Kombination und Reihenfolge, nicht das Freischalten von 16 getrennten Materialpaketen. Das ist ausdrücklich keine Behauptung, alle rhythmischen oder melodischen Quellen seien mit Nummer 1 vollständig durchlaufen worden. Solche Quellen besitzen weitere Eignungsbedingungen und zum Teil längere Lebenszyklen.

Bei unveränderter Nummer entwickelt sich Musik bereits durch Phrasen-/Wechselsalts, Akkordfolge, flexible Wiederkehr und Varianten, Rollenfenster, Williams-Arp-Phrasierung, Herrmann-Schichtmodule sowie unabhängige Ton-/Rhythmuszyklen. `SequencePlan.h::LayerCycle::active()` lässt verschiedene Schichtverläufe einschließlich durchgehender Stasis zu und verändert diese über längere Zyklusabschnitte. Mehrtaktiges Stillhalten des Feldes bedeutet deshalb nicht zwingend musikalischen Stillstand. Umgekehrt ist eine bewusst gleichbleibende Idee kein Fehler.

Bei Wechseln der Variationsnummer **während** der Wiedergabe bleiben Teile des Gedächtnisses bestehen; nach Profil-/Szenenneustart gelten andere Rücksetzregeln. Der gesonderte [Live-Wechseltest](auftrag02/LIVE_VARIATION_SWITCH.json) dokumentiert dies. „Gleiche Nummer, gleiches Ergebnis“ gilt nur mit identischen Eingaben **und derselben Vorgeschichte**, nicht als vollständiger Wiederherstellungsvertrag für eine schon gehörte Passage.

Konkreter Beleg: Neutral behält im Wechseltest die Harmonie-ID 1025. Das eingeführte fünftönige Hauptmelodiemotiv mit Identität `12365808196860819163` bleibt an den Kontrollpunkten Takt 8 bis 56 erhalten, obwohl die Zahl alle acht Takte zwischen 1 und 2 wechselt. Pop-Rock behält sein aufgenommenes achttöniges Dialogmaterial `8402494125919647046` über verschiedene Wendungs-IDs hinweg. Das ist vorhandene Gedächtniskontinuität, kein Beweis, dass jede dieser Kontrollstellen eine vollständige hörbare Reprise enthält.

## 4. Tatsächliche Wirkung von ABWECHSLUNG

`Generator::weight()` berechnet die XYZ-Nähe:

`w = exp(−(dx² + (0,7·dy)² + (0,8·dz)²) / 0,05)`.

`keepRatio = 1 − 0,85·Abwechslung`. Nur Wendungen mit ausreichender relativer Nähe zur besten kommen in die gewichtete Auswahl. Anschließend wirken Profilpräferenzen. Diese erfinden keine weit entfernten Kandidaten. Bei 10/50/100 % liegt die Eintrittsschwelle bei 91,5/57,5/15 % der besten XYZ-Passung. Mehrere gleich gut passende Einträge sind auch bei 0 % möglich; „ganz links genau ein Kandidat“ ist keine mathematische Garantie.

Die folgende Tabelle zeigt Kandidatenzahlen im 125-Punkte-Raster als Minimum/Median/Maximum. Das sind reale `candidates()`-Ergebnisse, keine aus Katalognamen geschätzten Werte.

| Stil | 10 % | 50 % | 100 % |
|---|---:|---:|---:|
| Neutral | 1 / 1 / 3 | 1 / 2 / 10 | 1 / 8 / 27 |
| John Williams | 1 / 1 / 4 | 1 / 3 / 12 | 2 / 9 / 28 |
| John Barry | 1 / 1 / 4 | 1 / 2 / 10 | 2 / 8 / 26 |
| Jerry Goldsmith | 1 / 1 / 4 | 1 / 3 / 14 | 1 / 10 / 36 |
| Bernard Herrmann | 1 / 1 / 6 | 1 / 2 / 22 | 1 / 9 / 44 |
| Ennio Morricone | 1 / 1 / 2 | 1 / 2 / 9 | 1 / 5 / 14 |
| Dark Synth | 1 / 1 / 7 | 1 / 4 / 30 | 1 / 13 / 63 |
| 80s Pop-Rock | 1 / 1 / 4 | 1 / 2 / 8 | 1 / 6 / 26 |

Bei 10 % besitzen beispielsweise 96/125 Neutral-Positionen, 98/125 Williams-Positionen und 110/125 Morricone-Positionen nur einen harmonischen Kandidaten. Eine garantierte andere Harmonie am selben Punkt ist dort mit dem unveränderten engen Nähefenster unmöglich. Ein Alternative-Befehl muss dann andere passende Figuren anbieten oder ehrlich melden, dass keine hinreichend andere Spielart verfügbar ist.

**Entscheidende zweite Wirkung:** `maybeSwitch()` hält die bestehende Wendung, solange ihre Passung mindestens `min(0,5; keepRatio) × bestePassung` beträgt. Zwischen 10 und 50 % ist diese Grenze gleich. Oberhalb ungefähr 58,8 % sinkt sie. Hohe Abwechslung macht damit den vorhandenen Eintrag bei XYZ-Bewegung teilweise **wechselträger**, während sie bei neuer Auswahl einen viel breiteren Pool öffnet. Phrasenanfänge, unabhängige Harmonieperioden, Wechselraster und Ruhemodus setzen weitere zeitliche Regeln.

Das subjektive „hektisch/unvorhersehbar“ ist nicht als genereller Defekt nachgewiesen. Plausibel und im Code belegt sind das breitere harmonische Spektrum, unterschiedlich bevorzugte Begleitrezepte und die gleichzeitige Bündelung mehrerer Entscheidungen. Die Zahlen widerlegen aber die einfache Erklärung „hoher Wert = immer schnellere Wechsel“. Deshalb weder pauschal 10 % fest einprogrammieren noch Variation automatisch hochzählen. Die musikalische Hörfrage muss mit passenden A/B-Verläufen geprüft werden.

## 5. Dark Synth: nachgewiesene Übergangsursachen

### 5.1 Drei reale Bewegungspfade

Nullbasierte Takte; dieselbe laufende Engine, Variation 3, Abwechslung 10 %:

1. Langsame gemeinsame Y-/Z-Welle, X 0,3: `u=(1−cos(0,15·Takt))/2`, Y `0,12+0,78u`, Z `0,1+0,8u`.
2. Alle vier Takte Wechsel zwischen `0,3/0,18/0,1` und `0,3/0,9/0,85`. Der untere Y-Wert liegt bewusst oberhalb des gewöhnlichen Ruhebereichs.
3. Kontinuierliche dreidimensionale Fahrt: X `0,5+0,45sin(0,13·Takt)`, Y `0,65+0,25sin(0,11·Takt)`, Z `0,5+0,45cos(0,17·Takt)`.

| Pfad, je 64 Takte | Wendungs-ID-Wechsel | KB-Quellen-ID-Wechsel in Zustandsbeobachtung | LB-/KB-Note-ons | Rollenfreigabe Bass geändert | Geprüfte Sequenzablösungen: Domäne / Fit |
|---|---:|---:|---:|---:|---:|
| 1 langsam | 10 | 20 | 2 / 321 | 0 | 2 / 20 |
| 2 gestuft | 15 | 15 | 8 / 538 | 0 | 8 / 15 |
| 3 XYZ | 12 | 33 | 8 / 231 | 0 | 5 / 20 |

Die Ablösezahlen sind nicht gleich den ID-Wechselzahlen: Eine Quelle kann nach Freigabe mit anderer Basislage wieder zugelassen werden; andere Freigabezweige sind in der Ursachenprobe nicht mitgezählt. „Fit“ umfasst die ganze Prüfung in `sequenceFits()` einschließlich Harmonie, Register, Tonabsichten, Dauer und Bassvorgaben. In diesen Läufen ändern sich Instrumenteneinstellungen nicht. Die Bassrollenfreigabe blieb jeweils aktiv; das ist keine Aussage, dass sie durchgehend klang.

### 5.2 Konkrete musikalische Ereignisse

**Liegeton → kurze Figur, Pfad 2:** Bass lang MIDI 26 klingt von Takt 0 bis 4, also 16 Viertel. Bei Takt 4 endet er. KB setzt mit MIDI 38 ein; Note-ons auf `4,0000 / 4,0625 / 4,1250 / 4,1875 …`, jeweils 84 Ticks = 0,0875 Viertel. Gleichzeitig wechselt die Harmonie von 61035 nach 61062 und die Sequenz von JC-B043 (2043) nach JC-B012 (2012). Dies ist ein reproduzierbarer harter Texturwechsel mit musikalisch zulässigen Tönen, nicht der Beweis einer kaputten MIDI-Zeitbasis. Ein Übergabebogen wird nicht geplant.

**Später Eintritt in eine lange Figur, Pfad 3:** Bei Takt 15 wird JC-B048 (2048) zugelassen: Ursprung Tick 0, Zyklus 30.720 Ticks = acht Takte. Eintritt also bei Phase sieben Takte. Die Quelle enthält ihre Anschläge nur bis Tick 26.400 innerhalb des Zyklus, vor dieser Eintrittsphase. Sie erzeugt im verbleibenden Stück keinen neuen Bassanschlag. Bei Takt 16 wird bereits DS-B21 (4121) mit Basis 43 zugelassen; tatsächlich klingt MIDI 43 von 16,000 bis 16,425. Eine im Plan vorhandene Acht-Takt-Figur war somit gar nicht als zusammenhängende neue Figur hörbar.

**Neubewertung mitten im Zyklus:** Pfad 1 löst JC-B039 (2039) bei Tick 120.960 = Takt 31,5 innerhalb seines Ein-Takt-Zyklus ab, Ursache vollständiger Zyklus-Fit. Anschließend wird dieselbe ID mit Basis 38 erneut zugelassen. Pfad 3 löst DS-B14 (4114) bei 24,25 und DS-B08 (4108) bei 53,5 innerhalb ihrer Zyklen ab. Damit ist eine nicht auf den Figurenabschluss begrenzte Planablösung belegt. Nicht jede solche Ablösung schneidet eine gerade klingende Note ab; in den genannten Beispielen können bereits Pausen vorliegen. Diese Unterscheidung ist wichtig.

**Längere Lücke:** Pfad 1 besitzt KB-Anschläge bis 52,875; anschließend erst wieder bei 57,5. Dazwischen werden Quellen und Harmonie weiter bewertet. Das ist kein Beweis, dass jede einzelne Pause musikalisch falsch ist, wohl aber ein Beispiel dafür, dass gültige Rollenfreigabe und Quellenplanung keinen kontinuierlichen Puls garantieren.

Nachprüfbar in [TEXTURE_SUMMARY.json](auftrag02/TEXTURE_SUMMARY.json), den CSV-Ereignissen und den unveränderten Engine-Hörspuren [Pfad 1](auftrag02/DARK_SYNTH_PATH_1.mid), [Pfad 2](auftrag02/DARK_SYNTH_PATH_2.mid), [Pfad 3](auftrag02/DARK_SYNTH_PATH_3.mid). Kanal 3 = LB, 4 = KB; weitere Rollen sind enthalten. Keine bereits verbesserte Zielversion.

### 5.3 Ursache nach Zuständigkeit

- **Harmonie:** `ensurePhrase()/maybeSwitch()` und unabhängige Harmonieperioden können den Bezug ändern. `sequenceFits()` prüft daraufhin den ganzen Zyklus, nicht nur den nächsten tatsächlich benötigten Ton.
- **Figur:** `prepareSequences()` hält eine noch geeignete Quelle bei bloßem Domänenaustritt bis zur Zyklusgrenze. Dieser Schutz existiert und soll erhalten bleiben.
- **Ungültiger Fit:** Derselbe Schutz gilt nicht bei gescheitertem Zyklus-Fit. Freigabe und sofortige Neuauswahl sind möglich, auch innerhalb des Zyklus.
- **Phase:** Neue `SequenceUse` bekommt `origin=sceneTime`. Der ursprüngliche Szenenpuls bleibt dadurch stabil. Ein frischer Figurenanfang ist damit aber nicht garantiert. Zykluslänge umfasst Tonfolge **und** rhythmische Periode (`period × tones/gcd(tones,count)`); nur einen Takt oder nur `period` zu betrachten wäre falsch.
- **Rolle:** Abschalten durch Mute, Solo, Verfügbarkeit, Szene oder Sicherheitsgrenze kann unmittelbar freigeben. Solche Benutzer-/Sicherheitsentscheidungen dürfen nicht durch einen Übergangsplan aufgeschoben werden. Die hier beobachteten Quellenwechsel waren keine Bassfreigabewechsel.
- **Gehaltene Töne:** Unabhängige Pedalpläne und Sequenz-Freeze besitzen eigene Lebensdauer/Ownership. Diese dürfen nicht als allgemeines „alles bis zum nächsten Takt halten“ missbraucht werden.

**Diagnose:** Ein musikalisch begründeter Übergabeentscheid fehlt zwischen vorhandenen, einzeln funktionierenden Planern. Kein Anlass für einen neuen Scheduler, generellen Phasenreset, schnellere Harmonieauswahl oder pauschale Bass-/Arp-Lockerung. Die subjektive Bewertung „Puls geht verloren“ ist durch die gezeigten Lücken und späten Figureneintritte technisch plausibel; ihre musikalische Gewichtung benötigt die Hörabnahme.

## 6. Gemeinsames Zielmodell: beschlossene Idee, Entwicklung und Ausführung trennen

Vorgeschlagen werden wenige fachliche Daten, keine universelle Partiturplattform. Vorhandene musikalische Algorithmen bleiben Verbraucher.

| Ebene | Inhalt | Bereits nutzbare Grundlage |
|---|---|---|
| Stil | Vokabular, Präferenzen, Fähigkeiten | `ProfileId`, `CompositionProfile`, `FreeCompositionPolicy` in CompositionPolicy.h:101/134; `selectStyle()` |
| Zielstimmung | XYZ und später Präsenz als Absicht | Aktuelle Settings; keine MIDI-Kanal-/Patchdefinition im Stil |
| Beschlossene musikalische Identität | Konkrete Harmonie, ausgewählte Figuren/Familien, Rollenbeziehungen, charaktertragende Merkmale und erlaubte Entwicklungsräume | Stabile Quell-IDs, `HarmonicPlan`, `SequenceSource`, `RoleRhythmPlan`, tatsächliches `RememberedMotif` |
| Laufende Entwicklung | Phrasenstand, Zyklusphasen, Wiederkehr-/Variationshistorie, tatsächlich etablierte Motive, Pausen | `SequenceUse`, `MotifUse`, `Reprise`-/Recurrence-Zustände, `LinePhrasePlan`, `ArpPhrase` und Schichtzustände |
| Übergangsabsicht | Grund, gewünschter Zielplan, früheste/späteste Übergabe, zulässige Bindungen/Abschlüsse, Dringlichkeit | Harmonieübergangsabsichten, tatsächliche Notenbesitzer, Pedalplan, bestehende Vordergrundfenster |
| Ausführungszustand | Aktive Noten/Claims, MIDI-Kanal, Notenende, Transport | Bestehende Ownership und 960-PPQ-Dispatcher; keine neue Ausführungszeitbasis |
| Gesicherter Realisierungsstand | Konsistenter Schnappschuss einer tatsächlich benutzten Idee mit aufgelösten Materialreferenzen | Noch nicht vollständig vorhanden; muss vom Live-Ausführungszustand getrennt werden |

Arbeitsbegriffe für spätere kleine Datenstrukturen: `IdentitySpec`, `DevelopmentState`, `TransitionIntent`, `RealizedSnapshot`. Dies sind **Entwurfsbegriffe, keine neu implementierten Klassen**. Sie sollen erst mit ihren unmittelbaren Verbrauchern eingeführt werden; keine vorsorglichen Interfaces für jede zukünftige Idee.

Eine harmonische Identität ist mehr als eine Wendungs-ID: Tonart, tatsächliche Akkordfarben, Bassabsicht, getrennte Komponenten und gehaltene Übergangstöne können entscheidend sein. Eine rhythmische Identität ist mehr als eine Musterzahl: vollständige Tonfolge, Akzent-/Pausenfigur, Periode, Phase und Beziehung zu anderen Stimmen gehören dazu. Bewusste Dissonanzen und Stich-Festtrigger behalten ihre vorhandene Semantik.

Unveränderliches Material wird nur referenziert oder beim Speichern kopiert. Beweglicher Fortschritt bleibt pro Stimme getrennt. Melodie und Dialog dürfen nicht durch einen gemeinsamen Identitätsbehälter wieder einen gemeinsamen Cursor erhalten.

## 7. Alternative und natürliche Entwicklung

### Alternative

Ein Benutzerauftrag für eine **andere passende Idee**, kein periodischer Variationswechsel:

1. Aktuelle Zielstimmung, Instrumentenfähigkeiten, Handwahlen und eventuelle Harmoniesperre erfassen.
2. Kompatible Alternativpläne aus vorhandenem Material bilden. Die XYZ-Passung bleibt harte Zulassungsgrundlage; eine größere interne Nummer darf sie nicht umgehen.
3. Musikalischen Abstand bewerten: Harmonieverlauf/-farbe, Bass-/Bewegungsfigur, charakteristischer Rhythmus, Kontur und Rollenbeziehung. Velocity-Jitter, bloße Transposition oder eine andere ID mit gleicher Substanz zählen nicht als hinreichend andere Spielart.
4. Aktuelle und zuletzt angebotene semantische Fingerabdrücke meiden. Erst bei ausgeschöpfter passender Auswahl erneut anbieten; keine absolute Unendlichkeitsgarantie.
5. Den gewählten Plan über den gemeinsamen Übergabeweg übernehmen. Bei nur einem passenden harmonischen Kandidaten dürfen Figuren/Textur anders ausfallen. Wenn auch dafür keine geeignete Alternative existiert: Zustand beibehalten, verständliche Rückmeldung.

**Zurück** stellt die vorherige beschlossene Identität wieder her. Ob zusätzlich die damalige Phase exakt fortgesetzt oder dieselbe Idee am aktuellen musikalischen Zeitpunkt neu aufgenommen wird, muss als Bedienvertrag festgelegt werden; für Live-Begleitung ist letzteres meist sinnvoller. Beides benötigt getrennte Daten.

Die Grenze 16 sollte langfristig als kreatives Konzept entfallen. Intern sind stabile IDs, Entscheidungshistorie und deterministische Auswahlzähler nötig. Ein größerer Seed allein wäre keine Lösung. Bestehende Quellen und Zufallsindizes erst dann umstellen, wenn Referenztests belegen, dass kein Materialzweig verloren geht. GUI-Zahl nicht jetzt entfernen.

### Natürliche Entwicklung

Die Engine entwickelt **dieselbe** Idee an musikalisch passenden Gelegenheiten: etablierte Figur wiederholen, ein bereits erlaubtes Element ergänzen, eine Stimme atmen lassen, ein Motiv erkennbar wiederaufgreifen oder den Bewegungsauftrag zeitweise übertragen. Kontext sind Wiederholungsstand, harmonische Grenzen, echte Figurenlänge, vorhandene Vordergrundfenster und dramaturgische Absicht.

Innerhalb weniger Takte muss Entwicklung möglich sein; sie darf nicht verpflichtend nach einer festen Taktzahl erfolgen. Stasis und lange Sequenzen bleiben gültig. Eine ruhige Morricone-Bindung, ein obsessives Herrmann-Modul und ein Dark-Synth-Zyklus verlangen unterschiedliche Möglichkeiten, nicht unterschiedliche Engines. Vorhandene Policies dienen als stilistische Präferenzen, nicht als unumstößliche Aktivitätsverbote.

XYZ-Reaktion ist wiederum eine dritte Sache: kompatible Eigenschaften der laufenden Idee anpassen, gegebenenfalls eine begründete Übergabe anfordern. Keine komplette Identitätslotterie bei jedem Parameterblock. Damit ersetzt „Intelligenz“ nicht den alten Abwechslungsregler durch eine geheime Konstante, sondern trennt dessen vermischte Aufgaben: Nähe, Erkundung, Wiederholung, Erhaltung und Übergang.

## 8. Gemeinsame musikalische Übergänge

Kleiner gemeinsamer Ablauf: **Anfordern → Eignung prüfen → vorbereiten → musikalisch übernehmen → alte Claims gezielt freigeben.**

- Alte Quelle, neuer Plan, exakte Phase, letzter tatsächlich gespielter Ton und Übergabegrund müssen bekannt sein.
- Bei lediglich veränderter Präferenz eine passende Zelle abschließen oder den nächsten sinnvollen metrischen Anschluss benutzen. Nicht jeden Wechsel bis zum Ende einer möglicherweise sehr langen Gesamtperiode verzögern.
- Gehaltenen Bass nicht grundlos neu anschlagen; erste neue Figur auf einen geeigneten vorhandenen Akzent setzen. Ausklingender Bass und kurze Figur dürfen nur kontrolliert überlappen, wenn Harmonie, Artikulation und Polyphonie das erlauben.
- Ein tatsächlicher harmonischer Konflikt kann einen kürzeren Abschluss oder sofortige Freigabe verlangen. Keine Fremdtonautorisierung aus Bequemlichkeit. Pedal-/F-/U-Absichten werden mit ihren Quellenregeln geprüft.
- Drastische XYZ-Bewegung darf einen dringenden Übergang auslösen. Sie muss nicht erst eine komplette Acht-/Mehrzyklusfigur abwarten. Trotzdem bleibt die Reihenfolge gleichzeitig auftretender Freigaben, Harmonie- und Note-on-Ereignisse deterministisch.
- Manuelles Mute, Instrument-/Routingverlust, Stop und unzulässiger Bereich sind unmittelbare Sicherheits-/Benutzerentscheidungen. Ein ausmusizierender Übergang darf sie nicht blockieren.

Vorhandene Harmoniebindungen, unabhängige Pedale, Motivfenster, Dialogantworten, Arp-Reservierungen und Ownership weiterverwenden. Keine zweite Notenverwaltung und keine MIDI-Überblendung fertiger Schleifen.

## 9. Harmony Lock

**Akkordfolge halten:** Die tatsächlich beschlossene harmonische Folge inklusive Farben, Bass-/Schichtabsichten und Tonartbezug pinnen. Der harmonische Zeitcursor läuft weiter. XYZ steuert weiterhin die kompatible Ausgestaltung, Artikulation, Rollen und Bewegung. Ein bloßes Festhalten der ID reicht nicht, da flexible Z-Färbung sonst weiter Septimen/Nonen verändern könnte (`HarmonyTypes.h::coloredChordType()`).

**Einzelakkord halten:** Den aktuellen harmonischen Kontext gesondert halten; nicht durch Deaktivieren des ganzen Generators nachbilden. Für den Fortschritt der pausierten Akkordfolge und den späteren Wiedereintritt ist ein expliziter Vertrag nötig: an derselben Stelle fortsetzen oder vom aktuellen Zeitpunkt aus passend neu anschließen. Übergangsbindungen und unabhängige Pedale behalten ihre autorisierte Lebensdauer, nicht automatisch unendlich.

Alternative darf unter Lock nur nicht gesperrte Aspekte ändern. Natürliche Entwicklung bleibt innerhalb des gebundenen Materials möglich. Beim Entsperren nächsten passenden Übergang vorbereiten; kein sofortiger mehrstimmiger Reset und kein Nachholen sämtlicher ausgefallener Akkordwechsel.

Offene Bedienentscheidung: Soll ein Stilwechsel die Harmoniesperre sichtbar aufheben oder eine kompatible neue Ausgestaltung derselben Harmonie versuchen? Nicht stillschweigend zwischen beiden Bedeutungen wechseln. Ebenso klären, ob Tonartänderung einen gehaltenen Klang transponiert; Lock-Zustand und Tonartabsicht müssen unterscheidbar bleiben.

## 10. Globale musikalische Präsenz

Präsenz beschreibt, **wie viel Aufmerksamkeit Musik beansprucht**, XYZ weiterhin die Stimmung/Energie/Unruhe. Niedrige Präsenz muss hohe Bedrohung oder Triumph erhalten können. Keine Y-Skalierung und keine Velocity-/CC-Absenkung.

Gemeinsame Entscheidungsebene: charaktertragende Bestandteile markieren und vollständige musikalische Gedanken priorisieren. Beispielsweise einen obsessiven Puls weniger stark schichten, ein harmonisches Farbintervall erhalten, eine Fanfare als seltenes Signal statt Dauermelodie anbieten, Begleitbewegung zeitweise nur einer Stimme anvertrauen. Die konkrete Priorität kommt aus Stil und aktueller Idee, nicht aus einer globalen Liste „Arp zuerst aus“.

| Dimension | Möglicher kontrollierter Einfluss | Was geschützt werden muss |
|---|---|---|
| Rollen | Weniger gleichzeitig konkurrierende Aufgaben | Stilprägende Stimme, Mute/Solo, gültige Antwortfenster |
| Dichte | Ganze optionale Ereignisse/Figuren und sinnvollere Zwischenräume | Motivrhythmus, durchgehender nötiger Puls, Auflösungen |
| Rhythmik | Weniger unabhängige Aktivität, klare komplementäre Aufgaben | Charakteristischer Akzent und bewusst lange motorische Sequenz |
| Akkorde | Geeignete Besetzung/Registertrennung | Definierte Farben, Polychordkomponenten und Bindungen |
| Melodischer Vordergrund | Seltenere vollständige Gedanken, größere Atemräume | Erkennbare Einführung/Reprise, keine zufällige Zerstückelung |
| Bass/Arp | Bewegung gezielt übertragen, nicht beide pauschal sperren | Pedallebensdauer, vollständige Zellen, metrischer Anschluss |

Wiederverwendbar: `TexturePolicy`, Hysterese, `RoleRhythmPlan`, melodische Reservierungen, `ArpeggioPhrasePolicy`, Akkordbesetzungsstrategie und die bereits von Intensität getrennte Dichtemaske (`densityAllows()`). Letztere reicht allein nicht: strukturelle Signale und vollständige Themen-/Antwortfiguren umgehen sie bewusst; sie beschreibt keine globale musikalische Vordergründigkeit.

Individuelle Rollenregler bleiben Eignungs-/Präferenzvorgaben. Mute/Solo ist verbindlich. Für ausdrücklich manuelle Muster muss vor Umsetzung geklärt werden, ob Präsenz ganze Einsätze seltener setzen darf oder nur automatisch geplante Aufgaben beeinflusst. Nicht stillschweigend manuelle Spielweisen umschreiben. Prüfung sowohl bei 15–20 % Präsenz als auch bei hohen Werten, ohne starre Aktivitätsquote.

## 11. Merken, Rückblick und Custom-Felder

### Was heute fehlt

`PluginProcessor.cpp::getStateInformation()` ab Zeile 910 speichert Parameter, Routing-/CC-Einstellungen, Theme und Drum-Dokument. Es speichert **nicht** vollständig die in der laufenden Szene tatsächlich gehörte Materialauswahl und deren musikalische Vorgeschichte. Ein frischer Export startet mit eigener Planung. Profil+XYZ+Variation ist deshalb kein verlässliches Gedächtnis einer gerade gehörten Spielart.

`CompositionCore.h::MotifCatalog` hält aktuell drei unveränderliche Materialien pro Szene. `MotifRef` ist ein lokaler Index, keine dauerhafte musikalische ID. Szenen-/Profil-/Transportneustarts können ihn entwerten. `Generator` enthält außerdem temporäre Quellzeiger, aktive MIDI-Claims, Plan-Caches und einen nur während der Verarbeitung gültigen Settings-Bezug. Den Generator als Binärblock zu speichern wäre fachlich und technisch falsch.

### Notwendiger Speichervertrag

Eine gespeicherte Lieblingsspielart benötigt:

- Versions-/Katalogbezug, stabile Material-IDs und gegebenenfalls Inhaltsprüfsummen.
- Tatsächlich gewählte Harmonie, Farben, Bass-/Schichtabsichten und Tonart-/Registerbezug.
- Tatsächlich benutzte Figuren, aufgelöstes gespeichertes Motivmaterial mit Intervallen, Rhythmus und Dauern; nicht bloß einen lokalen Motivindex oder einen neuen Zufallswurf.
- Charakteristische Rollenbeziehungen, Wiederkehr-/Variationspräferenzen, erlaubte Entwicklung, eventuellen Harmonielock.
- Für **exaktes Fortsetzen** zusätzlich geeigneten Entwicklungszustand/relative Phase. Aktive Noten und Host-Sampleposition gehören nicht ungeprüft in eine portable Identität.

Unterscheiden: „dieselbe lebendige Idee wieder aufrufen“ und „den damaligen Ablauf exakt reproduzieren“. Für beide können Daten vorliegen, aber die Bedienung darf nicht dasselbe versprechen. Exakte Gleichheit benötigt auch Tempo-/Takt-/Transport-/Automationsvorgeschichte und gegebenenfalls externe Ausdruckskonfiguration; externe Patches selbst kennt STROMSCORE nicht.

### Retrospektives Merken

Kleine vorallokierte Historie **tatsächlich übernommener und hörbar verwendeter** Planstände samt ihrer zeitlichen Gültigkeit. Ein abgeschlossenes kurzes Motiv muss bis zu seiner vollständigen Erfassung verfügbar bleiben; bloß den letzten GUI-Zustand abfragen wäre zu spät. Konsistente Schnappschüsse an definierten musikalischen Übergaben veröffentlichen, nicht unabhängig voneinander gelesene Teilzustände vermischen.

Audioseite: begrenzte Kopien/IDs, feste Kapazität und deterministisches Überlaufverhalten. GUI-/Worker-Seite: Auflösen, Benennen, Datei-/Presetpersistenz. Keine Dateioperationen, dynamische Containervergrößerung oder blockierende Synchronisierung im Audiothread. Die Rückblicklänge ist eine zu messende Produktentscheidung, keine jetzt erfundene unbegrenzte Speicherzusage.

### Custom-Feld

Ein frei platzierter Favorit erhält eine **Adresse im Custom-Feld**, nicht automatisch neue intrinsische Harmonik, nur weil der Anwender ihn an eine andere Position zieht. Gespeicherte Bedeutung und Bedienposition müssen getrennt bleiben. Zwischenpunktauswahl vermittelt zwischen kompatiblen Ideen/Entwicklungsräumen über den gemeinsamen Übergabeplan. Kein pauschales Tonhöhenmischen beliebiger Akkorde und kein Crossfade abgespielter MIDI-Loops.

Unruhe und Präsenz wirken innerhalb der gespeicherten Identität. Bei unvereinbaren Nachbarn ist ein definierter Wechsel besser als ein erfundener Zwischenakkord. Mehrere Felder, Namen, freie/automatische Verteilung und spätere Remote-Rückmeldung gehören zum geplanten Dokumentformat; kein neues Custom-GUI in Auftrag 02.

## 12. Bedienung und stufenweise Umsetzung

### Bedienungsziel

Bestehendes quadratisches XYZ-Feld und einfache Stilauswahl erhalten. Langfristiger Kern: **Stil – XYZ – Präsenz – Alternative/Zurück – Harmonie halten – Merken**. Einzelakkord/Folge als verständliche Lock-Option, Favoriten/Custom-Felder in einer zweiten Ebene. Rollenparameter und manuelle Spielweisen bleiben erreichbar; nicht alle Expertenfelder im Hauptbereich.

VARIATION/ABWECHSLUNG erst entfernen oder in einen Expertenbereich überführen, wenn die neue Auswahl nachweislich dasselbe sinnvolle Vokabular erreicht. Keine gleichzeitige kreative GUI-Revolution und Kernmigration. Ausdrucksphrasierung kann später Übergabe-/Bindungsabsichten konsumieren; Remote sollte beschlossene Zustände und Zielparameter mit Rückmeldung übertragen. Keine Netzwerkaufgaben im Audiothread, kein Detailentwurf des separaten STROMSCHLAG-LIVE-Projekts hier.

### Empfohlene Reihenfolge

| Paket | Zusammenhängender Umfang | Abhängigkeit / hörbarer Nutzen |
|---|---|---|
| **03: begrenzte Bass-Texturübergabe** | Gemeinsame Übergabsicht an einem Verbraucher; zunächst Dark Synth Auto-Bass lang↔Figur, konkrete Phase/Quelle/Grund, koordinierte Freigabe | Reproduzierte Lücke zuerst schließen, vorhandenen Puls und Pedallebensdauer schützen; keine Identitätsplattform auf Vorrat |
| 04: beschlossene Identität und Realisierungsbeleg | Tatsächlich benutzte Harmonie-/Figuren-/Rollenentscheidungen gemeinsam beschreiben; bestehende Planer anbinden | Grundlage für nachvollziehbare Alternative, Speicherung und spätere Sperren; zunächst ohne neues musikalisches Auswahlverhalten |
| 05: Alternative und Zurück | Passende Kandidaten, semantischer Abstand, begrenzte Angebotshistorie, Übergabe | Erste gezielte Vereinfachung der schwer verständlichen Variationsbedienung |
| 06: Entwicklung und Harmony Lock | Identität bewahren, Entwicklungsmöglichkeiten ordnen, Folge-/Akkordsperre mit Übergabevertrag | Bestehende Abwechslung nicht durch regelmäßige Zufallssprünge ersetzen; Locks mit Alternative koordinieren |
| 07: Präsenz | Kontextbezogene Prioritäten und vollständige Figuren, gemeinsame musikalische Abnahme | Von Intensität und Ausdruck getrennt; schrittweise Stile anbinden |
| 08: Rückblick/Favoriten und Custom-Feld | Konsistente aufgelöste Schnappschüsse, dauerhafte Identität, später Feldorganisation | Auf den bewährten Auswahl-/Übergabe-/Lock-Verträgen aufbauen |
| Später: Ausdruck/Remote | Konsumenten derselben beschlossenen Absichten und Zustandsdaten | Kein zusätzlicher Kompositionskern; LIVE bleibt eigenes Projekt |

04 und 06 sind keine Freigabe zu einem großen Refactoring: nur Daten einführen, die der nächste konkrete Verbraucher tatsächlich benötigt. Die Reihenfolge schützt das vorhandene Material vor der voreiligen Entfernung alter Zugriffswege.

### Konkreter Auftrag-03-Vorschlag

**Ziel:** Die nachgewiesenen Dark-Synth-Auto-Bass-Übergänge musikalisch anschlussfähig machen, ohne statische Ausgaben oder andere Rollen neu zu komponieren.

1. Eine kleine Übergabsicht mit bisherigem/neuem Bassplan, Phase, Grund und geeigneter Übernahmestelle einführen; vorhandene 960-PPQ-Pläne und Notenbesitzer nutzen.
2. Bei bloßer Präferenzänderung eine bereits geeignete Figur sinnvoll abschließen. Für einen neu gewählten langen Zyklus eine tatsächlich spielbare Eintrittsstelle planen; nicht bloß spät auf die Szenenphase aufspringen und bis zur nächsten Ablösung schweigen.
3. Harmonische Ungeeignetheit von bloßer Präferenz trennen. Nur nachweislich gültige Fortsetzungen zulassen; bei echtem Konflikt kontrolliert freigeben, statt Fremdtöne zu erzwingen.
4. Liegeton und erste rhythmische Figur gezielt übergeben. Drastische Bewegungen, Mute/Solo, Stop und Instrumentensicherheit bleiben unmittelbar wirksam.
5. Keine Änderung der Harmonieauswahl, Quellenbibliothek, Bass-Tonfolge, Motivik, Arp-/Akzentstrategie oder GUI. Hörbar beabsichtigte Zeit-/Daueränderungen ausschließlich im betroffenen Übergabefenster einzeln dokumentieren.

Technischer Nutzen über Dark Synth hinaus: Ein erster belegter Übergabeplan, der später für andere Stile verwendbar ist. **Nicht** gleichzeitig Alternative, Präsenz, Harmony Lock oder Favoriten implementieren.

### Abnahmekriterien für Folgeschritte

- **Übergang:** Pfade 1–3 erneut; alte/neue Quelle, Phase, Übergabegrund und reale Note-ons/-offs nachweisen. Kein versprochener durchgehender Puls während bewusst komponierter Pausen. Keine hängenden Noten oder unautorisierten Dissonanzen. Gegenbeispiele mit manuellen Mustern, eingeschränktem Register und unabhängigen Pedalen.
- **Identität:** Gleiches tatsächlich benutztes Material ergibt denselben semantischen Bezug; Velocity-Jitter und reine Planungsversuche erzeugen keine neue Identität. Getrennte Stimmenfortschritte bleiben getrennt. Alle acht Stile und Pop-Unterstrategie berücksichtigen.
- **Alternative:** Passung bleibt erhalten; sofern ausreichendes Material vorhanden, unterscheiden sich Harmonie/Figur/Rollenauftrag tatsächlich. Keine bloßen Hash-Unterschiede. Keine neue Alternative vorgaukeln, wenn die passende Menge ausgeschöpft ist. Zurück führt zur dokumentierten vorherigen Idee.
- **Entwicklung:** Bei statischem XYZ sind innerhalb weniger Takte sinnvolle Möglichkeiten vorhanden, ohne Mindestnotenzahl. Motive bleiben erkennbar; Stasis und lang laufende Sequenzen bleiben erlaubt.
- **Lock:** Tatsächliche Tonklassen/Farben und autorisierte Bass-/Schichtabsichten über das ganze XYZ-Feld erhalten; Rhythmus/Textur reagieren weiter. Entsperren und Tonart-/Stilwechsel eindeutig prüfen.
- **Präsenz:** Hohe Intensität bei niedriger Präsenz bleibt musikalisch als gewählte Stimmung erkennbar. Keine Beweisführung allein über weniger Note-ons, kein Abschneiden wichtiger Figuren, keine obligatorische Rollenstille. Individuelle Einstellungen und beide Stichtypen schützen.
- **Merken:** Aufnahme eines tatsächlich gehörten Originals nach zwischenzeitlicher Weiterentwicklung wieder abrufen; mehrere unabhängige Instanzen, Projektladung und Katalogversionen. Kein veralteter Szenenindex, kein Audio-Thread-Dateizugriff. Lebendige Wiederaufnahme und exakte Reproduktion getrennt testen.
- **Technik:** Für tatsächliche Implementierungen gezielte Regression, zwölf Transpositionen, relevante Taktarten, Transport/Seek/Loop/Stop, Blockgrößen, Live-/Export und Notenbilanz; statische/außerhalb des Übergangs unverändert erwartete Bereiche bytegleich. Vollprüfungen/Sanitizer/Windows erst im jeweiligen Implementierungsabschluss, nicht als neue Vollabnahme dieses Analyseauftrags.
- **Musik:** Zusammenhängende A/B-MIDI-Spuren und praktische Studio-One-Abnahme unter Sprache. Keine Statistik ersetzt die Entscheidung, ob ein Übergang, Motiv oder eine zurückhaltende Spielart musikalisch überzeugender ist.

### Offene Entscheidungen und Risiken

Vor der jeweiligen Umsetzung gemeinsam festlegen: Bedeutung von „Zurück“; Reproduktionsgrad und Tonart-/Tempobezug der Favoriten; Lock bei Stil-/Tonartwechsel; Vorrang manueller Figuren gegenüber Präsenz; Länge des Rückblicks und nachvollziehbare Ausschöpfung passender Alternativen. Diese Fragen blockieren nicht den begrenzten Auftrag 03.

Wesentliche Risiken sind ein erneut global überladener Auswahlindex, versehentlicher Verlust seltener Quellen, das Überschreiben unabhängiger Stimmenzustände, musikalisch zu späte Übergaben langer Zyklen, zu allgemeine Synchronisation aller Rollen und ein Speicherformat mit veralteten Zeigern/Referenzen. Gegenmaßnahmen sind konkrete Materialbelege, kleine gemeinsame Absichten, begrenzte Echtzeitdaten und musikalische Abnahme je hörbarer Änderung.

**Aktueller Abschluss:** Untersuchung und Konzept; keine der vorgeschlagenen Folgefähigkeiten implementiert. Die Umsetzung beginnt erst nach gemeinsamer Bewertung dieses Berichts.
