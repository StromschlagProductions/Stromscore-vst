# STROMSCORE – unabhängige Entwicklungslinien 4.1 und 5.0

Verbindliche Produktentscheidung des Anwenders vom **8. Dezember 2026**. Diese Festlegung betrifft die weitere Planung; sie ist weder eine Implementierungs- noch eine Veröffentlichungsfreigabe.

## STROMSCORE 5.0 – Orchestral Colours

Die geplante orchestrale Erweiterung wird als **neue Hauptversion STROMSCORE 5.0 – Orchestral Colours** entwickelt. Grundlage für die gemeinsame Auswertung ist der vollständig ausgearbeitete [Architektur- und Materialbericht](research/orchestral-colours/README.md).

Dazu gehören die untersuchten eigenständigen Piano-Funktionen, differenzierten Blechgruppen, die mögliche bibliotheksunabhängige Artikulationssteuerung und die nachgeordneten orchestralen Zusatzfarben. Architekturvarianten, Materialgrenzen und Umsetzungsschritte bleiben Empfehlungen des Berichts, bis sie ausdrücklich zur Implementierung freigegeben werden. Die bloße Festlegung der Hauptversion startet keinen dieser Schritte.

## STROMSCORE 4.1 – The Musical Painter

Die bestehende **4.x-Architektur bleibt als unabhängige Grundlage für STROMSCORE 4.1 – The Musical Painter erhalten**. Ihre weitere Nutzung und Entwicklung setzt die neue orchestrale Architektur nicht voraus.

Diese Grundlage bleibt insbesondere für folgende Vorhaben erhalten:

- die spätere Integration des eigenen Kompositionsmaterials **GARWINDEL** und **CALVARIA**;
- eine **gegebenenfalls performanceoptimierte LIVE-Ausgabe** auf dieser Grundlage.

Die LIVE-Ausgabe ist damit als Möglichkeit vorgemerkt, nicht bereits beschlossen oder umgesetzt. Auch Materialimporte, Performance-Arbeiten und Änderungen an STROMSCHLAG LIVE sind kein Bestandteil dieses Dokumentationsauftrags. Die Trennung der Entwicklungslinien erfordert hier keine neue Kompositionsengine und keinen vorsorglichen Codeumbau.

## Gesicherter gemeinsamer Ausgangspunkt

Technische Grundlage ist Runtime **600748d**, gesichert mit Abschlusscommit **4478f35** auf `develop/musical-quality-revision`. Der vollständige Orchestral-Colours-Untersuchungsstand wurde mit **b4ffc25** auf `develop/orchestral-colours-study` separat dokumentiert. Die elf vorhandenen Stilprofile, Musical Morphing einschließlich CUSTOM/M6.2, musikalischen Referenzen, Installationspakete und Performance-Nachweise bleiben erhalten.

Die hier ergänzte Dokumentation wird ausschließlich auf `develop/orchestral-colours-study` gesichert. Sie ändert weder den musikalischen Entwicklungsbranch noch die Runtime, `VERSION`, GUI, Kataloge, Release-Workflows oder das bestehende offizielle Release 4.0. Es werden keine neuen Produktbranches, Builds, Tags oder Veröffentlichungen allein aus dieser Planungsentscheidung abgeleitet.

Die Namen **4.1 – The Musical Painter** und **5.0 – Orchestral Colours** bezeichnen die ausdrücklich festgelegten zukünftigen Produktlinien. Die tatsächlich zu bauende und zu veröffentlichende Versionsnummer wird erst im jeweils beauftragten Entwicklungsschritt gesetzt; kein automatischer Versionssprung durch diesen Nachtrag.

## Freigegebener Entwicklungsschritt 5.0 P1

Der anschließende Anwenderauftrag gibt Piano und differenzierte feste Blech-Artikulationen einschließlich der ergänzten zweitseitigen Instrumentenoberfläche zur Implementierung frei. Umsetzung ausschließlich auf `develop/orchestral-colours-p1`; Versionskennung 5.0 DEV. Die unabhängige 4.x-Grundlage und das offizielle Release 4.0 werden dadurch nicht verändert. Auftrag, Materialprüfung und Nachweise: [5.0 P1](development/5.0/p1/STATUS.md). Die spätere automatische Artikulationssteuerung, Tremolo und Glissando bleiben unimplementiert.
