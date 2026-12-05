# Erster spielbarer Barry-Morphing-Prototyp

> Nachtrag: Der Anwender hat Build `3c1ced0` in Studio One ausdrücklich positiv musikalisch abgenommen. [Verbindliche Referenz](ACCEPTED_REFERENCE_3c1ced0.md) und [anschließender Architekturplan](MUSICAL_MORPHING_GENERALIZATION.md). Der folgende Implementierungsbericht dokumentiert den unveränderten Prototyp.

5. Dezember 2026. **Experimenteller Hörteststand**, Grundlage b0e189a (V9 und Rhythmuscachefix 126155d). V11 ist nicht enthalten. Branch: `experiment/barry-musical-morph-p1`. Keine Änderung am offiziellen Release.

## Was tatsächlich implementiert ist

Der normale Barry-Produktionspfad erreicht zwei deklarierte Nachbarschaften ohne erzwungenen Katalogindex. Die vorhandenen V9-Anker bestimmen ihre geometrische Richtung. Eine einzelne gemeinsame `Wendung`-Projektion steuert Fläche, Bass, AR und die harmonischen Motivprüfungen. Keine zweite Komposition, Audioüberblendung, Zufallsmischung oder weitere Zeitbasis.

* **H01↔H02:** Moll-Major7 ↔ Moll7 ↔ Moll6. Nach D transponiert: `D–F–A–C♯ → D–F–A–C → D–F–A–H`. Die Zwischenfarbe ist der bereits vorhandene Moll7-Klang aus H26/Slot 0; die Subdominantfolge von H26 wird dafür nicht kopiert. Die geführte Farbstimme benutzt die tatsächlich gehörte Lage und die vorhandene Stimmführung. Gemeinsame physische LF-Noten werden verlängert, nicht neu angeschlagen.
* **H02↔H07:** gehaltenes Bassfundament ↔ Taktartikulation ↔ Halbe-Artikulation. Der Einstieg darf am regulären Wechseltermin einen passenden Auftakt in die vorhandene metrische Zelle bilden. Danach laufen die Pulse phasentreu zum bestehenden Szenenursprung. Bei mittlerer Annäherung wird H07 mit seinem i–♭VImaj7-Verlauf übernommen; sein harmonischer Zyklus läuft weiter. Die Halbe-Figur besitzt ihre absichtliche Sechzehntel-Atempause.
* **H10↔H26:** unveränderter regulärer Übergang. Keine erfundene Zusatzstufe und kein zusätzlicher V11-Mechanismus.

Die drei Farbstufen bzw. Artikulationsstufen folgen der aktuellen Position, nicht einem verpflichtenden Zeitplan. Schnelle Sprünge erreichen direkt das Ziel; Umkehr kehrt die Richtung direkt um. Bereits überfahrene Zwischenzustände werden nicht nachgespielt.

Die musikalischen Festlegungen dieser Brücken sind ein begrenzter redaktioneller Versuch auf Basis der akzeptierten Studie, keine neu behauptete Barry-Transkription und keine allgemeine Morphinggrammatik.

## Im normalen Plugin ausprobieren

4/4, John Barry, D, 100 BPM, DICHTE 100 %, WECHSEL **nächster Schlag**, Aufbau/Fahrt/Szenenlimit AUS, HARMONIE HALTEN AUS. Fläche und Bass zunächst Auto/Follow EIN. Zum Freilegen der Begleitung Melodie ausschalten und Gegenstimme muten; anschließend beide wieder hinzunehmen. CC ist optional (MIDI-Beispiele: CC1/11 60–127). Manuelle Spielweisen, Register, Mute/Solo und Follow bleiben wirksam.

| Hörweg | XY in Prozent | UNRUHE | Hörbare Erwartung |
|---|---|---|---|
| Aus der Ecke zur Farbe | `0/0 → 8/3 → 12/5 → 16/6.5 → 20.5/8.5 → 24/10` | zunächst 20 % konstant | Anfang hält H01; bei ca. 12/5 erste Farbstufe, bei ca. 20/8.25 zweite. D/A/F bleiben möglichst liegen. Rückwärts denselben Weg fahren. |
| Bass entfaltet Bewegung | `24/10 → 27/19 → 29.5/27.5 → 32.5/37 → 35/45` | ca. 18→30 % | Erst Liegeton, dann Taktakzent, schließlich Halbe; vollständiger H07-Verlauf, bestehender AR-Einsatz nur bei seiner üblichen Eignung. |
| Schneller Sprung | `8/3 ↔ 24/10`, danach `24/10 ↔ 35/45` | 20 % bzw. 18–30 % | Direktes Ziel am nächsten Schlag; kein erzwungener Zwischenakkord und kein Warten auf die nächste natürliche Basshalbnote. |
| Reguläre Kontrolle | `10/25 ↔ 24/28` | 20→12 % | Bestehende H10/H26-Auswahl und -Übergänge. Keine neue Morphingstufe. |

**Einfacher gemeinsamer Hörweg:** UNRUHE konstant auf **30 %** stellen; beide oben genannten XY-Routen sind dann durchgehend experimentell erreichbar. Die Feldkarte bestätigt die Korridore auch ohne gleichzeitiges Mitführen des dritten Reglers. Die variablen Z-Werte in der Tabelle entsprechen den ursprünglichen Studienankern.

Die beiden Brücken sind **keine flächendeckende Verbesserung jeder kleinen Bewegung**. `0/0 → 5/5` bleibt im gleichen Farbzustand. Auf der Diagonale `0/0 → 20/20` beginnt die erste Farbstufe ungefähr bei **10.7/10.7 %**; bei UNRUHE 0 endet der experimentelle Korridor ungefähr zwischen 14 und 15 %, bei 20 % zwischen 17 und 18 %. Danach ist wieder die reguläre Auswahl zuständig. Für beide Farbschritte den ersten Hörweg verwenden, nicht nur die Diagonale.

Bei 60/100 % UNRUHE liegt der untersuchte untere Bereich außerhalb dieser Brücken; dort arbeiten die bisherigen Unruhemechanismen. Der Versuch beansprucht keine Verbesserung des gesamten Feldes, CUSTOM/JAM oder anderer Taktarten. Die [berechnete Feldkarte](barry-morph-p1/results/FIELD_MAP.csv) enthält X/Y 0–50 % in Einprozentschritten bei Z 0/20/30/60/100 %. `corridor=0` bedeutet unveränderte reguläre Auswahl, 1 Farbstimme, 2 Bassbrücke. Die Koordinate `t` allein ist außerhalb eines aktiven Korridors keine hörbare Zusage.

## Auswahl, Wechseltermin und bestehende Bedienung

Die Zuweisung folgt der gewichteten XYZ-Metrik der vorhandenen Anker. Nur die drei untersuchten Segmente werden betrachtet; die Querausdehnung ist auf die halbe jeweilige gewichtete XY-Segmentlänge begrenzt. Liegt ein anderer vorhandener Materialanker näher, bleibt er regulär zuständig. Damit wird beispielsweise H22 an seinem eigenen Anker nicht verschluckt. Der dritte Segmentbereich ist ausdrücklich ausgenommen.

Eine XY-Änderung wird beobachtet und am **bestehenden** Wechseltermin ausgewertet. Kein Debounce, keine Wartephrase, keine zweite Stabilisierungsschicht. Ausdrucks- und Dynamikwerte folgen daneben weiterhin ihrer bisherigen Steuerung; der Versuch macht daraus kein zusätzlich verzögertes System.

Die Projektion ist **keine dauerhafte Materialerhaltungssperre**: Am bestehenden autonomen Phrasentermin bleibt die normale Materialentwicklung frei. Ein gleichzeitig anstehender Benutzereingriff wird am selben Termin berücksichtigt. Nach Stillstand der Hand kann also wieder reguläres Material auftreten; die vorherige Brücke wird nicht endlos festgehalten. Ein Korridorausgang gibt die Auswahl am nächsten regulären Wechseltermin frei. Wird dieselbe reguläre Wendungs-ID gewählt, bleiben Eintrittszeit und Verlaufsposition erhalten; anderes Material verwendet die vorhandene kontextbezogene harmonische Eintrittsentscheidung. Dafür gibt es zusätzliche natürliche Auswahlfälle mit identischem Material beim Verlassen des Korridors.

HARMONIE HALTEN friert auch den tatsächlich gespielten Moll7-Zwischenklang ein; dessen eng begrenzte Zustandsvalidierung erlaubt keine beliebigen fremden Akkorddefinitionen. ALTERNATIVE/ZURÜCK behalten ihren expliziten Vorrang; CUSTOM/Favoriten übernehmen ihren vorhandenen Pfad. Keine neuen GUI-Elemente oder automatisierbaren Parameter. Der interne Vergleichsschalter `experimentalBarryMorph` dient ausschließlich reproduzierbaren A/B-Tests dieses Branches.

## MIDI und technische Umsetzung

[22 vollständige A/B-MIDI-Dateien](barry-morph-p1/results/MIDI_AB.zip), [Höranleitung](barry-morph-p1/LISTENING.txt), [Messdaten](barry-morph-p1/results/RESULTS.json), [Rohereignisse](barry-morph-p1/results/RAW.zip), [Reproduktion](barry-morph-p1/README.md).

A ist V9 + Cachefix mit ausgeschaltetem Experiment, B der spielbare Prototyp. Alle Ereignisse kommen aus normalem `Generator::process()`, nicht aus nachträglich komponierten MIDI-Spuren. Vergleich: 24 Takte, 4/4, D, 100 BPM, Auto/Follow, alle Begleitrollen, ohne melodischen Vordergrund. CC wird mit exportiert und SMF-Readback vollständig abgeglichen.

* Farbstimme langsam: LF zunächst **50/57/65/73**, an Viertel **22** C♯73→C72, an **51** C72→H71. MIDI 50/57/65 besitzt jeweils einen Note-on bis zum Ende des Beispiels. Der Bass bleibt bei D50; seine regulären Phrasenartikulationen sind keine neue Farbstimme. Keine klingende LF-/Basslücke.
* Bass langsam: bei Viertel **23** Eintrittsartikulation D50 bis 24, danach Viertel 24/28/32/36…; ab **50** Halbe mit vorhandener kurzer Atempause. Zielharmonik ab **36**, ♭VI ab **48**, Bass B♭46. Größte Basspause **0.25 Viertel**, durchgehend tragende Fläche.
* Umkehr: beide langsamen Hin-/Rückwege ebenfalls LF-Lücke 0 und Basspause höchstens 0.25 Viertel. Im schnellen Bassbeispiel beträgt die größte Pause 0.75 Viertel **nach** Rückkehr zum regulären autonomen Rhythmus; sie ist dessen vorhandene kurze Notengestalt, keine Wartezeit der Brücke.
* H10/H26-A/B ist ereignisgleich. Bei verlassenem Korridor bleiben reguläre kurze Flächen und deren notierte Pausen ausdrücklich möglich. Eine geringere Zahl von Pausen ist kein globales Qualitätsziel.

Code: `Source/BarryMorphAdapter.h` (Begrenzung, Projektion, Eintritt und Reconciliation), wenige Aufrufstellen in `ScoreEngine.h`, schmale Übergaben an Interpretation/Favoriten sowie `HarmonyLockState.h`. Es gibt keinen neuen Sequencer: konkrete Basspulse werden über `nextOnset()` und den bestehenden Dispatcher ausgeführt. Die gehaltenen MIDI-Claims behalten ihren Besitzer. Ein wirklich unpassender laufender AR-/Vordergrundton kann mit gleicher Restdauer und tatsächlich gespielter Velocity über die bestehende nächste-Ton-Anpassung weitergeführt werden; gespeicherte Originalmotive werden nicht umgeschrieben. Ein extrem enges Instrumentenregister ohne passenden Zielton wird nicht durch einen erfundenen Clamp-Ton übergangen. Eine für eine neue Artikulation zu kurze Restnote endet natürlich; es wird kein unspielbares Mikrofragment angeschlagen.

## Prüfung und Grenzen

Lokaler Kernnachweis: normale Feldwege, 32 Seeds, zwölf Tonarten, langsame/umgekehrte/schnelle Bewegungen und Ausgänge, vier Wechselraster, Blockgrößen 64/128/512/1024/3600/4096, eingeschränkte Register/Benutzeroktave, optionale Vordergrundstimmen, manuelle Bassspielweisen, Stop/Seek/Loop und allocation-freie Verarbeitung. Sieben andere Stile, H10/H26 und 3/8, 5/8, 7/8 sind im Experiment-EIN/AUS-Vergleich ereignisgleich. Kein V11 und keine Katalogänderung.

Tatsächlicher Prozessor: APVTS-Fahrt, GUI-Harmonieanzeige, Live-/MIDI-Datei-Übereinstimmung mit Swing 0/60 %, Vordergrund EIN/AUS, Notenbilanz und Heapprüfung; Projektwiederherstellung eines mit HARMONIE HALTEN gefassten Zwischenklangs. Zusätzliche Kernfälle prüfen die Wiederkehr eines Zwischenklangs bei Rücksprung zum Projektanfang und den Vorrang einer ausdrücklich anders gespeicherten Interpretation. Zusätzliche DEV-Regressionen und Windows-/pluginval-/Paketnachweise werden beim geprüften Build in `barry-morph-p1/windows/` gesichert.

Der Prototyp hat nur die beiden deklarierten Nachbarschaften. Er löst weder das gesamte untere Barry-Feld noch generisches Morphing, gespeicherte Morphing-Verläufe in CUSTOM oder eine universelle Rekonstruktion historischer XY-Automation bei kaltem Seek. Ein mit MERKEN gefasster Zwischenklang kann als Harmonie erhalten werden; der neue isolierte Taktbass ist noch keine eigene portable CUSTOM-Rhythmusquelle. Der bekannte begrenzte Aufführungskontext beim kalten Einstieg bleibt bestehen. Musikalische Güte, Kontur und Spielgefühl müssen in Studio One gehört werden; technische Lückenfreiheit ist dafür kein Ersatz.

## Geprüfter Windows-Hörtestbuild

**Buildcommit `3c1ced0`**, Windows x64, Version **4.0 DEV**, getrennter Experimentalbranch. [Installationspaket herunterladen](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47542319077/artifacts/15941734322). Das GitHub-Artefakt enthält `Stromscore-v4.0-DEV-3c1ced0-Windows-VST3.zip` und seine SHA-256-Datei.

Windows: **48/48 DEV-Tests**, keine ausgelassenen oder fehlgeschlagenen Fälle; **9/9 echte LIVE-Prüfgruppen**; **pluginval Strictness 8 SUCCESS**; **7/7 Paketprüfer-Tests**. Das heruntergeladene Installations-ZIP wurde zusätzlich unabhängig auf CRC, Bundleaufbau, AMD64, Version und Prüfsumme geprüft. Quellen und Katalogdaten stimmen mit dem Buildcommit überein; der Datenbaum ist identisch zur V9-/Cachefix-Grundlage. [Nachweise](barry-morph-p1/windows/VERIFICATION.json), [CTest-Protokoll](barry-morph-p1/windows/results.xml), [Workflow](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47542319077).

SHA-256 des **inneren Installations-ZIPs**: `4be8eddfa2693d53c5b2cb81ee9aa67d81112c208b9688db065663c0a2034229`.

Studio One schließen, das Artefakt und darin das Installations-ZIP entpacken. Das enthaltene vollständige `Stromscore.vst3`-Bundle ersetzt die bisherige DEV-Installation im verwendeten VST3-Ordner. Gleiche Plugin-ID: nicht zwei Kopien parallel installieren. Danach den oben beschriebenen Barry-Hörweg bei UNRUHE 30 % ausprobieren. Der Workflow hat **kein Release und keinen Tag** erzeugt; das offizielle Release bleibt unverändert. Anschließend keine weitere musikalische Entwicklung bis zur Anwender-Hörabnahme.
