# Auftrag 12 – instrumentale CC-Ausdrucksgestaltung

Branch `develop/stromscore-4.0`, Basis `49cb06e`, qualifizierter Runtime-/Teststand `b64c6b4`. Version 4.0 DEV. Technischer Funktionsnachweis; die musikalische Hörabnahme erfolgt durch den Anwender.

## Nachgewiesene Ursachen und Korrektur

Der bisherige Grundwert enthielt direkt `.1 + .78 * energy`. Flächenanker wurden als `staticTone` behandelt. Vorläufige Akkordenden begrenzten den Ausdrucksgedanken; wiederholte Verlängerungen schwächten die Bewegung mit Faktor `.35` ab. Tatsächliche stationäre Produktionsrenderings und Ankerbefunde stehen unter [BASELINE_DIAGNOSIS.json](auftrag12/validation/BASELINE_DIAGNOSIS.json) und [ANCHOR_DIAGNOSIS.json](auftrag12/validation/ANCHOR_DIAGNOSIS.json).

`MusicalExpression.h` erhält keinen Energie-/XYZ-Eingang mehr und bildet auch Velocity nicht auf eine CC-Grunddynamik ab. Die Auswahl verwendet tatsächliche Spielweise, Dauer, vorhandene Phrasengrenzen und Kontur. Y bleibt kompositorisch wirksam, steuert aber keinen kontinuierlichen CC-Sockel. Ein anderer Noten-/Phrasenverlauf kann deshalb weiterhin andere Gesten ergeben.

Zwölf zeitnormalisierte Violin-, Viola- und Cellogesten aus der bereits abgeschlossenen Forschung sind in `data/expression/gestures.json` mit Quellenhash, Track, realer Dauer, gemessenen CC1/CC11-Punkten und Notengates ohne Tonhöhen hinterlegt. Validierte Daten erzeugen `ExpressionGestures.generated.h`; keine Dateioperationen, Validierung oder Allokation im Audiothread. Keine neue Grundlagenrecherche und kein fremdes Notenmaterial.

## Messwerte und eigene Modellregeln

Die drei zitierten Violinenbewegungen sind tatsächlich 0→47 in 10,692635s, 47→17 in 8,482118s und 55→96 in 2,580424s. Weitere Vorlagen liefern mehrteilige Bratschen- und Cellobögen, tatsächlichen Ansatz, Rücknahme und stabilen Tonkörper. [Referenzkurven mit Notengates](auftrag12/validation/MEASURED_GESTURE_BASIS.pdf).

Die Rohmessungen bleiben von der Umsetzung unterscheidbar: Vereinfachung der Stützpunkte, begrenzte weiche Hermite-Interpolation, zeitliche Anpassung an den vorhandenen Gedanken, Auswahlregeln und kontinuierliche Legato-Verknüpfung sind **eigene Modellannahmen**. Der belegte Originalverlauf ist keine universelle Library-Regel. Insbesondere enthält der erste langsame CC1-Anstieg im CC11-Verlauf eine Quellenpause mit Neuansatz. Diese Pause wird nicht auf eine durchklingende Fläche übertragen. Für diesen Referenzfall dient der gemessene stabile CC11-Tonkörper; ein wirklicher Neuansatz verwendet die getrennte Ansatzgeste 12007. Fehlende CC11-Daten werden nicht erfunden.

Notenansatz/-ende und musikalische Phrase sind getrennt. Lange neue Töne können einen gemessenen CC11-Ansatz besitzen, getrennte längere Töne vor dem bekannten Ende eine Rücknahme. Durchgebundene Flächen und wechselnde Akkordmitglieder starten keine globale Neueinblendung. Die vorhandene Dispatch-Identität erkennt unmittelbar anschließende LF-Noten ohne neuen Zeitgeber. Eine laufende Geste wird bei einer Phrasenverlängerung nicht gestaucht oder fortlaufend abgeschwächt. Am Ende wird ein neuer geeigneter gemessener Bewegungstyp gewählt. Bereits ausgeschöpfte Crescendoziele führen zu einem höheren erreichbaren Referenzziel oder einer Rücknahme, statt zu einer beliebigen Mindestschwankung.

Flächenanker sind keine Ausdruckssperre. Explizite Pedale dürfen stabil bleiben. Kurze Spielweisen behalten ihre Anschlagsdynamik ohne künstliche Anschweller pro Schlag. Unterschiedliche Rollen/Phrasen erhalten unterschiedliche Gesten; geteilte MIDI-Kanäle behalten ihre bestehende Zusammenführung. Kanalbereiche, Controllerzuordnung, Ein-/Austrittslogik und einmaliger Abschaltreset bleiben erhalten.

## Tatsächliche stationäre Engine-Ausgabe

Zehn A/B-Paare mit je 32 Takten, 100 BPM, 4/4, stationärem XYZ, unbegrenztem Betrieb ohne Szene/Aufbau/Fahrt/Abschlussblende. [Vollständige CC-Kurven samt Note-ons/-offs](auftrag12/validation/ENGINE_STATIONARY_CURVES.pdf), [ausgewählte Geste, Grund und Zeitfenster](auftrag12/validation/GESTURE_TIMELINES.json), [einzelne Notengates und CC-Verläufe](auftrag12/validation/STATIONARY_PROOF.json), [MIDI-Hörvergleich](auftrag12/validation/EXPRESSION12_MIDI_AB.zip).

Beispiel Neutral, XYZ 0,30/0,35/0,20, lange Fläche, CC-Bereiche 60–127. Controllerwerte an 0/10/25/50/75/98 Prozent des tatsächlichen Gestenfensters:

| Zeit in Sekunden | Referenz / Entscheidung | CC1 | CC11 |
|---|---|---|---|
| 0–19,2 | 12001, erster steigender Gedanke | 60,74,79,80,80,85 | 101,127,127,127,127,127 |
| 19,2–38,4 | 12003, höheres erreichbares Ziel | 85,85,88,104,108,111 | 127,127,127,127,127,127 |
| 38,4–57,6 | 12002, Rücknahme nach ausgeschöpftem Anstieg | 111,108,104,98,85,70 | 127,127,127,127,127,98 |
| 57,6–76,8 | 12004, mehrteilige Fortführung | 69,71,66,81,91,109 | 95,98,103,111,119,126 |

Der erste reale Neuansatz nutzt 12007 über 0–0,45s. Die spätere CC11-Verbindung zum Tonkörper ist eine eigene Legato-Überleitung, keine behauptete Quellenmessung. Keine neue Einblendung bei jedem Akkord. Hohe Neutral-/Herrmann-Ankerfälle verwenden unter anderem 12004→12005→12006→12004. Williams verwendet bei niedriger Position 12001→12003→12002→12001. Alle Fenster und Gründe sind im vollständigen Trace nachlesbar.

Abschnitte mit konstantem CC11 sind musikalisch möglich, während CC1 die Bewegung trägt. Echte Pedale und kurze Artikulationen können beide stabil bleiben. Es gibt keine Mindestvarianz oder Aktivitätsquote. Einzelnoten-Mediane sind deshalb kein Abnahmekriterium.

## GUI

Custom-ZURÜCK sitzt rechts auf derselben Oberkante wie FELD ENTFERNEN/SPEICHERN/LADEN, 140×34, schmaler und ausschließlich nach unten höher. Orange Schrift, neutraler Hintergrund. Echter Maus-/Dropdown-/Dragtest in beiden Themes und Skalierungen bestanden; [Bilder und Nachweise](auftrag12/validation/gui). Keine andere Builderänderung.

## Gezielte technische Prüfung

- 8/8 gezielte lokale CTests: Ausdruck, Referenzdaten, Prozessor-Ownership, State, Custom, Bassübergänge, Expression und CC.
- Nativer GUI-Test bestanden, einschließlich Kanalmenüs, Zustandswiederherstellung, Custom-Drag und ZURÜCK.
- 9/9 echte bidirektionale LIVE-Gruppen mit zwei Prozessorinstanzen bestanden; Schnittstelle unverändert.
- 32/32 vollständige Engine-Notenvergleiche zu 49cb06e bytegleich; acht Stile, stationär/dynamisch und unterschiedliche Kontexte. Noten und CC musikalisch blockgrößenidentisch; vorhandene einzelne Sample-Rundungen separat gegen den Ausgangsstand bestätigt.
- Weitere 48/48 Notenvergleiche: Neutral/Williams × zwölf Tonarten × 70/140 BPM. Zehn vollständige stationäre A/B-MIDI-Paare mit identischen Noten/Velocity/Dauern.
- Kernprüfungen einschließlich Legato/Verlängerung, tatsächlichen Enden, Pedalen/Ankern, kurzen Spielweisen, Bereichen, geteilten Kanälen, Dichte, Fahrt, 3/8, 5/8, 7/8, Seek/Loop und Allokationswächter bestanden.

Originalprotokolle und JSON/XML unter `auftrag12/validation`. Kein kompletter Linux-/Sanitizer-Zyklus. Windows-Build **e68c412**, Lauf **46985410299** vollständig erfolgreich: **30/30** gezielte CTests (275,31s), **9/9** echte LIVE-Gruppen, **pluginval Strictness8 SUCCESS**, **7/7** Paketprüfer-Tests sowie ZIP-/CRC-/x64-/Versionsprüfung. Nativer GUI-Test beider Themes/Skalierungen94,10s. Produkt/Testdateien exakt wie b64c6b4. [Download und Installation](TESTBUILD_12.md), [maschinenlesbarer Abschluss](auftrag12/validation/WINDOWS_RESULT.json), [vollständiges Windows-Protokoll](auftrag12/validation/WINDOWS_LOG.txt). Upload über API bestätigt; zusätzlicher Cloud-Rückdownload durch Artefaktspeicher blockiert, keine lokale Zweitprüfung behauptet.

## Grenzen und Hörabnahme

Der Generator kennt keinen extern geladenen Patch, seine Sample-Hüllkurven oder reale CC-Wirkung. CC1/CC11 müssen zum Instrument passen. Ein Kanal besitzt einen gemeinsamen Faderverlauf, keine unabhängige Bogensteuerung für jedes Akkordmitglied. Bestehende Phrasengrenzen werden wiederverwendet; keine neue Langformgrammatik. Bei kaltem Seek bleibt fehlende musikalische Vorgeschichte eine bestehende Grenze.

Harmonie, Vokabular, Noten, Velocity, Dauern, Dichte, Materialentwicklung, Custom-Identitäten/-Geometrie und LIVE wurden nicht erweitert. Die Daten belegen bewegte, quellenbezogene Ausdrucksverläufe bei stationärem XYZ, aber noch keine erfolgreiche musikalische Anwenderabnahme. Keine weiteren Funktionen; nach dem Windows-Testbuild Entwicklungsstopp.

## Anwenderabnahme vor Auftrag 13

Der Anwender hat die Ausdrucksautomatik aus Auftrag12 ausdrücklich positiv beurteilt: Sie funktioniert grundsätzlich wie gewünscht. Der Standf7ab04f/Windows e68c412 ist damit musikalisch akzeptierte Grundlage. Keine weitere Ausdrucksoptimierung in Auftrag13.
