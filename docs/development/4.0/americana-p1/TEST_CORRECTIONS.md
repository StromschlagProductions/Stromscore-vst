# Befunde im erweiterten lokalen Kontrolllauf

Der erste gezielte21-Gruppen-Lauf bestand19 Gruppen. Das ursprüngliche local.xml und local.log bleiben erhalten.

1. MusicalTransitionData erwartete noch86 Anwendungen. Die26 neu angebundenen Americana-Beziehungen ergeben112;52 eigentliche Validierungs-/Negativtests bestehen nach Aktualisierung dieser Katalogzahl.
2. Der zusätzliche allgemeine Processor-Test dereferenzierte einen Nullzeiger für den seit06B absichtlich entfernten APVTS-Parameter `variation`. Symbolischer SIGSEGV-Backtrace und Disassembly zeigen den Zugriff unmittelbar nach `getRawParameterValue`; es ist der alte Zustandsvergleich in Tests/ProcessorTests.cpp, kein musikalischer Runtime-Zugriff. Der Test prüft stattdessen den tatsächlich vorhandenen WURF-Parameter und kontrolliert Zeiger vor dem Vergleich. Kein entfernter Bedienparameter wurde wieder eingeführt, keine Produktkorrektur dafür.
3. Ein zusätzlicher UNRUHE-Nachweis verwendete zunächst einen normalen Feldpunkt ohne ausgewählte vorbereitete Farbvariante. Dass LF dort gleich blieb, ist kein Fehler. Der Nachweis verwendet nun den tatsächlichen natürlichen Anker von H25, ohne den Katalogindex im Generator zu erzwingen. Zwölf Transpositionen, verschiedene Blöcke und dynamische Farbveränderung bestehen.
4. Zwei Entwicklungs-Kommandos benötigten den korrekten Include-/Fixture-Kontext: frische ExecutionFixtures nach erzeugten Transition-Headern sowie -I Tests für den separaten UNRUHE-Probe. Veraltete Fixtures sind kein musikalischer Befund. Alle finalen Nachweise benutzen denselben gesicherten Source-/Data-Tree.

Abschließende Wiederholung und tatsächliche Windows-Ergebnisse werden getrennt protokolliert; frühe Fehlschläge werden nicht als bestandene Tests ausgegeben.

Die erweiterte Menüprüfung im allgemeinen Processor-Test erwartete anschließend noch den alten sichtbaren Text80s Pop-Rock. Der beauftragte Eintrag80s Pop/Rock besitzt unverändert die ID7. Die Erwartung wird auf den beauftragten sichtbaren Text angepasst; kein Produktpatch. Die eigentliche Anwahl aller zwölf Menüeinträge, einschließlich CUSTOM10 und Americana11, besteht bereits in beiden Themes. Die neue zwölfteilige MERKEN-/Zustandsprüfung besteht ebenfalls.

Die alte allgemeine Layoutzählung enthielt zudem noch das seit06B entfernte Expertenmenü. Die tatsächliche unveränderte Spalte enthält elf sichtbare Komponenten (STIL/Tonart/Takt/Spielart/Alternative/Zurück/Swing samt Beschriftungen), keine zwölf. Die Prüfung erwartet elf und behält sämtliche Bounds-/Nichtüberlappungsprüfungen. Auch dafür keine Produktänderung.
