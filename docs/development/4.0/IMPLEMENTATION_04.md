# STROMSCORE 4.0 DEV – Auftrag 04: musikalische Identität und Realisierung

Referenz: `4c63314`, Produktquellstand aus Auftrag 03 `2492ea7`. Neue Implementierung: `3c93d0a`, Branch `develop/stromscore-4.0`. [Vollständiger Auftrag](auftrag04/REQUEST.md). **Technisch abgeschlossen. Die vollständigen geordneten MIDI-Ereignisströme bleiben unverändert.**

## Ergebnis und Beobachtungsgrenze

`Generator::musicalState()` beschreibt die bereits von der gemeinsamen Engine beschlossene und ausgeführte Musik. Es ruft keine Auswahl-, Wiederkehr- oder Orchestrierungsplaner auf und entscheidet keine neue Musik. Die API hat mit den Tests und dem Produktionspfad-Diagnoseprogramm konkrete Verbraucher.

Die Beschreibung umfasst alle acht Stile. Sie ist kein universeller Arrangement-Container, kein Generator-Speicherabbild und noch kein wiederherstellbares Lieblingsspielart-Preset. Insbesondere gibt es keine neue Spielartnummer und keinen Identitätswechsel durch einen neuen Zufallswert.

**„Ausgegeben“ bedeutet hier: in die MIDI-Ereignisliste des Kompositionskerns geschrieben.** Externe Patches und tatsächlich hörbarer Klang sind unbekannt. Die nachgeschaltete Zusammenführung mit Keyboard-/Drum-Noten im Plugin und die DAW sind zusätzliche Beobachtungsgrenzen. Die bestehenden tatsächlichen Prozessor-/Live-/Exporttests sichern diesen Produktionspfad ab; die neue Kern-API behauptet keine akustische oder separate endgültige Host-MIDI-Bestätigung.

## Vier getrennte Beschreibungen

| Bereich | Tatsächlich enthalten | Nicht damit gleichsetzen |
|---|---|---|
| `MusicalIdentity` | Stil und interne Score-/Pop-Strategie; tatsächliche Wendungs-ID; vollständige quellbezogene Akkorddefinitionen mit Dauern/Bassvorgaben; Färbungsstrategie; Bindungstonklassen; harmonisches Schichtobjekt; Tonvorratskontext; ausgewählte Grundmaterial-/Rhythmusreferenzen, etablierte Motive und gemeinsame Rollenbezüge; vorhandene Wiederkehr-Policies | XYZ/Variation/Abwechslung als Spielart-ID; eine garantierte Ausführung sämtlicher Bestandteile |
| `MusicalDevelopment` | Abschnitts-/Phrasen-/Akkordgrenzen; tatsächlich vorhandene Quellenverwendungen mit Ursprung, Perioden und Phasen; Schichtstadium/Verschmelzung; eigenständiger Pedalplan samt Relation/Lebensdauer; vorhandener Bassphrasen-/Arp-Phrasenplan und Echoverlauf; unabhängige Motiv-, Wiederkehr-, Varianten-, Reprisen-, Antwort- und Linienzustände; ausstehende Bassübergabe aus Auftrag 03 | Neue Grundidentität bei jeder Fortschaltung, Fragmentierung, Registerlage oder Pausenphase |
| `MusicalExecutionState` | Laufzustand und bestehende 960-PPQ-Positionen; begrenzte Wertkopie der vorhandenen Notenansprüche einschließlich Ausgang, Kanal, Ton, Freigabezeit, Groove-/Pedal-/Schichtbesitz und Materialherkunft; Zusammenfassungen pro Ziel | Eine zweite Notenverwaltung; einen beliebig rekonstruierbaren Transportverlauf |
| `RoleRealization` | Versuchs-, Zulassungs- und tatsächliche Anschlagszahlen; letzter Versuch, letzter zugelassener Beitrag und letzter geschriebener Note-on samt Material-, Zeit-, Harmonie- und Stilbezug; aktuelle und zuletzt abgelöste Planverwendung mit Beitragsnachweis | Vollständigen Ereignisverlauf oder einen vollständig erklungenen Satz/ein vollständig wiederholtes Motiv |

Die neun Zielplätze bleiben LF, KF, LB, KB, AR, TU, ST, GS und HM. Ihre Indizes bezeichnen bestehende musikalische Ausgabeziele, keine fest eingebauten MIDI-Kanalnummern. Die Kanalzuordnung gehört zum Ausführungszustand. Die tatsächlichen Instrumentenprüfungen und Mute-/Solo-Entscheidungen bleiben im vorhandenen Pfad.

### Stabile Referenzen und musikalischer Inhalt

`MaterialReference` unterscheidet Stock-Spielweise, Hook, verfasste Rhythmik, Schichtfigur, Sequenz, Einzelereignis, gespeichertes Motiv, Antwort, Pedal, Harmonieanker und freie Linie. Katalogmaterial behält seine bestehenden IDs. Stock-IDs sind die bestehenden musikalischen Musterkennungen, einsbasiert dargestellt; sie sind keine neuen Katalogeinträge. Null beziehungsweise ein unbekannter Inhalt wird nicht in erfundene Themenidentitäten umgewandelt.

Vorhandene Sequenz-/Schichtquellen werden für den Vergleich nach relativen Tonfolgen, Tonfunktionen, Einsatzzeiten, Dauern und ihren vorhandenen Entwicklungsmerkmalen beschrieben. Ihre Velocity zählt nicht als neue Grundidee; vollständige Oktavverschiebung einer Sequenz ebenfalls nicht. Verschiedene IDs mit gleichem bekannten musikalischem Inhalt können äquivalent sein. Die Referenzen bleiben zusätzlich sichtbar; ein Inhaltsfingerabdruck ist kein musikalisches Qualitätsurteil.

Die Harmoniekennung bleibt erhalten, ihr Inhalt wird zusätzlich aus der tatsächlich gewählten Vorlage gelesen. Tatsächliche Akkordlagen oder einzelne laufende Akkordpositionen bilden keine neue vollständige Harmonieidentität. Flexible Färbung wird als erlaubte Strategie beschrieben, geschützte Farbe als solche bewahrt. Der aktuelle Tonklassenkontext steht gesondert im Entwicklungszustand. Polychordkomponenten und bindende Töne verschwinden nicht in einer gemeinsamen Tonklassenunion.

`compareIdentity()` meldet **Teilunterschiede**: Stil, harmonisches Grundmaterial, bekannte Rollen-/Motivmaterialien, Anreicherung bisher unbekannter Informationen und Tonartkontext. Die erstmalige Fertigstellung eines aufgenommenen Motivs ist Anreicherung. Eine Variante desselben Originals ändert nicht dessen Materialidentität. Der Vergleich löst keinen Enginewechsel aus und ist noch keine vollständige musikalische Distanzfunktion für ALTERNATIVE. Neue Quellen können auch Teil natürlicher Entwicklung sein; eine allgemeine Grenze zwischen „neue Gesamtspielart“ und „neues Teilmaterial“ wird hier nicht durch eine versteckte Regel erzwungen.

### Plan, Zulassung und wirklicher Anschlag

Die zusätzliche Beobachtung sitzt am vorhandenen `noteOn()`-/Ownership-Pfad:

1. Ein Versuch kann von bestehenden Rollen-, Aktivitäts-, Chase- oder Registerprüfungen abgelehnt werden: `notAdmitted`.
2. Ein musikalischer Beitrag kann einen bereits vorhandenen/geteilten Anspruch fortführen, ohne neuen Anschlag: `claimContinued`.
3. Erst ein tatsächlich in `EventList` geschriebener Note-on erzeugt `physicalAttack` und erhöht den Anschlagszähler.
4. Ein voller Ausgabepuffer wird gesondert als `outputOverflow` sichtbar. Die ursprüngliche musikalische Fehlerbehandlung wird dadurch nicht verändert.

Materialmetadaten hängen direkt an den bereits vorhandenen `Active`-Ansprüchen. Es gibt keine zweite Freigabeliste. Gehaltene Töne behalten deshalb einen Ausführungsbezug, auch wenn die aktuelle Harmonie oder geplante nächste Figur schon anders ist. Ein vergangener Anschlag trägt seine damalige Harmonie; er wird nicht nachträglich zur gerade angezeigten Wendung umetikettiert.

`PlanEvidence.lastRetired` hält nur die zuletzt abgelöste Verwendung dieses Zieles, samt Kennzeichnung, ob sie beigetragen hat. Eine bloß ausgewählte Quelle kann somit ohne einzigen Beitrag abgelöst werden. Ein solcher Plan wird nicht als gehörte Figur bezeichnet. Eine gewählte Stock-Spielweise kann bei der Lang-/Kurz-Gruppe sichtbar sein, obwohl nur eines ihrer Ziele tatsächlich beiträgt; dafür bleiben Zielzustand und Ausführungsbelege getrennt. Ein Beitrag beweist weder, dass sämtliche Töne der Figur gespielt wurden, noch deren akustische Erkennbarkeit.

Eine separate **Ausführungsepoche** unterscheidet Neustart, Profilwechsel und Positionsrekonstruktion von einer früheren Verwendung an derselben absoluten Tickposition. Sie ist kein Musikmaterial und geht nicht in den Identitätsvergleich ein. Bestehende Zufalls-/Musterindizes bleiben unverändert.

## Erhaltung der acht Stilfähigkeiten

| Stil | Vorhandene Substanz in der Beschreibung |
|---|---|
| Neutral | Tatsächliche harmonische Vorlage und Stock-Spielweisen, freie Linien-/Vorhaltszustände, reale Motivoriginale, Wiederkehr und Antwortbezüge |
| John Barry | Geschützte harmonische Farben/Bassvorgaben; tatsächliche Barry-Rhythmus- und Motiv-IDs; getrennte Material- und Reprisenstände der Stimmen |
| John Williams | Verfasste Rhythmus-/Bassquellen, gemeinsame Tonvorräte, Motivmaterial und Wiederkehr; unabhängige Pedale und bereits abgenommene Arp-Phrasierung als vorhandener Plan |
| Jerry Goldsmith | Harmonie-/Bindungsdefinition, koordinierte Schichtquellen und Gruppenzusammenhänge, Einzelereignisse und tatsächlich ausgeführte Claims |
| Bernard Herrmann | Untere und obere harmonische Komponenten einschließlich Entwicklung/Verschmelzung, hohe/tiefe Pedalvorgaben, geschützte Quellen und Schichtfiguren |
| Ennio Morricone | Quellenbezogene Bindungstonklassen; gehaltene tatsächliche Noten statt erfundener Neuanschläge; melodische Materialien und Stimmzustände |
| Dark Synth | Eigenständige KB-/AR-/GS-Quellen, vollständige Perioden/Zyklen/Ursprünge; Echoverlauf und Ereignispläne; Übergabegrund, Dringlichkeit und Termin aus Auftrag 03 |
| 80s Pop-Rock | Tatsächlich aufgenommenes Hook-Material mit Rhythmus/Dauern, unabhängige melodische Zustände, bestehende Wiederkehr/Variation und Bassphrasen |

Kein Profil wird auf dieselbe Standardbegleitung reduziert. Unverfügbare oder noch nicht etablierte Materialinformationen bleiben als solche erkennbar. Herkunfts-IDs stehen neben dem tatsächlich aufgenommenen Motivinhalt; die ID ersetzt dessen Intervall-/Rhythmusidentität nicht.

## Konkrete Produktionsbeispiele

[TRACE_SUMMARY.json](auftrag04/TRACE_SUMMARY.json) enthält 24 vollständige, MIDI-genau verglichene 128-Takt-Läufe mit repräsentativen Zustandsaufnahmen bis Takt 127 und tatsächlichen folgenden Note-ons. Nullbasierte Takte; D, 4/4, 100 BPM, 48 kHz, Block 1920, Variation 3, Abwechslung 50 %, CC EIN, Hauptmelodie und beide Motivfunktionen EIN, unbegrenzte Wiedergabe ohne Aufbau/Fahrt. Pfad 0 statisch bei XYZ 0,45/0,65/0,45; Pfade 1/2 sind exakt im Diagnoseprogramm definierte langsame/schnelle XYZ-Fahrten. Die Aufnahmen stehen jeweils nach dem ersten Block der angegebenen Taktgrenze; `observedAt` der API bezeichnet den letzten tatsächlichen musikalischen Dispatch.

### 1. Gleiches Original, unabhängige Weiterentwicklung

Barry, statischer Verlauf, Frame 2: Wendung **30037**, kanonische Motivquelle **15**, Originalidentität **7672530772099401567**. Tatsächlich gespeicherte Originaltonfolge MIDI **62–69–74–69–62**; Einsätze **0/960/1920/3840/5760**, Dauern **960/960/1920/1920/1920** Ticks. Das ist musikalisches Material, kein Seed.

Bei Frame 64 besitzen Melodie und Dialog inhaltlich dieselbe Originalidentität. Ihre Verwendungen sind trotzdem verschieden:

| Ziel | Einführungsursprung | aktueller Wiederkehrordinal | Variantenkennung | Reprisen (Kernzählung) |
|---|---:|---:|---|---:|
| HM | 0 Ticks | 6 | Original | 6 |
| GS | 61440 Ticks | 4 | Fragment | 5 |

Die Reprisenzahl stammt aus der bestehenden Kernlogik: alle geplanten Anschläge der jeweiligen Wiederkehrfigur wurden beobachtet; dies ist keine zusätzliche Prüfung sämtlicher historischen Note-offs. Dies zeigt inhaltliche Gemeinsamkeit ohne gemeinsamen Cursor. Die tatsächliche gemeinsame Referenz auf ein Katalogobjekt mit unterschiedlichen Zuständen ist zusätzlich isoliert getestet; Inhaltsgleichheit allein wird nicht als Beweis desselben internen Katalogindex ausgegeben. Ein Fragment ersetzt das gespeicherte Original nicht. Die jeweiligen Angaben zur Wiederkehr sind bestehende Zustände; ein aktiver Plan allein beweist noch nicht dessen vollständige Ausführung.

### 2. Andere Harmonik bei erhaltener Motividentität

Neutral verwendet im statischen Lauf bei Frame 2 Wendung **1025 „Wurmloch“**, später bei Frame 32 **1026 „Quarten-Ruf“**. Die relativen Vorlagendefinitionen unterscheiden sich tatsächlich: 1025 enthält übermäßige und Mollklänge mit Grundtönen 7/0/8/1, 1026 Quartklänge/Add9/Sus4 mit 0/10/0/5, jeweils vier zweitaktige Slots. Das ist eine Änderung harmonischen Grundmaterials, keine bloß neue ID oder Akkordlage.

Das Melodieoriginal **4625810486423515947** bleibt dabei erhalten, ebenso noch bei Frame 127. Sein Anfangsmaterial ist MIDI **73–77–69–73–81**, Einsätze **0/1920/2880/3360/3840**, Dauern **1920/960/480/480/3840** Ticks. Aktuelle Reprise, Anpassung und Grundharmonie sind getrennt beschreibbar. Dies macht einen Wechsel harmonischen Teilmaterials sichtbar, ohne fälschlich ein neues Motiv zu behaupten.

### 3. Geplante Quelle ist nicht gespielte Quelle

Dark Synth, statisch, Frame 0: KB-Quelle **2009** und AR-Quelle **1024** haben jeweils einen tatsächlichen Anschlag. GS-Quelle **1025** ist zugewiesen, aber hat **null Versuche, null Zulassungen, null Anschläge** und keinen Beitrag.

Bei Frame 2 ist GS 1025 durch **1024** ersetzt. Der abgelöste Plan wird ausdrücklich als **ohne Beitrag** ausgewiesen. AR 1024 hat inzwischen neun Anschläge, GS 1024 weiterhin keinen. Gleiche Quellen-ID und gewählte Rolle reichen also nicht zur Behauptung, beide Figuren hätten geklungen. Die Rollenkoordination wurde für diese Beobachtung nicht gelockert.

### 4. Zwei Komponenten bleiben zwei Komponenten

Herrmann, langsame Fahrt, Frame 0: **70057 / HE-H57**, Quellenbindung 57, unterer Durklang und obere Durkomponente im Tritonus, verschmolzene Ausführung. In D werden auf LF tatsächlich **74/78/81** und **80/84/87** ausgegeben. Der Snapshot bewahrt den unteren harmonischen Bezug, die obere Komponente mit relativem Grundton 6 und den Verschmelzungszustand. Die tatsächlichen Notenansprüche zeigen die gemeinsam ausgeführten Töne; das Modell entfernt keine Komponente und erklärt nicht alle sechs Töne zu einem gewöhnlichen Dreiklang.

`upperRoot`, `upperType`, `highPedal` und die Bindungsdaten bleiben quellbezogene Angaben vor Benutzertransposition/Registerversatz. Aktuelles Schichtstadium und endgültige Noten stehen separat. Ebenso bezeichnet `PedalPlan.begin` den Planbezug, nicht automatisch den ersten gehörten Anschlag.

## Echtzeit, Speicher und Konsistenz

- Ausschließlich begrenzte Wertstrukturen und vorhandener 64-Bit-`Tick` mit 960 PPQ; keine neuen Dateioperationen, Allokationen oder blockierenden Synchronisierungen.
- Keine dauerhaften Quellzeiger in der neuen Beschreibung. Interne vorhandene Pläne behalten ihre bisherigen Zeiger; der Snapshot gibt IDs und Werte aus.
- Der vollständige Snapshot umfasst auf diesem Linux-Build **22184 Bytes**. Er wird **nur auf expliziten Abruf** kopiert, nicht automatisch je Audioblock. Vorhandene Pläne werden für die Diagnose gelesen/kopiert, nicht als zweite dauerhafte Planungszustände geführt.
- Laufend hinzu kommen begrenzte Herkunftsmetadaten an bestehenden Claims und Belege je Ziel. Planbeobachtung erfolgt bei musikalischer Arbeit/Laufzustandsänderungen, nicht als wiederholte Katalogabfrage in jedem leeren Block.
- Neue Metadaten liegen je `Generator` vor; keine gemeinsam veränderliche globale Motiv-/Identitätshistorie.
- Die API ist ein **Engine-Thread-Vertrag**. Gleichzeitiges direktes Lesen aus GUI/Remote ist nicht freigegeben. Eine spätere Veröffentlichung konsistenter Werte benötigt eine gezielte Übergabe außerhalb dieser Implementierung.
- Profile, Szenenneustart, Stop, Seek und Loop behalten ihre vorhandene Musiklogik. Eine neue Ausführungsepoche verhindert nur, dass alte Beiträge fälschlich einer ungehörten neuen Verwendung zugerechnet werden.

## Technische Prüfung

| Prüfung | Stand |
|---|---|
| `MusicalState` | Bestanden: Inhalt statt Velocity/Transposition/Quellalias, unabhängige Stimmen bei gleichem Material, unerklungener/abgelöster Plan, geteilte/gehaltene Claims ohne Neuanschlag, acht Stile mit statischem/langsamem/schnellem XYZ, Snapshot ohne musikalische Nebenwirkung, Stop/Neustart/Seek/Loop-Epochen; C++-Allokationswächter |
| Strikter Vergleich `MusicalStateRegression` zu `4c63314` | Lokal 736/736 vollständige geordnete MIDI-Ströme identisch; einschließlich Controller, gerader/ungerader Achteltaktarten, Swing, Varianten/Abwechslung, eigener Harmonie, Loop und Blockgrößen 127/512/1024. Keine Ausnahme für Dark Synth. Auch in der vollständigen instrumentierten CI 736/736 identisch. |
| Produktionsverläufe | 24/24 × 128 Takte vor/nach unverändert, alle acht Stile und statische/langsame/schnelle XYZ-Verläufe; gesamte geordnete Note-/Controllerdaten und Stop-Freigaben |
| Lokale Prozessor-/Bass-/Zustandsprüfungen | 26/26 bestanden; darunter tatsächlicher Prozessor, Live-/Exportgleichheit und C-/C++-Heap-Prüfungen im bisherigen Produktionspfad |
| Linux-VST3 | Gebaut |
| Vollständiger CI-Lauf | [46628630951](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46628630951) auf genau `3c93d0a`: **vollständig erfolgreich**: Kern 76/76 ASan/UBSan, tatsächlicher Prozessor 24/24 Release und 24/24 ASan/UBSan |

Reproduktion: `python3 scripts/analyze_musical_state.py`; `compare_styles_v4.py --probe …/StyleRegressionProbe --compiler c++ --reference 4c63314 --strict --output …`. Die automatischen Standardtests bleiben zusätzlich erhalten; ihr historischer 3.0-Vergleich wird nicht mit der strikt unveränderten 04-Regression verwechselt. [736-Fall-Nachweis](auftrag04/REGRESSION.json), [Protokolle](auftrag04/validation).

Die heruntergeladenen JUnit-Ergebnisse aller vier Kerngruppen und beide Prozessorergebnisse wurden gegen das vollständige Inventar abgeglichen: 76 eindeutige Kernprüfungen, keine ausgelassene, doppelt gezählte oder übersprungene Kernprüfung. Die zwei optionalen Diagnose-/Wiederaufnahmejobs gehören nicht zur vollständigen Standardausführung. Nachweis: [QUALIFICATION.json](auftrag04/QUALIFICATION.json), [Inventarabgleich](auftrag04/validation/sanitizer-inventory-verification.json).

Beim Kern ist auch die Lecksuche aktiv. Beim JUCE-/GUI-Prozessor ist sie wegen prozessglobaler Display-/Font-Caches entsprechend dem vorhandenen Workflow abgeschaltet; ASan-Grenz-/Lebensdauerprüfungen, UBSan und die bestehenden C-/C++-Heap-Wächter bleiben aktiv. Das ist keine neue Lockerung dieses Auftrags.

Kein neuer Windows-Hörtestbuild erforderlich oder angefordert. Keine hörbare Produktänderung zu Auftrag 03 und keine neue musikalische Abnahmebehauptung. Dessen praktische Hörabnahme bleibt offen.

## Noch fehlend für die Folgefunktionen

1. **Verbindlicher wähl-/übernehmbarer Materialplan:** Die Beschreibung beobachtet heutige Entscheidungen. Noch keine allgemeine Schnittstelle, die diese als validierten Kandidaten übernimmt oder zurückruft. Stock-/Rollenspielweisen und dynamisch abgeleitete Ereignisse sind nicht überall ein vollständiges wiederherstellbares Rezept. Freie Linien ohne etabliertes Original besitzen bewusst keine erfundene dauerhafte Themen-ID.
2. **Begründeter musikalischer Abstand:** Inhaltliche Teilunterschiede sind verfügbar. Noch keine Regel, welche Kombination für eine hinreichend andere Gesamtinterpretation zählt, wie viel gemeinsam bleiben soll und wann der passende Raum ausgeschöpft ist. Reine Velocity-, Kanal-, Oktav- oder Zufallsänderung soll dafür nicht genügen.
3. **Historie und Merken:** Nur letzter Versuch/Beitrag/Anschlag und zuletzt abgelöster Plan, kein lückenloser Retrospektivpuffer. Ein Claim-Ende oder gespeicherte Notenlänge ist noch kein vollständiges Protokoll historischer tatsächlicher Gate-Enden. Auch `material.complete` stammt aus dem vorhandenen Motivkern und ist kein neuer Nachweis, dass eine komplette Variante unter allen späteren Unterbrechungen erklungen ist. Für das spätere Merken braucht es abgeschlossene Ausführungsfenster, gegebenenfalls Bestätigung nach der endgültigen MIDI-Zusammenführung, sowie ein portables, versioniertes Format.
4. **Harmony Lock:** Rohdefinition, flexible/geschützte Färbung und aktueller Kontext sind sichtbar. Das Festhalten aller aufgelösten Farben einer Folge samt späterem Entsperrvertrag ist noch keine Funktion.
5. **Präsenz/Custom/Remote:** Weder charaktertragende Priorisierung noch Kandidatenregeln, Custom-Feldsemantik oder nebenläufige Veröffentlichung wurden eingeführt. Instrumentierung und manuelle Benutzervorgaben sind weiterhin eigene Zuständigkeiten.

## Empfehlung für Auftrag 05 – ALTERNATIVE und ZURÜCK

Zunächst einen klaren Bedienvertrag festlegen: **ALTERNATIVE** verlangt eine musikalisch andere, zur aktuellen Zielstimmung passende Interpretation innerhalb des gewählten Stils. **ZURÜCK** nimmt die vorherige beschlossene Interpretation am aktuellen musikalischen Zeitpunkt wieder auf; kein heimlicher Rücksprung der DAW und keine Zusage, eine frühere Automationsgeschichte exakt abzuspielen.

Als zusammenhängender nächster Schritt: Die vorhandenen Auswahlen als kleinen übernehmbaren Kandidatenplan bereitstellen, gegen aktuelle Harmonie-, Rollen-, Instrumenten- und Handvorgaben prüfen und mit den hier sichtbaren Materialmerkmalen vergleichen. Ein anderer Variationsindex allein ist kein Erfolg. Bei engem Harmoniepool können passende Begleit-/Figurenunterschiede eine Alternative begründen; bei fehlender tragfähiger Alternative bleibt die Idee erhalten. Kürzlich angebotene Grundmaterialien und die letzte beschlossene Interpretation begrenzt merken; diese Historie ist von laufenden Motivreprisen und MIDI-Notenbesitz zu trennen.

Die Übernahme muss die bestehende Stimmführung, Pedale, Motivbezüge und Rollenkoordination erhalten und passende Übergabepunkte benutzen. Auftrag 03 wird dabei nicht vorab auf weitere Rollen ausgeweitet. Keine gleichzeitige Umsetzung von Harmony Lock, Präsenz, Favoriten, Custom oder Remote. VARIATION/ABWECHSLUNG erst mit einer tatsächlich funktionsfähigen, vokabularerhaltenden Alternative-Bedienung verändern.
