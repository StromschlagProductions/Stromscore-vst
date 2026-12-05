# John Barry: gezielte Korrekturvarianten für X/Y 0–35 %

5. Dezember 2026. Referenz: musikalischer Quellstand **33f387c**, Dokumentationsstand **4505009**, Branch `develop/stromscore-4.0`. Die praktische Abnahme der Tooltip-Abschaltung und von STOP/PLAY an unveränderter Position wird als positiv festgehalten. Sie ist keine exhaustive Abnahme aller Transportfälle.

## Ergebnis und Empfehlung

**Vorhandenes Material reicht für eine erhebliche Verbesserung. Ein neuer Harmoniekatalog oder eine allgemeine Engine-Überarbeitung ist dafür nicht erforderlich.** Die überzeugendste reine Datenvariante ist **V9**: sechs Barry-eigene Ankerkorrekturen und vier geänderte Auswahlpräferenzen. Akkorde, Akkorddauern, Bassvorgaben, Farben, IDs und Begleitrezepte bleiben erhalten. Sie eröffnet wesentlich mehr tatsächliche harmonische Verläufe und erhält stationäre Farben.

**Damit ist nicht jede kleine XY-Bewegung direkt wirksam geworden.** V9 verbessert vor allem die Auswahl und Entfaltung vorhandener Mehrakkordverläufe. In mehreren Fahrten stammen frühe Akkordwechsel weiterhin aus deren zeitlichem Verlauf beziehungsweise autonomer Phrasenwahl. Das ist eine hörbare Verbesserung, aber kein Beweis einer feineren unmittelbaren Feldreaktion.

Für diesen zweiten Aspekt ist **V11** die engere zusätzliche Hörvariante: dieselben Daten wie V9; nur während tatsächlicher XY-Bewegung, nur bei Barry im unteren Bereich und nur bei einer gerade einteiligen harmonischen Wendung wird die vorhandene Beibehaltung von .5 auf .8 geöffnet. Mehrakkordfolgen und ruhige bassbewegte Mehrslot-Vorlagen behalten ihre bisherige Regel. Das ist eine begrenzte Rücknahme einer vorhandenen Beibehaltung, kein neues Planungs- oder Stabilisierungssystem. Stationäre Musik bleibt bei unverändertem Feld uneingeschränkt möglich.

**Empfohlener nächster Produktpatch:** V9 als datenbasierte Grundlage; V11 nur nach dem direkten Hörvergleich 07 zusätzlich übernehmen, wenn die frühere Ablösung stationärer Farben musikalisch überzeugt. Keine globale Retention-Erhöhung, keine verkürzten Akkorddauern und kein neues Material importieren. V9 allein darf nicht als vollständige Behebung aller kleinen Feldbewegungen verkauft werden.

**Status dieses Auftrags:** kontrollierte Korrekturvarianten, kompilierte Datenprobe, Messwerte und MIDI-Hörvergleiche sind fertig. Die produktiven Dateien `Source/` und `data/` bleiben unverändert. Kein Plugin-Build, kein Push, kein Release. Eine musikalische Endfreigabe wird ohne Hörtest nicht behauptet.

## Hörmaterial und reproduzierbare Daten

- [Sieben A/B-Paare, 14 vollständige MIDI-Dateien](barry-lower-field/results/MIDI_AB.zip), [deutsche Höranleitung](barry-lower-field/results/MIDI_AB.txt). Zuerst 01 und 03 hören, danach 07 für die zusätzliche lokale Reaktion.
- [Prüfnachweis](barry-lower-field/results/VERIFICATION.json), [MIDI-Provenienz](barry-lower-field/results/MIDI_PROVENANCE.json), [konkrete LF-/Bassnoten](barry-lower-field/results/NOTE_EXAMPLES.json).
- [Auswertungen](barry-lower-field/results/SUMMARY.csv), [Rasterauswertung](barry-lower-field/results/GRID_SUMMARY.json), [alle Versuchsdaten](barry-lower-field/variants.json).
- [Validierter Barry-Profilvorschlag V9](barry-lower-field/CANDIDATE_PROFILE_9.json). Dies ist ein vollständiges Kandidatenobjekt für Profil 1, **kein bereits aktivierter Produktdatensatz**.
- Rohströme und vollständige Fallmetriken unter [barry-lower-field/results](barry-lower-field/results); [Reproduktion](barry-lower-field/README.md).

Alle Beispiele nutzen die tatsächliche `Generator::process()`-Ausgabe: D, 4/4, 100 BPM, 48 kHz, nächster Schlag, Auto/Follow, DICHTE 100 %, alle Stimmen, Motive und Legato EIN, keine Fahrt, kein Aufbau, keine begrenzte Szene, kein Hold. CC-Ausgabe EIN mit Bereichen 60–127. MIDI-Kanäle LF1/KF2/LB3/KB4/AR5/TU6/ST7/GS8/HM9. ST bleibt fest. Keine nachträglich komponierten Noten.

684 gezielte Renderings: 64-Takt-Fahrten und 32-Takt-Sprünge mit Seeds 0/7/23, Z=0/.2, sowie 128-Takt-Standläufe. Dazu ausschließlich für Barry ein 1-%-Raster 0–35 %, fünf Z-Ebenen und 64 Seeds je Rasterpunkt. Keine Wiederholung der früheren achtprofiligen Grundlagenmatrix. Die ersten weniger geeigneten Varianten bleiben als Gegenbelege erhalten; die Anzahl der Renderings ist kein musikalisches Qualitätskriterium.

## Warum Gewichte allein nicht ausreichen

[FIELD_DISTRIBUTION_AND_UNREST_AUDIT.md](FIELD_DISTRIBUTION_AND_UNREST_AUDIT.md) bleibt die Ursachenbasis. Die gemeinsame Ruhezonensperre ist im aktuellen Produkt bereits entfernt; sie wird hier weder wieder untersucht noch neu eingeführt.

Der aktuelle Pfad in [`ScoreEngine.h`](../../../Source/ScoreEngine.h), `maybeSwitch()`, prüft **vor** einer gewichteten Neuauswahl:

`weight(current) >= movementRetention(settings) * bestWeight(settings)`

Bei automatischer Entwicklung ist die Beibehaltung weiterhin .5, siehe [`DevelopmentAdapter.h`](../../../Source/DevelopmentAdapter.h), `movementRetention()`, und [`CompositionPolicy.h`](../../../Source/CompositionPolicy.h), `MaterialDevelopmentPolicy`. Profilpräferenzen kommen erst in `candidates()`/`developmentPick()` zur Wirkung. Eine höhere Gewichtung von H10 kann deshalb nicht einfach eine bereits gehaltene H01 ablösen.

Die XYZ-Passung ist `exp(-(dx² + .49*dy² + .64*dz²)/.05)`. .5 erlaubt eine Differenz der quadrierten Abstände von rund .03466. Als vereinfachtes Beispiel: Liegt der aktuelle Anker genau am Ausgangspunkt, kann eine reine Y-Bewegung unter rund 26,6 % geometrisch noch keine Ablösung erzwingen, selbst wenn am Ziel ein perfekter anderer Anker läge. Das ist keine Messung einer konkreten Barry-Vorlage, sondern erklärt die große mögliche Hysterese dieses Modells.

Neue Gewichte sind daher keine vollständige Reparatur des Interaktionsverhaltens. Umgekehrt ist eine globale Schwelle von 1 keine musikalisch begründete Lösung: Sie kann vollständige Verläufe zerlegen. Die aktuelle Studie bestätigt diese Gefahr bereits für lokale .8/.9-Gegenproben, wenn sie sämtliche Wendungen betreffen.

## Bestehendes Material und lokale Neuverteilung

Die folgenden Werte sind **redaktionelle Versuchsanker**, keine musikwissenschaftlich gemessenen Koordinaten. Kanonische Forschungsoriginale werden nicht umgeschrieben. Die Umsetzung kann den vorhandenen `score_overrides`-Pfad in [`data/harmony/profiles.json`](../../../data/harmony/profiles.json) verwenden; kein neuer Katalogeintrag und keine Kopie eines gemeinsamen Akkords ist nötig.

| ID | Vorhandener musikalischer Inhalt | XYZ bisher → Versuch V9 | Gewicht bisher → V9 |
|---|---|---|---|
| 30001 / H01 | Ein gehaltenes Moll-Major7-Feld, 8 Takte | .20/.30/.30 → .08/.03/.20 | 1,8 → 1,0 |
| 30002 / H02 | Ein gehaltenes Moll6-Feld, 8 Takte | .25/.30/.25 → .24/.10/.18 | 1,8 → 1,0 |
| 30010 / H10 | i–iv–i in Moll, 4+2+2 Takte | .30/.35/.25 → .10/.25/.20 | 1,3 → 1,6 |
| 30026 / H26 | i7–iv7, 4+4 Takte | .45/.25/.20 → .24/.28/.12 | .75 → 1,3 |
| 30036 / H36 | i–iv–I, 4+2+2 Takte | .40/.30/.20 → .35/.30/.20 | 1,3 unverändert |
| 30022 / H22 | IVmaj7–iv6, 4+4 Takte, melancholische Umfärbung | .45/.30/.25 → .32/.12/.15 | 1,3 unverändert |

H01/H02 bleiben konkrete ruhige Farbzustände; sie werden nicht verboten. H10/H26 erschließen zurückhaltende harmonische Bewegung, H36 eine offene Aufhellung, H22 eine warme/melancholische Umfärbung am rechten Rand dieses Bereichs. Alle originalen Bassvorgaben und vollständigen Dauern bleiben bestehen.

Auch H30 (Lamento mit absteigendem Bass, 2+2+2+2) wurde in der stärker bewegungsorientierten Gegenprobe untersucht. Sie ist technisch vorhanden; für den ersten ausgewogenen Vorschlag ist ihr Umankern nicht erforderlich. Ebenso bleiben H38/H39 für nervösere leise Zustände verfügbar. Fehlendes ruhiges Vokabular ist anhand dieses Bestands **nicht nachgewiesen**. H10 ist weniger farbspezifisch als H01/H02; eine ausschließliche Plagal-Dominanz wäre deshalb ebenfalls eine stilistische Verarmung.

## Vergleich der Korrekturfamilien

Flächengewichtete Auswahl im Quadrat 0–20 %, Z=0; heutiger Referenzstand, 64 Seeds, 441 Rasterpunkte. Randpunkte sind trapezförmig gewichtet. Diese Messung ist wegen geändertem Quellstand/Seedumfang nicht mit der früheren 79-%-Tabelle gleichzusetzen.

| Versuch | Stationäre Kaltstartwahlen | Mittlere Kandidatenzahl | Bewertung |
|---|---:|---:|---|
| V0 unverändert | 69,6 % | 3,59 | ruhige Stasis sehr stark vertreten |
| V1 nur Präferenzen | 62,9 % | 3,59 | keine neue geometrische Erreichbarkeit; laufende Beibehaltung bleibt davor |
| V2 stark nach unten gezogene Mehrakkordanker | 0 % | 1,86 | verworfen: stationäre Farben verschwinden lokal, H10 dominiert |
| V6 ausgewogene Anker, bisherige Gewichte | 60,4 % | 4,54 | mehr Vokabular erreichbar, statische Präferenz weiter deutlich |
| **V9 ausgewogene Anker + moderate Präferenzen** | **42,6 %** | **4,54** | sinnvolle datenbasierte Hörgrundlage; Stasis erhalten |

Bei Z=.2 beträgt der stationäre Anteil im selben Quadrat 82,2 % → 55,0 %. Im gesamten Zielquadrat 0–35 %, Z=0: 59,1 % → 31,0 %. Dies sind Verteilungsbeschreibungen, **keine einzubauenden Quoten oder Abnahmeziele**.

Die stärkste anfängliche Ankeröffnung V2 senkt die Dominanz nicht automatisch: Ein einzelner Gewinner erreicht flächengewichtet im Mittel rund 75,1 % der Seeds, gegenüber 36,9 % im Referenzraster. V9 liegt bei 33,7 %. Mehr Akkorde bei gleichzeitig weniger eigenständigen Möglichkeiten wäre kein gutes Ergebnis.

## Tatsächlich klingende Fortschritte

Median von drei Seeds, jeweils 64 Takte, Z=0. „Wechsel“ zählt geänderte Akkordgrundtöne/-typen in der laufenden Ausgabe; die Veränderung der physisch klingenden LF/KF-Tonklassensätze ist separat mitgemessen. „Längster Klang“ ist ein unveränderter tatsächlich klingender LF/KF-Tonklassensatz, kein Lautheitsmaß.

| Fahrt / Variante | Akkordwechsel | Anteil erster Akkordslot | Längster unveränderter Flächenklang |
|---|---:|---:|---:|
| Y 0→35 %, Referenz | 6 | 93,8 % | 57,6 s |
| Y, V9 Daten | 18 | 52,0 % | 14,4 s |
| Y, V11 Daten + nur stationäre Ablösung | 18 | 50,0 % | 14,4 s |
| Diagonale 0/0→35/35, Referenz | 12 | 74,6 % | 57,6 s |
| Diagonale, V9 | 17 | 56,6 % | 19,2 s |
| Diagonale, V11 | 19 | 50,8 % | 14,4 s |
| Kreis 2–35 %, Referenz | 18 | 90,2 % | 27,0 s |
| Kreis, V9 | 24 | 73,8 % | 15,6 s |
| Kreis, V11 | 24 | 73,8 % | 13,8 s |
| Kreis, ausgewogene Anker + lokale .8 für alle Wendungen (V7) | 35 | 87,1 % | 10,8 s |

Die letzte Zeile ist ausdrücklich **kein Erfolg nur wegen 35 Wechseln**: Die Verläufe werden wieder häufiger im ersten Slot abgelöst. Die noch stärkere .9-Gegenprobe V8 erhöht dies auf 38 Wechsel, ohne daraus musikalische Qualität ableiten zu können. V10 (Beibehaltung aus vorhandener lokaler Poolgrenze statt fester .8) bringt gegenüber V9 nur geringe Zusatzwirkung und ist für diesen ersten Patch nicht erforderlich.

### Konkrete Noten, Diagonale, Seed 0

Referenz: Beginn mit H02/Moll6. LF spielt physisch MIDI **50/57/65/71** (D–A–F–H), LB **50**. Noch bei 38,4 s ist dieselbe harmonische Farbe vorhanden; sie liegt dort anders im Register (**62/69/77/83**), während der Bass wieder D50 spielt. Ein anderer Registersatz ist noch keine harmonische Entwicklung. Erst um 57,6 s verändert sich in diesem Fall die definierte Harmonie.

V9: H10 beginnt mit **50/57/65** (D–A–F), LB **50**. Bei **9,6 s** erklingen neu **58/67** (B♭–G), der Bass geht auf **55/G**; vorhandene Tonbindungen und reduzierte Besetzung erklären, weshalb nicht jeder G-Moll-Akkordton einen neuen Anschlag erhält. Bei **14,4 s** neue LF-Anschläge **57/65**, Bass zurück auf **50/D**. Die ursprüngliche 4+2+2-Takt-Struktur wurde vollständig beibehalten, nicht beschleunigt. Vollständige MIDI-Gates und CC stehen im Rohstrom; die Liste nennt tatsächliche Neuanschläge, keine erfundenen Vollakkorde.

Bei Seed 23 bleibt auch V9 zunächst länger bei einer stationären Farbe: erste beobachtete harmonische Änderung etwa 38,55 s statt 57,75 s in der Referenz. V11 verschiebt diese im Diagonalfall auf etwa 35,55 s. Das ist eine Verbesserung, **keine Beseitigung jeder langen Ruhephase**. Zustandsbeobachtungen erfolgen alle .25 Viertel/150 ms, deshalb können ihre Zeitangaben gegenüber den tatsächlichen MIDI-Anschlägen bis zu 150 ms später liegen.

## Direkte Feldreaktion und Intensitätsabstufung

Früherer Klangwechsel und frühere Feldreaktion müssen getrennt werden. In den V9-Diagonalen entstehen sämtliche ersten Materialablösungen weiterhin an autonomen Phrasengrenzen. Sie dürfen nicht als Beweis „kleine Bewegung löst sofort eine neue Wendung aus“ ausgegeben werden. Die archivierte Kennzahl `first_non_phrase_selection_xy` kennzeichnet nur tatsächliche ID-Wechsel außerhalb dieser Grenzen; sie beweist ihrerseits noch keine subjektiv gute Reaktion.

V11 versucht die engste passende Ergänzung: nur einteilige gehaltene Wendungen früher verlassen, wenn tatsächlich gespielt wird. Vollständige Mehrakkordgedanken werden nicht durch eine pauschale höhere Schwelle abgeräumt. Die Anker-/Gewichtsänderung bleibt der größere Effekt; die Zusatzregel muss deshalb separat hörbar beurteilt werden. .8 ist ein redaktioneller Versuchswert, kein wissenschaftlich optimales Ergebnis.

Die grundsätzlichen Energie-, Velocity-, CC- und Rollenentscheidungen entlang Y bleiben unverändert. Harmonische Entwicklung wird hier durch besser erreichbare vorhandene Vorlagen ermöglicht, nicht durch mehr Noten oder Lautstärke als Ersatz. Eine neue Harmonie für jedes Prozent wäre ein künstliches Raster und wird nicht vorgeschlagen. Vier Takte Eröffnungsdauer bleiben bei H10 vier Takte; acht Takte Stasis bei passender Auswahl bleiben möglich.

## Technischer Nachweis und Grenzen

- Die Referenzadaption liefert in acht stilübergreifenden Kontrollfällen exakt dieselben vollständigen Ereignis-/Zustandsströme wie ein separat kompiliertes, unmodifiziertes Produktionsheader-Set.
- Zwei Kandidaten (V9/V11), sieben andere Stile: **14/14 bytegleiche** Noten-/CC-/Zustandsvergleiche. Keine Behauptung einer neuen vollständigen Profilabnahme.
- Alle 684 Hauptversuche: Notenbilanz geschlossen. Wiederholungen und 512/7200-Sample-Partitionen für Referenz und relevante Kandidaten geprüft; identische Noten-/CC-Werte, höchstens ein Sample Zeitabweichung zugelassen.
- V9 und V11 sind im geprüften 128-Takt-Standlauf bytegleich: Die zusätzliche Bewegungsregel wirkt dort nicht. Drei hohe Barry-Kontrollpositionen (.85/.85, Z=0/.5/1) bleiben gegen Referenz bytegleich. Eine exhaustive Unverändertheit aller angrenzenden Barry-Positionen wird nicht behauptet.
- Alle **407 Profil-Katalogzeilen** behalten Inhalte, IDs, Akkorde, Dauern, Farben und Rezepthashes. Nur Barrys XYZ-/Präferenzfelder unterscheiden sich. Neue Anker verändern selbstverständlich ihre Nachbarschaft und können deshalb auch angrenzende Barry-Punkte beeinflussen.
- Die Kandidatendaten werden vom bestehenden `generate_harmony_catalog.py` validiert und als unveränderliche Katalogansicht kompiliert. Drei tatsächlich gerenderte Kontrollfälle stimmen bytegenau mit V9 überein. Das ist kein bloß ungenutztes JSON-Modell.
- 14 MIDI-Dateien vollständig rückgelesen; alle Noten-/CC-Ereignisse stimmen mit der quantisierten Originalausgabe überein. 960 PPQ bei 100 BPM entspricht 30 Samples/Tick, maximale SMF-Rundung 15 Samples. Notenbesitz bleibt ausgeglichen.
- Source-/data-Bäume entsprechen weiterhin dem akzeptierten Stand. Kein neuer Transport-, Seek-, Loop-, GUI- oder Windows-Umbau. Die vorhandenen erfolgreichen Korrekturen bleiben unverändert; ihre gesamte Testmatrix wurde nicht unnötig wiederholt.

Die MIDI-Beispiele ersetzen weder die akustische Beurteilung einer externen Library noch eine Studio-One-Abnahme des später angewandten Profilpatches. Hohe UNRUHE wurde im lokalen Auswahlraster berücksichtigt; die längeren Hörversuche konzentrieren sich bewusst auf Z=0/.2 des gemeldeten Problems. Persönliche Instrumentengrenzen, ein gespeichertes CUSTOM-Feld, Solo-Konstellationen oder manuelle Spielweisen sind kein Gegenstand dieser neuen engen Vergleichsmatrix.
