# Musical Morphing M5 und Bassübergabe

## Referenz und Auftrag

M4/03d62ff ist vom Anwender in Studio One positiv gehört und freigegeben, einschließlich überzeugender Morricone- und Dark-Synth-Übergänge mit orchestralen und elektronischen Instrumenten. [Vollständig archivierter M4-Stand](ACCEPTED_REFERENCE_03d62ff.md), Sicherungscommit65e4ff7. Später Einsatz kurzer Morricone-Bässe bei subjektiv60–70% Y bleibt zunächst Beobachtung; keine pauschale Schwellenänderung. Frühere Referenzen67fa5c1,3c1ced0,1930d5d erhalten, V9/Cachefix erhalten, V11 ausgeschlossen. Offizielles Release4.0 unverändert.

## Separat abgeschlossene Bass-/Flächenreparatur

Commit **ee86283**: [Reproduktion, Vorher/Nachher-Ereignisse und Prüfung](morph-m5/carrier-fix/REPORT.md). Bei normaler langsamer Morricone-Y-Fahrt mit X50%, D/100BPM/4/4, Seed23, AUTO/Follow, Z0 endet KB bei q9,5. Vorher fehlt nach dem Wechselterminq10 der gewählte Held-Verbraucher; erst q14 spielt wieder KB, LB erst q18. Nachher: LB46 auf Kanal3 bei **q10**, ohne künstliche Verlängerung des alten KB-Gates. Die notierte Pause q9,5–10 bleibt.

Die vorhandenen Transferbits und tatsächlichen Claims koordinieren die Übergabe. Gehaltene Stock-Verbraucher erhalten ihren fehlenden Eintritt am bestehenden Wechseltermin, auch ohne neue Harmonie. Alte Gegenspuren werden erst nach tatsächlicher zugelassener Übernahme beendet; bestehende Layer-/Pedalbesitzer bleiben geschützt. Keine neue Uhr/Besitztabelle, keine pauschale Verlängerung. Der isolierte Test besteht in12 Tonarten sowie acht Profilen, Auto/manuell, beiden Follow-Zuständen, Swing0/0,6, Puffer128/1024, zwei Richtungen für Fläche/Bass, physischer Bilanz und Allokationswache.

## Gemeinsame M5-Fähigkeit und unterschiedliche Stile

Der vorhandene datenbasierte Performer wird um31 deklarierte Beziehungen erweitert: sechs Neutral, sechs Williams, sechs Goldsmith, sieben Herrmann und sechs80s Pop/Rock. Insgesamt20 Familien/61 Anwendungen einschließlich aller30 M1–M4-Anwendungen. **Keine neuen Harmonie-, Rhythmus-, Bass- oder Motivvorlagen**, keine geänderten Katalog-/Profilgewichte. Keine GUI-/Kanal-/Parameteränderung. Nur4/4-Beziehungen; andere Taktarten behalten ihre regulären Pfade.

Neutral/Williams verwenden eine offene orchestrale Ausgestaltung: gehaltene Grundlage, Halbenbewegung, dann native AUTO-Ausgestaltung. Die vorhandene Williams-Arpeggiophrasierung, Motive, Pedale und Rollenkoordination bleiben eigenständige Verbraucher. Pop/Rock verwendet metrischen Bassaufbau in die native Groove-/Hook-Ausgestaltung; keine Score-Pflichtpausen und keine verkürzten gespeicherten Bassphrasen. Die ursprünglichen Profile und ihre Tonsprachen bleiben verschieden; es werden keine Barry-Rhythmusquellen in diese Familien kopiert.

Goldsmith/Herrmann verwenden die neue kleine `layer_texture`-Beschreibung: konkrete bestehende Rollenquellen beziehungsweise vollständige koordinierte Gruppen. Die Aufnahme ist an tatsächliche Register, Routing, Polyphonie, Notendauern, Harmonie, Quellenfunktionen und vollständige Zyklen gebunden. Ein ungeeignetes Bundle delegiert an die native Auswahl; es reserviert nicht pauschal stumme Rollen. Manuelle Spielweisen, Mute/Solo, Follow, DICHTE, eigene Harmonien und HARMONIE HALTEN behalten Vorrang.

Goldsmith: konstruierte Kombination der vollständigen JG-R032-Offbeat-Akkordzelle/JG-R002-Achtelbässe und derselben vollständigen Akkordzelle gegen JG-B011-Siebachtel-Bass. Die anfangs erwogenen JG-R001/R008/R020-Kurzbesetzungen erwiesen sich im tatsächlichen Standard-Kurzrollenpfad wegen ihrer langen Gates als ungeeignet und wurden **nicht gekürzt oder künstlich zugelassen**, sondern durch passende vorhandene Quellen ersetzt. Das ist keine neue kanonische Transkription. Die vorhandene Bass-Lang-/Kurz-Alternative muss eine tatsächlich zugelassene deklarierte KB-Figur auch bei Z0 bevorzugen können; ein explizites unabhängiges Pedal behält Vorrang. Der alte LB wird erst nach realer KB-Übernahme beendet; die vorhandene `LayerUse` merkt lediglich die Aufnahme ihres Verbrauchers, keine zweite Notenverwaltung. So entstehen weder eine zusätzliche dauerhafte Basslinie noch künstlich gefüllte notierte Pausen.

Herrmann: HE-R54/R16/R02 für lyrische Blöcke und HE-R02/R15/R29 für obsessive Zellen; vollständige Zwei-/Dreitaktzyklen, unabhängige obere/untere Objekte, hohe Pedale und native Verschmelzungsstufen. Keine Vereinigung der Komponenten zu einer einfachen Akkordmaske. Die exakten Aug/Major7Sharp5-Quellen H13/H16 erhalten ihre definierte Farbänderung. Physisch gehaltene Layer-/Pedaltöne und quellengebundene Sequenz-/Ereignistöne werden vom generischen unteren Akkordtonadapter ausgenommen; ihre bestehenden vollständigen Verbraucher bleiben für Zulassung/Freigabe zuständig. Kein pauschales Zulassen von Fremdtönen. Bei Z100 entfällt die zusätzliche lokale Schichtpräferenz; native Extreme bleiben wirksam.

## Rhythmusphase, Eintritt und Wiedereinstieg

Gleiche geeignete Quellen behalten ihren Ursprung. Neue vollständige deklarierte Figuren erhalten eine geeignete eigene Eintrittsphase am bereits bestehenden Wechseltermin, ohne neue Wartephrase. Die periodische Identität und alle notierten Pausen bleiben erhalten. Bei einer tatsächlich neu übernommenen Schicht wird nur ein **bereits notiertes aktuell klingendes Gate** an seiner vorhandenen Restdauer übernommen; eine Restposition erzeugt keinen Ersatzanschlag. Keine pauschale Gate-Verlängerung, kein taktweises Zurücksetzen unabhängiger Zyklen. Die bestehenden Layer-Emitter und physischen Besitzer werden genutzt.

Ein gezielter neuer Warm-Seek-Test hat einen wirklichen Zukunftsursprung gezeigt: Nach einem Figureneintritt bei q9 konnte dieselbe Phase nach Rücksprung zu q4 weiter bis q9 warten. Jetzt werden beim echten Sprung ausschließlich zukünftige Layer-Ursprünge verworfen und aus dem Zielkontext neu vorbereitet, wie bereits bei den Sequenzverbrauchern. Gültige vergangene Ursprünge und einfaches Stop/Fortsetzen bleiben erhalten. Test: KF91321/KB91023 von Ursprung8640Ticks nach Ziel3840Ticks; KB tritt am Ziel ein, die notierte erste KF-Offbeatpause bleibt erhalten. Kalter Seek ohne aufgeführte musikalische Vorgeschichte bleibt begrenzt.

Neue Komponentenbeziehungen dürfen einen gleich nahen eigenständigen nativen Objektanker nicht als fremde Komponente aliasieren; ebenso gewinnt ein ausdrücklich deklarierter Komponenten-Endpunkt gegen das bloße Durchkreuzen einer anderen Komponentenbeziehung. Das ist eine deterministische räumliche Gleichstandsauflösung für die neue Schichtfamilie, kein Beibehaltungstimer. Ein globaler Gleichstandsversuch wurde verworfen, weil er einen abgenommenen Dark-Synth-Weg veränderte. Die bisherige einlagige M1–M4-Geometrie bleibt unverändert und wird ausdrücklich gegen die isolierte Bassreparatur verglichen.

## Deklarierte Feldwege

Koordinaten in Prozent, beide Richtungen. Die Zuordnung ist eine konstruierte Interpretation vorhandener musikalischer Quellen und noch nicht vom Anwender gehört. Andere benachbarte Beziehungen können an Kreuzungen übernehmen; keine Behauptung vollständiger Feldmorphbarkeit.

| Profil | Stabile IDs | XY-Weg | Familie |
|---|---|---|---|
| neutral | 1003 ↔ 1001 | 8/10 ↔ 12/30 | orchestral_native_development |
| neutral | 1004 ↔ 1009 | 28/15 ↔ 30/45 | orchestral_native_development |
| neutral | 1009 ↔ 1017 | 30/45 ↔ 32/75 | orchestral_native_development |
| neutral | 1034 ↔ 1033 | 62/20 ↔ 60/35 | orchestral_native_development |
| neutral | 1033 ↔ 1047 | 60/35 ↔ 80/75 | orchestral_native_development |
| neutral | 1039 ↔ 1048 | 85/35 ↔ 88/92 | orchestral_native_development |
| johnWilliams | 40041 ↔ 40012 | 15/25 ↔ 15/35 | orchestral_native_development |
| johnWilliams | 40034 ↔ 40042 | 25/30 ↔ 35/30 | orchestral_native_development |
| johnWilliams | 40010 ↔ 40002 | 70/45 ↔ 75/70 | orchestral_native_development |
| johnWilliams | 40001 ↔ 40033 | 80/75 ↔ 80/85 | orchestral_native_development |
| johnWilliams | 40003 ↔ 40004 | 85/30 ↔ 90/65 | orchestral_native_development |
| johnWilliams | 40011 ↔ 40014 | 40/30 ↔ 20/45 | orchestral_native_development |
| popRock80s | 2024 ↔ 2025 | 40/20 ↔ 48/62 | pop_groove_development |
| popRock80s | 2002 ↔ 2003 | 35/25 ↔ 30/40 | pop_groove_development |
| popRock80s | 2003 ↔ 2010 | 30/40 ↔ 30/80 | pop_groove_development |
| popRock80s | 2014 ↔ 2015 | 60/55 ↔ 65/65 | pop_groove_development |
| popRock80s | 2016 ↔ 2026 | 70/30 ↔ 72/45 | pop_groove_development |
| popRock80s | 2018 ↔ 2020 | 80/45 ↔ 85/90 | pop_groove_development |
| jerryGoldsmith | 90001 ↔ 90006 | 22.5/30 ↔ 20/45 | coordinated_goldsmith_figures |
| jerryGoldsmith | 90067 ↔ 90065 | 15/40 ↔ 25/70 | coordinated_goldsmith_figures |
| jerryGoldsmith | 90040 ↔ 90042 | 30/35 ↔ 40/25 | coordinated_goldsmith_figures |
| jerryGoldsmith | 90021 ↔ 90018 | 80/30 ↔ 65/75 | coordinated_goldsmith_figures |
| jerryGoldsmith | 90051 ↔ 90068 | 70/25 ↔ 80/40 | coordinated_goldsmith_figures |
| jerryGoldsmith | 90023 ↔ 90008 | 50/30 ↔ 40/65 | coordinated_goldsmith_figures |
| bernardHerrmann | 70051 ↔ 70053 | 15/25 ↔ 15/30 | herrmann_lyrical_objects |
| bernardHerrmann | 70064 ↔ 70009 | 25/25 ↔ 25/30 | herrmann_lyrical_objects |
| bernardHerrmann | 70010 ↔ 70038 | 55/20 ↔ 55/30 | herrmann_lyrical_objects |
| bernardHerrmann | 70053 ↔ 70060 | 15/30 ↔ 15/55 | herrmann_obsessive_objects |
| bernardHerrmann | 70076 ↔ 70057 | 80/20 ↔ 70/80 | herrmann_obsessive_objects |
| bernardHerrmann | 70046 ↔ 70035 | 20/30 ↔ 20/65 | herrmann_obsessive_objects |
| bernardHerrmann | 70013 ↔ 70016 | 45/20 ↔ 55/25 | augmented_added_seventh |

## Prüfung und Abschlussstatus

Die fünf Profile werden getrennt mit normalen Feldkoordinaten geprüft, ohne erzwungene Katalogindizes. Bisherige Zwischenprüfungen: zwölf Tonarten, Z0/50/100, langsame/umgekehrte/schnelle Bewegung, Puffer64/128/1024/3600, manuelle Eingriffe/Follow und physische Bilanz ohne Audioallokationen. Die tatsächlichen Pluginfälle prüfen zusätzlich Swing, CC, Hauptmelodie/GS, eingeschränkte Register und Bass−2 Oktaven sowie echten MIDI-Dateiexport. Kontrollierte native Quelltests bleiben davon getrennt: Private Testzuweisungen müssen eine zuvor aktive Morphingprojektion löschen; der kontrollierte TU-Saatvergleich behält seine native Vorlage, statt eine gleichzeitig neue Feldinterpretation zu verlangen. Seine ursprünglichen Identitäts-/Notenasserts bleiben erhalten.

Der geprüfte Datenstand **178c784** besteht lokal in acht gezielten Gruppen einschließlich aller31 Wege/zwölf Tonarten/Z0/50/100/Pufferpartitionen und60 tatsächlichen Plugin-/Dateiexportfällen. Die vorgelagerten zwölf Gruppen decken zusätzlich native Goldsmith-/Herrmann-Ausführung, die separate Übergabereparatur und bestehende Ausdrucks-/Transportfunktionen ab. 52 Authoring-Tests bestehen; keine neuen Audioallokationen erkannt. [Quellzuordnung und lokale Belege](morph-m5/local/SOURCE.json).

**108 Barry- und48 Morricone/Dark-Synth-Referenzströme** sind nach der isolierten Bassreparatur exakt MIDI-/CC-gleich. 93 neue Bewegungsszenarien wurden mit dem M4 sowie jeweils zeitgleich unverändertem XYZ verglichen; autonome Ereignisse werden dadurch nicht als Eingabereaktion gewertet. Tatsächliche Quellen werden an physischen Note-ons erfasst, nicht nur als Planstatistik. Goldsmith bei Z0: KF91321/JG-R032 und KB91023/JG-R002, später KB92011/JG-B011; die vollständig ungeeignete R020-Langgatebesetzung bleibt ungekürzt im Katalog und wird hier nicht bevorzugt. [Konkrete Anschläge, Unterschiede und Grenzen](morph-m5/results/EXAMPLES.md).

[30 tatsächliche MIDI-A/B-Dateien](morph-m5/results/MIDI_AB.zip), [Rohereignisse](morph-m5/results/RAW.zip), [vollständige Figurenphasen](morph-m5/results/PHASE_TRACES.zip), [acht dichte XYZ-Feldkarten](morph-m5/results/FIELD_MAP.zip), [maschinelle Gesamtergebnisse](morph-m5/results/RESULTS.json). Die geometrische Zuordnung ist unabhängig von Z; musikalische Eignung und native UNRUHE-Wirkung bleiben unabhängig geprüft. Diese Belege ersetzen keine musikalische Hörabnahme.

### Letzte tatsächliche Übergabekorrektur

Eine zusätzliche physische Gate-Auswertung fand **elf neu erzeugte Null-Längen-LB-Anschläge** an sechs Goldsmith-Wegen. Kandidat178c784 war im Windows-Lauf47645300629 technisch erfolgreich, wird aber ausdrücklich **nicht ausgeliefert**. Der musikalisch überflüssige LB-Ersatz wurde vor derselben tatsächlichen KB-Aufnahme erzeugt und sofort beendet. Das zeigt die Grenze reiner Bilanz-/Exportgleichheitstests.

Separater Fix **c716dd9**: Eine neu aufgenommene bevorzugte Bassfigur wird im bestehenden Dispatcher zuerst tatsächlich zugelassen; erst danach entscheidet der harmonische Verbraucher über seinen gehaltenen Ersatz. Der normale Onsetpass nutzt dieselbe vorhandene Dispatch-Identität, daher kein doppelter Anschlag. Nur wirklich fällige Einsätze beziehungsweise bereits notierte klingende Gates werden übernommen; bei Swing kein Vorziehen zukünftiger Einsätze. Falls die tatsächliche Zulassung fehlt, bleibt der harmonische Ersatz möglich. Keine neue Uhr, Besitzverwaltung, Note-on-Filterung oder pauschale Gate-Verlängerung.

Gezielte Goldsmith-Regression in zwölf Tonarten/Z0/50/100/Puffergrößen/Umkehr/Sprüngen/manuell/Follow/Transport bestanden; Warm-Seek ebenfalls. Der neue Assert prüft physische Null-Längen-LB-Anschläge an den normalen Wegen. Die93 vollständigen Vergleichsszenarien haben danach **null** solche Gates. Der Ereignismengenvergleich über31 Z0-Wege entfernt exakt die22 überflüssigen Note-on/off-Ereignisse; alle anderen physischen Noten bleiben gleich. Auch108 Barry-/48 M4-Ströme bleiben exakt gleich. [Vorher-/Nachher-Nachweise](morph-m5/local/zero-bass-after.json).

### Geprüfter gemeinsamer Windows-Hörbuild

**Build c716dd9**, [Windows-Lauf47647415681](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47647415681): erfolgreich. **64/64 gezielte Windows-Testgruppen**, null Fehler/Überspringungen; echte LIVE-Verbindung9/9; pluginval **Strictness8 SUCCESS**; Paketprüfer7/7. Der tatsächliche JUnit-/LIVE-/pluginval-Befund wurde unabhängig aus den heruntergeladenen Artefakten gelesen. Produkt-/Daten-/Test-/Script-/Workflowbäume entsprechen dem CI-Quellstand, nur die abschließende Dokumentation folgt später. [Vollständiger Prüfbeleg](morph-m5/windows/VERIFICATION.json).

[**Installierbares Windows-x64-VST3-DEV-Paket herunterladen**](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47647415681/artifacts/15987503288). Enthalten: `Stromscore-v4.0-DEV-c716dd9-Windows-VST3.zip` und Prüfsumme. Das heruntergeladene Installations-ZIP wurde nochmals auf CRC, Struktur, AMD64, Version4.0 und SHA256 geprüft. SHA256: `b912f90fd9fc665192c1810022d214241c15054135e5a178975851739f2d9174`.

Die Studio-One-Hörabnahme von M5 steht aus. Die technische Prüfung ersetzt sie nicht. [Höranleitung für alle acht Stile](morph-m5/HOERANLEITUNG.txt) und [MIDI-A/B](morph-m5/results/MIDI_AB.zip). Bewusste musikalische Pausen, eingeschränkte Instrumentenregister und kalter Seek ohne aufgeführte Vorgeschichte bleiben dokumentierte Grenzen. Keine flächendeckende Morphbarkeit behauptet. Kein separater Build je Profil, kein vollständiger zusätzlicher Linux-/Sanitizer-Zyklus. Lokaler Zwischenstand ist kein musikalischer Abnahmebeleg. [Höranleitung](morph-m5/HOERANLEITUNG.txt).

M6/CUSTOM-Morphing und M7/Eigenmaterial bleiben unbegonnen. Keine neue musikalische Langphrasen-Engine. Offizielles Release4.0 bleibt unverändert; mit diesem geprüften gemeinsamen M5-Hörpaket Entwicklungsstopp zur Anwenderabnahme.
