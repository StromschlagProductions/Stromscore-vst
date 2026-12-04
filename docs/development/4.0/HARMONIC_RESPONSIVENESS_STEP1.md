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
Die endgültige Serie und die abgeschlossene Windows-Qualifikation sind unten
ausgewiesen. Produkt-/Testquellstand des Hörbuilds ist **e407a07**.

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

## Endgültige getrennte Messserie

1.080 neue 64-Takt-Renderings (360 je A/B/A+B) und 360 wiederverwendete
Ausgangsrenderings wurden paarweise ausgewertet. Alle Notenbilanzen sind
ausgeglichen. A verändert 54/360 MIDI-Streams gegenüber dem Ausgangsstand,
B 68/360, A+B 94/360. Der zusätzliche B-Effekt gegenüber A betrifft 68/360.
Eine Änderung ist hier kein Qualitätsziel, sondern eine überprüfte Abweichung.

Anteil Slot0 in Prozent; Median der drei Seeds, WECHSEL Schlag:

| Situation | Vorher | Nur A | Nur B | A+B | Unterschiedliche Akkorde vorher → A+B |
|---|---:|---:|---:|---:|---:|
| Barry, schnelle X-Fahrt | 98.83 | 98.83 | 90.23 | 89.84 | 7 → 10 |
| Williams, schnelle X-Fahrt | 93.75 | 93.75 | 71.88 | 71.88 | 5 → 12 |
| Barry, langsame Rechteckfahrt | 93.75 | 93.75 | 69.14 | 69.14 | 11 → 15 |
| Williams, langsame Rechteckfahrt | 83.98 | 83.98 | 69.14 | 68.75 | 13 → 18 |
| Barry, schnelle Rechteckfahrt | 100.00 | 100.00 | 85.94 | 85.94 | 8 → 14 |
| Williams, schnelle Rechteckfahrt | 96.09 | 96.09 | 87.89 | 87.89 | 8 → 14 |

Die X-Fahrt wechselt in vier Viertelnoten von X=.1 nach .9 und zurück;
Y=.8/Z=.5 bleiben konstant. Die langsame Rechteckfahrt benötigt 16 Viertelnoten
pro Seite, die schnelle vier. Slotanteile wurden im identischen 0,25-Viertelnoten-
Beobachtungsraster ermittelt. Es gibt keine gewünschte Zielquote im Generator.

### Statische Entwicklung und notwendige Abweichungen

B allein ist in **192/192** statischen Kontrollstreams bytegleich. A+B ist
in diesen 192 Fällen jeweils bytegleich zu A. A erhält **184/192** gegenüber
dem Ausgangsstand. In den übrigen acht Fällen wurde derselbe Neustartfehler
auch ohne XYZ-Bewegung ausgelöst. Die erste MIDI-Abweichung fällt jeweils
auf einen im Ausgangsstand tatsächlich protokollierten identischen Neustart.
`STATIC_CLOCK.json` und die Rohspuren weisen jeden Fall aus; die nachträglich
protokollierte Ausgangsversion erzeugt unverändert exakt ihre alten MIDI-Daten.

| Statischer Fall | Erste fehlerhafte Wiederwahl | Erste MIDI-Abweichung |
|---|---:|---:|
| `s4-r23-c0-g0-m0` | q66, ID50010 | 39.6s |
| `s0-r7-c9-g0-m0` | q97, ID1016 | 58.2s |
| `s0-r23-c9-g0-m0` | q97, ID1016 | 58.2s |
| `s1-r0-c9-g0-m0` | q33, ID30023 | 19.8s |
| `s1-r7-c9-g0-m0` | q1, ID30023 | 0.6s |
| `s2-r7-c9-g0-m0` | q1, ID70057 | 0.6s |
| `s4-r23-c101-g0-m0` | q66, ID50010 | 39.6s |
| `s7-r23-c103-g0-m0` | q129, ID2024 | 77.4s |

Der reguläre autonome Periodenabschluss bleibt bestehen. Eine fehlende neue
ID wird nicht zur dauerhaften Blockade autonomer Entwicklung gemacht.

### Konkrete tatsächlich klingende Beispiele

Alle Notenzahlen sind MIDI-Tasten, keine Oktavnamen der jeweiligen Library.
Tonart D, Seed0, schnelle X-Fahrt; Zeit in Viertelnoten ab Transportstart.

- **Barry, q28:** Vorher beginnt ID30037 erneut in Slot0, D-Dur, Fläche
  `[62,66,74,81]`, Bass `[50]`. Mit A+B erreicht dieselbe ID Slot1:
  C-Dur über D, Fläche `[60,67,76,84]`, Bass weiterhin `[50]`. Der charakteristische
  absteigende Oberklang über dem Pedal wird hörbar. Bei q29 folgt der neue
  Wunsch ID30045; er wird nicht künstlich bis zum Ende von ID30037 verzögert.
- **Williams, q20–23:** ID40029 beginnt bei q20 weiterhin mit D-Dur,
  `[62,69,78,86]`. Der vorausgehende D-Bezug zählt jetzt zur bereits
  durchlaufenen Anfangsfunktion. Bei q23 wird deshalb der nächste B-Dur-Klang
  (international Bb) mit `[58,70,77,86]` erreicht. Vorher verbleibt die Musik
  hier noch im Anfangsfeld. Bei q36 erreicht ID40016 bereits Slot1/F-Dur
  mit `[60,65,77,81]` statt erneut Slot0/D-Dur. Die Bassfiguren verwenden
  weiterhin ihre bisherigen Regeln; sie wurden nicht umkomponiert.

Vollständige Folgen samt Vorlageninhalt und Basstönen: `MUSICAL_EXAMPLES.json`.
Die 24 MIDI-Dateien sind sechs vergleichbare Situationen mit jeweils vier
Versionen: vorher, A, B, A+B. Für den ersten Hörvergleich reichen die jeweiligen
`Barry_X_Fahrt_before/AB` und `Williams_X_Fahrt_before/AB` aus.

### Wechselraster und ausdrückliche Neuorientierung

72 zusätzliche 64-Takt-Läufe prüfen Barry/Williams, drei Seeds, die drei
langsameren Raster und zwei große Eingriffe samt statischen Gegenläufen.
Die erste kausal abweichende Material-ID erscheint bei Taktwechsel nach1,5s,
bei zwei Takten nach3,9s, bei vier Takten nach8,7s – jeweils am nächsten
vorgesehenen Rasterpunkt der Anfrage bei q17,5, wie im Ausgangsstand.
Harmonische Farbe und tatsächlich neuer Akkord sind getrennt ausgewertet:
Eine neue ID muss keinen künstlich anderen Akkord erzwingen. `GRID_CONTROL.json`
enthält die Einzelwerte. Kleine und mittlere Schritte werden zusätzlich in
der Hauptserie mit ihren tatsächlichen Gegenläufen geprüft.

### Alle Stile und stilistische Grenzen

| Stil | Slot0 schnelle X-Fahrt vorher → A+B | Unterschiedliche Akkorde vorher → A+B |
|---|---:|---:|
| Neutral | 95.31% → 85.16% | 11 → 17 |
| John Barry | 98.83% → 89.84% | 7 → 10 |
| Bernard Herrmann | 92.97% → 80.08% | 14 → 17 |
| John Williams | 93.75% → 71.88% | 5 → 12 |
| Ennio Morricone | 95.31% → 95.31% | 5 → 5 |
| Dark Synth | 95.70% → 53.91% | 5 → 10 |
| Jerry Goldsmith | 95.70% → 92.58% | 13 → 14 |
| Pop/Rock | 95.31% → 65.62% | 6 → 11 |

Die Wirkung ist bewusst nicht stilübergreifend gleich. Morricones verbindliche
Oberstimmenfolgen werden beispielsweise nicht durch einen freien Quereinstieg
übersprungen. Goldsmiths zusammengesetzte Klangobjekte behalten ebenfalls
ihre Voraussetzungen. Barry hält bei der sehr schnellen X-Fahrt trotz der
Verbesserung noch rund90% Slot0; ohne ausdrücklich stationäre Quellen sind es
rund88% gegenüber vorher rund99%. Das verbleibt als musikalische Beharrung
und wird nicht durch Quoten oder wahllose Quereinstiege kaschiert. Die langsame
Fahrt verbessert sich deutlicher. Eine endgültige Aussage zur gewünschten
Dramaturgie und Stiltreue erfordert den Hörtest.

### Technische Prüfungen vor Windows-Abschluss

- Gezielter Kernprüfungslauf: alle acht Stile, zwölf Tonarten, 3/8,5/8,7/8,
  Swing, Blockpartitionen, Seek/Loop, sichere Notenbilanz und allokationsfreie
  Verarbeitung. Identische Auswahl bewahrt den Zeitursprung; bewusster
  Neustart und autonomer Periodenabschluss bleiben möglich.
- **12/12 tatsächliche Prozessorprüfungen** bestanden, darunter vier neue
  APVTS-/Fahrt-/Live-/Dateiexportfälle für Barry/Williams, gerader und
  geswingter Ablauf, Harmony Lock, Alternative, Zustände, Ownership,
  CUSTOM/JAM, Dichte, CC und Ausdruck. Keine C++-/C-Heap-Allokationen im
  überwachten Prozesspfad.
- **24/24 CUSTOM-Kontrollen** mit identischen MIDI-Ereignissen zum Ausgangsstand.
  Der offene konkrete CUSTOM-Fall wurde nicht geändert.
- **24/24 vollständige Kontrollspuren** aus dem endgültig committeten Produktstand
  e407a07 stimmen einschließlich Zustands- und MIDI-Daten exakt mit der
  Vergleichsserie überein.

Lokale Originalprotokolle: `responsiveness-step1/validation/local`.
Zusätzlich bestehen die gezielten lokalen Bestandsprüfungen **IndependentSequences**
und **MaterialHandovers** (2/2), einschließlich unabhängiger Phasen und
physischer Übergangsbindungen. Ein vollständiger Linux-/Sanitizer-Zyklus wurde
nicht erneut ausgelöst.
Windows-DEV-Workflow47383667139 hat den Produkt-/Testquellstand e407a07
erfolgreich geprüft. Keine musikalische Freigabe durch technische Tests vorwegnehmen.

## Abgeschlossener Windows-Hörbuild

[Windows-x64-VST3-DEV-Download](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47383667139/artifacts/15868626468)
· [Workflow](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47383667139)
· [Installation/Hörtest](TESTBUILD_HARMONIC_RESPONSIVENESS_STEP1.md).

**35/35 gezielte Windows-Tests**, **9/9 echte LIVE-Prüfgruppen**, **7/7 Paketprüfer**
und **pluginval Strictness 8 SUCCESS**. Keine übersprungenen Funktionstests.
Das hochgeladene Artefakt wurde tatsächlich zurückgeladen: äußere und innere
ZIP-CRC, bereitgestellte SHA256, PE-Identität Windows AMD64, VST3-Version4.0 und
DEV-Kennung im Binärbild geprüft. Der protokollierte Source-/Datenbaum entspricht
e407a07. Alle danach vorgenommenen Änderungen betreffen Dokumentation und
Nachweise. Die Release-Schritte wurden im Workflow übersprungen.

Inneres ZIP: `Stromscore-v4.0-DEV-e407a07-Windows-VST3.zip`.
SHA256: `4d9fe39a744ab1ad659cd50aaab4250bf4815e7a5f3aa93938be774fb9d15a61`.
Originale Testberichte, LIVE-Ergebnis, Paket-/pluginval-Protokolle, Prüfsummen,
Job-/Artefaktmetadaten: `responsiveness-step1/validation/windows/`.
GitHub bewahrt dieses DEV-Artefakt gemäß Workflow30Tage auf.

**Entwicklungsstopp zur musikalischen Hörabnahme.** Keine weitere Änderung an
Motivgedächtnis, Tonbindungen, Profilen oder dem offenen CUSTOM-Fall begonnen.
