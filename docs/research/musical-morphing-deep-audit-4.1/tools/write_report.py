from pathlib import Path
import json,collections,csv
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/musical-morphing-deep-audit-4.1';inv=json.load(open(D/'evidence/INVENTORY.json'));summ=json.load(open(D/'evidence/SUMMARY.json'));metrics=json.load(open(D/'evidence/PRODUCTION_METRICS.json'));usage=json.load(open(D/'evidence/RELATION_USAGE.json'));relations=json.load(open(D/'evidence/RELATIONS.json'));names=['Neutral','John Barry','Bernard Herrmann','John Williams','Ennio Morricone','Dark Synth','Jerry Goldsmith','POP/ROCK','Howard Shore','X-MAS','CUSTOM','Cinematic Americana'];symbols=['neutral','johnBarry','bernardHerrmann','johnWilliams','ennioMorricone','johnCarpenter','jerryGoldsmith','popRock80s','howardShore','xmas',None,'americana']
s='''# STROMSCORE 4.1 – Musical Morphing Deep Audit

## Ergebnis

Das datenbasierte Morphing ist nicht nur im Katalog vorhanden: Im normalen automatischen Prozessorpfad werden **alle 113 nichtregulären Beziehungen aus 72 Familien** erreicht. Die 114. Beziehung ist ausdrücklich ein regulärer Übergang. Der geprüfte Barry-Farbgang und die Bassentwicklung funktionieren auch bei UNRUHE 0; reale gemeinsame MIDI-Töne bleiben liegen. CUSTOM kann die tatsächlichen gespeicherten Farbstimmen vorbereiten und übernehmen, ohne zwei Kompositionen zu überlagern.

Die Prüfung findet dennoch konkrete Grenzen: Nicht jede geometrisch aktive Beziehung setzt ihre vorgesehenen Figuren um. Insbesondere kollidieren einzelne vorbereitete Shore-Bündel mit den aktuellen Dauerverträgen ihrer Rollen. Außerdem lässt sich beim Eintritt in eine ältere Barry-Bassfamilie eine Neuverankerung der Harmoniephase trotz gleichbleibender Wendungs-ID nachweisen. Die bloße Statistik „Morphing aktiv“ würde beides übersehen.

**Keine Produktänderung.** Runtime a2358685, Produktbranch e23ce2fb und Goldreferenz 600748d bleiben unverändert. Kein Plugin-Build, keine GUI-Änderung, keine neuen Materialien, keine neue Zeitverwaltung, keine neue Sperre und keine Änderung der Materialverteilung. Orchestral Colours bleibt archiviert.

## 1. Methode und Aussagekraft

**220 tatsächliche Produktionsverläufe** mit elf Stilen und CUSTOM. Jeder Verlauf wurde sowohl mit der eingefrorenen Release-Prozessorimplementierung als auch mit einer isolierten Diagnosekopie ausgeführt. Die vollständigen geordneten MIDI-/CC-CSV-Dateien stimmen in allen 220 Paaren bytegenau überein; nicht nur Note-on-Zahlen oder Digests. Weitere fokussierte Wiederholungen lesen harmonische Slots, Quellen und physische Claims aus und prüfen erneut dieselben geordneten Bytes.

Keine erzwungenen Katalogindizes. Die Steuerung erfolgt über dieselben Parameter wie beim normalen Spiel: Stil, XY, UNRUHE, manuelle Spielweisen, Follow, Harmonie halten. Die Diagnose beobachtet nach dem Callback; sie greift weder in Planung noch Ownership ein. Datenbasierte Ankerfahrten verwenden bewusst bekannte Nachbarschaften, bleiben aber normale automatische Eingaben. Sie sind keine Aussage, dass jede Beziehung auf jeder beliebigen Fahrt häufig auftreten müsse.

Prüfwege:

- Je Stil langsame horizontale, vertikale und diagonale Hin-/Rückwege; schnelle Richtungswechsel, abrupte Sprünge, Rückkehr und längeres Halten; eigener UNRUHE-Weg 0→100→0.
- 114 zusätzliche Wege entlang der Katalogbeziehungen; ergänzend fünf Wege entlang der tatsächlich abweichenden **Profilansicht** (insbesondere V9-Barry). Ursprüngliche Katalog- und wirksame Profilanker sind getrennt archiviert.
- Drei unveränderte gespeicherte CUSTOM-Felder, jeweils mit normalem/JAM-Kontrollflag, freien Fahrten und Fahrten entlang ihrer tatsächlichen Positionen. Zusätzlich dieselbe gespeicherte Farbbeziehung vorbereitet/unvorbereitet als A/B-Kontrolle.
- Lange statische Verläufe für Barry, Herrmann, Williams, Goldsmith, Shore, X-MAS und Americana; manuelle/Follow-/Melodie-/Harmonie-halten-Kontrollen für Barry; 3/4, 3/8, 5/8 und 7/8 als gezielte Nicht-4/4-Kontrolle.

Standard: 48 kHz, 128 Samples, 100 BPM, D, 4/4, Seed 23, Dichte 100 %, Melodie/Motive und CC an, Aufbau/Fahrt/begrenzte Szene aus. Alle konkreten Einstellungen und Dauern stehen in `CASES.json` und `recordings/*/input.json`. Die in den Werkzeugen verwendete Einheit `bars` bezeichnet bei Nicht-4/4-Kontrollen weiterhin Vier-Viertel-Zeitspannen; maßgeblich sind dort die protokollierten PPQ-Viertelpositionen und Host-Taktarten.

Die Auswertung umfasst **82.900 Note-ons**, keine hängenden Noten und keine unzugeordneten Note-offs. Das beweist MIDI-Sicherheit dieser Verläufe, **nicht automatisch musikalisch gute Übergänge**. Zusätzlich werden reale Gateverläufe, Handover-Ereignisse, Quellübernahme, Harmoniephase, Motividentität und CC betrachtet. 19 Null-Gates bleiben sichtbar; Bewertung unten. Die Produkt-Runtime wurde nicht zur Schönung dieser Statistik verändert.

Die 16 MIDI-Hörbelege stammen aus dieser echten Ausgabe. Die CSVs bleiben samplegenau; die 960-PPQ-Hördateien runden höchstens um einen halben Tick. Ohne die tatsächlichen externen Patches und akustische Anwenderprüfung ist dies keine neue Hörabnahme.

Die Diagnose-/Morphing-Laufzeiten werden nicht als Performancewerte verwendet. Die uninstrumentierten Deadline-Messungen und deren Ausreißer sind im separaten [Performancebericht](https://github.com/StromschlagProductions/Stromscore-vst/blob/research/musical-painter-4.1-performance-deep/docs/research/performance-deep-audit-4.1/PERFORMANCE_DEEP_AUDIT.md) dokumentiert.

## 2. Bestehende Architektur und vollständiges Inventar

Eine gemeinsame harmonische Projektion, vorhandener 960-PPQ-Dispatcher, vorhandene Performer und physische Notenbesitzer. Die Daten in `data/harmony/transitions.json` werden validiert und in statische Runtimebeschreibungen überführt. Musical Morphing bedeutet hier musikalisch koordinierte, diskrete Ton-/Figurenänderungen innerhalb dieser einen Aufführung – kein Lautstärke-Crossfade zweier unabhängig laufender Engines.

| Operation | Familien | Beziehungen | Tatsächliche Funktion |
|---|---:|---:|---|
| colour_voice | 7 | 7 | Gemeinsamtöne und autorisierte Farbstimme, gegebenenfalls nur in bestimmten Akkordslots |
| articulation | 1 | 1 | Gehaltenes Bassfundament → metrische Zellen mit Eintrittsartikulation |
| texture | 6 | 32 | Bestehende AUTO-Fläche/Bass/Arp und gegebenenfalls Barry-Rhythmik |
| sequence_texture | 3 | 9 | Bestehende eigenständige Sequencerfiguren mit vollständigem Zyklus und Phasenbezug |
| layer_texture | 55 | 64 | Koordinierte Quellen bzw. Gruppen innerhalb derselben Harmonie |
| regular | 1 | 1 | Bewusst regulärer harmonischer Eintritt, kein zusätzlicher Zwischenzustand |

Alle 73 bestehenden Familien sind **für 4/4 beschrieben**. Das bedeutet nicht, dass die Engine in anderen Taktarten stumm bleibt; dort wird der normale musikalische Pfad verwendet. Die neuen 3/4-/3/8-/5/8-/7/8-Barry-Kontrollen erzeugen 50/83/72/51 Note-ons ohne aktive Morphing-Korridore. Dies ist eine Abdeckungsgrenze der Übergangsdaten, kein Fehler der gemeinsamen Tick-Zeitbasis.

### 2.1 Elf Stile und CUSTOM im Produktionsbetrieb

| Stil | definierte Beziehungen | erreichte Morphing-Beziehungen | Verläufe | tatsächliche Note-ons | gehaltene LF-/LB-Claims an beobachteten Übergängen* |
|---|---:|---:|---:|---:|---:|
'''
for st,name in enumerate(names):
 a=summ['by_style'][str(st)];decl=inv['by_profile'].get(symbols[st],0)if symbols[st]else'vorbereitet je Feld';s+=f"| {name} | {decl} | {len(a['relations'])if st!=10 else'gesondert, siehe CUSTOM'} | {a['cases']} | {a['notes']} | {a['holds']} |\n"
s+='''
Die letzte Spalte zählt Beobachtungen physisch länger als den Übergangsblock klingender Claims, keine Zahl einzigartiger Kompositionen und keine Klangqualitätsquote. Ein gehaltenes Pedal und ein echter harmonischer Gemeinsamton werden bei konkreten Beispielen getrennt bewertet.

Damit fehlen nicht einfach ganze Stilprofile im Morphingpfad. Die Beziehungen unterscheiden sich aber deutlich: Barry/Morricone besitzen explizite harmonische Farbbeziehungen, Dark Synth verwendet Sequencer, Goldsmith/Herrmann/Shore/X-MAS/Americana überwiegend den Schichtpfad. Eine pauschal identische Morphing-Regel würde diese Unterschiede zerstören.

### 2.2 Aktivität ist nicht gleich Ausführung

`RELATION_USAGE.json` unterscheidet geometrisch aktive Korridore, Zustände, tatsächlich zugewiesene/admittierte Quellen, Gruppen und physische klingende Claims. Im Audit finden sich tatsächliche explizite Sequencerquellen für alle neun Sequence-Beziehungen. Bei 63 der 64 Layer-Beziehungen wird eine vorgesehene Quelle **oder** eine vorgesehene Gruppe mit tatsächlich klingendem Layer-Claim beobachtet. Herrmann benennt überwiegend Gruppen statt einzelner Source-IDs; ein leeres Quellenarray ist dort ausdrücklich kein stummer Übergang.

Beispiel Herrmann HE-H51→HE-H53 bei UNRUHE 0: q0 Gruppe 54 mit LF-Quelle 80540, q11 Gruppe 16 mit 80160, q14 Gruppe 2 mit KF-Quelle 80020. Die Quelle und die MIDI-Claims ändern sich tatsächlich. Das Bassfundament bleibt als separater harmonischer Anker geführt. Diese Form des Morphings wird von einer Auswertung nur expliziter Source-IDs fälschlich als ungenutzt gezählt.

**Ausnahme Shore MF22:** Der Korridor wird erreicht, die vorgesehenen Quellen HS-R11/HS-R26 nicht. Die konkrete Ursache ist in Abschnitt 5 nachgewiesen. Die zurückgreifenden nativen Figuren bleiben hörbar; das bedeutet weder eine Totalblockade des Profils noch erfolgreiche Ausführung des angekündigten Bündels.

## 3. Konkrete musikalische Ereignisfolgen

Alle Positionen `q` sind Viertelnoten seit Start, keine Taktzahlen. Tonbezeichnung nach MIDI 0=C−2; zur Eindeutigkeit stehen auch absolute MIDI-Noten dabei.

### 3.1 Barry: wirkliche Gemeinsamtöne und chromatische Farbe, UNRUHE 0

Datei **01-Barry-Farbstimme.mid**, Fall `effective-minor_colour_reference`.

Weg: zunächst (X=.08/Y=.03), ab q8 nach (.24/.10), dort halten und zurück. Wirksame V9-Anker; nicht die älteren Katalogkoordinaten .20/.30.

| q | tatsächlich ausgegebene Änderung | Harmonie |
|---:|---|---|
| 0 | LF D2(50), A2(57), F3(65), C♯4(73); LB D2(50) | Dm(maj7), JB-H01 |
| 10 | C♯4 aus, C4(72) an; D/A/F ohne Neuanschlag | Dm7, autorisierter Zwischenklang innerhalb derselben Wendung |
| 15 | C4 aus, H3(71) an; dieselben drei Gemeinsamtöne liegen weiter | Dm6, JB-H02 |
| 26 | H3 aus, C4 an | Rückweg über Dm7 |
| 31 | C4 aus, C♯4 an | Rückkehr zur ersten Farbe |

D2/A2/F3 erklingen in dieser Aufnahme tatsächlich **von q0 bis q64 ohne Note-off oder Neuanschlag**. Nur die geführte Farbe wird artikuliert. Der LB erhält zusätzlich seinen bestehenden 32-Viertel-Neuanschlag; das ist keine globale pauschale Bindung aller Rollen. Die Harmoniephase bleibt 0. Es entstehen keine Instrumentenlücken und keine zweite Harmonie.

![Barry: reale gemeinsame Noten und CC](figures/BARRY_COLOUR.svg)

Das ist musikalisch mehr als ein ID-Wechsel: Die triadische Identität trägt, während große Septime, kleine Septime und Sexte unterschiedliche emotionale Färbungen liefern. Eine künstliche Verdichtung oder neue Einsatzwahrscheinlichkeit ist dafür nicht nötig.

### 3.2 Barry: geordnete Bassentwicklung und Eintritt

Datei **02-Barry-Bassentwicklung.mid**, Fall `effective-tonic_motion_reference`, Weg (.24/.10)→(.35/.45), UNRUHE 0.

LB D2(50) beginnt q0 und liegt bis q11. Am Eintritt q11 wird D2 neu artikuliert; q12 folgt ein zweivierteliges Feld, ab q14 die Halbenzelle mit 1,75 Vierteln Gate und 0,25 Viertel Atemraum. Die folgenden Anschläge liegen q16/q18/q20/q22/q24. Am harmonischen Slotwechsel q16 wird B♭1(46) statt D2 verwendet. Beim Rückweg wird das Feld wieder länger; q28 liegt D2 bis q32. Dieselbe Entwicklung erfolgt in der zweiten Hälfte erneut.

Die acht gemessenen gleichzeitigen Bass-Off/On-Paare an Übergangsblöcken sind hier **beabsichtigte Artikulationen**. Ihre globale Entfernung würde genau die musikalisch abgenommene rhythmische Wirkung zerstören. LF bleibt durchgängig; AR kommt passend zur Entwicklung hinzu (50 tatsächliche AR-Anschläge im gesamten Verlauf), ohne allgemeine Pflicht zu kontinuierlichem Arpeggio.

![Barry: reale Basszellen und CC](figures/BARRY_BASS.svg)

### 3.3 Dark Synth: eine Figur darf ihre eigene Phase behalten

Fall `s5-diagonal`: KB-Quelle 2011 besitzt bei q7 Ursprung 6720 Ticks. Bei q9 wechselt die Harmonie von 61034 zu 61028; Quelle **und Ursprung** bleiben identisch. Hier wird nicht bloß dieselbe Source-ID neu gestartet. Im Verlauf bleiben an 17 beobachteten Übergängen identische Sequencerquelle und Ursprung erhalten; insgesamt sind es im Dark-Synth-Teil 197 solche Beobachtungen.

Das gilt nur, soweit die Quelle im neuen harmonischen Vertrag geeignet bleibt. Bei einer tatsächlich anderen Sequencerzelle kann ein neuer Ursprung bzw. ein definierter Eintritt sinnvoll sein. Gleichsetzen sämtlicher Perioden oder taktweises Zurücksetzen wäre kein allgemeiner Verbesserungsweg.

### 3.4 Motividentität: erhaltenes Gedächtnis garantiert keine vollständige hörbare Reprise

Williams `s3-diagonal`: Zwischen q32/q34/q36 erklingt D4(74)–F♯4(78)–A4(81), Dauern 2/2/4 Viertel. Daraus wird das dreitönige Material mit Identität `14633491807589841736`. Es bleibt über die nachfolgenden Harmonien 40002, 40055, 40037, 40034, 40011 und 40042 erhalten. Ein neuer Wendungskatalogeintrag löscht dieses Motiv nicht pauschal.

Bei q48 beginnt eine Wiederkehr mit D4; während der nächsten Harmoniewechsel wird aber nicht das gesamte Motiv erneut hörbar. Die gespeicherte Identität bleibt vorhanden, während die konkrete Wiederkehrplanung teilweise wieder leer wird. **Kein nachgewiesener Gedächtnisreset**, aber eine reale musikalische Grenze bei dicht aufeinanderfolgenden Absichtswechseln. Die zahlreichen vorherigen A3(69)-Töne dürfen nicht als Beweis für reichhaltige thematische Entwicklung ausgegeben werden.

Ein statischer Williams-Kontrollfall besitzt dagegen ein fünftöniges Material `7192676311028878283`, das über 40025→40007 hinaus erhalten bleibt. Die Beobachtung spricht gegen einen pauschalen Profilfehler und für die Notwendigkeit, hörbare Wiederkehr von bloßer Identitätskontinuität getrennt zu beurteilen. Das Audit verändert weder Motivgedächtnis noch Wiederkehrregeln.

### 3.5 CUSTOM: echte gespeicherte Inhalte, kontrolliertes A/B

**03-CUSTOM-A-regulaer.mid** und **04-CUSTOM-B-vorbereitet.mid** enthalten dieselben vollständigen gemerkten Gedanken, dieselben Positionen, Settings und dieselbe Fahrt. Nur der abgeleitete MORPH-Plan fehlt in A. Keine erfundenen neuen Akkorde.

A schaltet regulär zwischen den beiden Farben. B führt C♯4→C4→H3 bei q0/q8/q24 und auf dem Rückweg wieder über C4 bei q41 nach C♯4 bei q57. D2/A2/F3 liegen in B tatsächlich bis q128. LF-Anschläge A=14, B=8. Beide besitzen dieselben 19 Bassanschläge und denselben Bassgateverlauf. Die **vollständigen CC-Ereignisfolgen sind zwischen A und B exakt identisch** (je 1.350 Controllerereignisse), nicht nur ihre Anzahl. Es gibt keine pauschale neue Ein-/Ausblendung am Farbwechsel.

![CUSTOM A/B mit tatsächlichen Controllerwerten](figures/CUSTOM_COLOUR_AB.svg)

Dieser kleine Fall zeigt den vorhandenen musikalischen Nutzen klarer als eine erhöhte statistische Zahl harmonischer Wechsel. Er beweist nicht automatisch Eignung beliebiger unterschiedlicher Akkordfolgen.

### 3.6 Weitere harmonische Familien: tatsächliche Klangänderungen

Die fokussierten Replays erfassen auch die übrigen sechs harmonischen Familien, jeweils mit erneut identischen geordneten MIDI-/CC-Bytes zur unveränderten Kontrolle. Die vollständigen wirklichen Slotdefinitionen und Claims stehen in den jeweiligen `focused/states.jsonl.gz`.

| Familie / tatsächlicher Fall | Konkreter beobachteter Effekt bei UNRUHE 0 |
|---|---|
| `closing_third`, `effective-closing_third` | Die ersten Moll-/Subdominantfelder bleiben erhalten. Erst der letzte Slot klingt q24 als Dur (F♯ statt F), beim Rückweg q28 wieder Moll. Keine pauschale Durumfärbung der ganzen Folge. |
| `bright_colour_exchange`, `relation-bright_ninth_seventh` | LF-Note 76 (E4, None über D) wird q12 durch 73 (C♯4, große Septime) ersetzt; D/A/F♯ liegen als gemeinsamer Klangkern weiter. |
| `lydian_colour_entry`, `relation-bright_lydian` | q12 kommt Note 80 (G♯4, übermäßige Undezime über D) zu den vorhandenen D/A/F♯/C♯-Tönen hinzu; q29 geht sie wieder. |
| `minor_added_ninth`, `relation-ennioMorricone_50056_50004` | Im abschließenden Tonikafeld bei q24 stehen D/F/A/E; beim Rückweg q28 entfällt die None E. Die vorherige eigenständige plagale Folge wird nicht ersetzt. |
| `augmented_added_seventh`, `relation-bernardHerrmann_70013_70016` | Aus D–F♯–A♯ wird q13 durch C♯(73) ein übermäßiger Major-Septklang; die drei bestehenden Töne werden erhalten, q28 fällt die Ergänzung zurück. |
| `shore_minor_sus_colour`, `relation-shore_minor_sus_colour` | Im tatsächlichen zweiten Slot wechselt q12 der Mollvertrag zu Sus2. Die vollständige Vier-Slot-Folge mit eigenen Bassankern bleibt erhalten; die konkreten oberen Stimmen werden durch den vorhandenen Layer-Stimmführungspfad passend neu geordnet. |

Nicht jede Farbe muss in jeder reduzierten Besetzung mit sämtlichen Akkordtönen gleichzeitig hörbar sein. In diesen konkreten Aufnahmen sind die beschriebenen Ergänzungen/Abgänge jedoch wirklich in der MIDI-Ausgabe vorhanden.

## 4. Verhalten bei Bewegung, UNRUHE und bewussten Eingriffen

### Langsam, schnell, Umkehr und Sprung

Die langsamen Wege verändern autorisierte Farbstufen bzw. vollständige Figurzellen am bestehenden Wechseltermin. Korridorrückwege kehren ihre Eigenschaftsentwicklung um. Deutliche Sprünge können die Korridore verlassen und reguläre Übergänge auslösen; das ist musikalisch zulässig und kein fehlender Crossfade. Neue Materialien werden nicht durch eine zusätzliche Morphing-Wartezeit zurückgehalten.

Die Sequencer-/Layer- und Stock-Handoverpfade unterscheiden den bestehenden Träger von einer tatsächlich aufgenommenen neuen Rolle. `finishStockHandover` entfernt einen alten gehaltenen Träger erst nach der realen Aufnahme des Zielperformers. Damit wird ein fehlgeschlagenes Instrumenten-/Range-/Dichteangebot nicht automatisch zu einer ungeschützten Stille. Unterschiedliche Stimmen dürfen trotzdem bewusst pausieren.

Die längsten Rollenpausen und Gateverläufe stehen pro Fall in `PRODUCTION_METRICS.json`. Sie sind keine Liste nachgewiesener Aussetzer. Beispielsweise besitzt Dark Synth in `s5-diagonal` 100 % lange Fläche, aber deutliche eigenständige Bass-/Figurenpausen. Ein generelles Schließen jeder Rollenpause würde Stil und musikalische Luft zerstören.

### UNRUHE bleibt eigenständig

Die XY-Geometrie der Beziehungen verwendet XY, nicht einen erforderlichen Mindest-Z-Wert. Beide abgenommenen Barry-Familien und die CUSTOM-Farbe sind in den obigen Aufnahmen bei Z=0 tatsächlich wirksam.

Z=1 kann bei Layerfamilien die explizite Morphing-Schichtpräferenz verlassen (`morphLayerStyle` gibt dort keinen Override mehr vor), während der native extreme Zustand und autorisierte Reibungen weiterlaufen. Geometrisch aktiver Korridor und tatsächlich verwendeter Schicht-Override sind deshalb getrennt zu zählen. Das ist die vorhandene bewusste Trennung der Extremgestaltung, kein pauschal fehlender Import der NEUTRAL-UNRUHE.

Die 0→100→0-Verläufe erfassen die tatsächlichen Noten und Controller aller Stile. Sie liefern keine Grundlage, stilistisch unterschiedliche Extremantworten zu vereinheitlichen oder jede extreme Situation mit denselben neuen Tönen zu versehen.

### Manuell, Follow, Harmonie halten

Manuelle Fläche/Bass/AR bleiben bewusste Ausgestaltungen; `morphBassEligible`, `morphStock`-Verbraucher und die vorhandenen Follow-Verträge begrenzen deren automatische Übernahme. HARMONIE HALTEN schützt den tatsächlich gespielten harmonischen Zustand. Ein deaktivierter automatischer Verbraucher ist kein Grund, ihn mit einem Morphing-Ziel wieder einzuschalten. Die gezielten Kontrollverläufe bleiben MIDI-sicher.

Eine globale Unterdrückung aller gleichen Note-off/Note-on-Paare wäre falsch: Sie träfe gültige Basszellen und könnte den ausgeschlossenen Goldsmith-Effekt U01 wieder einführen. Ebenso wenig darf zur Verbesserung von Zahlen eine nicht passende Zielrolle erzwungen werden.

## 5. Nachgewiesene Daten-/Rolleninkonsistenzen

### C01 – Shore MF22 verweist auf aktuell nicht ausführbare Kurzflächen

Die isolierte, rein lesende Auswertung `tools/SourceContracts.cpp` liest die **wirklichen** Instrumentenverträge der eingefrorenen Engine. Sie verändert keinen Test oder Runtimepfad.

- KF-Dauermaximum bei Shore: **720 Ticks** (drei Sechzehntel); Minimum 240 Ticks.
- Quelle 101111 / HS-R11: vier Akkordanschläge, jeweils **960 Ticks**.
- Quelle 101261 / HS-R26: unter anderem **960 und 1920 Ticks**.
- `layerFits` verwirft jeweils die vollständige Figur. Andere Tonart, Benutzeroktave oder Range kann diesen Dauerkonflikt nicht lösen.

In `relation-shore_coherent_MF22` wird bei q9 der korrekte Korridor 73, Zustand 0, erreicht. Dennoch bleibt Gruppe 8 mit realer KF-Quelle 101081 aktiv statt der vorgesehenen Gruppe 11/Quelle 101111. Bei q12 wird Zustand 1 erreicht, aber die vorgesehene Quelle 101261 erklingt ebenfalls nicht. LF und Bass haben im gesamten Verlauf 100 % klingende Gatezeit; es handelt sich **nicht** um eine totale Instrumentenblockade. Die deklarierte rhythmische Entwicklung wird jedoch durch native passende Figuren ersetzt.

Das ist eine konkret belegte Inkonsistenz zwischen Übergangsdaten und Rollenfähigkeit, keine bloße subjektive Vorliebe für mehr Aktivität. **Nicht** automatisch die Instrumentengrenze pauschal erweitern, Noten verkürzen oder künstlich passende Quellen erzwingen. Zunächst musikalisch entscheiden, ob diese Quelle in der vorgesehenen Rolle vollständig zulässig sein soll oder ein vorhandener anderer korrekt passender Übergang angemessener ist.

### Weitere betroffene vorhandene Quellen

Unter 227 tatsächlich angebundenen Layerfiguren besitzen **23** mindestens eine Dauer außerhalb des aktuellen Rollenvertrags: 13 Goldsmith, neun Shore, eine X-MAS. Dies ist ein konkreter technischer Bestandsbefund, keine Forderung, die Quellen um jeden Preis zu aktivieren.

| Profil | Quellen mit Dauerkonflikt |
|---|---|
| Goldsmith | 91011, 91031, 91041, 91081, 91121, 91131, 91181, 91191, 91201, 91261, 91271, 91291, 91361 |
| Shore | 101093, 101111, 101135, 101165, 101193, 101211, 101261, 101283, 101355 |
| X-MAS | 111125: sechs 160-Tick-Tupfer liegen unter dem 240-Tick-Minimum, trotz erlaubtem langem Maximum |

Fünf dieser Quellen werden ausdrücklich in acht vorhandenen Shore-Morphing-Familien referenziert: MF07, MF11, MF12, MF22, MF26, MF28, MF29 und MF30. Die einzelnen Zustands-/Quellenbezüge stehen in `DECLARED_SOURCE_CONFLICTS.json`. Außer MF22 erreichen die untersuchten Beziehungen dennoch mindestens einen vorgesehenen tatsächlichen Quellen-/Gruppenzustand. „Beziehung verwendet“ bedeutet daher nicht „jeder ihrer Endzustände vollständig ausführbar“.

Beispiel MF26: q0 wird die gültige KB-Figur 101273 gespielt. Die Zielquelle 101283 enthält jedoch bis zu 1920 Ticks bei einem KB-Maximum von 960. Im späteren Zustand werden stattdessen native Gruppen/Figuren verwendet. Das erklärt eine mögliche schwächere angekündigte Verdichtung, ohne daraus eine neue Generalregel abzuleiten.

## 6. Harmoniephase und vermeintliche Neustarts

Der Audit findet 18 beobachtete Ursprungsänderungen bei gleichbleibender Katalog-ID. **17 liegen an regulären 32-Viertel-Phrasengrenzen** bzw. deren Vielfachen und gehören zur vorhandenen autonomen Phrasenauswahl; sie dürfen nicht als neue Reaktion auf einen Benutzerimpuls gezählt werden. Derselbe Katalogeintrag allein beschreibt zudem bei CUSTOM nicht den gesamten gespeicherten Inhalt.

Ein gesonderter konkreter Fall liegt außerhalb dieser Grenzen: Barry `s1-diagonal` bei **q52**, UNRUHE 0. Vorher ist JB-H07 bereits aktiv. Beim Eintritt in Korridor 2 bleibt die ID 30007 gleich, der Ursprung springt aber von **47040 Ticks (q49)** auf **30720 (q32)**; der aktive Slot wechselt 0→1. Im tatsächlichen MIDI erscheinen bei q52 LF B♭2(58) und LB B♭2(58); die noch geeigneten Flächentöne bleiben liegen.

Quelle ist die ältere Familien-Eintrittsregel in `updateMusicalMorph`: beim erstmaligen Eintritt in eine nichtkontextuelle Familie wird `wendungTime=phraseBegin(phraseOf(time))` gesetzt. Dieser Pfad gehört zum gesicherten Prototypprinzip und ist **keine zufällige Neuverlosung**, kann aber eine bereits laufende Harmoniephase trotz identischem Material verändern. Das ist eine nachgewiesene Neuverankerung mit hörbarer Wirkung. Ob sie in diesem konkreten Eintritt musikalisch gewünscht ist, muss getrennt vom erfolgreich abgenommenen H02→H07-Weg entschieden werden.

Kleiner möglicher späterer Ansatz: ausschließlich beim Eintritt aus einem bereits laufenden identischen Zeit-/Materialvertrag prüfen, ob dessen Phase erhalten werden sollte. Kein pauschales Mitnehmen eines alten Slots, keine zusätzliche Historienarchitektur, keine neue Haltesperre. **Im Audit kein Patch**: Die freigegebenen Referenzwege und ihr Eintritt dürfen nicht nebenbei verändert werden.

## 7. Null-Gates, Notenbesitz und Artikulation

Die 220 neuen Verläufe enthalten **18 Gegenstimmen-Null-Gates** und **ein LB-Null-Gate**. Kein LF-Null-Gate. Diese Zählung ist eine neue begrenzte Stichprobe; sie ersetzt nicht die ursprüngliche vollständige Analyse von N01/N02. Die Gegenstimmenform ist mit den bewusst zurückgestellten Pfaden vereinbar, wurde hier aber nicht durch neue Runtimeänderungen „bereinigt“.

Gesonderter LB-Beleg, Shore MF26 bei q30 / sample 864000:

1. LB alte Note 36 aus.
2. LB Note 34 mit Velocity 72 an.
3. KB Note 41 mit Velocity 80 an.
4. LB Note 34 am selben Sample wieder aus.

Damit ist ein überflüssiger kurzer LB-Anspruch bei einer Bassübergabe sichtbar. Es entsteht an diesem Zeitpunkt aber **keine gemeinsame Basslücke**, weil KB unmittelbar spielt. Der Zusammenhang mit späteren CC-Gesten wäre vor jeder Korrekturempfehlung gesondert zu prüfen. Genau die frühere N02-Untersuchung zeigte, dass selbst eine scheinbar harmlose Entfernung später CC verändern kann.

Keine nachträgliche MIDI-Filterung, keine allgemeine Mindestnotendauer, keine globale Umordnung und keine generelle Gleichnotenbindung empfehlen. Der bereits verworfene N02-Patch bleibt verworfen; N01 und Goldsmith U01 bleiben unangetastet. Diese geringe Zahl sichtbarer technischer Ereignisse ist kein Grund, die musikalisch bewährte Gesamtfunktion zu riskieren.

## 8. CUSTOM: vorhandenes Potenzial und bewusste Grenzen

| Gespeichertes Feld | tatsächlich verwendete vorbereitete Beziehungen | harmonische Vorbereitung | Verhalten |
|---|---:|---|---|
| CUSTOM-Referenz | 1 | vorhanden, Version 2 | Geführte Farbstimmen aus den wirklichen gespeicherten Inhalten |
| CUSTOM-Mix5 | 4 | vorhandene ältere Texturvorbereitung, keine harmonische Erweiterung | Tatsächliche Texturwechsel; ältere Vorbereitung wird ohne stillschweigende zusätzliche Harmonik erhalten |
| CUSTOM-Mix8 | 0 | kein gespeicherter MORPH-Plan | Reguläre musikalische Übergänge; keine automatisch erfundene Harmoniebeziehung |

Die gleiche direkte Parameterfahrt liefert mit gesetztem/ungesetztem JAM-Kontrollflag jeweils dieselbe MIDI-/CC-Ausgabe. Das ist eine Kontrolle derselben Engineeingaben, keine vollständige Simulation unterschiedlicher GUI-Mausgesten oder Paletteneditoraktionen.

Die CUSTOM-Harmonik prüft vollständige gespeicherte Akkordfolgen, Reihenfolge, Dauer und Bassanker. Automatische Farbbeziehungen verlangen gegenwärtig dieselbe Anzahl geordneter Wurzeln, Slash-Bässe und Dauern sowie vorhandene autorisierte Farbfamilien. Unabhängige Pedale, eigene Layer/Sequencer, manuelle Ausgestaltungen und explizite gehaltene Registergeometrie werden nicht kurzerhand umgedeutet. Wo das nicht passt, bleibt der reguläre Übergang.

Dies erklärt, warum eine gemischte Palette nicht aus jeder geometrischen Nachbarschaft einen harmonischen Zwischenklang erhält. Das ist in den geprüften Fällen ein **korrekter Fallback**, keine defekte Cache-Aktualisierung. Auch unvorbereitete Felder bleiben spielbar. Die Vorberechnung darf nicht in den Audiothread wandern.

Bereits vorhandene Informationen können künftig gezielter genutzt werden: exakte gemeinsame geordnete Teilverläufe, vorhandene autorisierte Farbbeziehungen und tatsächliche musikalische Content-Identitäten. Eine unterschiedliche Katalog-ID allein verbietet keine Verwandtschaft; eine gleiche ID allein beweist sie ebenso wenig. Unterschiedliche Dauern, Komponenten oder Pedale benötigen dagegen eine eigene musikalische Begründung, nicht numerische Interpolation.

## 9. Einordnung und priorisierter Maßnahmenplan

| Priorität | Befund / Kategorie | Konkreter nächster Schritt | Nutzen | Aufwand / musikalisches Risiko |
|---|---|---|---|---|
| P0 | Bestandsschutz | Diese Aufnahmen und bestehende 3c1ced0-/M2-/4.1-Referenzen behalten; kein Rückbau funktionierender Bindungen | Bewahrt das abgenommene Spielgefühl | klein; keine Runtimeänderung |
| P1 | **C01: objektiver Quellen-/Rollenwiderspruch** | Die fünf unmittelbar referenzierten Shore-Quellen mit ihrer beabsichtigten musikalischen Rolle abgleichen; nur eine lokal begründete Lösung separat erproben | Macht deklarierte Figuren wirklich beurteilbar statt nur den Korridor zu zählen | klein–mittel; pauschale Dauerlockerung wäre musikalisch riskant und ist nicht empfohlen |
| P2 | **Nachgewiesene Phaseänderung, musikalische Bewertung offen** | Barry-q52-Eintritt aus identischem laufendem Material isoliert mit erhaltener Phase vergleichen | Vermeidet gegebenenfalls unbeabsichtigtes Überspringen harmonischer Felder | eng lokal möglich; erfolgreiche Erst-Eintritte und originale Bassartikulationen schützen |
| P3 | **Nachvollziehbares Potenzial** | Nicht nur vorhandene Motiv-ID, sondern hörbare vollständige Wiederkehr in kompatiblen Übergangskontexten prüfen | Mehr Zusammenhang, ohne permanente Leadstimme zu erzwingen | mittel; erfordert musikalische A/B-Abnahme, keine neue Auswahlquote oder pauschale Planung |
| P4 | **Gering priorisierte technische Auffälligkeit** | Shore-LB-Anspruch bei q30 nur lokal weitertracebar halten; erst bei nachgewiesenem musikalischem Nutzen Korrektur erwägen | Vermeidet eventuell unnötigen Anspruch | klein–mittel; CC-Folgeeffekte wie N02 zuerst ausschließen, sonst unverändert lassen |
| P5 | **Bewusste Abdeckungsgrenze** | Nicht-4/4 nur nach eigener musikalischer Entscheidung um passende bestehende Figuren-/Phasenbeziehungen ergänzen | Größere metrische Nutzbarkeit | mittel; kein blindes Strecken, keine neuen Materialimporte in diesem Auftrag |
| P6 | **Subjektive Alternative** | Bei einzelnen Nachbarschaften regulären Wechsel gegen vorhandene Morphing-Familie hören, ohne deren Häufigkeit künstlich zu erhöhen | Kann klarere dramaturgische Sprünge erhalten | klein pro geprüfter Beziehung; keine globale Stilvereinheitlichung |

Kein zusätzlicher Kompensationsmechanismus ist nötig, um den bestehenden Bestand zu verteidigen. Die erste aussichtsreiche Arbeit liegt bei konkreten Daten-/Rollenwidersprüchen und einer eng begrenzten Eintrittsfrage. Eine neue universelle Morphing-Engine, weitere Halteschichten oder zusätzliche Benutzerregler sind aus diesen Ergebnissen nicht begründet.

## 10. Daten und reproduzierbare Belege

- `evidence/INVENTORY.json`, `RELATIONS.json`: vollständige 114 Beziehungen samt musikalischem Material; `EFFECTIVE_RELATIONS.json`: wirksame Profilanker einschließlich V9.
- `CASES.json`, `PARITY.json`: alle 220 Eingaben und vollständige geordnete Ereignisgleichheit der Diagnosekopie.
- `recordings/*/timing/events.csv.gz`: tatsächliche Original-Prozessorbytes; `diagnostic/states.jsonl.gz`: beobachtete Familien, Phasen, Motive, Quellen und Claims; `focused/`: zusätzliche harmonische Slots und erneut bytegleiche Ereignisse.
- `evidence/PRODUCTION_METRICS.json`, `TRANSITIONS.json`, `RELATION_USAGE.json`, `MUSICAL_EXAMPLES.json`: nachvollziehbare Einzelbefunde; Übergänge werden hier anhand beobachteter Harmonie-/Komponenten-/Farbzustände gezählt, nicht als universelle Zahl wahrgenommener Akkordwechsel.
- `evidence/SOURCE_CONTRACTS.csv`, `DECLARED_SOURCE_CONFLICTS.json`: aus dem tatsächlichen Code gelesene Dauerverträge und explizite Morphing-Bezüge.
- `MORPHING_DEEP_AUDIT_LISTENING.zip`: 16 zusammenhängende MIDI-Belege samt Anleitung und Herkunftsmanifest; `figures/`: samplebasierte Noten-/Controllerabbildungen.
- `tools/`: unveränderte Produktionssteuerung, rein lesende Beobachtung und Auswertung. Der gemeinsame private Prozessorläufer und seine Frozen-Source-/Compiler-/Hashnachweise sind auf dem separaten Performance-Research-Branch unter `docs/research/performance-deep-audit-4.1/tools/` und `evidence/` gesichert.

Die Untersuchung belegt diese konkreten Verläufe, nicht sämtliche Tonarten, Seeds, externen Instrumentenpatches, individuellen Paletten oder Host-Blockgrenzen. Die bereits vorhandenen umfassenden Referenzdaten bleiben zusätzlich gültig. Eine Entscheidung über verändertes musikalisches Verhalten ist **nicht** Teil dieses Research-Abschlusses.
'''
(D/'MUSICAL_MORPHING_DEEP_AUDIT.md').write_text(s)
