# 01 · Musikwissenschaftlicher Hauptbericht (überarbeitet, Phase 2)

**STROMSCORE-Stilprofil „Shore / Mittelerde“** – Grundlage: die Filmmusik Howard Shores zur Herr-der-Ringe-Trilogie (2001–2003).

## 1 · Stand und Ziel dieser Fassung

Phase 1 hat die kompositorische Grammatik der Trilogie erschlossen: diatonische, modale und chromatisch-mediantische Harmonik, archaische Klangstrukturen, Pedaltöne, eine additive Schichtdramaturgie und die motivische Transformation über lange Zeiträume. Diese Grundkonzeption bleibt erhalten.

Phase 2 macht daraus ein **implementierbares, geprüftes Materialpaket**:

- {{N_MODELLE}} harmonische Modelle (Phase 1: 30) mit eindeutigen Akkordqualitäten, Bässen, Dauern und ausgeschriebenen Voicings,
- {{N_RHYTHMEN}} rhythmische Modelle (Phase 1: 18), getrennt nach 4/4-Material und unabhängigen Zyklen,
- {{N_MOTIVE}} Motivformen (Phase 1: 16) mit Stützharmonik, Endungsvarianten und zwölf Entwicklungsoperatoren,
- {{N_MORPH}} Morphing-Familien (Phase 1: 14), deren Stimmführung aus echten Tonhöhen berechnet ist, dazu Intensitätsleitern, Rhythmus-Morphs und berechnete Nachbarschaften,
- ein neu verteiltes XY-Feld mit weichen Einflussbereichen statt Zonengrenzen,
- ein UNRUHE-Konzept ohne Tempo-Drift und ohne Zwangsaktivierung von Schichten,
- eine automatische Konsistenzprüfung aller Daten (Bericht 10).

Die Kennzeichnung aus Phase 1 bleibt verbindlich:

| Kennzeichen | Bedeutung |
|---|---|
| [BELEGT] | durch Primärquelle oder Fachliteratur gestützt (Quellen-ID Q…) |
| [FAN] | nur durch Fan-Kataloge gestützt; unsicher |
| [ANALYSE] | eigene musiktheoretische Analyse auf Grundlage belegter Merkmale |
| [ABLEITUNG] | freie kompositorische Ableitung für STROMSCORE |
| [VERMUTUNG] | nicht ausreichend belegbar |

**Methodischer Hinweis.** In Phase 2 wurde keine neue Quellenrecherche durchgeführt. Alle Quellenangaben stammen aus der Phase-1-Recherche und wurden nicht erneut eingesehen. Partituren und Audioaufnahmen standen in keiner Phase zur Verfügung; es wird nirgends behauptet, sie analysiert zu haben. Alle Tonhöhenangaben im Material sind Neuschöpfungen auf der Ebene von Progressionsklassen, Intervallgesten und Verfahren – keine Transkriptionen.

## 2 · Kompositorische Leitprinzipien

**Oper statt Baukasten.** [BELEGT] Shore verstand die Trilogie als zusammenhängendes, operngleiches Werk von neun bis zehn Stunden, mit Tolkiens Text als ständiger Arbeitsgrundlage (Q15). Wagners Leitmotivtechnik diente ihm nach eigener Aussage vor allem der Klarheit und Ordnung des Materials (Q13).

**Leitmotive und „Füllmusik“.** [BELEGT] Retter (referiert bei Wulff, Q10) zählt für *The Fellowship of the Ring* rund 140 Minuten Musik in 171 Filmminuten und unterscheidet Motive, Leitmotive und thematisch unprägnante Füllmusiken. [ABLEITUNG] Für Hörspiel-Underscoring ist gerade diese thematisch neutrale Musik die eigentliche Zielgröße: STROMSCORE soll Shore-Grammatik ohne Shore-Themen erzeugen.

**Transformation als Dramaturgie.** [BELEGT] Bribitzer-Stull (Q5, Kap. 1) zeigt am Ring-Material, wie dieselben Bausteine – Halbtonbewegung, Moll-Dreiklänge im Halbtonabstand, fehlende stabile Tonika – im letzten Film verkürzt und nach Dur gewendet werden. Adams beschreibt für den dritten Film ein Zusammenwachsen des Themenkatalogs zu Hybridformen (Q4).

**Schichten statt Synkopen.** [BELEGT] Laut Adams wurde in Moria alles vermieden, was zeitgenössisch klingt, auch eine Überbetonung synkopierter Rhythmen; Spannung entsteht „through layers of sound“ (Q2). [ABLEITUNG] Daraus folgt die wichtigste Implementierungsregel dieses Profils: Intensität wächst additiv (Rollen, Dichte, Register), nicht durch rhythmische Komplexität.

## 3 · Die musikalischen Welten und ihre Abstraktion

| Welt | Belegte Kennzeichen (Auswahl) | Abstrakter Ausdrucksbereich | Regionen im Feld |
|---|---|---|---|
| Auenland / Hobbits | [BELEGT] diatonisch (Rone, Q1); Volksinstrumente, Bordune, offene Quarten/Quinten (Q2); Nostalgie durch Ausdünnung statt Moll | Heimat, Geborgenheit, Nostalgie | L05 Herdfeuer, L09 Aufbruch |
| Gemeinschaft | [BELEGT] additiver Aufbau vom Einzelhorn zum Tutti; kraftlose Fassungen nach Verlusten (Q2) | Aufbruch, Zusammenhalt | L09, L12 |
| Bruchtal | [BELEGT] Arpeggien, Großterz-Oszillation (Q1 Fig. 7); Musik vom Ende einer Zivilisation (Q2, sinngemäß) | Wehmut, Magie | L04 Elbenwehmut |
| Lothlórien | [BELEGT] Hijaz über bordunartigen offenen Harmonien (Q2); Kleinterz-Rotationen, geschichtete Moll-Dreiklänge (Q1) | Mystik, Fremdheit | L02 Fremder Wald |
| Rohan | [BELEGT] dorisch, Moll-Tonika mit Dur-IV (Q1 Fig. 4); 6er-Metrum zwischen Schwung und Klage (Q4); Intervalldehnung (Q4) | Stolz, Klage, Angriff | L07, L11, L12 |
| Gondor | [BELEGT] dorisch/äolisch, ♭VI–♭VII–i, Schluss auf Dur-V (Q1); Niedergang und Aufstieg derselben Melodie durch die Endung (Q4) | Würde, Niedergang, Triumph | L07, L11, L16 |
| Zwerge / Moria | [BELEGT] offene Harmonien, Männerchor, überlagerte Tonalitäten (Q2); [FAN] parallele Quinten, Quinte → Tritonus (Q9) | archaische Würde, Abgrund | L07, L10 |
| Isengart | [BELEGT] Fünferpattern mit Metallakzenten auf 1 und 4 (Q2) | mechanische Bedrohung | L13 Maschine |
| Mordor / Sauron | [BELEGT] Rhaita, Ostinato-Schichten, chromatisch fallende Pyramide (Q4) | Unheil, Krieg | L13, L14 |
| Ringgeister | [BELEGT] enge Sekundsatzweise im Chor (Q4) | nächtliche Bedrohung | L06 |
| Gollum | [BELEGT] Mitleid/Tücke; Thema bewusst verstümmelt (Q14) | Ambivalenz | UNRUHE-Operator O12/U04 |
| Der Eine Ring | [BELEGT] Moll-Dreiklänge mit gemeinsamem Ton (Tarnhelm-Klasse, Q5, Q8); Kreisen ohne Tonika | Verführung, Beklemmung | L01, L06 |
| Natur | [BELEGT] Knabensopran, stufiges Auf und Ab, reine Klangfarben (Q2) | Natur, Reinheit, Hoffnung | L04, L05, L08 |

[ABLEITUNG] Die 16 Regionen des XY-Feldes (07) sind keine Völkerzonen. Sie bündeln Ausdrucksbereiche, und jede Region enthält Modelle verschiedener Harmoniesysteme. So kann eine dunkle Region diatonisch sein ({{IDN:verlassene_kapelle}}) und eine helle chromatisch-mediantisch ({{IDN:triumph_mediante}}).

## 4 · Harmonische Sprache

### 4.1 Belegte Kernbefunde

- **Dreistufenmodell** [BELEGT, Q1]: Hobbits diatonisch, Menschen modal (dorisch/äolisch), Elben chromatisch-mediantisch. Phase 2 übernimmt das Modell als **Repertoire von Mitteln**, nicht als Färbungsachse (siehe 4.3).
- **Pantriadik als Staunen** [BELEGT, Q6 Kap. 5]: Shore schiebt zwischen thematische Abschnitte Ketten reiner Dreiklänge in chromatischer Beziehung. Lehman bezeichnet chromatische Dreiklangsbewegung als „primary agent for connoting astonishment“.
- **Modale Antike und Moll-Plagal** [BELEGT, Q6 Afterword]: Der Schluss der Trilogie verläuft I–♭VII–iiø7–I. Die ♭VII trägt antike und volkstümliche Assoziationen, die Moll-Plagal-Wendung Transzendenz und Bittersüße.
- **Tarnhelm-Klasse** [BELEGT, Q5 Kap. 6, Q8, Q11]: Zwei Moll-Dreiklänge im Großterzabstand mit gemeinsamem Ton stehen für das Unheimliche.
- **Dorische Subdominante** [BELEGT, Q7 über Q12]: Der Schritt von Moll-Tonika zu Dur-IV ist mit Staunen, Zuversicht und Transzendenz assoziiert.
- **Cluster aus der Linie** [BELEGT, Q2, Q4]: Die „Howard Divisi“ spreizt alle Violinen vom Unisono über den Akkord zum Cluster; eine Themenlinie über Pedal wird zur Cluster-Pyramide.

### 4.2 Warum Akkordfolgen so wirken (Affektgrammatik) [ANALYSE]

| Wirkung | Mechanismus | Modelle (Beispiele) |
|---|---|---|
| **archaisch** | Leittonlosigkeit (♭VII statt V, Moll-v), terzlose Quint-/Quartklänge, Parallelbewegung, Bordun. Ohne Leitton fehlt der funktionale Sog; die Musik wirkt älter als die Dur-Moll-Tonalität. | {{ID:versunkene_halle}}, {{ID:quartenturm}}, {{ID:grabgesang}}, {{ID:quintsaeulen}}, {{ID:laendliches_kreisen}} |
| **mystisch** | Mediantik: zwei Dreiklänge teilen einen Ton, die übrigen Stimmen verschieben sich im Halbton. Das Ohr hört Bewegung ohne Funktionsziel. Großterz-Medianten leuchten (Elben), Kleinterz-Achsen befremden (Lórien). | {{ID:kleinterz_rotation}}, {{ID:hexatonischer_zyklus}}, {{ID:ferne_mediante}}, {{ID:sternenlicht}} |
| **melancholisch** | Moll-Plagal (iv in Dur) trübt einen einzelnen Ton; Ausdünnung und Verlangsamung statt Moll. Melancholie entsteht durch Verlust, nicht durch Dunkelheit. | {{ID:erinnerungsdaemmerung}}, {{ID:wehmuetiger_abstieg}}, {{ID:abschiedsglanz}} |
| **heroisch** | Äolische Kadenz ♭VI–♭VII–I und Dur-Erlösung auf demselben Grundton: Der Weg kommt aus dem Moll und endet im Licht, ohne dominantische Formel. | {{ID:dur_erloesung}}, {{ID:aeolische_kroenung}}, {{ID:gefaehrten_sammlung}} |
| **bedrohlich** | Moll-Moll-Paare im Halbton- oder Großterzabstand, Sekundreibung im engen Satz, chromatisch fallende Dreiklangsketten über Pedal, Cluster aus additiven Linien. | {{ID:tarnhelm_daemmer}}, {{ID:halbton_sog}}, {{ID:hammer_wechsel}}, {{ID:pedal_pyramide}}, {{ID:untergang}} |
| **schwebend / mehrdeutig** | Terzlosigkeit, Sus-Klänge, Bass auf der Terz, gleichbleibendes Pedal unter wechselnder Oberstruktur. | {{ID:terzlose_schwebe}}, {{ID:necker_wuerfel}}, {{ID:mondlicht_pedal}} |

### 4.3 Entkopplung von Harmoniesystem und Färbung (Änderung zu Phase 1) [ABLEITUNG]

Phase 1 schlug vor, die X-Achse primär den Systemtyp steuern zu lassen. Phase 2 löst diese Kopplung: Jedes der drei Farbsysteme kommt dunkel, ambivalent und hell vor.

- **diatonisch** reicht von „Verlassene Kapelle“ (natürliches Moll, X 0,27) bis „Kaminglut“ (X 0,96),
- **modal** von „Aschenatem“ (phrygisch, X 0,04) bis „Krönungsglocken“ (lydisch, X 0,94),
- **chromatisch-mediantisch** von „Tarnhelm-Dämmer“ (X 0,14) bis „Triumph-Mediante“ (X 0,96).

Die Färbung entsteht aus Tongeschlecht, Registerlage, Leittonverhalten und Reibungsgrad, nicht aus der Systemzugehörigkeit. Chromatisch-dissonante Modelle bilden einen Spannungsbereich, kein Farbsystem. Helle Dissonanz entsteht deshalb über UNRUHE auf hellen Modellen (09).

### 4.4 Harmonischer Rhythmus [ANALYSE]

In ruhigen Passagen ist Shores harmonischer Rhythmus sehr langsam; Bewegung entsteht durch Arpeggien, Einzelstimmen und Farbtöne über statischer Harmonie (vgl. Q6). Das Material bildet das so ab:

- Modelle bis Y ≈ 0,25 wechseln den Akkord meist alle 2 Takte, ändern aber fast immer pro Feld eine Farbstimme (None, Vorhalt, Terz) – {{IDN:leere_ebene}} etwa wechselt alle 2 Takte zwischen Quintklang, sus2, Quintklang und Moll-add9.
- Mittlere Modelle wechseln pro Takt.
- Dramatische Modelle wechseln halbtaktig. Ausnahme ist die pedalgebundene Maschinenstatik, deren Bewegung aus dem Rhythmus kommt.

## 5 · Stimmführung

[BELEGT/ANALYSE] Die für Shore charakteristischen Übergänge bewegen wenige Stimmen um kleine Schritte. Das ist die Grammatik der Neo-Riemann-Operationen:

- **P** tauscht Dur und Moll über die Terz,
- **L** bewegt den Grundton bzw. die Quinte um einen Halbton,
- **R** bewegt eine Stimme um einen Ganzton.

Rones „Necker-Würfel“ (Q1, Fig. 10) zeigt, wie ein einziger Stimmschritt die tonale Deutung kippen lässt. Pedale halten den Bass fest, während die Oberstruktur wandert (Lórien-Bordun, Gondor-Pedal).

[ABLEITUNG] Für das Musical Morphing ergeben sich daraus vier Werkzeugklassen, die der Morphing-Katalog (08) mit berechneten Beispielen belegt:

1. **Einzelton-Transformationen** (P, L, R; Terz ein/aus; None ↔ Terz),
2. **Pedaltransformationen** (Oberstruktur wandert über liegendem Bass),
3. **Parallelführung** (Quintsäulen, Molltriaden-Ketten),
4. **additive Prozesse** (Linie → Cluster, Cluster → Akkord mit endenden Stimmen).

## 6 · Rhythmische Sprache

**Belegt:**

- [BELEGT] Fünferpattern Isengart mit Akzenten auf 1 und 4 (Q2)
- [BELEGT] 3/4 gegen 5/4 in Balins Grab (Q2)
- [BELEGT] 6er-Metrum für Rohan (Q4)
- [BELEGT] Trauermarsch beim Ritt nach Osgiliath (Q4)
- [BELEGT] Hemiole der großen Trommel bei Lóriens Abschied (Q1)
- [BELEGT] Aleatorik beim Wächter im Wasser (Q2)

**Ableitung für STROMSCORE** [ABLEITUNG]: Das Spielmaterial liegt überwiegend im 4/4-Takt. Phase 2 unterscheidet deshalb streng:

- **4/4-Material** (Raster 16 oder Triolenraster 12) für alle Rollen – darunter auch das 12/8-Gefühl (Rohan, Pastorale), das ohne Taktartwechsel als Triolenraster im 4/4 notiert ist.
- **Unabhängige Zyklen** (5/4, 7/8, 6/4-Hemiole, 3:5-Polymeter, 5/8), die mit eigener Periode über dem 4/4 laufen und nach einer berechneten Zahl von Takten wieder auf die Eins treffen. Ein Fünf-Viertel-Zyklus wird nie auf vier Viertel gekürzt.

Die DAW-Taktart und das Tempo werden nirgends verändert.

## 7 · Melodische und motivische Grammatik

**Intervallprofile.**

- [BELEGT/FAN] Hobbits: Stufen und Pentatonik
- [BELEGT/FAN] Menschen: modale Melodik mit prominentem Sprung; der Quintsprung eröffnet das Gondor-Thema (Q4)
- [BELEGT/FAN] Böses: kleine Sekunden
- [BELEGT/FAN] Zwerge: Quinten

**Langfristige Transformation** [BELEGT, Q4/Q2]:

- Shore deutet Themen über Endungstausch um (Gondor),
- ebenso über Intervalldehnung (Rohan),
- über Reharmonisierung bei gleicher Melodie (Beacons),
- über instrumentalen Aufbau (Gemeinschaft),
- über Fragmentierung (Gollums Mitleid),
- und über eingeengte Fassungen (History-Thema).

[ABLEITUNG] Diese Verfahren sind im Motivkatalog als zwölf Operatoren (O01–O12) mit präzisen Regeln formuliert. Endungstausch und Reharmonisierung sind für mehrere Motive bereits ausgeschrieben und harmonisch geprüft. Die neuen Motive vermeiden die Kopf-Gesten bekannter Themen bewusst. Ein Abgleich mit Originalmelodien war mangels Partituren nicht möglich und wird nicht behauptet.

## 8 · Texturen

Siehe 06. Kernsatz [ABLEITUNG]: Instrumentenunabhängigkeit wird durch Register-, Dichte- und Funktionsregeln gesichert, nicht durch Klangfarben. Eine „Hornlinie“ ist eine Mittellagen-Melodie mit Quart- und Quintsprüngen. Ein „Summchor“ ist eine enge Fläche mit langsamem Wechsel. Ein „Bordun“ ist ein Pedal aus Grundton und Quinte.

## 9 · Ergänzende Werke

- [BELEGT, Q18] Bei *The Rings of Power* stammt nur das Haupttitel-Thema von Shore; der Serien-Score ist von Bear McCreary. Die Serie ist deshalb keine Quelle für dieses Profil.
- [BELEGT, Q19] Die sechssätzige *Lord of the Rings Symphony* fasst rund zwölf Stunden Musik zu etwa zwei Stunden zusammen.
- [VERMUTUNG] Shores Cronenberg-Scores und *Se7en* sind für die UNRUHE-Achse relevant (Cluster, Stasis). Belastbare Analysen dazu wurden nicht ausgewertet.

## 10 · Grenzen

- Keine Partitur- oder Audioanalyse; Fan-Angaben sind als [FAN] markiert.
- Die Klangwirkung der Modelle ist musiktheoretisch begründet, aber nicht vorgehört. Dafür liegen MIDI-Hörproben bei.
- Die Seitenzahlen einzelner Abbildungen in Rone (Q1) sind nicht verifiziert.
- Die Themenzahl in Adams' Buch wird uneinheitlich angegeben (über 50 bzw. über 90 Themen).
