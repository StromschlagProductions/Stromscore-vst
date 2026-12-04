# Windows-Hörtest: harmonische Reaktionsfähigkeit, Schritt 1

Produktstand **e407a07**, Version **4.0 DEV**. Getrennte Entwicklung auf
`develop/musical-responsiveness-step1`; kein Release, kein Tag. Das offizielle
Release wird nicht ersetzt. 
[Direkter Download des Windows-Artefakts](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47383667139/artifacts/15868626468).

35/35 Windows-Funktionstests,9/9 LIVE-Gruppen,7/7 Paketprüfer und pluginval8
bestanden. Das tatsächliche Downloadpaket wurde zurückgeladen und erneut auf
CRC, SHA256, Windows-x64-Identität und Version geprüft.

SHA256 des inneren Installations-ZIP:
`4d9fe39a744ab1ad659cd50aaab4250bf4815e7a5f3aa93938be774fb9d15a61`.
Das GitHub-DEV-Artefakt bleibt gemäß Workflow30Tage verfügbar.

## Installation in Studio One Pro 8

1. Studio One schließen und den bisherigen `Stromscore.vst3`-Ordner sichern.
2. GitHub-Artefakt herunterladen und entpacken. Das darin enthaltene
   `Stromscore-v4.0-DEV-e407a07-Windows-VST3.zip` ebenfalls entpacken.
3. Den **vollständigen Ordner** `Stromscore.vst3` nach
   `C:\Program Files\Common Files\VST3\` kopieren. Keine einzelne DLL herauslösen.
4. Studio One starten, gegebenenfalls Plugins neu einlesen. Routing und externe
   Instrumente wie bisher verwenden. Dies ist ein DEV-Hörtest mit derselben
   Plugin-Identität; die Sicherung ermöglicht die Rückkehr zur vorherigen Version.

## Reproduzierbarer Vergleich

- 4/4, D, 100 BPM, Dichte100, unbegrenzt ohne Fahrt/Aufbau, HARMONIE HALTEN AUS.
- Fläche/Bass/Arpeggio Auto, Follow EIN. Zunächst normale Stilauswahl,
  kein CUSTOM/JAM. Melodie/Legato/Motiv wie im bisherigen Anwenderfall EIN.
- Nacheinander John Barry und John Williams bei gleichen XYZ-Werten prüfen.
- Y=.80/Z=.50 halten. X zwischen .10 und .90 hin und zurück bewegen.
  Erst langsam, dann schneller. Die Messfahrt benötigt pro Richtung vier
  Viertelnoten; bei dieser sehr schnellen Fahrt dürfen neue Wünsche weiterhin
  lange Verläufe ablösen. Anschließend bewusst einige Takte an einer Stelle bleiben.
- WECHSEL zunächst Schlag. Zusätzlich Takt ausprobieren: eine neue Absicht soll
  am nächsten eingestellten Raster wirksam werden, ohne zusätzliche Warteebene.
- Mindestens **64 Takte = 2:33,6 Minuten** je Vergleich. Auf tatsächliche
  Oberklangfolgen und Bassbewegungen achten; mehr Wendungsnamen allein sind kein
  Beleg für musikalische Vielfalt. Gleicher Akkord darf sinnvoll weiterklingen.

Zum isolierten Hören der harmonischen Korrektur können HM/GS vorübergehend
stummgeschaltet werden; ihre Algorithmen wurden nicht verändert. Danach im
vollständigen Zusammenspiel prüfen. Auch gleiche XYZ-Positionen länger stehen
lassen: autonome Entwicklung soll weiterhin stattfinden.

## MIDI-Vergleiche

[24 MIDI-Hördateien](responsiveness-step1/results/MIDI_LISTENING.zip), aus der
wirklichen Engineausgabe: Barry/Williams, schnelle X-Fahrt, großer Sprung,
warm→bedrohlich, jeweils vorher/nur A/nur B/A+B. Gleiche Patches und Pegel auf
beiden Seiten verwenden. Die ZIP enthält Zuordnung und genaue Bedingungen.
Die Spuren enthalten keinen Klang und sind keine bekannten Filmmusikthemen.

Der automatische Stich steht nur in diesen Diagnose-MIDIs im Akkordmodus;
CC ist für die isolierte Notenauswertung AUS. Der Plugin-Standard und die
CC-Ausdrucksfunktion wurden nicht geändert. Tatsächlicher Live-/Exportbetrieb
mit CC ist zusätzlich technisch geprüft.

## Erwartung und Grenze

Gleiche Material-ID soll den laufenden Verlauf nicht mehr grundlos neu starten.
Ein neues Ziel kann musikalisch innerhalb seiner Folge anschließen. Es gibt
keinen erzwungenen Akkordwechsel und keine Zufallseinstiege. Stationäre Vorlagen,
verbindliche Bindungsfolgen und komplexe Klangobjekte behalten ihre musikalischen
Voraussetzungen. Insbesondere sehr schnelle Barry-Fahrten bleiben teilweise
beharrlich. Die musikalische Hörabnahme entscheidet über die Wirkung; es wurden
keine weiteren Motiv-, Bindungs- oder Profiländerungen vorweggenommen.

Vollständiger Bericht: [HARMONIC_RESPONSIVENESS_STEP1.md](HARMONIC_RESPONSIVENESS_STEP1.md).
