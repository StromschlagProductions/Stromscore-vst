# STROMSCORE 4.0 – Auftrag 14
## Musikalische Tiefenrecherche: Organische Übergänge in Echtzeit

### 1. Ausgangslage

Basis: Abschlusscommit `47ac36e`, Branch `develop/stromscore-4.0`.

Auftrag 13 wurde vom Anwender grundsätzlich positiv abgenommen.

STROMSCORE verfügt inzwischen über umfangreiches musikalisches Vokabular, unterschiedliche Komponistenprofile, automatische Materialentwicklung, Ausdrucksgestaltung und frei zusammengestellte Custom-Felder mit JAM-Modus.

Die musikalische Qualität der Übergänge zwischen unterschiedlichen Spielarten soll nun gezielt weiterentwickelt werden.

### 2. Übergeordnetes Qualitätsziel

Im Idealfall soll ein Zuhörer nicht erkennen können, wann der Anwender im Stimmungsfeld eine andere Spielart auswählt.

Die Musik soll sich wie eine zusammenhängende orchestrale Aufführung entwickeln.

Unterschiedliche musikalische Gedanken, Harmonien, rhythmische Strukturen und instrumentale Spielweisen sollen überzeugend ineinander übergehen.

Das gilt sowohl für das normale XYZ-Stimmungsfeld als auch für CUSTOM und CUSTOM JAM.

Nicht lediglich technisch fehlerfreie Materialwechsel untersuchen, sondern deren tatsächliche musikalische Qualität.

### 3. Bestehende Übergangsgestaltung untersuchen

Die bereits implementierten Mechanismen vollständig berücksichtigen:

- Auftrag 03: Dark-Synth-Bassübergänge und gemeinsame Übergabsicht.
- Auftrag 06A: Musikalische Materialentwicklung und Beibehaltung geeigneter Figuren.
- Auftrag 06B: Kontextabhängige harmonische Durchgänge.
- Auftrag 08: Custom-Materialübergänge.
- Auftrag 12: Kontinuierliche instrumentale Ausdrucksgestaltung.

Den ursprünglichen Masterplan, insbesondere Abschnitt C – Musical Texture Transitions, einbeziehen.

Untersuchen, welche Fähigkeiten bereits vorhanden sind, welche tatsächlich im Produktionspfad verwendet werden und welche bislang nur für einzelne Rollen oder Stile umgesetzt wurden.

Keine funktionierende Lösung unnötig neu entwickeln.

### 4. Musikalische Tiefenrecherche

Die bereits umfangreich vorhandenen Komponistenrecherchen gezielt unter dem Gesichtspunkt musikalischer Übergangstechniken erneut auswerten.

Insbesondere:

- John Williams
- John Barry
- Jerry Goldsmith
- Bernard Herrmann
- Ennio Morricone
- John Carpenter
- Weitere Grundlagen der orchestralen Filmmusik und elektronischen Untermalungsmusik.

Bei tatsächlichen Wissenslücken gezielt zusätzliche Fachliteratur, Partituranalysen, Orchestrierungslehre und geeignete musikalische Beispiele recherchieren.

Nicht lediglich allgemeine musiktheoretische Definitionen sammeln.

Konkrete, für STROMSCORE nutzbare Übergangsverfahren herausarbeiten.

### 5. Zu untersuchende musikalische Verfahren

**Harmonische Übergänge**

- Gemeinsame Akkordtöne.
- Stimmführung.
- Liegetöne und Orgelpunkte.
- Chromatische Überleitungen.
- Vorhalte und Auflösungen.
- Funktionale und nichtfunktionale Harmonieverbindungen.
- Übergänge zwischen unterschiedlichen harmonischen Klangwelten.

**Rhythmische Übergänge**

- Abschluss und Fortführung bestehender rhythmischer Figuren.
- Metrische Kontinuität.
- Ablösung von Ostinati.
- Wechsel zwischen langen und kurzen Spielweisen.
- Übergänge zwischen unterschiedlich bewegten musikalischen Strukturen.

**Melodische Übergänge**

- Abschluss begonnener musikalischer Gedanken.
- Motivische Fortführung.
- Fragmentierung und Weiterentwicklung.
- Übergaben zwischen Melodie und Gegenstimme.

**Orchestrale Übergänge**

- Gemeinsame gehaltene Instrumentalstimmen.
- Zeitlich gestaffelte Rollenwechsel.
- Ausdünnung und Ergänzung der Instrumentierung.
- Musikalisch sinnvolle Akzente.
- Wechsel instrumentaler Artikulationen.
- Ausdrucksverläufe über musikalische Grenzen hinweg.

Die später geplante Artikulationssteuerung, beispielsweise Sustain/Tremolo, als mögliche zukünftige Fähigkeit berücksichtigen, aber noch nicht implementieren.

### 6. Gemeinsame musikalische Übergangsplanung

Untersuchen, wie die vorhandenen Instrumentenrollen bei einem Wechsel musikalisch zusammenarbeiten können.

Eine Überleitung soll nicht dadurch entstehen, dass jede Rolle unabhängig ihre eigene Übergangsentscheidung trifft.

Insbesondere das Zusammenspiel von Harmonie, Fläche, Bass, Arpeggio, Gegenstimme, Melodie und Akzenten betrachten.

Unterscheiden zwischen:

- Kleinen musikalischen Entwicklungen.
- Größeren Stimmungsänderungen.
- Bewusst abrupten dramaturgischen Wechseln.

Keine obligatorischen Übergangsfloskeln.

Nicht jeden Materialwechsel durch zusätzliche Noten, Akzente oder Durchgangsakkorde ankündigen.

Ein geeigneter gemeinsamer Liegeton kann bereits eine vollständige musikalische Überleitung darstellen.

### 7. Zeitliche Vorgaben des Anwenders

Die vorhandene Einstellung für musikalische Wechsel berücksichtigen:

- Nächster Schlag.
- Nächster Takt.
- Zwei Takte.
- Vier Takte.

Zunächst den tatsächlichen Einfluss dieser Einstellungen auf die verschiedenen Produktionspfade untersuchen.

Ziel ist eine musikalisch sinnvolle Übergangsgestaltung innerhalb der gewählten zeitlichen Vorgabe.

Keine langen, unvorhersehbaren Wartezeiten durch vollständiges Ausspielen beliebig langer Figuren.

Dabei zwischen angefordertem Wechsel, Beginn der musikalischen Überleitung und vollständiger Übernahme des Zielmaterials unterscheiden.

Die Grenzen einer Echtzeit-Engine berücksichtigen: Eine spontane Anwenderbewegung kann nicht vor ihrem Eintreten musikalisch vorbereitet werden.

Untersuchen, welche überzeugenden Übergänge auch bei sehr kurzer verfügbarer Zeit möglich sind.

### 8. Normaler Modus und CUSTOM JAM

Beide Anwendungsfälle gesondert untersuchen.

Im normalen XYZ-Feld können kleine Bewegungen verwandte musikalische Materialien anwählen.

Im Custom-Feld können unmittelbar benachbarte Punkte völlig unterschiedliche Komponistenstile, Harmonien und Spielarten enthalten.

Gerade diese schwierigen Übergänge müssen musikalisch überzeugend gestaltet werden können.

Beispielsweise:

- Melancholischer Barry zu bedrohlichem Herrmann.
- Ruhiger Williams zu rhythmisch bewegtem Goldsmith.
- Getragene Fläche zu nervösem Ostinato.
- Dramatische Musik zu einer ruhigen, schwebenden Stimmung.

Die gespeicherten musikalischen Identitäten dürfen dabei nicht dauerhaft verändert oder durch beliebiges Mischmaterial ersetzt werden.

Auch schnelle Bewegungen über mehrere Einflussbereiche und Richtungswechsel während einer bereits begonnenen Überleitung berücksichtigen.

### 9. Tatsächliche musikalische Bestandsaufnahme

Repräsentative Übergänge mit der aktuellen Produktionsengine als MIDI rendern und untersuchen.

Insbesondere:

- Harmonischer Zusammenhang vor und nach dem Wechsel.
- Tatsächlich klingende Noten.
- Gemeinsame und neu angeschlagene Töne.
- Abgebrochene Figuren.
- Rhythmische Kontinuität.
- Koordination der Instrumentenrollen.
- Tatsächliche Verzögerung bis zur Übernahme des neuen Materials.

Bereits überzeugende Übergänge ausdrücklich als solche erhalten.

Konkrete musikalische Schwachstellen identifizieren, statt pauschal sämtliche Übergangsmechanismen als unzureichend einzustufen.

MIDI-Analysen nicht mit einer akustischen Hörabnahme gleichsetzen.

### 10. Empfohlenes Umsetzungskonzept

Aus den Forschungsergebnissen ein konkretes, realistisch implementierbares Konzept ableiten.

Keine neue umfassende Kompositionsengine entwerfen, wenn die vorhandenen musikalischen Fähigkeiten gezielt erweitert und koordiniert werden können.

Musikalische Regeln, Entscheidungsgrundlagen, zeitliche Planung und konkrete Beispiele dokumentieren.

Stilabhängige Unterschiede berücksichtigen.

Die gesamte vorhandene musikalische Vielfalt erhalten.

Keine zusätzlichen Bedienregler voraussetzen.

### 11. Unveränderte Funktionen

Keine Änderungen an Produktcode, GUI, musikalischen Katalogen oder Partnerrepository.

Insbesondere unverändert lassen:

- CC-Ausdrucksautomatik.
- DICHTE.
- Normale XYZ-Steuerung.
- CUSTOM JAM.
- Custom-Materialidentitäten.
- HARMONIE HALTEN.
- ALTERNATIVE und ZURÜCK.
- LIVE-Schnittstelle.

Die geplante Tremolo-/Keyswitch-Erweiterung bleibt ein separater zukünftiger Auftrag.

### 12. Abschluss

Einen ausführlichen deutschsprachigen Forschungsbericht erstellen, einschließlich:

- Quellen und musikalischer Erkenntnisse.
- Bestandsaufnahme der bisherigen Engine.
- Konkreter musikalischer Schwachstellen.
- Geeigneter Übergangsverfahren.
- Repräsentativer MIDI-Beispiele.
- Empfohlener Implementierungsstrategie.
- Musikalischer und technischer Grenzen.

Forschungsergebnisse committen und pushen.

Keine Implementierung, kein Windows-Build, keine vollständigen Regressionstestzyklen.

Anschließend Entwicklungsstopp zur gemeinsamen Bewertung und Festlegung des Implementierungsauftrags.