# STROMSCORE 5.0 P2 – Musical Refinement & Quality Audit

9. Dezember 2026 · eingefrorene Runtime **97f5f0f**, Ausgangsdokumentation **7cc193a** · Research-Branch `research/musical-refinement-5.0`.

## Ergebnis und Entscheidungsvorschlag

Der bestehende Kern kann eigenständig entwickeln, reale Motive wiederaufnehmen und rhythmische Quellen zwischen Instrumenten übertragen. Diese Fähigkeiten sind nicht bloß Registry-Einträge: Die unveränderte tatsächliche Prozessor-Ausgabe belegt unterschiedliche Harmonien, melodische Reprisen, unabhängige Sequenzen, zweihändige Klavierfiguren und differenzierte Blechereignisse. Eine weitere große Funktionserweiterung wäre zurzeit nicht der wirksamste nächste Schritt.

Die kritische Einzelnotenprüfung findet zugleich **zwei kausal belegte RISS-Fehlfunktionen**, eine nicht übernommene Klavier-Handprüfung und eine konkrete Integrationslücke der Blech-Ausdrucksgestaltung. Die neue Palette erschließt außerdem nur einen kleinen, sehr ungleich verteilten Ausschnitt des vorhandenen Materials. Ein eingeschaltetes Instrument ist deshalb kein Versprechen seiner regelmäßigen Verwendung.

Empfehlung: zuerst die beiden unabhängigen RISS-Kollisionen korrigieren, anschließend bestehende lange Blechgedanken an die vorhandene Ausdrucksplanung anbinden und die bereits definierten Piano-Handverträge ehrlich prüfen. Erst danach über zusätzliche Besetzungen bestehender Quellen entscheiden. **Keine Runtime-Korrektur ist Bestandteil dieses Auftrags.** Das musikalische Urteil über Balance, Atem und Wiedererkennbarkeit bleibt bis zur akustischen Prüfung vorläufig.

Die verbindliche Schwerpunktänderung ist unter [SCHWERPUNKT_QUALITY_AUDIT.md](SCHWERPUNKT_QUALITY_AUDIT.md) unverändert erhalten. Der ursprüngliche Auftrag steht in [AUFTRAG.md](AUFTRAG.md). Seine Erweiterungsfragen werden durch die spätere Qualitätspriorität eingeschränkt: Tremolo, Glissando, automatische Sample-Swells, neue Gruppen und größere Architekturarbeiten sind zurückgestellt. Es werden weder neue Harmonie-/Motivkataloge noch neue Bedienparameter vorgeschlagen.

## 1. Was tatsächlich untersucht wurde

### Quellen und Reichweite

- Kompilierte gemeinsame Harmonie- und Profilregistries, Akkorddefinitionen, Schicht-/Sequenz-/Motivquellen, Morphing-Beziehungen, bestehende Piano- und Blechpartituren; maschinenlesbar in [INVENTORY.json](INVENTORY.json), [INVENTORY.csv](INVENTORY.csv), [measurements/runtime-tables.json](measurements/runtime-tables.json).
- Tatsächliche Auswahl-, Planungs-, Notenbesitz-, Rollen-, Ausdrucks- und Artikulationspfade der unveränderten Runtime. Besonders `ScoreEngine.h`, `OrchestralColoursAdapter.h`, `MusicalExpression.h`, `CustomIdentityAdapter.h`, `CompositionPolicy.h`, `SequencePlan.h`, `ChordDisposition.h`, `Articulation.h` und `DrumSequencer.h`.
- Kanonische vorhandene Quellen und Satzregeln der Orchestral-Colours-P1-Bibliothek sowie die zugehörigen Stilreferenzen. Frühere technische Inventare wurden als historische Quellen gesichert, **nicht** ungeprüft als heutige Fähigkeitsurteile übernommen. [QUELLEN_UND_METHODIK.md](QUELLEN_UND_METHODIK.md) unterscheidet Inventarisierung, vertieft geprüfte Quellen und wiederverwendete Nachweise.
- Vorhandene P1/P2-Prozessor-, Transport-, Export-, Performance-, Windows-, Paket- und Sanitizer-Nachweise. Dafür kein weiterer Plugin-Build und kein wiederholter allgemeiner Prüfzyklus.

### Natürlicher Produktionsbetrieb

393 gespeicherte Verläufe, zusammen **21.696 Takte**: elf Stile und CUSTOM, statisch, langsame horizontale/vertikale/diagonale Hin-/Rückwege sowie unregelmäßige deutliche Positionssprünge. Die langen statischen Fälle laufen jeweils 256 Takte ohne Fahrt und Aufbau; ein zweiter Seed ergänzt die zentrale Position. CUSTOM wurde mit drei bereits tatsächlich gemerkten Feldern und mit/ohne JAM geprüft. Dies ist eine begrenzte, zweckgebundene Stichprobe, kein erschöpfender Suchlauf aller Parameterkombinationen.

Gemeinsam: D, 100 BPM, 4/4, Dichte 100 %, alle Basisrollen und alle vier Farben aktiviert, kein Solo, automatische Spielweisen/Follow, beide Motivfunktionen aktiviert, unbegrenzte Szene, Aufbau/Fahrt AUS, Standard-Controllerbereiche 60–127, CC AN, Auto-Artikulation mit 0 ms Vorlauf. 48 kHz, nominell 256 Samples; Blöcke werden für die Steuer- und Beobachtungszeitpunkte zusätzlich an Viertelgrenzen geteilt. Weitere vorhandene P2-Nachweise umfassen andere Tonarten, Taktarten, Blockgrößen, Swing, Vorläufe und Transport.

| Pfad | Eingabe |
|---|---|
| p0–p4 | statisch: 0/0, 20/20, 50/50, 80/60, 75/95 % XY |
| p5 | horizontal: X 2→98→2 %, Y 35 % |
| p6 | vertikal: Y 2→98→2 %, X 35 % |
| p7 | diagonal: 2/2→98/98→2/2 % |
| p8 | je Takt: 0/0, 90/90, 10/80, 80/10, 20/20, 95/95, 50/50, 0/0 %; wiederholt |

Jeder Hauptpfad mit UNRUHE 0/50/100 %. Wechselraster: nächster Schlag. Namen und vollständige Eingaben unter `measurements/*/meta.json`. Kein erzwungener Katalogindex, kein erzwungener Satz und keine isoliert vorgespielte AR-/Blechquelle dienen als Erreichbarkeitsnachweis.

Der Standalone-Prozessorprüfer verlinkt das **bereits gebaute unveränderte P2-Shared-Code-Archiv**. Er bedient die öffentlichen Parameter und benutzt die vorhandene lokale LIVE-Beobachtung ohne Client und ohne Steuerbefehle. Es wurden keine Zugangsdaten/Deskriptoren archiviert. Roh-MIDI wird vollständig samplegenau aufgezeichnet; Material-/Harmoniebeobachtungen werden nach dem Block an Viertelzeitpunkten gespeichert. Ein kurzer Materialwechsel kann zwischen diesen Snapshots liegen. Gehörte Material-IDs sind deshalb beobachtete Untergrenzen, nicht der Beweis vollständiger Quellenabdeckung. Die Note-on/off-Zahlen sind dagegen aus dem vollständigen MIDI-Strom.

Diese Diagnose protokolliert außerhalb des Callbacks und ist **kein neuer Performance-Benchmark**. Zwei weitere Generator-Ablationen im privaten kopierten Fixture isolieren Ursachen der nativen MIDI-Befunde. Sie sind keine Produktpatches und nicht musikalisch mit dem Prozessor gleichzusetzen; ihre Grundeinstellungen und Klanghöhen weichen teilweise ab. Der jeweils gleiche Fixture wurde mit genau einem abgeschalteten Mechanismus verglichen.

### Bewertungsgrenzen

Keine Sample-Library wurde hier akustisch gehört. Gate-Zeit ist nicht Ausklangzeit, Velocity ist kein gemessener Schalldruck, CC-Zahl ist keine bestätigte Library-Dynamik. Ein Null-Gate kann einen One-Shot anschlagen; ein Long-Patch kann anders reagieren. Keine Aussage über Hörspielverständlichkeit, Klangschönheit oder bestätigte Abbey-Road-Umschalteigenschaften wird aus einer MIDI-Datei erfunden.

Die neue Matrix prüft vorwiegend volle Dichte/AUTO/4/4/D. Andere Dichten, manuelle Eingriffe, eingeschränkte Register und alle zwölf Transpositionen sind in den vorhandenen technischen Nachweisen berücksichtigt, aber **nicht akustisch neu bewertet**. DRUMS ist in der neuen Matrix AUS; seine vorhandenen Quellen, Ausführung und bereits geprüfte tatsächliche Live-/Exportausgabe werden gesondert behandelt. Eine lückenlose Untersuchung jeder Kombination oder jedes archivierten wissenschaftlichen Absatzes wird nicht behauptet.

## 2. Tatsächlicher musikalischer Bestand

602 gemeinsame Harmonieobjekte und 95 Akkorddefinitionen. Effektive Profilpools: Neutral 48, Barry 46, Herrmann 54, Williams 49, Morricone 14, Dark Synth 94, Goldsmith 63, Pop-Rock 39, Shore 78, X-MAS 50, Americana 71. Poolüberschneidungen sind zulässig; die Summen sind keine zusätzlichen eindeutigen Harmonien. CUSTOM spielt tatsächlich gespeicherte Inhalte, keinen zwölften eigenen Katalog.

Die kompilierte Registry enthält 150 kanonische Motivquellen, 227 Rollenfiguren, 121 Sequenzquellen, 44 Ereignisquellen und 20 Leadquellen. Das sind unterschiedliche Objektarten und Granularitäten, keine vergleichbaren Stücke und keine akustisch nachgewiesenen verschiedenen Gedanken. Dark Synth besitzt insbesondere **94 Harmonien**, nicht 236: Die gelegentlich als Paketgröße beschreibbaren 236 Objekte setzen sich aus 94 Harmonien, 109 Sequenzen, 29 Ereignissen und vier Leads zusammen.

Daneben existieren generative Quellen: `motifFor()` kombiniert sieben Rhythmusmodelle, sechs Konturen und drei Anfangsstufen mit phrasenbezogenen Varianten; diese Parameterkombinationen dürfen nicht als 126 sicher unterschiedliche hörbare Motive verkauft werden. Pop verwendet neun besondere zweitäktige Hookmodelle und sechs allgemeine Konturen sowie den gemeinsamen Motivkern. Barry besitzt 20 kompilierte Motivquellen und 16 aktive Rhythmusmodelle; die Quelldatei mit 25 Rhythmusentwürfen enthält auch ausgeschaltete Forschung. Williams besitzt 32 aktive der 48 geprüften Motivvorlagen und 13 kompilierte Rollenzellen. JSON-Zeilen, inaktive Entwürfe und kompilierte Quellen deshalb getrennt zählen.

555 Satzrezepte mit 602 Harmoniebindungen sowie 73 globale Morphing-Familien mit 114 Anwendungen sind vorhanden. Diese Metadaten helfen dem gemeinsamen Performer; sie bedeuten keine zweite gleichzeitig spielende Komposition. Die vollständigen Bindungen und Herkunftsverweise bleiben im Inventar erhalten. Archivierte Alternativfassungen werden nicht erneut als neues Material gezählt.

### Neue Palette: enger als die Harmonieauswahl

Elf Piano-Varianten aus acht Verfahren: P01, P02a einschließlich Zwilling, P02b, P03, P04 einschließlich Zwilling, P05, P06, P07, P08. P06 ist ausdrücklich noch nicht zugelassen; das ist keine unerklärte Fehlfunktion. Piano hat maximal zehn gleichzeitige Tasten. Die vorhandenen zyklischen Zellen behalten ihren Ursprung bzw. die Quellphase; die pauschale Vermutung eines Neustarts bei jeder XY-Bewegung bestätigt sich nicht.

16 konkrete Blech-Harmonie-/Formzuordnungen und ein generischer ergänzender Neutral-Hornpfad. Horns und Low Brass besitzen vier Stimmen; Trumpets drei und weiterhin die kurzen P1-Gates bis 480 Ticks. P2 hat die Artikulationsabsicht verfeinert, **keine heimlichen langen Trompetenpartituren hinzugefügt**. Aus sieben konfigurierbaren Tasten folgen nicht sieben automatisch genutzte musikalische Situationen.

[PRODUCTION_TABLES.md](PRODUCTION_TABLES.md) zeigt reale Note-ons, tatsächlich beobachtete IDs, lange Pausen und die zusätzlichen CUSTOM-Felder. [PROFILE_REVIEW.md](PROFILE_REVIEW.md) bewertet jedes Profil einzeln. Von 17 Blechvarianten wurden 14 in den natürlichen Snapshots beobachtet; drei nicht beobachtete Varianten sind kein Beweis allgemeiner Unerreichbarkeit.

## 3. Nachgewiesene Fehlfunktionen A

### A01 – RISS löst versehentlich die lange Barry-Fläche ab

Einstellung: Barry, XY 20/20 %, UNRUHE 100 %, ansonsten gemeinsame Parameter. Fall `s1-p1-z1-seed23-b32-j0`, q=0:

| Kanal / Funktion | tatsächliche Folge am selben Sample |
|---|---|
| 1 / LF | D3, C♯4, E4, F4, A4 (MIDI 62/73/76/77/81), Velocity 49/45/45/45/45 an; alle unmittelbar aus |
| 2 / RISS | A5, B♭5, B♭6 (93/94/106), Velocity 105/105/97 an |

Notennamen verwenden durchgehend **MIDI 0 = C−2**. q ist die Viertelposition ab Start, nicht die Taktnummer.

`noteOn()` räumt für Barry bei einer normalen automatischen Kurzflächenartikulation die alte lange Fläche ab. RISS verwendet denselben KF-Ausgang, ist aber ein unabhängiger kurzer Streichereinwurf. Damit wird seine technische Ausgabe irrtümlich wie die Entscheidung für eine andere Begleitartikulation behandelt. `colourEmission` schützt ihn vor einer anderen Zuständigkeit, aber nicht vor dieser Lang/Kurz-Ablösung.

Privates Ursachenfixture: über 32 Viertel summiert LF im Ausgang nur drei Notenviertel; ohne RISS 128 und ohne genau diese Ablösebedingung ebenfalls 128. Die Callstacks zeigen `removeActive → noteOn → riss → render → renderRhythmAt → process`. Das ist ein belastbarer Kausalnachweis, **keine Empfehlung**, die korrekte normale Lang/Kurz-Ablösung oder RISS abzuschalten.

Die Ruhe der gespeicherten CUSTOM-Quelle schützt nicht vor diesem Problem: Eine zusätzliche aktuelle CUSTOM-Unruhe kann den unabhängigen RISS auslösen. In der gesamten Matrix liegen die 449 LF-Null-Gates bei Barry bzw. dem Barry-CUSTOM-Feld. Nicht jede weitere Null-Gate-Kategorie wird ohne Einzeltrace derselben Ursache zugeschrieben.

Empfehlung: im vorhandenen Ausgabepfad den unabhängigen Gestenursprung bei genau dieser Ablösung beachten. Keine globale neue Ausnahme für beliebige Fremdtöne; kein zweiter Performer und keine Mindesthaltezeit.

### A02 – Neu angeschlagene RISS-Töne werden als veraltete Harmonieansprüche gelöscht

Einstellung: Neutral, XY 80/60 %, UNRUHE 100 %. Fall `s0-p3-z1-seed23-b32-j0`, q=2, Sample 57.600:

1. KF: D5/E♭5/E♭6 (86/87/99), Velocity 105/105/97, Note-on.
2. KF: E♭5/E♭6, sofortige Note-offs am selben Sample.
3. KF: C♯3/A3/F♯4 (61/69/78), Velocity 78, gewöhnlicher Akkordimpuls.

Die Reibung ist beabsichtigt; ihr sofortiges Ende ist nicht die definierte RISS-Dauer von 240 Ticks. `render()` gibt RISS vor der gewöhnlichen Kurzfläche aus. `padChord()` bereinigt in bestimmten Übergabekontexten danach die nicht zum neuen Voicing gehörenden Ansprüche auf demselben Ausgang. Es unterscheidet dabei alte Harmonietöne nicht von der soeben neu erzeugten unabhängigen RISS-Geste.

Im privaten Neutral-Fixture: 20 KF-Null-Gates; ohne RISS null; ohne die Barry-Ablösebedingung weiterhin 20; ohne Morphing null. Der konkrete Stack führt durch die Bereinigungslambda von `padChord`. Der Morphing-AUS-Versuch ist ausschließlich ein Ursachenvergleich mit anderem musikalischem Ergebnis, **kein Lösungsvorschlag**.

Empfehlung: harmonische Bereinigung und neue unabhängige Geste im bestehenden Renderer eindeutig ordnen bzw. zuordnen. Tatsächlich obsolete Ansprüche müssen weiterhin enden; die Geste darf nicht hinterher als alter Akkord behandelt werden. Tonhöhen, Häufigkeit, Doppelstöße, relative Velocities und Gates unverändert lassen. Normale Kurzfläche plus RISS muss auch die KF-Polyphonie von neun respektieren.

### A03 – Weitere gleichzeitige An-/Abmeldungen: enger offener Rest

In 393 Verläufen: 746 Null-Gates bei sonst vollständig geschlossener physischer Notenbilanz. 449 LF, 253 KF, 16 LB, vier AR, 16 GS, acht HM. Dies sind nicht 746 Hänger und nicht 746 nachgewiesen gleichartige Fehler.

Konkreter verbleibender Beleg: Neutral p8/Z50 bei q24 schickt GS/F♯3 (MIDI 66), Velocity 83, an und im selben Sample aus. Hier ist noch nicht entschieden, ob der Angriff vor der Ausgabe hätte entfallen oder eine gültige neue Lebensdauer hätte bekommen müssen. Eine pauschale Verlängerung würde musikalisch unzulässige Überlagerungen erzeugen. Das muss dispatchweise mit der bereits vorhandenen Ownership-Diagnose entschieden werden. Dieser offene Rest wird weder verschwiegen noch durch einen spekulativen Patch kaschiert.

Rohbelege: [FOCUSED_NOTE_EVIDENCE.json](FOCUSED_NOTE_EVIDENCE.json), [ZERO_GATE_EVIDENCE.json](ZERO_GATE_EVIDENCE.json), `measurements/causes/`. Die Ursache jedes wesentlichen Befunds, Empfehlung und Nebenwirkung stehen auch maschinenlesbar in [FINDINGS.json](FINDINGS.json).

## 4. Satzqualität B und vorhandenes Potenzial C

### B01 – Klavier: Gesamtlage ersetzt keine Handprüfung

Neutral, XY/Z 50/50/50, q64/Takt17 des 256-Takt-Verlaufs: `1024 Fremde Orte`, D7♭9, tatsächlich OC-P08/500011. Piano schlägt gleichzeitig D1/D2/D3/A3/E♭4/F♯4/C5 an (38/50/62/69/75/78/84). Velocity: tiefster Ton100, übrige96. Dieselbe breite Lage tritt erneut auf; kein isolierter Parserfehler.

Der Akkord ist harmonisch sinnvoll: Grundton, Quinte, kleine None, Terz, kleine Septime. Das Problem ist nicht ein falscher E♭-Ton. Es ist die Übernahme eines weit gespreizten gemeinsamen Flächenvoicings als angeblich zweihändiger Klaviersatz. Selbst die beste Aufteilung in zwei sortierte Hände hat eine größte Handweite von 22 Halbtönen. Der vorhandene Satzvertrag nennt 16 Halbtöne und eine mögliche reine Handumverteilung. `makePiano()` prüft Register und Gesamtpolyphonie, aber diese Handinformation nicht.

Das virtuelle Instrument kann den Satz selbstverständlich abspielen. Eine bewusste orchestrale Klanggeste darf breit sein. Suboptimal ist die fehlende Unterscheidung und die behauptete Gleichwertigkeit mit dem vorhandenen Handvertrag. Empfehlung: die vorhandenen Handangaben nach der konkreten harmonischen Auflösung prüfen; mögliche reine Umverteilung ohne Ton-/Zeitänderung nutzen, verbleibende Fälle klar ausweisen. Keine stillen Farbtonlöschungen und keine allgemeine zeitliche Zerlegung.

### B02 – Lange Blechstimmen bleiben in der Kurzrollen-Ausdruckslogik

Im Neutral-Langfall haben Horns über 256 Takte **nur CC1=87 und CC11=127**, während LF 1.328 CC1-Ereignisse im Bereich60–122 und 1.155 CC11-Ereignisse im Bereich60–127 bekommt. Bei Herrmann p8/Z100 besitzt auch der bis zu sieben Viertel gehaltene Low-Brass-Satz nur die beiden konstanten Werte.

Ursache ist eindeutig: `dynamicsCc()` behandelt ausschließlich LF/LB als `sustained`, GS/HM als `melodic`. Die neuen Bläser gelangen damit selbst bei langen Noten in `ExpressionGesture` zum konstanten `steady`-Referenzmodell. Das ist bei vielen Klavier-/Kurznoten passend, bei einem langen Choral aber eine ungenutzte bereits vorhandene musikalische Fähigkeit.

Die kleine Verbesserung liegt in der fachlich richtigen Anbindung des tatsächlichen Blechgedankens an die bestehende Ausdrucksplanung. Nicht jede Hornnote ist lang, nicht jeder lange Ton braucht einen neuen Bogen, und ein harmonisch gebundener Ton darf nicht pro Akkord künstlich neu anschwellen. **CC-Phrasierung ist hier keine Freigabe der zurückgestellten automatischen Sample-Swell-Artikulationen.** Library-Zuordnung und tatsächliche Lautstärke müssen anschließend akustisch geprüft werden.

### C01 – Umfangreicher Katalog, kleine Orchestrierungsmenge

Goldsmith und Shore besitzen aktuell keine Piano-Satzroute. Herrmann erreicht in den 29 Stilfällen vier Pianoanschläge, Williams24; Americana2.696. Das ist keine sinnvolle Rangliste der Musikqualität. Es zeigt, dass gleichermaßen aktivierte Instrumentenfelder sehr unterschiedliche tatsächlich geschriebene Aufgaben haben.

Die korrekte Ursache ist meist eine begrenzte Quellenbindung: beispielsweise Goldsmiths B08 an JG-H-065 und die passende Form/Leadbedingung, Williams' B05 an JW-H56, Herrmanns getrennte B06-Komponenten an HE-H51. Eine benachbarte beliebige Harmonie ist nicht automatisch ein gleichwertiger Satz. F/U-Tonabsichten und Polychord-Komponenten dürfen dabei nicht pauschal als Akkordfremdtonfehler ausgefiltert oder freigegeben werden.

Die Lösung ist nicht, allen Profilen dieselben generischen Bläser aufzuzwingen. Zunächst bestehende Sätze verfeinern und die tatsächlichen Einsatzbedingungen verständlich machen. Falls eine spätere Forschung nötig ist, nur konkrete fehlende Satzinformationen zu bestehenden IDs ergänzen. Der [Claude-Auftrag](CLAUDE_QUALITY_AUFTRAG.md) ist darauf begrenzt.

### C02 – P06: bewusst zurückgestellte Klavierantwort

Die Zelle OC-P06/500009 ist in der Tabelle enthalten, `pianoRouteFits(context==7)` liefert jedoch ausdrücklich `false`. Der bestehende Motiv-/Antwortplan besitzt die melodische Antwortidentität; eine parallel zugelassene neue Pianozelle könnte sie unkoordiniert ersetzen. Dazu ist der Vorhaltvertrag noch nicht allgemein aufgelöst. Dies ist eine offen dokumentierbare bestehende Begrenzung, **kein Grund zum einfachen Entfernen der Prüfung**.

### C03 – Provenienz schützt Wiedererkennung, begrenzt aber Quellenwechsel

Williams im zentralen Langfall:

| Viertelposition | aktuelle Harmonie | tatsächliche HM-Folge | relative Einsätze / Gates in Vierteln |
|---:|---|---|---|
|0|JW-H25, D|F♯4–D4–A3–F♯4|0/2/3/3,5 · 2/1/0,5/0,5|
|16|JW-H25, F♯|B♭4–F♯4–C♯4–B♭4|gleiches Muster|
|40|JW-H30, F|A4–F4–C4–A4|gleiches Muster|
|96|JW-H07, D|F♯4–D4–A3–F♯4|erste Dauer auf1 verkürzt, übrige1/0,5/0,5|

Die Intervallkontur −4/−5/+9 bleibt erhalten; Anpassung und Wiederkehr funktionieren. Die Aufnahme ist aber ein erinnerter freier Gedanke (`vocabularyId=0`), kein Beleg dafür, dass hier eine kanonische JW-M-Vorlage erklingt. `authoredMotifUncached()` verhindert nach einem freien Präfix bewusst das nachträgliche Aufpfropfen einer anderen Quellenidentität. Das schützt das bereits Gehörte. Die passende Frage lautet deshalb: Wird an einem echten späteren Neugedankenpunkt vorhandenes kanonisches Material angemessen erwogen? Nicht: Wie erzwingt man mehr Motiv-IDs pro Minute?

Die Analyse erkennt 3.717 anhand einer Zwei-Viertel-Pause getrennte Notengruppen. Das sind **keine 3.717 semantischen Motive**. 28 HM-Gruppen mit mindestens drei Noten wiederholen nur einen Pitch; einzelne stammen aus freien Linien. Daraus folgt kein bewiesener Fehler der kanonischen Motivtransformation. Die beigefügten konkreten Folgen ermöglichen stattdessen eine Hörbewertung von Prägnanz, Wiedererkennung und tatsächlicher Fragmentierung.

## 5. Alle Rollen im musikalischen Zusammenhang

| Rolle | Tatsächlicher Pfad / Mikroprüfung | Kritisches Urteil und Konsequenz |
|---|---|---|
| LF lange Fläche | Gemeinsames Voicing, charakteristische Töne, Bindungen und bis zu sehr langen gültigen Gateketten; z. B. Neutral-Langfall maximale einzelne Note112 Viertel. | Lange Harmonie ist nicht automatisch Stagnation. Gültige Bindungen erhalten; A01 ist hiervon zu trennen. Nicht jede neue Phrase braucht einen Neuanschlag. |
| KF kurze Fläche | Normale Impulse, kanonische Schichtfiguren, RISS auf demselben Ausgang; Standard max720 Ticks, Quellenverträge können davon abweichen. | A02 ist eine echte zeitliche Kollision. RISS-Reibungen sind bewusst außerhalb des regulären Akkords. Velocity105/97 im Beleg entspricht der akzeptierten RISS-Abstufung; keine erneute pauschale Lautstärkeänderung. |
| LB langer Bass | Akkord-/Slashbass, eigene Pedallebensdauer und Übergabe. | Bassloses Feld kann beabsichtigt sein. Bewusste Dissonanzpedale nicht „korrigieren“. 16 Null-Gates bleiben einzeln zuzuordnen; kein allgemeiner Bassausfall in der Matrix bewiesen. |
| KB kurzer Bass | Vollständige rhythmische Zellen, Sequenzen und Eintrittsartikulationen. | 48.720 tatsächliche Angriffe, keine Null-Gates in dieser Matrix. Das beweist Aktivität, nicht perfekte Balance. Nicht im Namen der Zurückhaltung jede Figur zerstückeln. |
| AR | Stock-Arp, phrasierte Figur, unabhängige Sequenz oder Antwort; Quellenphase bleibt eigenständig. | Neutral-Langfall74,95 %, Williams68,46 % klingende Gatezeit; nicht automatisch zu hoch, gerade bei ausdrücklich akzeptierter Phrasierung. Lang anhaltende Synth-Zyklen sind ein anderes musikalisches Ziel. Vier unmittelbare Abbrüche offen. |
| TU | Farbiger Einzelimpuls, Ereignisfeld, Echo oder übernommene tiefe Pianogeste. | Nicht bloß zufälliger hoher Ton. Vier Standardstimmen, bei Sequenzstrategie andere Grenzen. In einigen Schichtstilen am zentralen Punkt vollständig abwesend: kein automatischer Defekt. |
| ST | Fester Trigger ohne Tonartbezug oder tonaler Akzent; beide Modi bleiben getrennt. | Im untersuchten Standardrouting Fest/Note36. Daraus keine harmonische Funktionsanalyse eines unbekannten Samples ableiten. Vorhandene Fest/Akkord-Prozessorprüfungen statt neuer Aktivitätssteigerung verwenden. |
| GS | Melodische Gegen-/Antwortstimme oder ausdrücklich unabhängiger Sequencer. | Dark-Synth-Zentralfall1.516 Angriffe sind nicht1.516 konkurrierende Leadnoten. Shore-Pause138,5 Takte ist ein akustischer Prüfpunkt, keine pauschale Rollenfreigabe. |
| HM | Optionaler Vordergrund, gespeicherte freie/kanonische Motive, vollständige Reprise und Varianten. | Konkrete Wiedererkennung vorhanden. Barry74-Takt- und Herrmann55,25-Takt-Pause können im Szenenkontext zu lang wirken; keine neue Leadquote. Acht Null-Gates offen. |
| Piano | Gemeinsamer zweihändiger Ausgang, vorhandene Aufgabenübernahme AR/KF/LB, längere Pflichtansprüche bei wiederholter gleicher Taste. | Kein eigener Harmonie-Zufallsgenerator. B01 Handvertrag; C02 zurückgestellte Antwort. Konstantes CC ist bei perkussivem Piano häufig eine sinnvolle Wahl. |
| Horns | Ergänzender/ganz geschriebener Choral, lyrischer Ruf, gebundene Farbe. | B02 Ausdruckslücke; D01 Atem. Ein aktivierter Hornkanal ist keine generische Dauerbesetzung jedes Stils. |
| Trumpets | Kurze, quellenbezogene Geste, Marcato/Staccatissimo aus tatsächlichem Rhythmus. | P1-Kurzpartitur ist absichtlich erhalten. Eine Long-Tastenbelegung erweitert deren Satz nicht. Kein neuer Langtrompetenimport in diesem Auftrag. |
| Low Brass | Tiefe geschriebene Komponenten, Impulse, unabhängige Polychord-Schicht. | Nicht einfach ein zweiter Bass. B02 Ausdruck; getrennte Dissonanzkomponenten und Registerverhältnisse schützen. |
| Drums | Manueller12-Spur-Sequencer auf eigenem Ausgang,19 konkrete X-MAS-/Americana-Mustervarianten. | Keine neue natürliche Aktivitätsmessung, da Matrix Werkseinstellung AUS. Bestehende eigens geschriebene Akzente statt Zufallshumanisierung. Keine akustische Behauptung über Pauke/Besen/Schelle aus MIDI-Notennummern. |

Der Drum-Pfad benutzt 240-Tick-Schritte,120-Tick-Gates, notierte Spur-/Schrittvelocities, feste Akzentanhebung20 und gemeinsame Freigabe bei identischen Tasten. Die feste Gate-Länge ist für One-Shots plausibel; bei einem unpassenden Long-Patch wäre sie keine instrumentale Artikulation. Gegenwärtig kein nachgewiesener musikalischer Fehler und kein Anlass für einen neuen Percussion-Kern. Die vorhandenen tatsächlichen Prozessor-/Exportpaare enthalten aktivierte Drums, Swing, CC und technische Anwahlen.

## 6. Stimmführung, Register, Verdopplung und musikalische Betonung

Tonklassen allein reichen zur Bewertung nicht. Die Runtime unterscheidet aktuelle Akkorde, weitere zugelassene Sammlungen, ausdrücklich gemeinte Fremd-/Vorhalttöne, unabhängige Bassfiguren und feste unbekannte Trigger. Polychorde müssen in Komponenten beurteilt werden. Ein pauschaler Vergleich aller MIDI-Töne mit einem einzigen Dreiklang würde gerade Herrmann, Goldsmith und Dark Synth falsch bewerten. Die bestehenden Quellenverträge und die zwölftransponierte P2-Prüfung sind hierfür die gültigen Nachweise; dieser Audit behauptet keine neue allumfassende Harmoniezertifizierung jedes aufgenommenen Ereignisses.

Die registrierten Lagen-/Stimmführungswege können offene/kompakte reduzierte Sätze, Farbstimmen und physisch gebundene Gemeinsamtöne unterscheiden. Im Beispiel D7♭9 ist die Harmonik erhalten, die instrumentale Griffzuordnung aber fraglich. Ein Wechsel der Quelle und ein großer Tonhöhensprung sind wiederum nicht automatisch ein Voice-Leading-Fehler: Die `max_single_onset_leap`-Spalte misst aufeinanderfolgende einzelne Anschläge, keine optimierte Zuordnung polyphoner Stimmen. Diese Zahlen werden nicht als Stimmführungskosten missdeutet.

270 Fälle besitzen mindestens einen Viertel-Snapshot mit einer exakten Tonhöhe in drei Rollen. Beleg: Neutral0/0/0 bei q48, Gm, B♭2 (58) gleichzeitig LF/Horns/Piano. Das kann tragende Farbe plus erneuter Klavieransprache sein. Derselbe Pitch beweist keine überflüssige Verdopplung; ein vollständiger gleichzeitiger Akkord in zwei Sektionen ist anders zu beurteilen als ein gemeinsamer Anker. [DOUBLING_EXAMPLES.json](DOUBLING_EXAMPLES.json) ist eine akustische Prüfliste, **keine automatische Löschliste**.

Notierte Akzent-/Innenstimmenvelocities werden bewahrt. Im Klavierakzent liegt der Bass100 gegenüber96 im übrigen Satz; im RISS105 gegenüber97 für die zusätzliche obere Reibung. Gleiche Velocity aller Töne eines Hornchorals kann gewollte homogene Artikulation sein, bei einer Sololinie aber mechanisch wirken. Eine sinnvolle spätere Feinoptimierung müsste Leitstimme, Zielton, metrisches Gewicht oder Schlussfunktion benennen. Wahllose Timing-/Velocity-Abweichung wird ausdrücklich nicht empfohlen.

## 7. Phrasen, Entwicklung, Rollenübergaben und Morphing

Die langen statischen Fälle widerlegen ein generell eingefrorenes System: am identischen50/50/50-Punkt werden je nach Stil drei bis17 Wendungs-IDs über256 Takte verwendet; das ruhige gespeicherte CUSTOM-Feld bleibt absichtlich bei einer Idee. Die konkreten Rollen und Motive verändern sich zusätzlich. Automatische Entwicklung ist vorhanden und darf nicht erneut durch große Halteschichten „stabilisiert“ werden.

Musikalisch erhebliche Unterschiede bleiben: Barry hält LF/LB am zentralen Punkt durchgehend, während Williams zwischen langer/kurzer Fläche und bewegtem Bass wechselt. Herrmann hält dort LF/LB, schichtet aber viele kurze harmonische Ereignisse und AR darüber. Shore hat eine lange GS-Pause bei weiterlaufenden anderen Rollen. Keine dieser Messungen allein sagt, dass eine Stimme häufiger spielen sollte. Relevant ist, ob der Gedanke zur Szene passt und ob die konkrete Wiederkehr als solche wahrnehmbar ist.

Atemfrage D01: Der generische Neutral-Hornpart hält C3 (60), Velocity64, bei q368/400/432 jeweils24 Viertel, also sechs Takte/14,4 Sekunden. Die kanonische Ausgangsvorgabe nennt spätestens vier Takte und≥240 Ticks Lücke. Ein Ensemble kann versetzt atmen; ein alleiniger gehaltener MIDI-Part sagt darüber nichts. Deshalb kein pauschales Abschneiden nach vier Takten. Zuerst klären, ob der konkrete Part eine Ensemblebindung oder eine Einzelstimme darstellen soll, dann vorhandene Teilphrasen nutzen und den Rest des harmonischen Satzes erhalten.

Bei neuen Farben entsteht Aufgabenübernahme aus tatsächlich zugelassenen Anschlägen. Eine vorausgehende Pause darf AR/Bass nicht vorsorglich sperren. Alte gültige Gates dürfen fertig klingen; neue Quellen behalten ihre Phase. Diese vorhandene Architektur ist ein sinnvoller Ansatz für Instrumentierungsübergänge und braucht keine parallele Orchestrierungsengine. RISS A01/A02 zeigt jedoch, dass die **Kombination** zweier lokal sinnvoller Zuständigkeitsregeln trotzdem einen Fehler ergeben kann. Die richtige Reaktion ist eine lokale Reihenfolgen-/Ursprungsbereinigung, kein zusätzlicher Kompensationsplan.

Die Untersuchung liefert keinen Nachweis, dass jeder schnelle Wechsel jede Rolle störungsfrei und musikalisch überzeugend übergibt. Die 44 weiteren Null-Gates und die endliche Stichprobe begrenzen dieses Urteil. Die akzeptierten bisherigen Wiedereinstiegs-/Morphing-Korrekturen bleiben unverändert. Es werden keine neuen Pausen, Zwischenphrasen oder Latenzen vorgeschlagen.

CUSTOM erfordert besondere Sorgfalt: Das erste Referenzfeld enthält nur zwei sehr ruhige Barry-Aufnahmen mit Quell-Y etwa3/10 %. Ein hoher geometrischer CUSTOM-Y-Wert ist nicht automatisch die Intensität einer gespeicherten Quelle. `applyCustomMaterialSettings()` benutzt deren musikalischen Inhalt. Das erste Feld ohne HM/GS ist deshalb kein allgemeiner CUSTOM-Motivfehler. In den bereits bestehenden Mix5/Mix8-Feldern werden zusammen2.632 HM- und1.074 GS-Noten tatsächlich ausgegeben. Nicht angefahrene Punkte dürfen nicht als technisch unerreichbar gelten. JAM und normales Feld wurden getrennt erhalten.

## 8. Artikulation und Ausdruck

Die P2-Automatik erzeugt eigenständige technische Tasten, respektiert MIDI0, ordnet Keyswitches vor musikalischen Anschlägen und lässt alte gehaltene musikalische Noten bestehen. Die bestätigten Foundations-Zuordnungen und der variable Vorlauf sind keine Bestätigung der akustischen Umschalteigenschaften. Long/Staccatissimo/Marcato/Tenuto sind im natürlichen Material beobachtet; die drei Swell-Zuordnungen bleiben konfigurierbar, ohne automatische Verwendung.

Die vorhandene CC-Planung ist keine globale periodische Standardwelle: gemessene Referenzstützpunkte werden nach tatsächlicher Dauer, Kontur, Verbindung und Rolle ausgewählt; verbundenes Material trägt den letzten Wert weiter. Das ist eine zu bewahrende Stärke. LF/LB/HM-Beispiele besitzen unterschiedliche tatsächliche CC-Verläufe. B02 ist die begrenzte Frage ihrer bisher fehlenden Anwendung auf lange Blechgedanken.

Mehrere Rollen auf demselben physischen MIDI-Kanal können nur **einen** CC1-/CC11-Zustand besitzen. Die bestehende gewichtete Zusammenführung kann keine unabhängigen Verläufe für zwei Patches desselben Kanals erfinden. Das ist eine MIDI-Grenze, keine defekte Einzelrollenregel. Für unabhängige Prüfung die bereits vorgesehenen getrennten Kanäle benutzen; keine zusätzlichen Ausgänge implementieren.

## 9. Echtzeit und Sicherheit F

Keine Dateioperation, Heap-Allokation oder neue Datenvalidierung wurde in die Runtime eingebaut. Diagnose-I/O findet nur im separaten Offline-Prüfer statt. Die Produktverzeichnisse `Source`, `data`, `Tests`, `CMakeLists.txt` und Versionsangaben sind gegenüber7cc193a unverändert.

Der vorhandene Leistungsbericht wird nicht beschönigt: Windows-P2 meldete bei64Samples je13 Budgetüberschreitungen in Auto0ms/20ms, alle im allerersten Block; bereits P1 und P2 AUS hatten dieselben13. Nach dem Start und bei128Samples keine Überschreitung dieser Messreihe. Linux zeigte seltene hohe **CPU**-Blöcke, teilweise bereits P1, nicht vollständig zugeordnet. Ein reines Scheduling-Argument ist dafür nicht belegt. Details und Originalwerte unter [P2 PERFORMANCE](../../development/5.0/p2/PERFORMANCE.md).

`nextOnset()` benutzt absichtlich einen nur innerhalb der Abfrage gültigen Memo; Stimmen, Harmoniegrenzen, Reservierungen und Motivgedächtnis können zwischen zwei Abfragen wechseln. Colour-Platzierung besitzt bereits vollständige Kontext-/Strukturschlüssel und vorbereitete binäre Anschlagsuche. Daraus folgt kein Freibrief für abfrageübergreifende Caches. In diesem Audit ist **kein zusätzlicher belastbarer Runtime-Performancegewinn gemessen**. Keine Mikrooptimierung oder Verkürzung musikalischer Entscheidungen wird vorgeschlagen.

Kleiner technischer Befund F02: `LiveProcessor.inc` nennt im Produktstatus weiterhin `4.0 DEV`, obwohl das geprüfte Produkt5.0 ist. Das ist ein veraltetes Label, kein Nachweis eines Protokoll- oder Musikfehlers. Später nur die Produktversionsquelle korrigieren; unabhängige LIVE-Protokollversion unangetastet lassen.

## 10. Konkrete nächste Entscheidungen

1. **A01/A02:** zwei lokale Korrekturen, getrennte Ursachenbelege und gemeinsame Abnahme; übrige Ausgabepfade beibehalten.
2. **A03:** verbleibende belegte Dispatches einzeln zuordnen, keine pauschale Null-Gate-Mindestdauer.
3. **B02:** bestehende Ausdrucksmodelle am tatsächlich langen Blechgedanken ausprobieren, unveränderte Noten und ungekürzte CC-Vorher/Nachher-Verläufe belegen.
4. **B01/D01:** Hand- und Atemverträge der vorhandenen Sätze konkretisieren, virtuelle Orchesterklanggeste und Einzelspieler nicht verwechseln.
5. Erst nach dieser Hörentscheidung **C01–C03** gezielt erschließen. Keine neuen Quellenmengen als Ersatz für die Qualitätsarbeit.

Der ausführbare [OPTIMIERUNGSPLAN.md](OPTIMIERUNGSPLAN.md) nennt Grenzen, Prüfkriterien und notwendige Hörentscheidungen. [FINDINGS.json](FINDINGS.json) / [.csv](FINDINGS.csv) führen14 Befunde A–F mit Quelle, Einstellung, tatsächlichem Beleg, Ursache, Nutzen und Nebenwirkungen. Ein Befund kann eine bestätigte Datenbeobachtung mit noch offener musikalischer Bewertung sein; das ist explizit gekennzeichnet.

## 11. Hörbelege und Abschlussgrenzen

[QUALITY_AUDIT_MIDI.zip](QUALITY_AUDIT_MIDI.zip) enthält sechs zusammenhängende unveränderte tatsächliche Prozessor-Verläufe. [HÖRANLEITUNG](listening/HOERANLEITUNG.md) benennt Einstellungen, kritische Zeitpunkte, Kanäle und die Sample-zu-Tick-Rundung. Dies sind **keine erfundenen Korrektur-A/Bs**: Es wurde nichts implementiert. Die privaten Ursachenablationen werden nicht als klanglich bessere Version präsentiert. Vollständige samplegenaue Rohdaten bleiben maßgeblich.

Der Research-Stand enthält Dokumente, maschinenlesbare Bestände, vollständige komprimierte Messdaten, unabhängige Diagnosewerkzeuge, Beleg-MIDI und konkrete Folgeaufgaben. Kein neuer Plugin-Build, keine Änderung an4.x, keine musikalische Runtime-Änderung und kein Release. Die praktische akustische Prüfung aller Libraries/Instrumentierungen und der offene Rest A03 bleiben ausdrücklich ausstehend; der Analyseauftrag wird nicht als vollständige musikalische Freigabe des Produkts ausgegeben.
