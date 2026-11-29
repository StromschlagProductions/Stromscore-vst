# STROMSCORE 3.0 RC – technischer Abschlussbericht

Musikalische Referenz: **5ed30a1**, bisherige Dokumentation **ce7ffeb**. Die positive Studio-One-Abnahme aller sieben Stile ist in [ACCEPTED_REFERENCE.md](ACCEPTED_REFERENCE.md) festgehalten. Die kreative Entwicklung ist eingefroren. Dieser Bericht begleitet einen Release Candidate, keine endgültige Produktionsfreigabe.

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
- `Source/PluginEditor.{h,cpp}`: Fensterbesitz und sichtbare Überschrift **STIL**.
- `VERSION`: 3.0; der Windows-Build ergänzt RC1 und Quellcommit.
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

## Noch einzutragende endgültige Mess- und Prüfergebnisse

Die lokalen Gesamtergebnisse, exakten Referenzvergleiche, isolierten Performance-Messungen und der heruntergeladene Windows-RC werden vor Abschluss dieses Berichts ergänzt. Diese Arbeitsfassung meldet noch keine bestandene endgültige Produktionsprüfung.
