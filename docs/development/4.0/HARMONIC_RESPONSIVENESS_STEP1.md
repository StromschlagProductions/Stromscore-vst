# Harmonische Reaktionsfähigkeit – Schritt 1

Stand der Umsetzung: 4.12.2026. Entwicklung auf einem getrennten Branch;
Release 4.0, Tags und regulärer Releasezweig bleiben unverändert.

## Zwei getrennte Korrekturen

**A – gleiche Auswahl bedeutet keine neue Aufführung.** `Generator::maybeSwitch()`
beendet eine gewöhnliche Neuauswahl ohne Neustart, wenn `interpretationPick()`
noch dieselbe Wendung liefert. Ursprung, Eintrittsindex und laufende Entwicklung
bleiben bestehen. Der reguläre autonome Periodenabschluss in `ensurePhrase()`
und der vollständige Zyklusabschluss unabhängiger Quellen bleiben ausdrücklich
zulässig. Ebenso bleiben bewusste Neustarts und ALTERNATIVE eigene Vorgänge.
A ist separat in `ba1a059` gesichert.

**B – Anschluss über ein musikalisch etabliertes Feld.** Die bestehende
Auswahl bestimmt weiterhin zuerst die neue Wendung. Erst danach wird ihr
Eintritt entschieden, ohne Kandidaten, Gewichte, XYZ-Anker oder Profile zu ändern.

- Referenz ist der harmonische Zustand **unmittelbar vor** dem Wechseltermin.
  Ein am selben Termin erst vorgesehener Folgeakkord der alten Wendung ist noch
  kein aufgeführter Anschluss. Diese Unterscheidung ist an Akkordgrenzen wichtig.
- Haben die beiden Folgen dieselbe eröffnende Grundton- und Bassbasis, kann die
  neue Folge an einem Feld derselben Grundtonfunktion und desselben expliziten
  beziehungsweise effektiven Basstons anknüpfen. Der früheste solche Anschluss
  der Zielvorlage wird verwendet. Akkordfarbe und Tonklassen stammen vollständig
  aus der **neuen** Vorlage: Dur/Moll-Umfärbung wird hier nicht unterdrückt.
- Die bereits verbrachte Zeit in diesem Feld wird bis zu dessen nächstem
  kontrastierenden Nachfolger angerechnet. Benachbarte gleichartige Felder
  werden berücksichtigt; funktionale Zwischenharmonien werden nicht als
  fortgesetzter Liegeklang gezählt. Ungehörte kontrastierende Nachfolger
  erhalten ihre eigenen Dauern.
- Der Zielindex wird aus dem harmonischen Anschluss ermittelt; er ist keine
  Kopie des alten Slotindex. Der vorhandene `chordBase` und `wendungTime` bilden
  den Eintritt ab. Keine zusätzliche Uhr, Warteschicht oder Stabilisierung.
- Eine neue eröffnende Grundton-/Bassbasis, ein fehlender Anschluss oder ein
  funktionaler Zwischenakkord führen zum regulären Anfang der Zielvorlage.
  Ein Benutzereingriff wird dadurch nicht über sein WECHSEL-Raster hinaus
  aufgeschoben. Ein anderer Akkord wird nicht als Selbstzweck erzwungen.
- Verfasste verbindliche Oberstimmenbindungen, unabhängige Pedalquellen sowie
  gestufte oder mehrkomponentige Klangobjekte behalten ihren vollständigen
  Einstieg. Deren Aufbau wird nicht durch einen unvollständigen Quereinstieg
  übersprungen.

`composition::harmonicFieldEntry()` ist eine kleine zustandslose Entscheidung
auf der vorhandenen `ChordTimeline`. `harmonicEntranceOffset()` liefert ihr die
harmonischen Fakten. Die Eintrittshistorie speichert weiterhin den tatsächlichen
Übernahmezeitpunkt und zusätzlich den tatsächlich eintretenden Zielslot. Eine
Motivvorschau kann keine spätere Eintrittshistorie vorwegnehmen. CUSTOM behält
seine bisherige exakte Eintrittsregel; sein offener Einzelfall wird nicht behandelt.

## Bewusst erhalten

Keine Änderung an Harmoniekatalogen, Künstlergewichten, Voice-Leading-Verfahren,
Instrumentengrenzen, Motivkern, Melodieplanung, phasentreuen Sequencern oder
physischer Notenbindung. Die laufende Ausführung verwendet weiterhin die
bestehenden musikalischen Schutzprüfungen und Rollenkoordination. Die geänderte
Harmonie kann natürlich andere tatsächlich klingende Noten und dadurch andere
koordinierte Motiv-/Arpeggiofenster ergeben; eine bytegleiche dynamische
Musikausgabe wäre hier keine sinnvolle Forderung.

Statische autonome Entwicklung, HARMONIE HALTEN, explizite Benutzerakkorde und
CUSTOM sind getrennte Kontrollfälle. Keine Optimierung auf eine Slotquote.

## Vergleich und Hörmaterial

Reproduzierbare vierfache Serie: Ausgangsstand `2d03a89`, nur A, nur B, A+B.
Gleiches vorhandenes Messprogramm wie in der Ursachenanalyse. Acht Stile,
Seeds 0/7/23, je 64 Takte, 4/4, D, 100 BPM, Dichte 100, Melodie/Legato/Motiv EIN,
Auto/Follow, unbegrenzt ohne Fahrt/Aufbau/Halten. Eingaben werden vom Werkzeug
zeitgleich zugespielt. CC AUS; Stich für diesen Kernvergleich im Akkordmodus.

Die abschließenden Rohdaten, Einzelmesswerte, Kontrollprüfungen und MIDI-Dateien
stehen unter [responsiveness-step1](responsiveness-step1/README.md).
Die Ergebnisse der endgültigen Serie und der Windows-Prüfung werden vor der
Hörtestübergabe hier ergänzt. Dieser Zwischenstand behauptet noch keine
abgeschlossene Windows-Qualifikation.

## Verbleibende musikalische Grenzen

Dies ist keine allgemeine funktionale Harmoniegrammatik. Gleiche Grundton- und
Bassfunktion begründet einen Anschluss, nicht automatisch dieselbe emotionale
Wirkung. Stationäre Vorlagen bleiben stationär. Sehr rasche neue Wünsche können
weiterhin einen längeren Verlauf ablösen, bevor er alle Nachfolger ausspielt.
Insbesondere Barry enthält lange Anfangsfelder. Ein hörbarer Kontrast wird
nicht durch künstliche Akkordwechsel oder kürzere Katalogdauern erzwungen.

Die musikalische Bewertung erfolgt anschließend durch den Anwender in Studio
One. Motivgedächtnis, Bindungen und weitere Beharrungsmechanismen werden in
diesem Schritt nicht pauschal verändert.
