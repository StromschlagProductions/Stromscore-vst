# M6.2 – Umsetzungsbericht

## Referenz und getrennte Schritte

Die praktische Studio-One-Abnahme von `121671b` ist in [ACCEPTED_REFERENCE_121671b.md](../ACCEPTED_REFERENCE_121671b.md) dokumentiert. Der dauerhafte Referenzbranch `reference/accepted-121671b` enthält denselben Source-/Datenbaum wie121671b sowie Installer, musikalische Referenzen und Performance-Belege. Laptop-Test, Startlast und seltene Linux-Ausreißer bleiben offen; Performance-Arbeit vorläufig abgeschlossen.

RISS ist separat in `93ce564` korrigiert: Basis-Velocity 67–105 statt 72–120, unveränderte relativen Abstufungen, Tonhöhen, Einsatzplanung und Dauern. Kein separater RISS-Windows-Build.

M6.2 wurde in getrennt gesicherten Schritten umgesetzt: gemeinsame Vorbereitung/Performer `532d2e3`, tatsächlicher gehaltener Zwischenklang `c2d7936`, stabile portable Farbfamilien-Provenienz `b6accd5`, nachgewiesene Zuordnung des musikalischen Quellkontexts statt der Feldadresse `f8bb321`. Sämtliche Arbeit liegt auf `develop/musical-morphing-m6-2`.

## Hörbar neu

MORPHING BERECHNEN erkennt jetzt kompatible harmonische Farbstimmenbeziehungen aus den **wirklich gespeicherten vollständigen Akkordfolgen**. Gleiche Ursprungs-IDs bedeuten weder automatisch Gleichheit noch Eignung; verschiedene Herkunftsprofile sind möglich. Alle Slots, Grundtöne, Farben, expliziten Bassvorgaben und Dauern werden berücksichtigt.

Der begrenzte erste Umfang verwendet vorhandene Farbstimmenfamilien bei identischen geordneten harmonischen Ankern und Dauern. Zwischenfarben werden auf der gemeinsamen bisherigen Zeitleiste am eingestellten Wechselraster wirksam. Tatsächlich klingende gemeinsame MIDI-Tasten bleiben erhalten. Ungeeignete Nachbarschaften behalten ihre reguläre Übergabe; keine willkürlichen Zwischenakkorde, keine parallele Komposition und keine neue Uhr.

Konkreter tatsächlicher Pluginexport, 4/4, D, 100 BPM, UNRUHE 0: D/F/A bleiben 24 Takte physisch liegen (MIDI 50/65/57), während die obere Stimme C♯ 73 → C 72 → H 71 nach 12 bzw. 36 Vierteln geführt wird. Beim geometrischen Punktwechsel um Viertel 25 erfolgt kein neuer LF-Anschlag. Rückwärts bleibt die vorhandene höhere Lage erhalten: H 83 → C 84 → C♯ 85, mit durchgehaltenen D/F/A 62/77/69. Tonfolgen und vollständige CC sind aus den Produktions-MIDI-Dateien zurückgelesen und bilanziert.

Vier [MIDI-A/B-Dateien und spielbare Felder](listening/HOERANLEITUNG.txt) zeigen jeweils dieselbe reale Eingabe vor/nach Vorbereitung. [Hörpaket](listening/M62_LISTENING.zip), [tatsächliche Ereignisse](listening/EVENTS.json), [physische Bindungen und Rollenvergleich](listening/COMPARISON.json). Keine synthetisch nachkomponierten Ersatz-MIDI.

## Architektur und technische Prüfungen

[Implementierung und Codepfade](IMPLEMENTATION.md), [Performance mit Rohdaten](PERFORMANCE.md). Umfangreiche Analyse, Quell-/Cacheprüfung und Serialisierung liegen außerhalb des processBlock-Pfads. Die abgenommenen Phase2-Optimierungen bleiben erhalten.

Gezielte lokale Testgruppen `RissVelocity`, `CustomHarmonicMorph`, `MusicalMorphM6`, `ProcessorMusicalMorphM6` bestehen. Enthalten sind zwölf Transpositionen, tatsächlich gemerkte Originale und Zwischenfarben, zwei Akkorde mit unterschiedlicher Herkunft, manuelle Eingriffe/Follow, Hold und Projektrundlauf, Raster,Swing,Richtungsumkehr,Sprünge,Seek,enge Register,geteilte Kanäle,Blockgrößen und physische Notenbilanz. Zwanzig tatsächliche Live-/Export-Paare inklusive CC bestehen; RISS wird an tatsächlich ausgegebenen Velocities geprüft. Ein begrenzter ASan/UBSan-Lauf des neuen gemeinsamen Harmoniepfads besteht; keine erneute vollständige Linux-/Sanitizer-Abnahme.

Die nachgewiesene SpeicherabweichungQuell-X/Y 30/20 → falsch 38/10 ist gezielt korrigiert: Neu gemerkte abgeleitete Spielarten speichern nun wieder30/20, nicht die freie Feldadresse. Dadurch bleiben Quellintensität und Registerpräferenz beim Wiederaufruf erhalten. Die laufende Morphing-Ausgabe und die vier Hörbeispiele bleiben bytegleich. Bestehende gespeicherte Felder werden nicht nachträglich umgedeutet.

## Bewusste Grenzen

Dies ist keine freie Harmonisierung beliebiger Paletten. Verschiedene Grundton-/Bassfolgen oder Dauern, unabhängige Schichten/Sequenzen/Pedale und gebundene Quelllagen werden nicht künstlich vermischt. Keine automatische Phasensuche für fremde Zyklen. Der bestehende CUSTOM-Morphing-Zugang bleibt auf 4/4 begrenzt; andere Taktarten behalten ihre reguläre Ausgabe. Alte gültige M6.1-Texturpläne bleiben zunächst Texturpläne; für neue harmonische Analyse erneut MORPHING BERECHNEN drücken.

Das exakte Sichern eines aufgeführten Zwischenklangs mit HARMONIE HALTEN ist bei laufender Wiedergabe einschließlich Projektneuladung geprüft. Für eine präzise Zwischenfarbe den Schalter vor STOP aktivieren oder MERKEN verwenden; eine erst im Stillstand neu gesetzte Halteabsicht ohne aktuelle klingende Quittung ist nicht als vollständige Aufführungshistorie zu verstehen. Kalter Einstieg rekonstruiert keine unbekannten früheren Feldgesten.

Musikalische Qualität bleibt bis zur erneuten Studio-One-Hörabnahme vorläufig. M6.3, M7 und ORCHESTRAL COLOURS sind nicht implementiert. Letzteres ist mit DRUMS/Kanal 10 und möglichen 11/12 ausschließlich vorgemerkt. Release 4.0, Tags und Homepage bleiben unverändert.

## Windows-Abschluss

Der Vorläufer `b6accd5` wurde in Lauf `47901665528` vollständig erfolgreich geprüft: 70 native Tests, echte LIVE-Prüfung, Paketprüfung, pluginval 8 und native Paarmessungen gegen121671b. Die Performance-Messdaten sind dauerhaft erhalten. Der endgültige Quellkontext-Fix `f8bb321` ist in Lauf `47907351022` vollständig grün: 70/70 native Tests ohne Skip, neun LIVE-Gruppen, sieben Paketprüfer-Tests und pluginval Strictness 8. Das heruntergeladene Installations-ZIP ist zusätzlich hinsichtlich CRC, Struktur, AMD64, Version und SHA256 geprüft und dauerhaft gesichert. [Download, Installation und Prüfnachweis](windows/README.md). Entwicklungsstopp zur praktischen Hörabnahme. Frühere GitHub-Startfehler ohne gestarteten Job sind ausdrücklich als Infrastrukturvorfall protokolliert.
