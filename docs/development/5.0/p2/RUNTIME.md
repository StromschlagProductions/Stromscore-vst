# STROMSCORE 5.0 DEV – Automatic Articulations P2

Implementierungsstand auf P1-Runtime 852703c, separater Branch `develop/orchestral-colours-p2`. 9. Dezember 2026. **Lokale Kern-, Prozessor-, GUI-, P1-Vergleichs- und Sanitizer-Prüfungen bestanden; abschließende Windows-Abnahme läuft noch.**

## Bestätigte Belegung und offene Eigenschaften

Der Anwender hat für Abbey Road One Orchestral Foundations Horns, Trumpets und Low Brass dieselbe Belegung mitgeteilt: Long MIDI 0, Short Staccatissimo 1, Short Marcato 2, Short Tenuto 3, Swells Short 4, Medium 5, Long 6. Diese drei mitgelieferten Vorlagen sind umgesetzt. MIDI 0 ist eine gültige Taste, leer/-1 bedeutet nicht zugeordnet.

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

Die Kernprüfung besteht für die vorbereiteten Blechkontexte in zwölf Tonarten, 0/10/50 ms Vorlauf, Swing, Blockgrößen 64/511, tatsächliche Note-Ownership und Positionswechsel. Der musikalische Strom ohne technische Events stimmt im geprüften 0-ms-Kernvergleich mit der festen P1-Ausführung überein; ungenutzte geänderte Zuordnungen bei Auto AUS verändern die Ausgabe nicht.

In einem negativen Entwicklungsfall mit verworfener Vorwahl unter gehaltenen Stimmen wurde eine wiederholte Deadline erkannt. Abgewiesene Vorwahlzeitpunkte werden jetzt einmalig konsumiert, während Rundung am Blockrand separat berücksichtigt bleibt; der zusätzliche Negativtest läuft durch.

Lokal sind 18 Prozessorprüfungen, die ergänzende GUI-Zustandsregression, acht Live-/Exportpaare einschließlich Drums/Swing/Keyswitches, 192 bytegleiche direkte P1-MIDI/CC-Kontrollen bei Auto AUS, 192 Performancefälle und 63 Spitzenwiederholungen bestanden bzw. erfasst. ASan/UBSan des migrierten Artikulationskerns und des tatsächlichen neuen Prozessor-/Export-/Lern-/GUI-Tests blieb einschließlich Leakerkennung fehlerfrei. Die Performancezahlen enthalten weiterhin einzelne Budgetüberschreitungen; sie sind keine harte Echtzeitgarantie. Die ursprüngliche Kontrollreihe war eine Ereignisprüfung; ein Teil ihrer Laufzeitmessungen fiel in eine lokale Linkphase. Die separate Performance-Reihe und die Wiederholungen liefen ohne parallelen lokalen Build. Die letzte Änderung betrifft allein den GUI-Auto-Schalter: Er bewahrt inzwischen extern geladene Einstellungen anderer Instrumente. Kern, Prozessor-Audiopfad und Vergleichsprobe sind gegenüber dem dokumentierten Quellstand unverändert. Offen ist der integrierte Windows-Build einschließlich pluginval Strictness 8. Akustische Studio-One-Abnahme bleibt anschließend Aufgabe des Anwenders. Die unabhängige 4.x-Linie und das offizielle Release werden nicht verändert.
