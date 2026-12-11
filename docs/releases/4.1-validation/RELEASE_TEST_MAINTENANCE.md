# Ergänzende Release-Prüfpflege

Der erste reguläre Linuxlauf 48726691707 meldete einen Pedal-Fixturefehler und vier BadAtom-Abbrüche im virtuellen X-Display. Keine Veröffentlichung auf Grundlage dieses fehlgeschlagenen Laufs.

Der Pedaltest erzwingt diagnostisch eine konkrete Quellen-ID und verlangt vier Anschläge im Abstand von 16 Takten über 64 Takte. Er ließ bislang gleichzeitig autonome Materialwechsel eingeschaltet. Ausschließlich dieser feste Quellenvertrag setzt nun explizit `automaticMaterial=false`, analog zum vorhandenen Legacy-Fixture im selben Testprogramm. Anschlagszahl, exakte Abstände, Tonklassen, zwölf Transpositionen, Notenbilanz, Allokationswachen und Live-/Export-Vergleich bleiben unverändert. Automatische Produktionspfade werden weiterhin von ihren eigenen Tests geprüft.

Gegen den unveränderten früheren Runtime-Laborstand reproduziert sich die ursprüngliche Pedalerwartungsabweichung. Der korrigierte Test wurde separat mit den eingefrorenen a331219d-Produktobjekten kompiliert und besteht alle zwölf Fälle. Keine Produktänderung zur Erfüllung einer Testerwartung.

Die GUI-Abbrüche sind unter Xvfb ohne vollständige Desktop-Sitzung reproduzierbar. Mit D-Bus und xfwm4 bestehen die echte Painter-, Custom-Jam- und Revision11-GUI-Prüfung. Der Linux-Testjob startet deshalb vor CTest einen Fenstermanager, verwendet beschreibbare isolierte Konfigurations-/Cachepfade und verhindert X-Server-Resets zwischen Clients. Keine GUI-Prüfung wird entfernt oder toleranter gemacht.

Source, data, VERSION und Produkt-CMake bleiben exakt auf a331219d. Es werden ausschließlich Test-Fixture und Linux-Testumgebung gepflegt. Die vollständige Release-Abnahme wird auf dem neuen main-Commit erneut ausgeführt.
