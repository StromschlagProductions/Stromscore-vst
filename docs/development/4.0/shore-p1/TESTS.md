# Technische Prüfungen – Howard Shore P1

Produktquelle `1a5a358` (Branch `develop/howard-shore-p1`), 2026-12-08. Keine musikalische Anwenderabnahme vorweggenommen.

| Prüfung | Ergebnis / Umfang |
|---|---|
| Originalarchiv | Alle 228 Originaldateien unverändert gegen SHA-256-Manifest |
| Unabhängige Forschungsprüfung | 80 H/356 Felder, 37 R/259 Ereignisse, 31 M, 30 MF, alle Operatoren und Metadaten; 178 direkt dekodierte MIDI-Dateien, 6009 Note-ons, 480 PPQ, ausgeglichene Bilanz |
| Datenvalidierung | 12/12 HarmonyDataTests; Shore-Projektion deterministisch mit `--check` |
| Natürliche Produktion | 126 acht-taktige XYZ-Fälle, alle hörbar; 16 tatsächliche Figurenquellen, zwei gespeicherte kanonische Motivquellen |
| Tonarten und Instrumente | Zwölf Transpositionen; eingeschränkte LF/KF C3–D5 und zwei Benutzeroktaven; tatsächliche Pitch-Grenzen eingehalten |
| Motivkontext | Noten-/Zeitstützverträge, Quellgrenzen innerhalb gehaltenen Akkords, Originalreprise, Ausschluss unzulässiger Zusatztonfreigaben |
| Rhythmusperioden | Ganze 5/4-, 7/8-, 5/8-Zyklen in Tick, keine taktweise Kürzung |
| Transport | Stop/Restart, Seek/Loop und Profilwechsel; eindeutige physische Notenbilanz |
| Swing und Blockgrößen | Determinismus; 64/1024-Sample-Vergleiche; 3/8, 5/8, 7/8 ohne Umdeutung des 4/4-Quellvertrags |
| Tatsächlicher Plugin-Prozessor | 16 MIDI+CC-Live-/Export-Paare mit Swing 0/60 %, 32 Takte je Fall; keine C++-/C-Heap-Allokation im geprüften processBlock-Pfad |
| Bestehende Integration | Sechs zusätzliche Prozessorgruppen für State, StylesV4, CUSTOM, JAM, LIVE und M6 bestehen; separate Policy-Prüfung besteht |
| Oberfläche/Zustand | Auswahl Shore/CUSTOM; Projekt-Roundtrip; alte CUSTOM=8-Zustände nach CUSTOM=9; GUI in beiden Themes |
| ASan/UBSan | Gesamter gezielter ShoreTests-Pfad mit Adresse/Undefined-Sanitizer und Leakprüfung bestanden; kein Ersatz für sämtliche GUI-Sanitizer-Tests |
| Bisherige Musik | 32 MIDI-/CC-Digestpaare aller acht alten Stile unverändert; vier CUSTOM-Kontrollen mit direktem bytegleichem Ereignisvergleich |
| Langläufe | Sechs wiederholte 128-Takt-Shore-Szenarien bei 64 Samples und 44,1/48 kHz deterministisch |
| Feldabdeckung | 3969 reale Auswahlabfragen, 51/51 H-IDs erreichbar; Kandidatenlücken/-konzentration ausdrücklich in `validation/COVERAGE.md` |

Lokale Rohprotokolle: `validation/local/`. Performance-Rohdaten, Budgetüberschreitungen und Grenzen: `performance/PERFORMANCE.md`. Geswingte Ereignisse dürfen beim Vergleich unterschiedlicher Blockpartitionen höchstens um ein Sample abweichen, sofern ihr 960-PPQ-Zeitpunkt und alle MIDI-Daten identisch sind; keine willkürliche Zeittoleranz.

Windows-Wiederholungsvalidierung **vollständig bestanden**: ec88b9c / [Run 48016608852](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48016608852), 72/72 ohne Skip, neun echte LIVE-Gruppen, sieben Paketprüfer-Tests und pluginval Strictness 8 SUCCESS. [Paket und Rohprotokolle](windows/README.md).

Zwei alte reine Zählannahmen wurden auf neun Profile bzw. zehn Selektoreinträge einschließlich CUSTOM aktualisiert. Ein vorzeitig gestarteter lokaler Testaufruf während des Linkens war nicht ausführbar und wurde erst nach vollständigem Bau gewertet. Endgültig 6/6 ausführbare Integrationsgruppen bestanden. Zwei frühere Windows-Vorläufer wurden vor einer fertigen Paketprüfung abgebrochen; sie gelten nicht als erfolgreiche Builds. Der aktuelle Windows-Kandidat ec88b9c besitzt denselben Source-/Data-Tree wie die lokal gemessene Quelle 1a5a358.

Windows-Vorprüfung 48013093380: 71/72 CTest-Gruppen, pluginval 8 und Paketprüfung bestanden; Gesamtstatus korrekt ROT wegen zweier veralteter Skriptannahmen. MusicalTransitionData erwartete 61 statt 63 Anwendungen; LIVE erwartete neun statt zehn Auswahleinträge und verwendete noch die alte CUSTOM-ID 8. Korrigierte Skripte bestehen lokal: 52/52 Datenprüfungen und 9/9 tatsächliche LIVE-Gruppen. Keine Runtime-Korrektur dafür erforderlich. Rohbefunde unter `validation/windows-preflight/`; Der erfolgreiche endgültige Wiederholungslauf ist oben verlinkt.

Die ergänzende echte Pointer-/Dropdown-Prüfung mit der korrekten CUSTOM-Auswahl besteht lokal ebenfalls (Revision11Gui, beide Themes/Skalierungen, alle 16 CC-Kanalbereiche, stabile Merkliste und Drag-and-drop). Der zunächst nicht erreichbare virtuelle Testdisplay wurde hierfür isoliert neu gestartet; keine Produktänderung.
