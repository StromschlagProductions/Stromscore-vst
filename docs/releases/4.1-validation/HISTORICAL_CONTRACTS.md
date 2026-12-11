# Historische Verträge und aktuelle Release-Regression

## Ursache der roten Vergleiche

Die älteren Vergleichsprogramme prüfen jeweils einen begrenzten Feature-Schritt: beispielsweise neun zusätzliche Akkordtypen ohne Änderung des damaligen Bassverhaltens, Score-Motivrealisierung ohne Änderung der damaligen Begleitung oder die damalige Trennung von Dichte und musikalischer Energie. Ihre festen Vorher-Revisionen bleiben unverändert. Später ausdrücklich beauftragte Änderungen an Barry-Begleitung, Rollenkoordination, Motivfenstern, CC-Ausdruck, Transport und Musical Morphing machen die Forderung nach unveränderter damaliger Begleitung gegenüber jeder zukünftigen Version jedoch fachlich falsch. Ein alter gehaltener Barry-Bass darf beispielsweise nicht als Release-Verpflichtung wiederhergestellt werden.

## Keine pauschale Referenzaktualisierung

Keine alten Hashes oder Vorher-Werte wurden durch die heutige Ausgabe ersetzt. Die ursprünglichen Vergleichsprogramme samt allen Assertions, Falllisten, zwölf Tonarten, Blockvergleichen, Notenbilanzen, musikalischen Beispielen und den 98 Scheduler-Korrekturen laufen vollständig weiter. Ihre Feature-Seite wird aus der passenden historischen Git-Revision erzeugt, ihre Vorher-Seite bleibt unverändert. Die Zuordnung steht maschinenlesbar in Tests/HistoricalContracts.json; jede Revision bezeichnet den tatsächlichen damaligen Implementierungsschritt, keinen beliebig ausgesuchten grünen Stand.

| Vertrag | Feature-Grenze | Begründung |
|---|---|---|
| ChordDefinitionRegression | 427a06864 | Neun neue Akkorddefinitionen; keine Forderung nach später unverändertem Barry-Bass |
| ScoreRealizationRegression/Activity | a6affa0 | Flexible harmonische Score-Motivrealisierung |
| PopRoleCatalog/Activity | f04b96d | Pop-Melodie und koordinierte Gegenstimme |
| MotifWindowRegression | 8d4086c | Freigegebene Reprise und daraus abgeleitete Arpeggio-Pausen |
| MusicalExecutionRegression | bd119bc | Abschluss Scheduler-Entkopplung, einschließlich vollständiger ursprünglicher 2a-Matrix und ihrer 98 Korrekturen |
| HarmonyImportAnalysis | e4cb8819d | Damaliger Import und tatsächliche Auswahl; spätere Profile besitzen eigene Bibliotheken |
| PopMemoryRegression | 256689499 | Einführung des unveränderlichen Pop-Motivgedächtnisses |
| BassPhraseComparison | b0170ee1d | Damalige Bassphrasierung über Akkordregionen |
| RhythmComparison | 2a7e55d51 | Koordinierter Bass-/Arpeggio-Einsatzplan |
| ChordDispositionComparison | 2322d6be5 | Unabhängige Akkordpopulation und offene Lagen |
| HarmonyDataRegression | e1b1de48f | Validierte Akkordfärbung auf der Datenpipeline; vorhandene flexible Vorlagen einschließlich Passing bleiben gleich |
| TransitionComparison | 0b9281ad4 | Damalige Stimmführung aus tatsächlich gehörter Harmonie |
| PhraseComparison | 920d388ea | Zielgerichtete freie Gegenphrasen |
| DensityComparison | 0cc30c21d | Trennung von Ereignisausdünnung und Energie |
| StyleArchitectureRegression | 9b53a2ef9 | Gemeinsame acht Stilidentitäten mit freigegebener Bassübergabe |
| MusicalStateRegression | 3c93d0a9c | Beobachtbare musikalische Zustände ohne damalige Verhaltensänderung |

## Zusätzlich strenge aktuelle Prüfung pro Eingabe

Der Testtreiber historical_contract.py führt jeden Feature-seitigen Probe-Aufruf zusätzlich mit zwei separat kompilierten aktuellen Header-Sätzen aus: a331219d und aktuelle Runtime. Probe-Quelltext, Compileroptionen, Test-Defines und die jeweiligen ausdrücklich isolierten Fixture-Bedingungen bleiben gleich. Geordnete vollständige stdout-/stderr-Bytes sowie tatsächlich geschriebene CSV-/MIDI-/JSON-Dateien müssen exakt übereinstimmen. Auch geänderte Note-off-Reihenfolge, Velocity oder CC-Werte scheitern; es gibt keine Sortierung, MIDI-Filterung oder Toleranz. Negative Oracle-Tests sichern diese Ablehnung ab. In den Sanitizer-Shards werden auch diese beiden aktuellen Probe-Binaries instrumentiert.

Der Treiber legt einen separaten temporären Studienbaum mit historischem Source- und damaligem Harmoniedatenbestand an; weder Produktcode noch aktueller Datenbestand werden überschrieben. Die Originalskripte werden unverändert ausgeführt. Nach den beiden strengen aktuellen Durchläufen läuft das historische Probe-Binary und erzeugt die vom Originalskript tatsächlich geprüften historischen Daten. Ein erfolgreicher historischer Vergleich allein reicht nicht: mindestens ein vollständiger aktueller Vergleich ist ebenfalls zwingend, sonst schlägt der Test fehl. Jede geprüfte Eingabe und ihre Hashes werden in CURRENT_FORWARD_COMPARISON.json protokolliert und im CI-Artefakt gesichert.

Explizit gepinnte Quellenfixtures schalten späteres Musical Morphing nur innerhalb dieser historischen Feature-Kontrolle aus, damit der fest angeforderte Katalogeintrag nicht absichtlich durch einen Morphing-Korridor ersetzt wird. Die reale aktuelle Runtime wird zusätzlich ohne diese Isolation durch die bereits bestandenen 1.012 vollständigen a331219d-Vergleiche, die 1.869 vorhandenen musikalischen Referenzverläufe und die unverändert verpflichtenden aktuellen Morphing-, Transport- und Prozessorprüfungen abgesichert. Eine historische Fixture ist keine Produktvoreinstellung.

## Aktuelle Barry- und Übergangstests

BarryTests isoliert im reinen Katalogtest die diskrete Auswahl von Morphing und erhält alle 46 Quellen, zwölf Tonarten und beide Follow-Zustände (1.104 Renderings). Der alte pauschale Akkordtonschutz wurde durch die tatsächlich freigegebenen musikalischen Regeln ersetzt: gültige Flächenfärbung, exakte manuelle Circle-Tonfolge einschließlich des ausschließlich am vorgesehenen Figurenordinal zulässigen chromatischen Durchgangstons und die vorhandene lokale RISS-Zelle im Extrembereich. Bassklassen, Kontrollen, MIDI-Ledger und vollständige Transport-/Blockvergleiche bleiben bestehen. Keine beliebigen Fremdtöne werden autorisiert.

WendungTransitions prüft den eigentlichen No-Fiction-Vertrag direkt über den bestehenden testexklusiven Friend-Zugang: vor dem erstmaligen hörbaren Einsatz dürfen weder gehörte Harmonie noch Eintrittshistorie fiktive Töne enthalten; nach der Aktivierung muss die registrierte tatsächlich gehörte Harmonie exakt zur physischen MIDI-Ausgabe passen. Dadurch entfällt die falsche Gleichsetzung einer bekannten stummen Aufführung mit einem kalten neuen Aufführungsursprung. Sämtliche sonstigen exakten Stimmführungs-, Wiedereinstiegs- und Tonmengenprüfungen bleiben erhalten. Keine diagnostischen Produktfelder oder Runtime-Änderungen wurden dafür hinzugefügt.

## Release-Grenze

Der einzige Produktunterschied zu a331219d bleibt die freigegebene Follow-Bounds-Bedingung. Die Änderungen an CMake betreffen ausschließlich BUILD_TESTING. Produktziele, Versionsnummer, Oberfläche und Daten bleiben unverändert. Die vollständige reguläre Windows-/Linux-/ASan-/UBSan-/pluginval-Abnahme muss erfolgreich sein, bevor v4.1 veröffentlicht wird. Homepage und Gesamtbundle bleiben unberührt.

## Kompatibilität der Prüfwerkzeuge

Bei Feature-Ständen vor Einführung der Datenpipeline existiert noch kein data/harmony-Verzeichnis; der Studienbaum verwendet dann wie das Original die damaligen statischen Source-Tabellen. Es wird kein heutiger Katalog untergeschoben. Später hinzugefügte Probe-Kontrollen für Bass-, Rhythmus-, Akkord- und Hook-Policies werden über testexklusive SFINAE-Helfer nur gesetzt, wenn die betreffende Policy im jeweiligen historischen Stand tatsächlich existiert. Für aktuelle Stände führen diese Helfer exakt dieselben bisherigen Zuweisungen aus. Damit bleiben auch die vor der Datenpipeline liegenden Dichte- und Übergangsverträge ausführbar, ohne Produktcode oder Assertions zu ändern.

Lokal erfolgreich: Akkorddefinitionen 522 aktuelle Eingaben, Score-Realisierung 522, Motivfenster 22, Dichte 252 und Übergänge 117, zusätzlich zu den unveränderten vollständigen historischen Prüfungen. Die Eingaben und Hashes liegen unter historical-pilots/.

Die HarmonyImportAnalysis-Zuordnung verweist auf e4cb8819d (tatsächlicher Import der drei Vorlagen), nicht auf die spätere Barry-Implementierung. Lokal bestehen dabei alle 504 alten Vergleichsrenderings, 1.296 neue Vorlagenrenderings und die unveränderten Stimmen-/Transportprüfungen, ergänzt um 2.033 exakte aktuelle Vorwärtsvergleiche. Der Daten-/Färbungsvertrag verwendet als Feature-Seite e1b1de48f, die Einführung validierter Färbung: seine CMake-Vorher-Basis 1a58273 bleibt unverändert. Damit wird kein Vergleich gegen sich selbst erzeugt.

Die tatsächliche vollständige Sanitizer-Inventarliste wird einmal erzeugt und auf acht disjunkte Jobs verteilt. Vereinigung und Reihenfolge werden gegen das Gesamtinventar geprüft; keine Fälle entfallen. Aktuelle Vorwärtsvergleiche sichern nach jeweils 100 Eingaben einen ausdrücklich unvollständigen Zwischenstand. Erst nach erfolgreichem Ende des unveränderten historischen Vergleichs wird complete=true geschrieben. Ein Zwischenstand gilt nie als Release-Abnahme. Die Barry-RISS-Prüfung verlangt zusätzlich die tatsächlich zusammengehörigen Halbtonpaare beziehungsweise den vorgesehenen zusätzlichen Oktav-Reibungston zur gleichen MIDI-Zeit.

## Vollständiger v1.9-Stimmführungsvertrag

Der reguläre Windows-Lauf e70194f2 bestand 149 von 150 Fällen; die noch rote VoiceLeading-Assertion verglich heutige CC-Ereignisse mit v1.9. Der ursprüngliche Vertrag stammt aus 3e961f670: damals sollten ausschließlich Stimmführungsänderungen erfolgen. Später ausdrücklich beauftragte Ausdrucksautomatik, Bassentwicklung und Transportsemantik sind damit nicht identisch.

Die ursprüngliche Tests/VoiceLeadingTests.cpp aus 3e961f670 wird deshalb vollständig und byteunverändert als zusätzliches Ziel HistoricalVoiceLeadingTests gegen den damaligen Feature-Source und die unveränderte v1.9-Referenz 22be37ee755391f3651d7f5718c2e3d302c722ea gebaut. Sämtliche ursprünglichen Assertions bleiben aktiv: Controllerwerte/-zeiten exakt, alle fünf musikalischen A/B-Verläufe, alle damaligen Qualitäten, vollständige Tonmengen, MIDI-Bilanz, Blockgrößen, damaliger Chase-Vertrag, unveränderte Arpeggio-/Akzent-/Gegenstimmenströme und die Verbesserungsanforderungen an gemeinsame Töne und Stimmbewegung. Keine Vergleichstoleranz oder Referenz wird geändert. prepare_voiceleading_history.py dokumentiert die Git-Revisions- und Datei-Hashes im Build.

Lokal besteht dieser komplette ursprüngliche Vertrag: Neuanschläge gemeinsamer Töne 14 → 0; bidirektionale Stimmbewegung 321 → 84 Halbtöne. Der bestehende aktuelle VoiceLeading-Test läuft zusätzlich weiterhin mit allen heutigen 95 Akkordtypen, zwölf Tonarten, Register-, Allokations-, Block-, Ownership- und bekannten Seek-Prüfungen gegen die aktuelle Runtime. Aktuelle geordnete CC-/MIDI-Neutralität gegenüber a331219d wird unabhängig durch die strengen aktuellen Vorwärtsvergleiche und die vorhandene 1.012er-Matrix abgesichert. Historische und heutige Anforderungen werden ausdrücklich nicht miteinander gleichgesetzt.

## Git-Checkout und Wiederverwendung des instrumentierten Baus

Der Studienbaum darf .git nicht als reguläre Datei voraussetzen: lokale Worktrees besitzen eine Datei, GitHub-Checkouts ein Verzeichnis. Der Prüfwerkzeug-Fix schreibt für beide eine über git rev-parse --absolute-git-dir ermittelte Git-Verweisdatei. Ein eigener negativer/positiver Oracle-Test prüft beide Formen. Produktcode bleibt unberührt.

Der erfolgreiche instrumentierte Kernbau des e70194f2-Laufs wird nur bei exakt identischen unveränderten kompilierten Eingaben, dem ausdrücklich geprüften testexklusiven CMake-Split und identischen Sanitizer-Optionen/Compilerinformationen wiederverwendet. Beide betroffenen Stimmführungsziele werden neu instrumentiert kompiliert. Bei fehlendem Artefakt oder anderen Eingaben erfolgt der vollständige Neubau. Alle Kernfälle werden anschließend erneut in acht vollständig inventarisierten disjunkten Shards ausgeführt; keine Prüfungen werden ausgelassen. Beide tatsächlichen Prozessorläufe von e70194f2 bestanden bereits jeweils 48/48 (Release und ASan/UBSan); ihre Ergebnisse bleiben als gültige Zwischenbelege erhalten, sind jedoch kein Ersatz für die abschließende Release-Gesamtfreigabe.

## Abgeschlossene Freigabe v4.1

Die früheren offenen Angaben sind historische Zwischenstände. Die vollständige Abnahme des Release-Commits e7748438c309e0aacc75784eeb25a28d46cb9f56 ist bestanden: Windows 151/151, Linux-Kern ASan/UBSan 125/125, tatsächlicher Prozessor Release 48/48 und ASan/UBSan 48/48, pluginval Strictness 8 und Paketprüfung erfolgreich. Alle 18 historischen Verträge und 15.125 zusätzliche exakte aktuelle Vorwärtsvergleiche sind bestanden. Originalartefakte, vollständige Testinventare und tatsächlicher öffentlicher Downloadnachweis liegen unter ci-e774/. Das stabile Release v4.1 ist veröffentlicht und der ZIP-Download wurde tatsächlich geprüft. Ausschließlich die freigegebene lokale Follow-Bounds-Korrektur ist als Runtime-Unterschied zu a331219d enthalten. Keine weiteren musikalischen, technischen oder gestalterischen Änderungen; Homepage und Gesamtbundle unverändert.
