# Empfohlener Ausbau und konkrete Abnahmekriterien

Dieser Plan ist eine Entscheidungsvorlage. **Kein Schritt ist durch diesen Analyseauftrag zur Implementierung freigegeben.** Piano und differenziertes Blech besitzen Vorrang. Kein zusätzlicher Bibliothekskauf ist Voraussetzung.

## Versionszuordnung

Dieser empfohlene Ausbau ist der neuen Hauptversion **STROMSCORE 5.0 – Orchestral Colours** zugeordnet. Die vorhandene 4.x-Architektur bleibt unabhängig für **STROMSCORE 4.1 – The Musical Painter**, **GARWINDEL/CALVARIA** und eine gegebenenfalls performanceoptimierte LIVE-Ausgabe erhalten. Keine Umsetzung dieser Vorhaben wird durch den Dokumentationsnachtrag begonnen. Siehe [verbindliche Produktlinien](../../PRODUKTLINIEN.md).

## P0 – Bestehende Referenz und reale Patchverträge

Die Runtime 600748d und das geprüfte ZIP aus 4478f35 unverändert sichern. Der Anwender hat die gemeinsame Qualitätsrevision als deutlich verbessert beschrieben; diese Aussage hier als praktische Grundlage erhalten, nicht in eine Vollabnahme umdeuten. Die musikalisch akzeptierten acht älteren Profile, CUSTOM/M6.2, RISS und 64-Sample-Nachweise sind die Kontrollgruppen.

Aus der [Patch-Prüfliste](PATCH_PRUEFUNG.csv) zunächst Piano, Foundations Horns Long, Trumpets Short Marcato/Tenuto und Low Brass Long wählen. ARO-Auswahl ist Empfehlung, keine Pflichtinstrumentierung. Dasselbe musikalische Setup mit anderem Piano/BBC-Blech muss möglich bleiben. Thematic- und Grand-Brass-Varianten als Alternativen vergleichen, nicht gleichzeitig alle einschalten.

**Prüfergebnis:** eindeutige absolute MIDI-Tastenbereiche, Benutzer-/Library-Transpose, Polyphonie, tatsächlich verwendete Technik, aufgenommene Oktaven und Controllerwirkung. Für feste Artikulationen sind noch keine Keyswitchdaten nötig. Unverifizierte Werte bleiben leer; ein Factory-Profil darf nicht scheinbar vollständig mit Schätzwerten gefüllt werden.

## P1 – Ein zusammenhängendes erstes Hörpaket: Piano und differenziertes Blech

Intern sinnvoll zusammenhängend bearbeiten, extern einen gemeinsamen musikalisch substanziellen Hörstand:

1. Die festen Neuner-Verträge in Ausgangsbeschreibung, Ownership, Dichte, Interpretation/CUSTOM, Export, Aktivitäten und LIVE auf ein klar benanntes kleines erweitertes Layout anpassen. IDs bestehender Aufgaben und Standardkanäle 1–10 erhalten. Neue Farben standardmäßig deaktiviert. Kein generischer Plugin-Host und keine beliebig skalierbare Orchesterplattform.
2. Einen gemeinsamen Piano-Verbraucher an die vorhandenen Harmonie-/Figuren-/Phrasenpläne anbinden. AM-R08/09/10/11/22 vollständig als Referenzmodule; XM-R14 plus passende vorhandene warme Akkordfelder. Beide Hände aus einem Modul. Neue musikalische Hände sind nicht dieselbe AR-Figur mit zweitem Kanal.
3. Horn-, Trumpet- und Low-Brass-Verbraucher mit festen, bestätigten Artikulationen anbinden. Aus vorhandenen Voicings kontrollierte Teilaufgaben und einzelne Rufe gewinnen. AM-R34 als vollständig tonale Rufquelle prüfen; nicht in den bestehenden ST-Festtrigger quetschen. HS-R11/R26, JG-H-065 und ausgewählte Williams-/Barry-/Herrmann-Felder als Kontrastfälle. Forschungsvorlage und aktueller Importstatus unterscheiden.
4. Einen begrenzten gemeinsamen Arrangemententscheid pro bestehendem musikalischen Gedanken verwenden: Ergänzen, zeitweilig übernehmen oder schweigen. Kein zweiter Materialwurf je neuer Farbe, keine Pflichtbegleitung, keine neuen festen Y-Schwellen. Wenn Piano die Bewegung trägt, kann AR bzw. KF für diesen Gedanken zurücktreten; nicht dauerhaft pauschal sperren. Manuelle Spielweisen/Solo behalten Vorrang.
5. Kompakte einmalige Orchesterkonfiguration mit Kanal/Träger, Aktivierung und Register. Bestehende Hauptoberfläche und XY/UNRUHE-Arbeitsweise erhalten. Keine neuen kreativen Hauptregler.

### Musikalische Kriterien

- Alle elf Stile und CUSTOM: Palette AUS ergibt identische MIDI-/CC-Ereignisse gegenüber 600748d; keine anderen Profile still verändern.
- Piano EIN funktioniert in Americana/X-MAS schon in ruhigen Bereichen, ohne neue allgemeine Mindesteinsatzschwelle. Y nahe null heißt nicht vier zusätzliche Instrumentengruppen; eine einzelne sinnvolle Geste genügt.
- AM-R09/R10: tatsächlicher gemeinsamer Klavierausgang mit vollständiger LH/RH-Identität, korrekt unabhängigen Notenenden und erlaubter Gesamtpolyphonie. Keine verlorene Hand bei gleichzeitigem Akkordwechsel; keine doppelten unkoordinierten Basswürfe.
- AM-R22: 2400-Tick-Periode bleibt über Takte/Wechsel erhalten; keine Phasenrücksetzung zur vermeintlichen Vereinfachung.
- Blechgruppen besitzen hörbar unterschiedliche Aufgaben. Nicht permanent derselbe vollständige Akkord in drei Oktavlagen. Farben/erforderliche Polychordkomponenten im Gesamtsatz erhalten; aufgenommene Verdopplungen berücksichtigen.
- Ohne HM/GS muss die Palette musikalisch tragen; mit HM/GS keine konkurrierende neue Dauermelodie.
- Langsame, schnelle, horizontale/vertikale/diagonale XY-Bewegungen, Umkehr, Sprünge, UNRUHE 0/50/100 und statisches XYZ über mindestens 128 Takte in mehreren Seeds. Aktive Anwendersteuerung gegen autonome Entwicklung getrennt vergleichen.
- Normale Übergänge bleiben normal, wo kein Nutzen einer zusätzlichen Verteilung belegt ist. Keine neue generelle Tonbindungs-/Materialhaltesperre.
- Gegen vorhandene neutrale Besetzung sowie Palette mit maximal vier neuen Trägern A/B hören; nicht nur Anschläge zählen. Subjektive Klangbalance erst mit tatsächlicher Instrumentierung beurteilen.

### Technische Kriterien

Zwölf Tonarten, manuelle Register/Oktaven, eingeschränkte Polyphonie, Duplikatkanäle, Mute/Solo, alle Follow-Zustände, HARMONIE HALTEN, MERKEN, ALTERNATIVE/ZURÜCK, CUSTOM/JAM/M6.2, Projektladung und Instanzunabhängigkeit. Stop/Continue, Projektanfang, Seek, Loop, Vorhören und anschließender Hoststart mit korrektem logischem/physischem Besitz. Samplegenaue Live-/Export-MIDI/CC-Vergleiche, Notenbilanz und musikalische Wiederaufnahmezeiten. Keine verlorene Stimme hinter ausgeglichener MIDI-Bilanz verstecken.

64 Samples bei 44,1/48 kHz: typische Werte, p99/p99.9/Maximum und Budgetüberschreitungen gegen die gesicherte Referenz; Start/Profilwechsel/rasche Fahrten und mehrere Instanzen gesondert. STROMSCORE-CPU vom Sampleinstrument trennen. Keine Speicherallokation, Dateioperation, Sperre oder neue vollständige Materialanalyse pro Audioblock. Ereignis-/Claimgrenzen und sichere Auslassung optionaler Farbe bei Ressourcenmangel prüfen. Umfassende gemeinsame Windows-/Sanitizer-/pluginval-Prüfung an diesem substanziellen Meilenstein nach gesonderter Freigabe, nicht nach jedem Datenedit.

## P2 – Begrenzte automatische Artikulationsumschaltung

Erst nach positiver P1-Hörabnahme und verifizierten Patchverträgen. Zunächst bestätigte Long/Kurz/Marcato-Übergänge der drei Gruppen. Keine Vermutung, dass UACC auf jedem Spitfire-Patch automatisch funktioniert.

- Eigene technische Ereignisidentität und deterministische Reihenfolge vor Musiknoten; korrekte Keyswitch-Note-offs.
- Mapping pro Patch mit tatsächlichen absoluten Noten/CCs, Normal-/Latch-Semantik und bestätigtem Vorlauf. Keine musikalische Transposition/Filterung/Preview-/Motivaufnahme technischer Tasten.
- Long hält, Short wird benötigt; gleiche Tonhöhe; gleiche Sampleposition; temporärer Schalter; zwei Aufgaben ein Ziel; Kanalwechsel; Mute/Solo; cold Seek/Loop/Projektladung/Stop/Restart. Erst feste Träger als sichere Alternative nutzen, wenn ein Patch keine gleichzeitigen Techniken kann.
- Artikulations-CC bleibt getrennt vom vorhandenen globalen Dynamik-/Expression-Reset und dessen Bereichen. CC-Konflikte und doppelte DAW-/Plugin-Umschaltung ablehnen.
- Direkte Patchumschaltung und Studio-One-Pro-8-Sound-Variations-Kette separat im tatsächlichen Host prüfen; keine unbestätigte Auto-Erkennung.
- Keine zusätzliche allgemeine Latenz. Libraryabhängige Grenzen beim ersten spontanen Einsatz offen benennen. Dynamik, Velocity und Artikulationsabsicht nicht miteinander verwechseln.

Echte polyphone Mischartikulationen erst, wenn die Library das konkret unterstützt; andernfalls getrennte Patchinstanzen oder abwechselnde Nutzung. Klavier bleibt ohne MIDI-CC-Artikulationssteuerung voll nutzbar.

## P3 – Tremolo und Glissando, erst bei musikalischem Bedarf

**Tremolo:** aufgenommene High-Strings-Technik als harmonische Farbe/Übernahme, nicht automatisch schnelle MIDI-Repetition. Vorhandene Gemeinsamtonführung, Phrasen und Dichte verwenden. Bei benötigter Gleichzeitigkeit separater Träger; sonst bestätigte Technikumschaltung.

**Glissando:** wenige vorbereitete Gesten mit Start/Ziel, Dauer, Register, harmonischem Tonvorrat und nachvollziehbarem Harfen-Pedalmodell. Generierte Noten gegenüber BBC Gliss FX abgleichen. Ein beliebiger oktatonischer Vorrat ist kein automatisch spielbares Siebensaitenklassen-Glissando. Ungesicherte Samples bleiben aus; keine Harmonie reparieren, um ein Effektpatch verwenden zu können.

Ziel ist gelegentlicher dramaturgischer Mehrwert, keine vorgeschriebene Geste alle N Takte. Kanäle 15/16 sind mögliche Ziele, keine Verpflichtung.

## P4 – Nur nachgewiesene verbleibende Satzlücken

Gezielte zusätzliche Piano-/Blechmodule und artikulationsbezogene Übergänge nach [Claude-Auftrag](CLAUDE_FOLGEAUFTRAEGE.md) ergänzen. Chor, Celesta, Solo-Holz, Pizzicato und Con Sordino zunächst mit vorhandenen Trägern und festen Patches erschließen. Keine Zusatzrolle für jede Instrumentenbezeichnung. Längere Melodieentwicklung, Harfen-Sondermechanik und neue Ports sind jeweils eigene Entscheidungen, keine versteckten Voraussetzungen dieses Pakets.

## Vor Implementierung gemeinsam zu entscheiden

1. D als begrenzte Zielrichtung mit B/festen Patches als P1 bestätigen.
2. Umfang des ersten Hörpakets: Piano plus drei Blechträger, anfänglich passende kleine Quellenauswahl statt Vollorchestrierung aller 602 Harmonien.
3. Reale Patchprofile/Prüfliste und Verhalten von Farbe-Solo gegenüber bestehenden Ebenen einmalig eindeutig festlegen.
4. Zusätzliche kompositorische Arbeit nur für nachgewiesene Satzlücken beauftragen; keine erneute allgemeine Recherche.

Dies sind die Punkte zur gemeinsamen Auswertung, keine nachträgliche Bitte um Freigabe bereits ausgeführter Produktänderungen. Solche Änderungen wurden nicht vorgenommen.
