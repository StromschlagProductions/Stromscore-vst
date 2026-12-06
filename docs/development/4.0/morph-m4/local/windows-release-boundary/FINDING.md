# Blockgrenze: tatsächlicher zweiter Windows-Befund

Lauf 47618130965 auf 180b073 scheiterte am abschließenden Gate: 56/57 Funktionstests bestanden, MusicalExpression nicht bestanden. LIVE: 9/9; die echte CUSTOM-GUI-Prüfung bestand. Kein Paket dieses roten Laufs wird als geprüft geliefert.

Nach Neubau mit aktuellem Quellstand lokal identisch reproduziert: Dark Synth, interne Fahrt, Swing 0,6, 48 kHz/100 BPM. 758/758 Notenereignisse und 598/598 CC-Ereignisse. Erstes abweichendes Ereignis: AR-Note-off 81 auf Kanal5, Sample172223 bei kleinem gegenüber172224 bei großem Block; sämtliche CC-Ereignisse gleich. Der frühere lokale Ausdruckstest stammte noch vom älteren Header und war deshalb kein gültiger Nachweis für diesen Stand.

Tick5736 wird mit dieser Swing-Ausführung zu q5,979995000198483 = Sample172223,8560057163. Die korrekte Rundung lautet172224. Der Dispatcher klammerte die Freigabe am Ende eines kleinen Blocks auf dessen letztes Sample172223. Die vorhandene aktive Notenforderung bleibt jetzt bei einer ausschließlich anstehenden Freigabe, deren gerundetes Sample zum nächsten Block gehört, bis zu diesem nächsten Block erhalten. Keine Verschiebung von Onset-/Strukturplanern, keine neue Zeitbasis oder Warteschlange, keine CC-/Noteninhaltsänderung. Frühere fehlerhafte Ausgaben können sich an diesem Grenzfall um ein Sample ändern.

Regression: synthetische tatsächliche Notenforderung mit Tick5736, fünf Blockgrößen, exakt erwartetes Note-off-Sample und keine Allokationen. Der unveränderte vollständige Ausdrucksvergleich wird zusätzlich erneut ausgeführt und bleibt strikt ereignisgleich; die neue Diagnoseausgabe zeigt bei künftigem Fehler Profil und erste Abweichung. Execution wird in den gezielten Windows-Meilenstein aufgenommen:58 statt57 Gruppen.

## Zusätzliche historische Gesamtprüfung

Der zusätzlich gestartete alte Gesamttest `Execution` erwartet bei kaltem Einstieg mit Gegenstimme an q16,5 den ersten Ton nach36000 Samples. Die **unveränderte eingefrorene M3-Referenz67fa5c1** liefert bereits Sample0 und scheitert an exakt dieser Assertion (siehe baseline-old-execution.log). Das passt nicht mehr zur inzwischen freigegebenen Transportsemantik. Dies ist kein M4- oder Freigabegrenzenfehler. Keine Änderung dieser Transportlogik und keine Abschwächung der alten Assertion in diesem Paket.

Die neue gezielte CTest-Gruppe `ExecutionReleaseBoundary` ruft ausschließlich den hinzugefügten exakt prüfenden Freigabegrenzentest auf. Der bisherige vollständige `Execution`-Test bleibt unverändert verfügbar, einschließlich seiner derzeit historischen Erwartung. Keine Behauptung einer vollständigen Gesamtsuite-Abnahme; der Windows-DEV-Meilenstein erhält die57 bestehenden gezielten Gruppen plus diesen einen nachgewiesen relevanten Regressionstest.

Die beiden gezielten Gruppen MusicalExpression und ExecutionReleaseBoundary bestehen lokal nach sauberem Neubau:2/2 ohne Fehler/Skip. Der neue Test prüft die exakte erwartete Freigabe in fünf Blockgrößen.

## Strenger musikalischer Referenzvergleich nach der technischen Korrektur

108 Barry-Ströme weiterhin exakt gegenüber67fa5c1. Von90 anderen Kontrollströmen sind82 roh exakt. Acht Goldsmith-Ströme enthalten163 Note-offs jeweils exakt ein Sample später; keine veränderten Note-ons, Tonhöhen, Velocity, CC, Anzahl oder Reihenfolge. Sämtliche90 sind zusätzlich bytegleich gegen einen unabhängig gebauten M3-Renderer mit **nur** dieser isolierten technischen Freigabekorrektur geprüft. Kein toleranter Vergleich und keine versteckte musikalische Abweichung. `RESULTS.json` enthält jedes konkrete Vorher-/Nachher-Ereignis. Reproduzierbarer Kontrollbau: `isolated_release_reference.py`; die akzeptierte Quelle und ihr Paket bleiben unverändert.

Alle28 MIDI-A/B-Hördateien, Rohdateien und Feldkarten besitzen nach der Neuberechnung identische Member-Inhalte. Die bereits gespeicherten ZIPs bleiben erhalten; keine neuen Hörinhalte durch eine technische Ein-Sample-Korrektur.
