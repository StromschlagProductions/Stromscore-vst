# Verbindliche musikalische Bestandssicherung des Basisorchesters

9. Dezember 2026. **Direkter Vergleich 600748d gegen 056b185, Orchestral-Colours-Palette AUS.**

## Ergebnis

**Eine uneingeschränkte Bestandsgarantie kann derzeit nicht gegeben werden.** Die breite direkte Prüfung zeigt keine veränderte harmonische Materialverteilung und keine abweichenden beobachteten Akkordverläufe. Das Basisorchester ist bei ausgeschalteter Palette im normalen Betrieb weitgehend erhalten. Es gibt jedoch einen reproduzierten Einfluss von Artikulationseinstellungen ausgeschalteter Zusatzinstrumente. Außerdem bleibt eine einzelne neue Goldsmith-Flächenartikulation hinsichtlich ihrer musikalischen Notwendigkeit ungeklärt.

Die hörbaren Änderungen durch Musical Refinement I sind teilweise erheblich: Ein nicht mehr versehentlich abgebrochener Liegeakkord kann wesentlich länger klingen als zuvor. Diese ausdrücklich beauftragten Korrekturen dürfen deshalb weder als Orchestral-Colours-Verdrängung noch als unverändertes musikalisches Ergebnis bezeichnet werden.

**Keine Runtime-, GUI-, Katalog- oder musikalischen Parameteränderungen vorgenommen. Keine neue Orchestral-Colours-Entwicklung begonnen.** Das offizielle Release und die unabhängige 4.x-Linie bleiben unverändert. Die negative Orchestral-Colours-Hörabnahme und der Entwicklungsstopp sind verbindlich festgehalten.

## 1. Quellen, Sicherung und tatsächlicher Direktvergleich

- Musikalisch positiv bewertete 4.x-Referenz: `600748dc9e5523583a2e1b0a39c8902a7665eb14`.
- Eingefrorener aktueller 5.0-Entwicklungsstand: `056b185`. Seine Produktquellen entsprechen `21b7f82`; die letzte musikalische Runtime-Änderung stammt aus `58791c6`.
- Kausaler Zwischenstand: `97f5f0f`, also Orchestral Colours einschließlich Artikulationssteuerung, aber vor Musical Refinement I.
- Vollständige Sicherung des vorherigen Entwicklungsstands: `archive/oc-paused-20261209-056b185`. Eigenständiger Untersuchungsbranch: `research/base-orchestra-preservation-5.0`.

**Alle hier verglichenen Aufnahmen sind neu erstellt.** Derselbe Recorder wurde gegen die unveränderten tatsächlichen Produktquellen jeder Version gebaut. Die alten Proben verwenden ihre eigenen Processor-, Editor-, Bridge- und Drum-Objekte. Die Linkmaps schließen eine versehentliche Übernahme des aktuellen Prozessors aus dem gemeinsamen JUCE-/Asset-Archiv aus. Exportierte Source-Dateien wurden byteweise gegen Git überprüft. Befehle, Prüfsummen und Linkmaps: [validation](validation/), insbesondere [PROVENANCE.json](validation/PROVENANCE.json).

Dies ist keine Zusammenfassung früherer indirekter Gleichheitsnachweise. Der Zwischenstand wurde zusätzlich für **jeden festgestellten Unterschied** neu gerendert. Er ersetzt den unmittelbaren 4.x-/5.0-Vergleich nicht.

Das akzeptierte Windows-Paket [600748d](../../development/4.0/quality-revision/windows/Stromscore-v4.0-DEV-600748d-Windows-VST3.zip) und das vollständige bisherige [5.0-Paket](../../development/5.0/refinement-i/gui-followup/windows/Stromscore-v5.0-DEV-21b7f82-Windows-VST3.zip) sind bereits dauerhaft im Repository archiviert und bleiben erhalten. Sie werden durch diese Untersuchung weder neu gebaut noch verändert.

## 2. Umfang und Grenzen

**1.649 direkte Prozessorpaare**: 1.409 Hauptfälle, 228 Ergänzungen und zwölf Drums-/Verfügbarkeitsfälle. Insgesamt 238.276 Viertelnoten virtueller laufender Wiedergabe je Version, zusätzlich Stopphasen. Elf reale Stilprofile sowie CUSTOM, drei tatsächlich gespeicherte 4.x-Felder, mit und ohne JAM. [Exakte Eingaben](CASES.json), [Ergänzungen](SUPPLEMENTAL_CASES.json), [Sonderfälle](SPECIAL_CASES.json), [Methode](METHODIK.md).

Geprüft wurden statische Positionen, langsame horizontale/vertikale/diagonale Fahrten, schnelle Fahrten, abrupte Sprünge, Eckbereiche und der untere Barry-Bereich. UNRUHE 0/10/25/50/60/79/80/85/90/95/100 % sowie kontinuierliche Fahrten von 0 bis 100 und zurück. Zusätzlich zwölf Transpositionen, 44,1/48 kHz, verschiedene Blockgrößen einschließlich 64 und 127 Samples, Swing, 3/8, 5/8 und 7/8, 256-Takt-Langläufe, Dichte, manuelle Spielweisen, Follow, Mute, Motiv-/Melodieschalter, Drums, tonaler Stich und geteilte Kanäle.

Transportfälle umfassen STOP/Fortsetzen, Rückkehr zum Anfang, kalte und bekannte Zielpositionen, wiederholte Looppositionen, HARMONIE HALTEN sowie Stil-, Tonart- und XY-Änderungen während Stop. CC ist einschließlich Ab-/Anschaltung und Reset enthalten. Die Recorder speichern alle ausgegebenen dreibytigen MIDI-Nachrichten auf allen 16 Kanälen mit Sampleposition; keine störenden Nachrichten werden zur Herstellung von Gleichheit entfernt.

Harmonie und geplante/gehörte Rollenquellen werden über die tatsächlichen öffentlichen Prozessorsnapshots nach jedem Viertelnotenabschnitt und Abschnittsende beobachtet. „Harmonie gleich“ bedeutet diese vollständigen **beobachteten** Folgen; es ist keine Behauptung, jeden privaten Zwischenzustand bei jedem internen Aufruf ausgelesen zu haben. Die ungefilterten MIDI-/CC-Ereignisse werden dagegen vollständig erfasst.

Zusätzlich:

- **84.150 frische reale Generatorauswahlen je Version**, 15 × 15 XY-Punkte, 17 UNRUHE-Werte, zwei Seeds, alle elf Profile. [Rasterdaten](grid/RESULTS.json).
- **84 tatsächliche Prozessor-Kontrollpaare** mit ausschließlich unterschiedlichen, konstanten Einstellungen nicht verfügbarer Zusatzinstrumente, einschließlich Drums.
- **144 weitere tatsächliche Prozessoraufnahmen** zur dynamischen Trennung von Artikulations- und übrigen Zusatzeinstellungen: zwölf Stile/CUSTOM × vier Varianten × drei Quellstände.
- Eine unabhängige direkte Generatorreproduktion über elf Profile und zwei Bewegungsverläufe stützt den dynamischen Befund.
- **36 tatsächliche MIDI-Dateiexporte je Hauptversion**, separat vom Live-Datenstrom ausgewertet.

Zwölf nachträglich manipulierte CUSTOM-Dateivarianten wurden **nicht** als gültige musikalische Vergleichseingaben gezählt. Nicht passende Materialprüfsummen wurden von 5.0 korrekt abgewiesen. Es wurde keine Prüfung umgangen. [Negativfälle](REJECTED_INPUTS.json). Für neuartige 5.0-Favoriten mit Farbmaterial existiert keine identische 4.x-Darstellung; sie sind damit nicht durch eine künstlich veränderte alte Datei „bewiesen“.

Die Aufnahmen sind deterministische Offline-Ansteuerungen des tatsächlichen Prozessors, keine akustische Studio-One-Abnahme und keine neue Windows-/Sanitizer-Zertifizierung. Parallele Aufnahmeprozesse liefern keine aussagekräftige Echtzeit-CPU-Messung. Klangbibliotheken und deren Verarbeitung von CC/Keyswitches werden hier nicht simuliert.

## 3. Gesamtmesswerte

| Direkter 4.x-/5.0-Vergleich | Ergebnis |
| --- | ---: |
| Vollständige MIDI-/CC-Ereignislisten bytegleich | 850 / 1.649 |
| Gleiche Noten mit identischen Zeitpunkten, Tonhöhen und Velocities | 1.081 / 1.649 |
| Nur gleichzeitige Reihenfolge verschiedener physischer Tasten geändert | 231 |
| Tatsächliche Noten-/Gate-/Velocity-Unterschiede | 568 Fälle |
| Beobachtete Harmonie-/Akkordslotfolgen gleich | 1.649 / 1.649 |
| Beobachtete geplante Basisquellen gleich | 1.648 / 1.649 |
| Geplante und zuletzt gehörte Basisquellen gemeinsam gleich | 1.607 / 1.649 |
| Vorheriger 5.0-Stand vor Refinement I bei sämtlichen 799 MIDI-Unterschieden | jeweils vollständig gleich 600748d |
| Null-Gates (physisches Note-on/off im selben Sample) | 3.515 → 15 |
| Neu hinzugekommene Null-Gates | 0 |
| Verwaiste, doppelte oder am Ende hängende physische Noten | 0 in beiden Hauptmatrizen |

Die 231 Reihenfolgefälle sind pro **physischer Taste** exakt gleich; es wurde keine On/Off-Vertauschung derselben Taste als harmlos wegdefiniert. Sämtliche Fälle besitzen unveränderte CC-Ereignisse. Die übrigen 568 Fälle enthalten reale musikalische Änderungen und werden nicht als bytegleich bezeichnet.

| Profil | Fälle | MIDI/CC bytegleich | Noten/Zeit/Ton/Velocity gleich |
| --- | ---: | ---: | ---: |
| Neutral | 130 | 50 | 64 |
| John Barry | 174 | 93 | 101 |
| Bernard Herrmann | 130 | 106 | 106 |
| John Williams | 130 | 49 | 69 |
| Ennio Morricone | 130 | 97 | 112 |
| Dark Synth | 130 | 117 | 124 |
| Jerry Goldsmith | 130 | 67 | 113 |
| 80s Pop-Rock | 130 | 58 | 80 |
| Howard Shore | 130 | 51 | 80 |
| X-MAS | 130 | 32 | 91 |
| CUSTOM | 175 | 49 | 57 |
| Cinematic Americana | 130 | 81 | 84 |

Alle beobachteten Harmoniefolgen sind in jeder Tabellenzeile gleich. Die Zahl veränderter Aufnahmen ist **keine musikalische Qualitätsrangliste**: Ein einziger korrigierter RISS-Abbruch macht eine ansonsten gleiche lange Aufnahme bereits ungleich. Vollständige Einzelwerte: [PROFILE_COMPARISON.csv](PROFILE_COMPARISON.csv), [ANALYSIS.json](ANALYSIS.json), [ROLE_METRICS.json.gz](ROLE_METRICS.json.gz).

Die 15 verbleibenden Null-Gates sind sämtlich bereits in 600748d vorhanden: 13 lange Barry-Bassnoten, eine lange Herrmann-Bassnote beim Seek/Loop und eine Neutral-Gegenstimme ohne Hauptmelodie. Es wäre falsch, aus dem früheren engeren Refinement-Test „keine Null-Gates mehr überhaupt“ abzuleiten. [Alle acht betroffenen Fälle mit Sample, Kanal, Ton und Velocity](REMAINING_ZERO_GATES.json). Diese Altbefunde werden in diesem Analyseauftrag nicht repariert.

## 4. Zuordnung der Abweichungen

[CLASSIFICATION.json](CLASSIFICATION.json) ordnet **jeden der 1.649 direkten Fälle** zu und verlinkt seine vollständigen Rohdaten beziehungsweise Änderungen. Keine Abweichung wird allein wegen ihres Commitdatums musikalisch legitimiert. Zusätzliche dynamische Fälle stehen in [NATIVE_FACTOR_ANALYSIS.json](NATIVE_FACTOR_ANALYSIS.json) und [native-dynamic/RESULTS.json](native-dynamic/RESULTS.json).

### Kategorie 1 – ausdrücklich beauftragte Refinement-I-Fehlerkorrekturen

798 Fälle lassen sich vollständig diesen nachgewiesenen Korrekturfamilien zuordnen. In einem weiteren Fall ist nur der GS-Anteil geklärt; dessen LF-Anteil gehört zu Kategorie 4.

**A01/A02: RISS und Flächenbesitz.** Der unabhängige dissonante KF-Einwurf löst keine gültige LF mehr ab. Er besitzt einen eigenen Anspruch, wird nicht sofort von der regulären Akkordbereinigung beendet und verschmutzt nicht das Akkordgedächtnis. Daraus folgen echte Gate-, reguläre Voicing- und CC-Änderungen. Sie entsprechen dem beauftragten Fehlerbild, sind aber keine exakt unveränderte Textur.

Konkreter Barry-Fall `reference-s1-p8-z1-seed23-b64-j0`, Seed 23, D, 64 Takte, Sprünge durch acht XY-Punkte: LF-Anschläge **194 → 130**, größte LF-Notendauer **3,9 → 7,2 Sekunden**, dieselben LF-Tonhöhen und Velocity-Spanne 36–62. Reguläre KF-Voicings ändern sich ebenfalls; die KF-Anschlagzahl bleibt 1.640 und die Gates bleiben 150 ms. Die beobachtete harmonische Folge bleibt gleich: q0 Dm(maj7), q4 A, q8 Dm, q12 Dmaj7, q16 Dm(maj7), q20 A; insgesamt 67 beobachtete Kontextwechsel. Die längeren Flächen sind Folge des verhinderten Abbruchs, nicht einer neu verordneten Orchestral-Colours-Liegepflicht.

Im CUSTOM-Fall `reference-s10-p0-z0.5-seed23-b32-j0` bleiben die vier tatsächlich gespeicherten LF-Töne MIDI **50/57/65/73** nun 32 Takte durchgehalten. Zuvor wurden sie wiederholt versehentlich abgebrochen: **16 → 4** physische Anschläge, gleiche Tonhöhen und Velocities 37–41. CUSTOM-UNRUHE ist bereits unter 80 % ausdrücklich als zusätzliche RISS-Dimension wirksam; dieser Fall beweist keine heimliche neue Z-Schwelle. Die beiden vollständigen Aufnahmen zeigen einen erheblichen Texturunterschied. Seine musikalische Bewertung bleibt vom technischen Fehlernachweis zu unterscheiden.

**A03: tatsächlich gültige Quelle/Vordergrund vor Ersatzanschlag.** Die vorhandene Vordergrundkoordination wird rechtzeitig vorbereitet. Ein Ersatzton, der am selben Termin bereits wieder verworfen werden müsste, wird nicht vorgeschaltet. Eigenständige Sequenz-/Ereignisnoten werden von ihrem eigenen Verbraucher geprüft. Die nachfolgenden Rollenfenster und CC können sich deshalb ändern; das ist keine globale Aktivitätserhöhung.

Beispiel Dark Synth `reference-s5-p5-z0-seed23-b64-j0`: Zwei AR-Null-Gate-Paare bei q107/q195 entfallen. Der bei q208 beginnende HM-Quellton MIDI 67 endet **q212 statt q210**. Seine vorherige reale Dauer steigt dadurch, ohne neue Motive oder Wahrscheinlichkeiten einzuführen. Die 13 HM-Anschläge und ihre Tonhöhen/Velocities bleiben gleich. Geplante Quellen bleiben in sämtlichen anderen Fällen gleich; 41 der 42 Abweichungen im gemeinsamen „geplant/gehört“-Vergleich betreffen lediglich die durch korrigierte Ausgabe anders zurückgemeldete gehörte Quelle.

Auch die 231 gleichzeitigen Reihenfolgeabweichungen gehören zum enger gefassten A03-Ablauf. Ein „exakter Klang wie 600748d“ wird für diese simultanen Aufrufe nicht aus technischen Gleichheitswerten abgeleitet; ihre physischen Notenansprüche und CC sind jedoch gleich.

Die neue Ausdruckskennzeichnung für lange zusätzliche Blechgruppen ist bei Palette AUS kein Erklärungsbedarf: Solche Noten entstehen hier nicht. In der Hauptmatrix existiert kein isoliert abweichender CC-Verlauf ohne zugehörige geänderte Notenereignisse. Das legitimiert keine pauschale Behauptung, CC klinge immer gleich; die jeweiligen vollständigen Kurven liegen vor.

### Kategorie 2 – nachgewiesener Einfluss ausgeschalteter Zusatzinstrumente

**Befund OC-OFF-01: Änderungen inaktiver Artikulationskonfigurationen erzeugen musikalische Kontrollereignisse.** Das ist eine unbeabsichtigte Wirkung der Orchestral-Colours-Erweiterung und widerspricht der Anforderung vollständiger Unabhängigkeit bei Palette AUS.

Direkte tatsächliche Prozessorprüfung, D, Seed 23, XY 50/70 %, UNRUHE 85 %, 100 BPM, 48 kHz, Block 64, 32 Takte; Palette in allen Aufnahmen durchgehend AUS:

- Modus 0: Einstellungen der ausgeschalteten Zusatzinstrumente unverändert.
- Modus 1: Artikulationen und sonstige Zusatzeinstellungen wechseln.
- Modus 2: nur Artikulationseinstellungen wechseln (Automatik, Vorlauf, Halten und angenommene Umschalteigenschaft).
- Modus 3: nur Verfügbarkeit/Solo/Kanal/Oktave wechseln.

Änderungszeitpunkte liegen alle 32.000 Samples und werden am nächsten Audioblock übernommen; das ist eine diagnostische Kontrollfolge, kein neues musikalisches Raster.

**600748d:** Alle 36 Kontraste zu Modus 0 sind bytegleich. **Aktueller 5.0-Stand:** Modus 3 ist in allen zwölf Stilen/CUSTOM bytegleich; Modus 2 ist in allen zwölf Fällen exakt gleich Modus 1. Bei **Herrmann, Goldsmith, Shore, X-MAS und Americana** verändern die Artikulationsänderungen die Basis-Ausgabe. Der Zwischenstand 97f5f0f zeigt genau dieselben Änderungen: insgesamt **135 entfernte und 205 hinzugekommene MIDI-Nachrichten** je vollständigem Artikulations-Kontrast über diese Profile. Der Fehler stammt somit aus der P2-Integration, nicht aus Musical Refinement I.

Greifbares Herrmann-Beispiel: Die LF-Note-offs von MIDI **63/67/71** erfolgen bei Sample **224.000 statt 230.400** – **133,33 ms zu früh**. Bass-CC11 71 erscheint bei Sample **32.000 statt 32.400**, CC11 78 bei 64.000 statt 64.800. Weitere Noten-/CC-Folgen sind vollständig archiviert. Die beobachteten Harmoniefolgen bleiben auch hier gleich. Es entsteht kein einziger Keyswitch: Betroffen ist die normale musikalische Planung, nicht nur eine zusätzliche technische MIDI-Nachricht.

Der Quellpfad ist konkret: `ScoreEngine.h`, `sameSettings()` Zeile 905 vergleicht die Artikulationsbank ohne Palette-/Verfügbarkeitsprüfung. Die Änderung setzt `configurationChanged`, daraus entsteht `inputEvent`, und der Dispatcher ruft die musikalische Planung außerhalb ihres sonst anstehenden Termins auf. Die anderen Zusatzrollenvergleiche sind dagegen an die verfügbare Palette gebunden. Die unbedingte Artikulationsprüfung stammt aus **96a93dc**. [Quellpfadkontrolle](SOURCE_PATH_AUDIT.md).

**Abgrenzung:** Konstant konfigurierte inaktive Extras verursachen in allen **84 separaten Kontrollpaaren** keine Änderung; auch kollidierende Kanäle, deren Solo und 500-ms-Artikulationsvorlauf sperren im unveränderten Zustand keine Basisrolle/Drums. Der nachgewiesene Fehler betrifft die Änderung der inaktiven Artikulationskonfiguration, beispielsweise bei deren Bearbeitung oder Wiederherstellung. Daraus darf weder allgemeine Dauerverdrängung bei jeder ausgeschalteten Palette noch allgemeine Ungefährlichkeit sämtlicher Änderungen gefolgert werden. Die fünf Profile sind die im konkreten 32-Takt-Kontext beobachteten Auslöser, keine feste Liste prinzipiell betroffener Profile.

**Kleinste spätere Korrekturrichtung:** Technische Änderungen nicht verfügbarer Artikulationsziele dürfen keine musikalische Neuplanung des Basisorchesters auslösen. Erforderliche technische Bereinigung beim echten Abschalten bleibt bestehen. Keine neue Haltesperre, kein neuer Zustand nötig. **In diesem Auftrag nicht implementiert.**

### Kategorie 3 – sonstige unbeabsichtigte Änderung

Keine weitere Änderung ist in dieser Untersuchung **eindeutig** als Kategorie 3 nachgewiesen. Der folgende offene Fall wird nicht vorsorglich dorthin oder unter „beabsichtigt“ einsortiert.

### Kategorie 4 – noch nicht eindeutig erklärte Abweichung

**U01, Goldsmith LF:** `unavailable-s6-z0-p9`, Seed 23, D, UNRUHE 0, schnelle XY-Fahrt. Bei q76 ändert sich die geplante LF-Quelle von Material **91190 auf 90075**. Die Töne MIDI **38/57/62** erhalten zunächst Velocity **81 statt 88** und werden nach **256 Samples = 5,33 ms** erneut mit Velocity 88 angeschlagen. LF-Anschläge insgesamt **354 → 357**. Die drei zusätzlichen kurzen Artikulationen waren in 600748d und 97f5f0f nicht vorhanden. Tonhöhenbestand, aufsummierte Notendauer und Harmoniefolge bleiben gleich.

Der GS-Anteil desselben Falls ist durch A03 erklärt. Für die zusätzliche LF-Zwischenartikulation ist die musikalische Notwendigkeit hingegen nicht nachgewiesen. Sie erscheint auch in der korrespondierenden aktuellen Aufnahme ohne die konfigurierten inaktiven Extras; deshalb ist sie **nicht** dem dynamischen Artikulationsfehler zuzuschreiben. Sie entsteht erst im Refinement-I-Ablauf. Ob sie eine unbeabsichtigte Folge der korrigierten Quellenreihenfolge ist, bleibt offen. Der kurze Gate ist positiv lang und wurde deshalb von einer bloßen Null-Gate-Prüfung nicht erkannt. Dieser Fall verhindert eine uneingeschränkte Entwarnung zusätzlich zum bestätigten Kategorie-2-Befund.

## 5. Bewertung der geforderten musikalischen Bereiche

**Harmonik und Feldverteilung:** Bestehende Harmonie-, Profil-, Rhythmus- und Motivdaten sind direkt zwischen den Quellen unverändert; hinzugekommen ist nur `data/orchestral_colours/performers.json`. Alle drei dichten Auswahlraster sind vollständig bytegleich, SHA-256 `9314060bbc3d92e3db94499b7a332679992b1c7e76beffa110afb9efd56d7677`. Kein Hinweis auf verdrängte alte Materialanker oder veränderte Gewichte. Das Raster misst die Anfangsauswahl, nicht jede spätere Komposition.

**Langsame/schnelle Bewegung, UNRUHE und Morphing:** Die tatsächlichen Prozessorfahrten behalten in allen beobachteten Folgen dieselben Harmonie-IDs, Akkordslots, Grundtöne und Akkordtypen. Auch spätere Slots, regelmäßige Wiedereinstiege und Extreme bleiben erreichbar. Insbesondere gibt es keinen Nachweis einer pauschalen zusätzlichen Materialsperre oder Rücknahme der früheren musikalischen Öffnung durch die ausgeschaltete Palette. RISS-Gates und daraus folgende Flächen-/Vordergrundreaktionen sind absichtlich geändert; die inaktiven Artikulationsänderungen sind es nicht.

**Rhythmik und AUTO/manuell:** Kein veränderter Datenbestand, keine zusätzliche allgemeine Spielweise. Bei 1.648 Fällen bleiben die beobachteten geplanten Basisquellen exakt gleich. Die manuell gesetzten Spielweisen werden mit demselben Eingang direkt geprüft; die Unterschiede liegen in den genannten Besitz-/Wiedereinstiegsfamilien. U01 betrifft ausgerechnet eine geplante LF-Quelle und wird deshalb nicht versteckt.

**Melodik und Motivgedächtnis:** Keine neuen Motive und kein Austausch des Motivgedächtnisses. Die direkten längeren statischen und bewegten Aufnahmen schließen unverändertes und korrigiertes GS-/HM-Verhalten ein. Die A03-Änderung beeinflusst hörbare Gates und Antwort-/Vordergrundfenster; es wäre falsch, daraus vollständige melodische Bytegleichheit zu behaupten. Es wurde keine neue, unabhängig vom erläuterten Pfad belegte Motivblockade gefunden. Die Untersuchung beurteilt keine neue melodische Wiedererkennbarkeit durch bloße Notenzahlen.

**Stimmführung, Velocity und Dauer:** Die vollständigen Ereignisse wurden verglichen, einschließlich regulärer Folgevoicings nach RISS. Beispielsweise bleibt im ruhigen Williams-Kontrollfall `reference-s3-p2-z0-seed23-b32-j0` der gesamte MIDI-/CC-Strom exakt gleich; die Folge D → F♯m → D → F♯m → Bm → F♯m wird gleich ausgeführt. Andere Fälle ändern reale Gates, Artikulationen oder Voicings; ihre geänderten Events sind nicht aus der Bilanz entfernt. U01 weist eine konkrete neue Velocity-/Kurzgate-Folge aus.

**Rollen, Mute/Solo und Aktivierung:** Bei konstant ausgeschalteter Palette können die neuen Rollen die Basisinstrumente in den 84 Isolationen einschließlich geteilter Kanäle und Drums nicht verdrängen. Keine MIDI-Noten neuer Farbinstrumente werden als unhörbar herausgefiltert. Bei geteilten Kanälen wird pro physischer Taste ausgewertet. Das dynamische technische Einstellungsleck bleibt eine echte Ausnahme von dieser Unabhängigkeit.

**CC und Export:** Alle tatsächlichen Controllerwerte, Zeiten und Stop-Resets sind enthalten. 36 echte MIDI-Dateiexporte wurden direkt verglichen: **30 vollständig byte- und ereignisgleich**, sechs geändert (drei Barry, drei CUSTOM), passend zu den unabhängigen RISS-/Flächenkorrekturen. [EXPORT_COMPARISON.json](EXPORT_COMPARISON.json). Der Export wird vor dem bewegten Live-Verlauf aus den identischen damaligen Einstellungen erstellt; deshalb wird daraus **keine** neue Live-/Export-Gleichheit für zwei unterschiedlich angesteuerte Verläufe behauptet. OC-OFF-01 verändert auch echte Basis-CC-Zeitpunkte.

**Transport und Wiedereinstieg:** Sämtliche neuen direkten Transportfälle wurden ungefiltert erfasst. Kein beobachteter abweichender harmonischer Eintritt und keine neue hängende Note. Ein alter Herrmann-LB-Null-Gate beim Seek bleibt dokumentiert. Die bekannte Grenze eines kalten Einstiegs ohne Aufführungsvorgeschichte ist durch diese Vergleichsprüfung weder aufgehoben noch verschärft worden. Die Studio-One-spezifische Erkennbarkeit eines zweiten STOP ist hier keine neue Hostmessung.

## 6. Hörbeispiele und Entscheidung

[Sieben direkte A/B-Paare](listening/README.md), zusammen als [BASE_ORCHESTRA_AB.zip](BASE_ORCHESTRA_AB.zip). Sie stammen ausschließlich aus der tatsächlichen Prozessor-Ausgabe dieser Untersuchung. Enthalten sind ein exakt gleicher Williams-Kontrollfall, Barry und Neutral mit RISS, Dark-Synth-Quellgates, CUSTOM mit erhaltener LF, der Goldsmith-Klärungsfall und ein aktuelles Herrmann-Paar mit/ohne Änderung inaktiver Artikulationen. Keine neuen Tonfolgen zum Demonstrationszweck komponiert.

Die MIDI-Hördateien verwenden 960 PPQ; beliebige Samplepositionen werden auf maximal eine halbe Tickbreite gerundet. **Die CSV-Aufnahmen bleiben der samplegenaue Nachweis.** Tonale Instrumentierung und Balance liegen weiterhin bei der DAW. Die Hörbeispiele sind keine erneute Freigabe der Orchestral-Colours-Palette.

**Entscheidungsvorlage:** Die breite Basisfunktion ist nachweislich wesentlich besser erhalten, als eine pauschale Verwerfung der 5.0-Quellen nahelegen würde. Die Aussage „Palette AUS hat garantiert keinerlei Einfluss“ ist aber derzeit falsch. Vor einer solchen Zusage sollte ausschließlich OC-OFF-01 gezielt korrigiert und U01 geklärt werden. Die beauftragten RISS-/Ownership-Korrekturen sollten dabei nicht pauschal zurückgenommen werden. Ihr realer Texturunterschied ist anhand der A/B-Beispiele gesondert musikalisch zu beurteilen.

Dieser Auftrag endet mit Sicherung und Bericht. **Keine Korrektur dieser neuen Befunde, keine GUI-Rückentwicklung, keine neue Performance- oder Orchestral-Colours-Arbeit und kein neuer Produktbuild vorgenommen.**
