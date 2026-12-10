# Tatsächliche Prozessoraufzeichnungen

Jeder Fall enthält input.json. timing/events.csv.gz stammt aus der eingefrorenen Release-Implementierung; diagnostic/events.csv.gz aus der isolierten instrumentierten Kopie. PARITY.json belegt vollständige geordnete Gleichheit. focused/ enthält zusätzliche rein lesende harmonische Projektionen und nochmals identische Ereignisse (FOCUSED_PARITY.json).

Die hier ebenfalls vorhandenen Zeitwerte sind **nicht** die Performance-Abnahme und werden nicht für Deadline-Vergleiche benutzt. Ausschließlich der separate Performance-Research-Branch enthält die dafür isoliert ausgeführten Serien. Diagnoseinstrumentierung und nachgelagerte Zustands-/Dateiausgabe verändern den Messaufwand.

CSV: absolute Sampleposition seit Beginn des Aufzeichnungsablaufs, Instanzindex, Statusbyte, Datenbyte1, Datenbyte2. Standardkanäle 1–9 entsprechen LF/KF/LB/KB/AR/TU/ST/GS/HM. Die Schlussereignisse stammen vom echten Transport-Stop des Prozessors. Keine Nachfilterung von Null-Gates oder Reparatur der Notenbilanz.

Die Zustandsaufnahme liegt nach dem Callback; ihr sample/q bezeichnet den Blockbeginn. Exakte Anschlagzeiten werden aus den MIDI-Ereignissen gelesen. Gleichbleibende Zustände werden zusammengefasst, zusätzlich gibt es Viertel-Stützpunkte. Beobachtungszahlen dürfen nicht als Anzahl einzigartiger musikalischer Entscheidungen interpretiert werden.
