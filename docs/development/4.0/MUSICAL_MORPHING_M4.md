# M4 – Morricone, Dark Synth und CUSTOM-Komfort

## Grundlage und musikalische Abnahme

Der Anwender hat `67fa5c1` in Studio One positiv gehört: organische Übergänge, intuitives Spielgefühl, natürlich hinzukommende Elemente, weitergeführte Stimmen und keine aufgefallenen Aussetzer. Die begrenzte räumliche Abdeckung ist akzeptiert; keine exhaustive Prüfung behaupten. [Dauerhafte M3-Referenz einschließlich Windows-Installationspaket](accepted/musical-morphing-67fa5c1/), Quellstand `67fa5c1`, Abschlussnachweise `0e7c943`. Frühere Referenzen `3c1ced0` und `1930d5d` bleiben unverändert. V9/Cachefix erhalten, V11 ausgeschlossen.

Die CUSTOM-Komfortkorrektur ist separat als `f43a036` committed: Eine erfolgreiche MERKEN-Aktion veröffentlicht eine ID und UI-Revision auf dem Message-Thread. Auch bereits gespeichertes erneut gemerktes Material wird selektiert. Der Builder übernimmt jede Absicht einmal, behält danach die manuelle Auswahl und platziert erst nach HINZUFÜGEN. Kein musikalischer Zustand/DAW-Parameter, kein Audiothread-Verbraucher. Der tatsächliche OS-Pointer-Test wartet die asynchrone Zustellung ab (`0c6ccf2`); Details und gezielte lokale Both-Theme-Prüfung [hier](morph-m4/custom/IMPLEMENTATION.md).

## Gemeinsamer Pfad, unterschiedliche Musik

Erweitert wird die vorhandene validierte `data/harmony/transitions.json`-Beschreibung und derselbe `MusicalMorphAdapter`/Performer. Keine zweite Engine, neue Uhr, GUI oder Ownership-Tabelle. Insgesamt 14 Familien und 30 Beziehungen: die 14 bisherigen Barry-Anwendungen unverändert, sieben neue Morricone- und neun neue Synth-Beziehungen. Es werden **keine neuen Harmonie-, Rhythmus- oder Sequenzvorlagen importiert**.

Morricone verwendet seine ausdrücklich komponierten Quelllagen und gehaltenen Stimmen aus dem vorhandenen Harmonieplan. Diese werden im Morphing nicht erneut zu einer generischen engen Lage umgerechnet. Die reine Farboperation H056/H004 ergänzt/entfernt die vorhandene Schluss-None; nur zwei exakte Quellenzustände, keine erfundene Zwischenharmonie und keine neue Lolita-Transkription. Die übrigen Wege koordinieren vorhandene gehaltene, halbtaktige und alternierende Bassspielweisen mit den vollständigen harmonischen Verläufen. Die Fläche bleibt lyrisch gehalten. ARP bleibt `ArpAuto`: **Delegation an den bisherigen Performer**, keine neue ARP-Pflicht und keine übernommenen Barry-Rhythmusquellen. Manuelle Einstellungen, aktivierte Rollen, DICHTE, Follow und Instrumentengrenzen bleiben maßgeblich.

Dark Synth verwendet eine deklarative `sequence_texture`-Familie mit bestehenden vollständigen Figurenreferenzen. Die drei Zustände empfehlen dünne Zweitaktimpulse, Viertelpulse und Achtelfiguren beziehungsweise passende independent-periodische Sequenzen. Beispiele: JC-B014/B011/B009 und JC-Q039/Q023/Q041; für unabhängige Perioden DS-Q06 (2.400 Ticks), DS-Q02 (3.840 Rhythmus-, 11.520 vollständige Zyklusticks) und DS-Q10 (1.680 Ticks). Bei960PPQ entsprechen2.400Ticks **2½ Viertelnoten**, 11.520Ticks drei4/4-Takten und JC-Q041 mit15.360Ticks vier4/4-Takten. Keine taktweise Normalisierung dieser Perioden und keine Kürzung der Tonfolgen. Eine `0`-Referenz bedeutet Delegation; die neuen Daten fordern keine neue GS-Auswahl an. Der vorhandene optionale GS-Sequencer bleibt eigenständig nutzbar.

Die bestehende Sequenzauswahl prüft weiterhin **alle Tonfunktionen, vollständige Zyklen, zukünftige Akkorde, Slash-Bass, Register, Dauern, Routing und Instrumentenfähigkeiten**. Nur die allgemeine XYZ-Präferenzbox kann durch eine ausdrücklich deklarierte lokale Beziehung ersetzt werden. Das autorisiert weder neue Dissonanzen noch fremde Tonfunktionen. Der zusätzliche lokale Quellenbonus nimmt linear mit UNRUHE ab und ist bei100 vollständig weg; die native Extrem- und Figurenwahl bleibt eigenständig. Z0 funktioniert ohne künstlich erhöhte Unruhe. Keine neue globale XYZ-Auswahlstrategie.

Ein tatsächlicher Quellenwechsel wird am bestehenden WECHSEL-Termin neu geprüft, bevor der alte Verbraucher beendet wird. Gleiche Quellen behalten ihren Ursprung; andere verwenden die bestehende `transitionOrigin`-Entscheidung für eine spielbare Phase oder geeignete Eintrittsartikulation. Die vorhandene lange Bassüberbrückung wird erst bei tatsächlicher kurzer Übernahme zurückgenommen. Keine neue Zellwarteschlange und kein obligatorischer Zwischenzustand bei Sprüngen. Ungeeignete Vorschläge werden verworfen; ein weiterhin geeigneter vorhandener Verbraucher wird dadurch nicht pauschal stummgeschaltet.

## Tatsächlich deklarierte Beziehungen

[Alle Anwendungen mit tatsächlichen Akkorden, Quelllagen, XYZ und Familien](morph-m4/results/APPLICATIONS.json). Koordinaten in Prozent, beide Richtungen, 4/4. Die Beziehungen sind neue **konstruierte kompositorische Interpretationen vorhandener kanonischer Quellen**, keine belegten Filmmusiktranskriptionen.

| Profil | Quellen | XY-Weg | Musikalischer Schwerpunkt |
|---|---|---|---|
| Morricone | EM-H056/H004 | 35/30 ↔ 40/35 | Schluss-None, gemeinsame Quellhöhen |
| Morricone | EM-H009/H051 | 50/30 ↔ 45/30 | liegende Töne, andere harmonische Funktion |
| Morricone | EM-H004/H005 | 40/35 ↔ 35/40 | fallende Farb-/Basskette |
| Morricone | EM-H009/H010 | 50/30 ↔ 55/50 | lyrischer Funktionsweg |
| Morricone | EM-H016/H019 | 75/30 ↔ 70/35 | plagale Terzkette zum Halbschluss |
| Morricone | EM-H016/H022 | 75/30 ↔ 70/40 | Dur/Moll-Einfärbung |
| Morricone | EM-H023/H057 | 60/30 ↔ 70/40 | Mollsubdominante/Mediante |
| Dark Synth | JC-H001/H003 | 25/30 ↔ 35/70 | Quinte zum registerreicheren Turm, Pulsentwicklung |
| Dark Synth | JC-H017/H018 | 30/55 ↔ 40/50 | gleiche Tonklassen, andere Lage und Textur |
| Dark Synth | JC-H018/H023 | 40/50 ↔ 50/60 | Stasis zum Mollkreis |
| Dark Synth | JC-H006/H033 | 20/50 ↔ 20/70 | Quintenpendel zum schreitenden Kreis |
| Dark Synth | JC-H023/H026 | 50/60 ↔ 50/70 | vertikale Kreisbewegung |
| Dark Synth | DS-H34/H28 | 15/20 ↔ 33/35 | Drone/Gruftharmonik zur phrygischen Bewegung |
| Dark Synth | JC-H027/H040 | 65/60 ↔ 70/35 | bewegter Kreis/ruhigeres Funktionsfeld |
| Dark Synth | DS-H32/H36 | 85/30 ↔ 70/80 | helle Drone zu energischer Lichtkette |
| Dark Synth | JC-H017/DS-H01 | 30/55 ↔ 57/30 | unabhängige rhythmische und melodische Zyklen |

Die Wege sind normale Feldkoordinaten, keine erzwungenen Katalogindizes. Benachbarte Beziehungen können an Kreuzungen übernehmen. Insbesondere H022/H057 teilen70/40; diese Adresse benennt nicht eindeutig nur eine Quelle. Die Annäherung an H057 ist auf dem davorliegenden Weg möglich. Keine neue Historien-/Richtungssperre wird eingeführt, um einen geometrisch mehrdeutigen Punkt künstlich festzuhalten.

## Messergebnisse und Hörbeispiele

Im vollständigen 101×101-Raster sind die Zuständigkeiten bei UNRUHE0/50/100 identisch. Morricone: **945/10.201 Punkte (9,26 %)**, Dark Synth: **3.511/10.201 (34,42 %)**; zuvor dort keine neuen datenbasierten Morphing-Anwendungen. Das sind geometrische Zuständigkeiten, keine Qualitäts- oder Aktivitätsquoten. Außerhalb dieser Beziehungen sind reguläre Übergänge maßgeblich; insbesondere Morricones bestehender 14er-Pool besitzt überwiegend mittlere/ruhige Anker, keine neu erfundene Vollfeldbibliothek.

108 bisherige Barry-Referenz-/Kontrollströme bleiben gegenüber dem unabhängig erhaltenen M3-Renderer exakt gleich, einschließlich CC und Ereignisreihenfolge. Bei den anderen Profilen sind82/90 Ströme roh exakt gleich. Acht Goldsmith-Kontrollströme enthalten ausschließlich163 um ein Sample später korrekt zugeordnete Note-offs aus der unten beschriebenen technischen Blockgrenzenkorrektur; Tonwahl, Note-ons, Velocity, CC und Ereignisreihenfolge bleiben identisch. Gegen eine unabhängige M3-Kopie mit ausschließlich dieser isolierten Freigabekorrektur sind alle90 Ströme wieder vollständig bytegleich. Die abgenommene Referenz selbst wird dafür nicht verändert. Für16 neue Wege bei Z0/50/100 werden identische Zeitabläufe mit und ohne Eingriff verglichen. Autonome spätere Veränderungen zählen nicht als Reaktion auf XY. [Messwerte pro Rolle mit Tonhöhen, Gates, Pausen und erstem Eingriffsunterschied](morph-m4/results/RESULTS.json).

Die28 [MIDI-A/B-Dateien](morph-m4/results/MIDI_AB.zip) enthalten tatsächliche32-Takt-Ausgaben: A=M3, B=M4, D/100 BPM/4/4, AUTO, Follow EIN, DICHTE100, Z0 sowie zusätzliche Umkehr-, Sprung- und Z100-Beispiele. [Rohereignisse](morph-m4/results/RAW.zip), [Feldkarten](morph-m4/results/FIELD_MAP.zip), [Höranleitung](morph-m4/HOERANLEITUNG.txt). SMF960PPQ mit Rückleseprüfung und vollständiger physischer Notenbilanz. Keine manuell komponierten Ersatz-MIDIs. Hauptmelodie/GS sind für diese Begleitvergleiche ausgeschaltet, im tatsächlichen Prozessor zusätzlich geprüft.

## Technische Prüfungen und verworfener Versuch

Die neuen Feldtests verwenden für alle Blockgrößen exakt dieselben zeitgestempelten Steuerwerte. Ein anfänglicher Treiberfehler gab je Block andere Zwischenwerte aus; der Ein-Velocity-Unterschied war deshalb keine Engine-Regression. Dieser Treiber ist korrigiert, keine Notenvergleichstoleranz eingeführt.

Eine zusätzliche gleitende Fortsetzungsvalidierung wurde experimentell geprüft und **verworfen**, weil sie im identischen Gegencheck eine blockabhängige Quellenentscheidung erzeugte. M3 zeigte diese Abweichung nicht. Der Produktstand bleibt bei der bisherigen stabilen Prüfung vollständiger Zyklen. Keine neue musikalische Sperre und keine Kompensation dieses verworfenen Ansatzes. Die Phasenübernahme verwendet weiterhin den vorhandenen Sequenzursprung, ohne eine neue Zeitrepräsentation.

Die abschließenden gezielten lokalen/Windows-Nachweise werden unten ergänzt. Kein vollständiger zusätzlicher Linux-/Sanitizer-Zyklus.

## Grenzen und Folgeplanung

M4 ist ein begrenzter gemeinsamer Hörstand für zwei strukturell verschiedene Profile. Die musikalische Qualität der Erweiterung ist noch nicht praktisch abgenommen. Keine automatische Vollfeld-Morphbarkeit jeder möglichen Kante; bei ungeeigneter Harmonik/Instrumentierung wirken normale Verbraucher oder musikalisch erlaubte Pausen. Keine neue verpflichtende ARP-, GS-, Bass- oder Vordergrundaktivität. Andere Profile und das musikalische CUSTOM-Verhalten bleiben unverändert.

M6 ist nur vorgemerkt: persönliche Felder dürfen beim Speichern oder durch bewussten manuellen Berechnungsauftrag vorberechnet werden. Beziehungen können mit20/30/50 oder mehr Spielarten gespeichert und bei Änderungen gezielt aktualisiert werden; keine zwingende Echtzeit-Paaranalyse bei jedem Edit. **Keine CUSTOM-Morphing-Implementierung, kein Vorgriff auf M5/M6/M7.** Offizielles Release4.0 unverändert, kein Tag. Nach dem gemeinsamen geprüften Windows-Hörbuild Entwicklungsstopp zur Anwenderabnahme.

## Lokaler Abschluss

M4-Implementierung `fe9f169`, zusätzlicher strenger physischer Haltetest separat gesichert. **15 gezielte lokale CTest-Gruppen** bestehen, ohne Fehler oder ausgelassene Tests. Darin enthalten: neue M4-Feldmatrix mit allen16 normalen Beziehungen, zwölf Tonarten, Z0/50/100, langsamer Fahrt/Umkehr/Sprüngen, Blockgrößen64/128/1024/3600, manuellen Bass-/Flächen-/ARP-Eingriffen, Follow EIN/AUS und Stop/Seek/Loop-Sprüngen. Native Morricone-Quelllagentests bleiben von der automatischen Interpretation isoliert; ihre exakten Noten-/Bindungsasserts bestehen unverändert. Die alte Barry-Unverändertheitsprüfung nimmt nur die jetzt ausdrücklich aktivierten zwei Profile aus; ihre tatsächlichen M4-Pfade haben eigene Tests. Andere Profile bleiben separat bytegleich geprüft.

Die tatsächliche Pluginprüfung besteht mit60 M4-Live-/Export-Fällen, CC, Swing, optionalem Vordergrund, zwölf Tonarten, eingeschränkten Registern und Bass−2 Oktaven. Zusätzlich24 alte Barry-,48 M3-,48 Öffnungs-Prozessorfälle sowie Transport, HARMONIE HALTEN und CUSTOM-GUI in beiden Themes. C++- und C-Heap-Allokationswachen und physische Notenbilanzen bleiben aktiv. 46 gezielte Authoring-Prüfungen bestehen. Kein vollständiger zusätzlicher Linux-/Sanitizer-Zyklus.

Konkreter Haltetest: Auf H056/H004 bleibt der anfängliche Ton **D74** bei Sprung/Umkehr über alle vier ersten harmonischen Felder physisch liegen; geprüft in allen12 Transpositionen. Im tatsächlichen langsamen H009/H051-Beispiel klingt **E64 von q24 bis q60** ohne Neuanschlag weiter, während sich der harmonische Zusammenhang ändert. Diese Werte stammen aus den gespeicherten MIDI-Ereignissen. [Quellen-/Periodentraces](morph-m4/local/SOURCE_USAGE.json) und [vollständige Ereignis-/Ursprungsbeobachtung](morph-m4/local/SOURCE_TRACE.zip) unterscheiden tatsächlich verwendete Quellen von bloßen Empfehlungen. Die unveränderten vollständigen Zyklen dürfen bei unvereinbarer Harmonie regulär ersetzt werden; gleiche IDs allein beweisen keine harmonische Phasenkompatibilität.

Zusätzlich wurde ein echter Warm-Loop-Fehler sichtbar und als **`764a5ed`** separat korrigiert: Zukunftsfenster von TU/Lead und zukünftige Sequenzursprünge dürfen nach einem Rücksprung nicht bis zur alten Zeit blockieren. Der strenge ursprüngliche TU-Test besteht wieder einschließlich frühem q4-Fenster und erhaltenem Motiv. Gültige bestehende Ursprünge bleiben, Stop/Fortsetzen bleibt ausgenommen; keine Löschung musikalischer Erfahrungen. [Fehler und Nachweis](morph-m4/local/WARM_LOOP_FIX.md). Vor der späteren Samplegrenzenkorrektur blieben die normalen108/90 Vergleichsströme unverändert; die gezielte Korrektur betrifft zuvor fehlerhafte Wiedereinstiege, nicht neue musikalische Regeln.

[Maschinenlesbarer lokaler Prüfbeleg](morph-m4/local/VERIFICATION.json). Der gemeinsame Windows-Meilenstein wird erst nach seinen tatsächlichen Prüfbelegen als bereitgestellt gemeldet.

## Windows-Bau: erster Anlauf

Der erste Lauf [47617167448](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47617167448) auf `0e3d87d` scheiterte vor den Funktionstests: Im neuen Diagnoseprogramm fehlte der direkte `<string>`-Include für `std::to_string` unter MSVC. Dies wird ausschließlich im Testprogramm korrigiert; Source- und Datenbäume bleiben unverändert. Kein ungeprüftes Paket aus diesem Lauf wird als Hörbuild ausgegeben. Der gemeinsame gezielte Windows-Lauf wird danach vollständig erneut ausgeführt.

## Zweiter Windows-Anlauf und gezielte Freigabekorrektur

Der zweite Lauf47618130965 auf180b073 bestand56/57 gezielte Funktionsgruppen,9/9 LIVE-Gruppen, den echten CUSTOM-OS-Maustest und pluginval Strictness8, wurde aber wegen des gescheiterten strikten Ausdrucks-/Blockvergleichs nicht freigegeben. Kein Paket aus diesem roten Lauf wird als geprüft geliefert.

Der nach sauberem lokalen Neubau reproduzierte Befund ist eine ausschließlich technische Note-off-Korrektur: Der vorhandene Dispatcher klammerte eine geswingte Freigabe am Ende eines kleinen Audioblocks um ein Sample zu früh. Eine Freigabe, deren gerundetes Sample zum nächsten Block gehört, bleibt jetzt dort in der bestehenden Notenverwaltung vorgemerkt. Keine neue Uhr/Queue, kein Verschieben von Planungs-/Onsetterminen, keine Änderung von Tonhöhen, Gates im musikalischen Tickplan, Velocity oder CC. Separater Commit **03d62ff**. Der gezielte Fünf-Puffer-Grenztest und der vollständige Ausdrucksvergleich bestehen lokal. [Befund, fehlgeschlagene Originalbelege und gezielte Nachprüfung](morph-m4/local/windows-release-boundary/FINDING.md).

Die dabei zusätzlich gestartete alte `Execution`-Gesamtprüfung scheitert an einer bereits im eingefrorenen67fa5c1 vorhandenen Kaltstart-Erwartung (q16,5: Sample0 statt erwarteter36000). Keine Änderung dieser Transportlogik und keine Abschwächung dieser Assertion. Der neue gezielte Test `ExecutionReleaseBoundary` wird separat ausgeführt; der gemeinsame Windows-Meilenstein enthält damit58 statt57 gezielte Gruppen. Keine Behauptung einer vollständigen Linux-/Gesamtsuite-Abnahme.

Nach der Freigabekorrektur sind die betroffenen Testprogramme einschließlich des tatsächlichen Plugin-Prozessors neu gebaut: **14 gezielte lokale Gruppen bestehen** (sechs Kern-, sechs Prozessor-, zwei Ausdrucks-/Freigabegruppen), jeweils ohne Fehler oder Skip. Die konkreten XML-/Textbelege liegen beim Freigabebefund. Die ursprünglichen15 Gruppen bleiben als eigener vorheriger Prüfstand gekennzeichnet. Die28 MIDI-A/B-Payloads sind nach Neuberechnung unverändert. Der abschließende Windows-Lauf47620540856 prüft den gesicherten Quellstand03d62ff; die abgeschlossenen Belege stehen unten.

## Geprüfter gemeinsamer Windows-Hörstand – 6. Dezember 2026

**Build03d62ffbbadcccff745835dfe03ba01f1e1b5d13**, Branch `develop/musical-morphing-m4`. Der spätere Dokumentationsabschluss ändert Source, Daten, Tests, Buildkonfiguration und Prüfscripts nicht. [Grüner Windows-Lauf47620540856](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47620540856).

- **58/58 gezielte Windows-Funktionsgruppen**,0 Fehler,0 ausgelassen; Original-XML selbst heruntergeladen und ausgewertet. Einschließlich M4-Kern/Prozessor, Morricone, Dark Synth, unabhängiger Sequencer, altem Barry/M3, Ausdruck, exakter Freigabegrenze und echtem CUSTOM-OS-Maustest in beiden Themes.
- **9/9 tatsächliche LIVE-Prüfgruppen** mit zwei Plugininstanzen bestanden.
- **pluginval Strictness8: SUCCESS**. Keine Übernahme eines ungeprüften Pakets aus den beiden vorherigen roten Läufen.
- **7/7 Paketprüfer-Tests**, Versions-/PE-Architekturprüfung und unabhängig erneut geprüftes heruntergeladenes Installations-ZIP: CRC, Verzeichnisstruktur, AMD64, Version4.0 und SHA-256 stimmen.

[Direkter Windows-x64-VST3-DEV-Download](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47620540856/artifacts/15976311247). Das GitHub-Artefakt enthält das eigentliche Paket `Stromscore-v4.0-DEV-03d62ff-Windows-VST3.zip` und seine Prüfsumme. Reguläre Artefaktaufbewahrung30Tage; die musikalisch abgenommenen älteren Referenzpakete bleiben davon unabhängig dauerhaft im Repository.

SHA-256 des eigentlichen Installations-ZIPs: `da78bd4d53d7e7c9472c4ceb419280d40a512d2a50c687973d4914def3c3f055`.

[Maschinenlesbarer Windows-Abschluss](morph-m4/windows/VERIFICATION.json), [Original-Test-XML](morph-m4/windows/results.xml), [LIVE-Beleg](morph-m4/windows/live-results.json), [pluginval-Protokolle](morph-m4/windows/pluginval/), [Paketprotokoll](morph-m4/windows/package-workflow.log). Quell- und Datenbäume sind gegen den tatsächlich gebauten Commit geprüft. Kein erneuter Build nur für diese Abschlussdokumentation.

### Kurzinstallation und Einstieg in die Hörabnahme

Studio One schließen. Das heruntergeladene GitHub-Artefakt und anschließend das darin enthaltene eigentliche Testpaket entpacken. Den vollständigen Ordner `Stromscore.vst3` nach `C:\Program Files\Common Files\VST3\` kopieren. Studio One neu öffnen beziehungsweise Plugins neu einlesen. Das Paket enthält ein VST3-Ordnerbundle, keinen separaten Setup-Assistenten.

AUTO für Fläche/Bass/ARP, Follow EIN, DICHTE100, WECHSEL nächster Schlag, HARMONIE HALTEN AUS, zunächst UNRUHE0; 4/4/D/100BPM erleichtert den direkten Vergleich. Zuerst ohne Hauptmelodie/GS hören, anschließend beide optional zuschalten. Langsam vor/zurück fahren, danach dieselben Ziele direkt anspringen:

- Morricone: **50/30 ↔45/30** (Gemeinsamton/Funktionsentwicklung), **75/30 ↔70/35** (plagaler Weg). **35/30 ↔40/35** für die Schluss-None; das letzte harmonische Feld abwarten.
- Dark Synth: **25/30 ↔35/70** (Puls-/Registerentwicklung), **30/55 ↔40/50** (Textur), **30/55 ↔57/30** (unabhängige vollständige Zyklen), **15/20 ↔33/35** (Drone zur Bewegung).
- Danach dieselben Wege mit UNRUHE50/100 vergleichen. Die vollständige [Höranleitung](morph-m4/HOERANLEITUNG.txt) enthält alle16 Beziehungen und die [28 tatsächlichen MIDI-A/B-Hördateien](morph-m4/results/MIDI_AB.zip).

M4 bleibt räumlich begrenzt und ist **noch nicht musikalisch abgenommen**. Andere Taktarten und nicht deklarierte Nachbarschaften verwenden reguläre Übergänge. Sehr enge Instrumentenregister können Figuren weiterhin musikalisch korrekt ausschließen. Der alte vollständige Execution-Kaltstartbefund bleibt ausdrücklich dokumentiert; dies ist eine gezielte DEV-Meilensteinprüfung, keine behauptete vollständige Linux-/Sanitizer-/Gesamtabnahme.

M3 und frühere Referenzen sind erhalten, V11 bleibt ausgeschlossen, M6 ist nur vorgemerkt. Offizielles Release4.0, Tags und Homepage werden nicht verändert. **Entwicklungsstopp zur praktischen Hörabnahme; kein Beginn von M5/M6/M7.**
