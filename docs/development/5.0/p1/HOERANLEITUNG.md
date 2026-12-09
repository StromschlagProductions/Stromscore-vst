# P1 – kurzer Hörtest in Studio One

Dies ist 5.0 DEV, kein offizielles Release. Die VST3-Identität ist unverändert: Plugininstallation ersetzt die vorhandene Datei. Vorherige VST3 und Testprojekt sichern. Unabhängige Vierer-Grundlage: Branch develop/musical-quality-revision, Runtime 600748d, Abschluss 4478f35.

1. Piano auf Kanal 11 mit Konzertflügel, Horns auf 12 mit polyphonem Long-Patch, Trumpets auf 13 mit Short/Marcato, Low Brass auf 14 mit polyphonem Long-Patch verbinden. Kanäle bleiben frei änderbar. Drums bleiben standardmäßig auf 10.
2. Auf ORCHESTRAL COLOURS wechseln. Erst gewünschte Einzelgruppen aktivieren, dann „Palette aktiv“. Standardmäßig ist alles AUS. Der Seitenwechsel selbst ändert keine Aktivierung und keine Musik. Unmittelbar unter der Seitenwahl liegt der einzige gemeinsame Aktivitäts-/M/S-Streifen; in den Detailkästen werden diese Funktionen nicht verdoppelt. SZENE/FAHRT ist anfangs eingeklappt, seine Darstellung wird persönlich gespeichert. Status und „Szene beenden“ bleiben sichtbar.
3. Tonumfang der tatsächlich geladenen Patches einstellen oder anlernen. Die leeren Bereiche sind bewusst keine geratenen Herstellerregister. Besonders hohe Herrmann-Trompeten prüfen. Erst mit unverändertem bisherigen Basisorchester vergleichen, dann neue Farben einzeln dazunehmen.
4. SZENE/FAHRT bei Bedarf kurz aufklappen. 4/4, etwa 100 BPM, Aufbau/Fahrt AUS, unbegrenzte Wiedergabe, Dichte 100 %, alle Spielweisen AUTO, UNRUHE zunächst 0. Kleine Bewegungen, langsame Steigerung, Rückwärtswege und schnelle Sprünge ausprobieren. Dann UNRUHE unabhängig erhöhen. Farben dürfen längere Zeit schweigen.
5. Americana: Piano und zunächst kein Blech ausprobieren; das Feld langsam diagonal durchfahren. Die linke Hand kann einen tatsächlich passenden automatischen Bassgedanken übernehmen. Piano während einer solchen Passage muten bzw. seinen Tonumfang absichtlich unspielbar machen: Der bisherige Bass muss sinnvoll zuständig bleiben/zurückkehren. Manuelle Bassspielweise oder Follow AUS darf nicht übergangen werden.
6. Barry/Morricone: warme/add9-Farben mit Piano, Barry zusätzlich mit Hörnern; keine zusätzliche Trompeten- oder Low-Brass-Aktivität erwarten. Shore und Goldsmith dagegen zunächst Blech ohne Piano untersuchen. Nicht jedes Profil besitzt für jede neue Farbe P1-Material.
7. Konkrete vorbereitete Harmonieanker stehen in der folgenden Tabelle. Das sind keine erzwungenen Katalogaufrufe: Die normale Auswahl und gleichwertige ursprüngliche Instrumentierung bleiben gültig. Gegebenenfalls länger spielen bzw. normal WÜRFELN/ALTERNATIVE verwenden. Für eine bestimmte zulässige Farbe kann Solo deren musikalischen Anteil prüfen; Solo erzeugt keinen unpassenden Satz.
8. Eine tatsächlich gehörte neue Spielart MERKEN, in CUSTOM verwenden, Projekt speichern/laden und erneut spielen. Palette AUS muss auch dort die ursprüngliche musikalische Substanz erhalten. STOP/PLAY, Projektanfang, Seek und Loop mit externen Instrumenten prüfen.

## Vorbereitete Blechkontexte

Die numerischen Quellen-IDs und Formen stehen vollständig in validation/brass-inventory.json. Folgende musikalische Quellanker eignen sich zur Orientierung; Auswahl bleibt automatisch:

| Stil | Quelle | X/Y/UNRUHE in % | Satz |
|---|---|---|---|
| Barry | JB-H04 – Ein-Akkord: Dur-Septime weit | 75/15/5 | OC-B01 |
| Barry | JB-H03 – Ein-Akkord: Dur mit None (add9) | 80/20/10 | OC-B01 |
| Shore | HS-H41 – Hymnische Wärme | 82/30/10 | OC-B01 |
| Americana | AM-H42 – Würde | 60/48/10 | OC-B01 |
| Americana | AM-H60 – Entschlossenheit | 48/70/10 | OC-B02 |
| Americana | AM-H61 – Überwindung | 56/90/10 | OC-B02 |
| Shore | HS-H44 – Aufbruchsfanfare | 84/54/10 | OC-B03 |
| X-MAS | XM-H49 – Carol-Tutti | 92/76/10 | OC-B03 |
| Americana | AM-H58 – Abenteuer | 42/76/10 | OC-B04 |
| Williams | JW-H56 – Archaische Mollkadenz | 20/75/25 | OC-B05 |
| Shore | HS-H06 – Verlassene Kapelle | 27/5/10 | OC-B05 |
| Herrmann | HE-H51 – Moll über Moll im Tritonus, getrennt | 15/25/65 | OC-B06 |
| Americana | AM-H70 – Hymne der Ebene | 84/94/10 | OC-B07 |
| Goldsmith | JG-H-065 – Modaler Moll-Choral ohne Leitton | 25/70/15 | OC-B08 |

Keine akustische Orchesterabnahme wurde hier vorweggenommen. MIDI-Beispiele zeigen tatsächliche Engine-Ausgabe mit identischen Eingaben bei Palette AUS/EIN; sie sind keine eigens bearbeiteten Forschungs-Partituren. Die zusätzliche Sample-Library-CPU hängt von den geladenen Instrumenten ab.
