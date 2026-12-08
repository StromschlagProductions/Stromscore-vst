# Howard Shore P1 – Entwicklungsstand

Arbeitsbranch: `develop/howard-shore-p1`, Grundlage f8bb321 / 558b142. Offizielles Release und akzeptierte Referenzen unverändert.

## Gesichert

- Originalarchiv mit SHA-256-Manifest, eigenständiger Dokumentationscommit e7e6bfc.
- Vollständige unabhängige Bestandsaufnahme (80/37/31, sämtliche Operatoren, Ketten und Morphfamilien) in `docs/research/howard-shore/TECHNICAL_INVENTORY.json`; Die Git-Historie dokumentiert die unabhängige Prüfung; Quellenangaben allein ergeben keine Laufzeitfreigabe.
- Erste gemeinsame Datenprojektion: 51 vollständige Harmonien, 28 vollständige Spuren aus 26 Rhythmusquellen, 26 vollständige Motivgrundformen. Eindeutige Runtime-IDs 100000+H, 101000+Rhythmus/Rolle, 102000+M. Keine vollständige Akkord-/Bass-/Dauerdublette zu bisherigen Katalogeinträgen.
- Neue Quelle bleibt im vorhandenen validierten Katalog, Layer-Performer, Motivgedächtnis, Stimmführung und Dispatcher. Gemeinsame Erweiterungen: tatsächliche Quell-Oberstimmen adressieren; mehr als zwei quellenbezogene Motivharmonien zulassen. Keine neue Uhr/Engine.
- Neunte Stilauswahl: Howard Shore ID 8, CUSTOM jetzt abgeleiteter Index 9. Alte Projektwahl CUSTOM=8 wird über styleSchema 4→5 korrekt migriert; bisherige Künstler-IDs bleiben identisch.
- Unabhängige 5/4-, 7/8- und 5/8-Figurperioden bleiben vollständig. Keine Änderung des Hosttempos oder Hostmeters.
- Zwei datenbasierte räumliche Texturbeziehungen im vorhandenen Performer: HS-H26↔H42 und HS-H13↔H40; UNRUHE 0 möglich. Keine obligatorischen mehrtaktigen Forschungs-Morphketten. Andere Beziehungen nutzen reguläre Stimmführung/physische gemeinsame Töne.

## Erste lokale Ergebnisse

126 natürliche XYZ-Fälle (6 X × 7 Y × 3 Z), jeweils acht Takte: alle hörbar, auch alle 18 Fälle bei Y=0. Tatsächlich 16 verschiedene Layerfiguren und zwei kanonische Motivquellen (M09/M31) in dieser Stichprobe beobachtet. Note-ons über LF/KF/LB/KB/AR/TU/ST/GS/HM: 1621/6300/363/1999/3251/432/369/226/641. Verfügbarkeit eines Datenobjekts ist nicht gleich tatsächlicher Ausführung aller Vorlagen. Die 26 eingebundenen Motivgrundformen sind daher keine Behauptung, dass alle im natürlichen Spielbetrieb bereits nachgewiesen wurden.

16 echte Prozessor-Live-/Export-Vergleiche mit Noten und CC bestanden, ebenso GUI-Erzeugung in beiden Themes, Profil-/CUSTOM-Zustandswiederherstellung und gemeinsame kurze Motiv-Kontexttests aller zwölf Transpositionen. Die bestehenden Datentests bestehen (12/12). Zusätzliche Registertests LF/KF C3–D5 mit zwölf Transpositionen und zwei Benutzeroktaven bestehen. Bei geswingten Ereignissen bleibt die bekannte Quantisierung von höchstens einem Sample bei gleichem 960-PPQ-Zeitpunkt bestehen.

Abgeschlossen: 32 MIDI-/CC-identische Altprofil-Kontrollpaare, vier bytegleiche CUSTOM-Ereignisvergleiche, sechs wiederholte 128-Takt-Shore-Läufe, gezielte ASan/UBSan-Prüfung und sechs zusätzliche Integrationsgruppen. Messdaten und Bericht gesichert. Windows abgeschlossen: ec88b9c / Run 48016608852 vollständig erfolgreich, 72/72 ohne Skip, LIVE 9, Paket 7 und pluginval 8. Heruntergeladenes Paket zusätzlich geprüft und dauerhaft gesichert: [Download und Nachweise](windows/README.md). Entwicklungsstopp zur Studio-One-Hörabnahme. Keine musikalische Hörabnahme behauptet.

## Bewusste Grenzen

29 Harmonien sind noch nicht importiert: insbesondere halbtaktige/sechsviertelige Akkorddauern, additive zeitliche Klangobjekte und getrennte Polychordkomponenten; keine zeitliche Streckung oder Entfernung von Komponenten. Motive M03/M18/M22/M23/M30 sind zurückgestellt (siehe ADOPTION.json). Nicht aufgelöste NX-, Teilvoicing-, Drum- und GS-Zyklusspuren sind als solche ausgewiesen. Die neun Quell-Texturkurven und 14 UNRUHE-Operatoren sind keine pauschal aktivierten neuen Funktionen; die bestehende gemeinsame UNRUHE einschließlich RISS bleibt wirksam. Authored Layers/Motive sind derzeit im vorhandenen 4/4-Vertrag angebunden; andere Hostmeter nutzen den regulären gemeinsamen Pfad.

Keine Gegenprüfung mit Originalpartituren möglich. Konstruktionen sind keine belegten Shore-Transkriptionen. Verbleibende Stil- und Klangbewertung durch Anwender-Hörtest.

Die Motivauswahl berücksichtigt für Shore zusätzlich die kanonische X-Präferenz; der gemeinsame Policy-Schalter ist für die bisherigen Profile unverändert deaktiviert. Q wird als Quinte bzw. nächster Akkordton ab der Quinte über dem notierten Bass realisiert.
