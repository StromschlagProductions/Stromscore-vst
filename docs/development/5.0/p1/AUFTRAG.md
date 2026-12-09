# STROMSCORE 5.0 – ORCHESTRAL COLOURS
## P1 – Piano und differenzierte Blechbläser

### 1. Entwicklungsgrundlage und Versionsschnitt

Die bisherige musikalische Entwicklungsreihe besitzt folgenden gesicherten Stand:

- Runtime `600748d`
- Abschlusscommit `4478f35`
- Branch `develop/musical-quality-revision`

Die vollständige Orchestral-Colours-Architekturstudie liegt vor:

- Commit `a3b7b2e`
- Branch `develop/orchestral-colours-study`
- Dokumentation unter `docs/research/orchestral-colours/`

Die verbindliche Produktlinienplanung unter `docs/PRODUKTLINIEN.md` berücksichtigen.

Beginne nun die Implementierung der neuen Hauptversion:

**STROMSCORE 5.0 – Orchestral Colours**

Einen eigenständigen Entwicklungsbranch für 5.0 P1 anlegen.

Die bisherige Vierer-Architektur einschließlich des dauerhaft gesicherten Windows-Builds bleibt unabhängig erhalten.

Keine orchestralen Erweiterungen in die bisherige 4.x-Entwicklungslinie übernehmen.

Diese bleibt insbesondere Grundlage für:

- STROMSCORE 4.1 – The Musical Painter.
- Die spätere Integration von GARWINDEL und CALVARIA.
- Eine gegebenenfalls performanceoptimierte LIVE-Ausgabe.

Noch kein offizielles Release erstellen.

### 2. Musikalisches Materialpaket

Das beigefügte Paket `STROMSCORE_ORCHESTRAL_COLOURS_P1.zip` wurde von Claude auf Grundlage der abgeschlossenen Architekturstudie erstellt.

Enthalten:

- Acht Piano-Module mit neun Zellen.
- Acht differenzierte Blechbläser-Satzverfahren.
- 52 MIDI-Studien.
- 4.576 ausgearbeitete Noten.
- Individuelle Verwendungsregeln für sämtliche elf Stilprofile.
- Aufgabenübernahmen und Übergangsregeln.
- JSON- und CSV-Materialdaten.
- Generator, unabhängiger Exportprüfer und Mutationstest.
- Technische Übergabe an Codex.

Die unabhängige Exportprüfung wurde außerhalb des Erzeugungsscripts erneut ausgeführt und meldet null Fehler.

Der Mutationstest erkannte bei erneuter Ausführung ohne lokale Repository-Kopie 25 von 26 Fehlern. Die einzige nicht erkannte Mutation betrifft eine manipulierte Repository-Quellprüfsumme.

Deshalb sämtliche Material- und Quellenprüfungen einschließlich des vollständigen Mutationstests mit dem tatsächlichen Repository wiederholen.

Anschließend unmittelbar mit der Implementierung beginnen, sofern keine grundlegenden ungelösten Architekturprobleme dagegen sprechen.

Keine zusätzliche Anwenderfreigabe der Materialanalyse erforderlich.

### 3. Verbindliche Zielarchitektur

Die in der Architekturstudie empfohlene hybride Architektur D wird grundsätzlich akzeptiert.

Die erste Ausbaustufe verwendet jedoch zunächst getrennte Instrumentengruppen mit festen Artikulationen entsprechend Variante B.

Die spätere flexible Artikulations- und Routingarchitektur bereits konzeptionell berücksichtigen, aber noch nicht vollständig implementieren.

Verbindlich:

- Ein gemeinsamer musikalischer Kompositionskern.
- Eine gemeinsame Harmoniezeitachse.
- Eine gemeinsame musikalische Phrasenplanung.
- Eine gemeinsame Stimmführung.
- Koordinierte instrumentale Aufgaben.
- Musical Morphing.
- Keine unabhängig parallel komponierenden Generatoren.

Piano und Blech verwenden die vorhandenen musikalischen Gedanken.

Sie können vorhandene Aufgaben ergänzen, übernehmen oder bewusst schweigen.

### 4. Erweiterte MIDI-Rollen

Die bisherige Standardbelegung bleibt erhalten:

1. Lange Fläche
2. Kurze Fläche
3. Langer Bass
4. Kurzer Bass
5. Arpeggio
6. Tupfer
7. Stich
8. Gegenstimme
9. Hauptmelodie
10. Drums

Neu:

11. PIANO
12. HORNS
13. TRUMPETS
14. LOW BRASS

Alle Kanalzuordnungen bleiben frei konfigurierbar.

Kanäle 15 und 16 bleiben vorerst verfügbar.

Tremolo und Glissando sind nicht Bestandteil dieser ersten Implementierung.

Keine neuen MIDI-Ports voraussetzen.

### 5. Bestandsschutz und musikalischer Vergleich

Eine zentrale Aktivierung beziehungsweise Deaktivierung der gesamten Orchestral-Colours-Erweiterung vorsehen.

Zusätzlich müssen Piano, Horns, Trumpets und Low Brass individuell aktivierbar sein.

Die neuen Farben sind standardmäßig deaktiviert.

Bei vollständig deaktivierter Orchestererweiterung müssen sämtliche elf bisherigen Stilprofile und CUSTOM dieselben musikalischen MIDI-/CC-Ausgaben wie die gesicherte Runtime `600748d` erzeugen.

Keine musikalischen Änderungen an den bisherigen Profilen unter dem Vorwand einer orchestralen Erweiterung.

Dies gilt insbesondere für:

- XY-Spielgefühl.
- Harmonik.
- Rhythmik.
- Motivgedächtnis.
- Stimmführung.
- Musical Morphing.
- UNRUHE.
- RISS.
- Autonome musikalische Entwicklung.

### 6. Höchste musikalische Priorität: Ausgewogenheit

Der Anwender hat ausdrücklich darauf hingewiesen, dass die neuen Instrumente die vertrauten musikalischen Eigenschaften der bisherigen Profile nicht verdrängen dürfen.

Die bestehende musikalische Ausgewogenheit ist verbindlicher Referenzmaßstab.

Insbesondere:

- Ruhige Streicherpassagen müssen weiterhin möglich sein.
- Kein pauschales Hinzufügen von Klavier in sämtlichen niedrigen Intensitätsbereichen.
- Keine permanenten Klavierfiguren allein aufgrund der Verfügbarkeit des Piano-Ausgangs.
- Keine ständig einsetzenden Trompetenfanfaren.
- Kein automatisch massives Blech bei höheren Intensitäten.
- Keine pauschale Erhöhung der musikalischen Dichte.
- Keine permanente Verdopplung von Streichern, Bass und Blech.

Die neuen Farben sollen den musikalischen Malkasten erweitern und nicht die bisherigen Farben ersetzen.

Es muss möglich sein, auch bei vollständig aktivierter Orchesterpalette längere Zeit ausschließlich oder überwiegend mit den bisherigen Instrumenten zu spielen.

Das Schweigen einer zusätzlichen Instrumentengruppe ist eine gleichwertige musikalische Entscheidung.

Bei Americana und X-MAS darf das Klavier dagegen ausdrücklich gelegentlich eine tragende Funktion übernehmen.

Keine neuen globalen Aktivierungsschwellen, starren Pausenquoten oder pauschalen Intensitätsverbote.

Die Auswahl muss sich aus dem musikalischen Gedanken, dem Stilprofil, der tatsächlichen Harmonie und der vorhandenen Textur ergeben.

### 7. PIANO

Die acht vorhandenen Piano-Module und neun Zellen vollständig auf ihre technische Eignung prüfen.

Insbesondere:

- OC-P01 – Einzelne Klaviertöne.
- OC-P02a/b – Americana-Wiege und Kerzenlicht-Klavier.
- OC-P03 – Synkopierte warme Akkorde.
- OC-P04 – Mäandernde Klavierbegleitung.
- OC-P05 – Unabhängiger 5/8-Zyklus.
- OC-P06 – Kurze melodische Antwort.
- OC-P07 – Tiefe Einzeltöne.
- OC-P08 – Dramatischer Akkordakzent.

Die vorhandenen kanonischen Quellen und Laufzeitidentitäten erhalten.

Die beiden Hände bilden einen gemeinsamen musikalischen Gedanken und verwenden einen polyphonen MIDI-Ausgang.

Keine unabhängige Auswahl beider Hände.

Keine bloße Duplizierung des bestehenden Arpeggios.

Unabhängige Notendauern, physischer Tastenbesitz, Gesamtpolyphonie und tatsächliche harmonische Bindungen berücksichtigen.

### 8. Klavier und vorhandene Bassrollen

Die im Materialpaket vorgesehenen Bassübernahmen grundsätzlich erhalten.

Wenn die linke Hand tatsächlich die Bassaufgabe übernimmt, dürfen konkurrierende Bassfiguren für diesen musikalischen Gedanken zurücktreten.

Dies darf jedoch nicht als pauschaler Ausschluss einer gemeinsamen Klavier- und Cellobegleitung umgesetzt werden.

Unterscheide:

- Vollständige Bassübernahme durch Piano.
- Klavierbegleitung über unabhängigem Streicherbass.
- Gezielte koordinierte Ergänzung eines vorhandenen Basses.
- Piano ohne linke Bassfunktion.

Die dokumentierten Modulvarianten und manuellen Anwenderentscheidungen berücksichtigen.

Keine ungeprüfte automatische Unterdrückung beider Bassrollen.

Bei Mute, deaktiviertem Piano oder nicht realisierbarem Piano-Part muss die bisherige musikalische Bassfunktion sinnvoll erhalten bleiben beziehungsweise wieder übernommen werden.

Keine unbeabsichtigten Lücken.

### 9. Physischer Tastenbesitz

Die dokumentierten gemeinsamen Klaviertasten-Verträge prüfen und in die vorhandene Ownership-Architektur integrieren.

Gleichzeitig von beiden Händen beanspruchte identische MIDI-Töne benötigen einen eindeutigen physischen Besitzer.

Bei beabsichtigtem Neuanschlag sichere Note-off-/Note-on-Reihenfolge.

Fortbestehende musikalische Haltedauern müssen korrekt erhalten bleiben.

Keine unkontrollierten Überlappungen derselben MIDI-Taste.

Keine verlorenen Bassnoten oder vorzeitig abgeschnittenen Oberstimmen.

Die vier dokumentierten Griffweitenhinweise sind keine zwingenden Fehler eines virtuellen Klaviers.

Keine stillschweigende Veränderung der Quellvoicings allein zur Simulation einer menschlichen Hand.

### 10. Differenziertes Blech

Die acht gelieferten Blechbläser-Satzverfahren überprüfen und möglichst vollständig integrieren:

- OC-B01 – Warmer Hornchoral.
- OC-B02 – Lyrischer Hornruf.
- OC-B03 – Punktierte Trompetengeste.
- OC-B04 – Rhythmischer Teilakkord.
- OC-B05 – Tiefer Bläserblock.
- OC-B06 – Bedrohlicher geschichteter Polychord.
- OC-B07 – Hymnische Kulmination.
- OC-B08 – Exakter vierstimmiger Goldsmith-Choral.

Die im Materialpaket vorhandenen vollständigen und ergänzenden Satzformen berücksichtigen.

HORNS:

- Warme harmonische Mittelstimmen.
- Getragene Akkorde.
- Choräle.
- Heroische harmonische Entwicklungen.

TRUMPETS:

- Kurze gezielte Gesten.
- Rhythmische Akzente.
- Fanfarenfragmente.
- Harmonische Spitzen.

LOW BRASS:

- Tiefe Fundamente.
- Dramatische Schwerpunkte.
- Archaische harmonische Blöcke.
- Gezielte Bassverstärkungen.

Nicht sämtliche Gruppen mit identischen vollständigen Akkorden bestücken.

Charakteristische harmonische Töne und notwendige Polychordkomponenten im Gesamtsatz erhalten.

### 11. Atempausen und musikalische Bindungen

Die vorgesehenen Atempausen des Materialpakets musikalisch sinnvoll umsetzen.

Die dokumentierte Vier-Takt-Atemregel darf nicht ungeprüft als universelle globale Zwangsunterbrechung für sämtliche Blechbläserfunktionen eingeführt werden.

Quellbezogene Atemfenster, versetztes Atmen und fortbestehende gemeinsame Stimmen bevorzugen.

Getragene musikalische Gedanken und Choräle dürfen nicht unnötig durch technische Pausenregeln zerstört werden.

Insbesondere Ensemble-Sample-Patches ermöglichen andere musikalische Realisierungen als ein einzelner live spielender Bläser.

Quelltreue, musikalische Plausibilität und praktische Sample-Spielbarkeit sinnvoll unterscheiden.

### 12. Instrumentierung und feste Artikulationen

Die Hauptreferenz bleibt Spitfire Abbey Road One einschließlich sämtlicher Erweiterungen.

BBC Symphony Orchestra Professional steht ergänzend zur Verfügung.

Für die erste Ausbaustufe:

- PIANO: Konzertflügel.
- HORNS: polyphoner Long-Patch.
- TRUMPETS: geeigneter Short-/Marcato-Patch.
- LOW BRASS: polyphoner Long-Patch.

Die Instrumentierung bleibt grundsätzlich frei.

Die tatsächlichen Benutzerregister müssen einstellbar sein.

Keine geschätzten Herstellerregister als verbindliche Patchgrenzen einbauen.

Die noch nicht praktisch bestätigten Register werden transparent dokumentiert und bleiben anpassbar.

Besonders die hohen Trompetentöne des Herrmann-Polychords prüfen.

Die im Materialpaket vorgesehene maximale Trompeten-Notendauer ist ein Vertrag der ersten festen Artikulationskonfiguration, keine allgemeine musikalische Beschränkung zukünftiger Trompetenfunktionen.

Grand Brass als alternative Mischfarbe mit bereits enthaltenen Oktavverdopplungen berücksichtigen.

Keine automatische zusätzliche Verdopplung durch Low Brass oder Celli.

### 13. Individuelle Stilprofile

Die tatsächlich gelieferten Stilregeln aus `04_Stilregeln.md` und `daten/stilregeln.json` als Grundlage verwenden.

Besonders wichtig:

Nicht sämtliche elf Profile verfügen in P1 bereits über eigene Satzmodule für jede neue Instrumentengruppe.

Beispielsweise:

- Barry besitzt Klavier und warme Hornfarben, aber keine eigenen Trompeten- oder Low-Brass-Sätze.
- Morricone besitzt Klaviermaterial, aber noch keinen eigenen Blechsatz.
- Shore besitzt Blechmaterial, aber kein eigenes Piano-Modul.
- Goldsmith besitzt einen konkreten Blechsatz, aber noch kein eigenes Piano-Modul.
- Dark Synth bleibt bewusst zurückhaltend orchestriert.
- 80s Pop/Rock kann vorhandene Akkordimpulse alternativ auf Piano projizieren; eigene neue Blechmodule fehlen noch.

Diese Grenzen sind zunächst ausdrücklich akzeptabel.

Keine künstliche Erzeugung unzureichend begründeter Stilmodule, nur damit sämtliche neuen Ausgänge in jedem Profil aktiv werden.

Die vier neuen Farben müssen grundsätzlich zur Verfügung stehen. Ihre tatsächliche Verwendung richtet sich nach musikalischer Eignung.

Keine pauschalen stilübergreifenden Aktivierungsregeln.

CUSTOM übernimmt die musikalische Quellenidentität und geeignete Farbregeln des jeweiligen Herkunftsprofils.

### 14. Musical Morphing

Die neuen instrumentalen Funktionen müssen organisch in das vorhandene Musical Morphing integriert werden.

Insbesondere:

- Gemeinsamtonführung.
- Weiterklingen gültiger harmonischer Stimmen.
- Übergabe musikalischer Aufgaben.
- Erhalt rhythmischer Quellenphasen.
- Rückkehr zu bisherigen Instrumentalrollen.
- Einsetzen und Zurücktreten einzelner Farben.
- Freie Richtungswechsel.
- Schnelle XY-Sprünge.
- Autonome Entwicklung bei unverändertem Feldpunkt.

Keine zweite harmonische Materialauswahl.

Keine obligatorischen mehrtaktigen Übergangsketten.

Keine zusätzliche Benutzerlatenz.

Keine neue globale Materialhaltesperre.

Musical Morphing bleibt vollständig bei UNRUHE 0 nutzbar.

Die Erkenntnisse der letzten musikalischen Qualitätsrevision verbindlich berücksichtigen.

### 15. GUI und Bedienung

Die bisherige Hauptoberfläche und Bedienphilosophie weitgehend erhalten.

Vorsehen:

- Kompakte Aktivierung der gesamten Orchestral-Colours-Palette.
- Individuelle Aktivierung und Deaktivierung der vier Farben.
- Entsprechende MIDI-Kanalzuweisungen.
- Notwendige individuelle Register.
- Sinnvolle Velocity-/Expression-Einstellungen.
- Geeignete Aktivitätsanzeigen.
- Mute/Solo entsprechend der vorhandenen Bedienlogik.

Die konkrete Integration anhand der bestehenden GUI sinnvoll gestalten.

Keine umfangreichen zusätzlichen kreativen Regler und keine grundlegende GUI-Neugestaltung.

Der Anwender soll sein Orchester einmal einrichten und anschließend weiterhin hauptsächlich mit XY und UNRUHE malen.

Keine zusätzliche regelmäßige Bedienpflicht.

### 16. Bestehende Funktionen erhalten

Die neue Architektur vollständig in die vorhandenen Verträge integrieren:

- AUTO und manuelle Spielweisen.
- Follow.
- HARMONIE HALTEN.
- DICHTE.
- Mute/Solo.
- MERKEN.
- ALTERNATIVE und ZURÜCK.
- CUSTOM und M6.2.
- Gespeicherte Spielarten.
- Projektzustände.
- MIDI-Export.
- Transport.
- STOP/PLAY.
- Seek und Loop.
- STROMSCHLAG LIVE.

Musikalische Satzidentität und technische Patch-/Kanalzuordnung getrennt halten.

Gespeicherte Spielarten dürfen bei deaktivierten Zusatzfarben nicht ihre bisherige musikalische Substanz verlieren.

Keine versteckte Erzeugung neuer Farben für ausdrücklich stummgeschaltete Rollen.

### 17. Performance

Die bisherige Performance-Architektur verbindlich erhalten.

Besonders wichtig:

- Windows x64.
- Studio One Pro 8.
- 44,1 und 48 kHz.
- 64 und 128 Samples.
- Schnelle XY-Bewegungen.
- Häufige Stilwechsel.
- Mehrere aktive musikalische Rollen.

Keine parallele zweite Kompositionsengine.

Keine neuen unbeschränkten Suchverfahren.

Keine zusätzliche allgemeine Latenz.

Keine Dateioperationen, blockierenden Operationen oder Heap-Allokationen im Audiothread.

Aufwendige Material-, Stimmen- und Instrumentenzuordnungen möglichst vorberechnen.

Bei deaktivierter Orchesterpalette soll die zusätzliche Echtzeitbelastung möglichst vollständig entfallen.

Die Performance mit folgenden Konfigurationen getrennt untersuchen:

A – Orchestral Colours vollständig deaktiviert.

B – Nur Piano.

C – Nur Blech.

D – Sämtliche vier neuen Farben.

Vergleich mit der gesicherten Runtime `600748d`.

Durchschnittswerte, relevante Perzentile, Lastspitzen und Budgetüberschreitungen dokumentieren.

Windows-Messungen besonders berücksichtigen.

STROMSCORE-interne Rechenlast vom Ressourcenverbrauch zusätzlicher externer Sample-Instrumente unterscheiden.

Keine vorsorgliche Entwicklung einer Light-Version innerhalb dieses Auftrags.

### 18. Musikalische Qualitätsprüfung

Nicht allein die Anzahl importierter Module oder ausgegebener MIDI-Noten bewerten.

Untersuche tatsächliche Engine-Ausgaben aller elf Profile.

Insbesondere vergleichen:

- Ruhige statische Feldpositionen.
- Kleine Bewegungen im unteren Feld.
- Langsame musikalische Steigerungen.
- Große Feldfahrten.
- Schnelle Sprünge.
- Richtungswechsel.
- UNRUHE 0 und höhere Werte.
- Aktivierte und deaktivierte Orchestral Colours.
- Einzelne Farben gegenüber vollständiger Palette.
- Mit und ohne Hauptmelodie/Gegenstimme.
- Automatische und manuelle Spielweisen.

Besonders nachweisen, dass die neuen Farben nicht automatisch die musikalische Ereignisdichte erhöhen.

Untersuche auch:

- Verteilung der instrumentalen Aufgaben.
- Dauer und Häufigkeit tatsächlich aktiver Zusatzfarben.
- Weiterhin vorhandene reine Streicherpassagen.
- Unnötige Akkordverdopplungen.
- Basskonkurrenz.
- Unkoordinierte melodische Ereignisse.
- Musikalische Lücken beim Wechsel der Instrumentalträger.

Keine pauschalen numerischen Aktivitätsquoten als Ersatz für musikalische Entscheidungen einführen.

Falls keine tatsächliche akustische Orchester-Hörprüfung möglich ist, dies ausdrücklich dokumentieren.

### 19. Bewusst zurückgestellte Funktionen

Nicht Bestandteil von P1:

- Automatische Keyswitch-Steuerung.
- CC-basierte Artikulationsumschaltung.
- Automatische Legato-/Long-/Short-Umschaltung.
- Tremolo-Ausgang.
- Glissando-Ausgang.
- Chor-Ausgang.
- Weitere neue Stilprofile.
- Neue unabhängige Kompositionsengine.
- Vollständige automatische Orchestrierung sämtlicher Katalogharmonien.
- Umfangreiche neue musikwissenschaftliche Forschung.

Die dokumentierten musikalischen Problemfälle XM-R18, JW-R10 und weitere nicht eindeutig realisierbare Quellen vollständig archiviert erhalten.

Keine stillschweigenden Vereinfachungen.

Die spätere Artikulationssteuerung wird nach erfolgreicher P1-Hörabnahme und praktischer Patchprüfung separat bearbeitet.

### 20. Entwicklungsablauf

Intern sinnvoll stufenweise vorgehen:

1. Referenzstand und unabhängige Produktlinien sichern.
2. Material- und Quellenprüfung.
3. Erweiterte Ausgangs- und Rollenarchitektur.
4. Nachweis der unveränderten Ausgabe bei deaktivierten Farben.
5. Piano-Verbraucher.
6. Differenzierte Blechbläser-Verbraucher.
7. Koordinierte musikalische Aufgabenverteilung.
8. GUI- und Konfigurationsintegration.
9. Musical-Morphing- und Transportprüfung.
10. Musikalische Qualitäts- und Performanceprüfung.
11. Gemeinsamer Windows-Hörbuild.

Zwischenstände sinnvoll separat committen.

Keine separaten Anwender-Testbuilds nach jedem kleinen Entwicklungsschritt.

Keine vorherige manuelle Hörabnahme der Forschungs-MIDI-Dateien.

### 21. Abschluss und Lieferung

Einen gemeinsamen geprüften Windows-x64-VST3-DEV-Build bereitstellen:

**STROMSCORE 5.0 DEV – Orchestral Colours P1**

Dauerhaft im Repository sichern und direkt herunterladbaren Installationslink bereitstellen.

Dokumentieren:

- Tatsächlich integrierte Module und Satzformen.
- Begründet zurückgestellte Materialien.
- Tatsächlich verwendete Farben je Stilprofil.
- Musikalische Aufgabenübernahmen.
- Neue Bedienmöglichkeiten.
- Unveränderte Kontrollausgaben bei deaktivierter Palette.
- Performance-Vergleiche.
- Transport-, Ownership- und CUSTOM-Prüfungen.
- Verbleibende Patch- und Registerfragen.
- Bekannte musikalische und technische Grenzen.
- Tatsächliche Engine-MIDI-Beispiele.
- Installations- und kurze Höranleitung.

Die bisherige Vierer-Version muss weiterhin unabhängig verfügbar bleiben.

Die separate Installierbarkeit beziehungsweise mögliche gegenseitige Ersetzung der VST3-Builds ausdrücklich dokumentieren. Keine unnötige Änderung der bestehenden Plugin-Identität ohne begründete Architekturentscheidung.

Kein offizielles Release und keine vorzeitige Weiterentwicklung der Artikulationssteuerung.

Nach Bereitstellung Entwicklungsstopp zur praktischen musikalischen Hörabnahme.

Der wichtigste Qualitätsmaßstab:

Mehr orchestrale Farben dürfen nicht automatisch mehr musikalisches Geschehen bedeuten.

STROMSCORE soll weiterhin intuitiv, ausgewogen, organisch und musikalisch geschlossen spielbar bleiben.

**STROMSCORE 5.0 – Orchestral Colours.**