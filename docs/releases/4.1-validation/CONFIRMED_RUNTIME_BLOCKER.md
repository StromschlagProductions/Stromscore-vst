# Nachgewiesener Runtime-Blocker vor Veröffentlichung 4.1

## Ergebnis

Die zusätzliche freigegebene Prüfung unterscheidet einen echten Produktfehler von den noch einzeln zu bewertenden veralteten Testannahmen. Keine Veröffentlichung und keine Runtime-Korrektur ohne die ausdrücklich gewünschte Rücksprache.

In `Source/CustomIdentityAdapter.h:192` liest `favoriteSequenceContinuations()` für die Gegenstimmen-Sequenz `old.follow[layer]` und `target.follow[layer]`. Für `OutCounter` gilt `layer = kGegenstimme = 4`; `Settings::follow` besitzt jedoch nur drei Elemente für Fläche, Bass und Arpeggio. Die Gegenstimme hat keinen solchen Follow-Schalter. Der Zugriff ist undefiniertes Verhalten; eine konkrete akustische Auswirkung oder ein Absturz wird hieraus nicht behauptet.

Der unveränderte Quellstand a331219d enthält den Fehler. Git-Blame führt die betroffenen Zeilen auf 2d03a89ad zurück; dies ist keine durch die Release-Testpflege eingeführte Änderung.

## Zwei unabhängige Nachweise

1. Regulärer vollständiger Linux-ASan/UBSan-Lauf 48729480510, Job 149805151122, Test MaterialHandovers: `index 4 out of bounds for type 'bool [3]'`. Stack: favoriteSequenceContinuations → resolveFavoriteInput → Generator::process. Der Test verwendet Friend-Zugriff an anderer Stelle; der Fehler tritt im regulären process-Pfad auf.
2. Zusätzliches minimales Programm `custom-sequence-bounds-reproducer.cpp` ohne Friend-Zugriff, ohne private Zustandsmanipulation, gegen die unveränderten echten Source-Header. Es nimmt eine gültige Carpenter-Spielart aus der Engine auf und wechselt bei gleicher gespeicherter Harmonie zu einer minimal anders positionierten Kopie. Kein erzwungener Katalogindex. Die gespeicherten Sequenzen sind 4117, 4012, 4012.

Reproduktion im Repository:

```sh
g++-14 -std=c++17 -O1 -fsanitize=bounds -fno-sanitize-recover=bounds -I Source docs/releases/4.1-validation/custom-sequence-bounds-reproducer.cpp -o /tmp/stromscore-release-oob
/tmp/stromscore-release-oob
```

Ausgabe (Exitcode 1):

```text
captured valid=1 sequences=4117,4012,4012
Source/CustomIdentityAdapter.h:192:72: runtime error: index 4 out of bounds for type 'bool [3]'
```

## Begrenzter Korrekturvorschlag – noch nicht umgesetzt

Den Vergleich der Follow-Einstellung ausschließlich für Rollen mit tatsächlich vorhandenem Follow-Schalter durchführen. Für die unabhängige Gegenstimmen-Sequenz bleiben alle vorhandenen Quellen-, Kanal-, Tonart-, Oktav- und Registerbedingungen maßgeblich; kein erfundener vierter/fünfter Follow-Schalter. Den öffentlichen Reproduktionsfall und die bestehenden vollständigen Übergabetests als Regression verwenden. Wegen bislang undefiniertem Verhalten muss die musikalische Neutralität einer solchen Korrektur gesondert geprüft werden, sie wird nicht vorausgesetzt.

## Weitere Release-Prüfungen

Beide vollständigen Prozessorläufe Release und ASan/UBSan sind erfolgreich (je 48/48). Sämtliche vier Kern-Sanitizer-Shards sind abgeschlossen und fehlgeschlagen: 7, 7, 9 und 8 Fehler bei 31/31/31/30 ausgeführten Tests. Neben dem echten Runtime-Blocker bestehen historische musikalische Vergleichsfehler und veraltete Katalogannahmen. Diese sind noch nicht vollständig fachlich klassifiziert und wurden nicht durch neue Sollwerte, größere Toleranzen oder Testausschlüsse bereinigt. Windows bleibt bei 137/149. Die zugehörigen Fehlerauszüge sind gesichert.

Source, data, VERSION und Produkt-CMake wurden erneut direkt mit a331219d verglichen und sind unverändert. Homepage und Gesamtbundle bleiben unberührt. Keine neue Produktfunktion, keine GUI-Änderung, kein Release v4.1.
