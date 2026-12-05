# Barry-Feldkorrektur: getrennte Windows-DEV-Varianten A und B

5. Dezember 2026. Gemeinsame Produktionsbasis: 33f387c, Dokumentation/Variantenstudie 0cb438f. Version weiterhin 4.0 DEV. Das offizielle Release und der reguläre Entwicklungsbranch werden nicht verändert.

- **A / V9**, Testbranch `test/barry-lower-a-v9`: ausschließlich sechs profilspezifische Barry-Anker und vier tatsächlich geänderte Auswahlpräferenzen aus dem akzeptierten V9-Kandidaten. Originale Harmonien, Dauern, IDs und Rezepte bleiben erhalten. Die gemeinsame Bewegungsbeibehaltung bleibt unverändert.
- **B / V9+V11**, Testbranch `test/barry-lower-b-v9-v11`: dieselben Daten; zusätzlich frühere Ablösung nur bei tatsächlicher XY-Bewegung und gerade einteiliger Barry-Wendung. Innerhalb 0–35 % .8, Übergang bis 50 % zurück auf .5. Keine Aktivierung durch reine Z-Bewegung, im Stand, für mehrakkordige Vorlagen, andere Stile, eigene Akkorde/CUSTOM oder HARMONIE HALTEN. Die XY-Absicht wird bis zum eingestellten Wechselpunkt vorgemerkt; ein Parameterereignis zwischen zwei Schlägen darf nicht verloren gehen.

Die Paketnamen enthalten den konkreten Git-Commit. Beide Plugins behalten dieselbe reguläre Plugin-ID und Version; zum Vergleichen Studio One schließen und jeweils den gesamten `Stromscore.vst3`-Ordner ersetzen. Keine parallelen Kopien im Plugin-Suchpfad. Gleiche Projekte, Instrumente, Wurf/Seed, XYZ und CC-Bereiche verwenden. Keine Entscheidung wird vor dem Anwender-Hörtest als musikalisch überlegen bezeichnet.

Geplante gemeinsame DEV-Abnahme je Variante: 45 gezielte CTests einschließlich BarryLowerField, echte LIVE-Verbindung (9 Gruppen), Paketprüfer (7 Tests), pluginval Strictness 8, Prüfung des heruntergeladenen Windows-x64-ZIPs und der veröffentlichten SHA-256. Noch keine Windows-Freigabe in diesem Sicherungsstand. Keine vollständige neue Linux-/Sanitizer-Abnahme.
