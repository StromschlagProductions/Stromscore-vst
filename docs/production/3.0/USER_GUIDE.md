# STROMSCORE 3.0 – Bedienungs- und Installationsübersicht

Installationssatz Version 3.0 zur abschließenden Studio-One-Kontrolle; noch kein offizielles GitHub-Release. Die musikalische Referenz 5ed30a1 wurde positiv abgenommen. Technischer Prüfstatus und konkrete Grenzen: TECHNICAL_REVIEW.md. Forschungsoriginale und historische Entwicklungsberichte bleiben im Repository erhalten.

## Installation und Routing

Studio One schließen. Den bisherigen `Stromscore.vst3`-Ordner sichern und durch den Ordner aus dem inneren Windows-VST3-ZIP unter `C:\Program Files\Common Files\VST3\` ersetzen. Plugin-Identität und Parameter-IDs bleiben erhalten; Fassungen nicht parallel unter derselben Plugin-ID installieren. Studio One neu starten, bei Bedarf neu scannen. Ein bestehendes Projekt zunächst als Kopie öffnen.

STROMSCORE erzeugt MIDI. Externe Klänge und deren Artikulationen bestimmt der Anwender in der DAW. Pro Ziel eine Instrumentenspur mit STROMSCORE als Eingang und passendem MIDI-Kanal anlegen, Monitoring einschalten. Voreinstellung:

| Kanal | Ausgabe |
|---:|---|
| 1 / 2 | Fläche lang / kurz |
| 3 / 4 | Bass lang / kurz |
| 5 | Arpeggio/Bewegung |
| 6 | Tupfer: tonale kurze Impulse/Figuren |
| 7 | Stich: fester Trigger oder tonaler Akkordbezug |
| 8 | Gegenstimme/Dialog; je nach Stil auch unabhängige Sequencerfigur |
| 9 | optionale Hauptmelodie |
| 10 | optionale Drums, zwölf frei belegbare Spuren |

Kanäle sind frei zuordenbar. Gemeinsam verwendete Kanäle teilen Controller; dieselbe Kanal-/Notenadresse kann keine unabhängigen Klanghüllkurven darstellen. Die MIDI-Verwaltung erhält vorhandene Ansprüche bis zur letzten Freigabe, kann aber aus einer gemeinsamen Adresse keine getrennten Instrumente machen.

## Stil, Stimmung und Instrumente

**STIL:** Neutral, John Williams, John Barry, Jerry Goldsmith, Bernard Herrmann, Ennio Morricone, Dark Synth. Reihenfolge ist nur Darstellung; bestehende Projekte behalten ihre gespeicherten Profilwerte. SCORE verwendet die jeweiligen harmonischen, rhythmischen und motivischen Strategien. POP/ROCK verwendet seine vorhandene gemeinsame Pop-/Rock-Kompositionsstrategie; eine dort angezeigte Künstlerwahl ist keine zusätzliche Pop-Künstlerimplementierung.

Die Stilwahl schreibt keine Instrumentierung vor. Elektronische Figuren dürfen mit Orchesterklängen, orchestrale Profile mit Synthesizern gespielt werden. Wähle je Lang-/Kurz-Ziel einen passenden Patch.

Das quadratische XYZ-Feld steuert Färbung, Intensität und Unruhe. Auswirkungen hängen vom Stil und musikalischen Kontext ab. Niedrige Intensität erlaubt reduzierte/gehaltene Klänge und bewusste Pausen; Unruhe beeinflusst nicht ausschließlich die Notenzahl. Variationsnummer und Abwechslung beeinflussen Auswahl und Entwicklung. Auch bei statischem XYZ kann sich die Musik weiterentwickeln. Nicht jede Rolle muss ständig spielen; ausdrücklich basslose Vorlagen bleiben möglich.

## Rollen und Tonumfänge

Fläche, Bass und Arp besitzen automatische und manuelle Spielweisen sowie Follow-Einstellungen. Manuelle Wahl hat Vorrang vor automatischen Profilfiguren. M und S dienen der gemeinsamen Abhörmischung. Die Hauptmelodie bleibt optional und ist standardmäßig aus; Motiv-/Legatoschalter von Melodie und Gegenstimme sind unabhängig. Motive und sequenzierte Schichten bleiben an Harmonie, Rolle und Spielbarkeit gebunden.

Oktave und Tonumfang müssen zum geladenen Patch passen. STROMSCORE benennt MIDI 60 als **C3**; **C0–G3 entspricht hier MIDI 24–67**. Die Oktavnamen externer Patches oder DAW-Einstellungen können abweichen; maßgeblich ist die MIDI-Notennummer. −2 statt +2 bedeutet vier Oktaven Unterschied. Mit deaktivierter Begrenzung können korrekte MIDI-Noten außerhalb des externen Instruments liegen. Die Engine kennt dessen tatsächliche Patchfähigkeiten nicht automatisch. Verbindliche ganze Figuren werden passend platziert oder ausgelassen, nicht durch beliebige Einzeltonfaltung erzwungen.

Im Umfangsfenster lassen sich Grenzen einstellen oder mit zwei Keyboardtasten anlernen. Optionales Keyboard-Durchleiten gilt nur bei geöffnetem Fenster. Einzelton-Vorhören hilft beim Prüfen des externen Patches. Der große VORHÖREN-Schalter erzeugt dagegen einen einfachen internen Testklang, bei gestoppter DAW ohne musikalische MIDI-Ausgabe an externe Instrumente.

**Stich Fest:** frei wählbare unveränderte Triggernote. **Stich Akkord:** tonaler Akzent im aktuellen harmonischen Kontext, keine zusätzliche permanente Fläche. Stich und Tupfer bleiben unterschiedliche Rollen.

## CC und Drums

MIDI / CC ist orange, wenn globale CC-Ausgabe aktiv ist. Dynamik und Ausdruck verwenden standardmäßig CC1/CC11; Zuordnung und kanalbezogene Wertebereiche lassen sich einstellen. Bei EIN → AUS werden einmalig die letzten verwendeten Controller auf 127 zurückgesetzt, unabhängig von den gespeicherten Bereichen. Anschließend bleibt die automatische CC-Ausgabe aus. Bereits vorhandene intensitätsbezogene Kurven bleiben erhalten; eine neue orchestrale Phrasierung ist kein Bestandteil von 3.0.

DRUM SEQ öffnet den Editor. Drums sind zunächst aus. Zwölf Spuren besitzen Notennummer, Velocity, Namen und Mute; die 16/32 Steps bleiben beim Längenwechsel gespeichert. Linksklick setzt/löscht, Rechtsklick setzt den Akzent. Vorgefertigte Basispatterns sind ein Ausgangspunkt, keine neuen Stilprofile. DRUMS M/S und MIDI-Lampe zeigen Abhörmischung bzw. tatsächliche Ausgabe; Spur-Mutes bleiben wirksam. Löschen/Ersetzen wird bestätigt. Drums folgen der absoluten Hostphase; Patternlänge ist vier bzw. acht Viertel, nicht automatisch ein oder zwei beliebige Hosttakte. Hosttempo bleibt maßgeblich.

## Szene, Fahrt, Export und Wiederherstellung

Unbegrenzte Wiedergabe ohne Aufbau/Fahrt ist ausdrücklich unterstützt. Optional steuern Einstieg, Aufbau, Szenenlänge und Ende einen begrenzten Ablauf. Die Fahrt führt zwischen Stimmungen und Wegpunkten; manuelle Eingriffe und Ankunft werden nach bestehender Logik übernommen. Die aktuellen Regler und ausführliche Tooltips beschreiben die verfügbaren Optionen.

MIDI-Datei per Drag & Drop in die DAW ziehen: neue Szene mit aktuellen Einstellungen und gewählter Länge, inklusive aktivierter Drums und CC. Das ist kein Mitschnitt vergangener Keyboardeingaben oder zukünftiger Hostautomation. Eine Live-Automationsfahrt in der DAW als MIDI aufnehmen. Gleichheitstests von Live und Export beziehen sich auf identische Startbedingungen und identische konstante Einstellungen.

Parameter, Kanal-/Oktav-/Range-Einstellungen, CC-Konfiguration, Drum-Pattern/Abhörzustände, Look und Fenstergröße werden im Projekt gespeichert. Bestehende Projekte und Presets zusätzlich praktisch prüfen. Beide Looks und Größen von 50–300 % bleiben vorhanden.

Kaltes Seek kennt keine tatsächlich zuvor gespielte musikalische Vorgeschichte. Es erfindet diese nicht; Übergangslagen und Motivhistorie können daher von einem vollständigen Durchlauf abweichen. Beim Entfernen/Deaktivieren eines Plugins ohne weiteren MIDI-Verarbeitungsschritt ist auch die Notenfreigabe des Hosts relevant. Bypass und reguläre Stop-/Reset-/Kanalwechsel werden separat geprüft. Externe Instrumente und deren Ausklänge sind vom MIDI-Notenstatus zu unterscheiden.

## Kurze abschließende Studio-One-Abnahme

1. Neues Projekt mit 4/4 und 100 BPM anlegen. Alle neun MIDI-Ziele sowie bei Bedarf Drums routen. Bass 3/4 und AR 5 bewusst mit sicherem Patchregister testen; zuerst tatsächliche MIDI-Notennummern, dann externe Hörbarkeit vergleichen.
2. Ohne Fahrt/Aufbau mehrere Minuten je Stil spielen, XYZ statisch halten und bewegen. Anschließend SCORE/POP-ROCK, Varianten und Stile während laufender Wiedergabe wechseln. Die musikalisch abgenommene Begleitung muss wiedererkennbar bleiben.
3. M/S, Drum-M/S und feste/tonale Stich-Ausgabe prüfen. CC mit kleinen gespeicherten Bereichen einschalten, ausschalten und den einmaligen 127-Reset am MIDI-Monitor beobachten; gespeicherte Bereiche dürfen nicht wechseln.
4. Umfangs- und CC-Fenster öffnen, Editor schließen und erneut öffnen. Beide LOOKs, Skalierung und Drumansicht testen. Ein Projekt mit bewusst verschiedenen aktivierten Tonumfängen, Kanälen, Oktaven und Drumsteps speichern; Studio One vollständig schließen, neu starten und das Projekt vergleichen.
5. Stop/Start, Seek, Loop und Bypass mit gehaltenen Klängen prüfen. Bei einer erneuten Fehlermeldung unmittelbar Diagnosebericht und Crash-Dump sichern; siehe SUPPORT_DIAGNOSTICS.md. Die Bereitstellung des Installationssatzes erzeugt noch keinen offiziellen Versionstag und kein GitHub-Release.
