# STROMSCORE – ORCHESTRAL COLOURS
## Grundlegende Erweiterung der orchestralen Klangpalette und Untersuchung einer bibliotheksunabhängigen Artikulationssteuerung

### 1. Entwicklungsgrundlage

Aktueller Entwicklungsstand:

- Runtime `600748d`
- Abschlusscommit `4478f35`
- Branch `develop/musical-quality-revision`
- STROMSCORE 4.0 DEV
- Elf eigenständige Stilprofile
- Musical Morphing einschließlich CUSTOM/M6.2

Die gemeinsame musikalische Qualitätsrevision von Howard Shore, X-MAS und Cinematic Americana hat nach praktischer Anwenderbeurteilung eine deutliche musikalische Verbesserung gebracht.

Beim Spielen wurde jedoch zunehmend eine grundsätzliche Einschränkung der bisherigen instrumentalen Klangpalette erkennbar.

Während die vorhandenen musikalischen Rollen für viele bisherige Stilprofile gut geeignet sind, fehlen für eine überzeugendere orchestrale Ausgestaltung insbesondere:

- Eigenständige Klavierbegleitung.
- Mehrstimmige Hornharmonik.
- Trompetenakkorde und Fanfaren.
- Tiefes Blech.
- Unterschiedliche Blechbläserartikulationen.
- Streichertremolo.
- Harfenglissandi.
- Gegebenenfalls weitere ausgewählte orchestrale Farben.

Diese Einschränkung betrifft keineswegs ausschließlich die drei neuen Stilprofile.

Auch John Williams, Jerry Goldsmith, John Barry, Bernard Herrmann und Ennio Morricone können von einer erweiterten orchestralen Palette erheblich profitieren.

### 2. Kreative Zielsetzung

STROMSCORE soll weiterhin ein intuitiv spielbares musikalisches Instrument bleiben.

Der Anwender malt Musik hauptsächlich mit dem XY-Feld und dem UNRUHE-Regler.

Zukünftig soll STROMSCORE nicht nur harmonische, rhythmische und motivische Entwicklungen erzeugen, sondern in begrenztem und musikalisch sinnvollem Umfang auch eine eigenständige orchestrale Aufgabenverteilung ermöglichen.

Gesucht wird keine vollständige automatische Orchestrierungssoftware und kein komplexer Orchester-Sequenzer.

Gesucht wird vielmehr eine größere Palette sinnvoll koordinierter musikalischer Klangfarben.

Die bereits erreichte musikalische Geschlossenheit und organische Bespielbarkeit haben absoluten Vorrang.

### 3. Konkrete praktische Referenz: Abbey Road One

Der Anwender verwendet als hauptsächliche Orchesterbibliothek:

**Spitfire Audio – Abbey Road One: Orchestral Foundations einschließlich sämtlicher Film Scoring Selections.**

Diese Bibliothek bildet die primäre praktische Referenz für die Untersuchung.

Vorhanden sind insbesondere:

#### Orchestral Foundations

- High Strings
- Low Strings
- Horns
- Trumpets
- Low Brass
- High Woods
- Low Woods
- Orchestrale Perkussion
- Full Orchestra

#### Film Scoring Selections

- Thematic Horns
- Thematic Trumpets
- Grand Brass
- Soaring High Strings
- Legendary Low Strings
- Wondrous Flutes
- Sparkling Woodwinds
- Vibrant Reeds
- Mysterious Reeds

Sämtliche vorhandenen Erweiterungen in die Untersuchung einbeziehen.

Die akustisch aufeinander abgestimmten Ensembles und vororchestrierten Instrumentengruppen sind für die intuitive STROMSCORE-Arbeitsweise ausdrücklich erwünscht.

Der Anwender möchte vorhandene Instrumentenbibliotheken möglichst optimal nutzen und nicht für jede neue musikalische Funktion zusätzliche Bibliotheken erwerben.

### 4. Ergänzende Referenz: BBC Symphony Orchestra Professional

Zusätzlich besitzt der Anwender:

**Spitfire Audio – BBC Symphony Orchestra Professional.**

Diese Bibliothek kann insbesondere für folgende Zwecke berücksichtigt werden:

- Einzelinstrumente.
- Differenzierte Solostimmen.
- Harfe.
- Einzelne Blechbläsergruppen.
- Spezielle Artikulationen.
- Instrumentale Funktionen, die Abbey Road One nicht ausreichend abdeckt.

Abbey Road One bleibt jedoch die bevorzugte orchestrale Hauptpalette.

BBC Symphony Orchestra Professional soll diese bei Bedarf ergänzen, nicht grundsätzlich ersetzen.

Weitere Klavierbibliotheken bleiben frei wählbar.

### 5. Vorhandene musikalische Rollen

Die derzeitigen musikalischen MIDI-Ausgänge sind:

1. Lange Fläche
2. Kurze Fläche
3. Langer Bass
4. Kurzer Bass
5. Arpeggio
6. Tupfer
7. Stich
8. Gegenstimme
9. Hauptmelodie
10. Drums

Der Anwender nutzt insbesondere lange und kurze Streicherflächen, Celli beziehungsweise tiefe Streicher für Bassfunktionen, Flöten und Glockenspiel für bewegte Figuren sowie Hörner und Streicher für melodische Rollen.

Die aktuelle Standardbelegung soll als bewährte Ausgangsbasis erhalten bleiben.

Insbesondere DRUMS auf Kanal 10 beibehalten.

Die derzeit verwendete Registerbegrenzung der High Strings von C2 bis C6 orientiert sich am tatsächlich verfügbaren Anwender-Patch. Oktavbezeichnungen zwischen DAW, Bibliothek und MIDI-Notation eindeutig abgleichen.

### 6. Musikalische Materialanalyse sämtlicher Profile

Untersuche sämtliche bereits vorhandenen musikwissenschaftlichen Forschungsmaterialien und musikalischen Datenkataloge aller elf Stilprofile.

Besonders ausführlich:

- Howard Shore.
- X-MAS.
- Cinematic Americana.
- John Williams.
- Jerry Goldsmith.
- John Barry.
- Bernard Herrmann.
- Ennio Morricone.

Ermittle, welche Informationen bereits vorhanden sind für:

- Klavierakkorde.
- Gebrochene Klavierakkorde.
- Klavierbegleitfiguren.
- Melodische Klavierfragmente.
- Eigenständige Bass- und Oberstimmen innerhalb eines Klavierparts.
- Hornlinien.
- Mehrstimmige Hornsätze.
- Blechchoräle.
- Trompetenfanfaren.
- Rhythmische Blechakkorde.
- Posaunen- und Tubagesten.
- Tiefe harmonische Blechbläserfundamente.
- Streichertremolo.
- Harfenglissandi.
- Chorartige Harmonik.
- Orchestrale Übergänge und Kulminationen.

Unterscheide konsequent zwischen:

A. Vollständig vorhandenen musikalischen Daten.

B. Vorhandenen musikalischen Daten, die derzeit auf andere Rollen projiziert werden.

C. Bloßen Instrumentierungsempfehlungen.

D. Noch fehlendem kompositorischen Material.

Beispielsweise enthält das Americana-Paket bereits konkrete Klaviermodelle wie R08, R09, R10, R11 und R22 sowie den Blechruf R34.

Untersuche, inwiefern diese bereits unmittelbar für eigenständige instrumentale Funktionen geeignet wären.

### 7. PIANO

Untersuche eine eigenständige musikalische Klavierfunktion.

Diese soll ausdrücklich mehr leisten als ein dupliziertes Arpeggio.

Mögliche Aufgaben:

- Einzelne harmonische Akkorde.
- Warme, jazzgefärbte Klavierharmonik.
- Sparse Klavierbegleitung.
- Gebrochene Akkorde.
- Rhythmisch versetzte Akkordanschläge.
- Melodische Fragmente.
- Kleine Antworten auf die Hauptmelodie.
- Unabhängige Oberstimmen.
- Koordinierte linke und rechte Hand.
- Lyrische Bassbewegungen.
- Dramatische Klavierakkorde.
- Geheimnisvolle Einzelnoten.
- Dissonante Klaviergesten bei entsprechender UNRUHE.

Insbesondere bei Cinematic Americana und X-MAS kann das Klavier bereits bei sehr niedriger Intensität eine tragende musikalische Funktion übernehmen.

Es muss nicht lediglich als zusätzliche Schicht bei hoher Intensität hinzukommen.

Untersuche, wie das Klavier zeitweise bisherige Begleitfunktionen übernehmen kann, während andere Rollen musikalisch sinnvoll zurücktreten.

Keine unabhängige zweite Kompositionsengine für das Klavier.

Keine dauerhaft konkurrierende Hauptmelodie.

Die gesamte Klavierfunktion sollte möglichst über einen gemeinsamen polyphonen MIDI-Ausgang realisierbar sein.

### 8. Blechbläserarchitektur

Untersuche die orchestrale Erweiterung durch differenzierte Blechbläserfunktionen.

Insbesondere drei Instrumentengruppen:

#### HORNS

- Warme harmonische Mittelstimmen.
- Mehrstimmige Hornakkorde.
- Getragene Choräle.
- Majestätische Entwicklungen.
- Heroische Linien.
- Rhythmische Einwürfe.
- Kurze Akzente.
- Harmonische Übergänge.

#### TRUMPETS

- Strahlende melodische Gesten.
- Fanfarenfragmente.
- Kurze rhythmische Akkorde.
- Heroische Akzente.
- Harmonische Ergänzungen.
- Dramatische und festliche Einwürfe.
- Gegebenenfalls getragene harmonische Oberstimmen.

#### LOW BRASS

- Tiefe harmonische Fundamente.
- Posaunen- und Tubaakkorde.
- Tiefe Einzelstimmen.
- Dramatische Akzente.
- Archaische Schwere.
- Bedrohliche Klangblöcke.
- Rhythmische Bassverstärkungen.
- Majestätische Kulminationen.

Die drei Gruppen sollen nicht lediglich unterschiedliche Oktavlagen derselben vollständigen Akkordverdopplung darstellen.

Untersuche eine tatsächlich musikalische Aufgabenverteilung zwischen den Blechbläsergruppen.

### 9. Grand Brass ausdrücklich berücksichtigen

Abbey Road One: Grand Brass besitzt eine eigenständige orchestrale Klangfarbe.

Laut Hersteller:

- Vier Hörner und eine oktavierte Tuba.
- Soaring-Patches mit vier Hörnern und zehn Celli.
- Unterschiedliche lange, kurze und anschwellende Artikulationen.

Diese Mischbesetzung ist nicht mit der normalen Low-Brass-Sektion von Orchestral Foundations gleichzusetzen.

Untersuche Grand Brass insbesondere als:

- Alternative Hornfarbe.
- Massive heroische Klangfarbe.
- Kombinierte Horn-/Bassverstärkung.
- Eigenständige dramaturgische Akzentfarbe.

Die tatsächlich verfügbaren Register und die bereits im Sample enthaltenen Oktavverdopplungen berücksichtigen.

Eine zusätzliche Tuba- oder Celloverdopplung darf nicht unreflektiert erfolgen.

Nicht automatisch einen separaten dauerhaften MIDI-Ausgang allein für Grand Brass voraussetzen.

### 10. Artikulationen

Die vorhandenen Instrumentengruppen besitzen unterschiedliche Spielweisen.

Untersuche insbesondere:

- Long.
- Long CS beziehungsweise Con Sordino, wo tatsächlich verfügbar.
- Long SFZ beziehungsweise Sforzando.
- Staccato.
- Staccatissimo.
- Marcato.
- Tenuto.
- Spiccato.
- Pizzicato.
- Tremolo.
- Swells.
- Legato.

Nicht jede Artikulation ist bei jeder Instrumentengruppe verfügbar.

Legato-Varianten sind insbesondere hinsichtlich ihrer tatsächlichen monophonen oder polyphonen Spielbarkeit zu untersuchen.

Die vorhandenen Thematic Horns und Thematic Trumpets sind ausdrücklich einzubeziehen.

Die Foundations-Patches können für mehrstimmige Akkorde aufgrund ihrer Ensemblebesetzung geeigneter sein als sehr große Thematic-Ensembles.

Dies ist zu untersuchen, nicht vorab als verbindliche Instrumentierungsregel festzulegen.

### 11. Vergleich möglicher Rollenarchitekturen

Untersuche mindestens folgende Varianten:

#### Variante A – Lange und kurze Blechbläserrollen

- BRASS LONG.
- BRASS SHORT.

Vorteil: relativ geringe Anzahl zusätzlicher musikalischer Ausgänge.

Nachteil: eingeschränkte Differenzierung der Instrumentengruppen.

#### Variante B – Getrennte Instrumentengruppen

- HORNS.
- TRUMPETS.
- LOW BRASS.

Je Gruppe zunächst eine fest gewählte Artikulation.

Vorteil: differenzierte Orchestrierung.

Nachteil: eingeschränkte automatische Artikulationsvielfalt.

#### Variante C – Instrumentengruppen mit automatischer Artikulationssteuerung

- HORNS.
- TRUMPETS.
- LOW BRASS.

Innerhalb jeder Gruppe kann die Engine zwischen musikalisch geeigneten Artikulationen wechseln.

Vorteil: mehrere Spielweisen pro Instrumentenausgang.

Nachteil: zusätzliche technische Anforderungen an Zustandsverwaltung, Ereignisreihenfolge und musikalische Übergaben.

#### Variante D – Hybride Architektur

Getrennte musikalische Rollen werden bei Bedarf auf gemeinsame Instrumentenausgänge mit Artikulationssteuerung oder auf separate fest zugewiesene Ausgänge geroutet.

Die musikalische Funktion ist damit von der Instrumentengruppe und der technischen MIDI-Zuweisung getrennt.

Bewerte sämtliche Varianten hinsichtlich:

- Musikalischer Qualität.
- Orchestraler Differenzierung.
- Spielbarkeit.
- Technischer Komplexität.
- Performance.
- Anzahl notwendiger MIDI-Kanäle.
- Bedienaufwand.
- Bibliotheksunabhängigkeit.

Aus Anwendersicht erscheinen insbesondere Variante C und D interessant.

Keine Variante ungeprüft als endgültige Architektur festlegen.

### 12. Keyswitches und CC-basierte Artikulationssteuerung

Untersuche ausführlich, ob STROMSCORE künftig Artikulationen externer Instrumentenbibliotheken automatisch steuern könnte.

Beispiel:

Eine Hornrolle verwendet einen einzigen MIDI-Kanal.

Bei ruhiger harmonischer Begleitung spielt sie Long.

Bei einem rhythmischen Einwurf wechselt die Engine zu Staccato oder Marcato.

Bei einem dramatischen Höhepunkt verwendet sie gegebenenfalls Sforzando.

Die Umschaltung könnte durch vorbereitete Keyswitch-Ereignisse oder geeignete CC-Nachrichten erfolgen.

Untersuche:

- Notenbasierte Keyswitches.
- CC-basierte Artikulationsumschaltung.
- UACC, sofern von der tatsächlichen Bibliothek unterstützt.
- MIDI-Kanal-basierte Artikulationszuordnung.
- Feste Artikulationszuweisungen ohne automatische Umschaltung.
- Gegebenenfalls die Möglichkeiten der Studio-One-Sound-Variations.

Die konkreten Fähigkeiten von Abbey Road One und BBC Symphony Orchestra Professional anhand aktueller Herstellerunterlagen überprüfen.

Nicht davon ausgehen, dass sämtliche Spitfire-Produkte dieselben Keyswitch- oder UACC-Verträge verwenden.

### 13. Bibliotheksunabhängige Artikulationsprofile

Untersuche ein möglichst einfaches konfigurierbares System für Artikulationszuordnungen.

Denkbare Einstellungen:

- Keine Artikulationssteuerung.
- Abbey Road One.
- BBC Symphony Orchestra Professional.
- Benutzerdefinierte Konfiguration.

Dabei sollen die konkreten Keyswitch-Noten beziehungsweise CC-Zuweisungen für die jeweils verwendeten Instrumentenpatches hinterlegt werden können.

Artikulationsprofile müssen gegebenenfalls pro Instrumentengruppe oder Patch unterschiedlich sein.

Ein einziges pauschales Abbey-Road-One-Mapping reicht möglicherweise nicht aus.

Analog zur bestehenden konfigurierbaren CC-Steuerung soll der Anwender bei Bedarf andere Zuweisungen eintragen können.

Vorbereitete Standardzuordnungen sollen die Einrichtung erleichtern.

Keine unbestätigten Keyswitch-Noten als angeblich verbindliche Herstellerstandards einbauen.

Nicht verfügbare Artikulationen eindeutig kennzeichnen und geeignete musikalische Alternativen vorsehen.

Die eigentliche musikalische Engine arbeitet mit abstrakten Artikulationsabsichten, beispielsweise:

- Gehalten.
- Kurz.
- Akzentuiert.
- Anschwellend.
- Tremolierend.
- Melodisch verbunden.

Die Übersetzung in konkrete Keyswitches beziehungsweise Controller erfolgt erst in der Instrumenten- und Ausgabeschicht.

### 14. Technische Herausforderungen der Artikulationsumschaltung

Untersuche insbesondere folgende Situationen:

- Eine lange Note klingt noch, während eine kurze Artikulation benötigt wird.
- Lange und kurze musikalische Funktionen sollen gleichzeitig erklingen.
- Ein Keyswitch und eine musikalische Note fallen auf dieselbe Zeitposition.
- Eine Bibliothek benötigt einen zeitlichen Vorlauf für die Umschaltung.
- Eine neue Note verwendet dieselbe Tonhöhe wie eine noch gehaltene Note.
- Mehrere musikalische Rollen verwenden denselben Instrumentenausgang.
- Der Anwender springt unmittelbar an eine andere XY-Position.
- STOP/PLAY.
- Seek und Loop.
- Projektbeginn.
- Projektwiederherstellung.
- Stilprofilwechsel.
- Mute/Solo.
- Kanalwechsel.
- LIVE-Fernsteuerung.

Insbesondere prüfen, ob eine Keyswitch-Umschaltung bereits klingende Noten beeinflusst und ob verschiedene Artikulationen gleichzeitig auf demselben Instrumentenpatch realisierbar sind.

Keine grundsätzliche Gleichzeitigkeit unterschiedlicher Artikulationen innerhalb einer einzelnen Patchinstanz voraussetzen.

Falls erforderlich, separate Ausgänge oder Patchinstanzen als Option erhalten.

Keyswitch-Ereignisse dürfen niemals:

- Als musikalische Noten interpretiert werden.
- Transponiert werden.
- Durch harmonische Filter verändert werden.
- In melodische Motive aufgenommen werden.
- Durch die normale Instrumentenregisterbegrenzung entfernt werden.
- Unbeabsichtigt als hörbare Noten ausgegeben werden.

Keyswitch-Noten benötigen eine eigene technische Ereignisidentität und eine sichere Note-on/off-Verwaltung.

Ereignisreihenfolge, notwendiger Vorlauf und Artikulationszustand müssen deterministisch sein.

Keine zusätzliche allgemeine Wiedergabelatenz einführen.

Falls eine bestimmte Bibliothek zwingend einen Vorlauf benötigt, die daraus entstehenden Grenzen des spontanen Echtzeitspiels ausdrücklich dokumentieren.

### 15. MIDI-Kanalarchitektur

STROMSCORE unterstützt bereits MIDI-Kanalzuweisungen von 1 bis 16.

Die bestehende Standardbelegung nutzt die Kanäle 1 bis 10.

Eine mögliche erweiterte Standardbelegung wäre:

| Kanal | Funktion |
|---|---|
| 1 | Lange Fläche |
| 2 | Kurze Fläche |
| 3 | Langer Bass |
| 4 | Kurzer Bass |
| 5 | Arpeggio |
| 6 | Tupfer |
| 7 | Stich |
| 8 | Gegenstimme |
| 9 | Hauptmelodie |
| 10 | Drums |
| 11 | Piano |
| 12 | Horns |
| 13 | Trumpets |
| 14 | Low Brass |
| 15 | Tremolo |
| 16 | Glissando |

Dies ist ausdrücklich nur eine mögliche Belegung.

Untersuche, ob durch Artikulationssteuerung bisher getrennte lange und kurze Funktionen perspektivisch gemeinsame Instrumentenausgänge verwenden könnten.

Beispielsweise:

- Lange und kurze Streicher.
- Lange und kurze Bassartikulationen.
- Lange und kurze Hörner.
- Lange und kurze Trompeten.
- Lange und kurze Low-Brass-Spielweisen.

Dabei dürfen notwendige gleichzeitig erklingende Schichten nicht verloren gehen.

Keine verpflichtende Umstellung der bisherigen Kanäle 1–10.

Unterscheide zwischen:

- Anzahl musikalischer Rollen.
- Anzahl logischer Instrumentenausgänge.
- Anzahl tatsächlich verwendeter MIDI-Kanäle.
- Anzahl externer Instrumenteninstanzen.

Diese Größen müssen nicht zwingend identisch sein.

Die gegenwärtige MIDI-Routing-Architektur des VST3-Plugins in Studio One Pro 8 berücksichtigen.

Keine zusätzlichen MIDI-Ports oder virtuellen MIDI-Systeme voraussetzen, sofern sie nicht nachweislich einen sinnvollen Mehrwert bieten.

### 16. Orchestrierung statt permanenter Verdopplung

Der Anwender hat bereits den Full-Orchestra-Patch von Abbey Road One für die vorhandenen Flächen ausprobiert.

Das Ergebnis wirkte zu unmittelbar, zu massiv und zu stark vororchestriert.

Dieses Verhalten ist ausdrücklich nicht das gewünschte Ziel.

Die zusätzlichen Blechbläser sollen nicht einfach sämtliche Streicherakkorde permanent verdoppeln.

Untersuche vielmehr:

- Koordinierte Teilvoicings.
- Verteilung einzelner harmonischer Stimmen.
- Harmonische Ergänzungen.
- Gegenbewegungen.
- Getragene Blechchoräle.
- Gezielte Oktavverdopplungen.
- Dramaturgische Bassverstärkungen.
- Zeitweise Übernahme vorhandener musikalischer Funktionen.
- Alternative Klangschichten.
- Gezielte orchestrale Einwürfe.
- Musikalische Atempausen.
- Organische Steigerungen.

Die Ensemblegröße einzelner Sample-Patches ist zu berücksichtigen.

Jede gespielte Note eines Ensemble-Patches repräsentiert bereits mehrere Musiker.

Eine vollständige Akkordverdopplung durch mehrere große Ensembles kann schnell zu einer unnatürlich massiven Orchestrierung führen.

Die verfügbare Polyphonie ist nicht automatisch mit musikalisch sinnvoller Polyphonie gleichzusetzen.

### 17. Tonumfang und Instrumenteneigenschaften

Ermittle für die relevanten Abbey-Road-One- und BBC-Patches nach Möglichkeit:

- Tatsächlich spielbare MIDI-Notenbereiche.
- Sinnvolle musikalische Arbeitsregister.
- Unterschiede zwischen Artikulationen.
- Polyphone beziehungsweise monophone Spielbarkeit.
- Ensemblebesetzung.
- Im Sample enthaltene Oktavverdopplungen.
- Kurze und lange Artikulationen.
- Geeignete Velocity- und Expression-Steuerung.
- Keyswitch- beziehungsweise CC-Möglichkeiten.

Insbesondere untersuchen:

- Foundations Horns.
- Foundations Trumpets.
- Foundations Low Brass.
- Thematic Horns.
- Thematic Trumpets.
- Grand Brass.
- High Strings.
- Low Strings.
- Soaring High Strings.
- Legendary Low Strings.
- Relevante Holzbläser-Selections.
- BBC-Harfe.
- Geeignete BBC-Einzelinstrumente.

Keine geschätzten Tonumfänge als verbindliche Engine-Grenzen übernehmen.

Herstellerangaben, musikalische Empfehlungen und noch erforderliche praktische Anwenderprüfungen deutlich unterscheiden.

Insbesondere bei Grand Brass prüfen, welche Folgen der möglicherweise relativ begrenzte Tonumfang für eine eigenständige Rollenfunktion besitzt.

### 18. TREMOLO und GLISSANDO

Die bereits geplanten orchestralen Zusatzfarben bleiben Bestandteil der langfristigen Architektur.

#### Tremolo

- Abbey Road One High Strings Tremolo als praktische Referenz.
- Getragene harmonische Tremoloflächen.
- Dramatische Verdichtung.
- Mystische Bewegung.
- Unterschwellige Bedrohung.
- Organische Übergänge zwischen normalen Streicherflächen und Tremolo.

Bei Verwendung einer aufgenommenen Tremolo-Artikulation sind nicht automatisch schnell wiederholte MIDI-Noten erforderlich.

Unterscheide zwischen gesampeltem Tremolo und tatsächlich generierten rhythmischen Repetitionen.

#### Glissando

- Harfe als primäre Referenz.
- Harmonisch sinnvolle Start- und Zieltöne.
- Tonvorrat abhängig vom aktuellen harmonischen Kontext.
- Gezielte dramaturgische Verwendung.
- Magische Übergänge.
- Emotionale Öffnungen.
- Gelegentliche orchestrale Glissando-Gesten.

Untersuche sowohl generierte Einzelnoten als auch bibliotheksspezifische Glissando-Artikulationen.

Keine unkontrollierten oder harmonisch unpassenden Sample-Glissandi.

Piano und differenziertes Blech besitzen zunächst eine höhere Entwicklungspriorität als Tremolo und Glissando.

### 19. Weitere orchestrale Farben

Prüfe perspektivisch, ob zusätzliche Farben sinnvoll aus vorhandenen musikalischen Funktionen oder einer flexiblen Instrumentenzuordnung erschlossen werden könnten.

Beispielsweise:

- Chor.
- Celesta.
- Spezielle Holzbläserkombinationen.
- Einzelinstrumente.
- Pizzicato.
- Con Sordino.
- Orchestrale Mischfarben aus den Film Scoring Selections.

Keine Verpflichtung, für jede Farbe einen eigenen musikalischen Ausgang zu schaffen.

Keine beliebige Vergrößerung des Funktionsumfangs.

Der Bericht soll auch Empfehlungen enthalten, welche Farben bereits mit der vorhandenen Architektur ausreichend erschlossen werden können.

### 20. Stilprofilspezifische Verwendung

Die neuen Klangfarben sollen nicht in sämtlichen Profilen identisch verwendet werden.

Beispielsweise:

**John Williams**

- Heroische Hornharmonik.
- Trompetenfanfaren.
- Dramatische Low-Brass-Akzente.
- Orchestrale Glissandi.

**Jerry Goldsmith**

- Rhythmische Blechgesten.
- Komplexere Akzentstrukturen.
- Wechsel zwischen lyrischer und aggressiver Blechharmonik.

**John Barry**

- Warme Hornakkorde.
- Melancholisches Klavier.
- Getragene harmonische Blechfarben.

**Bernard Herrmann**

- Bedrohliche Blechbläserblöcke.
- Tiefe Akzente.
- Tremolierende Streicher.

**Howard Shore**

- Archaische Hornchoräle.
- Tiefes Blech.
- Majestätische harmonische Blöcke.
- Heroische Entwicklungen.
- Gezielte Grand-Brass-Farben.

**Cinematic Americana**

- Intimes Klavier.
- Lyrische Horn- und Trompetenfarben.
- Warme orchestrale Entwicklungen.
- Hymnische Blechharmonik.

**X-MAS**

- Klavier.
- Celesta und Glockenspiel im Zusammenspiel.
- Tuba-Gesten.
- Festliche Trompeten- und Hornfarben.
- Harfenglissandi.

Die übrigen Stilprofile ebenfalls individuell untersuchen.

Keine pauschalen Aktivierungsregeln allein anhand der Intensität.

Die neuen Farben sollen sich musikalisch sinnvoll aus dem jeweiligen Stilprofil, seiner aktuellen Harmonie, seiner dramaturgischen Region und seiner vorhandenen Textur ergeben.

### 21. Gemeinsame musikalische Architektur

Verbindliche Grundsätze:

- Ein gemeinsamer musikalischer Kompositionskern.
- Eine gemeinsame harmonische Zeitachse.
- Eine gemeinsame Phrasenplanung.
- Gemeinsame musikalische Stimmführung.
- Koordinierte Rollen.
- Musical Morphing.
- Keine parallel arbeitenden unabhängigen Kompositionsgeneratoren.

Die neuen Farben sollen sowohl ergänzend als auch alternativ zu bisherigen Rollen eingesetzt werden können.

Die Erkenntnisse der gerade abgeschlossenen musikalischen Qualitätsrevision sind verbindlich.

Insbesondere darf es nicht erneut zu unkoordiniert gleichzeitig ausgewählten musikalischen Texturen kommen.

Die Engine soll musikalisch entscheiden, wann eine Farbe tatsächlich etwas beiträgt und wann sie schweigen sollte.

### 22. Integration in bestehende Funktionen

Untersuche die Auswirkungen auf:

- Bestehende feste Ausgangs- und Layerstrukturen.
- MIDI-Routing.
- Rollen- und Instrumentenregister.
- Mute/Solo.
- Dynamik.
- CC-Steuerung.
- Note-on/off-Ownership.
- Stimmführung.
- Phrasenplanung.
- Musical Morphing.
- UNRUHE.
- RISS.
- AUTO und manuelle Einstellungen.
- HARMONIE HALTEN.
- MERKEN.
- CUSTOM.
- CUSTOM/M6.2.
- Gespeicherte Spielarten.
- Alternative-Suche.
- Projektzustände.
- MIDI-Export.
- Transport.
- STROMSCHLAG LIVE.
- GUI und Aktivitätsanzeigen.

Besonders untersuchen, ob musikalische Spielarten unabhängig von ihrer konkreten Instrumentenzuweisung gespeichert werden können.

Beim Wechsel einer Instrumentenbibliothek soll der musikalische Inhalt möglichst erhalten bleiben.

### 23. Bedienphilosophie und GUI

Der Anwender möchte STROMSCORE weiterhin primär über XY und UNRUHE spielen.

Keine umfangreichen zusätzlichen Bedienfelder und keine neue Vielzahl musikalischer Parameter.

Untersuche eine kompakte Integration beispielsweise durch:

- Eine optionale erweiterte Orchesterpalette.
- Ein Instrumenten-/Artikulations-Konfigurationsfenster.
- Gespeicherte Instrumentenprofile.
- Vorbereitete Abbey-Road-One-Konfigurationen.
- Benutzerdefinierte Zuweisungen.
- Individuelles Aktivieren und Deaktivieren zusätzlicher Farben.

Die Konfiguration soll im Normalbetrieb nicht permanent bedient werden müssen.

Der Anwender richtet sein Orchester einmal sinnvoll ein und kann anschließend frei Musik malen.

Keine Verpflichtung zu einer grundlegenden GUI-Neugestaltung.

### 24. Performance und Sicherheit

Der aktuelle musikalisch überarbeitete Entwicklungsstand funktioniert beim Anwender ohne auffällige Knackser.

Dieser praktische Zustand ist zu erhalten.

Besonders berücksichtigen:

- Windows x64.
- Studio One Pro 8.
- 44,1 und 48 kHz.
- Kleine Audiopuffer, insbesondere 64 Samples.
- Live-Einsatz auf einem schwächeren Laptop.

Unterscheide zwischen der Rechenlast von STROMSCORE selbst und der zusätzlichen CPU-/RAM-Last weiterer Sample-Instrumente.

Keyswitches können die Zahl erforderlicher Instrumenteninstanzen möglicherweise reduzieren, garantieren jedoch keine geringere Gesamtlast.

Keine zusätzlichen unbeschränkten musikalischen Analysen im Audiothread.

Keine blockierenden Operationen.

Keine Heap-Allokationen im Echtzeitpfad.

Keine zusätzliche allgemeine Latenz.

Aufwendige Instrumenten-, Artikulations- und Materialzuordnungen möglichst außerhalb des Audiothreads vorbereiten.

Die bisherige Performance-Architektur vollständig berücksichtigen.

Die bestehenden Profile müssen bei deaktivierten neuen Funktionen musikalisch und technisch unverändert bleiben.

### 25. Weiterführende musikalische Materialproduktion

Ermittle abschließend, welche zusätzlichen kompositorischen Informationen noch benötigt werden.

Falls die vorhandenen Forschungsmaterialien für überzeugende eigenständige Klavier- und Blechbläserfunktionen nicht ausreichen, erstelle konkrete Folgeaufträge für Claude.

Diese sollen nicht erneut vollständige allgemeine Stilforschungen verlangen, sondern gezielt die fehlenden orchestralen Funktionen erschließen.

Beispielsweise:

- Eigenständige Klavierbegleitungen.
- Mehrstimmige Blechvoicings.
- Hornchoräle.
- Trompetengesten.
- Tiefe Blechbläserfunktionen.
- Koordinierte orchestrale Rollenverteilungen.
- Stilbezogene Artikulationsstrategien.
- Organische Übergänge zwischen Instrumentalfarben.

Die weitere Materialproduktion soll sich an der empfohlenen technischen Architektur orientieren.

Keine umfangreiche Produktion musikalischer Daten, die anschließend aufgrund fehlender technischer Verträge nicht sinnvoll integriert werden können.

### 26. Erwartetes Ergebnis dieses Auftrags

Erstelle einen fundierten und nachvollziehbaren Architektur- und Materialbericht.

Dieser soll enthalten:

1. Bestandsaufnahme der tatsächlich vorhandenen musikalischen Materialien.
2. Übersicht der relevanten Abbey-Road-One-Instrumente und Erweiterungen.
3. Ergänzende Möglichkeiten von BBC Symphony Orchestra Professional.
4. Verifizierte beziehungsweise noch zu prüfende Instrumentenregister.
5. Artikulations- und Keyswitch-Möglichkeiten.
6. Vergleich der vorgeschlagenen Rollenarchitekturen.
7. Empfohlene MIDI- und Instrumentenarchitektur.
8. Empfohlene bibliotheksunabhängige Artikulationssteuerung.
9. Auswirkungen auf die vorhandenen STROMSCORE-Funktionen.
10. Musikalische und technische Risiken.
11. Vorschlag zur möglichst einfachen GUI-Integration.
12. Sinnvolle minimale erste Ausbaustufe.
13. Stufenweiser Entwicklungsplan.
14. Noch benötigte musikalische Materialien.
15. Gegebenenfalls konkrete Folgeaufträge für Claude.

Besonderes Augenmerk auf die Frage:

Wie können wir eine deutlich reichhaltigere orchestrale Palette erschließen, ohne STROMSCORE unnötig aufzublähen oder das bereits erreichte musikalische Spielgefühl zu gefährden?

Nicht lediglich eine Liste zusätzlicher MIDI-Kanäle erstellen.

Gesucht wird eine musikalisch und technisch begründete Gesamtarchitektur.

### 27. Verbindlicher Entwicklungsstopp

Dieser Auftrag umfasst ausschließlich:

- Materialanalyse.
- Technische Untersuchung.
- Architekturplanung.
- Machbarkeitsbewertung.
- Entwicklungsempfehlungen.

Noch keine Runtime-Implementierung.

Keine Änderung der bestehenden Stilprofile.

Keine Änderung der bisherigen musikalischen Rollen.

Keine neue Artikulationsengine implementieren.

Kein neuer Windows-Build.

Keine Änderung des offiziellen Release 4.0.

Die vorhandenen Entwicklungs- und Referenzstände bleiben vollständig erhalten.

Die eigentliche Implementierung erfolgt erst nach gemeinsamer Auswertung dieses Berichts.

Alle Dokumentationen auf Deutsch.

**STROMSCORE – The Musical Painter.**

Eine erweiterte orchestrale Palette soll dem musikalischen Maler zusätzliche Ausdrucksmöglichkeiten geben, ohne ihm die intuitive Freiheit des Malens zu nehmen.