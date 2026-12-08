# ORCHESTRAL COLOURS – Architektur- und Materialbericht

**Analyse vom 8. Dezember 2026. Grundlage: Runtime 600748d, Abschluss 4478f35, STROMSCORE 4.0 DEV.** Die vom Anwender berichtete deutliche musikalische Verbesserung der gemeinsamen Qualitätsrevision ist die neue praktische Arbeitsgrundlage. Sie ist keine exhaustive Abnahme aller Parameterkombinationen. Alle elf Stilprofile, die Referenzpakete und Release 4.0 bleiben unverändert.

## Verbindliche Versionsplanung

Ergänzende Anwenderentscheidung vom 8. Dezember 2026: Die geplante orchestrale Erweiterung gehört zur neuen Hauptversion **STROMSCORE 5.0 – Orchestral Colours**. Die bisherige **4.x-Architektur bleibt unabhängig als Grundlage für STROMSCORE 4.1 – The Musical Painter**, die spätere Integration von **GARWINDEL und CALVARIA** sowie eine **gegebenenfalls performanceoptimierte LIVE-Ausgabe** erhalten.

Diese Festlegung startet keine Implementierung und ändert die untersuchte Runtime 600748d nicht. Der Bericht beschreibt weiterhin den tatsächlichen 4.0-DEV-Ausgangsstand; seine Umsetzungsempfehlungen gelten für die geplante 5.0-Linie. Die vollständige Abgrenzung steht in [Produktlinien 4.1 und 5.0](../../PRODUKTLINIEN.md).

## Ergebnis und Empfehlung

Die Erweiterung ist musikalisch sinnvoll und benötigt keine zweite Kompositionsengine. Die wichtigste fehlende Fähigkeit ist die **koordinierte Verteilung vorhandener musikalischer Aufgaben auf zusätzliche Instrumententräger**. Sechs weitere Kanalnummern allein ergeben weder einen Klavierpart noch einen Hornsatz.

Empfohlen wird **Variante D als begrenzte Zielarchitektur**, zunächst **Variante B mit fest gewählten Artikulationen als erste Ausbaustufe**: ein polyphoner Piano-Ausgang und drei getrennte Blechgruppen. Bereits vorhandene Harmonie-, Stimmführungs-, Phrasen-, Figuren- und Morphingpläne bleiben die einzige musikalische Grundlage. Ein begrenzter zusätzlicher Verbraucher verteilt daraus vollständige Aufgaben; er würfelt keine zweite Begleitung. Die automatische Artikulationsumschaltung folgt erst nach Prüfung der tatsächlichen Patches. Sie darf nicht Voraussetzung für den ersten hörbaren Nutzen werden.

Die abstrakten Aufgaben und Artikulationsabsichten gehören zum musikalischen Plan. Bibliotheksname, Patch, Kanal, Keyswitch und technische CC-Zuordnung gehören zur Ausgabekonfiguration. Die Instrumentierung bleibt frei; dieselben Aufgaben können Synthesizer spielen. Die Namen PIANO/HORNS/TRUMPETS/LOW BRASS bezeichnen eine verständliche Orchesterkonfiguration, keine neue Bindung der Kompositionsstrategie an eine Samplebibliothek.

**Minimal sinnvoll** ist zunächst ein Piano-Verbraucher mit Einzelnoten, Akkordanschlägen und koordinierten zwei Händen aus vollständigen vorhandenen Quellmodulen. Das erste zusammenhängende Hörpaket sollte zusätzlich differenziertes Blech mit festen Artikulationen enthalten. Weder ein bloßes AR-Duplikat noch vier dauerhaft zugeschaltete Akkordkopien wären eine ausreichende Umsetzung.

## Lesereihenfolge und Nachweise

1. [Materialbestand sämtlicher elf Stile](MATERIALBESTAND.md): A/B/C/D, konkrete IDs, fehlende Satzinformationen und bereits mögliche Farben.
2. [Instrumente, Register und Artikulationen](INSTRUMENTE.md): Abbey Road One einschließlich aller neun genannten Selections, BBC Pro, Grand Brass und Prüfgrenzen.
3. [Technische Architektur und Integration](ARCHITEKTUR.md): Variantenvergleich, MIDI, Ownership, Transport, CC, CUSTOM und LIVE.
4. [Entwicklungsplan und Abnahmekriterien](ENTWICKLUNGSPLAN.md): kleine technische Grundlage, ein substanzielles erstes Hörpaket, anschließende Artikulationen/Farben.
5. [Gezielte Folgeaufträge für Claude](CLAUDE_FOLGEAUFTRAEGE.md): ausschließlich fehlende kompositorische Informationen, keine erneute allgemeine Stilforschung.
6. [Herstellerquellen](QUELLEN.md) mit PDF-URLs, Abrufdatum und SHA256; [maschinelles Materialinventar](MATERIAL_NACHWEISE.csv), [untersuchte Quelldateien](UNTERSUCHTE_QUELLDATEIEN.json), [praktische Patch-Prüfliste](PATCH_PRUEFUNG.csv).

Die Inventur umfasst 602 Katalogharmonien und die in den Datenpfaden vorhandenen Figuren, Sequenzen und Motivdatensätze sowie 167 einzelne Spuren der drei neuen kanonischen Rhythmusbibliotheken. Insgesamt 1.303 Nachweiszeilen sind **keine 1.303 neuen Musikvorlagen**: Harmonie, Rollenprojektion und kanonische Darstellung überlappen; deaktivierte Einträge sind gekennzeichnet. Die 294 Forschungs-Quelldateien wurden auf Instrumental-/Satzanforderungen abgeglichen. Historische Forschungsfassungen, mitgelieferte Generatoren und MIDI/CSV-Doppeldarstellungen werden nicht als zusätzliche Musik importiert. Die Instrumentierungsempfehlungen der Forschung sind keine automatisch implementierten Policies.

## Wichtige fachliche Befunde

- STROMSCORE besitzt neun Generatorausgänge in sechs musikalischen Ebenen und einen separaten Drum-Sequencer. Das sind weder zehn beliebig austauschbare Instrumententräger noch sechzehn schon vorhandene musikalische Rollen.
- Für Piano ist viel **kompositorisches Material** vorhanden. Die fehlenden Verträge betreffen insbesondere gemeinsame Handplanung, Gesamtpolyphonie, Rollenübernahme und Ausdruck eines perkussiv abklingenden Instruments.
- Für Blech sind Harmonik, Fanfarengesten, Choräle, Ostinati und Melodien vorhanden. Ein expliziter zusammenhängender Horn-/Trompeten-/Low-Brass-Satz mit Stimmzuordnung und Atemlogik fehlt weitgehend. Ein Forschungswort „Horn“ ersetzt diese Daten nicht.
- Native ARO- und BBC-Handbücher bestätigen **Keyswitch, CC-Bereich, Velocity-, Kanal- und Geschwindigkeitsauswahl**. Konkrete Noten sind konfigurierbar. Ein universelles „Spitfire-Mapping“ ist nicht belegt.
- Die untersuchten Legatobeschreibungen verlangen monophone Spielweise. Ein achtstimmiger Horn-Legatopatch ist daraus nicht ableitbar. Mehrstimmige Choräle benötigen geeignete Long-Patches oder bewusst getrennte Instanzen.
- Das Handbuch nennt bei Thematic Horns/Trumpets 125 ms für aufgenommene Übergänge; bei Grand Brass auch 75 ms. **Das sind keine bestätigten Keyswitch-Vorlaufzeiten und kein Grund für 125 ms Pluginlatenz.**
- Grand Brass enthält bereits orchestrierte Verdopplungen. Es ist eine alternative Horn-/Mischfarbe, kein gewöhnlicher Low-Brass-Ersatz und kein Anlass für einen siebten neuen Dauerausgang.
- High-Strings-C2–C6 bedeutet in STROMSCORE **MIDI 48–96**, weil die Oberfläche MIDI 60 als C3 bezeichnet. Das ist die Anwenderkonfiguration, kein verifizierter Herstellerumfang jedes High-Strings-Patches.
- Gesampeltes Tremolo braucht gewöhnlich gehaltene Noten, nicht eine neue 32tel-Maschine. BBC Pro bietet Harp Gliss FX; dessen Tonvorrat, Richtung und Transponierbarkeit sind damit noch nicht bestätigt.

## Vorgeschlagener musikalischer Datenfluss

Das Diagramm beschreibt die Empfehlung, keine bereits implementierte Erweiterung:

```mermaid
flowchart LR
    A[Ein Materialgedanke und harmonische Zeitachse] --> B[Vorhandene Phrasen, Stimmen und Quellmodule]
    B --> C[Begrenzte koordinierte Aufgabenverteilung]
    C --> D[Vorhandener Dispatcher mit instrumentalen Verbrauchern]
    E[Einmalige Patch- und Routingkonfiguration] --> F[Außerhalb des Audiothreads geprüfte Zieltabellen]
    F --> D
    D --> G[Ein deterministischer MIDI-Strom mit sicherem Notenbesitz]
```

Die Konfiguration komponiert keine Noten. Die musikalische Planung kennt keine Library-Keynummern. Piano, Blech und bisherige Rollen teilen denselben Gedanken statt unabhängiger Zufallsentwicklungen.

## Was sofort ohne neue Architektur möglich bleibt

AR oder TU können bereits Celesta, Glockenspiel und manche Harfenfiguren spielen; HM/GS können passende monophone Holz-/Blechlinien tragen. LF kann einen Chor- oder Horn-Long-Patch spielen, KF kurze Blechakkorde. Das ersetzt dann die vorherige Instrumentierung dieser Ausgänge. Eine unabhängige gleichzeitige Klavierbegleitung und ein Blechchor neben den bisherigen Streichern entstehen dadurch nicht. Der unerwünschte Full-Orchestra-Dauereindruck wird nicht als Lösung empfohlen.

## Offene Entscheidungen vor Implementierung

Die Empfehlung entscheidet die Grundrichtung, nicht ungeprüfte Patchdetails. Vor automatischer Umschaltung müssen tatsächliche Keyswitch-/CC-Nummern, Normal-/Latch-Verhalten, spielbare Tasten, Polyphonie, Sampletails und notwendiger Vorlauf an den installierten Patches verifiziert werden. Die Konfigurationsdateien dürfen bis dahin keine geratenen Herstellerdefaults enthalten. Auch die konkret verwendete Studio-One-Pro-8-Routingkette ist praktisch zu bestätigen; aktuelle offizielle Nachfolgedokumentation allein ist kein DAW-Test.

Die erste Ausbaustufe muss bei ausgeschalteten COLOURS exakt die bisherige MIDI-/CC-Ausgabe erzeugen. Bei eingeschalteten Farben haben musikalische Geschlossenheit, vollständige Zellen, manuelle Entscheidungen und unmittelbare XY-Steuerung Vorrang vor Ensemblegröße oder Notenzahl.

**In diesem Auftrag wurde nichts implementiert:** keine Runtime-/GUI-/Katalogänderung, kein neuer Windows-Build, keine Artikulationsengine, keine Änderung an Release 4.0. Es fand keine akustische ARO-/BBC-Hörprüfung statt. Die Implementierung beginnt erst nach gemeinsamer Auswertung dieses Berichts.
