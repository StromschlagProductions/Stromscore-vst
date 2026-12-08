
## X-MAS P1: exakte Teiltaktdauern und ternäre Quellnotation (2026-12-08)

Der gemeinsame Harmonie-Datenpfad kann normalisierte rationale Taktspannen liefern: `Chord.bars / Chord.barDivisor`, zunächst Divisor1 oder2. Die bestehende Tick-Timeline erhält daraus mit `chordDuration(chord, barTick)` exakte 64-Bit-Dauern, einschließlich halber 3/8-,5/8- und7/8-Takte. Keine Float-Zeit, neue Uhr, Tempoänderung oder Scheduler-/Swing-Umstellung. Katalogkapazitäten bleiben datenabgeleitet; der eigene Akkordeditor behält seine bestehenden acht ganzzahligen Plätze.

Alle musikalischen Dauerverbraucher, Vergleiche, Fingerprints und Lock-/CUSTOM-Serialisierungen berücksichtigen die normalisierte Spanne. Bestehende ganze Takte behalten ihre bisherigen musikalischen Identitäten. Ungültige/nicht normalisierte Divisoren werden außerhalb des Audiothreads abgewiesen. Die bereits vorhandene zyklische Harmonieausführung kann über die gemeinsame Policy `ownHarmonyPeriod` auch ohne unabhängigen Basssequencer verwendet werden; zunächst ausschließlich für X-MAS. Bisherige Profile bleiben unverändert konfiguriert.

Die Eingangsnotation von `AuthoredMotifSource` hat nun eine explizite Tick-Einheit (Default240 wie bisher; Achteltriolen320). Notenpositionen, Dauern und Motivgedächtnis bleiben Tick-basiert. Die Quellenzähler sind weiterhin legitime dimensionslose Notationsindizes; keine Rückrechnung in ein Ausführungsraster.

Gezielte `HarmonicSpans`-Prüfung: exakte Slotgrenzen in4/4,3/8,5/8,7/8,3/4,6/8, ungültige Spannen und ternäre Motividentität. Natürliche Plugin-/MIDI-/Transport-/Neutralitätsprüfungen folgen im gemeinsamen X-MAS-Abschluss, bevor ein Hörpaket freigegeben wird.
