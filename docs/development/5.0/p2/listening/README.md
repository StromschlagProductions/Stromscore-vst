# Tatsächliche P2-Prozessor-Ausgabe – MIDI-A/B

Acht Dateien, vier Paare: Neutral, Barry, Williams und Americana. Jeweils 32 Takte, 4/4, 100 BPM, D, 960 PPQ, UNRUHE 0, Palette samt vier Farben aktiv, Seed 23. Tatsächlicher Live-Prozessor mit 64 Samples bei 48 kHz, keine erzwungenen Katalogindizes. X = 0,5 + 0,49 sin(0,73q), Y = 0,5 + 0,49 sin(0,51q); q ist die Viertelnotenposition.

`*-FEST.mid`: Auto AUS. Im Instrument Horns/Low Brass manuell Long und Trumpets Marcato einstellen. Keine automatische Tastenanwahl.

`*-AUTO.mid`: Auto AN, 0 ms Vorlauf, bestätigte Foundations-Tasten C-2 bis F♯-2. Horns Kanal 12, Trumpets 13, Low Brass 14. Bestehende Basisrollen und Piano bleiben auf ihrem konfigurierten Standardrouting. Für den Klangvergleich dieselben tatsächlichen Instrumente und dieselbe CC-Konfiguration verwenden.

Die Dateien enthalten den vollständigen musikalischen und CC-Strom. Sie wurden aus den unveränderten tatsächlichen MIDI-Bytes des Prozessors in SMF umgeschrieben; keine Melodien, Notenlängen oder Controllerkurven wurden nachkomponiert. CSV-Belege sind komprimiert beigefügt. Die technische Note-on/off-Bilanz ist geschlossen. Die separate Prozessorprüfung vergleicht zusätzlich den nativen MIDI-Export mit der Live-Ausgabe einschließlich Keyswitches und Swing.

In jedem Paar stimmen die musikalischen und CC-Ereignisse einschließlich ihrer Zeitstempel überein. Bei Auto kommen technische Tasten hinzu. An identischen Zeitpunkten werden Note-offs vor den Keyswitches und musikalischen Note-ons ausgegeben; die Byte-Reihenfolge gleichzeitig fälliger Musik-/CC-Ereignisse kann deshalb gegenüber FEST abweichen. Dies ist von der separat nachgewiesenen **bytegleichen P1-Ausgabe bei Auto AUS** zu unterscheiden.

Die Rollenplanung erzwingt keine Blech-Einsätze. Daher sind die hörbaren Gelegenheiten bewusst unterschiedlich: Neutral und Barry wählen hier jeweils einmal Horns Long, Williams einmal Low Brass Long. Americana enthält fünf technische Anwahlen: Horns Tenuto, Staccatissimo und Long, Trumpets Marcato sowie Low Brass Long. Ausbleibende zusätzliche Tasten bei gleicher Technik bedeuten nicht, dass die Rolle keine weiteren musikalischen Noten spielt.

Die Sample-Umschalteigenschaften bleiben Arbeitshypothesen. Keine akustische Freigabe aus diesen Dateien ableiten. Die tatsächlich installierten Abbey-Road-One-Patches werden vom Anwender gehört. Reproduktion: `../listening.py PROZESSOR_PROBE AUSGABEORDNER`; Kommandozeilen, Prüfsummen und tatsächliche Tastenanwahl stehen in `results.json`.
