# STROMSCORE 5.0 – GUI-Überarbeitung und Platzoptimierung

Die aktuelle GUI mit den beiden Instrumentenseiten BASISORCHESTER und ORCHESTRAL COLOURS geht grundsätzlich in die richtige Richtung.

Allerdings wird momentan insbesondere im unteren Bereich unnötig viel Platz verschenkt. Die Oberfläche soll deshalb gezielt überarbeitet und kompakter gestaltet werden.

Die folgenden Änderungen sind verbindlich.

## 1. Globale Instrumentenleiste verschieben

Die derzeit ganz unten positionierte Instrumentenleiste mit sämtlichen Mute-/Solo-Buttons und Aktivitätsanzeigen soll unmittelbar unterhalb der Zeile mit den beiden Instrumentenseiten angeordnet werden.

Neue Reihenfolge von oben nach unten:

1. Hauptbereich mit XY-Feld, Stilwahl, Harmonieanzeige und globalen Einstellungen.
2. Einklappbarer Bereich SZENE / FAHRT.
3. Umschaltung BASISORCHESTER / ORCHESTRAL COLOURS einschließlich der globalen Palettenaktivierung.
4. Globale Instrumentenleiste.
5. Detailkästen der aktuell ausgewählten Instrumentenseite.

Die globale Instrumentenleiste bleibt unabhängig von der ausgewählten Instrumentenseite vollständig sichtbar.

Reihenfolge der Instrumente:

- FLÄCHE
- BASS
- ARP
- AKZENTE
- GEGENSTIMME
- MELODIE
- PIANO
- HORNS
- TRUMPETS
- LOW BRASS
- DRUMS

Sämtliche vorhandenen Mute-/Solo-Funktionen und Aktivitätsanzeigen bleiben erhalten.

Die Leiste soll kompakt, übersichtlich und gestalterisch in die bestehende Oberfläche integriert sein.

## 2. Redundante Bedienelemente entfernen

Die Mute-/Solo-Buttons und Aktivitätsanzeigen innerhalb der großen Instrumentenkästen vollständig entfernen.

Dies gilt gleichermaßen für BASISORCHESTER und ORCHESTRAL COLOURS.

Diese Funktionen sind bereits vollständig über die globale Instrumentenleiste erreichbar und benötigen keine doppelte Darstellung.

Die großen Instrumentenkästen dienen künftig ausschließlich der instrumentenspezifischen Detailkonfiguration.

Keine musikalischen Funktionen entfernen, sondern lediglich deren redundante GUI-Darstellung.

## 3. Vertikale Abstände innerhalb der Instrumentenkästen optimieren

Aktuell befindet sich insbesondere zwischen den mittleren Bedienelementen wie „folgt den Akkorden“ und den unteren Einstellungen für Intensität, Oktave und Tonumfang ein unnötig großer vertikaler Leerraum.

Diesen Abstand deutlich reduzieren.

Die Abstände zwischen sämtlichen aufeinanderfolgenden Bedienelementen sollen grundsätzlich einheitlich sein und sich an den bereits vorhandenen kompakten Abständen der oberen Bedienelemente orientieren.

Insbesondere:

- Keine künstliche Verankerung der unteren Bedienelemente am unteren Rand, wenn dadurch große Leerflächen entstehen.
- Intensität, Oktave und Tonumfang direkt unterhalb der vorhergehenden Bedienelemente anordnen.
- Einheitliche Abstände und konsistente Ausrichtung.
- Instrumentenkästen anhand ihres tatsächlichen Inhalts dimensionieren.
- Unterschiedliche Inhalte der einzelnen Instrumentenkästen gestalterisch berücksichtigen.

Die Bedienelemente selbst nicht unnötig verkleinern. Der Platzgewinn soll primär durch eine sinnvollere Anordnung und die Entfernung redundanter Elemente entstehen.

Auch auf der Seite ORCHESTRAL COLOURS dieselben Layoutgrundsätze anwenden.

## 4. SZENE / FAHRT einklappbar gestalten

Der gesamte bisher dauerhaft sichtbare Bereich SZENE / FAHRT soll zu einem auf- und zuklappbaren Abschnitt werden.

Begründung:

Der Anwender arbeitet seit Einführung des Musical Morphings überwiegend mit dem freien XY-Spiel über Punkt A. Aufbau, automatische Fahrt, Szenenlängen, Punkt B und Zwischenpunkte werden inzwischen nur noch selten benötigt.

Diese Funktionen sollen vollständig erhalten bleiben, müssen jedoch nicht permanent sichtbar sein.

### Gewünschtes Verhalten

- Kompakte Kopfzeile „SZENE / FAHRT“ mit eindeutig erkennbarem Auf-/Zuklappsymbol.
- Im aufgeklappten Zustand sämtliche bisherigen Bedienelemente vollständig anzeigen.
- Im zugeklappten Zustand ausschließlich die kompakte Kopfzeile anzeigen.
- Den dadurch gewonnenen Platz tatsächlich freigeben.
- Alle darunterliegenden GUI-Bereiche entsprechend nach oben verschieben.
- Keine unsichtbare, weiterhin reservierte Leerfläche hinterlassen.
- Die letzte gewählte Darstellung persistent als persönliche GUI-Einstellung speichern.

Standardmäßig soll der Bereich bei einer neuen Installation eingeklappt sein.

Falls eine Szene oder Fahrt aktiv ist, diesen Zustand auch bei eingeklapptem Bereich kompakt und eindeutig anzeigen.

Das Einklappen darf keinerlei Einfluss auf laufende Szenen, Fahrten, Automationen oder den musikalischen Zustand haben.

### Szene beenden

Prüfe, ob „Szene beenden“ als kompakter Schnellzugriff auch bei eingeklapptem Bereich sinnvoll erreichbar bleiben kann.

Der Anwender könnte diese Funktion insbesondere beim freien Spielen oder späteren Live-Einsatz benötigen.

Keine zusätzliche große Bedienzeile dafür schaffen.

## 5. Tatsächliche Fenstergröße und dynamisches Layout

Der durch die Änderungen gewonnene Platz soll zu einer tatsächlich kompakteren Plugin-Oberfläche führen.

Nicht lediglich die Inhalte verschieben und die bisherige Fensterhöhe unverändert mit zusätzlichen Leerflächen beibehalten.

Insbesondere prüfen:

- Sinnvolle Fensterhöhe bei eingeklapptem SZENE-/FAHRT-Bereich.
- Sinnvolle Fensterhöhe bei aufgeklapptem Bereich.
- Konsistente Skalierung beider Instrumentenseiten.
- Kompatibilität mit der vorhandenen Fenstergrößenspeicherung.
- Verhalten beim Umschalten zwischen BASISORCHESTER und ORCHESTRAL COLOURS.
- Darstellung auf kleineren Laptop-Bildschirmen.

Beim Wechsel der Instrumentenseite soll die Fenstergröße möglichst stabil bleiben.

Die bestehende Fensterbreite möglichst erhalten.

Das XY-Feld, die Harmonieanzeige und die übrigen Hauptbedienelemente nicht verkleinern, um Platz für die neuen Funktionen zu schaffen.

Keine unnötige horizontale oder vertikale Scrollbar einführen.

## 6. Gestalterische Grundsätze

Die bestehende STROMSCORE-Gestaltung grundsätzlich erhalten.

Insbesondere:

- Bestehendes Farbschema.
- Dunkles und helles Theme.
- Typografie.
- Gestaltung der Buttons.
- Orangefarbene Akzentfarbe.
- Bestehende Bedienphilosophie.

Die Überarbeitung soll nicht zu einer vollständigen Neugestaltung führen.

Ziel ist eine kompaktere, professionellere und weniger redundante Weiterentwicklung der vorhandenen Oberfläche.

## 7. Technische Absicherung

Die GUI-Änderungen dürfen keinerlei musikalische Auswirkungen haben.

Insbesondere dürfen folgende Vorgänge weder Noten noch musikalische Zustände verändern:

- Wechsel der Instrumentenseite.
- Ein- und Ausklappen von SZENE / FAHRT.
- Verändern der Fenstergröße.
- Theme-Wechsel.

Mute/Solo, Aktivitätsanzeigen, Instrumentenaktivierung und sämtliche Parameterzuordnungen müssen weiterhin vollständig synchronisiert sein.

Keine mehrfachen Parameterbindungen durch redundante GUI-Elemente.

Bestehende Automationen, Projektzustände, LIVE-Kommunikation und Performance-Verträge erhalten.

## 8. Visuelle Prüfung

Vor Abschluss die tatsächlich gerenderte Plugin-Oberfläche überprüfen.

Mindestens folgende Kombinationen visuell kontrollieren:

- BASISORCHESTER, SZENE / FAHRT eingeklappt.
- BASISORCHESTER, SZENE / FAHRT aufgeklappt.
- ORCHESTRAL COLOURS, SZENE / FAHRT eingeklappt.
- ORCHESTRAL COLOURS, SZENE / FAHRT aufgeklappt.
- Beide GUI-Themes.
- Normale und kleinere Fenstergröße.

Insbesondere auf abgeschnittene Texte, überlappende Bedienelemente, unnötige Leerflächen und inkonsistente Abstände achten.

Die tatsächlichen gerenderten Ansichten als Screenshots im Entwicklungsbericht sichern.

Nicht lediglich anhand rechnerischer Komponentenkoordinaten behaupten, dass das Layout funktioniert.

## 9. Abschluss

Diese Änderungen direkt in den aktuellen STROMSCORE-5.0-Entwicklungsstand integrieren.

Keine separate Entwicklungsbaustelle eröffnen.

Keine zusätzlichen musikalischen Funktionen implementieren.

Die unabhängige 4.x-Entwicklungslinie bleibt unverändert.

Der entscheidende Maßstab:

**Weniger Platzverbrauch durch bessere Anordnung – nicht durch kleinere Bedienelemente, schlechtere Lesbarkeit oder eingeschränkte Funktionalität.**


## Verbindliche Ergänzung des Anwenders

Gegenstimme und Melodie sollen dieselbe Kastenhöhe und Ausrichtung wie die übrigen Basisinstrumente besitzen. Keine künstliche Spreizung der Bedienelemente; einheitliche Kastenaußenkanten bei weiterhin kompaktem Inhalt.
