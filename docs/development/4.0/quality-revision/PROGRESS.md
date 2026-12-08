# Qualitätsrevision – gesicherter Zwischenstand

Keine musikalische Abnahme behauptet. Referenz397b6d1 bleibt auf develop/americana-p1 vollständig erhalten. Release4.0 und Tags unverändert.

## Nachgewiesene beziehungsweise isolierte Ursachen

1. Zielharmonieprüfung verwendete W().ch statt die übergebene Zielharmonie. XM-H47 mit starker Farbvariante reproduziert die falsche Held-Line-Ablehnung. Isoliert korrigiert/committed bcbecb9, erwarteter roter Kontrolllauf archiviert.
2. Die drei neuen Vokabulare registrierten ihre kompletten Rhythmusspuren praktisch durchgehend als ungebundene Gruppe0. Dadurch wurden LF/KF/Bass/AR/TU unabhängig nach Y gewählt; die aus den Empfehlungen ableitbare Färbungsnähe wurde ignoriert. Reales Beispiel AM-H01 bei X/Y5/3: LF R01, KF R10, KB R13, AR R08. Quellenempfehlung dagegen R02/R01. Alle Quellenereignisse/Perioden bleiben erhalten; optionales Bundle und X-Anker steuern nur die Auswahl der drei neuen Profile. Bestehende acht Policies und gespeicherte klassische CUSTOM-Gruppen0 benutzen den bisherigen Pfad.
3. Die aktivierte ArpeggioPhrase-Policy der drei neuen Profile wurde im Layer-Performer nicht konsumiert. Dieser verwendet jetzt die bestehende Phrasenplanung mit Zulassung ganzer Quellenzyklen. Keine Einzelnotenausdünnung, kein verlangsamtes Tempo, keine Pflichtpause und kein Abschneiden langer unabhängiger Zellen.
4. 23/26 Texturmorph-Beziehungen verwendeten bisher weitgehend dieselben generischen Zusatzfiguren, unabhängig von den empfohlenen Texturen der beiden Endpunkte. Isolierte untere Fahrt, Seed23,64Takte: ohne Morphing Shore8/X-MAS9/Americana9 Eintritte; Original mit Morphing8/17/16. Überarbeitet: vollständige empfohlene Endpunkt-Bundles; Beziehungen ohne zusätzlichen musikalischen Nutzen bleiben regulär. Shore18/X-MAS17/Americana18 tatsächliche Beziehungen, darunter eine vollständige harmonische Min/Sus2-Familie für Shore. Kein Anspruch auf 30 harmonische Pivotketten.
5. Automatische Neuauswahl bei JEDEM kurzen eigenen Harmonieumlauf verwechselte eine Quellenperiode mit einem neuen musikalischen Gedanken. Kurze Perioden wiederholen sich jetzt innerhalb der vorhandenen Phrasenplanung; autonome Ablösung erfolgt an einer abgeschlossenen Quelle und bestehender Phrasenfälligkeit. Aktive Feldbewegungen bleiben am bisherigen Wechselraster wirksam. Kein geänderter Akkordzeitwert und keine zusätzliche Benutzerlatenz.
6. Eine hybride Flächenübergabe kann fremde alte generative Ansprüche unter dem neuen Layer behalten. Die reine Ownership-Regression reproduziert einen alten generativen Fremdton beim Eintritt in einen Layer. Die ursprüngliche Zuordnung konkreter Feldnoten zu XM-H46/H48 war durch einen Fehler im Diagnose-Locate ohne Settings-Kontext nicht belastbar; sie wird ausdrücklich zurückgenommen. In den korrigierten natürlichen Referenz-/Zwischenläufen wurden keine unautorisierten alten LF-Kontexte nachgewiesen. Gemeinsame physische Töne werden erhalten, nicht mehr harmonisch berechtigte alte LF-Claims vor der Artikulation versöhnt. XM-H46 war außerdem wegen seiner neun Slots noch vom Layer-Bassvertrag ausgenommen, obwohl der inzwischen vorhandene gemeinsame Timeline-Verbraucher diese vollständig unterstützt; diese Quellenlücke wird geschlossen.
7. Die Quellenflächen meldeten ihre tatsächlich gehörte Lage nicht in heardHarmony zurück. Diese fehlende Verbindung zur vorhandenen Eintrittshistorie wird für die drei bearbeiteten Profile geschlossen; keine neue Zustandsebene.
8. Ganze Quellregister wurden beim Eintritt stets mit dem ersten passenden Oktavversatz gestartet. Die drei neuen Profile bevorzugen jetzt den vollständigen, weiterhin zulässigen Registerversatz mit der geringsten Bewegung zum realen harmonischen Eintritt. Keine individuelle Tonfaltung. Ein etablierter und tatsächlich wiederholter freier Motivgedanke darf an einer stillen Phrasengrenze einem vollständig geprüften Quellmotiv weichen; keine Fragmentverpflanzung oder Lockerung der Tonerlaubnisse.

## Shore P2

78 vollständige Modelle statt51:27 weitere durch inzwischen vorhandene halbtaktige Felder und exakte Tritonus-Dyade. H64/H66 bleiben zurückgestellt (sechs unterschiedliche harmonische Tonklassen/additive beziehungsweise getrennte Komponenten), keine Komponentenentfernung.27 statt26 kurze Motivformen; lange M03/M30 ungekürzt zurückgestellt. Dreißig Forschungsbeziehungen vollständig erneut beurteilt;18 aktive Musical-Morphing-Beziehungen statt2. Vier U03-Beispiele H08/H18/H22/H36 liefern acht vollständige vorbereitete Frames (bei nur einem tauschbaren Akkord sind die beiden oberen Snapshots identisch). Keine U05-Dissonanzstimme wird durch Ersetzung oder falsche Lage kaschiert; U05/U12/U13 bleiben separat zu klären. RISS unverändert.

## Prüfstatus

Gezielte Zielkontext-, Quellen-/CUSTOM-Vertrags-, vollständige Zyklus-/Phrasen-, Flächenownership-, Register- und motivische Ablösetests bestehen lokal. Weitere tatsächliche Prozessor-, Zwölf-Tonarten-, Transport-, Live-/Export-, Bestands- und64-Sample-Nachweise laufen vor der Auslieferung. Zwischenmessungen sind keine Endabnahme. Keine akustische Orchester-Hörprüfung in der Cloud; strukturelle Qualitätsbewertung bleibt vorläufig.

## Finaler Runtime-Stand 600748d

Runtime und Daten sind eingefroren; der Windows-DEV-Prüflauf 48097701315 baut genau diesen Commit. Lokal sind 19/19 gezielte CTest-Gruppen und die gezielte ASan-/UBSan-Regression bestanden. 18 reale Prozessor-A/B-MIDIs wurden unabhängig zurückgelesen. Die korrigierte 66+66-Diagnosematrix ist vollständig; autorisierte obere Shore-Pedale werden getrennt von fremden alten Harmonieclaims ausgewertet. PERFORMANCE/Windows-Ergebnisse sind zum Zeitpunkt dieses Sicherungscommits noch ausstehend und werden nicht als bestanden behauptet.

## Ergänzende Messungen abgeschlossen

32 alte Profilpaare mit identischem MIDI-/CC-Digest, vier vollständige bytegleiche CUSTOM/M6.2-Ereignisströme und 18 deterministische revidierte 128-Takt-Szenarien bei 44,1/48 kHz sind gesichert. Eine begrenzte dreifache A/B-Nachmessung der auffälligen X-MAS-p99.9-Streuung reproduziert keine systematische Verschlechterung; seltene CPU-Budgetüberschreitungen bleiben ausdrücklich offen.

30 zusätzliche 128-Takt-Folgen prüfen horizontale/vertikale Fahrten, UNRUHE60/100 sowie die Morphing-Ablation. Neuer, korrekt gemessener Alt-/Neukontext-Befund beim früheren XM-H46→H28-Übergang ist getrennt von den zurückgezogenen frühen Diagnosen dokumentiert. Die korrigierten Nachher-Folgen besitzen keine nicht autorisierten alten LF-Kontexte. Kein weiterer musikalischer Runtime-Patch nach600748d.

## Gemeinsamer Windows-Abschluss

Workflow48097701315: 84/84 tatsächlich ausgeführte Windows-Gruppen, 9/9 reale LIVE-Gruppen, pluginval Strictness8 SUCCESS, sieben Paketprüfer-Tests. Heruntergeladenes inneres ZIP auf CRC/AMD64/Version4.0/SHA256 geprüft. Source-/Datenbäume stimmen exakt mit600748d und dem lokal geprüften Stand überein. Paket und originale Nachweise liegen dauerhaft unterwindows/. Keine weitere Runtime-Änderung, kein Release, kein Tag. Entwicklungsstopp für die Studio-One-Hörabnahme.
