# Auftrag 09 – automatische musikalische Ausdrucksgestaltung

Basis `aa1c7d3` (Musik des Testbuilds `18e4438`), ausschließlich
`develop/stromscore-4.0`, **4.0 DEV**. Runtime-Commit `3d5cf2b`.
[Originalauftrag](auftrag09/REQUEST.md).

## Umsetzung

Die bisherige CC-Kurve aus globaler Y-Intensität und einer periodischen
Akkordphasenschwingung ist ersetzt. Es gibt weiterhin genau eine automatische
Ausdrucksausgabe, den bisherigen MIDI/CC-Schalter und dieselbe Konfiguration.
Keine neuen GUI-Elemente, Hostparameter, Harmonien oder Stilvorlagen.

`MusicalExpression.h` beschreibt einen aus wirklich zugelassenen Noten abgeleiteten
Ausdrucksgedanken und einen begrenzten Kanalverlauf. `ScoreEngine.h` verwendet
Gate-/Phrasenenden, Wiederkehr- und Variantenfenster, vorhandene freie Linienpläne
und Legato-Verbindungen. Gehaltene Harmonie, Bass/Pedale, melodische Gedanken und
kurze Figuren werden verschieden behandelt. Ein Gedanke erhält einen asymmetrischen
Anstieg, eine Entwicklung und gegebenenfalls ein Zurücknehmen; keinen Sinus, keine
Zufallskurve und keinen unabhängig laufenden Modulationszyklus. Pedale und gebundene
Klangträger bleiben deutlich statischer. Kurze Artikulationen erhalten keine
zusätzliche Binnenwelle; ihre vorhandene Anschlagsdynamik bleibt maßgeblich.

- **Dynamik** (Standard CC1): Klangenergie aus der tatsächlichen Anschlagsdynamik
  und dem Gedankenbogen. Intensität wirkt ergänzend, nicht als gemeinsame globale
  Lautstärkekurve. Ein kleiner harmonischer Farbhinweis nutzt die schon vorhandenen
  Akkordintervalle; er ändert keine Tonhöhe und ist keine neue Spannungsgrammatik.
- **Ausdruck** (Standard CC11): eigene Artikulations-/Phrasenkontur und die
  vorhandene Aufbau-/Endabschwächung. Keine Kopie der Dynamikkurve.
- **DICHTE**: kein Faktor der Ausdrucksamplitude. Ausgelassene Gedanken benötigen
  keine fiktiven CC-Verläufe; unverändert ausgeführte Kanalbeiträge behalten ihre
  Ausdruckswerte. Rollenwechsel werden über eine begrenzte Änderungsgeschwindigkeit
  zusammengeführt, statt einen globalen Lautstärkewert umzuschalten.

Eine Abtastung alle 120 PPQ-Ticks (acht Auswertungen pro Viertelnote) liegt zwischen
den bereits bestimmten musikalischen Ereignissen. Nur tatsächlich geänderte
Controllerwerte werden gesendet. Die Abtastung ruft keine zusätzlichen Notenplaner
auf. Die alte `templateOnset()`-Sonderbedingung für eingeschaltete CCs entfällt:
Controllerautomatik soll keine zusätzlichen musikalischen Einsätze auslösen.
Bei gleicher Ton-/Szenenkonfiguration ohne Aufbau sind die geprüften Notenströme
mit CC EIN/AUS identisch.

Geteilte MIDI-Kanäle besitzen einen zusammengeführten Verlauf; melodische Beiträge
haben dabei mehr Gewicht als Begleitung. Kein Rollenperformer schreibt eine
konkurrierende zweite CC-Kurve. Individueller Ausdruck je gleichzeitigem Instrument
ist auf demselben Kanal technisch nicht möglich.

## Konfiguration, Reset und Zustand

Frei zugewiesene Controller, 0 zum Deaktivieren einer Ausgabe, gleiche IDs mit
vorhandenem Ausdrucksvorrang, Kanalbereiche, Eingangszuordnung und Projektformat
bleiben zuständig. Normale CC-Werte werden in die bestehenden Bereiche abgebildet.
Die schon vorhandene explizite Szenenabschwächung kann Ausdruck unter dessen
Minimalwert führen, um eine tatsächliche Ein-/Ausblendung zu erhalten.

`PluginProcessor` merkt pro Instanz und Kanal die während der Aktivierung
zugewiesenen Controller. Auch nach einer Zuordnungs- oder Kanaländerung setzt
EIN→AUS alle diese Zuordnungen einmalig auf **127**, unabhängig von ihren Bereichen.
Keine fremden IDs, kein CC121, keine Änderung gespeicherter Bereiche. Danach keine
automatischen Ausdrucks-CCs. Der Reset funktioniert auch bei gestopptem Transport,
sobald der Host den nächsten Verarbeitungsaufruf ausführt. Neue Zuordnungen werden
beim Einschalten wieder regulär verwendet. Orangefarbener Button und Themes bleiben
unverändert; bestehende GUI-/Presetprüfungen sind bestanden.

Neue Zustände sind feste Wertfelder im vorhandenen Generator/Prozessor. Keine
neuen Callback-Allokationen, Dateioperationen, Sperren oder Hintergrundsysteme.
Export verwendet denselben Generator. CUSTOM und HARMONIE HALTEN erhalten die
bestehende Identität, während Ausdruck aus der tatsächlichen Aufführung entsteht.

## Korrigierter Swing-/Tupferbefund aus Auftrag 08

Eine kurze Echofigur konnte nominal schon beendet sein, obwohl ihr geswingtes
Note-on noch bevorstand. `prepareFigureEvent()` warf sie weg, wenn zufällig eine
Hostblockgrenze in dieses Zeitfenster fiel. Die ursprüngliche Figur und ihre
Tonwahl waren korrekt; es war ein Lebensdauerfehler des vorhandenen Plans.

Der Plan bleibt jetzt bis zu seinem **tatsächlich geswingten Ende** erhalten.
Der vollständige Vergleich in `BassTransitionProcessorTests.h` ist unverändert
streng: sämtliche Noten und Controller, kein Kanalfilter und keine Toleranzerhöhung.
Alle zwölf Fälle mit drei Tonarten, beiden Fahrtrichtungen und Swing EIN/AUS
bestehen im tatsächlichen Prozessor-/MIDI-Exportpfad.

Konkreter Nachweis, Dark Synth/C/100 BPM/40 Takte/Swing 60 %:

| Verarbeitung | Vorher | Jetzt |
|---|---:|---:|
| 480 Samples | 1.596 Ereignisse | 1.598 Ereignisse |
| 512 Samples | 1.598 Ereignisse | 1.598 Ereignisse |

Wiederhergestellt: Kanal 6, Note 115, Velocity 50 bei Tick 134976 und Note-off bei
Tick 135043. Jetzt vollständige Gleichheit. Kein zusätzlich komponierter Akzent.
Der historische Windows-Build bleibt unverändert; dafür wird kein nachträglich
bestandener CI-Lauf behauptet.

## Prüfung und hörbare Beispiele

**12/12 unterschiedliche gezielte Prüfgruppen bestanden**, darunter neue
Kern-/Prozessor-Ausdruckstests, bestehende CC-/GUI-/Presettests, CUSTOM, Stilzustand,
Dichte, Harmony Lock, Alternative/Zurück und der vollständige Bassübergangsvergleich.
Nach Ergänzung der Szenen-/Transportfälle wurde nur die betroffene Kerngruppe erneut
geprüft. Details: [QUALIFICATION.json](auftrag09/QUALIFICATION.json), beide JUnit-Berichte
im selben Verzeichnis.

Zusätzlich 16/16 bytegleiche CC-AUS-Referenzrenderings gegen `aa1c7d3`, jeweils
40 Takte, acht Stile, statisch und mit Fahrt. Der konkrete Fehlerfall wird separat
mit 480/512 Samples geprüft. Dynamik, Phrasen, Dichte, 128/1024 Samples, 3/8/5/8/7/8,
Stop/Neustart/Loop, Instrumentennotenbilanz und C/C++-Heapwächter sind gezielt erfasst.
Projektzustand, unabhängige Instanzen, Wertebereiche, geteilte Kanäle, geänderte und
gleiche Controller-IDs, Reset bei laufendem/gestopptem Transport, Wiedereinschalten
und tatsächliche Noten+CC-Live-/Exportgleichheit sind eingeschlossen.

[A/B-MIDI-Hörmaterial](auftrag09/EXPRESSION_09_MIDI_AB.zip): Neutral-Liegeklang,
Williams-Phrasen und Dark-Synth-Fahrt, jeweils 40 Takte bei 100 BPM, C, 4/4,
Swing 60 %, Analysebereiche ausdrücklich 0–127. **A** enthält die bisherigen,
**B** die neuen Ausdruckswerte, beide aus tatsächlich erzeugten Kernereignissen.
Neutral/Williams verwenden X45/Y75/Z20, manuell gehaltene Fläche/Bass und aktive
Hauptmelodie. Dark Synth verwendet X30/Y18/Z40 mit Fahrt nach X30/Y90 über32Takte,
automatische Begleitung und deaktivierte Hauptmelodie. In allen drei Beispielen
bleibt die Note-on-Zahl gleich (728/645/799).
Die sechs SMFs sind mit 960 PPQ zurückgelesen und auf Trackstruktur und
vollständige Note-on/off-Bilanz geprüft.

Beispiel Neutral-Liegeklang, neue tatsächliche CC-Bereiche:

| Rolle/Kanal | Dynamik CC1 | Ausdruck CC11 |
|---|---:|---:|
| Fläche/1 | 98–112 | 113–120 |
| Langbass/3 | 101–106 | 116–120 |
| Dialog/8 | 98–123 | 116–124 |
| Melodie/9 | 102–123 | 116–124 |

Zuvor hatten diese vier Kanäle identisch CC1 86–112 und konstant CC11 95.
Kein Optimierungsziel aus Controllerzahl oder Werteweite: Die Unterschiede folgen
jetzt ihren musikalischen Beiträgen. Reproduzierbar mit `tools/expression09_probe.cpp`
und `scripts/check_expression09.py` (separat gegen Basis- und aktuellen Source-Baum
kompilieren). Messdaten und Dateiprüfsummen: `auftrag09/EXAMPLES.json`.

## Grenzen und Hörabnahme

Dies ist eine begrenzte gemeinsame Ausdrucksgestaltung, keine Instrumenten-/Patch-
Erkennung oder vollständige Interpretation einer Orchesterpartitur. Bögen richten
sich nach vorhandenen Gedanken/Gates; keine neue Langphrasen- oder Spannungsgrammatik.
Controllerbereiche und Patchreaktionen bestimmen die hörbare Wirkung. Die neue
CC11-Funktion ist keine Lautheitsnormalisierung gegen die alte globale Y-Kurve;
ein A/B-Vergleich kann daher auch eine andere Klangbalance ergeben. Für die Abnahme
externe Instrumente verwenden, die die gewählten Controller tatsächlich auswerten.
Die endgültige musikalische Bewertung bleibt beim Anwender.

Keine vollständige Linux-/Windows-/Sanitizer-Abnahme, kein neues Installationspaket,
kein Release, kein Tag. Keine Implementierung von Auftrag 10.
