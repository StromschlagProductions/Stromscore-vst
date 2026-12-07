# Echtzeit-Performance Phase 2 – gesicherter Arbeitsstand

## Praktische Abnahme von 71d9673

Anwenderbericht vom 7. Dezember 2026: Studio One Pro8,64Samples, Dropout-SchutzNiedrig. Keine erneuten massiven CPU-Spitzen, keine aufgefallenen Knackser/Wiedergabeunterbrechungen. Meiste Stile0–1%, Williams/Herrmann gelegentlich etwa5%, auch bei statischem XY während autonomer Entwicklung. Erste Korrektur praktisch sehr positiv bewertet. Kein Anspruch auf exhaustive Prüfung aller Projekte/Parameter.

## Auftrag und Grenzen

Weitere Reserven für schwächere Live-Laptops untersuchen. Ausgangsbasis71d9673/06725a4; Musik, Morphing, Vokabular, Reaktionszeiten und Release4.0 unverändert. Kein unsicherer Cache. Nur nachgewiesen wirksame, exakt MIDI-/CC-neutrale Optimierungen übernehmen. M6.2/M7 gestoppt. Vorhandene Diagnostik/Messdaten bleiben erhalten. Bei substanzieller Verbesserung ein gemeinsamer geprüfter Windows-DEV-Meilenstein.

## Untersuchung

Zunächst unveränderliche harmonische Bindungen untersuchen, bevor umfangreiche Zustands-Caches erwogen werden. Kontextprüfung und Schichtzugriff durchlaufen die gleichen statischen Bindungslisten millionenfach. Ein vorberechneter Index kann diese Arbeit vermeiden, ohne ein musikalisches Ergebnis oder eine Lebensdauer zu speichern. Dynamische/abweichende Policy-Daten müssen weiterhin korrekt über den vollständigen ursprünglichen Pfad ausgewertet werden.

Abfrageübergreifende Motiv-/Einsatz-Caches werden nicht allein durch unverändertes XY autorisiert: Aufnahmepräfix, Harmoniehistorie, Phrasen-/Eintrittsposition, Stimme, Rollenkonflikte und Variantenplanung können sich unabhängig davon ändern. Umfang und Nutzen erst messen; keine zusätzliche Zustandsarchitektur vorsorglich einführen.

## Dritter nachgewiesener Engpass

Nach den ersten beiden Korrekturen bleiben bei Herrmann6,72Millionen volle Passing-Harmonieprüfungen im Beispiel. `locate` berechnet die Eignung vor `freeTransition`, obwohl dessen bestehende Intensitätsbedingung in diesen Fällen ohnehin einen direkten Übergang verlangt. Die unveränderte musikalische Bedingung wird jetzt zuerst ausgewertet; `motifHarmonyKey` verwendet dieselbe Kurzschlussreihenfolge. Keine neue Schwelle und keine globale Änderung von `allowsPassingHarmony` (insbesondere unabhängige Pedalregeln bleiben erhalten). 1.620 exakte Noten-/CC-Vergleiche inklusive unmittelbarer Nachbarn der bestehenden0,6-Grenze bestanden.

Der Zwischenlauf47875798487 aufbd5c037 wurde vor einem Paketabschluss abgebrochen, damit nur ein gemeinsamer finaler Prüfbau geliefert wird. Vollständige Messdaten des Zwei-Korrekturen-Standes liegen unter results/TWO_FIXES. Abschließende Quellen werden jetzt eingefroren; weitere Runtime-Optimierungen sind in diesem Paket nicht vorgesehen.

## Abschließende lokale Prüfung

Laufzeitquellen eingefroren auf121671b, finaler Windows-Prüflauf47881336983 gestartet. 1.620 exakte Noten-/CC-Vergleiche, zehn gezielte tatsächliche Prozessortests und die Abfrage-Zustandsprüfungen einschließlich54weiter64-Takt-Feldfahrten bestanden. Finale194Linux-Vergleichspaare und24gepaarte128-Takt-Langläufe ebenfalls ohne MIDI-/CC-Abweichung abgeschlossen. Rohdaten und Limits im PERFORMANCE_REPORT.md. Keine weiteren Runtime-Änderungen vorgesehen; Windows-Nachweise folgen im selben Dokumentationspfad.

## Abschluss

121671b vollständig geprüft:Windows-Lauf47881336983 grün,68/68 native CTests ohne Skip, neun LIVE-Gruppen, sieben Paketprüfer-Tests, pluginval Strictness8, heruntergeladenes Installations-ZIP zusätzlich verifiziert.412 tatsächliche Plugin-Vergleichspaare und1.620 exakte Generator-MIDI-/CC-Vergleiche ohne Abweichung. Quelle121671b bleibt eingefroren; spätere Commits ausschließlich Befunde/Artefakte. Download/Anleitung unter windows/README.md. Startlast bei64Samples und seltene Linux-Spitzen als Grenzen ausdrücklich dokumentiert. Keine weiteren Runtime-Änderungen in diesem Paket. Entwicklungsstopp, keine Fortsetzung M6.2/M7, Release4.0 unverändert.
