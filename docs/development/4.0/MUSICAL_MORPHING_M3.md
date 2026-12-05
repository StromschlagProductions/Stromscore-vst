# M3 – Barry-Feld: schrittweise organische Erweiterung

## Verbindliche Grundlage

Der Anwender akzeptiert M1/M2 nach ihren erfolgreichen technischen Prüfungen als vorläufige Entwicklungsbasis. Eine separate praktische Hörabnahme von M2 wird zurückgestellt. **Dies ist keine musikalische Hörfreigabe von M2.** Die positiv gehörte Referenz bleibt `3c1ced0`; der geprüfte M2-Testbuild `1930d5d` wird zusätzlich vollständig unter `accepted/musical-morphing-1930d5d/` archiviert. Beide Referenzen bleiben unverändert. V9 und Rhythmuscache-Korrektur bleiben enthalten, V11 ausgeschlossen.

## Interne Schritte

1. Vorhandene Farbstimmenfamilie auf zeitlich deckungsgleiche Akkordfelder erweitern: Schluss-Terzumfärbung H10/H36, heller Add9-/Maj7-/♯11-Bereich. Nicht veränderte Felder und gemeinsame physische Töne erhalten. Keine unautorisierte Zwischenfarbe.
2. Vorhandene AUTO-Performer für passende Artikulations-/Texturentwicklungen im mittleren und intensiven Barry-Bereich verwenden. Kein zweiter Notenproduzent. Manuelle Eingriffe behalten Vorrang; neue reine Farbwege übernehmen nicht automatisch den Bass.
3. Normale Feldwege, Umkehr und Sprünge bei UNRUHE 0/50/100 gegen Nichtstun, M2 und die gehörten Referenzwege messen. Gute reguläre Wechsel erhalten. Erst nach substanzieller Abdeckung gemeinsamer Windows-DEV-Hörbuild.

Andere Stile und CUSTOM bleiben unverändert; keine Bedienelemente, zusätzlichen Wartefenster oder neue Materialerhaltung. Noch keine endgültige neue musikalische Qualitätsaussage ohne Anwenderhörtest.

## M3.1 – Feldbezogene Farbentwicklung

Die bestehende `colour_voice`-Operation trägt jetzt eine offline aus den tatsächlichen Quellen abgeleitete Slotmaske. Alle beteiligten Felder müssen denselben Grundton, Bass und dieselbe Dauer haben; unveränderte Felder werden nicht überschrieben. H10/H36 färbt ausschließlich die letzte Terz um. Hinzu kommen H03/H04 (None gegen große Septime, ausdrücklich nächste Lage statt erfundener Zwischencluster) und H04/H42 (♯11 hinzufügen/zurücknehmen). Dafür werden keine neuen Akkordtypen oder Katalogeinträge angelegt.

Die Zusatzangabe `guide_motion` unterscheidet schrittweise Führung, ausdrücklich zugelassene nächstliegende Farbtonbewegung und das Hinzufügen/Entfernen einer Farbe. Die vorhandene Stimmführung bleibt zuständig. Neue reine Farbwege reservieren keinen Bass; die frühere F1-Haltebassentscheidung bleibt allein für die gehörte Referenzfamilie erhalten. Bei einem tatsächlich anders strukturierten eintretenden Verlauf wird der vorhandene kontextuelle Harmonieeintritt benutzt; deckungsgleiche Felder behalten ihre Phase. Kein kopierter Slotindex.

35 Datenprüfungen, zwölf Tonarten für das tatsächliche Schlussfeld, drei neue Farbwege bei Z0/50/100 und Umkehr/Sprüngen/Blöcken64–1024 sowie Notenbilanz und manueller Bass bestehen. Die bisherigen vollständigen Prototypprüfungen bestehen weiterhin. **108 vollständige Referenz-/reguläre Kontrollströme einschließlich CC über zwölf Tonarten sind exakt gleich zum unabhängig erhaltenen M2-Renderer.** Nachweise unter `morph-m3/step1/`. Neue musikalische Qualität bleibt bis zur gemeinsamen Hörabnahme vorläufig.

## M3.2 – gemeinsame Texturinterpretation im bestehenden Performer

Drei wiederverwendbare Datenfamilien kombinieren vorhandene AUTO-Spielweisen: gehalten → Viertelbewegung; kreisende Viertel-/Achtelbegleitung; dramatische Puls-/Staccato-/Gate-Ausgestaltung. Die vorhandenen kanonischen **JB-R18, R14, R03 und R13** liefern vollständige zweitäktige Bewegungsfiguren. Es werden nur bereits importierte, metrisch passende bewegungsbezogene Quellen ohne eigene Basskomponente verwendet. Damit konkurriert kein zweiter kanonischer Bass mit dem ausgewählten Stock-Bass. Eine manuelle ARP-Änderung verändert den zugehörigen Bass nicht. Neue Ausgabeströme oder Rollen entstehen nicht.

Bass, Fläche und AR verwenden weiterhin ihre vorhandenen Performer, Notenlängen, Anschlagsstärken, metrischen Akzente, Instrumentenbereiche und Rollenkoordination. Die vorhandenen Aktivierungsschwellen werden nicht abgesenkt, Rollen nicht zwangseingeschaltet. Mit steigender Annäherung können Viertelbass, kurze Fläche und cirkelnde AR-Figuren eintreten; umgekehrt ziehen sie sich wieder zurück. Manuell gewählte Muster/Figuren/Tempi und gespeicherte ausdrückliche Interpretationen haben Vorrang. Bass-Follow AUS erhält seinen bisherigen Pfad. UNRUHE 95–100 behält die vorhandenen extremen Bass-/Flächenentscheidungen; kurze dissonante Akzente bleiben unverändert verfügbar.

Bei tatsächlich anderem harmonischem Verlauf verwendet der neue Texturweg den vorhandenen kontextuellen Eintritt. Gleiche Zeitfelder behalten ihre Phase; keine Slotindexübernahme und kein allgemeiner Neustart im ersten Feld. Bei stockbedingtem Wechsel des langen in den kurzen Verbraucher wird die alte gültige Stimme erst nach tatsächlich zugelassenen Zielnoten beendet. Zwei Rücknahmemarkierungen im vorhandenen Projektionszustand besitzen keine eigenen Noten oder Zeiten, verlängern keine Gate-Dauer und blockieren keine Materialwahl. Riss-Akzente zählen nicht als übernommener kurzer Akkord. Bei Harmonieänderung werden unpassende alte Flächentöne entfernt; nur passende gemeinsame Töne dürfen bis zur tatsächlichen Übernahme weiterklingen. Dasselbe Ownership-/Admission-System bleibt maßgeblich.

An exakt gemeinsamen Ankern darf eine neue kontextuelle Kante nicht aufgrund eines Float-Subtraktionsfehlers von einer Adresseinheit die alte Beziehung übernehmen. Der Gleichstand wird nur dort, mit `float::epsilon`, stabil behandelt. Das ist keine neue musikalische Bewegungsschwelle oder Haltezone; alte Beziehungen untereinander bleiben unverändert.

### Tatsächlich angebundene neue Nachbarschaften

Koordinaten in Prozent, gültig in beiden Richtungen bei 4/4. Die R-Zuordnung ist eine neue **konstruierte kompositorische Interpretation vorhandener Quellen**, kein historisch belegtes Notenbeispiel oder Filmmusikzitat.

| Beziehung | Feldweg | Inhalt |
|---|---|---|
| H10 ↔ H36 | 10/25 ↔ 35/30 | Schlussfeld-Terzumfärbung; erste vier + zwei Takte bleiben i/iv |
| H03 ↔ H04 | 80/20 ↔ 75/15 | None ↔ große Septime über gehaltenem Dur-Dreiklang |
| H04 ↔ H42 | 75/15 ↔ 85/20 | ♯11 gezielt hinzufügen/zurücknehmen, Maj7-Basis halten |
| H04 ↔ H06 | 75/15 ↔ 70/35 | ruhige Dur-Septime zur Quintbewegung, Bass-/Flächentextur |
| H03 ↔ H11 | 80/20 ↔ 80/30 | vertikale helle Pedalentwicklung |
| H07 ↔ H34 | 35/45 ↔ 30/50 | andere harmonische Folge, kontextueller Eintritt und kreisende Textur |
| H19 ↔ H20 | 15/55 ↔ 15/75 | phrygischer Verlauf, rhythmische Verdichtung beim vertikalen Spielen |
| H18 ↔ H13 | 25/55 ↔ 30/60 | offener Quintklang zur ausdrücklich gewählten chromatischen mM7-Zelle; keine vorzeitige Terz im Quintklang |
| H13 ↔ H14 | 30/60 ↔ 20/65 | Halbton-/Tritonusspannung und rhythmische Schichtentwicklung |
| H41 ↔ H40 | 20/80 ↔ 15/85 | schwere plagal/pedalbezogene Begleitung; H40 behält stabile Katalog-ID **1003** |
| H27 ↔ H45 | 90/65 ↔ 90/80 | intensive helle Quint-/Pedalbewegung; darüber bleiben H44/H46 regulär erreichbar |

Die vorherigen H01/H02- und H02/H07-Familien sowie der reguläre H10/H26-Kontrollweg bleiben enthalten. Insgesamt 14 deklarierte Beziehungen, davon 13 musikalisch interpretierende und eine bewusst reguläre. Keine neuen Harmonievorlagen, keine Änderungen an V9-Ankern oder Auswahlgewichten. Andere Stile und CUSTOM bleiben von der Anbindung ausgeschlossen.

## M3.3 – tatsächliche Musik, Feldabdeckung und Grenzen

Ein 101×101-Raster über das ganze XY-Feld wird bei UNRUHE 0/50/100 ausgewertet: die räumliche Zuständigkeit ist identisch. M2 erreicht **709 von 10.201 Punkten (6,95 %)** mit den zwei alten Familien; M3 erreicht **2.346 (23,00 %)** mit den erweiterten Familien. Dies ist eine gut dreifache räumliche Erweiterung, ausdrücklich keine musikalische Qualitätsquote. An **7.855 Punkten bleibt die reguläre Ausführung** zuständig. Neue geeignete Beziehungen verändern auch die räumliche Konkurrenz an einigen Rändern des alten Basskorridors (309 → 255 Rasterpunkte); die zentralen gehörten Referenzwege bleiben ereignisgleich. Es wird keine globale Morphingpflicht und keine lückenlose neue Harmonieinterpolation behauptet.

Die unabhängigen M2-/M3-Renderer liefern 108 alte Referenz-/reguläre Kontrollströme und 35 Kontrollströme anderer Profile exakt gleich einschließlich CC und Ereignisreihenfolge. Für elf neue Feldwege werden bei Z0/50/100 jeweils identische Zeitabläufe ohne Eingriff als kausale Gegenprobe gerendert. Autonomer Wechsel zählt nicht als gelungener Benutzereingriff. Pro Rolle werden Anschläge, klingende Zeit, längste Pause und konkrete erste Noten/Gates gespeichert; die erste Abweichung vom Nichtstun wird separat ausgewiesen.

Konkretes Beispiel, D/100 BPM/Z0: Add9-Lage **D62/A69/E76/F♯78**. Bei der Bewegung nach H04 endet E76 bei q36 und **C♯73** übernimmt. D/A/F♯ bleiben physisch liegen. Die erste weiche Lagenbewertung hatte C♯85 gewählt und damit einen unnötigen Neun-Halbton-Sprung erzeugt. Die deklarierte nächstliegende Farbtonführung wird deshalb nun durch die tatsächlich aktive Farbstimme und vorhandene `VoiceBinding` umgesetzt: gleicher Tonvorrat, aber die nächste zulässige Oktavlage. Das verändert ausschließlich die neue `nearest`-Familie, nicht die alte gehörte Halbtonfamilie. Die zusätzliche ♯11 von H42 erklingt im Beispiel als G♯80, während die vorherige Maj7-Basis weiterliegt. Die genaue Wirkung bei anderen Benutzerregistern bleibt durch Instrumentengrenzen bestimmt.

Bei den Texturwegen zeigen echte MIDI-Ereignisse die Übernahme durch kurze Fläche und kurzen Bass. Beispiel H04/H06 bei Z0: gegenüber dem identischen Nichtstun-Ablauf reagiert der Bass ab q23, die kurze Fläche ab q50 und AR ab q50,5. Diese Zeiten stammen aus dem langsam durchfahrenen Weg (8 Viertel warten, bis q64 fahren), nicht aus einer neuen festen Wartevorschrift. Ein schneller Sprung erreicht seine passende Ausgestaltung bereits am vorhandenen Wechseltermin; für eine sparse AR-Figur kann danach der nächste notierte Einsatz folgen. Der erste Bass-/Akkordeintritt wird nicht durch ein neues Morphingfenster verzögert.

Die 28 A/B-MIDI-Dateien enthalten je 32 Takte aus der tatsächlichen Engine-Ausgabe. **A ist der unveränderte technisch akzeptierte M2-Stand `1930d5d`, B M3.** Die Rohereignisse, SMF-Prüfsummen und Rücklese-/Notenbilanzen sind archiviert. Automatische Entwicklung bei anschließend festgehaltenem XY bleibt möglich; ein Morphingweg sperrt nicht dauerhaft dieselbe musikalische Identität. Besonders später im Hörbeispiel auftretende autonome Entwicklungen sind von der Eingriffswirkung zu unterscheiden.

[Anwendungen mit tatsächlichen Akkorden/Koordinaten](morph-m3/results/APPLICATIONS.json), [Messergebnisse](morph-m3/results/RESULTS.json), [MIDI-A/B](morph-m3/results/MIDI_AB.zip), [Rohereignisse](morph-m3/results/RAW.zip), [gesamte Feldkarte](morph-m3/results/FIELD_MAP.zip).

Keine pauschale Optimierung auf mehr Noten oder mehr aktive Rasterpunkte. Die praktische Spielbarkeit und die neue musikalische Balance müssen im gemeinsamen Windows-Hörbuild beurteilt werden. M4/andere Stile/CUSTOM-Morphing werden nicht vorweggenommen.

## Lokaler Abschluss und gemeinsamer Hörbuild

M3.1 ist separat als `d6fc569` gesichert. M3.2 einschließlich der tatsächlich nächstliegenden neuen Farbstimme ist als `303f158` gesichert. Die gemeinsamen Daten umfassen neun validierte Familien und vierzehn Anwendungen. 41 gezielte Authoring-Prüfungen bestehen. Der abschließende frische CMake-Build und alle **10 ausgewählten lokalen CTest-Gruppen** bestehen, ohne ausgelassene Tests. Darin enthalten sind 48 neue tatsächliche Prozessor-Live-/Export-Vergleiche mit APVTS-Fahrt, CC, Swing, Vordergrund EIN/AUS und zwölf Tonarten; zusätzlich 24 alte Morphing- und 48 Öffnungs-Prozessorfälle. Die Generatorprüfungen decken Umkehr/Sprünge, zwölf Tonarten, UNRUHE0/50/100, Blockgrößen64/128/512/1024, manuelle Eingriffe und physische Notenbilanz ab. Audioverarbeitung wird auf C++- und C-Heap-Allokationen geprüft. Dies ist der verlangte gezielte Zwischenstand, keine erneute vollständige Linux-/Sanitizer-Abnahme.

Prüfprotokolle und identifizierte Source-/Databäume: [lokale Nachweise](morph-m3/local/VERIFICATION.json). [Konkrete Hörwege](morph-m3/HOERANLEITUNG.txt). Der gemeinsame Windows-Meilenstein wird erst nach seinen tatsächlichen Prüfbelegen als bereitgestellt gemeldet. Das offizielle Release wird nicht angefasst.

Zusätzliche gezielte Transportdiagnose auf den neuen Feldwegen: 33 Fälle mit UNRUHE0/50/100, zwölf vertretenen Transpositionen, Swing und Vordergrundrollen. Sprünge q40→16, Rückkehr zur fortgeschrittenen Projektposition, erneuter Rücksprung und Stop/Fortsetzen liefern wiederholt identische Ereignisse, gültigen physischen Notenbesitz und vollständige Freigabe am Ende. Die Diagnose benutzt denselben ungepatchten öffentlichen Eingabetreiber und die fertige M3-Engine; Nachweise [hier](morph-m3/local/transport.json). Sie ersetzt keinen Studio-One-Hörtest.

Auch der **direkte** Gegenvergleich mit dem separat erhaltenen Renderer der musikalisch gehörten Referenz `3c1ced0` besteht: alle 108 alten Referenz-/regulären Kontrollströme über zwölf Tonarten stimmen exakt überein, einschließlich CC und Ereignisreihenfolge. Dies ist zusätzlich zum M2-Gegenvergleich geprüft und keine aus einer bloßen Codeannahme abgeleitete Aussage. [Einzelnachweise und Renderer-Prüfsummen](morph-m3/local/reference_3c1ced0.json).

## Geprüfter Windows-DEV-Meilenstein

Build-Commit **`67fa5c1`**, gemeinsamer Windows-x64-VST3-DEV-Testbuild nach M3.1/M3.2 und den Feld-/Musikstudien. Spätere Abschlusscommits ergänzen ausschließlich Nachweise und Dokumentation; Source-, Daten-, Test- und Workflowbäume entsprechen exakt diesem geprüften Build. Kein M4, keine andere Stil-/CUSTOM-Anbindung, kein offizielles Release und kein Tag.

- **52/52** gezielte Windows-CTest-Gruppen bestanden, **0 Fehler und 0 übersprungene Tests**. Die heruntergeladene XML-Datei wurde unabhängig geprüft, nicht nur die äußere Workflow-Anzeige.
- Tatsächliche bidirektionale LIVE-Prüfung mit zwei Plugininstanzen: **9/9 Gruppen**.
- **pluginval Strictness 8: SUCCESS**, keine Failure-Marker.
- Paketprüfer **7/7**, heruntergeladenes Installations-ZIP zusätzlich unabhängig auf CRC, Struktur, AMD64, Version4.0 und Prüfsumme geprüft.

[Windows-x64-VST3-DEV herunterladen](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47563846571/artifacts/15952053122). Datei `Stromscore-v4.0-DEV-67fa5c1-Windows-VST3.zip`.

SHA-256: `53aa0a2ba08e9e5cbe9c4476a651b31559b38349f808466eeaf8ed7126db6ef4`.

[Maschinenlesbarer Prüfbeleg](morph-m3/windows/VERIFICATION.json), [Workflow](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47563846571). Dies ist ein zeitlich befristetes GitHub-Actions-Artefakt, kein Release-Asset.

### Installieren und hören

Studio One schließen und die bisher verwendete `Stromscore.vst3` sichern. Das heruntergeladene Artefakt enthält das Installations-ZIP samt Prüfsumme; dieses entpacken und den gesamten Ordner `Stromscore.vst3` nach `C:\Program Files\Common Files\VST3\` kopieren. Danach Studio One neu starten beziehungsweise Plugins neu einlesen. DEV und offizielles Plugin verwenden dieselbe Pluginidentität; nicht zwei Kopien mit dieser Identität gleichzeitig in gescannten VST3-Ordnern ablegen. Das offizielle GitHub-Release4.0 wurde nicht verändert.

Für die Hörabnahme John Barry, AUTO für Fläche/Bass/AR, Follow EIN, DICHTE100, HARMONIE HALTEN AUS und WECHSEL nächster Schlag verwenden. Zunächst UNRUHE0; die [Höranleitung](morph-m3/HOERANLEITUNG.txt) nennt Referenzwege und alle neuen Koordinaten. Anschließend dieselben Wege bei UNRUHE50/100, umgekehrt und mit Sprüngen spielen. Hauptmelodie/Gegenstimme sind optional; die gelieferten A/B-Beispiele lassen sie aus, die tatsächlichen Prozessorprüfungen decken beide Zustände ab.

**Entwicklungsstopp für die praktische musikalische Hörabnahme dieses substanziell erweiterten Barry-Feldstands.** Die Erweiterung ist technisch geprüft, ihre musikalische Balance noch nicht durch den Anwender abgenommen. Außerhalb der dokumentierten Beziehungen sowie in anderen Taktarten bleiben reguläre Übergänge maßgeblich; eine vollständige neue Morphingabdeckung aller Barry-Vorlagen wird nicht behauptet.
