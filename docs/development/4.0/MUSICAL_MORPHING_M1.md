# M1 – Datenbasierte Übergangsfamilien, musikalisch unverändert

Grundlage: akzeptierter Plan `c0e56cc`, musikalische Referenz `3c1ced0`. V9 und Cachefix bleiben enthalten, V11 ausgeschlossen.

## Umsetzung

`data/harmony/transitions.json` beschreibt ausschließlich die beiden abgenommenen Familien und den regulären H10/H26-Kontrollweg. Zwischenfarbe, gerichtete Tonfolge, gemeinsame Akkordtöne, Bassperioden/Pausen, Eintritts-/Phasenvertrag und Anwendungsreferenzen sind Daten. Dieselben Performer, dieselbe 960-PPQ-Zeitbasis und dieselben Notenbesitzer führen sie aus.

`scripts/generate_musical_transitions.py` validiert die Beschreibungen zusammen mit dem vorhandenen Harmonie-Datenpfad. Es erzeugt `Source/MusicalTransitions.generated.h`. Akkordtypen werden exakt aufgelöst, nicht angenähert. Profil-/Genre-/Endpunktbezüge, doppelte Beziehungen einschließlich Umkehrung, gemeinsame Farbtonbasis, tatsächliche Quellakkorde, Basszeiten und unterstützte Zeitverträge werden geprüft. Die statischen Arrays folgen den tatsächlichen Datenumfängen; es gibt keine neue Kataloghöchstzahl.

`MusicalMorphAdapter.h` ersetzt `BarryMorphAdapter.h`. Der C++-Performer enthält keine Auswahlzweige für die einzelnen Wendungs-IDs mehr. Anwendungen referenzieren stabile IDs in den Daten, einschließlich der musikalisch freigegebenen nicht unmittelbar geometrisch benachbarten Beziehung H02/H07. Nicht referenzierte Profile erhalten keine neuen Übergänge.

Auch die zuvor fest programmierte H01/Min7-Ausnahme in `HarmonyLockState.h` wird aus den tatsächlich erreichbaren Quell-/Farbzuständen der validierten Familie abgeleitet. Unpassende andere Akkorde bleiben unzulässig; dieselben Root-/Bass-/Dauerprüfungen bleiben erhalten. Keine neue Snapshot-Engine oder Bedienung. Der interne Vergleichsschalter heißt jetzt `Settings::musicalMorphing`; er ist weiterhin kein GUI-/Hostparameter.

**M1 lässt die räumliche XYZ-Korridorformel und die musikalischen Zustände absichtlich unverändert.** Der UNRUHE-unabhängige Zugang folgt erst in M2. Keine weiteren Familien aktiviert, keine weiteren Barry-Vorlagen importiert.

## Tatsächlich ausgeführte Nachweise

- **28/28 Authoring-Prüfungen** in `MusicalTransitionDataTests.py`: gültige Daten, Typ-/Referenz-/Dauer-/Guidefehler, doppelte Beziehungen, ungültige Phasen-/Eintrittsverträge, Headergleichheit und aus Daten abgeleitete Kapazität.
- Die bestehende vollständige `BarryMorphTests`-Prüfung mit zwölf Tonarten, 32 Seeds, normalen Feldwegen, Umkehr/Sprüngen, Vordergrund, Registern, Blöcken, Mute/Follow/manuellen Mustern und Transport besteht ohne neue Audiothread-Allokationen.
- **22 archivierte Referenzströme** einschließlich ihrer Zustandszeilen sind exakt gleich zur aus Git unabhängig kompilierten Referenz **und** zum bereits archivierten Referenz-RAW-ZIP.
- **182 weitere unabhängige tatsächliche Generator-Vergleiche** stimmen vollständig überein: Note-ons, Note-offs, Velocity, CC und Samplezeitpunkte in unveränderter Reihenfolge. Enthalten sind zwölf Tonarten, alle acht Stile, vier Wechselraster, Swing, Blockgrößen 64–4096, hohe/niedrige Z-Werte, horizontale/vertikale/diagonale Wege, manuelle Bassmuster, Follow und Transport.
- Tatsächlicher Plugin-Prozessor: die acht vorhandenen APVTS-/Fahrt-/Swing-/Vordergrund-Live-/Exportfälle und Wiederherstellung des gehaltenen Zwischenklangs bestehen. Zusätzlich besteht `--harmony-lock` für alle acht Stile mit Zustands-/Ownership-/Exportprüfung.

[Maschinenlesbarer Ereignisvergleich](morph-m1-m2/m1/REFERENCE_COMPARISON.json). Der gemeinsame Treiber `Tests/MusicalMorphProbe.cpp` benutzt nur normale `Generator::process()`-Eingaben, keine erzwungenen Katalogindizes. Die Referenzheader und ihr ursprünglicher Test werden aus Gitcommit `3c1ced0` separat kompiliert. Der Vergleich benutzt weder den ausgeschalteten neuen Pfad als Ersatz für die alte Implementierung noch lediglich Notenzahlen.

Die Referenz `3c1ced0` samt Windows-ZIP und Prüfsummen bleibt unverändert erhalten. Nach Abschluss dieser M1-Nachweise separat committen, danach M2. Kein gesonderter Windows-Build für M1; der gemeinsame geprüfte DEV-Build folgt nach M2.
