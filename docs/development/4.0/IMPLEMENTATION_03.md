# STROMSCORE 4.0 DEV – Auftrag 03: geplante Bass-Texturübergänge

Referenz: `aba076b`. Entwicklung ausschließlich auf `develop/stromscore-4.0`.
Grundlage: [Untersuchung 02](INVESTIGATION_02.md), [Masterplan](MASTERPLAN.md).

## Umfang

Erster Verbraucher einer gemeinsamen musikalischen Übergabsicht ist der automatische Dark-Synth-Bass. Keine neue Bibliothek, keine andere Harmonieauswahl, keine Änderungen an Motivik, AR-/GS-Strategien, Akzenten oder GUI. Neutral, Barry, Herrmann, Williams, Morricone, Goldsmith und 80s Pop-Rock verwenden ihre bisherigen musikalischen Regeln.

Statische Eingaben bleiben unverändert. Die zusätzliche Planung wird bei tatsächlicher XYZ-Bewegung, noch ausstehender Übergabe oder ausdrücklichem Wiedereintritt nach Mute/Solo beziehungsweise manueller Bass-/Follow-Verwendung benutzt, nicht als neues dauerhaftes Bassprogramm. Die Nachbeobachtung einer Bewegung reicht einen Takt; eine bereits angeforderte Übergabe bleibt bis zur Entscheidung gültig. Eine neue Benutzer-/Instrumentenkonfiguration verwirft diesen Auftrag.

## Gemeinsame Daten und tatsächlicher Verbraucher

`Source/MusicalTransition.h` definiert `SequenceTransition`: bisherige und gewünschte `SequenceUse`, Anforderungszeit und Übernahmeposition in 960-PPQ-Ticks, Grund (Präferenz/harmonischer Kontext), Dringlichkeit und ausstehender Zustand. Keine MIDI-Claims, keine zweite Notenverwaltung, keine Dateizugriffe oder dynamischen Container.

`SequencePolicy::bassTransitions` aktiviert den Verbraucher zunächst nur in der bestehenden Dark-Synth-Policy. Die Daten und metrischen Hilfen enthalten keine Komponisten-IDs. Andere Rollen können später eigene Instanzen derselben Absicht verwenden. Es wurde keine universelle Orchestrierungsengine eingeführt.

`SequenceAdapter.h::selectSequence()` ist der **gemeinsame** Quellen-, Gewichtungs- und Registerpfad für bestehende Sequenzen und geplante Eintritte. Keine zweite Bassbibliothek und keine getrennte Auswahlmechanik. Nur die zeitliche Eintrittsabsicht ist optional. Dieselben Quellen, XYZ-Domänen, Gewichtungsformeln, Harmonie-/Tonabsichten und Instrumentenprüfungen bleiben maßgeblich.

## Musikalische Übernahme

1. Eine weiterhin passende laufende Figur wird beibehalten. Kehrt XYZ während einer ausstehenden Übergabe in ihren geeigneten Bereich zurück, wird die Übergabe abgesagt.
2. Bei bloßer Präferenzänderung wird ein naher vollständiger Zyklus einschließlich seiner komponierten Pausen abgeschlossen. Der begrenzte Horizont beträgt zwei Takte; längere Strukturen können am nächsten Viertelnotenakzent übergeben werden. Das ist keine Pflicht, alle zwei Takte eine neue Figur zu spielen.
   Ein bereits tatsächlich klingender KB-Ton wird dabei bis zu seinem gültigen Notenende berücksichtigt und erst am anschließenden Viertelnotenakzent übergeben. Sein Endtermin wird einmal bei der Anforderung erfasst, nicht durch nachfolgende neue Töne immer weiter verschoben. Der gezielte Test verwendet dafür die tatsächliche lange Quelle DS-B13: 3.763 Ticks Gate, Übergabe bei Tick 3.840 statt eines unnötigen Abbruchs bei 1.920. Drastische Eingaben und echte Unverträglichkeit behalten ihren Vorrang.
3. Ein deutlicher Sprung von mehr als 0,3 auf mindestens einer XYZ-/Bassenergie-Achse plant die Übernahme spätestens am nächsten Viertelnotenakzent. Eine Folge weiterer Parameteränderungen darf den Zeitpunkt nicht endlos nach hinten schieben. Zielquelle und Eignung werden trotzdem fortlaufend neu geprüft.
4. Ein gescheiterter vollständiger Zyklus-Fit ist nicht automatisch ein gegenwärtiger Konflikt. `bassContinuationFits()` prüft die noch benötigte Fortsetzung und die **tatsächlich klingenden KB-Claims** bis zur Übernahme. Ungültige bereits vergangene Zyklusteile erzwingen damit keinen sofortigen Abbruch der noch gültigen Fortsetzung.
5. Ist die aktuelle Fortsetzung tatsächlich unzulässig, wird sie sofort freigegeben. Eine künftige Figur darf am nächsten geeigneten Akzent übernehmen; bis dahin ist Stille zulässig. Keine pauschale Autorisierung von Fremdtönen. Slash-Bass-Vorgaben und quellengebundene A/T/V/F/U-Regeln bleiben geprüft.
6. Eine **neu erworbene** Figur behält den Szenenphasenbezug, wenn darin noch eine sinnvolle spielbare Zelle vorhanden ist. Liegt nur noch ein ungeeigneter Rest mit weniger als den benötigten ein bis zwei Anschlägen vor, wird ihr eigener Eintritt auf die geplante Übernahme gelegt. Auch dieser vollständige Eintritt muss harmonisch/instrumentell passen. Andernfalls wird die Quelle nicht gewählt. Eine bereits laufende Quelle behält ihren Ursprung auch bei einer neuen Registerplatzierung. Kein globaler Phasenreset; AR und GS behalten ihre bisherigen Ursprünge.
7. Beim Wechsel zur bestehenden gehaltenen Stock-Spielweise kann diese an der Übergabeposition beginnen, statt ohne musikalischen Grund auf den nächsten Akkordwechsel warten zu müssen. Tonwahl und Spielweise stammen aus dem vorhandenen Basspfad.

Die gemeinsame 960-PPQ-Ausführung erhält lediglich den konkreten ausstehenden Planungstermin als zusätzliche Grenze. Es wurde kein neuer Scheduler eingeführt. Viertelnotenakzente sind vom Swing nicht verschoben; die anschließenden Figuren verwenden weiterhin ihre vorhandene rhythmische Ausführung.

Auch nach einer ausdrücklich stummgeschalteten/manuellen Phase gilt die Eintrittsprüfung, selbst bei inzwischen unverändertem XYZ. Scheitert der vollständige neue Eintritt, wird nicht anschließend doch noch der alte Tail-Picker aufgerufen. Der vorhandene Stock-Pfad beziehungsweise eine zulässige Pause bleibt dann die Alternative. Ein automatischer bassloser Abschnitt allein aktiviert diese neue Wiedereintrittsregel nicht; die statischen Referenzausgaben bleiben erhalten.

## Liegetöne, Prioritäten und Sicherheit

Der unabhängige Pedalplan bleibt zuständig für autorisierte LB-Lebensdauern. Eine gültige physische Pedalnote wird durch KB-Übernahmen nicht entfernt und nicht künstlich neu angeschlagen. Derselbe vorhandene Mechanismus kann eine identische Liegenote ohne neuen Anschlag als Pedal weiterführen. Die Übergabe bearbeitet KB-Claims über `releaseSequence()` und die vorhandene gemeinsame Ownership; kanalübergreifende Notenbesitzer werden nicht umgangen.

Eine aus der Übergabe entstandene akkordgebundene Langbassnote wird zusätzlich innerhalb der bestehenden Notenverwaltung gekennzeichnet. An einer gemeinsamen Planungs-/Notenendgrenze kann sie zunächst mit dem neuen harmonischen Bedarf abgeglichen werden, genau wie die vorhandene Flächenbindung. Passt derselbe Ton weiterhin zum vorgeschriebenen Basston und Register, bleibt sein tatsächlicher Anschlag erhalten; der neue gültige Endtermin wird übernommen. Ein anderer Basston wird nicht gebunden. Die Markierung endet mit dem betreffenden Besitzer beziehungsweise der Übernahme einer Kurzfigur. Keine künstliche Ein-Tick-Verlängerung und keine zweite Eigentümerliste.

Die alte akkordgebundene Langspielweise wird erst beim tatsächlichen ersten Kurzanschlag abgelöst, nicht schon während einer vorausgeplanten Pause. Ausdrücklich verfasste `retainBoundBass`-Kontexte sowie unabhängige Pedale bleiben davon ausgenommen: Ein gewollter Zweischichtbass darf nicht als vermeintliche Doppelbelegung entfernt werden. Die A/B-Prüfung verbietet zusätzlich neu eingeführte unnötige Langbass-Neuanschläge.

Manuelle Bassmuster, Follow AUS, Mute/Solo, nicht verfügbare Ausgänge, Basslosigkeit, Ruhe-/Szenenende und Routing-Sicherheitsregeln haben Vorrang. Tonart, Variation, Benutzeroktave und Bassregister-/Kanaländerungen verwerfen ausstehende Bassübergaben und werden durch die vorhandene Neuvalidierung übernommen. Die zusätzliche Planung verändert diese Benutzereinstellungen nicht.

Dabei wird auch eine bereits aus der Übergabe entstandene abhängige Langbassnote freigegeben, wenn der neue Benutzer-/Instrumentenauftrag ihre Zuständigkeit beendet. Sie darf insbesondere nicht unter einem anschließend manuell gewählten Kurzpattern stehen bleiben. Unabhängige Pedalbesitzer werden weiterhin durch ihren eigenen Plan verwaltet. Zusätzliche Tests schalten während einer tatsächlich laufenden XYZ-Fahrt auf manuelles Bassmuster beziehungsweise Follow AUS und prüfen den sofortigen Vorrang; Tonart-/Registerwechsel sind gesondert abgesichert.

Stop, Profil-/Szenenneustart und Chase verwerfen ausstehende Übergaben. Bei einem rückwärtigen Sprung vor den eigenen Eintritt einer neu übernommenen Bassfigur darf deren zukünftiger Ursprung nicht als Wartezustand stehen bleiben. Der Bass wird am Ziel erneut durch den vorhandenen Chase zugelassen. Kein unbeschränktes Replay vergangener XYZ-Fahrten und kein erfundener gespielter Präfix.

## Reproduzierbare A/B-Prüfung

`scripts/compare_bass_transitions.py` kompiliert denselben Diagnoseverbraucher gegen die unveränderten Referenzheader `aba076b` und den neuen Stand, jeweils C++17/O2. Ein rein lesender Zugriff auf Übergabeabsichten wird nur in der temporären Diagnosekopie freigeschaltet.

- 72 statische Vergleiche über jeweils 128 Takte: acht Stile × Variation 1/3/16 × Abwechslung 10/50/100 %.
- 63 Bewegungsvergleiche anderer Stile: sieben Stile × drei Bewegungspfade × Variation 1/3/16, jeweils 32 Takte.
- Die drei Dark-Synth-Pfade aus Auftrag 02, jeweils 64 Takte, D, 4/4, 100 BPM, Standardrouting, ohne Aufbau/Fahrt/Szenenlimit; Hauptmelodie und beide Motivfunktionen aktiv.

Die unveränderten Fälle werden als **vollständige geordnete MIDI-Ereignisströme** verglichen. Bei den betroffenen Dark-Synth-Fahrten müssen Harmonie-ID-Verläufe und alle musikalischen Ereignisse außerhalb LB/KB einschließlich Tonhöhe, Zeitpunkt, Dauer und Velocity erhalten bleiben. Das Entfernen anderer Bass-Claims kann die interne Reihenfolge gleichzeitig ausgegebener Note-offs anderer unabhängiger Kanäle permutieren; dies wird gesondert behandelt, nicht als Änderung der Flächenlage ausgegeben.

[REGRESSION.json](auftrag03/REGRESSION.json) enthält Fallparameter, Prüfsummen, konkrete hinzugekommene/entfallene Bassereignisse und Übergabeabsichten. Die zugehörigen CSV-/MIDI-Dateien enthalten die tatsächlichen vollständigen Engine-Ausgaben einschließlich Stop-Freigaben.

### Tatsächliche musikalische Unterschiede

| 64-Takt-Verlauf | LB-Anschläge vorher/nachher | KB-Anschläge vorher/nachher | Entfallene/zusätzliche Bass-MIDI-Ereignisse |
|---|---:|---:|---:|
| Pfad 1, langsame Welle | 2 / 2 | 321 / 322 | 10 / 12 |
| Pfad 2, metrische Sprünge | 8 / 8 | 538 / 538 | 0 / 0 |
| Pfad 3, XYZ-Fahrt | 8 / 10 | 231 / 238 | 129 / 147 |

Die Zahlen schließen Note-offs ein, wo von „Ereignissen“ die Rede ist; Anschläge zählen ausschließlich Note-ons. Weniger oder mehr Noten ist kein Abnahmekriterium. Harmonieverlauf sowie Tonhöhen, Zeitpunkte und Velocities aller anderen Rollen bleiben in diesen A/Bs gleich.

Konkrete Beispiele, nullbasierte Takte und MIDI-Notennummern:

- **Pfad 1, Takt 33:** JC-B014 (2014) begann bisher in der zweiten Hälfte seines zweitaktigen Zyklus und wurde bei 34 schon ersetzt; seine charakteristischen Anfangsanschläge fehlten. Jetzt eigener gültiger Eintritt bei 33: MIDI 38 auf 33,000 und 33,1875, jeweils 0,075 Viertel lang. Die komponierte anschließende Pause bleibt erhalten; die nächste Figur wird erst bei 35 übernommen. Die gespeicherte Vorlage wurde nicht geändert.
- **Pfad 3, Takt 15:** Die bisher bei Phase sieben Takte zugelassene Acht-Takt-Quelle JC-B048 erzeugte dort keinen Anschlag. Ein vollständiger neuer Eintritt dieser Quelle ist im folgenden Kontext nicht geeignet und wird daher ausgelassen. Nach dem vorhandenen kurzen Stock-Basseinsatz MIDI 26 bei 15,000 übernimmt DS-B21 (4121) bei 15,250 mit MIDI 43, anschließend MIDI 55 bei 15,750. Kein erzwungener fremder Acht-Takt-Verlauf und kein bloßes Beibehalten einer stummen Planreferenz.
- **Pfad 3, Takt 39:** Ein gültiger Langbass MIDI 50 beginnt am Übergabetermin 39,000. Die laufende Note wird bei 39,500 nicht neu angeschlagen. Erst beim tatsächlichen Eintritt der kurzen Figur bei 39,750 wird der abhängige Langbass freigegeben; KB beginnt mit MIDI 49, gefolgt von 50, 49 und 48 in der vorhandenen Figur. Ein ausdrücklich autorisiertes unabhängiges Pedal würde durch diese Übernahme nicht abgeschnitten.
- **Pfad 2:** Die vorhandenen Wechsel bei 4/8/12/16 … sind bereits passend ausgerichtet. Ihr musikalischer Ereignisstrom bleibt gleich; die neue Fähigkeit muss dort keinen künstlichen Unterschied erzeugen.

Eine Quellen-ID 0 in einem Plan ist nicht gleichbedeutend mit stummer Bassrolle: Sie kann den bestehenden Stock-Pfad oder eine erlaubte Pause bedeuten. Für die tatsächliche Musik sind die `N`-Zeilen maßgeblich. Eine neu beschlossene Phase wirkt für die betroffene Verwendung weiter, bis diese endet oder erneut übergeben wird; sie wird nicht nach einer willkürlichen Zeitspanne ins alte Raster zurückgesetzt, um Prüfsummen zu erzwingen.

### Hördateien und Leseschlüssel

| Bewegung | Referenz | Neuer Stand |
|---|---|---|
| Langsame gemeinsame Y/Z-Welle | [Pfad 1 vorher](auftrag03/PATH_1_before.mid) | [Pfad 1 nachher](auftrag03/PATH_1_after.mid) |
| Alle vier Takte ruhiger/intensiver Zustand | [Pfad 2 vorher](auftrag03/PATH_2_before.mid) | [Pfad 2 nachher](auftrag03/PATH_2_after.mid) |
| Kontinuierliche dreidimensionale Fahrt | [Pfad 3 vorher](auftrag03/PATH_3_before.mid) | [Pfad 3 nachher](auftrag03/PATH_3_after.mid) |

Standardkanäle: LF 1, KF 2, LB 3, KB 4, AR 5, TU 6, ST 7, GS 8, HM 9. Einheiten: 960 PPQ; bei 100 BPM/48 kHz entsprechen 30 Samples genau einem Tick. Die Rohdateien verwenden nullbasierte Takte. Für die spätere Studio-One-Abnahme zunächst LB/KB solo vergleichen, danach dieselben Dateien im gesamten Arrangement unter Sprache hören. Nicht Lautstärkeunterschiede der externen Lang-/Kurz-Patches mit Timing verwechseln. Pfad 2 enthält bereits musikalisch passende metrische Übergaben und muss nicht künstlich verändert werden.

`N`-Zeilen: Sample, Ausgang 0–8, Ton, Velocity, Art (0 Note, 1 Controller). `U`: Blockanfang, Harmonie-ID, KB-Quellen-ID, Ursprung, Zyklus, Basisnote; Zustand jeweils nach dem Block. `T`: Beobachtungsblock, Anforderungstick, Übernahmetick, alte/neue Quellen-ID, Zielursprung, Zielbasis, Grund, Dringlichkeit, ausstehend. Die letzten vier Felder sind Planungsdaten, kein Beweis bereits erklungener Noten. `N` bleibt dafür maßgeblich.

## Technische Prüfungen

Neue gezielte Prüfungen:

- `BassTransitions`: vollständige Zellen, Pausen, metrischer Eintritt, schnelle Richtungswechsel, wirkliche Harmonieverletzung mit sofortiger Freigabe, hörbarer Eintritt einer langen Figur, unveränderte Quellidentität, gültiges Pedal ohne Neuanschlag, zwölf Tonarten, manuell/Follow, Benutzerregister, Mute/Solo, Kanalwechsel, Swing, Seek/Loop, Stop und identische Automation bei unterschiedlichen Blockpartitionen. Allokationswächter um die Audiobearbeitung.
- `ProcessorBassTransitions`: zwölf Fälle mit tatsächlichem APVTS-/Host-Fahrtpfad und tatsächlichem `renderMidiFile()`-Export, auf- und absteigende Intensität, drei Tonarten, gerader/geswingter Ausführung. Note-on/off-Bilanz und C-/C++-Heap-Wächter.

Produktquellstand: `2492ea76ba405716977237b674b869636b31ec79`. Spätere Nachweis-/Dokumentationscommits ändern diesen Quellstand nicht.

- Lokal: 25/25 Prüfungen (24 tatsächliche Prozessorfälle plus `BassTransitions`), gezielter ASan/UBSan-Lauf und Linux-VST3-Build bestanden.
- Windows: [Lauf 46610994758](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46610994758), **77/77** Tests, **pluginval Strictness 8 SUCCESS**, Hersteller-/Versions- und Paketprüfung bestanden. Kein zusätzlicher Steinberg-Validator konfiguriert; dies wird nicht als dessen Prüfung ausgegeben.
- Heruntergeladenes Windows-Artefakt: äußeres und inneres ZIP auf CRC geprüft, Installations-SHA-256 mit mitgelieferter Prüfsumme abgeglichen, PE-AMD64 und eingebettete Kennzeichnung `4.0 DEV` bestätigt. SHA-256 des inneren Installations-ZIP: `c91e76425c29c2855880ddb7d9a29bb770db58e908581c1b373ecb079f92811e`.
- Linux: [vollständiger Lauf 46614925338](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46614925338) **erfolgreich**, Kern **74/74 ASan/UBSan**, tatsächlicher Prozessor **24/24 Release + 24/24 ASan/UBSan**. Vier disjunkte Kerninventare und sämtliche JUnit-Fälle heruntergeladen und abgeglichen: keine ausgelassene, doppelt gezählte oder übersprungene Kernprüfung. Die zwei optionalen Diagnose-/historischen Wiederaufnahmejobs sind nicht Bestandteil dieser vollständigen Standardausführung.
- Linux-Testcommit `9b53a2e` enthält ausschließlich eine korrigierte Python-Vergleichserwartung und Nachweise gegenüber Produktstand `2492ea7`; Source-, Daten-, C++-Test-, Tool- und CMake-Inhalte sind identisch. Gemeinsamer Source-Baum: `753b072de645aa9333beae0f11e803f4f6fcbbbb`. Der Windows-Build bleibt dadurch gültig; kein neuer Produktbau für Dokumentation erforderlich.
- Der Kern prüft auch Speicherlecks. Beim tatsächlichen JUCE-/GUI-Prozessor ist die Lecksuche wegen prozessglobaler Display-/Font-Caches wie im bestehenden Workflow abgeschaltet; ASan-Grenz-/Lebensdauerprüfungen und UBSan bleiben aktiv. Die gezielten C-/C++-Allokationswächter um die Audiobearbeitung bestehen.

Der erste vollständige Sanitizer-Lauf erkannte eine veraltete Testanforderung in `StyleArchitectureRegression`: Dieser noch aus Auftrag 01 stammende Vergleich verlangte auch für dynamische Dark-Synth-Bassübergänge Bytegleichheit zu 3.0. Der Produktcode wurde deswegen **nicht** zurückgeändert. Der Vergleich behält alle 736 Fälle bei; ausschließlich bei Dark Synth und langsamer/schneller XYZ-Fahrt sind Bass-Notenänderungen erlaubt. Andere Rollen und sämtliche CC-Ereignisse bleiben geschützt, beide Bassströme werden auf eindeutige Ansprüche und vollständige Stop-Freigabe geprüft. Lokal und in der vollständigen instrumentierten CI: 728 Fälle bytegleich, acht beabsichtigte reine Bassänderungen. Die komplette Sanitizer-Suite wurde mit dieser korrigierten Erwartung erfolgreich erneut ausgeführt.

Prüfnachweise: [QUALIFICATION.json](auftrag03/QUALIFICATION.json) und [validation](auftrag03/validation). Frühere absichtlich abgebrochene Läufe sind keine Qualifikation dieses Quellstands. Kein offizielles Release, kein Tag.

[Windows-x64-VST3-Testbuild 4.0 DEV](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46610994758/artifacts/15469790071) · [A/B-MIDI-Paket](auftrag03/MIDI_AB.zip). GitHub-Artefakte erfordern gegebenenfalls Anmeldung und werden 30 Tage aufbewahrt. Im äußeren Download liegt `Stromscore-v4.0-Windows-VST3.zip`; daraus den vollständigen Ordner `Stromscore.vst3` nach `C:\Program Files\Common Files\VST3` kopieren. Studio One vorher schließen und anschließend neu scannen. Die Entwicklungsfassung ersetzt unter derselben Plugin-Identität den zuvor installierten Stand; keine parallele 3.0/4.0-Installation unter derselben Identität voraussetzen.

## Grenzen und Wiederverwendung

Die Änderung ist eine begrenzte Bassübergabe und kein neues Arrangement. Sie garantiert keinen kontinuierlichen Bass und keine Mindestaktivität. Ein harmonisch ungeeigneter vollständiger Eintritt wird ausgelassen, auch wenn dieselbe Quelle vorher in einem zufällig geeigneten letzten Zyklusstück technisch hätte zugelassen werden können.

Andere musikalische Rollen werden noch nicht mit dieser Übergabsicht umgebaut. Rückblickende Reproduktion einer beliebigen früheren XYZ-/Transportgeschichte ist nicht implementiert; identische vollständige Eingabe-/Transportverläufe bleiben deterministisch. Bei neu geplanten Eintritten beginnt auch die quellenbezogene Entwicklung dieser **neuen** Verwendung; laufende andere Zyklen werden nicht zurückgesetzt.

Für spätere Funktionen steht eine kleine beschlossene Übergabsicht mit tatsächlichen Quellen, Phase, Grund und Termin zur Verfügung. Alternative, Harmony Lock, Präsenz, Merken und Custom Builder wurden nicht implementiert. Diese transienten Quellzeiger sind kein dauerhaftes Favoritenformat.

Ob die Übergänge musikalisch überzeugender wirken, muss die praktische A/B-Hörabnahme entscheiden. Technisch geordnete Übergaben und bessere Eintrittspositionen ersetzen dieses Urteil nicht.
