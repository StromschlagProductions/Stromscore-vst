# STROMSCORE 4.0 – Auftrag 13
## CUSTOM JAM – Performance im großen Custom-Feld

### 1. Ausgangslage

Basis: Abschlusscommit `f7ab04f`, Windows-Build `e68c412`, Branch `develop/stromscore-4.0`.

Die praktische Anwenderabnahme von Auftrag 12 ist positiv ausgefallen.

Die CC-Ausdrucksautomatik funktioniert nun grundsätzlich wie gewünscht. Keine weitere Veränderung oder Optimierung der Ausdrucksautomatik in diesem Auftrag.

### 2. Ziel

Das bereits vorhandene große XY-Feld im Custom Builder soll unmittelbar als musikalisches Performance-Feld verwendet werden können.

Keine zusätzliche Ansicht entwickeln.

Der Anwender soll innerhalb des Custom Builders zwischen der Bearbeitung seiner gespeicherten Spielarten und dem musikalischen Spielen des Feldes wechseln können.

### 3. EDIT und JAM

Einen deutlich erkennbaren Umschalter EDIT / JAM in den bestehenden Custom Builder integrieren.

**EDIT**

- Bestehende Bedienung vollständig erhalten.
- Spielarten hinzufügen, entfernen, benennen und positionieren.
- Einflussbereiche wie bisher darstellen.
- Keine Veränderungen des bisherigen Bearbeitungsverhaltens.

**JAM**

- CUSTOM als musikalischen Stil aktivieren.
- Das aktuell ausgewählte Custom-Feld unmittelbar spielbar machen.
- Einen frei beweglichen orangefarbenen Spielpunkt entsprechend dem normalen STROMSCORE-Stimmungsfeld darstellen.
- Durch Klicken und Ziehen im Feld die musikalische XY-Position steuern.
- Die gespeicherten Materialpunkte und ihre Positionen dabei keinesfalls verändern.
- Bearbeitungsfunktionen während JAM gegen versehentliche Bedienung schützen.
- Feldwahl weiterhin ermöglichen.
- Die vorhandene musikalische Custom-Übergangslogik unverändert verwenden.

Der JAM-Modus startet oder stoppt nicht eigenständig den DAW-Transport.

Eine bereits laufende Wiedergabe soll ohne unnötigen Neustart fortgesetzt werden.

Beim Wechsel zwischen EDIT und JAM darf das Custom-Feld nicht umorganisiert werden.

### 4. Musikalische Rückmeldung

Die vorhandenen Einflussbereiche, Punktnamen und das Orientierungsraster erhalten.

Der bewegliche Spielpunkt muss eindeutig von den gespeicherten Materialpunkten unterscheidbar sein.

Die angewählte und die tatsächlich erklingende Spielart sinnvoll kenntlich machen, insbesondere wenn ein musikalischer Übergang noch aussteht.

Keine zusätzliche große Informationsanzeige entwickeln.

Das Feld soll übersichtlich bleiben und sich unmittelbar zum Spielen eignen.

### 5. Zusätzliche Unruhe im CUSTOM-Modus

Die normale Z-Achse von STROMSCORE bleibt vollständig unverändert.

Der Anwender ist mit ihrem bisherigen Verhalten im normalen Stimmungsfeld grundsätzlich zufrieden.

Im CUSTOM-Modus darf zusätzliche Unruhe jedoch niemals die gespeicherte musikalische Identität durch eine andere Spielart ersetzen.

Gewünscht ist deshalb eine eigenständige Custom-Unruhesteuerung, die sich musikalisch am bisherigen Extrembereich der normalen Z-Achse zwischen ungefähr 80 und 100 Prozent orientiert.

Die vorhandene Riss-Funktion und weitere geeignete instrumentale Spannungselemente untersuchen und gezielt verwenden.

Nicht einfach den regulären Z-Wert global auf 80–100 Prozent umrechnen.

Die zusätzliche Unruhe soll ausschließlich geeignete instrumentale und musikalische Spannungselemente innerhalb der gewählten Spielart verstärken.

Harmonische Schutzregeln und Instrumentengrenzen weiterhin respektieren.

Bei vollständig zurückgedrehter zusätzlicher Unruhe:

- Keine zusätzliche Modifikation der gespeicherten Spielart.
- Ursprüngliche musikalische Identität erhalten.
- Ursprünglich gespeicherte Eigenschaften nicht abschwächen oder überschreiben.

Bei zunehmender zusätzlicher Unruhe:

- Geeignete nervöse Spannungsfiguren und instrumentale Akzente zulassen.
- Bis hin zu den bereits vorhandenen extremen Streicherfiguren.
- Keine Auswahl anderer harmonischer Wendungen oder gespeicherter Spielarten.
- Keine pauschale Veränderung aller Instrumentenrollen.

Keine neuen musikalischen Effektarten für diesen Auftrag erfinden.

### 6. Bedienung der Custom-Unruhe

Im bestehenden Custom Builder einen kompakten Drehregler mit der Beschriftung UNRUHE integrieren.

- Bedienbereich von AUS bis MAX.
- Keine irreführende Anzeige von 80–100 Prozent.
- Im JAM-Modus zusätzlich über das Mausrad innerhalb des Feldes steuerbar.
- Drehregler, Spielpunktdarstellung und Mausrad synchronisieren.
- Vorhandene orangefarbene beziehungsweise rote Akzentfarben sinnvoll verwenden.

Die zusätzliche Custom-Unruhe als eigenständige Performance-Einstellung behandeln.

Den bestehenden normalen Z-Wert beim Wechsel zwischen normalen Stilprofilen und CUSTOM nicht unbeabsichtigt überschreiben.

Auch bei Rückkehr aus dem Custom Builder in die normale CUSTOM-Spielansicht muss die musikalische Einstellung konsistent bleiben.

### 7. STROMSCHLAG LIVE

Die zusätzliche Custom-Unruhe soll später auch auf dem iPad bedienbar sein.

Deshalb die Zustandsverwaltung und Schnittstelle entsprechend sauber vorbereiten.

Die bisherige LIVE-Schnittstelle und das Verhalten normaler Stilprofile erhalten.

Bestehende Z-Befehle nicht stillschweigend mit einer anderen Bedeutung versehen.

Falls eine Schnittstellenerweiterung erforderlich ist, diese eindeutig dokumentieren.

Keine Änderungen am STROMSCHLAG-LIVE-Partnerrepository im Rahmen dieses Auftrags.

### 8. ZURÜCK-Button – abschließende optische Korrektur

Der Button befindet sich inzwischen an der richtigen Position.

Letzter Anwenderwunsch:

- Horizontale Breite beibehalten.
- Oberkante und Unterkante bündig mit SPEICHERN, LADEN und FELD ENTFERNEN.
- Identische Buttonhöhe wie die übrigen Buttons der Zeile.
- Orangefarbene Beschriftung ZURÜCK beibehalten.
- Neutralen Hintergrund beibehalten.

Der Button soll nicht mehr nach unten überstehen.

### 9. Unveränderte Funktionen

Keine Änderungen an:

- Normaler XYZ-Materialauswahl.
- Harmonik und stilistischem Vokabular.
- CC-Ausdrucksautomatik aus Auftrag 12.
- DICHTE.
- Grundsätzlicher Custom-Materialidentität.
- Vorhandener Voronoi-Feldgeometrie.
- ALTERNATIVE und ZURÜCK im musikalischen Kontext.
- HARMONIE HALTEN.
- Bestehendem normalen Kompositionsverhalten.

Keine Tremolo-Erweiterung in diesem Auftrag.

### 10. Gezielte Prüfung und Abschluss

Insbesondere prüfen:

- Tatsächlicher Wechsel EDIT / JAM.
- Spielen des Feldes mit Maus und Mausrad.
- Keine unbeabsichtigte Veränderung gespeicherter Punkte.
- Konsistente musikalische Position zwischen Custom Builder und Hauptansicht.
- Zusätzliche Unruhe AUS verändert die bisherige Custom-Ausgabe nicht.
- Zusätzliche Unruhe verändert niemals die musikalische Materialidentität.
- Normale Stilprofile bleiben unverändert.
- Korrekte Zustandswiederherstellung.
- Beide Themes und vorhandene Skalierungen.

Gezielte lokale Funktions-, GUI- und Regressionstests.

Keine umfassende Architekturüberarbeitung und keine vollständigen wiederholten Linux-/Sanitizer-Zyklen.

Anschließend einen gemeinsamen Windows-x64-VST3-Testbuild bereitstellen.

Commit, Push, Downloadlink und kompakter deutschsprachiger Bericht.

Version weiterhin 4.0 DEV. Kein Release, kein Tag.

Entwicklungsstopp für die praktische Anwenderabnahme.