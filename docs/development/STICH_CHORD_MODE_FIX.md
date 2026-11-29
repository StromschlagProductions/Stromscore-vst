# Stich: Fest und Akkord – Korrektur auf Basis 866166c

## Ursache und betroffene Profile

Der Anwenderbefund wurde im tatsächlichen `StromscoreProcessor::processBlock` mit automatischer Materialauswahl reproduziert. Die Einstellung `stichModus` wurde korrekt aus APVTS übernommen; MIDI-Kanal, Instrumentenfähigkeitskatalog und harmonische Tonwahl waren nicht die Ursache der vollständigen Stille.

`Source/ScoreEngine.h::noteOn` enthielt seit Carpenter P1 (`0e857c4`) eine pauschale Sperre für `OutStich && !stichFixed`, sobald `sequenceStrategy` aktiv war. Diese Bedingung ist im heutigen Dark Synth weiterhin erfüllt: SCORE, 4/4, automatische Katalogharmonik und aktivierte Sequencer-Policy. Sie verwarf den bereits zeitlich geplanten tonalen Akzent unmittelbar vor der MIDI-Erzeugung. Der feste Trigger war ausdrücklich ausgenommen.

`Source/SequenceAdapter.h::sequenceEligible` weist ST dagegen überhaupt nicht dem Sequencer zu. Dieser Schutz reservierte folglich eine Rolle, für die es keinen alternativen tonalen Ausgabepfad gab. TU/AR/GS besitzen eigene Verbraucher; deren Schutz bleibt erhalten. Der Herrmann-Schichtpfad in `LayerAdapter.h` ist nicht Ursache dieser Dark-Synth-Sperre. Die vorhandenen anderen Profile waren im geprüften automatischen Betrieb nicht pauschal blockiert.

## Kleine Runtime-Korrektur

Die Sequencer-Sperre in `noteOn` betrifft jetzt weiterhin TU außerhalb seiner vorgesehenen Ausgabe, aber nicht mehr die unabhängige Stich-Akzentrolle. Kein Profil-Sonderfall, keine neue Engine und kein neuer Planer.

Unverändert bleiben `accents`, `stich`, `stichTone`, `accentMiddle`, `finalHit`, Einsatzwahrscheinlichkeiten, Aktivierungsschwellen, Zufallsindizes, Phrasenmarkierungen, Velocity und Notendauern. Der Modus wählt die Tonadressierung, nicht eine andere Ereignisstrategie.

- **Fest:** die eingestellte MIDI-Taste 0–127, ohne harmonische Transposition, Benutzeroktave oder Tonumfangsfaltung. Bestehende feste Trigger-Ausgabe bleibt erhalten.
- **Akkord:** der vorhandene kurze Grund-/vorgegebene Basstonakzent des aktuellen harmonischen Kontextes, anschließend Benutzeroktave und Tonumfang. Explizite Bassvorgaben werden weiterhin berücksichtigt. Der derzeitige Stich-Spielweisenkatalog erlaubt **eine Stimme** und kurze Noten; deshalb werden keine zusätzlichen Zwei- oder Mehrklänge erfunden. „Akkord“ bedeutet hier harmonisch geführter Akzent, keine neue Flächenspur.

Ein zusätzlicher synthetischer Registertest wies einen bereits vorhandenen Fehler des allgemeinen Fallbacks nach: Passt in einen Ein-Tasten-Bereich überhaupt kein zulässiger Ton, konnte ein flexibler Klang auf die Bereichsgrenze geklemmt und damit harmonisch verfremdet werden. Ausschließlich der **tonale Stich** verwirft jetzt diesen Fall. Ein zulässiger vorhandener Akkordton als Bereichsalternative bleibt möglich; geschützte Klangfarben behalten ihren strengeren bisherigen Oktavfaltungs-/Auslassungspfad. Andere Ausgänge und feste Trigger erhalten keine neue Tonwahlregel.

Die Tonfreigabe verwendet den bereits vorgesehenen Akzentton und vorhandenen Akkordmasken. Sie autorisiert keine beliebigen neuen Fremdtöne. Falls keine passende Registerplatzierung möglich ist, entfällt der betroffene Akzent. Das ist keine zusätzliche Ruhezone und keine Erhöhung der Aktivität.

## Reale Plugin-Ausgabe vor und nach der Korrektur

Je Kontext: zwölf Tonarten × beide Modi, jeweils 16 Takte, 48 kHz, 100 BPM, 4/4, XYZ 0,45/0,90/0,80, Variation 3, Aufbau/Fahrt AUS, unbegrenzter Szenenmodus. Abwechselnd freie beziehungsweise begrenzte ST-Register und Oktaven −1/0/+1. Alle Fälle verwenden automatische Auswahl, keine erzwungenen Katalogindizes. Zahlen sind Note-ons auf dem tatsächlich konfigurierten Kanal 7.

| Kontext | Fest vorher → nachher | Akkord vorher → nachher |
|---|---:|---:|
| Neutral SCORE | 228 → 228 | 228 → 228 |
| John Barry | 132 → 132 | 132 → 132 |
| Bernard Herrmann | 168 → 168 | 168 → 168 |
| John Williams | 192 → 192 | 192 → 192 |
| Ennio Morricone | 156 → 156 | 156 → 156 |
| Dark Synth | 156 → 156 | **0 → 156** |
| Neutral POP/ROCK | 228 → 228 | 228 → 228 |

Der automatische Prozessorvergleich umfasst 168 vollständige Fälle. Für alle 84 festen Fälle und die 72 tonalen Fälle außerhalb Dark Synth sind die erfassten MIDI-Ereignisse unverändert. Bei Dark Synth bleiben alle anderen Kanäle unverändert; die wiederhergestellten tonalen ST-Ereignisse besitzen exakt die Zeitpunkte, Gates und Velocities der bisherigen festen Akzente. Alle zwölf Transpositionen erhalten die entsprechende relative Tonklassenfolge. Die Zeitdarstellung dieses Prozessor-/SMF-Vergleichs ist 960 PPQ; ergänzende Generatorregressionen vergleichen vollständige Samplepositionen und Ereignisreihenfolge.

Nachweis: `stich-mode/PROCESSOR_COMPARISON.json`, Vergleichsskript `scripts/compare_stich_modes.py`, Testtreiber `Tests/StichProcessorTests.h`. Die komprimierten Prozessortraces enthalten auch die unveränderten Begleitkanäle, nicht nur ST-Zählwerte.

Konkreter Dark-Synth-Fall in D, Benutzeroktave +1: Die ersten tonalen Akzente liegen bei `(Position, MIDI-Note, Dauer, Velocity)` auf `(0, 62, 480, 104)`, `(10800, 66, 480, 104)`, `(15360, 67, 480, 104)` und `(23040, 69, 480, 104)`. Position und Dauer sind 960-PPQ-Ticks; 480 Ticks entsprechen hier 300 ms. An denselben Stellen spielte der feste Modus vorher und nachher Taste 37 mit denselben Gates und Anschlagsstärken. Der bisher vollständig verworfene tonale Pfad erhält damit eine tatsächlich hörbare harmonische Tonfolge, keine zusätzlichen rhythmischen Einsätze.

## Prüfungen

- **69/69 Kernregressionen bestanden** (1.639,60 s), einschließlich historischer musikalischer Vergleiche, Zeitbasis, Transport und der neuen Stich-Prüfung.
- **12/12 tatsächliche Prozessorprüfungen bestanden** im vollständigen seriellen Abschlusslauf (253,27 s). Der neue Stich-Prozessortest bestand zusätzlich bereits separat.
- **13/13 ASan/UBSan-Prüfungen bestanden** (344,68 s), Leak-Erkennung und Fehlerabbruch aktiv. Einschließlich `Stich`, `RealtimeNeutrality`, Dark Synth, Schichten, Sequencer, Motive, Pedale und Zeitplanung.
- **939/939 vollständige feste MIDI-Bytevergleiche gegen 866166c bestanden**, keine übersprungenen Katalogfälle. Nachweis: `stich-mode/FIXED_MIDI_REGRESSION.json`.
- **168/168 automatische Vorher-/Nachher-Prozessorfälle geprüft**, einschließlich Live-/SMF-Gleichheit und aller zwölf Transpositionen; die beabsichtigte Änderung ist auf den zuvor blockierten tonalen Dark-Synth-Stich begrenzt. Hinzu kommen die gezielten Register- und Transportfälle.
- **7/7 Paketprüfer-Tests bestanden. Linux-VST3 gebaut.** Validierter Katalog und generierte Header bleiben unverändert.
- Der Windows-DEV-Workflow erzwingt Windows-Regressionen, Paketprüfung und **pluginval Strictness 8** vor Bereitstellung des Downloadartefakts. Das endgültige CI-Ergebnis wird zusammen mit dem Download gemeldet.

Neue gezielte Prüfungen:

- `StichTests`: beide Modi in allen zwölf Tonarten und Profilen; zulässige und nicht darstellbare enge Register; feste Trigger unabhängig von Oktave/Register; beide Follow-Zustände im synthetischen Harmonie-/Registertest; sichere Note-on/off-Bilanz und keine Allokationen während Generatorverarbeitung.
- `ProcessorStichModes`: tatsächliche APVTS-/Plugin-Produktion, Live-/SMF-Vergleich, Mono-Notenbesitz, Oktaven und Register, Umschalten im laufenden Transport, Profilwechsel, Seek/Loop, Stop, Blockgrößen 64/1024 sowie feste Grenztasten 0 und 127 auf alternativem Kanal 13. MIDI-Erfassung erfolgt außerhalb der C++-/C-Heap-Wächter des Audioaufrufs.
- Vollständige feste MIDI-Regression: bestehendes `scripts/compare_realtime_midi.py` mit identischen Testtreibern gegen die Header von `866166c` und dem korrigierten Stand. Absolute Samplepositionen, Reihenfolge, sämtliche Noten und CCs werden verglichen.

Ein erster parallel gestarteter Prozessor-Regressionslauf meldete bei `ProcessorHerrmann` eine Live-/Export-Abweichung. Der anschließende serielle Lauf besteht für diesen Test. Die bestehenden Exporte verwenden dieselbe temporäre Namensgebung (`Stromscore Score … Takte.mid` mit nicht atomarem `getNonexistentChildFile`). Die Prozessorprüfungen erhalten deshalb einen gemeinsamen CTest-Ressourcenlock um ihre vollständigen Export-/Lese-/Löschvorgänge. Das koordiniert parallele Tests, verändert aber weder den Produktions-Exportpfad noch musikalische Daten. Mehrere gleichzeitig gestartete externe Testläufe beziehungsweise gleichzeitige Anwenderexporte verschiedener Prozesse sind durch diesen CTest-Lock nicht abgesichert.

## Performance und musikalische Grenzen

Die Optimierungen aus `866166c` bleiben erhalten: `outputDescription`, konstante Instrumentenstammdaten, `placeAuthoredMotif` und die bereits umgestellten Verbraucher werden nicht verändert. Die Runtime-Änderung bleibt auf den Stich-Zulassungs-/Registerpfad in `noteOn` beschränkt. Keine neuen Heap-Allokationen, Dateizugriffe, Locks oder veränderlichen globalen Caches im Audiothread.

Dieses Paket behauptet keine zusätzliche CPU-Verbesserung oder Beseitigung der im Performance-Bericht dokumentierten seltenen Spitzen. Durch die Fehlerkorrektur werden die zuvor verworfenen tonalen Dark-Synth-Noten tatsächlich verarbeitet; das ist die beabsichtigte funktionale Abweichung.

ST bleibt ein sparsamer Akzent. Niedrige Intensität, Mute/Solo, fehlende spielbare Register oder musikalisch vorgesehene Pausen dürfen weiterhin zu Stille führen. Die Korrektur erzwingt weder zusätzliche Anschläge noch eine permanente Rolle. Externe Patchfähigkeiten können weiterhin nicht automatisch erkannt werden.

Die drei vorhandenen Follow-Schalter gehören zu Fläche, Bass und Arpeggio. ST besitzt keinen eigenen Follow-Schalter: Im Akkordmodus verwendet er weiterhin den aktuellen harmonischen Kontext, auch wenn eine Begleitrolle auf ihrem Grundakkord bleibt. Diese bestehende Zuordnung wurde nicht verändert.

Windows-DEV-Build, kein offizielles Release und kein Tag. Nach dem geprüften Build Entwicklungsstopp für die musikalische Dark-Synth-Abnahme.
