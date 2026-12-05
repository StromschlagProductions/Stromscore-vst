# Musical Morphing: kompatible Nachbarspielarten musikalisch verbinden

5. Dezember 2026. **Konzept und kontrollierte Hörstudien**, keine Produktintegration. V9 und der akzeptierte Cachefix 126155d bleiben Grundlage; V11 bleibt nicht übernommen. Produktquellstand dieser Untersuchung: be37df5, Source-Baum `5061952000ed9e62a3d960128b17f68b26ee503b`.

## Ergebnis

Ein musikalischer Crossfade ist als **Annäherung ausgewählter, kompatibler Eigenschaften innerhalb einer gemeinsamen Aufführung** sinnvoll. Ganze Wendungen, MIDI-Ströme oder Akkordtypnummern zu mischen wäre dagegen musikalisch unbestimmt. Das vorhandene Material enthält geeignete Beziehungen; seine Auswahlgewichte allein enthalten aber noch keinen vollständigen kompositorischen Übergangsplan.

Drei begrenzte Barry-Nachbarschaften sind tatsächlich gerendert. Die erste zeigt eine chromatische Farbtonlinie zwischen Nachbarn. Die zweite übernimmt eine rhythmische Eigenschaft des Nachbarn bereits vor dessen vollständigem harmonischen Verlauf. Die dritte zeigt eine funktional begründete Annäherung, bei der ein zusätzlicher Morphingpfad **keinen** Vorteil gegenüber einem ordentlich ausgeführten Zielwechsel hat. Es wird keine künstliche Zusatzvariation verlangt.

Die Hörstudien beginnen an vorhandenen Ankern. **Sie beweisen noch keine Behebung des gesamten unteren Feldes ab 0/0.** Auch die Übertragung auf das gesamte Vokabular und auf aktive melodische Vordergrundstimmen ist nicht implementiert.

[Zehn MIDI-Dateien / fünf Hörpaare](musical-morphing/results/MUSICAL_MORPHING_MIDI.zip), [Höranleitung](musical-morphing/LISTENING.txt), [Messdaten](musical-morphing/results/RESULTS.json), [vollständige Rohströme](musical-morphing/results/RAW.zip), [Reproduktion](musical-morphing/README.md).

## 1. Drei musikalische Nachbarschaften aus tatsächlichem Material

Alle Positionen beziehen sich auf die **aktuellen V9-Profilanker**, nicht auf unverändert archivierte Forschungskoordinaten. Alle Vorlagen umfassen acht Takte. Beispiele sind nach D transponiert.

| Studie | Material und tatsächliche Beziehung | Geeignete Annäherung |
|---|---|---|
| P1 | H01 / 30001, Moll-Major7, XYZ 8/3/20 %; H02 / 30002, Moll6, 24/10/18 %. Beide ein tonikales Feld über acht Takte, gleicher Bass. | D–F–A liegen lassen; Farbton C♯ über C nach H/B führen. Die Moll7-Farbe kommt aus **H26 / 30026, Slot 0**. |
| P2 | H02, statisches Moll6; H07 / 30007, XYZ 35/45/30 %, Moll → ♭VImaj7, vier+vier Takte. Statisches und bewegtes Begleitrezept unterscheiden sich. | Vom ruhigen Feld über metrische Bassakzente zur vorhandenen Halbe-Figur; später den vollständigen Zielverlauf und seine AR-Eigenschaft übernehmen. |
| P3 | H10 / 30010, XYZ 10/25/20 %, i–iv–i, vier+zwei+zwei Takte; H26, 24/28/12 %, i7–iv7, vier+vier Takte. | Gemeinsame Tonika-/Subdominantabschnitte zuordnen; Septimfarbe übernehmen; in den letzten zwei Takten bewusst Rückkehr zu i oder Fortsetzung von iv7 wählen. |

P1 kopiert **nicht** die komplette H26 in die Lücke: Ihre Subdominantfolge gehört nicht automatisch zur Farblinie. Die Erlaubnis, nur die Tonikafarbe als Zwischenklang zu benutzen, ist eine ausdrückliche **neue Übergangsabsicht für die Studie**, keine behauptete kanonische Transkription. Ebenso ist die rhythmische Brücke in P2 redaktionell deklariert. [CONTRACTS.json](musical-morphing/CONTRACTS.json) trennt vorhandene Fakten und vorgeschlagene Interpretationen.

### Warum P1 musikalisch kompatibel ist

H01 und H02 besitzen D, F und A gemeinsam; nur die charakteristische Farbstimme unterscheidet sich. H26 enthält bereits Dm7. Daraus entsteht eine kleine chromatische Bewegung:

`D–F–A–C♯  →  D–F–A–C  →  D–F–A–H`

Das ist **kein Zusammenlegen** beider Akkorde zu einer unautorisierten Tonmenge. In jedem Zustand gilt genau eine Akkorddefinition. Bei einer schnellen Bewegung wird direkt der Zielakkord gespielt; der Zwischenakkord ist keine zeitlich verpflichtende Durchgangsstation.

Nicht jede Nachbarschaft besitzt eine solche Beziehung. Fehlende Terzen, Alterationen, Slash-Bässe, Polychordkomponenten und unterschiedliche tonale Zentren dürfen nicht durch Zahlenmittelwerte ersetzt werden. Wo keine passende Zwischenabsicht vorliegt, ist ein guter direkter Zielwechsel besser als ein erfundener Zwischenakkord.

## 2. Überschaubares Konzept: eine Absicht, eine Harmonie, mehrere Ausgestaltungen

1. **Nachbarschaft am gewählten Wechseltermin auswerten.** Die vorhandene XYZ-Passung und die Profilpräferenzen liefern geeignete Nachbarn. Die aktive Benutzerabsicht wird getrennt von autonomer Entwicklung behandelt; der frühere pauschale Bestandsschutz darf diese Ausgestaltungsentscheidung nicht wieder wirkungslos machen. Keine weitere Wartezeit und kein neuer Zufallswurf für jede Bewegung.
2. **Nur musikalisch vergleichbare Eigenschaften annähern.** Eine geführte Farbstimme kann ein Tonziel besitzen; eine Bassfigur eine metrische Familie; eine harmonische Folge eine funktionale Abschnittszuordnung. Eine fehlende Eigenschaft ist kein numerischer Nullwert. Andere Eigenschaften bleiben unverändert, wenn die Nachbarn dort nichts Unterschiedliches vorgeben.
3. **Eine gemeinsame harmonische Zielansicht bilden.** Fläche, Bass, Arpeggio und melodische Planer müssen dieselben aktuellen Akkordfakten verwenden. Keine nur auf der Fläche gültige Farbe und kein veralteter Bass-/Folgeakkordkontext. Die vorhandenen Voicing-, Figuren- und Tonabsichtsverfahren realisieren dieses gemeinsame Ziel.
4. **Tatsächliche Stimmen gemeinsam übergeben.** Gültige Gemeinsamtöne behalten ihren physischen Notenbesitz. Obsolete Töne werden beendet; neue zulässige Töne beginnen am Termin. Fortgeführte Notenenden müssen zur neuen Struktur passen. Ein weiterhin gültiger Basston braucht keinen Oktavsprung nur wegen einer neuen rechnerischen Lage.
5. **Neue Figuren brauchen einen spielbaren Eintritt.** Eine neu gewählte Quelle darf nicht nur eine vergangene Phase reservieren. Sie kann eine ausdrücklich geeignete Eintrittsartikulation am Termin übernehmen und danach in die metrische Figur einsteigen. Eine unverändert laufende Figur wird dabei nicht neu gestartet. Bestehende `SequenceUse`-/`transitionOrigin`-/Eintritts- und Ownership-Konzepte sind Ansatzpunkte, kein zweiter Sequencer.

Eine neue harmonische Absicht darf weiterhin direkt neues Material wirksam machen. Gemeinsame Phase wird nur dort übernommen, wo die musikalische Zuordnung ausdrücklich sinnvoll ist. **Keine pauschale Übernahme einer Slotnummer oder absoluten DAW-Phrasenposition.**

### Was die Gewichte beitragen

Für die beiden untersuchten Anker lässt sich aus dem Verhältnis ihrer vorhandenen affin gewichteten Passungen eine Richtung ableiten. Die Studie verwendet den **Logarithmus des Gewichtsverhältnisses**, zwischen den beiden Endpunkten normiert. Beim bestehenden gaußförmigen XYZ-Modell entspricht das entlang der Verbindung einer stetigen geometrischen Annäherung. Auswahlpräferenzen werden bei dieser Endpunktnormierung nicht versehentlich als zeitliche Verzögerung interpretiert.

Diese Koordinate sagt aber noch nicht, **was** gespielt werden soll. In P1 wird sie auf eine ausdrücklich erlaubte Farbstimme übertragen. Die Halbtöne sind diskret; der nächstliegende erlaubte Ton ergibt sich aus der Linie C♯→H. In P2 beschreibt eine deklarierte geordnete Familie gehalten/Taktakzent/Halbe die Annäherung. Das ist eine kompositorische Festlegung, keine universelle Naturkonstante und keine neue Barry-Beibehaltungsschwelle.

Die Normierung zwischen zwei reinen Endpunkten ist hier ein **Versuchsaufbau**. Außerhalb dieser Verbindung darf daraus im Produkt keine neue tote Klemmzone entstehen. Für das ganze Feld sind lokale, auch an den Rändern wirksame Nachbarschaften nötig. Eine Familie aus H01/H02/H26 kann beispielsweise beide Achsen über gemeinsame Molltonikafakten abdecken; ein einzelner eindimensionaler Korridor kann das nicht. Die konkrete Randgestaltung ab 0/0 bleibt offen.

## 3. Langsame, schnelle und umgekehrte Bewegung

**Langsam:** Kompatible Eigenschaften entwickeln sich mit der Position. Nicht sämtliche Stimmen müssen gleichzeitig wechseln. Ein metrischer Bass kann Bewegung übernehmen, während der gehaltene Klang noch nahe der Ausgangsfarbe bleibt. Die harmonische Identität und der Hostpuls bleiben gemeinsam.

**Schnell oder deutlicher Sprung:** Am nächsten erlaubten Termin zählt das neue Ziel. Kein verpflichtender Zwischenklang, kein zeitlicher Rampenparameter und keine Warteschlange abgefahrener Zwischenpositionen. Bei unvereinbaren Nachbarn soll der vorhandene zielgerichtete Material-/Harmonieübergang verwendet werden; kein erzwungener Crossfade durch fremde Akkorde. Solche beliebigen inkompatiblen Sprünge sind mit dieser kleinen Palette noch nicht technisch abgenommen.

**Richtungsumkehr:** Das Ziel wird aus der aktuellen Absicht und den tatsächlich klingenden Stimmen neu bestimmt. Kein nachlaufender Vorwärtsplan. Mehrere Bewegungen innerhalb eines Wechselintervalls ergeben am Termin die letzte gültige Absicht. Das ist das gewählte Raster, keine zusätzliche Latenz.

**Autonom:** Vorhandene Akkordfolgen und vollständige Figuren laufen bei unveränderter Position weiter. Ein periodischer Akkordwechsel beweist keine Eingriffsreaktion. Dafür gibt es zu jeder Bewegungsstudie einen identischen Nichtstun-Lauf mit gleicher Uhr und gleichem Anfangsmaterial.

## 4. Tatsächliche Hörbeispiele und Ereignisse

Die Dateien stammen aus einem einzelnen tatsächlichen `Generator::process()` mit einer kontrollierten gemeinsamen Harmonieprojektion in einer **Offline-Headerkopie**. Die Auswahl ist für die Untersuchung ausdrücklich auf die genannten Quellen beschränkt; sie beweist keine bereits fertige automatische Nachbarschaftswahl. Die Bibliothek und die produktiven Auswahlfunktionen bleiben unverändert.

D und M besitzen dieselbe vorhandene Stimmführung aus dem tatsächlich gespielten Kontext. **D** übernimmt kompatible Endpunkte diskret. **M** verwendet zusätzlich die deklarierten Zwischenabsichten. Der Kontrollvergleich wird nicht durch künstlich schlechte Stimmführung benachteiligt.

Alle Beispiele: D, 4/4, 100 BPM, Swing 0, DICHTE 100 %, CC1/CC11 60–127, Auto/Follow, kein Aufbau, keine Fahrt, keine begrenzte Szene. Hauptmelodie aus, Gegenstimme gemutet, damit die Begleitbeziehungen hörbar bleiben. Die vorhandenen Aktivierungsschwellen bleiben bestehen; Trägheit ist für die Untersuchung ausgeschaltet. Die Feldwerte werden bereits am vorhandenen Wechselraster übergeben. **Eine globale Abschaltung der autonomen Trägheit ist keine vorgeschlagene Produktänderung.**

### P1: Zwischenfarbe und gemeinsame Stimmführung

Nach zwei Takten beginnt die langsame Fahrt von A nach B; B wird an Viertelnote 64 erreicht. Bei M erklingen:

| Zeitpunkt | Tatsächliche Fläche | Bass | Herkunft der Veränderung |
|---|---|---|---|
| Beginn | MIDI 50/57/65/73 = D–A–F–C♯ | D50 | Ausgang H01 |
| Viertelnote 23 | 50/57/65/72 | D50 | Feldposition: C♯ wird C, genehmigte H26-Farbe |
| Viertelnote 51 | 50/57/65/71 | D50 | Feldposition: C wird H, Ziel H02 |

D, A und F haben im vollständigen 32-Takt-Lauf jeweils **nur einen Note-on**; sie werden über diese Änderungen tatsächlich gehalten. Der Zwischenklang folgt keinem autonomen Akkordzeitplan: R0 ohne Eingriff bleibt bei H01. Die erste Veränderung liegt ungefähr 4,3 Prozentpunkte in X und 1,9 in Y vom Ausgangsanker entfernt.

Beim schnellen Sprung zwischen den Schlägen an 8,375 wird an **9** direkt C♯→H umgesetzt. Die Rückkehr an 20,375 wirkt an **21** direkt H→C♯. Kein C wird als Pflichtstation eingeschoben. Die vollständige schnelle D-/M-Ausgabe ist dabei identisch – das gewünschte Ziel erreicht beide Wege gleich unmittelbar.

### P2: Eigenschaften des Nachbarn vor dessen Gesamtübernahme

In der langsamen M-Fahrt beginnt an **22** die metrische Taktartikulation des Basses, während der Moll6-Klang noch besteht. Ein gleichmäßiger Ganz-Takt-Bass ist als Rhythmusvokabel bereits vorhanden, etwa in der Bassspur von R05. **Nicht** übernommen werden dessen Motorfigur, vollständige Studie oder fremde Stilzuordnung; die isolierte Backbone-Verwendung ist als Brücke deklariert.

An **36** wird die H07-Struktur wirksam und die Sexte aus der tonikalen Fläche entfernt. Dass hier zunächst ein Ton endet, ist eine hörbare Farbänderung; die erste neue Flächennote allein wäre eine ungeeignete Messgröße. AR wird mit der bestehenden Einsatzschwelle an **40** tatsächlich hörbar. An **50** übernimmt der Bass die Halbe-Figur. Der Zielverlauf enthält seine vollständige i–♭VImaj7-Struktur; in D wechselt der Bass entsprechend zwischen D und B♭.

Der schnelle Sprung an 8,375 übernimmt an **9** direkt die Zielharmonie/-spielweise. Eine geeignete Eintrittsartikulation beginnt jetzt; danach folgt die vorhandene metrische Phase. Bei der Umkehr werden zukünftige Pulse nicht nachgespielt. Bass und Fläche erhalten keine mehrschlägige Übernahmepause. Eigene kurze Pausen der Halbe-Artikulation sind notiert, nicht als Aussetzer versteckt.

Der rhythmische Mittelzustand und seine Verknüpfung sind ein **Vorschlag**, keine aus den Ankerkoordinaten beweisbare Barry-Absicht. Mehr Bassanschläge sind kein musikalisches Abnahmeziel.

### P3: Nicht überall zusätzliche Stufen erfinden

H10 und H26 teilen die erste vieraktige Tonikaphase; danach folgt die Subdominante. In den letzten zwei Takten unterscheidet sich ihre Funktion: H10 kehrt zu i zurück, H26 setzt iv7 fort. Die Studie verwendet diese musikalische Zuordnung, nicht dieselbe numerische Slotposition.

In der langsamen Fahrt wird an **37** die Septimfarbe hörbar übernommen. Die spätere Differenz im Bass an **56** folgt der gewählten Formabsicht: Fortsetzung der Subdominante statt der Rückkehr zur Tonika. Der ohne Eingriff ebenfalls stattfindende Wechsel bei 48 wird nicht als neue Feldreaktion ausgegeben.

D und M sind bei P3 in allen untersuchten Routen **vollständig MIDI-identisch**. Beide haben gültige Stimmführung und dieselben sinnvollen Zielentscheidungen; für dieses Paar ist kein zusätzlicher Zwischenklang erforderlich. Das spricht gegen eine verpflichtende allgemeine Morphing-Animation aller Parameter.

## 5. Welche zusätzlichen kompositorischen Informationen nötig sind

Vorhanden sind stabile IDs, Akkordtypen/-tonklassen, Grund-/Slash-Bässe, Dauern, Tonalität, XYZ, Begleitrezepte, konkrete Figuren sowie teilweise gebundene Stimmen und Tonabsichten. Für einen belastbaren musikalischen Zwischenpfad fehlen vor allem:

| Information | Beispiel / Zweck |
|---|---|
| Funktionale Zugehörigkeit und Abschnittsentsprechung | P3: Tonika/Subdominante und die unterschiedliche Schlussfunktion; keine Slotindex-Interpolation |
| Geführte Eigenschaft mit erlaubten Zwischenwerten | P1: Farbstimme 11→9, Zwischenwert 10 ausdrücklich aus H26/Slot0 zugelassen |
| Erlaubnis zum unabhängigen Übernehmen eines Bestandteils | Ein Farbakord oder eine rhythmische Bassspur darf nicht automatisch seine ganze ursprüngliche Dramaturgie mitbringen |
| Bassbeziehung und gültiger Eintritt | Gewöhnlicher Akkord-/Slash-Bass, unabhängig genehmigtes Pedal oder autorisierter Dissonanzbass; Eintritt und laufende Phase unterscheiden |
| Ziel für Lage/Besetzung | Gewünschte Lage oder erlaubte Besetzungsfamilie; aus einem XYZ-Punkt lässt sich nicht zuverlässig „offen“ oder „reduziert“ ableiten |
| Rollen-/Figurenfunktion | Tragender Puls, optionaler Akzent, vollständige Motivzelle, Vordergrund oder Begleitung; keine zufällige Löschung charakteristischer Einsätze |

Diese Angaben sollten **kleine optionale musikalische Intentionen** ergänzen, nicht Künstler-Sondercode werden. Vieles kann aus gemeinsamen Familien abgeleitet werden, etwa gleicher tonaler Mittelpunkt und gemeinsamer Moll-Dreiklang. Einzelne mehrdeutige Brücken benötigen eine Quellenreferenz und bewusste Freigabe. Ein vollständiger paarweiser Übergangsgraph aller Katalogeinträge wäre unnötig; die drei Versuchskarten sind keine Aufforderung zu einer solchen Plattform.

Explizite Benutzerentscheidungen behalten Vorrang: Hold schützt die gemeinte Harmonie, manuelle Spielweisen deren Ausgabe, Mute/Solo und Instrumentengrenzen die tatsächlichen Rollen. Ein unabhängiges Pedal darf nicht als gewöhnlicher Bass abgeschnitten werden. DICHTE bleibt ein eigener Parameter; aus einer Nachbarschaftsannäherung wird keine neue globale Gleichung „mehr Intensität = mehr Stimmen“.

## 6. Vorhandene Mechanismen weiterverwenden

- **HarmonyRuntime / ChordIntent / harmonische Zeitleiste:** gemeinsame Fakten und Phasen; keine zweite Harmonieengine.
- **VoiceLeading / ChordDisposition / harmonischer Eintritt:** tatsächliche Vorgeschichte, Gemeinsamtöne, Register, Besetzung. Keine lineare Interpolation von MIDI-Tonhöhen außerhalb erlaubter Akkorde.
- **RhythmPlan / SequenceUse / MusicalTransition:** vollständige metrische Zellen, Eintritt und Fortsetzung. Eine neue Figur benötigt eventuell einen eigenen Eintritt; eine weiterlaufende Figur nicht.
- **MIDI-Ownership / vorhandene Freigabe:** genau ein Besitzervertrag je tatsächlich gespielter Rolle. Auch Endzeiten übernommener Töne müssen mit der neuen Harmonie übereinstimmen, sonst entstehen trotz ausgeglichener Notenbilanz Überlappungen oder Lücken.
- **Motivkern und Tonabsichten:** spätere melodische Ausgestaltung aus demselben neuen Kontext. Das gespeicherte Original bleibt erhalten; ein neuer Kontext rechtfertigt keine beliebigen Fremdtöne.

Die Studie benötigte gerade beim Bass eine gemeinsame Eintritts-/Endzeitbehandlung, statt nur ein Muster umzuschalten. Sonst kann ein alter Ton zu lange weiterlaufen oder vor dem nächsten neuen Einsatz enden. Das ist eine fachliche Pflicht der Übergabe, kein zusätzlicher Schutz-/Wartemechanismus. Eine unverändert gültige Basstonklasse bleibt nach Möglichkeit in ihrer tatsächlich gespielten Lage.

## 7. Grenzen und nächster sinnvoller Entscheidungsstand

**Sinnvoller Kern des Konzepts:** Eigenschaftsbezogene Annäherung mit kleiner ausdrücklicher musikalischer Bedeutung, einem gemeinsamen Harmonieplan und einer vollständigen Übernahme am gewählten Termin. Langsame Bewegung darf Eigenschaften vorher entfalten; ein Sprung braucht keine zeitliche Morph-Rampe. Nicht jede Nachbarschaft benötigt einen Zwischenklang.

Die Hintergrundstudien belegen dies unter kontrollierten Bedingungen. Nicht fertig sind die automatische Korridorwahl im gesamten Feld, dessen Ränder ab 0/0, frei gemischte inkompatible Nachbarschaften, komplexe Slash-/Pedal-/Polychordbeziehungen und Vordergrundkoordination. Beispielsweise verlangt ein noch gehaltenes melodisches C♯ beim Ziel Dm7 eine bewusst geplante Auflösung oder Neuartikulation. Es einfach weiterlaufen zu lassen oder den Benutzer unbestimmt warten zu lassen wäre keine Lösung. Diese Bedeutung darf nicht durch einen neuen pauschalen Erhaltungs-Veto ersetzt werden.

Auch wiederaufgenommene Aufführungshistorie, Seek/Loop, manuelle Eingriffe und alle konkreten Instrumenten-Minimaldauern sind für eine spätere Produktanbindung zu prüfen. Die jetzigen kurzen Eintrittsartikulationen sind nicht für jedes ausschließlich lang spielbare Instrument geeignet; dann braucht die Zielausgestaltung einen tatsächlich spielbaren Anfang. Eine zusätzliche Melodie- oder allgemeine Orchestrierungsengine wird nicht vorgeschlagen.

Vor einer Produktentscheidung zunächst die fünf Hörpaare bewerten: Verbessert die Farblinie die Spielbarkeit? Ist die rhythmische Annäherung stilistisch angemessen oder schon zu aktiv? Ist die beschriebene Formveränderung beim Umkehren nachvollziehbar? Keine Optimierung auf eine maximale Änderungszahl.

## Prüfungen und Sicherung

36 kontrollierte Fallauswertungen inklusive Nichtstun, langsamer Fahrt, Hin-/Rückfahrt, schnellen Sprüngen und mehrfacher Umkehr. Zusätzlich 46 zusammengefasste Kontrollen: 72 Transpositionsläufe, 18 Blockpartitionvergleiche, zwölf Rasterfälle sowie Gleichheits-/Gegenproben. Geprüft sind gültige aktuelle LF-/AR-Akkordtöne, ein monophoner Bass mit richtiger Basstonklasse, keine hängenden Noten und tatsächliche klingende Zeit. In diesen Läufen: **keine Flächenlücke**, Basspausen maximal die vorgesehenen **0,25 Viertelnoten** der Halbe-Artikulation. Keine unbeabsichtigte mehrschlägige Übernahmestille.

Eingriff bei 8,375: erste Übernahme Schlag=9, Takt=12, zwei/vier Takte=16. 512/3600 Samples: gleiche Ereigniswerte, maximal ein Sample Zeitrundungsabweichung. Keine Ereignisänderung vor dem zulässigen Termin. Die zehn MIDI-Dateien wurden vollständig gegen die generierten Ereignisse rückgelesen, einschließlich vorhandener CC-Ausgabe.

Dies sind **keine** neue Windows-/Pluginval-/Sanitizer-Abnahme und kein tatsächlicher Plugin-Live-/Export-Vergleich. Der Versuchsrenderer benutzt eine explizite Palette und eine neue Offline-Projektion, die noch keine produktive Zustands-/Transportintegration besitzt. Die Vorlagen bleiben konstruierte musikalische Studien, keine Filmthemen-Transkriptionen. Akustische Qualität und externe Instrumentenreaktion bleiben bis zum Hörtest vorläufig.

**Produktdateien Source/data/Tests/CMake/Workflows unverändert. Kein Push, kein Pluginbuild, kein Release.**
