# Musikalische Feldreaktion innerhalb bestehender Wendungen

5. Dezember 2026. Grundlage **ff59b65 / V9**. V11 bleibt zurückgestellt. Produktänderung dieses Auftrags ist ausschließlich der isolierte Cachefix **126155d**. Die zusätzlichen Varianten sind Offline-Machbarkeitsversuche, keine aktivierte Morphingfunktion.

## Ergebnis

Eine hörbare Feldreaktion ohne neue Wendung ist mit vorhandenen Kernfunktionen möglich. Der stärkste begrenzte Beleg ist eine anders besetzte beziehungsweise anders verteilte **aktuelle** Harmonie, die gemeinsame charakteristische Töne physisch liegen lässt. Der vorhandene ChordDisposition-/VoiceLeading-Kern kann dies umsetzen; eine zweite Komposition, eine zusätzliche Uhr und ein globales Neuanschlagen sind dafür nicht erforderlich.

**Damit ist die Aufgabe eines feinfühlig spielbaren ganzen Feldes noch nicht gelöst.** Die vorhandenen Ankergewichte beschreiben zunächst die Passung ganzer Vorlagen. Sie enthalten keine ausdrückliche Bedeutung „welche Stimme verändert sich zwischen diesen Ankern wie?“. Der Versuch liefert eine plausible Interpolationskoordinate und tatsächlich ausgeführte Noten, aber noch keine vollständige musikalische Grammatik für diese Koordinate. Besonders reine X-Bewegungen bleiben mit dem gewählten Ankerpaar unzureichend versorgt.

Eine ungeprüfte Übernahme des Goldsmith-Schichtpfads wäre ebenfalls falsch: Er kann innerhalb derselben Wendung andere Figuren wählen, kann beim Eintritt in deren bereits laufende Phase aber auch eine lange Einsatzpause erzeugen. Das muss vom positiven technischen Nachweis „andere MIDI-Ausgabe bei gleicher ID“ unterschieden werden.

## 1. Isoliert abgeschlossene Cachekorrektur

[`authoredRhythm()`](../../../Source/ScoreEngine.h#L2453) speichert jetzt auch die drei Auswahlargumente X/Y/Z im Cache. Sonstige Auswahl-, Eignungs- und Ausführungsregeln bleiben bestehen. Die Zeitursprünge der Figur werden weder neu gesetzt noch aus der Bewegung abgeleitet. Unveränderte Quellwahl bleibt dieselbe Quellwahl in derselben Phase. Ein neuer geeigneter Rhythmus verwendet seine vorhandenen szenen-/harmoniebezogenen Einsatzpositionen, keinen erfundenen ersten Einsatz am Mauszeitpunkt.

[Isolierte Dokumentation](within-wendung/CACHE_FIX.md), [Vorher/Nachher-Daten](within-wendung/results/CACHE_RESULTS.json), [MIDI-Paar](within-wendung/results/CACHE_MIDI_AB.zip).

118 tatsächliche Produktionsläufe aus der vorigen Untersuchung gegen denselben Ablauf mit Cachefix:

- **115 vollständig gleiche Noten-/CC-Ereignisströme.** Darunter alle sieben anderen Stile, die statischen Barry-Fälle und die hier gemessenen auf 0–20 % begrenzten Bewegungen.
- **Drei geänderte Fälle:** Seed 0/7/23 der alten langsamen 0→35-%-Diagonale. R01 wird nach Erreichen ihrer lokalen Eignung jetzt aktuell gewählt. Ihr erster tatsächlicher Bassanschlag im Unterschied zur alten Ausgabe liegt an **Viertelnote 84**, bisher erst nach der Phrasenaktualisierung bei 96. Bei 100 BPM sind das 7,2 Sekunden früher.
- Die Auswahl wird bereits ungefähr ab 82,75 aktuell; der Anschlag folgt der bestehenden R01-Phase an 84. Keine Neuanschlagsserie beim kontinuierlichen Aktualisieren und kein Start der Figur an jeder neuen XYZ-Probe.
- Die verbleibende geringe Reaktion im geschlossenen unteren Quadrat wird durch diesen Fix nicht verschleiert: Dort ist keine andere passende R-Studie vorhanden.

Alle 118 Läufe sind zusätzlich gegen eine uninstrumentierte Ausführung geprüft; Notenbilanzen geschlossen, die neue Cachewahl stimmt bei allen Barry-Zustandsbeobachtungen mit der frischen Auswahl überein. `BarryRhythmCacheTests` prüft alle Achsen, passende und leere Auswahl, 4/4-Quellen, zwölf Tonarten, unveränderte Identität/Eintritt/Szene/Phase und allokationsfreie Auswahl. Die bestehenden `BarryLowerFieldTests` und `BarryVocabularyTests` bestehen ebenfalls. Der Fix enthält keine neue globale Rasterbehandlung.

## 2. Welche Fähigkeiten innerhalb derselben Wendung schon vorhanden sind

| Eigenschaft | Tatsächlicher vorhandener Mechanismus | Warum dies im unteren Barry-Feld nicht genügt |
|---|---|---|
| Harmonische Färbung | `coloredChordType()` erweitert flexible Dreiklänge/MinMaj7 bei definierten Z-Schwellen; gemeinsame Tonvorräte und quellenbezogene Tonabsichten | Kein allgemeines X-abhängiges Gestalten einer gehaltenen Harmonie; bei Z=0 keine Erweiterung. Schutz konkreter Quellen und autorisierte Tonabsichten bleiben zu beachten. |
| Stimmführung/Akkordlage | `prepareVoicingPlan()`, `padVoicing()`, `leadEntry()`, `realizeChord()` mit vollständigen/reduzierten/offenen Lagen | Der Disposition-Adapter ist produktiv vor allem Pop/Rock zugeordnet. Neue gehaltene Akkordlagen werden nicht als allgemeines XY-Ereignis innerhalb eines unveränderten Slots ausgeführt. |
| Bassführung | Akkord-/Slash-Bass, unabhängige Pedale, vorhandene Bassmuster, melodische Bassplanung, Basssequenzen und Schichtfiguren | Barry setzt die reguläre automatische Wahl unter effektiver Intensität 0,30 auf gehalten; passende lokale Rhythmusquellen fehlen bei Z=0 in 0–20 %. Eine unabhängige Bassfolge darf nicht ohne ihren harmonischen Vertrag kopiert werden. |
| Rhythmusfiguren | Barry-Rhythmuspläne, Williams-Rollenzellen, gemeinsame LayerFigure-/SequenceSource-Verbraucher | Andere Rollenverträge und Eintrittsphasen; ein Nachbar mit geeigneter Gesamtpassung ist nicht automatisch als beliebiger Bestandteil kompatibel. Der Barry-Cachefehler war eine zusätzliche konkrete Sperre. |
| Textur | ChordDisposition, eigenständige LayerUses, Gruppen, LayerCycle, Dichtemasken, vorhandene vollständige Rollenfiguren | Barry hat keinen entsprechenden unteren Schichtkatalog und verwendet seine flächige Auto-Präferenz. Eine vorhandene Fähigkeit wird nicht allein durch einen weiteren Anker aktiv. |
| Rollenaktivität | `levelOn/Off()`, Mute/Solo, `updateScene()` mit Trägheit, Mindestspielzeit und vorhandenen Rollenzuständen | Standard-Schwellen in 0–20 % lassen bei Barry im Wesentlichen Fläche/Bass übrig; Trägheit verwendet zudem Taktanfänge, nicht allgemein das gewählte Schlagraster. |
| Melodische Ausgestaltung | Gemeinsames Motivgedächtnis, Wiederkehr, Varianten, harmonische Realisierung, freie Linien, Antworten | Beide Rollen liegen hier gewöhnlich unter der Aktivierungsschwelle. Eine neue vollständige melodische Idee braucht ein gültiges Fenster; sofortige ungezielte Einzelnoten wären keine Lösung. |

Relevante Dateien: [ScoreEngine.h](../../../Source/ScoreEngine.h), [ChordDisposition.h](../../../Source/ChordDisposition.h), [LayerAdapter.h](../../../Source/LayerAdapter.h), [SequenceAdapter.h](../../../Source/SequenceAdapter.h), [CompositionPolicy.h](../../../Source/CompositionPolicy.h), [HarmonyTypes.h](../../../Source/HarmonyTypes.h).

Das sind wiederverwendbare musikalische Verfahren. Die vorhandenen Barry-Muster und Daten sollen darüber erreichbar werden, ohne für Barry einen zweiten Generator anzulegen. Neue passende Ausgestaltung ist von neuem harmonischem Material zu unterscheiden.

## 3. Goldsmith: wiederverwendbarer Vertrag, aber kein fertiger Crossfade

Zusätzlicher tatsächlicher Kontrollfall: Seed 23, D/100 BPM/4/4, Z0, Sprung 0/0→10/10 an Viertelnote 8. In beiden Läufen bleibt zunächst **90057 / JG-H-057**, „Einsamkeit: leere Quinte mit Sekundfärbung“, ausgewählt. [Rohdaten](within-wendung/results/EXPERIMENT_RAW.zip), `goldsmith-sc0.csv` und `goldsmith-sc4.csv`.

Vor dem Eingriff sind keine speziellen LF-/LB-Figuren ausgewählt; die Fallbackbesetzung klingt. Danach wählt `prepareLayers()` bei unveränderter Harmonie unter anderem:

- LF **91240 / JG-R-024**, 32-Viertel-Periode; ein notierter Einsatz am Periodenanfang.
- LB **92024 / JG-B-024**, 16-Viertel-Periode; ein notierter Einsatz am Periodenanfang mit knapp acht Vierteln Gate.

Auswahl und Eignung hängen unabhängig von der Wendungs-ID von Rollen, Y/Z-Passung, X-Domänen, Harmonie, Register, Instrumentenfähigkeiten und gegebenenfalls Gruppe ab. Das ist der wichtige gemeinsame Ansatz: **Harmonieidentität und ihre konkrete Ausgestaltung sind bereits getrennt.**

Die genauere Ausführung relativiert aber die frühere positive Lesart einer „direkten Reaktion“: An Viertelnote 8 endet der alte LB-Ton **52/E**, und die neue Bassfigur hat ihren nächsten Einsatz erst bei **16**. Der Bass ist dazwischen tatsächlich acht Schläge beziehungsweise 4,8 Sekunden stumm. Ohne Eingriff erklingt E52 weiter beziehungsweise wird regulär neu artikuliert. In der Fläche werden gegenüber Nichtstun ebenfalls andere Fortsetzungen zugelassen oder unterlassen; die frühe MIDI-Abweichung ist kein Beweis einer gelungenen neuen Figur am Eingriffspunkt.

Das ist aus der neu ausgewählten, global phasierenden Figur nachvollziehbar: Ihr vorheriger Einsatz liegt bereits in der Vergangenheit. Ein kaltes Nachspielen dieses unbekannten Präfixes wäre falsch. Für die gewünschte Live-Bedienung genügt aber auch „Quelle reserviert, nächsten vollen Zyklus abwarten“ nicht. In einem künftigen gezielten Übernahmepfad muss eine **neue** vollständige spielbare Einheit am erlaubten Termin beginnen können oder eine andere sofort passende vorhandene Ausgestaltung gewählt werden. Eine bereits laufende passende Einheit soll deshalb nicht neu starten. Die vorhandenen `transitionOrigin`-/Eintrittsentscheidungen der Sequencer sind hierfür ein Prüfpunkt; nicht blind alle Schichten takten oder eine weitere Warteebene hinzufügen.

**Wiederverwenden:** Rollen-/Quellverträge, Eignungsprüfungen, unabhängige Auswahl, tatsächlicher Notenbesitz. **Nicht ungeprüft verallgemeinern:** Quellenbindung, Periodenphase, Gruppenbeibehaltung und Übernahme ohne erreichbaren nächsten Einsatz. In diesem Auftrag keine Goldsmith-Produktänderung.

## 4. Kleine experimentelle Varianten

[Experimentcode](within-wendung/experiment_members.inc), [Auswertung](within-wendung/results/EXPERIMENT_RESULTS.json), [Hörbeispiele](within-wendung/results/WITHIN_WENDUNG_MIDI.zip), [Reproduktion](within-wendung/README.md).

Alle Versuche verwenden den tatsächlichen Generator in einer kopierten Header-Fixture. Weder Katalog, Harmonieauswahl, Akkorddauern, Wendungszeit, Motive, Profile noch Produktions-GUI werden experimentell geändert. Es existiert **eine** Harmonie-/Aufführungszeitlinie. Neue Töne laufen durch die vorhandenen Noten-/Register-/Polyphoniepfade. Es wird keine zweite Komposition gemischt und kein CC- oder Velocity-Crossfade eingeführt.

### E0 – nur korrigierter Cache

Tatsächliche Produktionsreferenz 126155d. Alle bisherigen musikalischen Entscheidungen bleiben bestehen. Das untere Stillstandsproblem bleibt nachweisbar.

### E1 – Annäherung über Besetzung und Lage des aktuellen Akkords

Das vorhandene `realizeChord()` wird im eng begrenzten Barry-Kontext für drei interpretierte Besetzungszustände verwendet: reduziert, ergänzt, vollständig/offen. Terzen, Septimen, Sus-/Add-Identität und andere charakteristische Töne werden als verpflichtende Fakten übergeben. Weder neue Akkordtonklassen noch neue Bassgrundtöne werden erfunden. Nur ein tatsächlich klingender gewöhnlicher Bass darf einen Flächengrundton vertreten. Explizite gebundene Quellstimmen werden aus dem Versuch ausgenommen.

Als begrenzter Test liefern die vorhandenen Gewichte von H01 und H10 die Annäherungskoordinate: `weight(H10)*preference(H10)` relativ zur Summe der beiden Gewichte. Der Wert wird zwischen 0/0 und 20/20 normiert. **Die Zuordnung dieser Koordinate zu reduzierter/offener Besetzung und die Versuchsstufen 0,25/0,65 sind eigene redaktionelle Modellannahmen**, keine in der Forschung nachgewiesenen Barry-Lagen und keine aus den Akkordnamen zwingend folgenden Bedeutungen. Sie sind nicht in Produkt-Policies eingebaut.

Die Bewegung wird am vorhandenen Wechselraster ausgewertet; unveränderte Ziele verursachen keine neue Ausführung. Beim tatsächlichen Besetzungswechsel werden nur nicht mehr benötigte eigene Noten freigegeben und neue eigene Töne hinzugefügt. Überlebende gemeinsame Töne behalten ihren physischen Besitz. Kein Neustart des harmonischen Verlaufs.

**Konkreter Seed-23-Beleg:** E1 startet mit LF **50/65/73** und LB **50**. Die kleine Bewegung auf 5/5 zwischen den Schlägen bei Viertelnote **8,375** erzeugt an **9** genau LF-Note-off **50** und LF-Note-on **57**. **65/F und 73/C♯ bleiben gebunden**, ebenso LB50/D. W-ID **30001**, Slot 0, Akkordtyp und Eintrittszeit bleiben gleich. Die Gesamtbesetzung wird von D–F–C♯ über D-Bass zu D–F–A–C♯ geöffnet. Das ist eine nachvollziehbare tatsächliche musikalische Veränderung, keine andere ID oder bloß andere Velocity.

### E2 – E1 mit vorhandenem Halbe-Bass

Ab der mittleren Versuchsstufe wird für Auto-Bass zusätzlich das bestehende `BassHalf` verwendet. Keine neue Bassfolge; Slash-/Akkordtonwahl bleibt beim ursprünglichen Verbraucher. Rückkehr zum gehaltenen Bass verwendet die bestehende Sustain-Ausgabe ohne neuen Wurf.

Das erzeugt hörbare rhythmische Ausgestaltung, ist aber **kein fertiger Lösungsvorschlag**: Beim versetzten Eingriff an 8,375 übernimmt die Fläche wie in E1 an 9; der Bass hat seine erste neue Artikulation erst an **10**, seinem nächsten regulären Halbe-Einsatz. Der bestehende Rhythmus verliert dadurch nicht seine Phase, erfüllt als alleinige Bassreaktion aber das gewählte Schlagziel nicht. Die Differenz des klingenden Bass-Gates entsteht erst an 11,75; erste Artikulation und klingende Zeit sind getrennte Größen.

Über den 32-Takt-5-%-Fall steigen die LB-Anschläge von sechs auf 61. Das ist **kein Qualitätsnachweis** und für dezentes Underscoring möglicherweise bereits zu viel. Eine pauschale Bassmusterumschaltung wäre ebenso unzureichend wie eine pauschale Erhöhung der Harmonie-Wechselbereitschaft.

## 5. Kausale Ergebnisse und verbliebene Grenzen

Jede Variante hat ihren eigenen Nichtstun-Vergleich mit gleicher Zeitachse und gleichem Seed. E1/E2 beginnen bereits mit anderer Besetzung; diese andere Ausgangslage wird ausdrücklich nicht als Erfolg der späteren Bewegung gezählt.

| Fall, Seed 23 | E0: erste physische Flächenabweichung zu eigenem Nichtstun | E1 | E2 |
|---|---:|---:|---:|
| Sprung 5/5 an Viertelnote 8 | 64, autonom | **8** | **8**, neue Bassartikulation ebenfalls 8 |
| Sprung 5/5 zwischen Schlägen bei 8,375 | 64, autonom | **9** | **9**, neue Bassartikulation erst 10 |
| Langsame Diagonale 0→20 bis 128 | 64, autonom | **37** | **37**, neue Bassartikulation 38 |
| Reine X-Bewegung auf 20/0 an 8 | 32, autonom | ebenfalls 32 | ebenfalls 32 |
| Reine Y-Bewegung auf 0/20 an 8 | 32, autonom | **8** | **8** |

Alle Zeiten sind Viertelnoten ab Transportstart. Beim langsamen Verlauf wird die erste anders besetzte Zielstufe bei ungefähr **4,8/4,8 %** erreicht und am nächsten Schlag 37 ausgeführt. Die Koordinate verändert sich schon davor stetig; die MIDI-Besetzung besitzt aber nur wenige diskrete Zustände. **Das ist keine vollständig kontinuierliche oder bereits ausreichende Lösung für jede kleine Bewegung.**

Die schwache reine X-Reaktion ist durch dieses Ankerpaar erklärbar: H01 und H10 unterscheiden sich vor allem in Y, wenig in X. Blindes Interpolieren vorhandener Auswahlgewichte schafft keine fehlende semantische X-Gestaltung. Auch 5/5 und 10/10 liefern in diesem Versuch dieselbe mittlere Besetzungsstufe. Es wäre falsch, dies mit weiteren Schwellen oder willkürlich besser aussehenden Wechselzahlen zu überdecken.

## 6. Was „musikalischer Crossfade“ hier sinnvoll heißen kann

**Ja, als schrittweise Interpretation kompatibler musikalischer Eigenschaften.** Die Nachbarschaft und die Gewichte können eine Annäherung beschreiben. Der gemeinsame Kern besitzt Verfahren, um aus einer gültigen aktuellen Harmonie andere Besetzungen, Register, Artikulationen oder passende Figuren zu realisieren.

**Nein, als numerisches Mischen ganzer Wendungen oder unabhängiger MIDI-Ausgaben.** Slot-Indizes, Akkordtypen, Slash-Bässe, Polychordkomponenten und Motivintervalle sind keine beliebig interpolierbaren Zahlen. Die Vereinigung zweier Akkordmasken kann unautorisierte Dissonanzen erzeugen. Eine interpolierte Rhythmuswahrscheinlichkeit darf vollständige Zellen nicht zufällig zerstückeln. MIDI-1.0-Tonhöhen und Notenbesetzungen bleiben diskret; ohne zusätzliches Instrumentenprotokoll gibt es keinen bruchlosen Crossfade einzelner bereits gehaltener Töne. Dafür wird hier weder MPE noch ein neuer MIDI-Ausgang vorgeschlagen.

Die kleinste tragfähige Richtung ist deshalb:

1. Die bestehende Bewegung und Deadline als Zeitpunkt einer **hörbaren Ausgestaltungsentscheidung** verwenden; nicht nur als Anlass, eine komplette Wendung erneut zu prüfen.
2. Für kompatible Nachbarspielarten eine kleine ausdrückliche musikalische Bedeutung der Annäherung festlegen. Vorhandene Gewichtung allein genügt nicht. Aktuelle Harmonie und charakteristische Töne bleiben die Faktenbasis; eine neue eindeutige harmonische Absicht darf weiterhin regulär einen Materialwechsel bewirken.
3. Zunächst den E1-Pfad zu vorhandenen Besetzungen/Lagen musikalisch beurteilen und sinnvoll über beide Feldachsen ausrichten. Keine allgemeine Gleichsetzung „wenig Intensität = wenige Akkordtöne“ und keine Konkurrenz zum DICHTE-Regler daraus machen. Der jetzige Stufenversuch ist dafür nur ein Hörbeleg.
4. Figuren erst anbinden, wenn ihre **tatsächlich erste geeignete Artikulation** den erlaubten Termin erfüllt. Bestehende Quellen-/Eintrittsentscheidungen verwenden; keine zusätzliche Stabilisierung oder versteckte Wartezeit. Goldsmith zeigt gerade, warum reine Quellenreservierung nicht reicht.
5. Autonome Phrasenentwicklung getrennt beibehalten. Gleiche gültige musikalische Absicht darf bei gleichem Wurf stabil bleiben; kein Zufallswechsel für jedes Pixel und kein Neuanschlag unveränderter Töne.

Keine allgemeine Morphing-Engine, kein Künstler-Sondergenerator und kein neues Bedienkonzept nötig. Eine gemeinsame kleine Ziel-/Ausführungsanbindung ist konzeptionell vertretbar; das gesamte Vokabular bereits jetzt mit automatisch erfundenen Zwischenbedeutungen zu versehen wäre es nicht.

## 7. Aufwand und Empfehlung

| Variante | Wiederverwendbar | Fehlender/zu klärender Teil | Einordnung |
|---|---|---|---|
| Cachefix | Bestehende Barry-Auswahl/Phase | Keiner im isolierten Fehler | Klein, implementiert und separat gesichert |
| E1 Besetzung/Lage | ChordDisposition, VoiceLeading, Akkordfakten, vorhandener Notenbesitz, Wechselraster | Musikalisch sinnvolle Ziele beider Achsen, klare Kontextzulassung/Default, gezielte Übernahme ohne Neuanschlag | Geringer bis mittlerer begrenzter Aufwand; sinnvollster nächste Hör-/Entscheidungsansatz |
| E2 Bassmuster | Vorhandener `BassHalf`-Verbraucher | Sofort spielbarer Eintritt, angemessene Zurückhaltung, keine neue universelle Intensitäts-Dichte-Kopplung | Codeversuch klein, musikalische Lösung nicht fertig; nicht pauschal übernehmen |
| Goldsmith-Verallgemeinerung | Gemeinsame Figurverträge/Eignung/Auswahl/Ownership | Neue Figur darf nicht nur eine unhörbare vergangene Phase reservieren; stilgerechte Quellzuordnung | Selektive Wiederverwendung sinnvoll, gesamter Adapter als Ersatz für Barry zu weitreichend |
| Vollständiges Harmonien-/Motivmorphing | Einzelne bestehende Verfahren | Explizite harmonische/zeitliche Verträge, Quellintent, längere Einheiten | Umfangreich und für diesen Schritt nicht empfohlen |

**Empfehlung:** Cachefix behalten; E1 als eng begrenzten tatsächlichen Hörbeleg verwenden, aber nicht unverändert aktivieren. Vor einer Produktintegration die Bedeutung der beiden Achsen für wenige vorhandene ruhige Ausgestaltungen klären. E2 und die Goldsmith-Übernahme liefern wichtige Gegenbeispiele und dürfen nicht als fertige Reparatur verkauft werden. Keine neue Barry-Retentionsregel, keine neuen Harmonievorlagen.

## 8. Technischer Prüfstand

- Isolierter Cachefix: gezielter neuer Cachetest sowie BarryLowerField-/BarryVocabulary-Regressionsprüfungen bestanden; 118 Produktionsvergleichsfälle, davon 115 bytegleiche vollständige MIDI-Ströme. Alle verbleibenden Unterschiede konkret erklärt.
- Offline-Varianten: **81 gepaarte Fallauswertungen**, Seeds 0/7/23, statisch, Sprünge, Dreieck, langsame Fahrt und versetzter Eingriff. In sämtlichen Fällen exakt dieselbe beobachtete harmonische ID-/Slot-/Eintrittszeitlinie wie E0 bei gleichem Eingriff. Keine erzwungenen Katalogindizes.
- **54 zusätzliche Kontrollen:** andere sieben Stile und explizite Einstellungen unverändert; zwölf Tonarten mit engem LF-Register; richtige Deadlines für Schlag/Takt/zwei/vier Takte; 512/3600 Samples mit identischen Eingabezeitpunkten, gleiche Ereigniswerte bis auf maximal ein Sample Zeitrundung.
- Sämtliche Notenbilanzen geschlossen; tatsächliche LF-Anschläge gegen die gültige Akkordmaske geprüft. Gemeinsame charakteristische Töne bleiben im konkreten E1-Beispiel physisch gebunden. Die generische Disposition bewahrt verpflichtende Farben und fällt bei ungeeigneter Lage zurück.
- Die 12 Hördateien werden vollständig gegen die tatsächliche Generatorausgabe rückgelesen; CC-Verläufe stammen aus dem bestehenden Ausdruckspfad. Der Cache-Hörvergleich enthält zwei weitere Dateien.

Dies ist keine Windows-/Sanitizer-/Pluginval-Gesamtabnahme und keine neue Studio-One-Abnahme. Kein zusätzlicher Pluginbuild oder Push. Außer dem Cachefix sind keine Versuchsmechanismen im Produkt aktiviert. Musikalische Qualitätsurteile bleiben bis zum Hörtest vorläufig. Release 4.0 und die bisherigen erfolgreichen Korrekturen bleiben unverändert.
