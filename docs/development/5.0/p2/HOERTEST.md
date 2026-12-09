# STROMSCORE 5.0 DEV P2 – Hörtest in Studio One

## Installation und Ausgangszustand

Studio One schließen. Das ZIP entpacken und den vollständigen Ordner `Stromscore.vst3` anstelle des bisherigen DEV-Plugins installieren, beispielsweise unter `C:\Program Files\Common Files\VST3`. Die Plugin-Identität bleibt gleich: P1 und P2 werden nicht parallel als unterschiedliche Plugins registriert. Vorherigen DEV-Ordner und Projekt bei Bedarf separat sichern. Dies ist kein offizielles Release; die unabhängige 4.x-Produktlinie wird nicht verändert.

Neue Instanzen haben die Artikulationsautomatik **ausgeschaltet**. Damit bleibt die bisherige P1-Ausgabe erhalten. Eine feste Artikulation wird dann im Instrument selbst eingestellt; STROMSCORE sendet hierfür keine Keyswitches.

## Drei Foundations-Instrumente vorbereiten

Auf der Seite **ORCHESTRAL COLOURS** die Palette und die gewünschten Blechgruppen aktivieren. In der DAW die tatsächlichen Abbey Road One Orchestral Foundations Horns, Trumpets bzw. Low Brass laden. Die voreingestellten STROMSCORE-Ausgänge sind Horns auf Kanal 12, Trumpets auf 13 und Low Brass auf 14. Bei eigener Kanalbelegung müssen DAW und Plugin übereinstimmen. Unterschiedliche umgeschaltete Patches benötigen voneinander unabhängige Zielkanäle.

Im jeweiligen Kasten **ARTIKULATIONEN** öffnen. Die mitgelieferten, vollständig veränderbaren Vorlagen haben dieselbe vom Anwender bestätigte Belegung:

| Funktion | Anzeige | Absolute MIDI-Note zur Kontrolle |
|---|---|---:|
| Long | C-2 | 0 |
| Short Staccatissimo | C♯-2 | 1 |
| Short Marcato | D-2 | 2 |
| Short Tenuto | D♯-2 | 3 |
| Swells Short | E-2 | 4 |
| Swells Medium | F-2 | 5 |
| Swells Long | F♯-2 | 6 |

Die Oberfläche verwendet diese Notennamen; die MIDI-Zahl steht zusätzlich im Tooltip. Andere Programme können Oktaven anders benennen. Entscheidend für die tatsächliche Taste ist die absolute MIDI-Nummer. C-2 ist hier ausdrücklich Note 0, C3 ist Note 60.

**Automatische Artikulationen** einschalten. Zunächst mit 0 ms Vorlauf testen. Keyswitches werden auch bei 0 ms vor dem zugehörigen musikalischen Note-on serialisiert. 30 ms Tastendauer und Velocity 96 sind technische Ausgangswerte, keine bestätigten Herstellervorgaben. Falls nötig nach der Patchprüfung anpassen. Alternativ kann die Taste bis zum nächsten Wechsel gehalten werden.

Die Hypothese „Gehaltene Noten bleiben unverändert“ ist für die drei Vorlagen voreingestellt. Das Umschaltverhalten ist **noch nicht akustisch vollständig geprüft**. Den Haken „Umschaltverhalten praktisch geprüft“ erst nach eigener Prüfung setzen. Er dokumentiert den Prüfstand und ersetzt keine technische Messung.

## Musikalisch prüfen

Alle elf Stile und CUSTOM bleiben verfügbar. Zum Einstieg eignen sich Neutral, Williams und Barry bei ruhiger bis mittlerer Intensität; anschließend dramatischere XYZ-Bereiche und alle drei Blechgruppen erkunden. Die musikalische Rollenplanung entscheidet weiterhin, ob und wann eine Blechgruppe sinnvoll spielt. Die Automatik erzwingt keine Einsätze. Die Hauptmelodie ist nicht erforderlich.

Auf getragene Hornblöcke und lyrische Hornrufe, abgesetzte Horn-/Low-Brass-Impulse sowie kurze Trompetenakzente achten. Die Technik entsteht aus der konkreten musikalischen Figur: Long, Tenuto, Staccatissimo und Marcato. Anschließend langsame und schnelle XY-Bewegungen, Richtungswechsel, UNRUHE, HARMONIE HALTEN und unterschiedliche DICHTE prüfen. Die bestehende Legato-Gegenstimme mit Thematic Horns bleibt unverändert.

Swells sind bereits einzeln zuweisbar. Ohne geprüfte Sampledauern werden sie noch **nicht automatisch** verwendet. Thematic Horns, Thematic Trumpets und Grand Brass haben keine geratenen eigenen Vorbelegungen; die Foundations-Vorlage nicht ungeprüft auf diese Patches übertragen.

## Vorlauf, Konflikte und Transport

Nach dem 0-ms-Test gegebenenfalls 5, 10 oder 20 ms Vorlauf vergleichen. Vorbereitete Noten nutzen die vorhandene Vorausschau; die Musik wird dafür nicht allgemein verzögert. Bei einem kalten Start oder spontanen Materialwechsel kann die Vergangenheit fehlen. Dann bleibt eine kompatible gesetzte Technik erhalten bzw. die feste P1-Grundtechnik wird unmittelbar etabliert. Der Status meldet den fehlenden Vorlauf. Die korrekte erste Artikulation bei einem Patch, das zwingend positiven Vorlauf benötigt, ist damit nicht garantiert. Bereits klingende musikalische Noten werden zur Umschaltung nicht abgeschnitten.

STOP/PLAY, Projektanfang, Seek, Loop, Mute/Solo und Kanalwechsel praktisch erproben. Auf ausklingende lange Noten, wiederholte identische Tonhöhen und den Beginn nach einem Positionssprung achten. Bei einem erkannten geteilten Kanal oder einer Kollision mit Keyswitch-Tasten verwendet die betreffende Gruppe die bisherige feste P1-Aufführung und zeigt den Konflikt an. Externe weitere Plugins auf demselben DAW-Ziel kann STROMSCORE nicht erkennen.

## Eigene Zuordnungen

Taste aus der Notenliste auswählen oder **Lernen** drücken und die gewünschte Taste spielen. Note C-2/MIDI 0 ist auch beim Lernen gültig. Die Lerntaste wird dabei nicht als Musik durchgeschleift. Namen und Zuordnungen lassen sich als `.strominstrument` speichern und wieder laden. **Vorlage** stellt die zugehörige Foundations-Vorlage wieder her, mit Auto AUS und ungeprüften Umschalteigenschaften. Projektzustände enthalten den tatsächlich verwendeten Snapshot; eigene Profiländerungen überschreiben andere Instanzen nicht.

Die akustische Abnahme erfolgt mit den installierten Instrumenten des Anwenders. Technische MIDI-, Export- und Sicherheitsprüfungen sind kein Ersatz für diesen Hörtest.

Die im MIDI-Export enthaltenen Keyswitches sind gewöhnliche MIDI-Noten. Beim nachträglichen Transponieren eines ganzen importierten Parts in der DAW diese technischen Tasten aussparen; STROMSCORE selbst transponiert sie nicht.
