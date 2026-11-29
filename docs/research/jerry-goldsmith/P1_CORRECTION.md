# Jerry Goldsmith P1 – gezielte Korrektur nach positiver Hörabnahme

Referenz: `6e49982`, Branch `develop/composition-core-prototype`. Die positive Studio-One-Hörabnahme ist in `docs/development/ACCEPTED_REFERENCE_6e49982.md` dokumentiert. Kein neues Vokabular, keine allgemeine Profilüberarbeitung. Die Korrektur ist anschließend erneut musikalisch abzuhören.

## Ursachen und Korrektur

### Ruhiger Bass

Die allgemeine Goldsmith-Bassschwelle liegt bereits bei null. Der Ausschluss lag in `Source/LayerAdapter.h::renderLayerHarmony`: Der Schichtpfad reserviert die Bassausgabe, unterbindet im Ruhemodus aber mit `!still` auch einen in der Harmonievorlage ausdrücklich vorgesehenen gehaltenen Bass. Ein generischer Bass darf diese reservierte Rolle nicht zusätzlich spielen. Dadurch entstand eine technische Lücke statt einer absichtlich basslosen Orchestration.

`LayerPolicy::quietBoundBass` erlaubt ausschließlich für Goldsmith den vorhandenen quellengebundenen Liegebass auch im Ruhemodus. `bassMode == 1` bleibt basslos; manuelle Muster, Follow AUS, Mute/Solo, Kanalteilung und vollständig ungeeignete Register behalten ihren Vorrang. Es wird keine neue Bassfigur ausgewählt und keine Mindestaktivität eingeführt. Der tatsächliche Ton kommt weiterhin aus dem vorhandenen Bass-/Pedalvertrag. Der gehaltene Notenanspruch wird rechtzeitig verlängert, ohne allein an Perioden- oder Phrasengrenzen neu anzuschlagen. Quellenwechsel, Tonänderungen, Stop und Ownership-Regeln gelten weiterhin.

Bei der Anwenderkonfiguration bedeutet Studio One C0–G3 **MIDI 24–67** (C3 = MIDI 60). Die Benutzeroktave −2 wird vor der gemeinsamen Registereignung berücksichtigt. Eine passende gesamte Quelle darf gemeinsam oktaviert werden; einzelne Töne werden nicht wahllos gefaltet. Ohne Bereichsbegrenzung kann ein ausgegebener tiefer Ton außerhalb des realen externen Patches liegen. MIDI-Ausgabe und Hörbarkeit dieses Patches sind unterschiedliche Nachweise.

### Tupfer

Drei zusammenwirkende Einschränkungen in `Source/SequenceAdapter.h`:

1. Eine Tupfergelegenheit wurde an einer festen Position **vier Viertel nach Beginn eines 64-Viertel-Fensters**, also nach einem Takt bei 4/4, geprüft und schon durch den erfolglosen Versuch verbraucht. Andere geeignete Akkorde innerhalb der folgenden 16 Takte blieben unberücksichtigt.
2. Sobald eine mehrtönige TU-Zelle vollständig gespeichert war, wurden andere mehrtönige Quellen grundsätzlich ausgeschlossen. Passte die gespeicherte Quelle nicht zur späteren Harmonie, blieben geeignete andere kanonische Zellen unerreichbar.
3. Der gemeinsame Leadpfad konnte einen unabhängigen, nicht aufnehmenden Tupferplan beim Vorbereiten einer HM-Figur verwerfen.

Goldsmith aktiviert nun `SequencePolicy::contextualEvents`: Prüfung an tatsächlichen Harmonieeintritten, unveränderte Originaleinsätze relativ zum Beginn der Figur, erneute Gelegenheit bei zunächst ungeeignetem Kontext. Das bestehende Zeitfenster bleibt **64 Viertel / 16 Takte**; erst ein tatsächlicher TU-Note-on verbraucht die Gelegenheit. Eine vor dem ersten Ton verworfene oder stummgeschaltete Planung verbraucht sie nicht. Mehrtönige Ergänzungen sind erst dann zulässig, wenn keine geeignete vollständige, angepasste oder fragmentierte Reprise des vorhandenen Materials passt. Sie ersetzen das unveränderliche gespeicherte Original nicht. HM darf diese unabhängige TU-Gelegenheit nicht pauschal löschen.

Keine Mindestquote, keine erhöhte Auswahlwahrscheinlichkeit, keine generische Ersatzfigur und keine Lockerung der Tonrechte. Quellen-/Slot-Autorisierung, Ganzfigurenregister, Monophonie, Dauergrenzen und aktuelle harmonische Nachprüfung bleiben maßgeblich. Die 15 registrierten Goldsmith-Tupferquellen bleiben unverändert. Frische Ergänzungen sind keine neu behaupteten, aus früheren Noten abgeleiteten Echos.

### Komponistenselektor

Sichtbare Reihenfolge: **Neutral → John Williams → John Barry → Jerry Goldsmith → Bernard Herrmann → Ennio Morricone → Dark Synth**. Die internen IDs bleiben 0/3/1/6/2/4/5 in dieser sichtbaren Reihenfolge. Die APVTS-Auswahlliste und ihr Wertebereich ändern sich nicht. Eine `juce::ParameterAttachment` bildet stabile Menü-IDs direkt auf die bisherigen Parameterwerte ab; eine normale ComboBoxAttachment würde dagegen die jetzt veränderten sichtbaren Positionen verwenden. Projekt-/Preset-Roundtrips und beide Looks werden geprüft. Keine zusätzlichen Bedienelemente.

## Messmethode und Nachweise

Die Dateien im Unterordner `P1_CORRECTION/` werden mit `scripts/audit_goldsmith_correction.py` aus unveränderten automatischen Produktionsläufen vor/nach der Korrektur erzeugt. Keine erzwungenen Katalogindizes. 48 kHz, 100 BPM, 4/4, D, Aufbau/Fahrt AUS, unbegrenzte Szeneneinstellung. Begrenzte Renderdauer ist nur der Messhorizont.

- Niedrige Intensität: X = 0/0,2/0,5/1; Y = 0/0,05/0,10/0,15/0,20/0,25/0,30; Z = 0/0,25/0,6/1; Variation 1/3/9; Abwechslung 0/0,5/1; Bassbereich AUS oder MIDI 24–67; Bassoktave −2. 2.016 gepaarte Läufe à acht Takte.
- TU: vollständiges 5×5×5-XYZ-Raster; Variation 1/3/9; TU-Bereich AUS oder MIDI 60–84; HM/GS gemeinsam EIN oder AUS. 1.500 gepaarte Läufe à 32 Takte.
- Langsame/schnelle XYZ-Fahrten: 24 gepaarte Läufe à 128 Takte mit denselben Stimmen-/Registervarianten.
- `PRODUCTION.json`: Onsets, Gate-Anteile, erstes Ereignis, tatsächlich gespielte und an Beobachtungspunkten vorbereitete Quellen. Eignungsdiagnose an Szenenbeginn und alle vier Takte; **keine Zählung tatsächlicher Planungsversuche**. Die alten Speicherregeln werden als Gegenprobe ausgewiesen, nicht als weiterhin geltender Ablehnungsgrund.
- `MIDI_COMPARISON.csv`: kompakte Gegenüberstellung je Rolle und Konfiguration. `PROCESSOR.csv`: echte Plugin-/APVTS-Läufe einschließlich Live-/Exportvergleich. `OTHER_PROFILES.json`: vollständiger Ereignisvergleich einschließlich CC und Ereignisreihenfolge für die übrigen Profile.
- Die zusätzliche Ordnungsprüfung erfasst **426** Fälle mit ausschließlich anders gereihten gleichzeitigen Note-offs; geschützte Note-ons und sämtliche CC-Ereignisse behalten ihre exakte Reihenfolge.

Bei Goldsmith werden unveränderte andere Rollen nach exakter Sampleposition, Ausgang, Kanal, Note und Velocity verglichen. Eine andere Reihenfolge gleichzeitig fälliger Note-offs ist separat vermerkt und keine musikalische Veränderung. Für die übrigen Profile bleibt der Vergleich bytegenau.

## Konkrete musikalische Ergebnisse

**3.540 gepaarte Produktionsläufe**. Im niedrigen Intensitätsraster:

| Y | LB-aktive Fälle vorher / nachher (je 288) | LB-Anschläge vorher / nachher |
|---|---:|---:|
| 0 % | 0 / 238 | 0 / 238 |
| 5 % | 0 / 238 | 0 / 238 |
| 10 % | 260 / 260 | 651 / 651 |
| 15 % | 252 / 252 | 581 / 581 |
| 20 % | 252 / 252 | 540 / 540 |
| 25 % | 252 / 252 | 672 / 672 |
| 30 % | 260 / 260 | 752 / 752 |

Ein konkretes weiterhin bassloses natives Beispiel ist **XYZ 0/0/1**, Variation 3, Abwechslung 50 %, Bass −2/MIDI 24–67: H009 (`90009`, `bassMode=1`) erzeugt LF, aber weder LB noch KB. **XYZ 0/0/0** verwendet dagegen H057 mit ausdrücklich vorgesehenem Bass.

Die jeweils neu aktiven 238 Fälle beginnen mit genau **einem** gehaltenen Basston. Es entsteht keine rhythmische Mindestbegleitung. KB bleibt im gesamten Bassraster bei 1.828 Anschlägen in 176 aktiven Fällen. Die 15 integrierten B-Figuren werden vor/nach der Korrektur mit exakt denselben Quellenhäufigkeiten gespielt; hinzu kommt nur der bisher unterdrückte quellengebundene Liegebass. Bewusst basslose beziehungsweise ungeeignete Fälle bleiben inaktiv. Die Tabellen sind Erreichbarkeitsnachweise, keine Aktivitätsziele.

| TU-Messbereich | Aktive Fälle vorher / nachher | Anschläge vorher / nachher | Mittlere Gate-Zeit vorher / nachher |
|---|---:|---:|---:|
| 1.500 statische Fälle, je 32 Takte | 272 / 788 | 724 / 3.312 | 0,48 / 2,51 % |
| 24 langsame/schnelle Fahrten, je 128 Takte | 4 / 24 | 20 / 436 | 0,07 / 4,52 % |

In den aktiven statischen Fällen sinkt die mittlere Zeit zum ersten TU von 29,41 auf 18,05 Viertel (17,65 auf 10,83 Sekunden bei 100 BPM). In den Fahrten: 324 auf 34 Viertel, wobei vorher nur vier und nachher alle 24 Fälle überhaupt aktiv sind; das ist deshalb kein Paarvergleich identischer aktiver Teilmengen. Die Variationen, Register und HM-/GS-Zustände sind in den Rohdaten einzeln aufgelöst.

Alle **15 registrierten TU-Quellen** sind im gesamten nativen Messpaket mit tatsächlichen MIDI-Note-ons nachgewiesen: JG-TU-001/003/004/005/006/007/008/009/013/015/017/018/019/020/021. Vorher waren es zwölf; nicht alle hatten dieselbe Gelegenheit. Vorbereitete/admittierte Quellen und Eignungsgründe stehen getrennt unter `SUMMARY.json` und `PRODUCTION.json`. Die Bassbibliothek bleibt bei 15 registrierten B-Quellen und 58 gemeinsamen R/B-Layer-Verbrauchern; quellengebundene Liegebässe werden nicht als erfundene B-Figur gezählt. In den 128-Takt-Fahrten bleiben sämtliche LB-/KB-Anschlagszahlen und Gate-Zeiten unverändert.

An den diagnostischen Beobachtungspunkten werden nach der Korrektur ebenfalls alle 15 TU-Quellen als vorbereiteter Plan erfasst, vorher zwölf. Die reine Eignung bleibt unverändert: **36.000** Quellenbeobachtungen bei inaktiver Rolle, **5.904** mit ungeeignetem Ganzfigurenregister, **205.528** mit fehlender Kontext-/Dauer-/Fähigkeitseignung und **4.568** grundsätzlich passend am geprüften aktuellen Kontext. Diese Zahlen sind keine Scheduler-Versuchszähler und keine voneinander unabhängigen Hörfälle. Gerade ihre Unverändertheit zeigt, dass nicht die musikalischen Sicherheitsprüfungen gelockert wurden. Der zusätzlich ausgewiesene alte Mehrton-Speicherausschluss ist nur eine diagnostische Gegenprobe; nach der Korrektur verhindert er passende Ergänzungen nicht mehr.

Reproduzierbare 64-Takt-Beispiele, Bass −2/MIDI 24–67, TU MIDI 60–84, HM/GS AUS:

| XYZ | Vorher | Nachher |
|---|---|---|
| 0/0/0 | nur LF, kein Bass | LF unverändert; LB MIDI 28, Velocity 48, sofort; ein Anschlag/64 Takte |
| 0,4/0,7/0,6 | TU 2 Anschläge; erster bei Viertel 68,5 | TU 9 Anschläge; erster bei Viertel 8,5; übrige Rollen unverändert |
| 0,5/0,5/0,5 | TU 0 | TU 14 Anschläge; erster bei Viertel 24,5; übrige Rollen unverändert |

Beispiel 02 beginnt TU nun mit MIDI **67–66** bei Viertel **8,5/9**, kehrt bei **64,5/65** und **152,5/153** zurück und ergänzt bei **192/192,5/193** die geeignete Zelle **70–69–62**. Das Originalmaterial bleibt im gemeinsamen Gedächtnis erhalten. Die späteren unterschiedlichen Zellen stammen aus vorhandenen kanonischen Quellen, nicht aus zufällig veränderten Einzeltönen. Das vierte A/B-Beispiel enthält beide melodischen Rollen und eine langsame XYZ-Fahrt: sieben statt null TU-Anschläge, die übrigen Rollenzahlen unverändert.

## Technische Prüfungen

Lokal abgeschlossen:

- Goldsmith-Releaseprüfung: echte automatische Produktion, zwölf Transpositionen, gehaltene Ansprüche, bewusst basslose Quellen, manuelle Muster/Follow, Mute/Solo, TU-Materialidentität und Ausgabebudget, unterschiedliche Blöcke, Seek/Loop, Taktarten, Note-on/off-Bilanz und Allokationswächter.
- **15/15 Prozessorprüfungen**, darunter **96 Goldsmith-Produktionsfälle** mit realem APVTS-/Host-/MIDI-Exportpfad, eingeschränktem TU-Register und abwechselnd CC EIN/AUS. GUI-Reihenfolge und sämtliche sieben gespeicherten Profilidentitäten in beiden Looks geprüft. Zusätzlicher CSV-Lauf bestätigt dieselben 96 Fälle.
- **14 Sanitizer-Prüfbereiche** erfolgreich: 13 Bereiche im ASan/UBSan-Gesamtlauf und der anschließend mit korrigiertem Testaufbau frisch gebaute Goldsmith-Test. Kein gemeldeter Speicher- oder Undefined-Behavior-Fehler. Der zusätzliche Budgettest muss einen tatsächlich geeigneten Akkordbeginn verwenden; ein beliebiger erster Akkord ist kein gültiger Testnachweis.
- **939/939** vollständige andere Profil-/POP-ROCK-Renderings gegen `6e49982` bytegleich, einschließlich CC und Reihenfolge. Alle 3.540 Goldsmith-Vergleiche ohne Veränderung anderer Rollenereignisse oder Controllerwerte.
- Generierte Goldsmith- und Harmoniedaten unverändert/aktuell; bestehende stabile IDs, Inhalte und Quellberechtigungen erhalten. Linux-VST3 erfolgreich gebaut. Die sieben Paketprüfertests sind ebenfalls erfolgreich.

Auch die vollständigen historischen Zeitbasis-/Begleitvergleiche sind abgeschlossen: **alle 72 lokalen Prüfungen erfolgreich**, davon 71 im ersten Gesamtlauf und der Schedulervergleich in einer separaten Wiederholung. Der erste Schedulerlauf erreichte unter paralleler Testlast das 1.500-Sekunden-Limit; sein bereits abgeschlossener Teil bestätigte **1.217 Vergleiche, 1.119 bytegleiche Fälle und die bekannten 98 Zeitkorrekturen** sowie 1.985 Blockvergleiche. Die vollständige Wiederholung bestand mit größerem Testzeitfenster nach **1.137,25 Sekunden**, ohne Änderung des Produktcodes. Der zusätzliche Ruhe-Bass-Test für Positionssprünge und unterschiedliche Blöcke bestand ebenfalls regulär und mit ASan/UBSan.

**Windows abgeschlossen:** [DEV-Workflow 46274660207](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46274660207) für Runtime-Commit **5ed30a1ef206faa4f10632e27e569b9280e0bb37**: **67/67 Regressionstests**, **7/7 Paketprüfertests**, **pluginval Strictness 8: SUCCESS**, erfolgreiche Paketprüfung. Das hochgeladene Artefakt wurde erneut heruntergeladen: CRC, SHA-256, Commitkennzeichnung, Windows-x64-Identität, Version, Hörunterlagen und enthaltene Prüfprotokolle sind nachgeprüft.

[Direkter GitHub-Artefakt-Download](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46274660207/artifacts/15316740126). Inneres Plugin-ZIP: `Stromscore-2.2-DEV-5ed30a1-Windows-x64-VST3.zip`, SHA-256 `a9da3ebf5c47ccb2cb6bb3b48ebe6d5ae92998e97f4f5f74f4877e7e27e65b5a`. Das Paket enthält Windows-Testbericht und pluginval-Protokolle. Maschinenlesbarer Abschluss: `P1_CORRECTION/TEST_RESULTS.json`.

Dieser Abschlussnachtrag ändert ausschließlich Dokumentation; die geprüfte Binärfassung bleibt **5ed30a1**. Kein offizielles Release, kein Tag. Die musikalische Schlusskontrolle erfolgt durch den Anwender; Einstellungen und A/B-Dateien liegen im Paket. Anschließend Entwicklungsstopp.

## Grenzen und offene technische Fälle

Bewusst basslose Quellen bleiben erhalten. Ein geeignetes Register und eine tatsächlich auf Empfang geschaltete externe Instrumentenspur bleiben erforderlich. Auch im neuen TU-Pfad sind lange Pausen bei fehlender Harmonie-/Quelleneignung möglich; nicht jede registrierte Figur muss in einem endlichen XYZ-Raster auftreten. Unvorhersehbare Automation kann eine bisher passende ganze Figur ungültig machen. Die Korrektur erzwingt keine nachträgliche Erlaubnis für Fremdtöne.

Die Studio-One-Neustart-/Kanal-/Range-Fälle bleiben ausdrücklich offen; Nachtrag in `OPEN_TECHNICAL_CASES_e6e9ca3.md`. Der erfolgreiche Neustart und eine möglicherweise verwechselte Benutzeroktave sind Hinweise, kein Ursachennachweis. Ebenso ist der frühere negative Arpeggio-Index nicht als bewiesene Ursache der Hostfehlermeldung deklariert. Keine automatische orchestrale CC-Phrasierung und keine umfassende Stabilitätsoptimierung in diesem Paket.
