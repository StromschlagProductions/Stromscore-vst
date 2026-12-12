# STROMSCORE 4.2 DEV – STROMSCORE RADIO

## 1. Ausgangspunkt und Zielsetzung

Repository:
https://github.com/StromschlagProductions/Stromscore-vst

Entwicklungsbranch:
`develop/stromscore-4.2`

Letzter praktisch getesteter Build:
`68df0d9`

Der Anwender ist mit der musikalischen Qualität, der Performance und den neuen MIDI-Mitschnittfunktionen zufrieden. Auch auf dem schwächeren Laptop funktioniert STROMSCORE problemlos.

Die bisherige 4.2 soll vor ihrer offiziellen Veröffentlichung um eine neue, eigenständige Funktion erweitert werden:

**STROMSCORE RADIO – Autonomous Performance**

RADIO soll STROMSCORE selbstständig musikalisch spielen lassen, den vorhandenen musikalischen Materialfundus erkunden und den Anwender durch interessante, abwechslungsreiche Entwicklungen überraschen.

Es handelt sich ausdrücklich nicht um eine neue musikalische Engine, sondern um einen virtuellen Musiker, der das bereits vorhandene Instrument intelligent bedient.

## 2. Unveränderlicher musikalischer Bestand

Die bisherige musikalische Engine einschließlich sämtlicher Spielarten bleibt unverändert.

Insbesondere keine Änderungen an:

- Harmonien und Wendungen
- Motivplanung
- Stimmführung
- Musical Morphing
- Instrumentenrollen
- Oktavberechnungen und Tonumfangsbegrenzungen
- MIDI-/CC-Ausgabe
- Musikalischer Dynamik
- Autonomen musikalischen Entwicklungen
- Transportsemantik
- Bestehenden SZENE- und FAHRT-Funktionen
- MIDI-Mitschnitt und Take-Wiedergabe

RADIO arbeitet ausschließlich als zusätzliche, getrennte Steuerungsschicht über die bereits vorhandenen musikalischen Parameter und Zustandsinformationen.

Bei deaktiviertem RADIO muss STROMSCORE musikalisch und hinsichtlich seiner Bedienung vollständig identisch zum bisherigen 4.2-Build bleiben.

Keine tatsächliche MIDI-Rückkopplung verwenden.

## 3. Grundprinzip von RADIO

RADIO übernimmt selbstständig die Steuerung von:

- X – Färbung
- Y – Intensität
- Z – UNRUHE
- Optional der Spielart

Die Bewegung soll organisch, musikalisch nachvollziehbar und abwechslungsreich sein.

Kein hektisches Springen zwischen zufälligen Koordinaten.

Keine permanent gleichförmigen geraden Fahrten.

Kein mechanisches rasterförmiges Abfahren des XY-Feldes.

RADIO soll vielmehr:

- Interessante musikalische Positionen anfahren.
- Dort ausreichend lange verweilen.
- Kleine und große musikalische Reisen unternehmen.
- Unterschiedliche Stimmungen miteinander verbinden.
- Spannung aufbauen und wieder abbauen.
- Gelegentlich zu früheren musikalischen Regionen zurückkehren.
- Über längere Zeit auch weit entfernte und bisher wenig erkundete Bereiche besuchen.

Der Anwender soll das Gefühl haben, dass ein musikalisch neugieriger Mensch das Instrument improvisierend spielt.

## 4. Intelligente musikalische Zielauswahl

Die Zielauswahl darf nicht ausschließlich auf gleichverteilten Zufallskoordinaten beruhen.

Die bereits vorhandenen musikalischen Materialdaten und ihre Positionierung auf dem XY-Feld sollen als Orientierung genutzt werden.

Insbesondere berücksichtigen:

- Positionen der vorhandenen harmonischen Materialien.
- Charakteristische musikalische Regionen einer Spielart.
- Vorhandene Musical-Morphing-Beziehungen.
- Musikalisch interessante Zwischenbereiche.
- Bereits beobachtete tatsächliche Materialwechsel.
- Aktuelle musikalische Phrase und Entwicklung, soweit entsprechende Zustandsinformationen vorhanden sind.

Die Zielauswahl soll durch gewichtete Zufallsentscheidungen erfolgen.

Musikalischer Zusammenhang, Neuheit, Entfernung und bisherige Besuchshäufigkeit sollen die Auswahl beeinflussen.

Keine neue musikalische Bewertungsengine entwickeln. RADIO behauptet nicht, die Musik akustisch beurteilen zu können.

Die vorhandenen Materialinformationen und Zustandsbeobachtungen werden lediglich zur intelligenten Steuerung verwendet.

## 5. Organische Bewegungscharaktere

RADIO soll selbstständig zwischen unterschiedlichen Bewegungsformen wechseln.

### A – Verweilen

Die aktuelle XY-Position bleibt für längere Zeit vollständig unverändert.

STROMSCORE erhält Gelegenheit, seine vorhandenen autonomen musikalischen Entwicklungen und Materialvariationen auszuspielen.

Dieser Modus ist ausdrücklich wichtig. Der Anwender hat beispielsweise bei Morricone an einer einzigen festen Position mehrere außergewöhnlich interessante musikalische Entwicklungen hintereinander gehört.

RADIO darf solche Entwicklungen nicht ständig durch neue Bewegungen unterbrechen.

### B – Behutsame Erkundung

Kleine, langsam ausgeführte Bewegungen innerhalb einer musikalischen Region.

Erkundung benachbarter Materialien und harmonischer Zwischenfarben.

### C – Musikalische Verbindung

Gezielte Fahrt zwischen verwandten musikalischen Materialien oder unterschiedlichen Regionen mit passenden Musical-Morphing-Beziehungen.

Vorhandene musikalische Übergangsmechanismen unverändert nutzen.

### D – Große musikalische Reise

Längere, organische Bewegung über größere Teile des XY-Feldes.

Auch weit entfernte Regionen und Ecken sollen regelmäßig erreicht werden.

Weiche Beschleunigung und Abbremsung sowie gelegentlich gekrümmte Bewegungsbahnen vorsehen.

### E – Musikalische Rückkehr

Gelegentlich zu bereits besuchten interessanten Regionen zurückkehren.

Dabei nicht zwangsläufig dieselbe musikalische Entwicklung wiederholen, sondern neue Varianten ermöglichen.

Die Bewegungsformen und ihre Dauer abwechslungsreich auswählen.

## 6. Erkundungsgedächtnis und langfristige Vielfalt

Ein kleines, speicherbegrenztes Erkundungsgedächtnis implementieren.

RADIO soll sich während seiner Laufzeit merken:

- Bereits besuchte XY-Regionen.
- Ungefähr dort verbrachte musikalische Zeit.
- Tatsächlich beobachtete Wendungen beziehungsweise Materialkennungen.
- Kürzlich besuchte und länger nicht mehr besuchte Bereiche.
- Bereits gespielte Spielarten.

Noch wenig erkundete Regionen und Materialien zunehmend bevorzugen.

Häufig besuchte Regionen vorübergehend geringer gewichten.

Trotzdem musikalische Wiederkehr ermöglichen.

Das langfristige Ziel besteht darin, über eine längere RADIO-Sitzung möglichst die gesamte verfügbare musikalische Vielfalt zu erschließen.

Dabei nicht nur XY-Koordinaten zählen: Ein besuchter Materialanker ist nicht automatisch ein tatsächlich gespieltes Material. Die tatsächlich beobachteten musikalischen Zustände entsprechend unterscheiden.

Verhindern, dass RADIO dauerhaft zwischen wenigen Positionen pendelt oder ganze Bereiche systematisch vernachlässigt.

Keine erzwungene Materialauswahl innerhalb der musikalischen Engine.

Keine Garantie vortäuschen, dass jedes einzelne Material tatsächlich erklingen kann. RADIO soll jedoch aktiv auf möglichst umfassende Erkundung hinarbeiten.

## 7. UNRUHE

UNRUHE als eigenständige musikalische Dimension behandeln.

Nicht einfach an die Intensität koppeln.

UNRUHE soll sich beispielsweise:

- Über längere musikalische Abschnitte langsam aufbauen.
- Eine Zeit lang auf einem bestimmten Niveau bleiben.
- Behutsam zurückentwickeln.
- Gelegentlich unabhängig von der XY-Bewegung verändern.
- Auch über längere Zeit vollständig ruhig bleiben können.

Die vom Anwender eingestellte maximale UNRUHE strikt beachten. Beim RADIO-Start außerhalb einer eingestellten Grenze sanft in den erlaubten Bereich übergehen, ohne abrupten Parametersprung.

Keine unkontrollierten schnellen Z-Schwankungen.

## 8. Optionale Spielartwechsel

Zwei grundlegende Betriebsweisen vorsehen:

### Aktuelle Spielart beibehalten

RADIO bleibt ausschließlich in der gewählten Spielart.

Beispielsweise X-MAS über mehrere Stunden, ohne Wechsel zu anderen Spielarten.

Dies ist die Standardeinstellung.

### Zufällige Spielartwechsel erlauben

RADIO wechselt gelegentlich selbstständig zwischen den integrierten Spielarten.

Dabei nicht einfach immer wieder unabhängig zufällig auswählen.

Noch nicht gespielte Spielarten bevorzugen, sodass im längeren Betrieb möglichst alle elf integrierten Spielarten tatsächlich erkundet werden.

Bereits gespielte Spielarten erst nach ausreichender Abwechslung erneut bevorzugen.

Innerhalb einer Spielart ausreichend lange verweilen. Spielartwechsel sollen eher im Minutenbereich beziehungsweise nach mehreren vollständigen musikalischen Phrasen stattfinden, nicht alle paar Sekunden.

Musikalisch geeignete Übergangszeitpunkte anhand der vorhandenen Zustandsinformationen bevorzugen.

Die bestehende Spielartwechsel- und Morphing-Logik unverändert verwenden.

CUSTOM nicht automatisch in die zufällige Spielartrotation aufnehmen. Bei bewusst gewähltem CUSTOM und deaktivierten Spielartwechseln darf RADIO jedoch das vorhandene CUSTOM-Feld bedienen.

## 9. Geschwindigkeit und musikalische Zeit

RADIO soll sich grundsätzlich an der musikalischen Zeit des Hostprojekts orientieren.

Verweildauer und Bewegungsdauer vorzugsweise in Takten beziehungsweise musikalischen Zeiteinheiten planen.

Tempoänderungen berücksichtigen.

Auch bei langsamer Geschwindigkeit soll sich RADIO langfristig über das gesamte Feld bewegen können.

Bei schneller Geschwindigkeit dürfen interessante musikalische Gedanken nicht durch permanente hektische Bewegungen zerstört werden.

Geschwindigkeit und Verweildauer sind ausdrücklich zwei getrennte Eigenschaften:

- Geschwindigkeit bestimmt, wie schnell eine Position angefahren wird.
- Verweildauer bestimmt, wie lange RADIO der Musik an einer Position Zeit zur Entwicklung gibt.

Sinnvolle musikalische Wertebereiche und brauchbare Standardeinstellungen entwickeln.

Als Orientierung für den gemächlichen Betrieb sind beispielsweise längere Aufenthalte von 8 bis 32 Takten und gelegentlich deutlich längere Entwicklungen erwünscht. Keine starren, ständig wiederkehrenden Zeitintervalle.

## 10. GUI und Bedienung

Einen zusätzlichen kompakten Button in der Kopfzeile vorsehen:

**RADIO**

Mit passendem Radiosymbol, sofern gestalterisch sinnvoll.

Bevorzugte Position unmittelbar links neben dem Drum Sequencer.

Den tatsächlichen verfügbaren Platz anhand der aktuellen GUI prüfen.

Keine Verkleinerung des XY-Feldes, keine Verschiebung bestehender Instrumentenboxen, keine Änderung der bisherigen Kopfzeilentypografie oder anderer GUI-Bereiche.

Der RADIO-Button öffnet immer ein kleines separates Einstellungsfenster innerhalb der Pluginoberfläche, vergleichbar mit bestehenden Einstellungsfenstern.

Kein eigenständiges Windows-Fenster und keine Ersetzung der Hauptoberfläche.

### Inhalt des RADIO-Fensters

Vier kompakte Regler:

- **Geschwindigkeit:** langsam bis schnell
- **Verweildauer:** kurz bis lang
- **Maximale Intensität:** 0–100 %
- **Maximale UNRUHE:** 0–100 %

Zusätzlich ein Kontrollkästchen:

**Zufällige Spielartwechsel erlauben**

Unten eine deutlich erkennbare Schaltfläche:

**RADIO STARTEN**

Bei aktivem RADIO stattdessen:

**RADIO STOPPEN**

Sinnvolle Ausgangseinstellungen:

- Geschwindigkeit: 30 %
- Verweildauer: 65 %
- Maximale Intensität: 80 %
- Maximale UNRUHE: 25 %
- Zufällige Spielartwechsel: deaktiviert

Diese Werte sind Ausgangsvorschläge für einen musikalisch entspannten Betrieb. Die tatsächliche musikalische Skalierung sinnvoll ausgestalten.

Keine weiteren Regler oder Anzeigen ohne ausdrückliche Notwendigkeit.

### Bedienungsablauf

1. RADIO anklicken.
2. Einstellungen vornehmen.
3. RADIO STARTEN drücken.
4. Einstellungsfenster schließt sich automatisch.
5. RADIO-Button leuchtet grün.
6. STROMSCORE spielt selbstständig.
7. RADIO erneut anklicken.
8. Einstellungen während des Betriebs verändern oder RADIO STOPPEN drücken.
9. Einstellungsfenster schließt sich nach dem Stoppen.

RADIO soll auch bei geschlossenem Einstellungsfenster und geschlossenem Plugin-Editor weiterarbeiten, solange der Host die Wiedergabe verarbeitet.

Einstellungen mit dem DAW-Projekt speichern. Eine gespeicherte RADIO-Sitzung darf beim erneuten Laden des Projekts nicht unbeabsichtigt automatisch starten.

Helle und dunkle GUI berücksichtigen.

## 11. Manuelle Übernahme und Zusammenspiel mit vorhandenen Funktionen

Sobald der Anwender den XY-Punkt selbst greift oder UNRUHE bewusst manuell verändert, beendet sich RADIO unmittelbar.

Kein Positionssprung.

Kein Zurücksetzen der Spielart.

Kein musikalischer Neustart.

Der Anwender spielt einfach an der aktuellen musikalischen Position weiter.

Auch externe bewusste Steuerung über MIDI, DAW-Automation oder STROMSCHLAG LIVE darf nicht zu konkurrierenden Steuerbefehlen führen.

Eigene RADIO-Parameteränderungen dürfen nicht irrtümlich als manuelle Übernahme erkannt werden.

Die vorhandene FAHRT-Funktion und RADIO dürfen nicht gleichzeitig konkurrierend auf das XY-Feld zugreifen.

Bestehende Szenen- und Fahrteinstellungen niemals eigenmächtig löschen oder dauerhaft verändern. Bei einem Konflikt klare Bedienrückmeldung geben.

RADIO verwendet weiterhin den normalen DAW-Transport:

- PLAY startet beziehungsweise setzt die musikalische RADIO-Reise fort.
- STOP pausiert die automatische musikalische Bewegung.
- Erneutes PLAY setzt sie fort, sofern RADIO weiterhin aktiviert ist.
- RADIO STOPPEN beendet ausschließlich die automatische Steuerung.

RADIO darf nicht selbst den DAW-Transport starten oder stoppen.

MIDI-REC bleibt während RADIO uneingeschränkt verfügbar.

Der Anwender soll jederzeit eine interessante RADIO-Performance vollständig mitschneiden können, einschließlich sämtlicher autonomer XY-, UNRUHE- und Spielartwechsel.

## 12. Performance und Echtzeitsicherheit

Aufgrund der bisherigen Erfahrungen mit STROMSCORE hat dieser Punkt besondere Bedeutung.

RADIO ist als ressourcenschonende, eigenständige Steuerungsschicht zu entwickeln.

- Keine zusätzlichen musikalischen Planungsberechnungen im Audiothread.
- Keine vollständigen Katalogdurchsuchungen pro Audioblock.
- Keine Speicherallokationen oder blockierenden Locks im Audiothread.
- Keine Datei- oder Netzwerkoperationen.
- Kein Sprachmodell und keine externe KI-Anbindung.
- Keine permanente MIDI- oder Audioaufzeichnung.
- Keine zusätzliche Latenz.
- Keine Änderungen der bisherigen Audiopuffereinstellungen.
- Kein eigener konkurrierender Musikgenerator.

Vorhandene musikalische Zustandsinformationen möglichst über bereits etablierte, echtzeitsichere Schnittstellen lesen.

Die Zielplanung und das Erkundungsgedächtnis außerhalb des Audiothreads verwalten.

Parameteränderungen in angemessener, begrenzter Frequenz durchführen. Keine unnötige Flut von Parameter- und Host-Benachrichtigungen.

Einen separaten Zufallsgenerator für RADIO verwenden. Die deterministische musikalische Zufallsauswahl von STROMSCORE selbst darf dadurch nicht beeinflusst werden.

Bei ausgeschaltetem RADIO keine laufende Zielplanung und keine anwachsende Historie.

## 13. Bereits vereinbarte abschließende MIDI-GUI-Korrekturen

In demselben Entwicklungsauftrag zusätzlich die noch offenen kleinen Bedienungsverbesserungen aus 4.2 umsetzen:

- REC-Feld orange bei Aufnahmebereitschaft und laufender Aufnahme.
- Fertigen Mitschnitt grün kennzeichnen.
- Bei kurzem Klick auf einen vorhandenen Mitschnitt Sicherheitsabfrage vor Vorbereitung einer neuen Aufnahme anzeigen.
- Drag-and-drop-Export ohne Sicherheitsabfrage erhalten.
- Bei abgebrochener Sicherheitsabfrage den vorhandenen Mitschnitt vollständig erhalten.

Keine weiteren Änderungen an der funktionierenden Mitschnittlogik.

Zusätzlich gezielt überprüfen, ob individuell gespeicherte MIDI-/CC-Einstellungen, Tonumfangsaktivierungen, Tonumfangsgrenzen und Oktavlagen nach Projektladung und Versionswechsel korrekt wiederhergestellt werden.

Keine Änderung von Standardwerten und keine zusätzlichen Transpositionen.

## 14. Technische und musikalische Abnahme

Den praktisch bewährten Build 68df0d9 als Vergleichsreferenz verwenden.

Nachweisen:

- Musikalische MIDI-/CC-Ausgabe bei ausgeschaltetem RADIO identisch.
- Keine Änderung der Spielartdaten oder musikalischen Engine.
- Keine relevante zusätzliche Echtzeitbelastung bei deaktiviertem RADIO.
- Ressourcenschonender Betrieb bei aktiviertem RADIO.
- Keine zusätzliche problematische Startlast.
- Keine konkurrierenden Steuerungsbefehle.
- Unmittelbare manuelle Übernahme.
- Kein Positionssprung beim Beenden von RADIO.
- Korrektes Zusammenspiel mit REC und Take-Wiedergabe.
- Korrekte Speicherung der Einstellungen.
- Funktion auch bei geschlossenem Plugin-Editor.
- Korrektes Verhalten bei STOP/PLAY, Tempoänderungen und Positionssprüngen.
- Keine Konflikte mit vorhandenen SZENE-/FAHRT-Funktionen.

Zusätzlich tatsächliche längere RADIO-Simulationen beschleunigt durchführen.

Dabei insbesondere X-MAS, Morricone sowie eine Sitzung mit aktivierten Spielartwechseln untersuchen.

Nachweisen, dass:

- Kleine und große Bewegungen stattfinden.
- Ausreichend lange Verweilphasen entstehen.
- Unterschiedliche XY-Regionen tatsächlich erkundet werden.
- Nicht ständig dieselben Materialien und Regionen bevorzugt werden.
- Die erlaubten Intensitäts- und UNRUHE-Grenzen eingehalten werden.
- Bei Spielartrotation langfristig sämtliche integrierten Spielarten erreicht werden können.
- Die musikalische Engine währenddessen tatsächlich unterschiedliche Materialien ausgibt.

Nicht nur theoretische Zielkoordinaten dokumentieren, sondern auch tatsächlich beobachtete musikalische Zustände.

Den vollständigen bestehenden Testbestand erhalten und neue gezielte Regressionstests ergänzen.

Bereits vorhandene Prüfnachweise wiederverwenden, soweit sie weiterhin gültig sind. Keine unnötige Wiederholung allgemeiner musikalischer Untersuchungen.

## 15. Auslieferung

Die vollständige Erweiterung selbstständig implementieren, prüfen und als neuen Windows-x64-VST3-Build für STROMSCORE 4.2 DEV auf GitHub bereitstellen.

Einen direkten dauerhaften Downloadlink liefern.

Kurze deutsche Bedienungsanleitung und tatsächliche GUI-Screenshots beilegen.

Keine Zwischenabnahmen für einzelne Entwicklungsschritte.

Keine weiteren eigenmächtigen Funktionen.

Noch kein offizielles Release: Zunächst erfolgt eine praktische musikalische RADIO-Erprobung durch den Anwender.

Die veröffentlichte 4.1 bleibt unverändert.

Keine Homepage-Änderung.
Keine Aufnahme ins Gesamtbundle.
Keine Änderungen an main.

Nach Fertigstellung des DEV-Builds Entwicklungsstopp.

## Übergeordnetes Ziel

STROMSCORE RADIO soll kein hektischer Zufallsgenerator sein.

Es soll sich wie ein geduldiger, musikalisch neugieriger Improvisator verhalten, der die Möglichkeiten von STROMSCORE erkundet, musikalische Gedanken entstehen lässt, unterschiedliche Stimmungen miteinander verbindet und den Anwender immer wieder mit neuen musikalischen Entdeckungen überrascht.

Das bestehende Instrument bleibt musikalisch unverändert. RADIO lernt lediglich, es selbstständig zu spielen.
