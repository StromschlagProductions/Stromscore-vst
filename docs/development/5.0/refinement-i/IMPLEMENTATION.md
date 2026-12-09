# STROMSCORE 5.0 – Musical Refinement I

9. Dezember 2026. Runtime und integrierter Windows-Build **58791c68c5ddad4661fc274915a7a9c880f9697b**, Branch `develop/musical-refinement-5.0`. Ausgangsruntime **97f5f0f**, Audit **525a8d2**. [Vollständiger Auftrag](AUFTRAG.md).

Die nachgewiesenen Ausgabefehler sind korrigiert. Lange Horn- und Low-Brass-Stimmen nutzen die vorhandene Ausdrucksplanung. Keine neuen Vorlagen, Auswahlgewichte, Instrumentengruppen oder GUI-Funktionen. Musikalische Bewertungen ohne akustischen Hörtest bleiben vorläufig.

## A01/A02 – unabhängiger RISS und sicherer Notenbesitz

Zwei verschiedene Ursachen wurden getrennt behoben:

1. Der Barry-Auto-Pfad behandelte den über KF ausgegebenen RISS wie einen normalen Kurzflächenwechsel und beendete dabei die gültige Langfläche. Die vorhandene Kennzeichnung der unabhängigen Geste nimmt ausschließlich diesen Anschlag von der normalen LF-Ablösung aus.
2. Die unmittelbar anschließende Akkordbereinigung beendete den absichtlich dissonanten RISS im selben Sample. Die Geste besitzt nun einen eigenen logischen Halteanspruch innerhalb der vorhandenen Notenverwaltung. Nur diese Ansprüche sind von der gewöhnlichen KF-Akkordbereinigung ausgenommen.

RISS und normale KF dürfen dieselbe physische Taste beanspruchen. Der gemeinsame MIDI-Besitz sendet genau einen physischen Anschlag und gibt die Taste erst frei, wenn der letzte gültige Anspruch endet. Kein zusätzlicher Ausgang, keine globale Mindestnotendauer, keine allgemeine Ausnahme von der harmonischen Prüfung.

Die ursprüngliche Ereignisreihenfolge bleibt erhalten. Eine zuerst versuchte reine Umordnung veränderte die Velocity bei gemeinsam beanspruchten Tasten und wurde verworfen. Unverändert sind Tonwahl, UNRUHE-Reaktion, Häufigkeit, Doppelstöße, Zusatzreibung und die Formel 67–105 mit den vorhandenen relativen Abschlägen. Im gezielten Neutral-Fall bei q2 bleiben MIDI 86/87/99, Velocities 105/105/97 und die vorgesehenen 240-Tick-Gates erhalten. Normale Lang-/Kurzflächenwechsel funktionieren weiterhin.

Ein unabhängiger RISS darf nicht als gerade gespielte harmonische Akkordlage in die folgende Stimmführung eingehen. Der Akkordgedächtniseintrag berücksichtigt deshalb die normalen Flächenansprüche. Im sprunghaften Barry-Fall `s1-p8-z1-seed23-b64-j0` ändern sich dadurch auch spätere **reguläre** KF-Voicings: 40 entfernte und 40 hinzugekommene Anschläge mit Velocities 74/80/84/90/94. Das sind keine geänderten RISS-Velocities. Harmonie-ID und Akkordslot bleiben identisch. Diese begründete Folgewirkung wird ausdrücklich nicht als bytegleich ausgegeben.

## A03 – sämtliche 44 übrigen Null-Gates verfolgt

Die 34 nativen Fehlerverläufe wurden in privaten, ausschließlich zur Diagnose kopierten Headern reproduziert. Ihre vollständigen Noten-/Zeit-/Velocity-Multimengen stimmen mit der tatsächlichen Prozessoraufnahme überein. Callstacks und Einzelfallzuordnung: [validation/a03](validation/a03/CLASSIFICATION.json).

| Nachgewiesene Ursache | Ereignisse | Korrektur |
| --- | ---: | --- |
| Ersatzanschlag vor aktueller Vordergrund-/Rollenvorbereitung | 24, GS 16/HM 8 | Rollen, Sequenzen und gültige Vordergrundpläne vor dem Ersatzanschlag aktualisieren; keine Ersatz-GS bei inzwischen gültigem Melodievorrang |
| Langer Bassfallback vor tatsächlich fälliger kurzer Bassfigur | 10 | Wirklich fälligen Quellanschlag zuerst zulassen; gemeinsame Dispatch-Identität verhindert Doppelanschlag |
| Alter Träger unmittelbar vor tatsächlich fälliger Pianoübernahme | 8, LB 6/AR 2 | Nur am tatsächlichen Eintritt die neue Zuständigkeit vor ihrem Ersatzträger ausführen |
| Unabhängige Sequenz-/Ereignisquelle nochmals durch normalen Morph-Revoicer bearbeitet | 2 | Quellenprüfung ihrem vorhandenen Verbraucher überlassen, auch ohne aktivierten harmonischen Schichtpfad |

Kein neuer Angriff, dessen Ablösung am selben Termin bereits feststeht. Gültige Quellnoten behalten ihre eigene Lebensdauer. Die Korrektur reserviert keine zukünftige Pianofigur vorsorglich: Fehlt am Wechseltermin ein geeigneter tatsächlicher Eintritt, bleibt der Fallback am selben Termin verfügbar. Führende Pausen werden nicht zu zusätzlichen Instrumentenlücken. Keine zusätzliche Latenz, kein neuer Scheduler, keine neue Haltesperre.

Nach dem ersten Komplettvergleich wurde die Umordnung enger gefasst. Außerhalb dieser Konflikte bleibt die historische Trägerreihenfolge erhalten. Drei zunächst sichtbare, nicht erforderliche Notenänderungen wurden dadurch vollständig zurückgenommen. Morphing-Familien und Materialauswahl bleiben bestehen.

### Kausal betroffene gültige Folgeereignisse

Die Fehlerkorrektur kann auch gültige Folgeereignisse verändern; ausschließlich Null-Gates zu zählen würde diese Wirkung verschweigen:

- Dark Synth, vertikale Fahrt, Z0: HM-MIDI 64 bei q216 wurde zuvor bei q217 beendet; jetzt endet die notierte Ereignisquelle bei q218. Diagonale Fahrt, Z0: GS-MIDI 70 bei q56 endet wieder bei q59 statt q57. Der unabhängige Quellverbraucher besitzt diese Gates. Keine nachträgliche Verlängerung von Null-Gates.
- Americana, vertikale Fahrt, Z0,5: Bei q234 folgen Piano OC-P01 und ein gültiger LB-D1-Träger anstelle der vorherigen OC-P07-Bassübernahme. Bei Z1 werden Teile der vorhandenen OC-P07-Figur wieder tatsächlich ausgeführt. Vollständige Ereignisse: jeweilige `differences.json.gz`. Private Ablationen zeigen: Die Unterschiede verschwinden beim Zurücknehmen der beiden tatsächlichen Ziel-/Schicht-Eintrittskorrekturen. Ein isoliertes Zurücknehmen des Stock-Fallbacks oder der Vordergrundvorbereitung erklärt sie nicht. Die Auswahlgewichte und Hand-Bassaufgaben wurden nicht geändert; die vorhandene Piano-Zulassung sieht den korrigierten tatsächlichen Schichtzustand. Diese Fälle sind ausdrücklich ausgewiesen.
- Weitere GS/HM-CC-Folgewirkungen folgen den korrigierten Gate-/Vordergrundfenstern. Kein eigenständiges neues Ausdrucksmodell für diese Rollen.

## B02 – Ausdruck langer Blechgedanken

Die tatsächliche Note trägt eine feste Kennzeichnung für die vorhandene Ausdrucksplanung: Horns/Low Brass, Artikulationsabsicht **Long**, tatsächlich zugelassene Dauer mindestens eine Viertelnote. Bereits gehaltene lange Ansprüche werden bei neuen Anschlägen desselben Instruments berücksichtigt. Ein gültiger gemeinsamer Ton erhält dadurch keinen künstlichen neuen Einschwingvorgang. Die bestehende Freigabe informiert das vorhandene Ausdrucksgedächtnis, wenn der letzte entsprechende Anspruch endet.

Verwendet werden die bisherigen Modelle für Grunddynamik, Phrasenrichtung, Zielpunkte und Artikulationsverlauf einschließlich realer Notenenden und harmonischer Umgebung. Keine periodische neue Standardwelle und kein obligatorischer Bogen pro Akkord. Piano, kurze Einwürfe und Trumpets werden nicht pauschal umklassifiziert. Sample-Swells bleiben aus. CC-Bereiche, Controllerzuordnung und Benutzersteuerung bleiben bestehen. Auf einem gemeinsam verwendeten MIDI-Kanal kann es weiterhin nur einen physischen CC-Zustand geben.

Konkrete vollständige Prozessorbeispiele, Kanalbereich 60–127:

| Natürlicher Verlauf | Vorher | Nachher |
| --- | --- | --- |
| Neutral, XY/Z 50/50/50, 256 Takte, Horns | CC1 konstant 87, CC11 konstant 127 | CC1 60–114, 55 verschiedene Werte; CC11 60–127, 68 verschiedene Werte |
| Herrmann, vertikale Fahrt, Z0, 64 Takte, Low Brass | CC1 konstant 87, CC11 konstant 127 | CC1 77–114, 38 verschiedene Werte; CC11 101–127, 18 verschiedene Werte |

Die Horn-55/64-Werte im kurzen Kernregressionstest sind ein anderer Prüfhorizont als die vollständigen 256 Takte. Vollständige [Hornkurven](cc/Neutral_Horns_256_Takte.png), [Low-Brass-Kurven](cc/Herrmann_LowBrass_64_Takte.png), [Messwerttabelle](cc/CC_COMPLETE_SUMMARY.csv) und sämtliche rohen CC-Verläufe liegen vor. Gehaltene CC-Werte in einer Notenpause sind kein klingender Dynamikbogen.

In allen 393 Aufnahmen bleiben die Note-on/off-Ereignisse der drei neuen Blechkanäle zeit-, ton- und velocitygleich. Eine zusätzliche natürliche STOP/PLAY-Prüfung bei nur noch 0,24 Vierteln Restdauer bestätigt den fortgesetzten Long-Anspruch; daraus ergab sich kein weiterer Korrekturbedarf.

## B01/D01 – Hände und Atem

[HAND_UND_ATEM.md](HAND_UND_ATEM.md) enthält den vollständigen musikalischen Entscheidungsstand.

Pianohände werden nach konkreter harmonischer Auflösung zusammen mit noch gehaltenen Noten geprüft. Reine Zuordnungsänderungen verschieben ausschließlich einen neu einsetzenden Ton zwischen Händen, sofern die vorhandene Griffweitenrichtlinie beider Hände eingehalten werden kann. Kein Ton, Zeitpunkt, Gate oder Velocity wird verändert. Die ursprüngliche Quellen-Bassaufgabe bleibt separat bestehen; eine neue Handetikette kann keinen zusätzlichen Bass verdrängen.

Der konkrete OC-P08-/D7♭9-Satz D1/D2/D3/A3/E♭4/F♯4/C5 besitzt weiterhin 22 Halbtöne rechte Hand. Er wird als weite virtuelle Orchesterklanggeste ausgewiesen, nicht automatisch beschnitten oder arpeggiert. Eine konkret ausgearbeitete engere Alternative würde die Oktavanordnung ändern und bleibt einer späteren musikalischen Entscheidung vorbehalten.

Die generische Hornbindung über sechs Takte ist hinsichtlich Ensembleliegen und Einzelspielerfassung mehrdeutig. Die mögliche Phrasenatemstelle q384 ist beschrieben. Keine eindeutig notierte Atemstelle wurde nachweislich fehlerhaft entfernt; deshalb kein neuer Atemschnitt. Eine akustische Solo-/Ensembleentscheidung bleibt offen. Keine globale Vier-Takt-Regel.

## F02 – LIVE

Der veraltete Produkttext `4.0 DEV` stammt jetzt aus derselben Buildversionsquelle wie das Plugin: **5.0 DEV**. LIVE-Protokollversion, Befehle und Kompatibilitätsregeln bleiben unverändert. Der tatsächliche Prozessor prüft den Produkttext; neun echte Windows-LIVE-Gruppen prüfen zwei unabhängige Instanzen, Parameter/GUI, CUSTOM, Alternative/Zurück, Ablehnungen, Wiederverbindung und Transport.

## Vollständiger Referenzvergleich

Alle **393** ursprünglichen öffentlichen Prozessor-Eingaben wurden wiederholt, ohne erzwungene Harmonie-/Katalog-/Satzindizes und ohne Solo als alleinigen Nachweis. **21.696 Takte**, elf Profile sowie drei tatsächlich gespeicherte CUSTOM-Felder mit/ohne JAM, statische Positionen, langsame horizontale/vertikale/diagonale Fahrten und Positionssprünge, UNRUHE 0/50/100 %. 4/4, D, 100 BPM, 48 kHz, Block 256, Dichte 100 %, alle Rollen und Orchestral Colours AUTO, Artikulationsautomatik mit 0-ms-Vorlauf, CC 60–127. Breite Referenzmatrix, keine exhaustive Parametervollprüfung.

- **393/393** vollständige beobachtete Harmonie-Snapshotfolgen exakt gleich: IDs, Akkordslots und harmonischer Kontext.
- **219/393** vollständige MIDI-/CC-CSV-Dateien bytegleich.
- **263/393** vollständige Notenereignisreihenfolgen exakt gleich; **285/393** je physischem MIDI-Kanal exakt gleich.
- **309/393** dieselben Note-on/off-Ereignisse mit identischen Zeitpunkten, Tonhöhen und Velocities. Die Differenz von 46 Fällen besteht ausschließlich in gleichzeitiger Reihenfolge verschiedener physischer Tasten; pro Taste bleibt die Ereignisfolge exakt. Davon betreffen 22 nur verschiedene Kanäle, 24 auch verschiedene Tasten desselben Kanals. Keine unbemerkte On/Off-Vertauschung einer Taste.
- **746 → 0 Null-Gates**: 702 in den durch RISS ausgelösten Flächenkonflikten (LF 449/KF 253) und die 44 einzeln verfolgten A03-Fälle. Keine neuen verwaisten, doppelten oder hängenden physischen Noten in dieser Matrix.

84 Fälle besitzen beabsichtigte Änderungen der Notenereignisse. Sie sind einschließlich regulärer Folgevoicings und Quellgates ausgewiesen, nicht als unverändert behauptet. Vollständige Ereignisse, Controllerverläufe, Prüfsummen und Einzeländerungen: [production-final](validation/production-final/RESULTS.json). Profilweise Ergebnisse: [PROFILE_COMPARISON.csv](validation/PROFILE_COMPARISON.csv). Keine Bewertung allein aus Notenzahl oder ausgeglichener Notenbilanz.

## Technische Prüfungen und Performance

- Lokaler Endstand: 12/12 gezielte Testgruppen einschließlich tatsächlichem Prozessor, Artikulationen, Colours/GUI/Export, Ownership, Bassübergängen, Rollenwiedereinstieg, Transport, Ausdruck/CC und LIVE. Ergänzter Kernregressionstest enthalten.
- ASan/UBSan einschließlich Leak-Prüfung: neuer Kernregressionstest auf finalem Source-Stand bestanden. Kein behaupteter vollständiger Sanitizerlauf sämtlicher historischer Tests.
- Windows: **92/92** DEV-Funktionstestgruppen, **9/9** echte LIVE-Gruppen, **pluginval Strictness 8 SUCCESS**, sieben Tests des Paketprüfers sowie Windows-x64-/Versions-/ZIP-/CRC-Prüfung bestanden. [Lauf 48352476777](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48352476777), Rohprotokolle dauerhaft unter [validation/windows](validation/windows/).
- Vorhandene Prozessor-Ownership-Prüfungen einschließlich C-/C++-Allokationswächtern bestanden. Neue Daten sind feste Flags/Arrays im vorhandenen Plan/Notenbestand; keine Dateioperation, Heap-Allokation oder blockierende Synchronisation im Audiopfad hinzugefügt.

408 Performance-Messungen: 102 gepaarte Kontexte, je zwei Wiederholungen und zwei Versionen, 44,1/48 kHz, 64/128 Samples, alle Profile plus CUSTOM, statisch und schnelle Fahrt, zusätzliche Z1-Stressfälle. Reihenfolge alterniert; währenddessen keine lokalen Compiler oder anderen Renderläufe. Tatsächlicher Prozessor, Thread-CPU- und Wandzeit, ohne MIDI-Dateiprotokollierung im gemessenen Block.

| CPU-Mikrosekunden, Median der jeweiligen Laufstatistiken | 97f5f0f | 58791c6 |
| --- | ---: | ---: |
| Mittelwert | 7,93 | 7,74 |
| Median | 4,88 | 4,78 |
| p95 | 9,32 | 9,22 |
| p99 | 43,26 | 39,24 |
| p99,9 | 157,28 | 144,18 |
| Maximum je Lauf, davon Median | 1.046,48 | 1.257,81 |
| Höchste beobachtete Thread-CPU-Zeit | 19.578,51 | 11.754,43 |
| Höchste beobachtete Wandzeit | 27.108,36 | 11.756,04 |
| CPU-Budgetüberschreitungen über je 204 Läufe | 137 | 139 |
| Wandzeit-Budgetüberschreitungen | 144 | 148 |

Die Tabellenperzentile sind **keine gepoolten Blockperzentile**. Einzelperzentile, Parameter, Spitzenzeitpunkte, Startlasten und Wiederholungen: [performance](validation/performance/SUMMARY.json). Budgets: 1.333/2.667 µs bei 48 kHz, 1.451/2.902 µs bei 44,1 kHz für 64/128 Samples. Seltene Linux-Spitzen und Startlasten treten in beiden Ständen auf, auch mit echter Thread-CPU-Arbeit; reine Scheduling-Verzögerung erklärt nicht alle Ausreißer. Die Stichprobe belegt keine belastbare Performanceverbesserung und keine harte Budgetgarantie. Die leicht unterschiedlichen Überschreitungszahlen werden nicht verschwiegen. Keine weitere spekulative Cache-/Performanceänderung in diesem Qualitätsauftrag.

## Sicherung und verbleibende Grenzen

Ein einziges integriertes endgültiges Paket, unveränderte CI-Binärdatei und SHA-256, liegt dauerhaft unter [windows](windows/). [Installation und Hörtest](HOERTEST.md). Die erste intern abgebrochene CI und verworfene Zwischenexperimente sind eindeutig als historisch gekennzeichnet und kein Endnachweis.

Weiter offen: praktische Klangabnahme mit den verwendeten Patches; konkrete Entscheidung über breite virtuelle Piano-Gesten und Solo-/Ensembleatem; C01–C03 zu Satzabdeckung/Motividentität; bekannte Startlasten, seltene Linux-Ausreißer und späterer Laptoptest. Keine neuen Vokabeln, Aktivitätsquoten, Sample-Swells, Tremolo-/Glissando-Rollen oder anderen Erweiterungen begonnen. Die unabhängige 4.x-Produktlinie und das offizielle Release sind unverändert.
