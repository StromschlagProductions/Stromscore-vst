# Musical Refinement I – Installation und Hörabnahme

## Installierbarer Windows-DEV-Stand

[Windows-x64-VST3-ZIP, Runtime 58791c6](windows/STROMSCORE-5.0-DEV-Refinement-I-58791c6-Windows-x64.zip)

ZIP entpacken und den **vollständigen Ordner `Stromscore.vst3`** bei geschlossener DAW in das verwendete VST3-Verzeichnis kopieren, beispielsweise `C:\Program Files\Common Files\VST3\`. Vorhandene Testinstanzen schließen und Studio One neu starten beziehungsweise Plugins neu einlesen. Nur die gewünschte Testkopie im Suchpfad verwenden. Anzeige: **5.0 DEV / 58791c6**. Kein offizielles Release und keine neue 4.x-Version.

SHA-256 des unveränderten CI-Installations-ZIPs:

`c453930d5193d60ff7b9b63407a003bb7f613a75205605a93f734839c1a267a8`

## A/B-Hördateien

[Sieben vollständige A/B-MIDI-Paare als ZIP](REFINEMENT_I_MIDI_AB.zip). A = 97f5f0f, B = 58791c6. Die Dateien stammen aus der tatsächlichen automatischen Prozessorproduktion. Keine erzwungenen Vorlagen und keine nachträglich komponierten Töne. Beide Dateien eines Paares mit denselben Instrumenten vergleichen und jeweils nur eine abspielen.

100 BPM, 4/4, D, 960 PPQ. Die Aufnahmen wurden in Samplezeit erstellt; die SMF-Umrechnung rundet auf den nächsten 960-PPQ-Tick (höchstens 15 Samples bei 48 kHz). Rohdaten bleiben samplegenau archiviert. Die Ereignisreihenfolge bleibt auch zwischen Kanälen erhalten. MIDI-Import kann die Kanäle auf getrennte Spuren verteilen. CC1/CC11 mit importieren; automatische zusätzliche DAW-CC-Automation für diesen Vergleich ausschalten.

| Kanal | Rolle |
| ---: | --- |
| 1 / 2 | Lange / kurze Fläche; RISS auf Kanal 2 |
| 3 / 4 | Langer / kurzer Bass |
| 5 / 6 / 7 | Arpeggio / Tupfer / fester Stich |
| 8 / 9 | Gegenstimme / Hauptmelodie |
| 10 | Drums; in diesen Aufnahmen nicht aktiviert |
| 11 | Piano |
| 12 / 13 / 14 | Horns / Trumpets / Low Brass |

Auf den Blechkanälen enthalten die Dateien auch die tatsächlichen technischen Keyswitches **C-2 bis F♯-2 (MIDI 0–6)**. Dafür passende Foundations-Zuordnungen verwenden. Bei einem anderen Patch die technischen Tasten korrekt zuordnen; als tief gespielte Musiknoten wären sie ein irreführender Hörvergleich. Die Library muss CC1 als Dynamik und CC11 als Expression auswerten. Bestätigte Tastenbelegung und noch nicht abschließend akustisch validiertes Verhalten überlappender Artikulationen bleiben zu unterscheiden.

## Konkrete Vergleiche

1. **01 Barry RISS, 32 Takte:** XY 20/20, UNRUHE 100 %. Lange Fläche und kurze Reibung gemeinsam hören. Die lange Fläche soll nicht bei jedem unabhängigen RISS verschwinden. Normale Lang-/Kurzflächenwechsel bleiben möglich.
2. **02 Neutral RISS, 32 Takte:** XY 80/60, UNRUHE 100 %. Die dissonante Geste muss ihre kurze vorgesehene Dauer ausspielen, statt im selben Augenblick zu verschwinden. Tonwahl und relative Velocity-Abstufungen sind erhalten.
3. **03 Neutral Long CC/Piano, 256 Takte:** XY/Z 50/50/50. Die Hornstimmen mit vollständigen CC-Verläufen vergleichen, besonders gehaltene Gedanken und Pausen. Keine neue dauerhafte Blechaktivität. Bei q64, also Takt 17, liegt außerdem der dokumentierte weite D7♭9-Klaviersatz; dessen Töne wurden bewusst nicht verändert. MIDI-Solo auf den Instrumentenspuren ist zur Beurteilung möglich; die Quelldatei bleibt das ursprüngliche volle Arrangement.
4. **04 Herrmann Low Brass, 64 Takte:** X35 %, Y2→98→2 %, UNRUHE 0 %. Auf die Ausdrucksentwicklung tatsächlich vorhandener langer Low-Brass-Töne achten. Ihre Noten und Artikulationen bleiben gleich. Eine CC-Kurve in einer Pause ist noch kein hörbarer Klang.
5. **05 Neutral Gegenstimme, 64 Takte:** Positionssprünge je Takt, Z50 %. Bei q24, Takt 7, ist der dokumentierte sofort wieder gelöschte GS-Ersatzanschlag entfernt. Die Korrektur erzeugt keine neue Pflichtantwort.
6. **06 Dark Synth Quellgate, 64 Takte:** X35 %, Y2→98→2 %, Z0. HM-MIDI 64 bei q216, Takt 55, folgt wieder dem vollständigen gültigen Quellgate bis q218 statt einem vorzeitigen Ende bei q217. Das ist keine neue Melodiefigur.
7. **07 Americana Übergabe, 64 Takte:** dieselbe vertikale Fahrt, Z50 %. Rund q234, Takt 59/Schlag 3, übernimmt ein gültiger Bass-/Pianokontext ohne vorgeschalteten Phantomanschlag. Dabei verändert sich auch die zugelassene vorhandene Pianofigur; diese Folgewirkung bitte im Gesamtklang bewerten.

## Freies Spielen in Studio One

Zusätzlich im Plugin alle verwendeten Instrumentengrenzen und die eigenen Oktaven beibehalten. AUTO und „Folgt Akkorden“ nutzen, Dichte 100 %, unbegrenzte Wiedergabe ohne Fahrt/Aufbau. Langsam und schnell durch das Feld fahren, UNRUHE 0/50/100 % vergleichen, STOP/PLAY an derselben Stelle, Rücksprung, Seek und Loop prüfen. CUSTOM/JAM und persönliche Morphing-Wege ebenfalls ausprobieren. Die Korrekturen führen keine zusätzlichen Haltesperren oder Wartezeiten ein.

Die Ausdrucksänderung betrifft lange Horn-/Low-Brass-Gedanken, keine pauschale Lautstärkeabsenkung. Die Lautstärkebalance hängt weiterhin von Patch und Kanaleinstellungen ab. Lange Ensemblebindungen und breite virtuelle Piano-Gesten bleiben als offen dokumentierte musikalische Entscheidungen erhalten. Besonders mitteilen, ob die neue lange Blechgestaltung natürlich wirkt und ob die beiden dokumentierten Americana-Folgewirkungen im Gesamtarrangement überzeugen.

Technische Prüfungen sind abgeschlossen; die tatsächliche akustische Abnahme mit den verwendeten Instrumenten erfolgt durch den Anwender. Bis dahin keine weitere Entwicklungsphase begonnen.
