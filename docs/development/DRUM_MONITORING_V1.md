# Drum Sequencer V1 – abschließende Bedienergänzung

Referenz: `f57c62a`, Branch `develop/composition-core-prototype`.

## Positive Anwenderabnahme

Der Anwender hat V1 am 29. November 2026 ausführlich in Studio One getestet und musikalisch wie funktional abgenommen: Pattern-Programmierung, externe Drum-Instrumentierung, Aktivierung, Ansichtswechsel und Zusammenspiel mit Dark Synth funktionieren zur vollständigen Zufriedenheit. Dieser Stand bleibt die Referenz des Drum-Sequencers.

## Umsetzung

Am rechten Ende der bestehenden Fahrt-Zeile stehen **DRUMS | M | S | MIDI-Lampe**. Titel, M, S und Lampe stehen exakt in den Spalten des Melodie-Kastens darunter. Keine zusätzliche Zeile, unveränderte Zeilenhöhe und Fenstergröße, keine Verschiebung der Instrumentenbereiche darunter. Die Start-/Dauerfelder sind 68 Basispixel breit und bleiben editierbar von 1 bis 4096. Kurve einschließlich „Hin und zurück“ ist kompakter angeordnet. Der Status zeigt Takt seit Szenenstart, Gesamtdauer/Restzeit oder unbegrenzten Betrieb sowie Fahrtfortschritt bzw. Warteziel. Der ausführliche bisherige Status bleibt als Tooltip erhalten.

Die neuen Abhörschalter sind normale APVTS-Boolparameter `drumMute` und `drumSolo`, beide standardmäßig AUS. Damit verwenden sie dieselbe Automation, Button-Anbindung und Projekt-/Preset-Speicherung wie die bisherigen Mute-/Solo-Schalter. Es gibt keine neuen kompositorischen Parameter. V1-States ohne diese Schalter laden sie mit AUS; gespeicherte Patterns bleiben erhalten.

- **Mute:** nimmt ausschließlich die Drum-Ausgabe aus der Abhörmischung. Laufende Drum-Ansprüche werden im nächsten verarbeiteten Block freigegeben. Pattern, Einzelspur-Mutes, Zuordnungen, Anschlagsstärken und Host-Phase werden nicht verändert.
- **Solo:** nimmt am vorhandenen Solo-Auswahlprinzip teil. Die neun musikalischen MIDI-Ziele behalten ihre bisherigen sechs Bedien-/Solo-Gruppen. Musik-Solo ohne Drum-Solo unterdrückt Drums; Drum-Solo ohne Musik-Solo unterdrückt die generierten Musikrollen; gemeinsame Solos lassen die ausgewählten Gruppen und Drums zu.
- Gruppen-Solo hat entsprechend der bestehenden `Generator::muteSoloOk()`-Auswahl Vorrang vor Gruppen-Mute. Individuelle Drum-Spur-Mutes bleiben immer gültig. Die bestehende musikalische Mute-/Solo-Implementierung wurde nicht umgeschrieben.
- Ein grundsätzlich ausgeschaltetes Drum-Modul wird durch Solo nicht aktiviert und nimmt wie eine deaktivierte Hauptmelodie nicht an der Solo-Auswahl teil.
- Gespeicherte Aktivierungen und Musik-Mutes werden niemals umgeschrieben: Die Musik bekommt ausschließlich bei alleiniger Drum-Solo-Auswahl eine vorübergehende Mute-Maske auf ihrer bereits vorhandenen Settings-Kopie. Die Wiederaufnahme folgt den bisherigen musikalischen Regeln.

Der Drum-Sequencer erhält eine separate Ausführungsfreigabe und lässt seine Host-Uhr bei Abhörunterdrückung weiterlaufen. Beim Wiederöffnen der Freigabe folgt der nächste programmierte Schlag an seiner absoluten Host-Position; kein Patternneustart und kein Nachspielen übersprungener Anschläge. Kein anderer musikalischer Algorithmus wurde verändert.

Die neue Lampe erhält ausschließlich Pulse tatsächlich zur MIDI-Zusammenführung weitergeleiteter Drum-Note-ons. Sie verwendet Farbe, Kreisform und Abklingen der vorhandenen Rollenanzeigen. Mute oder Solo-Unterdrückung schalten die Lampe dunkel; die Modulaktivierung allein erzeugt keinen Puls. Offline-Export erzeugt keine Live-Aktivität.

Der orange Titelknopf zeigt weiterhin ausschließlich **DRUMS EIN** an. Editoransicht und Aktivierung bleiben getrennt; die neuen Abhörzustände bleiben bei Ansichtswechsel erhalten. Der Drum-Editor selbst erhält keine zusätzlichen Funktionen.

## Technische Absicherung

Prozessor, Export und GUI verwenden die vorhandenen Parameter-/Notenpfade. Keine neue Engine, keine zusätzliche MIDI-Rolle, kein Dateizugriff, keine neuen Heap-Allokationen oder blockierenden Sperren im Audio-Callback. Beim Teilen einer Kanal-/Notenadresse bleibt die bestehende gemeinsame Notenverwaltung zuständig. Für unabhängig klingende Instrumente weiterhin getrennte Kanäle verwenden.

Erweitert wurden die vorhandenen Prüfungen `Drums`, `ProcessorDrums` und `ProcessorDrumGui`:

- Gemeinsame Solo-Auswahl für alle Profile und POP/ROCK, sämtliche neun Ziele, Mehrfach-Solo, Gruppen-Mute/Priorität und deaktiviertes Modul.
- Note-off-Bilanzen beim laufenden Mute-/Solo-Wechsel, auch mit einer gehaltenen Musiknote auf derselben MIDI-Adresse.
- Konkrete Wiederaufnahme ohne nachgeholte Schläge; erhaltenes Pattern und individuelle Mutes; unabhängige Instanzen; vollständige State-Wiederherstellung.
- Tatsächlicher Live-/Exportvergleich sowie Note-on-basierte Aktivität und Allokationswächter im Callback.
- Echter Plugin-Editor während paralleler Audioverarbeitung, beide Looks, 50–300 Prozent, vierstellige Eingaben, ursprüngliche Wertebereiche und unveränderte Zeilenposition.

Native Screenshots der neuen Hauptansicht werden zusätzlich zu den Drum-Editor-Aufnahmen im Windows-Paket unter `drum-gui-Windows/drum-monitor-*.png` bereitgestellt. Vollständige lokale/Windows-Regression, Sanitizer, Paketprüfung und pluginval Strictness 8 bilden den Abschlussnachweis des ausgelieferten Commits.

## Prüfergebnisse

14/14 lokale Prozessorprüfungen, 14/14 ASan/UBSan und 7/7 Paketprüftests bestanden. Linux-VST3 gebaut. Die abschließend ausgerichtete M/S-Hauptansicht wurde zusätzlich mit den erweiterten Prozessor-/GUI-Prüfungen erfolgreich getestet, einschließlich beider Looks, 50–300 Prozent, vierstelliger Eingaben und geometrischem Vergleich zum Melodie-Kasten.

48 vollständige Drum-Renderings ohne Abhöreingriff (27.648 Ereignisse) sind bytegleich zu `f57c62a`, einschließlich absoluter Sampleposition, Kanal, Note, Velocity und Ausgang. Referenzmatrix: `drum-sequencer/MONITORING_REGRESSION.json`; reproduzierbarer Trace: `tools/drum_monitor_regression.cpp`. Der Kompositionsgenerator ist auch als Quelldatei unverändert. Die vollständige lokale Gesamtsuite und Windows-Regression einschließlich Paketprüfung/pluginval Strictness 8 werden vor der Auslieferung abgeschlossen; maßgeblich sind die Abschlussprotokolle des ausgelieferten Commitstands.

## Kurzer Studio-One-Test

1. Bestehendes Projekt mit eigener Drum-Instrumentenspur öffnen. In der normalen Hauptansicht DRUMS **M** mehrfach umschalten: Die nächste passende Step-Position muss ohne Neustart wieder erklingen.
2. Nur DRUMS **S** einschalten, danach beispielsweise Bass und Harmonie zusätzlich solo schalten. Musik-Solos allein müssen Drums unterdrücken. Nach Löschen aller Solos gelten die ursprünglichen Mutes/Aktivierungen.
3. Die neue Lampe beobachten: Pulse nur bei Drum-Note-ons, kein Leuchten nur durch DRUMS EIN. Titelknopf bleibt bei Mute orange, solange das Modul grundsätzlich eingeschaltet ist.
4. In den Drum-Editor und zurück wechseln, Projekt speichern/laden, eine zweite Instanz getrennt testen. Muster und Einzelspur-Mutes müssen unverändert bleiben.
5. Start/Dauer mit vierstelligen Zahlen editieren und die Hauptansicht in beiden Looks sowie verschiedenen Skalierungen prüfen. MIDI-Export berücksichtigt die aktuelle Abhörmischung.

## Grenzen

Die musikalischen Ziele behalten ihre bisherigen Gruppierungen und Prioritätsdetails. Solo hebt keine musikalischen Eignungsprüfungen oder Intensitätsschwellen auf. Externe One-shot-/Release-Klänge können trotz korrekt gesendeter Note-offs nachklingen. Sichere Freigabe setzt wie bisher einen Host-Verarbeitungsaufruf voraus. Keine weiteren Drum-Funktionen und keine Goldsmith-Implementierung.
