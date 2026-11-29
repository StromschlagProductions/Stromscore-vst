# STROMSCORE 3.0 – technischer Abschlussbericht

Musikalische Referenz: **5ed30a1**, bisherige Dokumentation **ce7ffeb**. Die positive Studio-One-Abnahme aller sieben Stile ist in [ACCEPTED_REFERENCE.md](ACCEPTED_REFERENCE.md) festgehalten. Die kreative Entwicklung ist eingefroren. Der Produktquellstand ist eingefroren. Die nachfolgend ausgewiesenen technischen Abschlussprüfungen sind bestanden. Der geprüfte Windows-Installationssatz trägt Version 3.0; die anschließend ausdrücklich freigegebene Veröffentlichung ist unter PUBLICATION.json dokumentiert.

## Nachgewiesene Fehler und begrenzte Korrekturen

### Gemeinsame MIDI-Adresse von Musik, Keyboard-Durchleitung und Einzelton-Vorhören

Der tatsächliche Prozessor reproduzierte einen zweiten Note-on ohne vorherigen Note-off, wenn eine durchgeleitete Taste dieselbe Kanal-/Tonadresse wie ein bereits gehaltener Bass verwendete. Auch die spätere Freigabe eines Besitzers durfte den anderen nicht vorzeitig beenden. Der Fehler wurde zunächst mit unverändertem Produktcode nachgewiesen.

Die bereits für Musik/Drums vorhandene Anspruchsverwaltung wird nun auch an den beiden zusätzlichen Prozessorgrenzen verwendet: Musik/Keyboard und deren Ergebnis/Einzelton-Vorhören. Jeder Besitzer gibt seinen eigenen Anspruch frei; erst die letzte Freigabe beendet die physische Note. Ein erneuter Anschlag schließt die bisherige physische Note eindeutig vor dem neuen Anschlag. Gemeinsame MIDI-Adressen können weiterhin keine voneinander unabhängigen externen Klanghüllkurven darstellen.

Die zusätzlichen MIDI-Puffer (zusammen ungefähr 192 KiB je Instanz, zusätzlich kleine feste Besitzmasken) werden in `prepareToPlay()` reserviert. Ohne Keyboard-/Einzeltonereignisse bleibt der bisherige Ereignispfad samt Reihenfolge bestehen. Generator, musikalische Planer, Kataloge und CC-Kurven werden nicht geändert. Die begründete MIDI-Abweichung betrifft ausschließlich diese zuvor fehlerhafte Überlagerung zusätzlicher Besitzer; sie ist keine neue musikalische Regel.

### Lebensdauer geöffneter Einstellungsfenster

Mit dem unveränderten Referenzcode ließ sich ein eigenständiger nativer Absturz reproduzieren: Umfangsfenster öffnen, Editor schließen, Prozessor zerstören, GUI-Nachrichten weiterverarbeiten. Das asynchron selbstverwaltete Fenster lebte nach dem Editor weiter und hielt Referenzen auf Prozessor beziehungsweise Look-and-Feel.

ASan bestätigt einen **Heap-use-after-free in `RangePanel::updateThru()` / `timerCallback()`**: Der Timer schreibt in den bereits zerstörten Prozessor. Der gesicherte Stacktrace liegt unter `validation/CALLOUT_ASAN_BEFORE.txt`.

Umfangs-, CC- und Wendungsinfo-Fenster gehören jetzt ausdrücklich zum Editor. Dessen Destruktor zerstört Fenster und Inhalt, solange Prozessor und Look noch gültig sind. Regulär geschlossene Fenster werden über den bereits vorhandenen Editor-Timer freigegeben. Kein neuer Audiothread-Aufruf und keine musikalische Änderung.

**Diese konkrete Reproduktion beweist nicht die Ursache der historischen Studio-One-Meldungen.** Dafür fehlt der damalige Host-Absturzbericht.

## Produktcode und Identität

- `Source/PluginProcessor.{h,cpp}`: ausschließlich zusätzliche Notenansprüche, getrennte Keyboard-/Einzeltonpuffer und sichere gemeinsame Freigabe.
- `Source/PluginEditor.{h,cpp}`: Fensterbesitz, sichtbare Überschrift **STIL** und Korrektur der Stil-/POP-ROCK-Melodiedokumentation.
- `VERSION`: 3.0; der geprüfte Windows-Build meldet 3.0 ohne DEV-/RC-Versionszusatz.
- Parameter-ID `komponist`, Parameterreihenfolge, Profilwerte und Selektorreihenfolge bleiben erhalten. Hersteller-/Plugin-Code, Produktname und VST3-Identität bleiben erhalten.
- Keine Änderungen an musikalischen Quelldaten, Kompositionsregeln, Schwellen, Motivgedächtnis, Bass-, Tupfer-, Stich-, Arpeggio- oder Drum-Strategien.

## Prüfwerkzeugkorrektur

Der gemeinsame Test-Allocator überschreibt `new`/`delete` mit malloc/free zur Allokationsüberwachung. Seine fehlenden nothrow-Überladungen führten bei JUCEs GUI-Fokussuche (`std::stable_sort`) zunächst zu einem ASan-Allocator-Mismatch. Das war ein Fehler der Prüfhilfe, kein Produktfehler. `Tests/TestSupport.h` paart und überwacht jetzt auch nothrow-new/new[]. Ein eigener ASan/UBSan-Nachweis prüft Zählung und Freigabe bei aktivierter Mismatch-Erkennung.

Nur zur Reproduktion des ursprünglichen, bereits gebauten Referenzprogramms wurde dessen bekannte Prüfhilfen-Mismatch-Erkennung gezielt deaktiviert; Use-after-free-Erkennung blieb aktiv und lieferte den obigen Stacktrace. Die korrigierten Produktprüfungen verwenden die vervollständigte Prüfhilfe und die normale aktivierte Mismatch-Erkennung. Leak-Prüfung und GUI-Laufzeitbibliotheksgrenzen werden in den endgültigen Sanitizer-Ergebnissen separat ausgewiesen.

## Einordnung der offenen Anwenderfälle

| Fall | Ergebnis / verbleibender Status |
|---|---|
| Historische Studio-One-Fehlermeldungen | Ohne Originalprotokoll nicht kausal zugeordnet. Weitere Anwenderdaten erforderlich, falls sie erneut auftreten. Ein separater Editor-Lebensdauerfehler wurde nachgewiesen und korrigiert. |
| Früher korrigierter negativer Arpeggio-Index | Ein Zugriff vor Arraybeginn ist grundsätzlich absturzfähig. Die bereits vorhandene Korrektur bleibt erhalten; kein Nachweis, dass genau dieser Fehler die damalige Hostmeldung verursachte. |
| Bass auf Kanal 3/4 extern nicht hörbar | MIDI-Ausgabe, Kanalnummer und hörbarer externer Patch sind getrennte Sachverhalte. Kanalnummern werden systematisch geprüft; die plausible Oktavverwechslung +2/−2 ist keine nachgewiesene Codeursache. |
| Unerwartet deaktivierte Tonumfänge | Kein vorsorglicher Default-Wechsel. Bei neuen Instanzen ist allein die Melodiebegrenzung standardmäßig aktiv; übrige Bereiche sind zunächst aus. Explizit gespeicherte Schalter und Grenzen müssen erhalten bleiben. |
| Kalter Seek ohne musikalische Vorgeschichte | Akzeptierte Einschränkung; keine erfundene Historie. Vollständiger Durchlauf und kalter Einstieg dürfen deshalb unterschiedliche historische Übergangslagen besitzen. |
| Entfernung/Deaktivierung ohne weiteren Audiocallback | Ein bereits entferntes Plugin kann keine weiteren MIDI-Note-offs senden. Reguläres Stop, Bypass und Reset werden geprüft; die endgültige Freigabe beim Entfernen bleibt zusätzlich Hostaufgabe. |

Benötigte Hostdateien und verifizierte Herstellerhinweise: [SUPPORT_DIAGNOSTICS.md](SUPPORT_DIAGNOSTICS.md). Es lagen keine Studio-One-Protokolle oder Crash-Dumps des Anwenders vor. Automatisierte JUCE-Prozessorprüfungen und pluginval ersetzen keinen tatsächlichen Studio-One-Test mit den verwendeten externen Instrumenten.

## Prüfverfahren

Die neuen Prozessorprüfungen verwenden reguläre Einstellungen und automatische musikalische Produktion, keine erzwungenen Katalogindizes als alleinigen Nachweis:

- Alle 16 MIDI-Kanäle, sieben Profilidentitäten, beide Genres; Kanalrotation vollständiger Note-/Controllerfolgen, zusätzliche manuelle Bass-/Kanalwechsel- und Abschaltresetfälle.
- Gemeinsame Musik-/Keyboard-/Einzeltonadressen und vorhandene Musik-/Drum-Ownership-Tests.
- Vollständige Parameter-Roundtrips, neun Kanäle, sechs Oktavwerte, sieben Tonumfänge, CC-Konfiguration, Drumdaten, unabhängige Instanzen, beide Looks und Editor-Lebensdauer.
- Drei gleichzeitige Instanzen, GUI- und Audioaktivität auf getrennten Threads, Parameter-/Profil-/Genrewechsel, State-Roundtrips, Drumansicht, CC-Fenster, Mute/Solo, Seek/Loop/Bypass, wiederholte Editor- und Prozessorlebensdauern.
- C++- und C-Heap-Wächter um tatsächliche Audioverarbeitung; zusätzliche ASan/UBSan- und Threadingprüfung soweit zuverlässig ausführbar.

Beschleunigt verarbeitete Samples sind keine ebenso lange reale DAW-Laufzeit. Aus bestandenen endlichen Tests folgt keine universelle Aussage über sämtliche Host-/Hardware-/Drittplugin-Kombinationen.

## Konsolidierter Prüfnachweis

Unveränderter Produktquellstand: **a8548333ee3f9f5bd6aa00d77a6ee4930d424b1a**. Spätere Änderungen betreffen ausschließlich Prüfhilfen, CI und Dokumentation. Die übernommenen Rettungskorrekturen werden nicht durch den früheren Release-Vorbereitungsstand ersetzt.

| Nachweis | Ergebnis |
|---|---|
| Reguläre lokale Kernprüfungen | 72/72 bestanden; vollständiges Protokoll unter `validation/LINUX_CORE.txt` |
| Geordnete Generator-MIDI-Regression gegen 5ed30a1 | 1.831/1.831 bytegleich; alle sieben Profilidentitäten, beide Genres, transponierte und metrische Kontexte |
| Tatsächlicher Prozessor gegen 5ed30a1 | 240/240 Ereignisstrom-Prüfsummen gleich |
| Windows-x64, Lauf 46296888577 | 74/74 Tests bestanden; pluginval Strictness 8 SUCCESS; sieben Paketprüfungen und konkrete ZIP-/Versions-/Identitätsprüfung erfolgreich |
| Aktuelle Linux-Prozessorprüfungen, Lauf 46296885901 | Release 22/22 und ASan/UBSan 22/22 bestanden |
| Instrumentierte Kernprüfungen, Lauf 46296885901 | 72/72 insgesamt bestanden: 70 aus Lauf 46296885901 plus beide vollständig wiederholten Vergleiche aus Lauf 46300999613; keine Prüfung ausgelassen |
| ThreadSanitizer-Belastungsnachweis | Drei bestandene Zyklen ohne Warnung im gesicherten Log; endlicher Test, keine universelle Race-Freiheitsgarantie |
| Isolierte Performance-Matrix | 1.328 reguläre Läufe, 1.424 Instanzdatensätze; zusätzliche 15 unverfälschte und 15 getrennt instrumentierte Nachläufe; vollständig unter PERFORMANCE.md |

Die früheren Windows-68/68- und Linux-88/88-Nachweise bleiben historische Vorprüfungen. Der früher nach 61/72 abgebrochene Sanitizer-Lauf war keine vollständige Freigabe. Die aktuelle Aufteilung umfasst jede der 72 Kernprüfungen genau einmal in vier disjunkten Gruppen; keine Prüfung wurde entfernt.

Der instrumentierte Profilwechseltest scheiterte zunächst an seinem alten globalen 60-Sekunden-Wächter unter paralleler Last, nicht an einem Sanitizer-Befund. Dasselbe alte Programm durchlief isoliert alle acht Fälle / 56 Zustände in 23,916 Sekunden. Der Wächter erkennt nun zwei Minuten ohne Prüffortschritt; die funktionalen Assertions bleiben unverändert. Die aktuellen Release- und ASan-Prozessorläufe bestehen diesen Test.

Die zwei historischen MIDI-Vergleiche kompilierten ihre alten Referenzen fest mit O2, die aktuellen CI-Prüfprogramme dagegen mit O1. GCC-15.2-Kontrollbuilds zeigen für beide betroffenen Eingaben identische alte/neue Daten bei gleicher Optimierung, mit und ohne ASan/UBSan. Nur diese zwei Prüfprogramme erhalten jetzt O2 passend zur Referenz, bei weiterhin aktiven Sanitizern und unveränderten vollständigen MIDI-Assertions. Die Unterschiede zwischen Optimierungsstufen bestehen bereits im historischen Code; sie sind keine neue Änderung der musikalischen Engine. Der vollständige Nachlauf 46300999613 besteht: Akkordbesetzung 243 A/B-Kontexte über je 128 Takte, weitere Blockgrößen und 72 transponierte Adapterfälle; Harmoniepfad 1.008/1.008 bytegleiche 64-Takt-Vergleiche plus 2.016 alternative Blockgrößenvergleiche. Tatsächliche Kommandos bestätigen finales O2 bei weiterhin aktiven ASan/UBSan-Flags. Die zulässigen 198 historischen Besetzungsänderungen vergleichen die ursprüngliche Einführung offener/reduzierter Lagen mit deren damaligem Vorgänger; sie sind keine neuen Änderungen dieses Abschlusses gegenüber 5ed30a1. Vollständige JSON-Ergebnisse und Protokolle sind unter `validation/` gesichert.

Die Prozessor-Sanitizer prüfen Speichergrenzen, Lebensdauer und undefiniertes Verhalten. Für den tatsächlichen JUCE-GUI-Prozess ist Leak-Erkennung wegen globaler Font-/Display-Caches deaktiviert; die Kernjobs haben Leak-Erkennung aktiviert. Das ist keine unbeschränkte Leak-Freiheitszusage für sämtliche externen GUI-Bibliotheken. Die C-/C++-Heap-Wächter prüfen zusätzlich tatsächliche Audiocallbacks.

## Performance und verbleibende Grenzen

Die isolierte Untersuchung und sämtliche Rohwerte stehen in [PERFORMANCE.md](PERFORMANCE.md). Sie deckt sieben SCORE-Stile und POP/ROCK, schnelle XYZ-Fahrten, CC, Drums, Transport, mehrere Instanzen und GUI-Betrieb ab. Seltene hohe CPU-Spitzen bleiben kausal nicht abschließend erklärt; ihre drei auffälligsten Kontexte wiederholten die ursprünglichen etwa 70 ms in je fünf unverfälschten Nachläufen nicht. Es wurde keine spekulative Runtime-Optimierung und keine musikalische Vereinfachung vorgenommen.

Für die praktische Abnahme zunächst 1024 Samples verwenden; 512 Samples gegebenenfalls im echten Projekt erproben. 64/128 Samples sind nicht pauschal freigegeben. Externe Instrumente sind nicht Bestandteil des CPU-Benchmarks. Positive Einzelprofil-/Funktionsprüfungen schließen die dokumentierten historischen Hostfälle und kleine Pufferüberschreitungen nicht aus.

Der heruntergeladene Windows-Installationssatz wurde erneut auf ZIP-CRC, sichere Pfade, Windows AMD64, Version 3.0 und beide unveränderten VST3-Class-IDs geprüft. SHA-256: `a5e14d96d95784cd328b5d483843c1fc613cdd92106f2e804d5499fcc236c64f`. Protokoll: `validation/WINDOWS_ARTIFACT_VERIFICATION.json`. Der Installationssatz enthält keine neuen musikalischen Strategien gegenüber der abgenommenen Referenz.


## Abschluss und Bereitstellung

Maschinenlesbare Zusammenführung: [QUALIFICATION.json](QUALIFICATION.json). Die 72 eindeutigen Kernprüfungen sind über Originalprotokolle und den vollständigen Nachlauf lückenlos zugeordnet. Die Teilprüfungen gehören zum selben unveränderten Produktquellbaum; Dokumentations- und Prüfhilfenänderungen begründen keinen erneuten Windows-/Plugin-Build.

[Geprüftes Windows-Artefakt](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/46296888577/artifacts/15324134430), darin `Stromscore-v3.0-Windows-VST3.zip`. GitHub-Anmeldung erforderlich; Artefaktaufbewahrung bis 29.12.2026. Installation und konkrete Studio-One-Kontrolle: [USER_GUIDE.md](USER_GUIDE.md). Keine kreative Weiterentwicklung und keine zusätzlichen Runtime-Optimierungen vorgenommen. Die technischen Arbeiten sind mit den ausdrücklich dokumentierten Grenzen abgeschlossen. Historische Anwenderfälle ohne Reproduktion oder Hostprotokoll bleiben als solche offen; es liegt daraus kein weiterer nachgewiesener, unkorrigierter Produktfehler vor.

## Öffentlicher Release-Download

Die Veröffentlichung über den vorhandenen Workflow ist abgeschlossen: [Version 3.0](https://github.com/StromschlagProductions/Stromscore-vst/releases/tag/v3.0), Tag/Quellstand `fd8df90`. Windows 74/74, pluginval Strictness 8 und Linux-Bestätigung auf demselben main-Commit erfolgreich. Das frisch gebaute öffentliche Paket besitzt SHA-256 `2e40b308f19fabc18cf05fe935aa88bcc88b47b9ba430ac310074b87295fb368`; die oben genannten `a5e14d…`-Werte gehören zum früheren Qualifikationsartefakt. Maßgeblicher öffentlicher Nachweis: [PUBLICATION.json](PUBLICATION.json). Website und Gesamtbundle wurden nicht verändert.
