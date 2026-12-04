# Feldverteilung, UNRUHE und musikalische Öffnung

Stand: 4. Dezember 2026. Untersuchte Produktgrundlage: DEV-Build **9c4022c**, musikalischer Quellstand **770b274**, Dokumentationsstand **d59ee92**. Untersuchung auf lokalem Branch `analysis/field-distribution-9c4022c`.

## Ergebnis

**Der Extrembereich ist bei den Stilprofilen tatsächlich inkonsistent integriert.** Der vorhandene Neutral-Mechanismus wird bei allen sechs benannten Komponisten-/Electronic-Profilen durch flächendeckenden Färbungsschutz gesperrt. Bei Herrmann und Goldsmith kommt eine zweite, davon unabhängige Ausführungssperre hinzu: Der Schichtpfad beansprucht die kurze Fläche exklusiv. Neue Extremvorlagen wären deshalb nicht die erste sachgerechte Maßnahme.

**Im unteren Feld wirken mehrere bestehende Einschränkungen zusammen.** Die gemeinsame Ruhezone friert die harmonische Zeitleiste und Materialübernahme ein. Die Beibehaltungsschwelle akzeptiert anschließend lange das bisherige Material. Barry bevorzugt dort zusätzlich tatsächlich stationäre Farbakkorde; Williams besitzt bereits abwechslungsreiche mehrakkordige Vorlagen, erreicht deren Verlauf im Ruhemodus aber nicht. Goldsmith hat eine günstigere lokale Ankerverteilung, benutzt jedoch dieselbe Ruhezone.

Die gewünschte Neuausrichtung wird durch diese Befunde gestützt: **Pauschale musikalische Verbote zurücknehmen, vorhandene Möglichkeiten freigeben, konkrete Strukturbindungen lokal begründen.** Die breite Gegenprobe ist noch keine musikalisch abgenommene Lösung. Insbesondere führt mehr Materialwechsel bei Barry nicht automatisch zu vollständigeren harmonischen Verläufen.

**Keine Produktänderung vorgenommen.** `Source/`, produktive Katalogdaten, Tests, Buildkonfiguration und GUI bleiben unverändert. Kein Plugin gebaut, nichts gepusht, kein Release verändert. Die akzeptierten harmonischen Korrekturen und die Behebung der Instrumentenaussetzer bleiben Bestandteil der Referenz.

## Unterlagen und Hörmaterial

- [23-seitiger Karten- und Diagrammband](field-distribution/results/FIELD_AND_UNREST_MAPS.pdf).
- [16 MIDI-Dateien / acht kontrollierte Hörpaare](field-distribution/results/MIDI_LISTENING.zip), [deutsche Höranleitung](field-distribution/results/MIDI_LISTENING.txt).
- [Vollständige MIDI-Provenienz und Rückleseprüfung](field-distribution/results/MIDI_PROVENANCE.json).
- [Gesamtauswertung](field-distribution/results/SUMMARY.json), [UNRUHE-Auswertung](field-distribution/results/UNREST_SUMMARY.json).
- [Kontrollierte Öffnung](field-distribution/results/OPENING_COMPARISON.csv), [CUSTOM-Öffnung](field-distribution/results/CUSTOM_OPENING.csv).
- [Kompilierter Katalog](field-distribution/results/CATALOG.csv), [Auswahlraster](field-distribution/results/SELECTION_GRID.csv.gz), [Prüfprotokoll](field-distribution/results/VERIFICATION.json).
- [Originalauftrag](field-distribution/REQUEST.md), [UNRUHE-Ergänzung](field-distribution/UNREST_REQUEST.md), [Anwenderparameter](field-distribution/UNREST_PRIORITY.md), [verbindliche Neuausrichtung](field-distribution/REORIENTATION.md).

Die positive praktische Abnahme von 9c4022c ist separat in [ACCEPTED_REFERENCE_9c4022c.md](ACCEPTED_REFERENCE_9c4022c.md) dokumentiert. Sie ist keine exhaustive Abnahme aller Parameterkombinationen.

## 1. Methode und Aussagegrenzen

Gemessen wird der tatsächliche `Generator::process()`-Produktionspfad mit den produktiven Auswahl-, Dispatcher-, Motiv-, Rollen-, Ownership- und Note-on/off-Funktionen. Es werden keine Katalogindizes zur Wiedergabe erzwungen. Für Sichtbarkeit interner Zustände erzeugt `Tests/ExecutionFixtures.py` temporäre Header; die zusätzliche Beobachtung führt keine Planer- oder Zufallsaufrufe aus. Zusätzliche Zähler kennzeichnen ausschließlich physisch ausgegebene Noten des vorhandenen Riss-/Fremdtonpfads.

Grundkonfiguration: 4/4, D, 100 BPM, 48 kHz, nächste-Schlag-Wechsel; Auto-Spielweisen, Follow EIN, DICHTE 100 %, alle Rollen aktiv, Melodie und beide Motive/Legato EIN, keine Fahrt, keine begrenzte Szene, kein HARMONIE HALTEN. Vergleichsraster zusätzlich nächster Takt und für Barry/Williams/Goldsmith vier Takte. Standardrouting mit neun getrennten Kanälen; keine vom Anwender eingeschränkten Register. Die Note-on/off-Dateien enthalten die tatsächlich erzeugten Tonhöhen, Velocities und Enden. Diese Untersuchung nimmt keine erneute Host-/Windows-Validierung vor.

Auswahlraster: **49 × 49 XY-Punkte**, unten 0–35 % in 1-%-Schritten, darüber 5-%-Schritte; fünf Z-Ebenen; acht Stile; **32 Seeds je Position**. Das sind 96.040 Positionen und 3.073.280 initiale Auswahlversuche. Die zusammenfassenden Flächenwerte berücksichtigen die unterschiedlichen Rasterflächen: Die feinere Abtastung unten links darf diese Region nicht künstlich übergewichten.

Tatsächliche Renderings: 16-Takt-Kaltstartkarten, Einstiegskarten aus 0/0, 64-Takt-Fahrten und 128-Takt-Standläufe; drei Seeds für die längeren Versuche. Ergänzend zehn Z-Stufen 0/20/40/60/75/80/85/90/95/100 %, sieben XY-Kontexte, kontinuierliche Z-Fahrten und echte CUSTOM-Aufnahmen. Insgesamt 16.103 archivierte Produktions-/Diagnoserenderings, 531.392 Takte. Diese Menge belegt die Reproduzierbarkeit der Untersuchung, keine musikalische Qualität.

**Die Ebenen werden getrennt:**

1. Kataloganker und vorhandene musikalische Inhalte.
2. Nach XYZ tatsächlich zulässiger Pool und seine Gewichte.
3. Initiale Auswahl in einem leeren Gedächtnis.
4. Laufende Auswahl mit Ruhezone, Erfahrung und Beibehaltung.
5. Geplante Akkorde und tatsächlich klingende MIDI-Stimmen.

Eine andere Kaltstartwahl beweist keine Live-Reaktion. Eine unveränderte Wendungs-ID beweist keinen unveränderten Akkord. Mehr Anschläge oder Gate-Zeit beweisen keine bessere Musik. Die 32-Seed-Häufigkeiten sind empirische Anteile, keine exakten Auswahlwahrscheinlichkeiten.

Die Zustandsbeobachtung erfolgt alle 0,25 Viertelnoten = 150 ms. MIDI-Zeiten sind samplegenau; aus Zustandsreihen abgeleitete Umschaltzeiten können um bis zu 150 ms nachlaufen. „Klingend“ bezeichnet die MIDI-Gatelänge, keine gemessene Lautheit einer externen Library. CC war in der Hauptmatrix deaktiviert, um Ausgabeverhalten und Klangpegel nicht zu verwechseln. Damit wird keine identische Hörwirkung bei unterschiedlichen CC-/Instrumenteneinstellungen behauptet.

## 2. Der gemeinsame Auswahlpfad

Relevante Stellen:

- [`Generator::weight`, `keepRatio`, `candidates`](../../../Source/ScoreEngine.h): ab Zeile 460.
- [`MaterialDevelopmentPolicy`](../../../Source/CompositionPolicy.h): `leastReuseWeight=.82`, `continuityWeight=1.12`, `movementRetention=.5`.
- `Generator::developmentPick` und `developmentArrangementContent` in [DevelopmentAdapter.h](../../../Source/DevelopmentAdapter.h); Erfahrung und Gewichtungsmodell in [MaterialDevelopment.h](../../../Source/MaterialDevelopment.h).
- [`Generator::updateStill`, `maybeSwitch`](../../../Source/ScoreEngine.h): ab Zeile 2210/2258.

Die Passung lautet `exp(-(dx² + .49*dy² + .64*dz²)/.05)`. Die Poolbreite entsteht bei automatischer Entwicklung aus lokaler Ankerentfernung und Mehrdeutigkeit. Sie ist kein konstanter XYZ-Radius. Erst nach der geometrischen Zulassung wirken Profilpräferenzen. Ein Gewicht kann kein geometrisch ausgeschlossenes Material herbeizaubern.

`movementRetention=.5` ist eine weitere Entscheidung: Solange die aktuelle Wendung mindestens halb so gut passt wie die beste, wird vor der Neuauswahl abgebrochen. Diese Schwelle ist nicht mit der geometrisch berechneten Poolgrenze identisch. Sie kann eine frühere Wahl über einen beträchtlichen Feldbereich erhalten.

Alle 407 untersuchten Stil-Pool-Einträge waren im Raster irgendwo zulässig und wurden irgendwo initial ausgewählt. **Eine globale Nichterreichbarkeit einzelner Katalogeinträge ist damit nicht nachgewiesen.** Das sagt nichts über ihre praktische Häufigkeit auf einer bestimmten Fahrt. Der Kaltstart-MIDI-Ausschnitt erreichte nur einen Teil; fehlende IDs sind in `COVERAGE_SUMMARY.csv` aufgelistet und dürfen nicht als generell unspielbar bezeichnet werden.

## 3. Tatsächlicher Materialbestand und unteres Feld

„Stationär“ bedeutet hier ein einziger definierter Tonklassensatz über die Wendung; rhythmische Bewegung bleibt möglich. „Unten links“ in der Tabelle heißt Anker X/Y ≤ 35 %, unabhängig von Z. Poolgrößen beziehen sich auf die tatsächlichen Stilansichten; gemeinsam referenziertes Material wird deshalb nicht als neue globale Vorlage gezählt.

| Stil | Pool | Anker Y ≤35 % | Anker X/Y ≤35 % | Stationär bei Y ≤35 % | Geschützt | Z-Anker ≥80 % | Höchster Z-Anker |
|---|---:|---:|---:|---:|---:|---:|---:|
| Neutral | 48 | 16 | 4 | 1 | 0 | 2 | 88 % |
| John Barry | 46 | 19 | 6 | 7 | 46 | 5 | 90 % |
| Bernard Herrmann | 54 | 35 | 20 | 16 | 54 | 2 | 80 % |
| John Williams | 49 | 15 | 5 | 0 | 49 | 1 | 80 % |
| Ennio Morricone | 14 | 8 | 1 | 0 | 14 | 0 | 45 % |
| Carpenter / Dark Synth | 94 | 39 | 7 | 4 | 94 | 5 | 80 % |
| Jerry Goldsmith | 63 | 35 | 12 | 1 | 63 | 1 | 80 % |
| Pop/Rock | 39 | 6 | 1 | 0 | 3 | 1 | 85 % |

Die sechs benannten Profile haben **keinen einzigen flexiblen Eintrag** in ihren effektiven Pools. Pop/Rock behält 36 flexible Altvorlagen und drei geschützte spätere Importe. Neutral bleibt vollständig flexibel.

### 3.1 Flächengewichtete Auswahl im Quadrat 0–20 %, Z=0

| Stil | Mittlere Kandidatenzahl | Fläche mit nur einem Kandidaten | Empirischer Anteil stationärer Kaltstartwahlen | Geometrische Beibehaltung der Ursprungswahl, ohne Ruhezone |
|---|---:|---:|---:|---:|
| Neutral | 1,00 | 100,0 % | 0,0 % | 100,0 % |
| Barry | 3,59 | 0,0 % | 79,0 % | 98,5 % |
| Herrmann | 2,45 | 0,0 % | 18,2 % | 81,0 % |
| Williams | 1,38 | 62,5 % | 0,0 % | 100,0 % |
| Morricone | 1,51 | 48,7 % | 0,0 % | 100,0 % |
| Carpenter / Dark Synth | 2,00 | 0,0 % | 53,0 % | 100,0 % |
| Goldsmith | 1,73 | 53,0 % | 12,0 % | 100,0 % |
| Pop/Rock | 3,93 | 0,0 % | 0,0 % | 93,2 % |

Das erklärt den Unterschied zwischen vorhandenen Möglichkeiten und normalem Durchfahren. Barry hat mehrere Kandidaten, bevorzugt aber statische Inhalte. Williams hat weniger Kandidaten, dafür bereits lange mehrakkordige Verläufe. Mehr IDs sind kein Ersatz für die Ausführung dieser Verläufe.

### 3.2 Konkrete Barry-, Williams- und Goldsmith-Vorlagen

| ID | Tatsächliche Struktur, relativ zur Tonika | Dauer | XYZ-Anker | Präferenz |
|---|---|---:|---|---:|
| 30001 / JB-H01 | MinMaj7 auf 0, nur ein Akkordfeld | 8 Takte | .20/.30/.30 | 1,8 |
| 30002 / JB-H02 | Min6 auf 0, nur ein Akkordfeld | 8 | .25/.30/.25 | 1,8 |
| 30010 / JB-H10 | Min 0 → Min 5 → Min 0 | 4+2+2 | .30/.35/.25 | 1,3 |
| 30026 / JB-H26 | Min7 0 → Min7 5 | 4+4 | .45/.25/.20 | 0,75 |
| 30036 / JB-H36 | Min 0 → Min 5 → Maj 0 | 4+2+2 | .40/.30/.20 | 1,3 |
| 40034 / JW-H34 | Min 0 → Maj7 8 → Min6 5 → Min 0/Bass 7 → Dom7Sus4 7 → Dom7 7 → Min 0 | 2+1+1+1+1+1+1 | .25/.30/.20 | 1 |
| 40042 / JW-H42 | Min7 0 → Min7 2 → Min7 0 → Maj7 3 → Sus2 10 → Min 0 | 2+2+1+1+1+1 | .35/.30/.25 | 1 |
| 40035 / JW-H35 | Maj 0 ↔ Min 4, danach Min 9 → Min 4 → Maj 5 → Maj 0; teils Slash-Bass | je 1, insgesamt 8 | .50/.25/.15 | 1 |
| 90057 / JG-H057 | Quinte auf 2 → Sus2 auf 2 → Quinte auf 2, Bass jeweils 2 | 2+2+2 | .15/.15/.15 | 1 |
| 90040 / JG-H040 | Min 5 → Min 3 | 2+2 | .30/.35/.20 | 1 |
| 90041 / JG-H041 | Min 5/Bass 5 → Min 3/Bass 6 | 2+2 | .30/.30/.20 | 1 |
| 90042 / JG-H042 | MinAdd9 5 → MinAdd9 3 | 2+2 | .40/.25/.15 | 1 |

Am Ursprung Z=0 sind Barry 30001/30002/30010 zulässig, mit geometrisch-profilierten Gewichten 0,105799 / 0,0959226 / 0,0290675. 30001 gewinnt in 19 von 32 initialen Seeds. Bei 20/20 sind fünf Kandidaten zugelassen: 30002, 30001, 30010, 30036, 30026. Die bisherige Wahl kann trotzdem erhalten bleiben.

Williams hat am Ursprung und bei 10/10 ausschließlich 40034 im Pool; bei 20/20 kommen 40034 und 40042 infrage. **40034 ist keine Ein-Akkord-Vorlage:** sieben Slots, sechs Akkord-/Basszustände, fünf Tonklassensätze. Die Behebung ihrer Ausführungsblockade besitzt daher Vorrang vor einem Katalogausbau.

Goldsmith hat am Ursprung/10/10 nur 90057, bei 20/20 sieben Kandidaten. Das Verhältnis erklärt die frühere wahrgenommene Öffnung beim Weiterfahren. 90057 ist selbst eine bewusste reduzierte Klangfarbenentwicklung ohne Grundtonwechsel; verschiedene Akkordtypen bedeuten hier nicht verschiedene Bassnoten.

## 4. Gemeinsame Ruhezone: tatsächliche Blockade aktiver Steuerung

`TexturePolicy::stillEnter=.10`, `stillExit=.14` gelten unverändert für alle acht Stile. Beim nächsten eingestellten Wechselpunkt tritt die Engine unter 10 % Y in `still` ein. Nach Einstieg aus 0 % verlässt sie diesen Zustand erst bei mindestens 14 %. Kaltstart bei 12 % und Anfahrt von 0 % nach 12 % sind deshalb nicht gleichwertig.

Im Ruhemodus werden die harmonische Zeitleiste gehalten, automatische Phrasenauswahl ausgelassen und `maybeSwitch()` vor der Materialauswahl abgebrochen. **Damit werden auch starke X- und Z-Bewegungen harmonisch blockiert.** Die Auswahlkarten allein zeigen das nicht: Dort sind weitere Vorlagen mathematisch zulässig, werden laufend jedoch nicht übernommen.

Konkreter Produktionsfall: komplette X-Fahrt von 0 bis 100 % bei Y=8 %, Z=0, 64 Takte, drei Seeds. Barry, Williams und Goldsmith erzeugen jeweils **keinen einzigen harmonischen Akkordwechsel**. Sie bleiben im initialen harmonischen Zustand. Ein feines Wechselraster hilft nicht gegen einen vorgelagerten Rücksprung.

Auf der langsamen Diagonale von 0/0 nach 20/20 werden 14 % erst nach etwa 55,2 s erreicht. Die Zustandsbeobachtung meldet das Ende der Ruhezone bei 55,35 s. Lange Reaktionszeiten entstehen hier durch den tatsächlichen Verlauf der Eingabe und die Sperre, nicht durch Rechenlatenz oder einen langsamen Dispatcher.

Die zweite Hälfte des Bereichs 10–20 % ist keine einheitliche weitere Abschaltung. Oberhalb der Ruhezone wirken lokale Anker, Beibehaltung, stationäre Inhalte und lange erste Akkordfelder. Eine einzige globale Erklärung für den gesamten unteren Bereich wäre falsch.

## 5. Tatsächliche Langzeitverläufe und isolierte Rücknahmen

Langsame Diagonale, 64 Takte = 153,6 s, Z=0, nächste-Schlag-Raster. Zunächst 8 Viertelnoten halten, bis Viertelnote 128 nach 20/20 fahren, danach dort bleiben. Median aus Seeds 0/7/23. „Akkordwechsel“ vergleicht Grundton und Typ; reine Registerbewegung wird nicht als neue Harmonie gezählt. „Trägerfarben“ sind tatsächlich klingende LF/KF-Tonklassensätze mit mindestens 150 ms kumulierter Dauer.

| Stil / Diagnose | Unterschiedliche IDs | Materialübernahmen | Akkordwechsel | Anteil erster Slot | Klingende Trägerfarben |
|---|---:|---:|---:|---:|---:|
| Barry, Ist | 5 | 6 | 13 | 81,6 % | 6 |
| Barry, nur Ruhezone aus | 5 | 7 | 13 | 81,6 % | 6 |
| Barry, nur Retention global 1 | 5 | 15 | 14 | **100,0 %** | **4** |
| Barry, breite Öffnung, Retention nur bei Bewegung 1 | 5 | 13 | 15 | **93,8 %** | **5** |
| Williams, Ist | 1 | 0 | 30 | 53,1 % | 5 |
| Williams, nur Ruhezone aus | 1 | 0 | 48 | 25,0 % | 5 |
| Williams, breite Öffnung, Retention nur bei Bewegung 1 | 2 | 3 | 50 | 25,0 % | 9 |
| Goldsmith, Ist | 7 | 11 | 21 | 65,6 % | 7 |
| Goldsmith, nur Ruhezone aus | 6 | 12 | 27 | 46,9 % | 6 |
| Goldsmith, breite Öffnung, Retention nur bei Bewegung 1 | 7 | 15 | 29 | 43,8 % | 5 |

Bei Williams wechselt einer der drei Seeds später doch die ID; „Median null Materialübernahmen“ bedeutet nicht „alle Durchläufe unverändert“. `responding_seeds` in der Auswertung hält diese Unterscheidung fest.

Bei der kleinen reinen X-Bewegung und der X-Vollfahrt auf Y=8 % bleiben alle drei Referenzstile im Ist-Zustand harmonisch stehen. Bei Y=18 % werden auf der X-Vollfahrt dagegen im Median Barry 8, Williams 5 und Goldsmith 10 IDs erreicht. In mittleren Rechteckfahrten steigen sowohl Auswahl- als auch Akkordwechsel weiter an. Die Engine besitzt somit keine generelle fehlende Parameterübermittlung.

Die isolierte Entfernung des Kontinuitätsbonus (`continuityWeight=1` statt 1,12) behebt diese Blockaden nicht. Bei Barry/Williams bleibt das Ergebnis der unteren Diagonale praktisch gleich. Die große Wirkung liegt davor: Ruhezone, Beibehaltungsabbruch und Eigenschaften des zulässigen Materials.

**Folgerung:** Das gemeinsame harmonische Einfrieren ist überflüssig als pauschale Konsequenz geringer Intensität. Die natürliche Stasis einer Ein-Akkord-Vorlage kann erhalten bleiben. Eine flächendeckende Beibehaltungsschwelle von 1 ist hingegen kein musikalisch begründeter Ersatz: Sie kann bei Barry die ohnehin langen Anfangsfelder ständig ablösen, ohne spätere Funktionen zu erschließen. Auch die bewegungsbezogene Öffnung ist allein noch keine Lösung dieses Barry-Falls. Vor einer Umsetzung sind die vorhandenen statischen Präferenzen und tatsächlichen Übergänge zusammen musikalisch zu beurteilen.

## 6. UNRUHE 80–100: direkter Vergleich der Ausführungspfade

### 6.1 Was Neutral bereits besitzt

- `coloredChordType()` in [HarmonyTypes.h](../../../Source/HarmonyTypes.h): ab Z=.45 Min→MinMaj7 und Maj→Maj7; ab .75 Min/MinMaj7→MinMaj9.
- `Generator::rissAvailable()` / `riss()`, [ScoreEngine.h](../../../Source/ScoreEngine.h), Zeile 3234 ff.: ab .8 kurze hohe Halbtonstöße auf KF. Mit Z steigen Wahrscheinlichkeit, Doppelanschlag, Velocity und ein dritter Reibungston. Die rhythmische Lage und Zufallsindizes sind bereits vorhanden.
- `foreignTone()`, Zeile 3209 ff.: vorhandene zusätzliche Fremdtonakzente auf TU.
- `arpeggio()`, um Zeile 4051: vorhandene chromatische Abweichung einzelner Arp-Töne ab höherer Unruhe.
- `allowsPassingHarmony()`, ab Zeile 2321: mögliche funktionale Zwischenharmonik. Das ist keine allgemeine Atonalitätsstrategie.

**Neutral ist keine vollständige atonale Kompositionsgrammatik.** Es ergänzt die tonale Grundlage um konkrete dissonante Ereignisse und Farben. Seine hörbare Eskalation muss trotzdem nicht für jedes neue Profil neu erfunden werden.

### 6.2 Was der pauschale Schutz tatsächlich verhindert

`protectedColoration()` wird nicht ausschließlich beim Erweitern eines Akkordtyps abgefragt:

| Stelle | Wirkung des globalen Schutzes | Einordnung |
|---|---|---|
| `coloredChordType` | Akkordtyp bleibt unverändert | Musikalische Vorlagenbindung |
| `rissAvailable` | Bestehender Riss außerhalb CUSTOM vollständig deaktiviert | Pauschales Ereignisverbot |
| `riss` intern | In CUSTOM nur vorhandene chromatische Nachbarn; dritter Ton ebenfalls nur als Akkordton | Neutral-Extremzelle zu Akkordtonfigur eingeschränkt |
| `foreignTone` | Sofortiger Rücksprung | Pauschales Ereignisverbot |
| Arp-Tonwahl | Chromatischer Ton wird auf einen Akkordton zurückgesetzt | Nachträgliche musikalische Korrektur |
| `allowsPassingHarmony` | Keine automatische Zwischenharmonik | Musikalische Fortschreitungsregel |
| Tupfer-Zusatztöne | Zusätzliche None nur bei bereits autorisiertem Ton | Musikalische Färbungsregel |
| Voicing / Registeranpassung | Erhalt definierter Tonklassen; fehlende Lagen teils auslassen statt ersetzen | Gemischter Bereich: musikalische Strukturbindung und technische Spielbarkeit trennen |
| CUSTOM-Projektion | Gespeichertes Material wird immer `protectedColor` | Zusätzliche implizite Sperre selbst für Neutral-Aufnahmen |

Die Profile umgehen also nicht bloß eine gemeinsame Zufallswahl: **Sie schließen vorhandene Neutral-Ereignisse ausdrücklich aus.** Das ist bei allen sechs benannten Profilen systematisch. Der Dispatcher kann die bereits gesperrten Anfänge nicht wiederherstellen.

Geschützt komponierte Dissonanzen werden nicht generell gelöscht. Herrmann und Morricone können im Ist-Zustand bereits starke Reibungen besitzen. Das Problem ist die fehlende Veränderbarkeit durch UNRUHE, nicht ein universeller Mangel an dissonanten Akkorden.

### 6.3 Gemessene physische Extremereignisse

X/Y=.5/.5, Z=1, 64 Takte, Median drei Seeds. Gezählt sind ausschließlich als Riss/Fremdton markierte physische Note-ons, nicht alle KF-/TU-Noten.

| Stil | Riss Ist | Fremdton Ist | Nur Riss-Startverbot entfernt | Zusätzlich Neutral-Tonzelle freigegeben | Breiter Färbungsschutz entfernt |
|---|---:|---:|---:|---:|---:|
| Neutral | 582 | 52 | 582 | 582 | 582 |
| Barry | 0 | 0 | 600 | 600 | 606 |
| Herrmann | 0 | 0 | 0 | 0 | 0 |
| Williams | 0 | 0 | 0 | 618 | 624 |
| Morricone | 0 | 0 | 168 | 624 | 606 |
| Carpenter / Dark Synth | 0 | 0 | 66 | 588 | 618 |
| Goldsmith | 0 | 0 | 0 | 0 | 0 |
| Pop/Rock | 624 | 32 | 624 | 624 | 624 |

Bei Williams reicht das Entfernen der äußeren Startbedingung nicht: Der innere Schutz findet in den jeweiligen Akkorden keine zulässige Halbtonzelle. Bei Barry gibt es solche Töne häufig bereits. Das sind konkrete materielle Unterschiede innerhalb desselben Ausführungspfads.

Die zusätzliche „Neutral-Tonzelle“-Gegenprobe entfernt ausschließlich die beiden lokalen Akkordtonbeschränkungen des bestehenden Riss. Sie kopiert keine Neutral-Harmonien in andere Profile und setzt keine Katalog-ID. Sie isoliert die zweite Sperre; sie ist keine pauschale musikalische Empfehlung.

Bei breiter Öffnung werden am selben Messpunkt auch 16 Barry-, 64 Williams- und 32 Morricone-Fremdtonnoten erzeugt. Carpenter bleibt im dortigen TU-Pfad trotzdem bei null, weil die sequenzielle Strategie TU exklusiv beansprucht.

Der zeitgewichtete Anteil dissonanter Tonklassenpaare (Intervallklassen 1, 2 und 6, ohne festen ST-Trigger) beträgt im Ist-Zustand an diesem Punkt etwa Neutral 30,8 %, Barry 17,6 %, Herrmann 26,8 %, Williams 15,0 %, Morricone 33,4 %, Carpenter 14,5 %, Goldsmith 24,7 %, Pop/Rock 37,1 %. Diese Werte sind **kein Stil- oder Qualitätsranking** und kein Beweis von Atonalität. Sie zeigen, weshalb absolute Rauheit und wirksame Steuerung getrennt gemessen werden müssen.

### 6.4 Herrmann / Goldsmith: zweite Sperre durch Rollenbesitz

[`layerOwns()`](../../../Source/LayerAdapter.h) beansprucht LF **und KF**, sobald eine passende Layer-Bindung vorhanden ist und Fläche auf Auto/Follow steht. Es wird dort nicht geprüft, ob tatsächlich eine aktuelle KF-Figur erklingt. [`noteOn()`](../../../Source/ScoreEngine.h), Zeile 2738, verwirft alle anderen Emissionen dieser Rolle ohne `layerEmission`.

Nach Freigabe der Neutral-Tonzelle bestehen bei Herrmann im Median **204**, bei Goldsmith **204** Riss-Aufrufe die Tonprüfung. Trotzdem entstehen **null** Riss-MIDI-Noten. Mit breit geöffneten Vorlagen: Herrmann 208 erfolgreiche Tonprüfungen, Goldsmith 204, wiederum null physische Riss-Noten. Normales Routing, keine Benutzerregisterbeschränkung. Die reine Färbungsfreigabe kann diese Zuständigkeitssperre folglich nicht beseitigen.

Hier ist zu unterscheiden:

- **Musikalisch zu breite Reservierung:** Ein Strategiepfad erhält eine ganze MIDI-Rolle für die gesamte Bindung, selbst wenn ein anderer vorhandener musikalischer Anspruch gerade passen würde.
- **Technischer Notenbesitz:** Aktive physische Note, Kanal/Key, Besitzeransprüche, Freigabe und sichere Retrigger-Regeln. Diese Sicherheit muss bleiben.

Eine engere musikalische Zuständigkeit wäre eine Rücknahme des pauschalen Verbots. Ein zusätzlicher Sonderemitter, eine zweite KF-Ausgabe oder eine parallele Notenverwaltung wäre unnötige Kompensation und wird nicht vorgeschlagen. Die passende Priorität gegenüber tatsächlich erklingenden Layer-Figuren muss in einer späteren gezielten Umsetzung geklärt werden.

## 7. CUSTOM und der obere UNRUHE-Bereich

`projectLockedHarmony()` setzt jede gesperrte Projektion auf `protectedColor`, auch wenn das gespielte Neutral-Ausgangsmaterial flexibel war. CUSTOM fixiert seine gespeicherte harmonische Identität und benutzt zusätzlich `customUnrest`; die GUI-Anzeige 80–100 % repräsentiert dessen Bereich 0–100 %. Das ist keine gewöhnliche globale Z-Fahrt von .8 nach 1.

Es wurden echte automatisch gespielte Identitäten an X/Y=.2/.3 und .7/.7, globale Z=.5, aufgenommen und danach mit Extra 0/25/50/75/100 % wiedergegeben. Der bestehende Riss darf bei Extra >0 grundsätzlich starten, muss aber weiterhin benachbarte Akkordtöne finden. Bei unveränderter Harmonie scheitert deshalb der gesamte Extremzuwachs je nach gespeicherter Farbe.

Mediane physische Riss-Noten pro 64 Takte:

| Quelle / Profil | CUSTOM 80 % | 90 % | 100 % | 100 %, impliziter Vorlagenschutz geöffnet |
|---|---:|---:|---:|---:|
| .2/.3 Neutral | 0 | 148 | 378 | 630 |
| .2/.3 Barry | 0 | 136 | 312 | 618 |
| .2/.3 Williams | 0 | 0 | 0 | 642 |
| .2/.3 Carpenter | 0 | 0 | 0 | 612 |
| .7/.7 Neutral | 0 | 0 | 0 | 606 |
| .7/.7 Barry | 0 | 0 | 0 | 624 |
| .7/.7 Williams | 0 | 0 | 0 | 624 |
| .7/.7 Carpenter | 0 | 0 | 0 | 630 |

Herrmann und Goldsmith bleiben bei beiden Quellen auch nach dieser Öffnung im Riss-Pfad bei null. Die eigenständige Layer-Reservierung besteht weiter. Vollständige Tabelle: `UNREST_CUSTOM.csv` / `CUSTOM_OPENING.csv`.

Die Diagnose öffnet ausschließlich die **implizite** Färbung der aktiven CUSTOM-Identität. Der ausdrückliche normale Benutzerschalter HARMONIE HALTEN wird dabei nicht entfernt. Ob die Tonartenbindung eines gehaltenen CUSTOM-Materials künftig einen veränderbaren musikalischen Extrembereich zulässt, ist von seiner gewollten harmonischen Identität zu trennen. Gegenwärtig sind diese Bedeutungen im Schutzflag gekoppelt.

## 8. Breite Rücknahme im kontrollierten Vergleich

Die spätere Grundsatzvorgabe des Anwenders wurde zusätzlich untersucht; sie ersetzt eine Strategie immer weiterer Schutz-Ausnahmen.

| Diagnosevariante | Tatsächliche temporäre Änderung | Erhalten |
|---|---|---|
| `observed` | Nur Zähler und Provenienz | Vollständiges Produktverhalten |
| `open_riss_guard` | Nur äußeres Riss-Schutzverbot entfällt | Innere Tonprüfung, Rollenreservierungen, alle Sicherheitsgrenzen |
| `neutral_riss_cell` | Zusätzlich Riss-interne Akkordtonbeschränkung entfällt | Übrige Färbungsregeln und Zuständigkeiten |
| `templates_open` | Alle temporären Laufzeitvorlagen und Pool-Overrides flexibel | Authored Voicings, explizite Held-Töne/Pedale/Komponenten, physischer Besitz, Kataloginhalt |
| `templates_custom_open` | Zusätzlich aktive CUSTOM-Projektion flexibel | Normales ausdrückliches HARMONIE HALTEN |
| `open-release` | Flexible Vorlagen, Ruhezone aus, Retention **global** 1 | Nur technische/übrige musikalische Regeln; absichtlich grobe Gegenprobe |
| `active_open` | Flexible Vorlagen/CUSTOM, Ruhezone aus, Retention 1 **nur bei vorhandener Benutzerbewegung** | Stationäre autonome Beibehaltung und vorhandene harmonische Eintrittsentscheidung |

Diese Varianten werden außerhalb des Produktquellbaums kompiliert. `no_field_entry` ist als vorbereitete Diagnoseoption vorhanden, wurde hier **nicht** gerendert; dazu wird kein Ergebnis behauptet. Die bereits akzeptierte harmonische Eintrittskorrektur wird nicht pauschal zurückgenommen.

**Wichtiger Vergleichsvorbehalt:** `coloration` ist Bestandteil des bestehenden musikalischen Inhaltshashes. Ein globaler Wechsel auf flexibel ändert dadurch auch die initiale Seed-Zuordnung und kann anderes Material auswählen. Die breite Öffnung misst deshalb das Gesamtverhalten der freigegebenen Interpretation. Die beiden isolierten Riss-Gegenproben behalten diese Kataloghashes bei und belegen unabhängig davon die konkreten Verbote. Breite A/B-Differenzen dürfen nicht vollständig einem einzelnen Akkordtypwechsel zugerechnet werden.

Eine flexible Färbung ersetzt außerdem nicht jeden Akkord beliebig: Die bestehende Funktion verändert aktuell nur Maj, Min und MinMaj7 in den oben genannten Z-Bereichen. Quint-, Sus-, Add- und andere explizite Typen bleiben durch diese Funktion zunächst dieselben Typen. Lokale Voicing-, Pedal- und Mehrkomponentenstrukturen können weiterhin besondere Bindungen besitzen. Ein Wechsel des globalen Flags allein ist deshalb keine vollständige Umsetzung der neuen musikalischen Philosophie.

Die Gegenproben zeigen deutlich mehr nutzbare Steuerwirkung bei mehreren Profilen. Sie beweisen jedoch **nicht**, dass globale Flexibilität überall stilistisch besser klingt. Sie verändern Registeranpassung, automatische Farben, Zwischenharmonik und Ereignisse gleichzeitig. Eingeschränkte Benutzerregister, alle zwölf Transpositionen und die endgültige Abstimmung tatsächlich konkurrierender Layer-Ereignisse sind vor einer späteren Produktfreigabe gezielt zu prüfen. Es wurde keine musikalische Abnahme simuliert.

## 9. Konkrete MIDI-Beispiele

Die Hördateien enthalten vollständig die archivierten MIDI-Ereignisse. Beim Schreiben ins 960-PPQ-SMF entspricht ein Tick 30 Samples; maximale Rundung 15 Samples = 0,3125 ms. Die Rückleseprüfung vergleicht sämtliche MIDI-Ereignisse und prüft die Notenbilanz. Eine neue Note wird nicht nachträglich erfunden.

Beispiele, Seed 0, X/Y=.5/.5, Z=1:

- **Barry, Ist:** kein Riss. Nach breiter Öffnung um 0,30 s KF MIDI **93/94/106**, Velocity **120/120/112**, um 0,45 s derselbe Satz mit **110/110/102**. Das ist die vorhandene hohe Halbtonzelle mit Oktavreibung und Doppelanschlag; keine neu komponierte Barry-Vorlage.
- **Williams, Ist:** kein Riss. Nach Öffnung um 1,80 s KF **86/87/99**, Velocity **120/120/112**, um 1,95 s Wiederholung mit **110/110/102**. Die charakteristische Intervallstruktur stammt aus dem vorhandenen Neutral-Extrempfad.
- **Herrmann:** auch nach Öffnung keine Riss-Noten. In diesem Seed bestehen 184 Aufrufe die Tonprüfung, anschließend blockiert die Layer-Zuständigkeit. Diese negative Gegenprobe ist ausdrücklich Teil der Hörsammlung.
- **Williams unten links:** Hörpaar 06 hält die ID-/Auswahlregeln bei; B entfernt nur die Ruhezone. Bereits vorhandene mehrakkordige Verläufe werden hörbar, ohne zusätzliches Material oder einen neuen Planer.
- **Barry breite Öffnung:** Hörpaar 07 dokumentiert bewusst den unvollständigen Erfolg. Es soll auf Zusammenhang und vollständige Verläufe gehört werden, nicht auf maximale Anschlagszahl.

Die Sequenzen können mit denselben DAW-Instrumenten je A/B-Paar verglichen werden. Die normale Vorschauklang-/DAW-Library-Wirkung wird hier nicht bewertet. Dissonanzanteile, Figurenhäufigkeit und Gate-Auslastung ersetzen den Hörtest nicht.

## 10. Was zurückgenommen werden sollte, was lokal bleibt

| Mechanismus | Empfehlung aus den Gegenproben | Begründung / verbleibende Prüfung |
|---|---|---|
| Flächendeckendes `protectedColor` in Künstlerpools | Als Standard grundsätzlich zurücknehmen; musikalische Präferenzen und konkrete lokale Bindungen trennen | Es sperrt mehrere unabhängige Ausdruckswege zugleich. Keine neuen Profil-Ausnahmelisten bauen. |
| `protectedColor` als pauschales Riss-/Fremdtonverbot | Entfernen bzw. auf wirklich schutzbedürftige aktuelle Struktur begrenzen | Neutral besitzt die gesuchte Funktion bereits. Gültige Register/Mute/Solo/Polyphonie müssen weiter entscheiden. |
| Dauerhafte KF-/TU-Exklusivität einer Strategie | Enger an tatsächlich benötigte musikalische Nutzung binden | Ganze Rollen werden auch außerhalb einer tatsächlich ausgeführten Figur gesperrt. Kein zweiter Emissions-/Ownershippfad. |
| Y-Ruhezone friert die Harmonik insgesamt ein | Pauschales harmonisches Einfrieren zurücknehmen | Ruhige Musik kann harmonisch weitergehen; X-/Z-Benutzereingriffe dürfen bei Y=.08 nicht vollständig wirkungslos sein. |
| Globale Retention als Vorrang vor aktiver Eingabe | Bestehende Bewegungsinformation zur Priorität aktiver Eingabe nutzen; nicht global auf 1 setzen | Die Barry-Gegenprobe zeigt die Nebenwirkung einer undifferenzierten Rücknahme. Keine neue Stabilisierungsschicht. |
| Stationäre Katalogvorlage | Weiterhin möglich, als musikalisches Angebot | Ein Ein-Akkord-Ostinato ist nicht selbst ein Programmfehler. Seine Dominanz im unteren Barry-Pool ist eine Präferenzfrage. |
| Erforderliche Held-Töne, Pedal-Lebensdauer, unabhängige Komponenten | Lokal nachvollziehbar erhalten | Eine konkrete Mehrkomponentenstruktur nicht durch Entfernen einer Stimme verfälschen; gegebenenfalls geeigneteres Material wählen/verlassen. |
| Automatische Erhaltung bei neuer musikalischer Absicht | Kein pauschales Fortsetzungsgebot | Aktive Steuerung muss Material verlassen können. Der bestehende bewusste Benutzer-Hold bleibt eine explizite Entscheidung. |
| Physischer Note-Ownership, Note-offs, Register, Polyphonie, MIDI-Bilanz | Unverändert technisch notwendig | Das ist keine musikalische Einschränkung, die gefahrlos abgeschaltet werden kann. |
| Korrigierter Identitätsneustart / harmonischer Eintritt / Rollen-Wiederaufnahme | Erhalten | Diese nachgewiesenen Fehlerkorrekturen werden durch die Untersuchung nicht widerlegt. |

## 11. Empfohlener nächster zusammenhängender Schritt

**Zunächst vorhandene musikalische Verbote reduzieren, keine zusätzliche musikalische Engine oder neues Extremmaterial entwickeln.** Ein begrenztes Umsetzungspaket sollte die globale Künstler-Färbungssperre als Default zurücknehmen und die daran hängenden Ereignisverbote bereinigen. Unmittelbar dazu gehört die nachgewiesene zu breite KF-/TU-Reservierung: Sonst profitieren Herrmann und Goldsmith trotz freigegebenem Kontext weiterhin nicht. MIDI-Besitz und Instrumentenprüfung bleiben bestehen.

Parallel fachlich trennen, aber separat messen: Das musikalische Einfrieren bei geringer Intensität entfällt als globale Sperre. Vorhandene ruhige Vorlagen und deren Pausen dürfen erhalten bleiben. Aktive XY-/Z-Anforderungen werden gegenüber autonomer Materialbeibehaltung wirksam; der bisherige Bewegungsindikator reicht für diese Entscheidung als Ausgangspunkt. Keine zusätzliche Hysterese, kein kompensierender Fallback-Planer.

Barry benötigt bei der praktischen Bewertung besondere Aufmerksamkeit. Eine bloße höhere Wechselrate verbessert die langen statischen Anfangsfelder nicht. Erst nach Beseitigung der Sperren die bereits vorhandenen Mehrakkordvorlagen und weichen Präferenzen neu beurteilen. Nicht vorsorglich neuen Kataloginhalt schreiben oder bestehende Stasis verbieten. Morricone hat mit höchstem Z-Anker .45 tatsächlich eine beschränkte lyrische Prototypabdeckung; das ist ein gesonderter musikalischer Ausbau, kein Ersatz für die Integrationskorrektur.

Gezielte spätere Abnahme: gleicher Katalog und gleiche Eingaben, tatsächliche MIDI-Ausgabe bei Z=.75/.8/.9/1, Y=.05/.12/.18, alle Stile einschließlich CUSTOM; getrennte Cases für tatsächlich spielende Layer-Figur und freie Rolle, enge Benutzerregister, zwölf Tonarten, Mute/Solo und manuelle Muster. Anschließend direkter musikalischer Hörvergleich. Keine künstliche Sollquote für Aktivität, Dissonanz oder Slot-0-Dauer.

**Dieses Paket ist hier nicht implementiert.** Die Untersuchung liefert die begründete Entscheidungsgrundlage und die Hörvergleiche dafür.

## 12. Technische Sicherung und Reproduktion

- 24 Beobachter-Neutralitätsvergleiche: ursprünglicher gegen instrumentierten Generator, alle acht Stile, Z=0/.8/1, exakt gleiche MIDI-Ereignisse.
- 24 Vergleiche Blockgröße 127/7200: statisch, XY-Diagonale und Z-Fahrt; gleiche Automationszeitpunkte, **maximale Abweichung 0 Samples** in allen geprüften Fällen.
- Alle 16.103 Rohfälle über Archive/CRC gesichert; alle archivierten Produktions-/Diagnosefälle mit ausgeglichener Notenbilanz.
- 16 SMF-Hördateien vollständig rückgelesen; alle Ereignisse entsprechen den Rohdaten nach dokumentierter Tick-Rundung, Notenbilanz korrekt.
- Hashvergleich aller 71 erfassten Source-Header und Git-Diff gegen Produktreferenz: unverändert. Produkt-/Builddateien wurden nicht angefasst.
- Keine erneute vollständige CI-, Windows- oder Sanitizer-Prüfung: Es gibt keine produktive Runtime-Änderung. Die Diagnosekopien sind kein installierbares Plugin und keine Freigabe der Öffnungsvarianten.

Die Skripte und CLI-Aufrufe stehen in [REPRODUCTION.md](field-distribution/REPRODUCTION.md). Vorab komprimierte JSON-Summen enthalten je Fall Parameter, echte Zeitlinie und Rollenwerte; `*_RAW.zip` enthält E/S/D/A/F-Protokolle. Rohdaten, abgeleitete CSV und Beschriftungen bleiben dauerhaft zusammen nachvollziehbar.
