# Musikalischer Materialbestand aller elf Stilprofile

## Bewertungsmaßstab

- **A – Daten vorhanden:** konkrete Tonfolgen/Tonfunktionen, Einsätze, Dauern, Harmonie-/Basskontext oder vollständige Voicings. Ein relativer Bauplan ist vollständig, wenn seine Tonreferenz eindeutig durch den gemeinsamen Harmonieplan aufgelöst wird. Er ist noch keine ausnotierte Instrumentalpartitur.
- **B – derzeit auf andere Rollen projiziert:** derselbe Bauplan hat einen vorhandenen Verbraucher, etwa AR/KF/LB. Das ist keine zusätzliche Piano-/Blechrolle und kein Nachweis natürlicher Auswahl jeder Vorlage.
- **C – Instrumentierungsempfehlung:** „Horn“, „Klavier“, „Tremolo“ oder eine Mischung ist beschrieben, aber die konkrete instrumentale Aufgabenverteilung fehlt.
- **D – tatsächlich fehlend:** insbesondere gemeinsame Piano-Handverträge, blechgruppenspezifische Stimmenzuordnung, Atem-/Artikulationsplanung und sichere sampleabhängige Gesten. Nicht jede solche Lücke benötigt neue Noten; oft fehlt die Zuordnung vorhandener Daten.

Ein Objekt kann A und B gleichzeitig sein: AM-R09 besitzt genaue musikalische Daten und wird heute auf AR/KB verteilt. Eine C-Angabe macht aus einem H-Akkordmodell keinen bereits komponierten Hornsatz. Daten und bisherige Projektion stehen einzeln in [MATERIAL_NACHWEISE.csv](MATERIAL_NACHWEISE.csv). Inventur und natürliche Produktionsbelege der Qualitätsrevision sind bewusst getrennt.

## Konkrete Piano- und Blechkandidaten

### Cinematic Americana – bereits tragfähige Klavierbasis

Quelle: canonical/04_Rhythmischer_Materialkatalog.md sowie daten/rhythmische_modelle.json; aktuelle Projektion data/americana/vocabulary.json. Alle Angaben gelten relativ zum gemeinsamen aktuellen Voicing/Bass, nicht zu einer festgeschriebenen C-Dur-Tastatur.

| Modell | Bereits vorhandener musikalischer Inhalt (A) | Heutige Projektion (B) | Für Piano/Blech noch erforderlich |
|---|---|---|---|
| AM-R08 Einzelne Klaviertöne | fünf Einsätze in 32 Sechzehnteln; A1/A3/A2/oberste Stimme/A2; Velocity 52/46/48/44/42 | AR 121084, Periode 7680 Ticks | Als vollständige sparsame Klaviergeste übernehmen; keine zweite AR-Kopie daneben |
| AM-R09 Klavier-Wiege | acht obere Achtel plus zwei halbe Bassnoten B/Q; gemeinsame Periode 3840 Ticks | AR 121094 und KB 121093; vorbereitete Zwillinge zusätzlich vorhanden | Beide Hände als **ein** Modul wählen, gemeinsamer Ausgang/Polyphonie und unabhängige Note-offs; nicht zwei unabhängig gewählte Hände |
| AM-R10 Klavier-Ballade | obere Akkordanschläge auf Schritt 0/6/10, Dauern 6/2/6; V−/V−/V; Bass B für 16 Schritte | KF 121101, LB 121102 | Ein gemeinsamer Piano-Part aus Bass und Akkordanschlägen; Quellgeometrie und echte Gemeinsamtöne respektieren; keine pauschale Streicherverdopplung |
| AM-R11 Klavierteppich | sechzehn leise Achtel in zwei Takten, veränderte Tonordnung im zweiten Takt | AR 121114, Periode 7680; Zwilling 121614 | Ganze Zweitaktfigur und charakteristische Dynamik erhalten; gelegentlich tragend statt generell zusätzlicher Motor |
| AM-R22 Klavier gegen den Takt | fünf Achtel, eigenständige 5/8-Periode 2400 Ticks, Rückkehr zur 4/4-Eins nach fünf Takten | AR 121224 | Keine taktweise Rücksetzung; Harmonie beim jeweiligen Einsatz auflösen, Gesamtregister vorab prüfen |
| AM-R34 Blechruf | fünf tonale A*/A3-Ereignisse; Dauern bis sechs Sechzehntel, zwei Takte | **Nicht angebunden**; deferred_rhythm_lanes nennt fehlenden quellentreuen ST-Verbraucher | Geeigneter neuer Trumpet-/Horn-Verbraucher kann die ganze Ruflinie übernehmen. Bestehenden festen ST nicht umdeuten. Ein mehrstimmiger Fanfaren-Satz wäre zusätzliche Satzinformation, nicht schon enthalten. |
| AM-R37/R38 Choral | halbe/viertelweise Akkordfelder plus Bass | vorhandene Harmonie-/Bassverbraucher | Geeignete Teilvoicings auf Blech verteilen; kein automatisches dreifaches Tutti |

Die angegebenen Intensitäten/Tempoempfehlungen des Forschungsdokuments sind keine neuen verbindlichen Schalter. Vorhandene Bibliotheken erlauben bereits Piano bei niedriger Intensität. Forschungsvorschläge zu Rubato oder Schwellkurven werden nicht ungeprüft übernommen. Die bestehende AM-ERRATA zur mehrdeutigen T+12-Dezimenangabe bleibt verbindlich; AM-R06 wird nicht zum fingierten linken/rechten Handmodell erklärt.

### X-MAS

**A/B:** XM-R14 Klavier-Arpeggio hat acht konkrete Anschläge (111144, 3840 Ticks), mit Bass-, Quint- und oberen Voicingreferenzen. XM-R31 Choral-Puls besitzt zwei Akkordanschläge und einen gehaltenen Bass (111311/111312). Harfen-Triolen XM-R15 sind exakte ternäre Figuren, aber noch kein Glissando. Die Kerzenlicht-Texturen empfehlen Klavier und eine zurücktretende Bassschicht; das ist C, keine zusätzlich laufende Piano-Engine.

**A, noch nicht B:** XM-R18 Tuba-Tapsen ist vollständig archiviert, aber wegen expliziter zukünftiger Bass-/chromatischer Zielauflösung als ganze KB-Spur zurückgestellt. Ein neuer Low-Brass-Ausgang allein löst diese musikalische Abhängigkeit nicht. Eine vereinfachte Folge nur aus Grundtönen wäre eine neue Vorlage und darf nicht als vollständiger Import ausgegeben werden.

**D:** gemeinsame Piano-LH/RH-Anordnung für Figuren, die bisher nur einen monophonen AR-Verbraucher haben; stilvolle Akkordantworten neben Celesta ohne Doppelbelegung; kurze Tubafiguren mit tatsächlicher Zielharmonie. Festliche Horn-/Trompetenakkorde brauchen abgestimmte Register und Pausen, keine globale „bei Y>… alle Bläser an“-Regel. Die vorhandenen Drumdaten bleiben optional auf Kanal 10.

### Howard Shore P2

**A/B:** 78 vollständige Harmoniemodelle mit Quellvoicings, Bass, halbtaktigen Feldern und längeren Perioden. HS-R11 Hymnenpuls ist ein viermaliger Akkordsatz auf KF (101111); HS-R26 Heldengeste eine vierteilige punktierte Akkordfigur (101261). HS-R16 liefert Harfen-Tupfer. Die Chor-/Hornempfehlungen im Rollenbericht ergänzen diese Daten als C.

**D:** explizite Verteilung der archaischen Choräle auf Hornmittelstimmen, Trompetenspitzen und tiefe Blöcke; nicht neue Harmonie. Der Drumanteil von HS-R26 ist im Layervertrag zurückgestellt und wird nicht durch einen neuen Bläserkanal automatisch aktiviert. Die zwei zurückgestellten H64/H66 werden nicht unter dem Etikett „Grand Brass“ vereinfacht.

Die Forschungsnotiz zum Tremolo schlägt teils 32tel-Repetitionen und eine Dynamikwelle vor. Für **aufgenommenes High-Strings-Tremolo** ist das keine angemessene Pflichtimplementierung: gehaltenes harmonisches Material und passende Aufnahme wählen; echte Repetitionszellen behalten eine eigene musikalische Bedeutung. Das recherchierte gläserne Portamento ist ebenso wenig automatisch ein Harfen-Gliss-FX-Patch.

## Profilübergreifender Abgleich

| Stil / aktueller Datenpfad | Bereits nutzbar (A/B) | Nur Instrumentierung/Übertragung (C) | Hauptlücke (D) und sinnvolle erste Farbe |
|---|---|---|---|
| **Neutral, ID 0** | generativer Akkordsatz, sparsame/offene Voicings, Bass, freie Linien, rhythmische Figuren; 48 ursprüngliche Score-Wendungen als Katalogbasis | Piano oder Horn statt bisheriger LF/AR möglich, aber keine eigene kanonische Piano-/Brass-Bibliothek | Gemeinsame, einfache Piano-Akkord-/Bassübernahme und ergänzende Hornmittelstimme; keine erfundene Künstlerhandschrift |
| **John Barry, ID 1** | 46 kanonische H-Vorlagen, davon 45 zusätzliche Katalogobjekte neben einer Wiederverwendung; JB-R- und JB-M-Vokabular. JB-M12 Fanfarenruf/JB-M19 Hornruf Dur sind konkrete kurze Motivquellen; JB-R15 enthält echte Repetition | Warme Hörner, Klavier, Flöte/Harfe aus Stilprofil; ein Moll-Major7/add9 ist noch kein Hornsatz | Ruhige Klavierakkorde/Einzeltöne, wenige Hornmittelstimmen und langsame Choräle. Lange Flächen/Pedale als Präferenz, nicht erneute stilistische Sperre |
| **Bernard Herrmann, ID 2** | HE-Klangobjekte, getrennte harmonische Komponenten/Pedale, obsessive Zellen und Ereignisfelder. HE-R09 Tubaostinato ist als Figur 80090 vorhanden | Blechmauer, Harfen-/Holzfarben, Tremolo: Forschung beschreibt Orchestrierung; HE-H61/H79 bleiben zunächst Forschungsbeispiele mit eigenem Importstatus | Mehrere komponierte harmonische Komponenten auf getrennte Blechgruppen, seltene tiefe Gesten und Tremolo als Alternative. Keine automatische Harmonisierung autorisierter Dissonanzen |
| **John Williams, ID 3** | u.a. JW-H01/H49/H56/H58/H62; vorhandene Oktatonik; 32 aktivierte von 48 geprüften Motivdatensätzen, z.B. JW-M05/M19/M43. JW-R10-Fanfarenauftakt/JW-R14-Harfen-Celesta/JW-R46-Choral sind Forschungsbaupläne | Hoth-Tiefklavier, Hörner und Trompeten sind belegte Klang-/Funktionsbezüge, nicht alles eigenständige importierte Parts | Horn-/Trompeten-Aufgabenteilung und Tieflagen-Piano. JW-M04 ist im aktuellen Datenpfad deaktiviert (exakte Cq-Harmonie), JW-M41 wegen zehn Noten; nicht als bereits spielbare Fanfarenvorlagen zählen. Keine neue Langphrasenengine nur für Blech |
| **Ennio Morricone, ID 4** | vollständige add9-/Dur-Moll-Verläufe und verbindlich gehaltene Oberstimmen; EM-R015/039 und R032 liefern konkrete rhythmische Forschungsrezepte | lyrisches Piano, Chor, isolierte Bläser und Mischfarben aus Forschung | Aus bestehender Übergangsgrammatik einen ruhigen Piano-Part mit tatsächlicher Oberstimmenbindung machen; keine bekannten Lolita-Themen nachbauen. EM-M048 ist eine vollständige lange Forschungsphrase, kein Beweis aktueller acht-Noten-Motivfähigkeit. EM-B036 Tremolo-Bass meint Repetitionen, nicht automatisch Streichertremolo |
| **Dark Synth, ID 5 / intern johnCarpenter** | Carpenter-Sequenzen und Dark-Synth-Zusatzmaterial, unabhängige Perioden, Basssequenzen, AR/GS, Ereignisse; JC-M023 als Forschungs-Klavierzelle | dieselben abstrakten Verfahren können auf akustischem Piano oder Holz gespielt werden | Mechanische Piano-/Blechzellen als optionale Träger mit unveränderter Phasenidentität. Keine erzwungene Orchestralisierung und kein zwölftes „Carpenter“-Profil: vorhandene ID 5 bleibt dieselbe Stilfamilie |
| **Jerry Goldsmith, ID 6** | JG-H-065 vierstimmiger modaler Choral, rhythmische Schichtgruppen, Sequenzen und lange Lead-Ereignisfiguren; JG-M-017 ist als Lead 95017 angebunden | Reihenklavier JG-Q-003 ist ein konkreter Forschungsbezug, aber nicht als gleichnamige Sequenz in data/goldsmith/vocabulary.json importiert. Patton-Echo ist nicht schon ein Trumpet-Samplevertrag | Aufgabenteilung von Choral, tiefer Gewichtsschicht und separat artikuliertem Ruf; keine unabhängigen neuen Zufallsrhythmen. Reihenostinato erst bei lokal gültigem Tonfunktions-/Periodenvertrag übertragen |
| **80s Pop-Rock, ID 7** | 39 Katalogwendungen, Hooks, Bass-/Rhythmusfiguren, Motivwiederkehr und melodische Rollen | Synth-/Gitarrenassoziation ist keine verpflichtende DAW-Instrumentierung | Bestehende Broken-Chord-/Akkordimpulse auf Piano und wenige Horn-/Trumpet-Antworten; vollständige Hookrhythmik erhalten, kein zusätzliches permanentes Lead |
| **Howard Shore, ID 8** | siehe oben; 78 H, 27 HM-/GS-Motivformen, 18 spezielle Morphbeziehungen | Hornchoral, Summchor, Mischfarben | gemeinsamer Blech-/Piano-Verbraucher, keine weitere P2-Materialmenge als Ersatz für Orchestrierung |
| **X-MAS, ID 9** | siehe oben; 50 H, konkrete Klavier-/Celesta-/Choralrezepte und optionale Drums | Solohorn, Tuba/Fagott, Glocken, Kinder-/Knabenchor | leises Piano als tragender Begleiter, festliche kurze Blechgesten; Tuba-Zielauflösung separat |
| **Cinematic Americana, ID 11** | siehe oben; 71 H, vollständige Piano-Module und vorbereitete Zwillinge | intim bis hymnisch, Solo-Horn/-Trumpet empfohlen | LH/RH aus einem Modul, warmes Teilvoicing und einzeln eingeführte Blechfarbe statt vier paralleler Akkordkopien |

**CUSTOM ist kein zwölftes Stilprofil.** Es ist das gespeicherte persönliche Spielfeld (ID 10) und muss die Herkunft mehrerer dieser Stile mit denselben musikalischen Verträgen behalten. Die Inventur richtet sich nach den tatsächlichen IDs, nicht nach der sichtbaren Menüsortierung.

## Bereits mit den vorhandenen Ausgängen erschließbare Farben

- **Chor:** LF mit gehaltenem mehrstimmigem Material, gegebenenfalls KF für syllabische Impulse. Instrumentenspezifische Silben-/Vokalwechsel sind nicht vorhanden; kein zusätzlicher Chor-Ausgang nötig, solange Streicher/Chor nicht unabhängig gleichzeitig gebraucht werden.
- **Celesta/Glockenspiel:** AR/TU mit vorhandenen Akkordton-/Tupferzellen. Keine separate neue Kompositionsrolle für jedes Stabspiel. Dämpfungszeiten/Polyphonie sind zu prüfen.
- **Solo-Holz/Blech:** HM oder GS, wenn monophone Linie und echter Legato-Vertrag passen. Hauptmelodie bleibt optional; neue Begleitfarben dürfen nicht von ihrer Aktivierung abhängen.
- **Pizzicato/Con Sordino:** feste alternative Patches für KF/LF oder KB/LB. Das ist zuerst Instrumentenkonfiguration. Eine unabhängige Pizzicato-Textur neben gehaltenen Streichern ist bereits teilweise durch getrennte Ausgänge möglich.
- **Tremolo:** LF könnte bereits aufgenommenes Tremolo spielen, ersetzt dann aber den bisherigen Klang. Eine gezielte zeitweise Übernahme neben normalen Streichern braucht Koordination und ggf. zusätzlichen Träger.
- **Harfenarpeggio:** AR; **echtes Glissando** dagegen braucht zusätzlich Richtung, Zeitspanne, Start/Ziel und passenden Harfen-Tonvorrat. Ein Arpeggio ist nicht schon deshalb Glissando, weil eine Harfe es spielt.

## Reicht das Material für einen ersten Ausbau?

**Ja, für begrenztes Piano und einfache, kontrollierte Blechbeiträge.** Die bestehenden Quellvoicings, Rhythmuszellen und Melodiefragmente reichen aus, wenn sie als zusammengehörige Module umgesetzt werden. Für eine erste Klavier-Wiege muss niemand erneut ein vollständiges Americana-Stilprofil recherchieren.

**Nein, für beliebige automatisch instrumentierte orchestrale Sätze.** Es fehlen häufig: welche Stimmen zwingend in Horn/Trumpet/Low Brass liegen, Atem-/Übernahmefenster, erlaubte Verdopplungen einschließlich gesampelter Unteroktaven, dynamische Artikulationswechsel, Konfliktregeln für zwei Hände und die Zulässigkeit eines Gliss-Samples. Diese Informationen werden im [gezielten Folgeauftrag](CLAUDE_FOLGEAUFTRAEGE.md) auf wenige vorhandene Modelle bezogen erfragt. Reine Harmoniedaten bleiben wiederverwendbar, aber werden nicht als fertiger Instrumentalsatz etikettiert.
