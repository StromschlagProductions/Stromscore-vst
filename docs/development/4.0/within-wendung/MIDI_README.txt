STROMSCORE – innerhalb bestehender Wendungen, experimentelle Machbarkeitsstudie

Diese Dateien sind KEIN neuer Pluginstand. Nur der isolierte Rhythmuscachefix
126155d ist Produktcode. E1/E2 existieren nur in einer kopierten Offline-Fixture.
V9 bleibt Grundlage; V11 ist nicht enthalten.

D/100 BPM/4-4, Z0, Dichte100, Auto/Follow, alle Stimmen/Motive, CC60-127,
keine Fahrt, kein Aufbau, kein Szenenlimit. Spuren LF1 KF2 LB3 KB4 AR5 TU6
ST7 GS8 HM9. Gleiche externen Patches und Pegel verwenden.

E0: Cachefix ohne weitere Änderungen.
E1: Beleg für ankergesteuerte Besetzung/Lage im aktuellen Akkord, mit dem
vorhandenen ChordDisposition-/VoiceLeading-Kern; charakteristische Töne bleiben.
E2: E1 plus vorhandenes Halbe-Bassmuster, sobald die mittlere Texturstufe gilt.
     Sein erster neuer Puls kommt ggf. erst am nächsten natürlichen Halbe-Einsatz.

Jede Variante hat ihren eigenen sc0-Vergleich OHNE Eingriff, stets 0/0.
sc5: Sprung auf 5/5 ab Viertelnote 8, halten.
sc13: Derselbe kleine Sprung erst an 8,375 (zwischen zwei Schlägen).
sc11: Langsame Diagonale 0/0->20/20 von Viertelnote8 bis128; insgesamt64Takte.
Die übrigen Beispiele umfassen32Takte. Seed immer23.

Wichtig: E1/E2 beginnen bereits mit einer reduzierten Besetzung; das wird NICHT
als Reaktion auf die spätere Bewegung gezählt. Jeweils sc5/sc13/sc11 mit sc0
DERSELBEN Variante vergleichen. E0/E1/E2 sind außerdem direkt gegeneinander
hörbar, aber kein fairer Beweis einer Eingriffsreaktion nur durch andere Startnoten.

Die Wahrscheinlichkeitsgewichte werden nicht als Lautstärke zweier Kompositionen
gemischt. Es bleibt eine Harmonie-/Zeitlinie. Die Versuchsschwellen und die
Interpretation von zwei Ankern als Besetzungsziel sind eigene Modellannahmen.
Keine fertige Barry-Grammatik, kein universeller Crossfade. Reine X-Bewegungen
zeigen mit diesen konkreten Ankern weiterhin schwache Reaktion.

Keine zusätzlich nachkomponierten MIDI-Noten. Generatorausgabe mit CC, 960PPQ,
vollständig rückgelesen; maximal15Samples SMF-Rundung unter diesen Bedingungen.
Die musikalische Qualität muss gehört werden; mehr Noten sind kein Erfolgsmaß.
