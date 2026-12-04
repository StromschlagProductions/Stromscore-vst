# Auftrag 15 – Organische musikalische Übergänge

4. Dezember 2026. Branch `develop/stromscore-4.0`, Ausgangspunkt `c59ccbd`.
Version **4.0 DEV**. Umsetzung und gezielte lokale/Windows-Prüfung abgeschlossen.
Produkt-/Teststand **2d03a89**, nachfolgende Ergänzungen ausschließlich Dokumentation.
Der gemeinsame geprüfte Windows-Build und Download sind in
[TESTBUILD_15.md](TESTBUILD_15.md) nachgewiesen: 33/33 gezielte CTests, 9/9 LIVE,
pluginval Strictness8 SUCCESS, 7/7 Paketprüfer und rückgeladenes ZIP geprüft.
Eine akustische Anwenderabnahme steht aus.

## Tatsächlich implementiert

Der vorhandene CUSTOM-Produktionspfad besitzt jetzt eine begrenzte gemeinsame
Übergabeentscheidung: Anfragezeit, fester metrischer Termin und Endzeit der
beteiligten Rollen. `MaterialHandover`/`RoleHandover` in
`Source/MusicalTransition.h` enthalten dafür ausschließlich Tick-Daten und
Kennzeichnung eines vollständig passenden Zellenendes. Keine zweite Engine,
keine neue musikalische Vorlage und kein zusätzlicher unabhängiger Scheduler.

`Generator::changeDeadline()` verwendet das aktuelle Metrum und WECHSEL.
SCHLAG bedeutet die vorhandenen metrischen Gruppen, auch bei zusammengesetzten
und ungeraden Takten; TAKT/2/4 verwenden absolute Taktgrenzen. Ein laufender Wunsch
bekommt einmal seinen Termin. Weitere gültige Zielwünsche ersetzen das Ziel,
verschieben diesen Termin aber nicht immer weiter. Rücknahme, gleiche Identität
und HARMONIE HALTEN behalten ihre bisherigen Bedeutungen.

`resolveFavoriteInput()` in `CustomIdentityAdapter.h` ermittelt aus tatsächlich
begonnenen Figuren die letzte vollständige Teilgrenze innerhalb dieses Budgets.
Eine zu lange Figur kann den Wechsel nicht mehr unbegrenzt verzögern. Begleitzyklen
dürfen bis zur letzten passenden Grenze weiterlaufen; sie verstummen nicht bereits
am ersten Zellenende einer langen Wartezeit. Ein begonnenes Motiv darf früher
abschließen. Passt ein freier melodischer Gedanke nicht vollständig hinein, wird
seine aktuelle Note begrenzt beendet und eine Atempause gelassen. Unabhängige
GS-Sequencer werden dabei als rhythmische Träger behandelt.

Am Zieltermin übernimmt weiterhin der normale Ziel-Performer. Er entscheidet,
welche neuen Rollen tatsächlich sofort beginnen und welche gemäß ihrem eigenen
Rhythmus später einsetzen. Es gibt keinen obligatorischen Tutti-Einsatz,
Übergangsakzent oder zusätzlichen Akkord.

## Tatsächlich klingende Töne und Rhythmusträger

Alte LF-/LB-Ansprüche werden für genau die erste Zielausführung als Kandidaten
behalten. Der Ziel-Performer kann ausschließlich dieselbe physische Note auf
demselben Ausgang/Kanal übernehmen, nachdem seine üblichen Harmonie-, Register-,
Fähigkeits-, Dichte- und Benutzerprüfungen erfolgreich waren. Eine gemeinsame
Tonklasse allein genügt ausdrücklich nicht. Unübernommene Kandidaten werden im
gleichen Ereignis freigegeben. Alte Pedal-/Layer-Autorität wird nicht ins neue
Material übertragen; ein Zielpedal benötigt seine eigene gültige Autorisierung.

`noteOn()` führt einen übernommenen Anspruch ohne OFF/ON weiter. Die bestehende
Ausdruckslogik erkennt die verbundene klingende Rolle. Ihr Kurvenanschluss wird
über die vorhandene ExpressionGesture fortgeführt; das Ausdrucksmodell wurde
nicht verändert. Neue Phrasen dürfen einen neuen passenden Gestenbezug bekommen,
ohne einen künstlichen Notenangriff oder globalen CC-Reset einzuführen. CC ist
weiterhin kanalbezogen und kann keine getrennte Dynamik einzelner Akkordtöne
auf demselben Kanal erzeugen.

Die zuvor tatsächlich gehörte Lage wird der vorhandenen Eintrittsstimmführung
übergeben. Der tatsächliche Ziel-Akkordslot wird gespeichert; ein vorausblickender
Motivaufruf darf ihn nicht versehentlich bestimmen. Verfasste Voicings, Polychorde,
geschützte Dissonanzen, Slashbässe und die bestehende Harmoniedefinition werden
nicht vereinfacht. Vor neuen Angriffen werden veraltete Ansprüche freigegeben,
damit beispielsweise ein sechsstimmiger Patch nicht kurzfristig sieben Stimmen
zugewiesen bekommt.

Unveränderte unabhängige Sequencer bei identischer harmonischer Grundlage können
Quelle, Ursprung, letztes Ereignis und Schutzfenster behalten. Voraussetzung sind
passende Zielreferenz, Tonart, Kanal, Oktave, Follow, wirksamer Tonumfang und
Eignung. Die normale vollständige Ziel-Kontextprüfung bleibt zuständig. Bei einem
anderen Ziel dient die vorhandene frühere Sequenz nur als begrenzter Eintrittshinweis
an `selectSequence()`/`transitionOrigin()`. Kein globaler Phasenreset.

## Zwei konkrete Zeitfehler

1. **CUSTOM ignorierte WECHSEL:** Die längste alte Figur bestimmte die Übernahme.
   Jetzt bestimmt WECHSEL das verfügbare Budget; Figuren werden darin geordnet beendet.
2. **Dark Synth, normales XYZ:** Ein bewegter Bass konnte am gewünschten Punkt
   wechseln, während unabhängige Harmonie am nominellen Phrasenanfang ausgesperrt
   blieb. Tatsächlich beobachtete XYZ-Bewegung erlaubt nun diesen bestehenden
   harmonischen Wechselpunkt. Die Auto-Bass-Präferenzübergabe verwendet dasselbe
   Rasterbudget. Ein wirklicher harmonischer Konflikt erfordert weiterhin sofortige
   sichere Ablösung. Ohne neue XYZ-Bewegung bleibt die lange stationäre Entwicklung
   unverändert; Auswahlgewichte und Katalog wurden nicht geändert.

Zusätzlich wurde eine durch die neuen Termine sichtbar gewordene Rundungsgrenze
im CUSTOM-Dispatcher korrigiert: Fällt der gerundete Grenzsample genau auf das
Blockende, darf die alte Planung nicht bereits auf den früheren letzten Sample
geklemmt werden. Die neue Seite wird am richtigen gerundeten Hostsample mit
nominalem Tick aufgerufen. Das beseitigt fehlende beziehungsweise blockabhängige
erste Einsätze insbesondere in 5/8 bei 97 BPM. Kein genereller Schedulerumbau.

## Custom-Unruhe

Parameter-ID, gespeicherter Wertebereich 0–1, Standardwert und musikalische
Zusatzspannungsberechnung bleiben unverändert. Anzeige/Hosttext: **80–100**,
80 unveränderte gespeicherte Spielart, 100 maximale Zusatzunruhe. Text mit einer
Nachkommastelle bei Bedarf, damit Host-Roundtrip nicht auf 20 Schritte quantisiert;
deutsches Dezimalkomma wird akzeptiert. Feld/Builder/Mausrad verwenden dieselbe
5-fache normierte Empfindlichkeit; Drehweg 50 statt 250. Normale Z-Achse unverändert.
Beide Themes und vorhandene Skalierungen wurden nativ geprüft. Kein Layoutumbau.

## Reproduzierbare Produktionsvergleiche

Unter [auftrag15/validation](auftrag15/validation) liegen vollständige Ergebnisse,
Rohdaten, [MIDI-A/B](auftrag15/validation/MIDI_AB.zip),
[Lesanleitung](auftrag15/validation/MIDI_AB_README.txt) und
[Noten-/CC-Grafiken](auftrag15/validation/TRANSITIONS_AB.pdf).

79 Renderings **je Seite**, jeweils 24 Takte, 4/4, 100 BPM, 48 kHz, Seed 0,
Dichte 100, Auto-Spielweisen, keine begrenzte Szene/Fahrt/Aufbau. Ausgangspunkt
ist der tatsächliche Produktionsgenerator, nicht das isolierte Abspielen einer
erzwungenen Katalogposition. CUSTOM-Ziele werden vorher aus 16 tatsächlich
gespielten Takten erfasst. 75 ursprüngliche Auftrag-14-Referenzen werden unverändert
wiederverwendet; vier weitere Vergleiche beginnen mit einer nachweislich klingenden
Barry-Fläche, weil die ursprüngliche Neutral→Synth-Referenz unmittelbar vor der
Anfrage bereits keine LF-Note besaß.

Erste Anfrage bei q17,5 = 10,5 Sekunden. Gemessene CUSTOM-Übernahme:

| Fall | Vorher Schlag/Takt/2/4 | Jetzt Schlag/Takt/2/4 |
|---|---|---|
| Barry→Herrmann | 8,7 / 8,7 / 8,7 / 8,7 s | 0,3 / 1,5 / 3,9 / 8,7 s |
| Williams→Goldsmith | 3,9 / 3,9 / 3,9 / 3,9 s | 0,3 / 1,5 / 3,9 / 8,7 s |
| ursprüngliche Fläche→Dark Synth | 3,9 / 3,9 / 3,9 / 3,9 s | 0,3 / 1,5 / 3,9 / 8,7 s |
| dramatisch→ruhig | 3,9 / 3,9 / 3,9 / 3,9 s | 0,3 / 1,5 / 3,9 / 8,7 s |
| tatsächlich gehaltene Fläche→Dark Synth | 8,7 / 8,7 / 8,7 / 8,7 s | 0,3 / 1,5 / 3,9 / 8,7 s |

Konkrete physische Beispiele, C4=MIDI60:

- Barry→Herrmann, vier Takte: LF `[60,76,53,69]` → `[78,72,75,69]`.
  A4/MIDI69 klingt von q0 über q32 bis q40 ohne Neuanschlag weiter.
  Vorher OFF/ON auf A4. Beim kürzeren Schlagwechsel bleibt A4 ebenfalls geeignet;
  bei zwei Takten ist stattdessen E5 der passende tatsächlich gehaltene Ton.
  Im selben Vier-Takt-Beispiel fiel LF-CC11 vorher innerhalb der nächsten halben
  Sekunde auf 50; jetzt bleibt es bei 127. CC1 bleibt bei 47–49 statt des vorherigen
  Neueinsatz-Abfalls bis 26. Dies ist ein konkreter Gestenanschlussnachweis,
  keine neue CC-Kurve oder allgemeine Vorgabe eines konstanten Dynamikwertes.
- Tatsächlich gehaltene Barry-Fläche→Dark Synth, vier Takte: C4 kann weiterklingen.
  Bei kurzem Schlagbudget ist ein geordneter Kontrast ohne geeigneten Liegeton zulässig.
- Morricone dunkel→hell: vorhandene E4-/A5-Bindung bleibt erhalten; kompletter
  normaler Ereignisstream dieses Falls unverändert.
- Normal Dark Synth, vier Takte: vorher Basswechsel q18, harmonischer Wechsel erst
  q48; jetzt beide am vorgesehenen q32. Keine Erhöhung der harmonischen Wechselrate
  bei stationärem XYZ.
- Drei rasch wechselnde CUSTOM-Ziele: tatsächlich verworfene Ziele werden nicht
  später nachgeholt. Bei Schlag darf ein zum jeweiligen Termin wirklich noch
  aktueller Zwischenwunsch natürlich hörbar werden.

**33/36 normale vollständige MIDI-Streams bytegleich**, einschließlich Controller.
Nur Dark Synth Takt/2/4 ändern sich gezielt. Alle erfassten Zielmaterialien vor/nach
identisch. Zusätzlich **8/8 stationäre 128-Takt-Streams** aller Stile einschließlich
CC bytegleich zur Referenz. **158/158 physische Notenbilanzen** ausgeglichen,
keine doppelten physischen Note-ons oder fehlenden Note-offs. Die Rohdaten benennen
auch erlaubte Gateverkürzungen; diese sind kein Fehlerzähler oder Aktivitätsziel.

Die SMF-Hördateien werden offline mit 960 PPQ aus den tatsächlich ausgegebenen
Sampleereignissen erzeugt (höchstens 0,5 Tick Rundung). Das ersetzt nicht den realen
Exportnachweis: `ProcessorCustomStyle` prüft unabhängig tatsächlichen Live-Prozessor
gegen `renderMidiFile()` bei allen vier WECHSEL-Werten und 128/1024 Samples.

## Gezielte technische Prüfung und kritisches Review

- Finale lokale Tests: **3/3** Kern-/Custom-/Bass-Tests und **11/11** gezielte
  Prozessorgruppen bestanden. XML und vollständige Logs unter `validation/local/`.
- Neue `MaterialHandovers`: alle vier Termine, zwölf Transpositionen, 4/4, 3/8,
  5/8, 7/8, Swing 0/0,4, 127/1024 Samples, reale acht Stilquellen, endliche
  LF-Polyphonie, Mute/Solo, manuelle Spielweisen, Register/Oktave/Follow,
  gemeinsame MIDI-Kanäle, eigene Akkorde, Hold, Stop/Neustart/Rückwärtsseek.
- Unabhängige Phase separat geprüft: geeignetes, validiertes bereits laufendes
  AR-Material behält seinen Ursprung bei identischer harmonischer Zielgrundlage.
  Diese gezielte Zustandsfixture ist von den unveränderten Produktionsbeispielen getrennt.
- NoAllocations-Wächter umfasst tatsächliche `process()`-Aufrufe der neuen Tests.
  Neue Runtime-Daten: feste Arrays/Optionals, bestehende Claims und Katalogreferenzen;
  keine Dateiarbeit, Locks oder Heap-Allokationen im Audiothread hinzugefügt.
- Gleichzeitige Ablösung: alte Releases vor neuen Angriffen, nicht übernommene
  Kandidaten im gleichen Ereignis freigegeben. Reset/Stop entfernen den temporären
  Zustand. Keine zusätzliche dauerhafte MIDI-Ownership.
- Bestehende Ausdrucks-, CC-Reset-, LIVE-, Zustands-, Dichte-, Harmony-Hold-,
  Custom-JAM- und Ownershipprüfungen bestanden. GUI beide Themes/Skalierungen.
- Musikalische Payload/Reihenfolge muss blockgleich bleiben. Bestehende maximale
  Ein-Sample-Rundung bei nichtganzzahligen Swing-/Tempogrenzen wird getrennt
  geprüft; keine musikalische Noten- oder Controllerabweichung als Toleranz erlaubt.
- Katalog, normale Auswahlgewichte, Dichte, Expression-Modell, LIVE-Partnerrepository,
  Version und musikalische Favoritenformate wurden nicht geändert.

Keine vollständige Linux-/Sanitizer-Abnahme wiederholt. Der gemeinsame Windows-
DEV-Build mit gezielter Prüfung, Paketprüfung und pluginval Strictness 8 ist
erfolgreich abgeschlossen; Originalergebnisse stehen im Testbuild-Bericht.

## Grenzen und Hörabnahme

Es handelt sich um eine begrenzte Überleitung vorhandenen Materials. Keine neu
komponierten Überbrückungsphrasen, Stinger, zusätzlichen Harmonien oder Registertricks.
Ein knapper Termin kann einen langen Gedanken nur musikalisch begrenzt ablösen,
nicht rückwirkend vollständig auskomponieren. Nicht jede Paarung besitzt einen
gemeinsamen physischen Ton. Verfasste Zielvoicings haben Vorrang vor maximaler Bindung.
Ändert sich nach begonnenem Auslauf das Ziel erneut, kann bereits verklungene
Vorbereitung nicht rückgängig gemacht werden. Keine permanente Hybrididentität.

Die dokumentierten Notenbindungen, Zeitpunkte und Sicherheitsbefunde sind technisch
nachgewiesen. Ob Übergänge in der jeweiligen DAW-Instrumentierung tatsächlich
unauffällig und musikalisch überzeugend klingen, entscheidet erst die praktische
Hörabnahme. Bitte MIDI-A/B und Windows-Build mit identischen Patches/CC-Zuordnungen
vergleichen. Danach Entwicklungsstopp gemäß Auftrag.
