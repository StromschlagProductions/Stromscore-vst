# STROMSCORE 5.0 DEV – Automatic Articulations P2

Implementierungsstand auf P1-Runtime 852703c, separater Branch `develop/orchestral-colours-p2`. 9. Dezember 2026. Runtime **97f5f0f**. **Technische Abnahme abgeschlossen; der integrierte Windows-Hörbuild ist bereit.** [Download und Herkunft](WINDOWS.md), [Studio-One-Anleitung](HOERTEST.md), [Leistungsdaten](PERFORMANCE.md).

## Bestätigte Belegung und offene Eigenschaften

Der Anwender hat für Abbey Road One Orchestral Foundations Horns, Trumpets und Low Brass dieselbe Belegung mitgeteilt: Long C-2, Short Staccatissimo C♯-2, Short Marcato D-2, Short Tenuto D♯-2, Swells Short E-2, Medium F-2 und Long F♯-2 (absolute MIDI-Noten 0–6). Diese drei mitgelieferten Vorlagen sind umgesetzt. MIDI 0 ist eine gültige Taste, leer/-1 bedeutet nicht zugeordnet.

Unmittelbare Umschaltung und Erhalt bereits klingender Noten gelten **als Arbeitshypothesen**, nicht als vollständiger akustischer Prüfnachweis. Die Vorlagen kennzeichnen das Umschaltverhalten als ungeprüft. Tatsächlicher Vorlauf und Sampleverhalten werden in Studio One abgenommen. Thematic Horns, Thematic Trumpets und Grand Brass erhalten weiterhin keine erfundenen Vorbelegungen.

## Musikalische Anbindung

Die bisher vorbereiteten Blechgedanken erhalten eine bibliotheksunabhängige Artikulationsabsicht. Getragene Choral-/Blockstimmen bleiben Long. Beim bestehenden lyrischen Hornruf OC-B02 werden die kurzen Noten gezielt Tenuto bzw. Staccatissimo, die langen Rufteile bleiben Long. Kurze punktierte Trompetengesten unterscheiden die sehr kurze Note von Marcato. Die abgesetzten Low-Brass-Impulse OC-B04 nutzen passende kurze Techniken. Keine Auswahl ausschließlich nach XY, UNRUHE oder Velocity, kein neuer Materialwurf, keine zusätzliche Aktivitätsquote.

P1-Tonhöhen, Dauern, Pausen, Besitz und Rollenübernahmen bleiben die Grundlage. Insbesondere keine heimliche Verlängerung der auf 480 Ticks begrenzten P1-Trompetenpartitur. Swells sind getrennt zuordenbar, werden ohne bestätigten Sample-/Dauervertrag noch nicht automatisch gewählt. Die vorhandene Thematic-Horns-Legato-Gegenstimme bleibt unverändert.

## Konfiguration

ARTIKULATIONEN ersetzt bei den drei neuen Blechgruppen die bisherige Patchzeile; keine zusätzliche permanente Zeile und keine veränderten Kastenhöhen. Auto ist bei neuen Instanzen AUS. Fest bedeutet manuell passend gewählten Patch ohne automatische Schaltbefehle.

Auf ausdrücklichen Anwenderwunsch erscheinen die Tasten primär als Notennamen (C-2, C♯-2, D-2 usw.); die eindeutige absolute MIDI-Nummer steht ergänzend im Tooltip. C-2 ist MIDI 0, C3 ist MIDI 60. Alle sieben Tasten sind absolut editierbar, einzeln per MIDI lernbar und als eigenes `.strominstrument`-Profil speicher-/ladbar. Vorlagen lassen sich jederzeit wiederherstellen. Vorlauf 0–500 ms, Pulsdauer 1–500 ms und technische Velocity sind konfigurierbar; alternativ bleibt die Umschalttaste bis zum nächsten Wechsel gehalten. 30 ms Pulsdauer und Velocity 96 sind technische Ausgangswerte, keine bestätigten Herstellervorgaben. Der Prüfstatus der Umschalteigenschaften bleibt getrennt von der bestätigten Tastenbelegung.

Projektzustand speichert die konkrete Zuordnung und den Namen als Snapshot. Laden/Speichern/Validierung erfolgen außerhalb des Audiothreads. Der Callback liest einen kohärenten atomaren Snapshot; bei gleichzeitiger Veröffentlichung bleibt der vorherige vollständige Snapshot gültig. Kein globaler veränderlicher Instrumentenzustand zwischen Instanzen. Die Schalter sind technische Instrumentenkonfiguration, keine neuen kreativen DAW-Regler.

## Ausführung und Grenzen

`Event.type=2` kennzeichnet technische Keyswitch-On/Offs. Sie durchlaufen keine Musiktransposition, Registerfaltung, Harmonie-/Dichte-/Motivprüfung oder Vorschau und zählen nicht als musikalische Aktivität. Sie bleiben bis hinter die Zusammenführung von Musik, Keyboard, Audition und Drums getrennt typisiert. Die gemeinsame finale Serialisierung gibt fällige Note-offs, technische Umschaltung und danach musikalische Note-ons deterministisch aus. Live und Export verwenden dieselbe Zusammenführung.

Der vorhandene Dispatcher nutzt die bereits vorbereitete vollständige Blechfigur für einen positiven Vorlauf. Die technische Zeit wird aus dem tatsächlichen, gegebenenfalls bereits geswingten Musikbeginn auf der gemeinsamen 960-PPQ-Zeitbasis abgeleitet. Keine zweite Musikuhr und kein pauschales Verzögern von Musiknoten. Ein zuvor benötigter anderer Anschlag darf nicht durch zu frühes Vorwählen verfälscht werden.

Bei einem spontanen/kalten Einsatz kann die nötige Vergangenheit fehlen. Dann bleibt eine kompatible bereits gesetzte Technik erhalten bzw. die feste P1-Grundtechnik wird unmittelbar vor dem Note-on etabliert. Es wird keine Wartepause eingeschoben. Der Status meldet den nicht erfüllten Vorlauf. **Die erste Etablierung ohne Vorlauf beruht auf der genannten Arbeitshypothese; eine garantiert korrekt artikulierte erste Note bei zwingend positivem externem Patchbedarf wird nicht behauptet.** Diese physikalische Grenze wird durch einen einstellbaren Wert nicht aufgehoben.

Eigene gehaltene technische Tasten erhalten sichere Freigaben bei Stop, Bypass, Zustand-/Kanal-/Konfigurationswechsel und Ressourcenfehlern. Musikalische Noten werden zur bloßen Erzwingung einer Technik nicht abgebrochen. Projektanfang, Seek und Loop stellen aus der bestehenden musikalischen Rekonstruktion den benötigten Zielzustand neu her. Kein historisches Replay alter Schaltbefehle. Bei ausdrücklich als unvereinbar markierter Umschaltung unter gehaltenen Stimmen bleibt die bisherige Technik bestehen.

Für die erste Auto-Stufe muss der konfigurierte Zielkanal konfliktfrei sein. Geteilte STROMSCORE-Ausgangskanäle, Drums oder aktives Keyboard/Audition auf dem Ziel sowie Kollisionen geplanter Musiktöne mit den konfigurierten KS-Tasten führen zur festen bisherigen Aufführung mit sichtbarem Konfliktstatus, nicht zu einer Kanalumleitung oder einem musikalischen Aussetzer. Externe weitere Plugins/andere Instanzen auf demselben DAW-Ziel kann STROMSCORE nicht automatisch erkennen.

Die vollständige Register-/Keyswitch-Verträglichkeit wird beim vorbereiteten Satz geprüft. Die Vorausschau verwendet diese Ergebnisse nur bei identischen Tasten, Tonart, Oktave und Registergrenzen; eine binäre Onsetsuche ersetzt wiederholte Vollscans. Bei Auto AUS wird keine solche Quellprüfung ausgeführt. Technische Konfigurationsänderungen starten keine unabhängige Pianozelle neu.

Die vorhandene CC-Dynamik/Expression und deren AUS-Reset bleiben zuständig ausschließlich für ihre eigenen Controller; Keyswitches sind keine CCs. Noch keine automatische Artikulations-CC-Ausgabe. Keine Abhängigkeit von Studio One Sound Variations. MERKEN/CUSTOM/ALTERNATIVE behalten dieselbe musikalische Quellen-/Satzidentität und speichern keine Keyswitchs als Motivnoten. LIVE meldet optional den technischen Artikulationsstatus der Blechfarben, ohne zusätzliche musikalische Claims oder Audiothread-Netzwerkzugriff.

## Prüfstand

- Windows: **91/91 Funktionstests**, **9/9 tatsächliche LIVE-Gruppen**, **pluginval Strictness 8 SUCCESS**, sieben Paketprüfer-Tests sowie ZIP-/CRC-/AMD64-/Versionsprüfung bestanden. [Finaler Workflow](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48309526461); vollständige Herkunft unter `windows/VERIFICATION.json`.
- Je **192 bytegleiche P1-MIDI/CC-Kontrollen** auf Windows und Linux bei Auto AUS, mit und ohne Palette, elf Stile und CUSTOM. Der eingefrorene Vergleichsstand ist P1 `852703c`.
- Neue Kernprüfung: zwölf Transpositionen, 0/10/50 ms Vorlauf, Swing, 64/511 Samples, 44,1/48 kHz, Register-/Oktav-/Kanal-/Mutewechsel und Seek; 328 technische Anschläge mit geschlossener Besitzbilanz. Ohne technische Events stimmt die geprüfte Kernmusik mit P1 überein.
- Tatsächlicher Prozessor: acht vollständige Live-/Exportpaare einschließlich Drums, Swing, CC und Keyswitches; Lernen von MIDI 0 im Stillstand, Projekt-/Profil-Roundtrip, Instanztrennung und GUI-Zustandswechsel. 18 lokale Release-Prozessorgruppen bestanden; nach dem isolierten GUI-Fix der neue Prozessor-/GUI-Test erneut bestanden. Beide Themes tatsächlich gerendert, Notennamen und Umlaute geprüft.
- **ASan/UBSan mit Leakerkennung**: neuer Artikulationskern und tatsächlicher neuer Prozessor-/Export-/Lern-/GUI-Test fehlerfrei. Keine vollständige Wiederholung aller historischen Tests unter Sanitizern behauptet. C++- und C-Heap-Wächter prüfen die tatsächlichen Callback-Aufrufe.
- Je 192 Performancefälle auf Windows und Linux bei 64/128 Samples und 44,1/48 kHz, zusätzlich 63 lokale gezielte Spitzenwiederholungen. Auf Windows überschreiten pro Auto-Modus 13 Startblöcke das 64-Sample-Budget; dieselbe Anzahl bereits bei P1. Keine nachfolgenden Budgetüberschreitungen in dieser Windows-Messreihe. Seltene Linux-Spitzen bleiben offen; keine harte Echtzeitgarantie. Alle Rohdaten und Grenzen stehen im [Performance-Bericht](PERFORMANCE.md).
- [Acht tatsächliche 32-Takt-A/B-MIDI-Dateien](P2_MIDI_AB.zip): gleiche musikalische/CC-Ereignisse einschließlich Zeitstempeln, zusätzliche technische Anwahlen. Die notwendige Reihenfolge gleichzeitig fälliger Off/KS/On-Ereignisse wird gesondert erläutert.

## Während der Entwicklung behobene Fehler

Eine abgewiesene Vorwahl unter gehaltenen Stimmen konnte erneut dieselbe Deadline liefern. Abgewiesene Zeitpunkte werden nun einmalig konsumiert; die Rundung am Blockrand bleibt separat berücksichtigt. Der zusätzliche Negativtest läuft durch. Unveränderte vollständige Platzierungsprüfungen werden mit vollständig abgeglichenen Eingaben wiederverwendet; kein wiederholter Quellenvollscan im Onset-Query. Technische Einstellungen starten keine Pianozelle neu.

Der Auto-AUS-Schalter im neuen Dialog konnte mit einem älteren lokalen Snapshot zwischenzeitlich geladene Einstellungen anderer Instrumente überschreiben. Er aktualisiert jetzt ausschließlich die gewählte Gruppe auf Basis des aktuellen Dokuments. Dafür besteht ein reproduzierbarer GUI-Regressionstest. Die vorläufigen CI-Läufe wurden vor Auslieferung ersetzt; sie gelten nicht als bestandene finale Abnahme.

## Verbleibende Grenzen und nächster Schritt

Die akustische Studio-One-Abnahme bleibt Aufgabe des Anwenders. Die Tasten sind bestätigt; unmittelbare Umschaltung, nötiger Vorlauf und unveränderte gehaltene Sample-Stimmen bleiben praktisch zu prüfende Eigenschaften. Swells werden noch nicht automatisch gewählt. Es gibt keine automatische Patch-Erkennung und keine erfundenen Thematic-/Grand-Brass-Zuordnungen. P1-Grenzen, insbesondere die 4/4-Blechquellen und die zurückgestellte P06-Antwortzelle, bleiben bestehen. Die feste P1-Ausführung bleibt verfügbar.

Nach Bereitstellung Entwicklungsstopp zur Hörabnahme. Die unabhängige 4.x-Linie und das offizielle Release bleiben unverändert; kein Release und kein Tag.
