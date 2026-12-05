# Musikalische Öffnung – Umsetzung und Hörabnahme

Stand: 5. Dezember 2026. Grundlage: DEV-Build `9c4022c`, Untersuchung `68f8ff9`. Das offizielle Release 4.0 bleibt unverändert. Ziel ist ein zusätzlicher Windows-x64-VST3-DEV-Hörtest, kein Release.

## Umsetzung

### Harmonische Ruhezonensperre entfernt

`Generator::updateStill`, der `still`-Zustand und `TexturePolicy::stillEnter/stillExit` sind entfernt. Geringe Intensität friert weder Akkordzeitleiste noch Phrasen-/Materialübernahme ein. Die unmittelbar davon abhängigen Abbrüche in Bass-, Layer-, Sequencer- und Reservierungsplanung entfallen ebenfalls; deren eigentliche Verfahren bleiben erhalten. Die nur für diesen Zustand vorhandene `quietBoundBass`-Ausnahme entfällt.

Es gibt keine Ersatzruhezone und keine neue Hysterese. Bestehende Aktivitätsschwellen einzelner Rollen und musikalische Pausen bleiben bestehen. Die explizite Benutzerfunktion HARMONIE HALTEN hält weiterhin ihre gewählte harmonische Folge. Sie wird nicht durch eine automatische Y-Sperre ersetzt.

Die integrierte Hilfe beschreibt das neue Verhalten; keine GUI-Erweiterung und keine neuen Parameter.

### Flexible Vorlagen statt globaler Profilsperren

Alle **403 vorhandenen harmonischen Vorlagen** und die vier Profilansicht-Overrides sind jetzt flexibel gefärbt. Es wurden weder Vorlagen ergänzt/entfernt noch IDs, Akkorddefinitionen, Grundtöne, Basstonvorgaben, Dauern, XYZ-Anker oder Auswahlgewichte verändert. Auch die authorierenden Import-/Prüfskripte erzeugen künftig flexible Vorlagen.

Die vorhandenen Funktionen für Z-abhängige Farben, chromatische Arp-Abweichungen, Fremdtonakzente und den Riss können damit wieder greifen. Keine neue Eskalationsfunktion wurde entwickelt. Die bestehenden flexiblen Akkorderweiterungen verändern gezielt Maj, Min und MinMaj7; sie ersetzen nicht beliebige Akkordtypen.

Notierte Stimmengeometrie und gebundene Gemeinsamtöne sind **lokale Strukturverträge**, keine Begründung für ein globales Färbungsverbot. Der Datenvalidator verlangt deshalb nicht mehr `protected` für jede Vorlage mit notierten Stimmen, prüft aber weiterhin Tonmengen, Basston, Gemeinsamton-/Übergangsbedingungen und Registergeometrie. Der vorhandene Solver setzt diese notierten Stimmen und ihre Haltebindungen weiter um. Die Einzelbegründung samt tatsächlichen Noten und Bindungen aller **222** solchen Vorlagen steht in [LOCAL_VOICING_CONTRACTS.json](musical-opening/results/LOCAL_VOICING_CONTRACTS.json).

Automatische funktionale Zwischenharmonien werden für konkrete gehaltene Oberstimmen-, Pedal- und Mehrkomponentenverträge weiter ausgeschlossen: `allowsPassingHarmony()` verwendet dafür die bereits vorhandene strukturelle Prüfung `contextualEntrance()`. Ein automatisch eingefügter Dominantakkord darf eine notierte Gemeinsamtonkette oder ein unabhängig autorisiertes Klangobjekt nicht verfälschen. Das betrifft die jeweilige Struktur, nicht alle Stücke eines Künstlers. Die vollständige Zuordnung steht in [LOCAL_HARMONIC_CONTEXTS.csv](musical-opening/results/LOCAL_HARMONIC_CONTEXTS.csv).

Der Typ `protectedColor` bleibt für ausdrücklich gehaltene Harmonie und gezielte synthetische/autorierte Strukturprüfungen verfügbar. Kein produktiver Künstlerpool wird damit pauschal geschützt. Eine bewusst gespeicherte CUSTOM-Harmonie und HARMONIE HALTEN behalten ihre tatsächlich gewählten Akkordfarben. Das ist eine lokale Benutzerbindung, kein Künstlerverbot. Der ausdrücklich bediente CUSTOM-Extra-Unruhebereich darf dagegen die vorhandene chromatische Riss-Zelle ergänzen, ohne deren Töne auf bereits vorhandene Akkordton-Nachbarn zu reduzieren. Dadurch bleibt auch HARMONIE HALTEN innerhalb CUSTOM unverändert wirksam; eine zusätzliche Hold-/Besitzarchitektur ist nicht erforderlich.

### KF-Reservierung auf tatsächliche Nutzung begrenzt

Der Schichtpfad bestimmt weiterhin die automatische Begleitung. Er besitzt aber nicht mehr automatisch jeden direkten KF-Notenanspruch während einer ganzen Harmoniebindung.

Vor direkter KF-Ausgabe prüft `layerReservesShortPad()` die bestehenden aktiven Layer-Noten und die zeitlichen Überlappungen mit den tatsächlichen geplanten KF-Figurengates. Periodenüberläufe und vorhandene ganze Figurenpausen werden berücksichtigt. Eine belegte Figur wird nicht für einen Riss zerschnitten; freie Fenster dürfen den vorhandenen Riss aufnehmen.

Das ist eine Begrenzung der bisherigen Zulassungssperre. Es gibt keinen zweiten Besitzer, keinen Sonderemitter und keinen zusätzlichen Planungszustand. `noteOn`, `removeActive`, physischer Kanal-/Key-Besitz, Notenfreigabe und Instrumentenprüfung bleiben der einzige technische Ausgabepfad.

### Bewusst nicht übernommen

`movementRetention=.5`, lokale XYZ-Poolgeometrie, Profilgewichte, Kontinuitätsbonus und automatische Materialentwicklung bleiben unverändert. Keine pauschale höhere Wechselbereitschaft. Die Korrekturen gleicher Wendungsneustarts, harmonischer Eintrittsentscheidungen, Rollenwiedereinstiege und Aussetzer bleiben erhalten.

Motivverfahren, Melodieplanung und Sequencerzyklen werden nicht erweitert. Dort entfällt ausschließlich der alte globale Ruhemodus als vorgeschalteter Abbruch. Lokale Pedallebensdauer und tatsächliche physische Tonbindungen bleiben bestehen.

## Gezielte Korrekturen aus der Windows-Validierung

Der erste Windows-Lauf von `702a022` baute das Plugin erfolgreich; pluginval Strictness 8 und Paketprüfung bestanden. Er blieb dennoch **rot**: 35/39 gezielte Tests bestanden, drei GUI-/JAM-Prüfungen und LIVE scheiterten am Laden einer gespeicherten Palette, zusätzlich scheiterte ein Dichte-/CC-Vergleich. Dieses Paket ist nicht der zur Hörabnahme empfohlene Stand. Die grüne Darstellung einzelner Workflow-Schritte mit `continue-on-error` ist kein bestandener Prüfbericht.

1. Die vorhandene Paletten-Quellensignatur enthielt auch die veränderliche Färbungsstrategie. Eine reine Öffnung dieses Flags machte dadurch gültige gespeicherte Akkorde und Schichtbindungen unzulässig. Die bestehende Referenzprüfung akzeptiert jetzt denselben vollständigen musikalischen Vertrag unter beiden Färbungsstrategien. Geänderte Akkorde, Dauern, Voicings, Pedale oder Komponenten bleiben abgewiesen; gespeicherte Identitäten werden nicht umgeschrieben. Ein neuer Regressionstest prüft beide erlaubten Strategieansichten und die Ablehnung einer tatsächlich geänderten Tonfolge. Die bestehende Acht-Punkte-Palette lädt wieder unverändert, auch in der realen LIVE-Integration.

2. Ein Einsatz einer anderen Rolle konnte sofortige CC-Abfragen aller Kanäle auslösen. Dadurch änderten sich bei unterschiedlicher Dichte die CC-Zeitpunkte einer ansonsten identisch gespielten Stimme. Die Sofortbenachrichtigung enthält nun die betroffenen physischen Kanäle statt eines globalen Bool. Der vorhandene periodische CC-Takt, Kurven, Bereiche und musikalischen Ausdrucksregeln bleiben gleich. Gemeinsames Routing bleibt kanalweise gemeinsam geregelt. Der identische-performer/identische-CC-Vertrag besteht jetzt bei allen acht Stilen; Ausdrucks-, Block-, Live-/Export- und tatsächliche Zwei-Instanzen-LIVE-Prüfungen bestehen lokal.

Keine neue Ausdrucksautomatik und keine zusätzliche Besitz-/Planungsarchitektur. Der zweite Windows-Workflow ist auf dem korrigierten Stand `89c3a07` vollständig im DEV-Prüfumfang bestanden; dieser Stand wird zur Hörabnahme bereitgestellt.

## Tatsächliche musikalische Vergleiche

4/4, D, 100 BPM, 48 kHz, nächste-Schlag-Wechsel, DICHTE 100 %, alle Rollen Auto/Follow, Melodie/Motive aktiv, ohne Aufbau, Fahrt oder begrenzte Szene. Die Bewegung in den Tests ist eine reproduzierbare Benutzereingabe. Hauptmatrix ohne CC; echte Processor-/Exportprüfungen zusätzlich mit CC.

**2.056 neue tatsächliche Produktionsrenderings:** 1.032 lange Vergleiche zu je 64 Takten sowie 1.024 feinmaschige Kaltstarts unten links zu je 16 Takten, zusammen 82.432 Takte. Referenz sind die archivierten unveränderten 9c4022c-Ereignisse. Keine erzwungenen Katalogindizes. Alle Rohfälle besitzen eine ausgeglichene physische Notenbilanz. [Vergleichsdaten](musical-opening/results/COMPARISONS.csv).

### UNRUHE 80–100

Tatsächlich ausgegebene Noten des vorhandenen Riss, X/Y=.5/.5, jeweils 64 Takte, Median Seeds 0/7/23:

| Stil | Vorher Z=1 | Neu Z=.8 | Neu Z=.9 | Neu Z=1 |
|---|---:|---:|---:|---:|
| Neutral | 582 | 46 | 126 | 582 |
| Barry | 0 | 50 | 128 | 606 |
| Herrmann | 0 | 16 | 72 | 471 |
| Williams | 0 | 58 | 142 | 624 |
| Morricone | 0 | 50 | 128 | 606 |
| Carpenter / Dark Synth | 0 | 52 | 126 | 618 |
| Goldsmith | 0 | 30 | 88 | 612 |
| Pop/Rock | 624 | 44 | 126 | 624 |

Die bisherigen Stilpfade erreichen nun die vorhandene Extremfunktion. Herrmann und Goldsmith lassen dabei wegen tatsächlicher KF-Figuren bewusst weniger freie Riss-Fenster. Diese Zahlen sind Funktionsnachweise, keine Qualitäts- oder Dichtevorgaben. Niemand soll eine bestimmte Anschlagszahl erreichen müssen.

CUSTOM, Quelle X/Y=.7/.7, globale Z=.5, Extra-/Anzeige 100 %: Riss-Median vorher→nachher Neutral 0→624, Barry 0→600, Herrmann 0→552, Williams 0→624, Morricone 0→570, Carpenter 0→624, Goldsmith 0→426, Pop/Rock 138→636. Gespeicherte Quellen werden tatsächlich aufgenommen, nicht durch Katalogindizes simuliert.

### Untere Intensität

Vollständige langsame X-Fahrt bei Y=8 %, Z=0, 64 Takte, Median drei Seeds: tatsächliche Akkordwechsel Barry **0→6**, Williams **0→46**, Goldsmith **0→30**. Die vormals vollständige harmonische Sperre wirkt nicht mehr.

Langsame Diagonale von 0/0 nach 20/20: Williams **30→48**, Goldsmith **21→26** Akkordwechsel. Barry **13→8**; der erste Slot bleibt dort lange präsent. Dieser Restbefund wird nicht durch eine höhere Wechselquote kaschiert. Die Vorlagenpräferenzen bleiben ausdrücklich unverändert, und Ein-Akkord-Felder sind weiterhin zulässige Stilmittel.

Die feine Karte umfasst je Stil X/Y=0/2/5/8/10/12/15/20 %, jeweils Z=0/1, Seed 0, 16 Takte. Beispiel X=20 %, Z=0: Williams erreicht bei Y=0 und Y=8 % jeweils 12 Akkordwechsel statt 0; Goldsmith 5 statt 0. Barry bleibt bei diesen beiden Punkten in einem stationären Anfangsmaterial. Bei Y=12 % erreicht Barry 3 statt 1 Akkordwechsel. Eine Öffnung bestehender Regeln garantiert keine neue Harmonie an jedem einzelnen Zentimeter des Feldes.

### Übergänge und übrige Rollen

Schnelle mittlere/obere Rechteckfahrten, langsame Unterkantenfahrten, kleine Rechtecke, autonome stationäre Läufe und CUSTOM sind in den Rohdaten enthalten. Harmonie- und Bassgate-Zeiten verändern sich bei mehreren Künstlern durch die nun andere gültige Interpretation und Materialerfahrung. Eine höhere Gate-Zeit ist kein Abnahmekriterium.

Die bestehenden Rollen-Wiedereinstiegs- und Bass-/Materialübergangstests prüfen zusätzlich echte Mute-/Solo-/Kanal-/Spielweisenwechsel, fortgesetzte physische Noten, Transport, Seek und unterschiedliche Blockgrößen. Eine bloß ausgeglichene Notenbilanz ist kein alleiniger Nachweis musikalisch richtiger Übergänge.

Der Färbungsmodus gehört zum vorhandenen musikalischen Inhaltshash. Seine Änderung kann bei gleichem Seed anderes Ausgangsmaterial auswählen. A/B-Unterschiede sind deshalb nicht ausschließlich zusätzliche Septimen auf identischen Anfangsakkorden. IDs, Auswahlgewichte und Auswahlformel selbst wurden nicht verändert.

## Technische Prüfung

- Neue `MusicalOpeningTests`: acht Stile, Y=0/2/8/12/20 %, obere UNRUHE, tatsächliche KF-Gategrenzen einschließlich Periodenüberlauf, explizites Hold, zwölf Transpositionen des Layerfalls, Seek/Loop, Blockpartitionen und Allokationswächter.
- Neue `ProcessorMusicalOpening`: **48 bestandene Vergleiche** mit echtem APVTS-/Host-Prozessor und tatsächlichem `renderMidiFile()`, alle acht Stile, Y=0/.12/.8, Z=1, Swing 0/.6, CC aktiv. Live- und Exportereignisse stimmen überein; Note-on/off-Bilanz korrekt.
- Bestehende passende Harmonie-, Farb-, Pedal-/Stimmführungs-, Rollen-, Bass-, Motivkonsistenz- und Materialübergangsprüfungen werden weiterverwendet.
- Datenvalidierung einschließlich unveränderter notierter Stimmen/Bindungen bestanden; Importer und erzeugte Laufzeitkataloge konsistent.
- Tests, die die entfernte Ruhezone oder pauschalen Profilfarbschutz ausdrücklich verlangten, sind auf die neue Funktion angepasst. Die physische Tonbindungsprüfung verwendet eine tatsächlich gemeinsame aufgenommene Harmonie plus explizites PadHeld; zwei nach dem Hashwechsel unabhängige Aufnahmen müssen nicht zufällig dieselbe klingende Taste anbieten.
- Windows-DEV-Workflow um die beiden gezielten Prüfungen erweitert: **39** statt 37 Tests, weiterhin echte LIVE-Integration, Paketprüfung und pluginval Strictness 8. Kein Release-Workflow und kein Tag.

Zusatzbefund: Der alte monolithische `Engine`-Test stoppt an Zeile 601 bei einer CC-Erwartung `40..110`. Derselbe Fehler ist mit unverändertem Source und Test aus `9c4022c` reproduziert. Das ist keine neue Regression dieser Öffnung. Die mathematischen CC-Kurven und Bereichsregeln werden dafür nicht verändert. Davon unabhängig wurde die oben beschriebene kanalübergreifende Sofortabfrage gezielt korrigiert; ihre aktuelle Funktion wird durch die neuen echten Processor-/Exportvergleiche und die vorhandenen Ausdruckstests geprüft. Es wird kein vollständig grüner Gesamttest behauptet.

Die endgültigen lokalen und Windows-Prüfergebnisse werden im Abschlussnachweis unter `musical-opening/results/` gesichert. Umfassende unveränderte Linux-/Sanitizer-Zyklen werden nicht erneut gestartet.

## Geprüfter Windows-DEV-Testbuild

**Build `89c3a07`**, Lauf [47488316427](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47488316427), abschließender Workflowstatus **success**. Der spätere Abschlusscommit ergänzt nur diese Nachweise; Produkt und Katalog bleiben identisch.

- **39/39** gezielte Windows-Tests, keine Fehler und keine übersprungenen Tests. Das tatsächliche JUnit-XML wurde geprüft, nicht allein die Schrittdarstellung.
- **9/9** echte bidirektionale LIVE-Prüfgruppen mit zwei Plugininstanzen.
- **pluginval Strictness 8**: vollständiger SUCCESS-Abschluss, kein Fehlermarker.
- **7/7** Paketprüfer-Tests; VST3-Versionsprüfung und Installationsprüfung bestanden.
- Tatsächlich heruntergeladenes ZIP: veröffentlichte SHA-256 vor erneuter Prüfung abgeglichen; CRC, sichere Bundle-Struktur, Windows AMD64 und Modulversion 4.0 bestätigt.

[Windows-x64-VST3-DEV herunterladen](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47488316427/artifacts/15919697895). GitHub liefert ein Artefakt-ZIP mit dem eigentlichen Installations-ZIP und seiner `.sha256`-Datei. Das innere ZIP heißt `Stromscore-v4.0-DEV-89c3a07-Windows-VST3.zip`.

SHA-256 des Installations-ZIP: `6c8ce67a937d63a4cb7edf48d325171905de2f582a8c568489a2501130a5be9a`.

[Maschinenlesbarer Abschlussnachweis](musical-opening/results/WINDOWS_VERIFICATION.json), [native Windows-Testdaten](musical-opening/results/windows-results.xml.gz), [LIVE-Protokoll](musical-opening/results/windows-live-results.json), [pluginval-Protokolle](musical-opening/results/windows-pluginval.json.gz), [vollständiges Workflowprotokoll](musical-opening/results/windows-workflow.log.gz). Quell- und Katalogbaum stimmen mit dem ausgecheckten Buildcommit überein. Das frühere fehlerhafte Paket `702a022` wird ausdrücklich nicht empfohlen.

Die vorher dokumentierte alte monolithische Engine-Testabweichung bleibt offen; sie ist nicht Teil dieser 39 gezielten Windows-Tests. Kein vollständiger Linux-/Sanitizer-Zyklus und keine vollständige globale Abnahme werden behauptet. Keine Änderung des offiziellen Releases 4.0, kein Tag und keine Homepage-Änderung. Die praktische musikalische Bewertung erfolgt durch den Anwender.

## Hörtest in Studio One

1. Studio One schließen. Das bisherige VST3-Bundle außerhalb der Plugin-Suchpfade als Rückfallkopie sichern; dann den DEV-Ordner vollständig an dessen Stelle kopieren. Keine zwei Pakete derselben Plugin-ID parallel scannen lassen. Danach Pluginliste aktualisieren.
2. 4/4, 100 BPM, D, DICHTE 100 %, Auto/Follow, Aufbau/Fahrt/HARMONIE HALTEN AUS. Zunächst ohne CC und mit den gewohnten MIDI-Kanal-/Registereinstellungen vergleichen, danach mit CC.
3. Bei Williams, Barry und Goldsmith Y=0–20 % langsam erkunden; auch X bei festem Y=8 % durchfahren. Mindestens 32–64 Takte hören, nicht nur den ersten Akkord.
4. Alle Stile bei mittlerem XY zuerst Z=75 %, dann 80/90/100 %. Herrmann/Goldsmith zusätzlich mit aktiven Schichtfiguren. Die Extreme sollen hörbar werden, ohne deren vorhandene Figuren abzuschneiden.
5. CUSTOM und JAM mit derselben Palette wie zuvor spielen; Extra-Unruhe prüfen. Schnelle Wechsel, ALTERNATIVE/ZURÜCK sowie Mute/Solo und manuelle Spielweisen ausprobieren. Anschließend HARMONIE HALTEN bewusst aktivieren und lösen.
6. [Sieben MIDI-A/B-Paare](musical-opening/results/MIDI_LISTENING.zip), [Anleitung](musical-opening/results/MIDI_LISTENING.txt). Tatsächliche Ereignisse, keine nachträglich komponierten Beispiele; sämtliche 14 Dateien wurden rückgelesen und gegen ihre Rohdaten geprüft.

## Grenzen und Entwicklungsstopp

Keine neue Harmonik, keine neuen Motive, keine neue Künstlerlogik. Morricone bleibt mit seinem lyrischen Vokabular ein begrenzter Prototyp; die zusätzliche Extremartikulation ist jetzt erreichbar, ersetzt aber keinen künftig begründet gewünschten Katalogausbau. Die musikalische Verträglichkeit der bestehenden Neutral-Extremzelle mit jedem Stil ist praktisch zu beurteilen.

Bewegungen innerhalb einer Region mit demselben passenden Ein-Akkord-Material dürfen weiter ruhig bleiben. Die vorhandene Beibehaltungsschwelle wird nicht auf Verdacht erhöht. Instrumentenregister, Mute/Solo, manuelle Entscheidungen und tatsächliche Rollenfenster können Ereignisse weiterhin begründet verhindern.

Nach Bereitstellung des geprüften Windows-DEV-Builds: Entwicklungsstopp zur musikalischen Anwenderabnahme. Das offizielle Release 4.0 und die Homepage bleiben unverändert.
