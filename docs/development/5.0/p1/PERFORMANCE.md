# P1 – Performance und verbleibende Grenzen

Messstand 9. Dezember 2026. Tatsächlicher Plugin-Prozessor, Release-Builds; keine Sample-Library mitgemessen. Windows-Messung am Engine-Meilenstein e74a835, lokale Linux-Messung nach der GUI-Überarbeitung. Die musikalischen Generatorquellen sind zwischen diesen Ständen unverändert. GUI-Bedienung wird separat funktional geprüft; die Messmatrix läuft ohne geöffneten Editor.

## Umfang und Verfahren

Je Plattform 396 Durchläufe: 384 reguläre Fälle aus elf Stilen plus CUSTOM, statischem Punkt und weiter XYZ-Fahrt, 64/128 Samples, 44,1/48 kHz und vier Konfigurationen (0 AUS, 1 Piano, 2 Blech, 3 alle Farben), je acht Takte. Zusätzlich zwölf 32-Takt-Wiederholungen für Herrmann, Williams und Americana bei UNRUHE 100 %. Sonstige Matrixeinstellungen und Eingaben stehen im wiederverwendbaren [Probe-Skript](probe.py).

Jeder Fall enthält Mittelwert, Median, p95, p99, p99.9, Maximum und Budgetüberschreitungen für CPU-/Wandzeit und, wo verfügbar, Threadzyklen. [CSV mit sämtlichen Einzelstatistiken](validation/performance-summary.csv), [Linux-Rohdaten](validation/performance-linux/), [Windows-Rohdaten](validation/windows-engine/performance/colours/) und [Windows-600748d-Kontrollen](validation/windows-engine/performance/controls/). Die komprimierten Rohprotokolle enthalten außerdem die 128 größten Blöcke mit musikalischer Position. Perzentile werden pro Durchlauf berechnet; die folgenden Maxima sind keine gepoolten Perzentile aller Blöcke.

Das Blockbudget beträgt bei 64 Samples 1.451,25 µs (44,1 kHz) bzw. 1.333,33 µs (48 kHz); bei 128 Samples jeweils das Doppelte. Windows-`GetThreadTimes` ist für einzelne kurze Blöcke zu grob quantisiert. Daher werden dort Wandzeit und Threadzyklen ausgewertet; Nullwerte der CPU-Messung bedeuten keine kostenlose Verarbeitung.

## Windows: 96 reguläre Fälle je Konfiguration

Alle Zeiten in µs. „Höchster Mittelwert“ und „höchstes p99.9“ sind jeweils der größte Fallwert; Maximum und Budgetüberschreitungen beziehen sich auf alle regulären Fälle der Zeile.

| Farben | Höchster Mittelwert | Höchstes p99.9 | Maximum Wandzeit | Budgetüberschreitungen |
|---|---:|---:|---:|---:|
| AUS | 67,68 | 723,30 | 2.846,30 | 23 |
| Piano | 67,49 | 738,00 | 3.046,30 | 25 |
| Blech | 67,05 | 729,90 | 3.449,80 | 23 |
| Alle | 68,91 | 734,20 | 2.481,30 | 23 |

Mit den langen Wiederholungen zusammen: 102 aufgezeichnete Budgetüberschreitungen, davon 91 bei q=0 und elf später. Der höchste spätere Block liegt bei Herrmann/Blech/weiter Fahrt/64 Samples/44,1 kHz bei q≈8,918 mit 3.449,8 µs; ein weiterer bei 48 kHz erreicht 3.045,2 µs. Auch Threadzyklen sind dort erhöht. Diese Fälle dürfen nicht sämtlich als fremde Scheduling-Verzögerung erklärt werden.

Die mittlere zusätzliche Last bleibt in dieser Matrix klein. Das ist kein Nachweis, dass jeder einzelne Maximalblock mit Farben schneller wäre oder dass 64-Sample-Echtzeit unter jeder Last garantiert ist.

## Linux: 96 reguläre Fälle je Konfiguration

CPU-Zeit lässt sich hier feiner auflösen. Alle Zeiten in µs.

| Farben | Höchster CPU-Mittelwert | Höchstes CPU-p99.9 | Maximum CPU | CPU-Budgetüberschreitungen | Maximum Wandzeit | Wandzeit-Überschreitungen |
|---|---:|---:|---:|---:|---:|---:|
| AUS | 44,31 | 2.100,35 | 9.147,51 | 80 | 9.149,22 | 81 |
| Piano | 42,83 | 1.458,07 | 14.155,76 | 87 | 34.700,36 | 97 |
| Blech | 48,18 | 2.119,68 | 11.849,13 | 127 | 11.850,46 | 137 |
| Alle | 44,62 | 2.079,24 | 7.292,47 | 97 | 7.293,64 | 99 |

Die Differenz zwischen Wand- und CPU-Zeit zeigt zusätzliche äußere Unterbrechungen, insbesondere im 34,7-ms-Fall. Es gibt zugleich echte hohe CPU-Blöcke. Die bereits bekannten seltenen Linux-Ausreißer und Startlasten sind weiterhin offen; diese Messung erklärt oder beseitigt sie nicht vollständig. Zahlen zwischen Windows-Runner und Linux-Cloud sind wegen verschiedener Rechner und Compiler keine unmittelbare Plattform-Rangliste.

## Verbindlich erhaltene Schutzmaßnahmen

Statische vorbereitete Notations-/Kontextdaten, begrenzte Registersuche für vollständige Figuren, vorberechnete Polyphonie und binäre Onsetsuche. Gültigkeitsprüfung umfasst die tatsächlich verwendete Harmonie, Quellenphase, Routing, Instrumentenverträge und Benutzereinstellungen. Keine zweite Harmonieauswahl, keine zusätzliche musikalische Latenz, keine neue Haltesperre. Palette AUS überspringt den zusätzlichen Planungspfad.

Heap-Wachen der tatsächlichen Prozessorläufe und Kernprüfung erkennen keine C-/C++-Heap-Allokationen im geprüften Callback; keine neuen Dateioperationen oder blockierenden Synchronisationen. Das ersetzt keine harte Echtzeitgarantie für beliebige Hosts und Instrumentenplugins.

Die unabhängige 600748d-Referenz und P1 mit Palette AUS liefern auf beiden Plattformen in je 72 Fällen bytegleiche ungefilterte MIDI-/CC-Ausgaben. Aktivierte Farben sind eine ausdrücklich beauftragte neue Instrumentierung und werden durch eigene Notenbilanz-, Ownership-, Live-/Export- und Kontextprüfungen abgesichert, nicht durch einen unzutreffenden AUS/EIN-Gleichheitsanspruch.

Keine weiteren Laufzeitoptimierungen auf Verdacht in diesem Abschluss. Laptop-Praxistest, Startspitzen und seltene Linux-Ausreißer bleiben benannte spätere Prüfpunkte.
