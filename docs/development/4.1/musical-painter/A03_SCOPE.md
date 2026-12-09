# A03 – einzeln geprüfte Vierer-Korrekturen und bewusste Zurückstellung

## Tatsächliche Ursachenprüfung

Alle acht natürlichen Fälle mit den 15 im Bestandssicherungsbericht verbliebenen Null-Gates wurden auf privaten, unveränderten 600748d-Headerkopien reproduziert. Ausschließlich Diagnoseausgaben wurden ergänzt. Die vollständigen Noten-/Zeit-/Velocity-Multimengen entsprechen **8/8** den tatsächlichen Prozessoraufnahmen. [Rohtraces und Parität](validation/old-zeros/REPRODUCTION.json).

- **13 Barry-LB-Ereignisse:** `BassPedal` ist ausdrücklich „liegt (in sustained), bei viel Intensität zusätzlich ein Puls“. Der zusätzliche KB-Puls wurde aber vom allgemeinen Auto-Kurz/Lang-Ablöser wie ein Wechsel der Spielweise behandelt und beendete den gerade eingeführten gültigen Liegeton. Die Werte sind nicht Folge einer neuen Auswahl: Bei q47 liegen im Trace sowohl strukturell als auch rhythmisch BassPedal (12), Y0,725 und derselbe musikalische Kontext vor. Die KB-Ausgabe MIDI50/Velocity78 beendete den gleichzeitigen LB-Anschlag MIDI50/Velocity85. Der Puls bleibt nun die zusätzliche Geste des gewählten Orgelpunkts; kein Wechselraster, keine Schwelle, keine Tonfolge und keine Puls-Velocity geändert. Hörbare Folge: der vorgesehene Liegeton bleibt unter seinen bereits vorhandenen Pulsen bestehen. Dadurch können längere LB-Gates und andere tatsächliche CC-Verläufe entstehen. Manuelle BassPedal-Einstellungen wurden vom alten Auto-Ablöser ohnehin nicht betroffen.
- **Ein Neutral-GS-Ereignis:** Ohne Motivfunktion erzeugte der harmonische Revoicer unmittelbar am Beginn der bereits geplanten freien Linien-Atempause noch einen Ersatzanschlag. Die vorhandene `freeLinePhrase`-Atempause wird vor genau dieser Ersatzartikulation berücksichtigt. Die Pause bleibt erhalten; keine neue Mindestnotendauer und keine zusätzliche Linie.
- **Ein Herrmann-LB-Ereignis beim bekannten Seek/Loop:** Chase verwendete noch den alten Schichtplan und rekonstruierte einen Ton, dessen Quelle die direkt anschließende Zielvorbereitung wieder entfernte. Bereits bekannte Schichtziele werden jetzt vor ihrer Chase-Rekonstruktion durch den vorhandenen `prepareLayers`-Pfad aktualisiert. Kalte neue Aufführungen (`layerHarmony==0`) behalten ihre bisherige Reihenfolge. Kein neues Zeit- oder Planmodell.

Zusätzlich wird die bereits in 4.x vorhandene eigenständige Sequenz-/Ereignisquelle ihrem eigenen Verbraucher überlassen. Ihr Schutz vor einer zweiten normalen Morph-Realisierung hängt nicht länger von einer zugleich aktivierten harmonischen Schichtstrategie ab. Das ist der eigenständige A03-Quellenbesitzfehler, keine neue Motivfunktion.

## U01 ist kausal isoliert und ausgeschlossen

Private faktorielle Vierer-Versuche unterscheiden Quellenbesitz, nachgezogene Vordergrundvorbereitung und frühe Schichtbasszulassung. Die breite nachgezogene Vordergrundvorbereitung erzeugt **auch auf 600748d ohne Piano/Blech** die unerwünschte Goldsmith-LF-Zwischenartikulation bei q76: MIDI38/57/62 zuerst Velocity81, nach256 Samples erneut Velocity88. Der private Ausgangsversuch entspricht vollständig den tatsächlichen 4.x-Noten des Falls `unavailable-s6-z0-p9`. [Parität](validation/a03-experiment/GOLDSMITH_BASELINE_PARITY.json), [Faktorresultate](validation/a03-experiment/RESULTS.json).

Diese Umordnung wird **nicht übernommen**. Ebenso wenig die daran gekoppelte pauschale Vordergrund-/Dialogprüfung auf erst anschließend aktualisierten Rollenständen. Die betroffenen älteren Vordergrund-Null-Gates werden nicht als beseitigt deklariert; eine sichere spätere Einzelkorrektur ohne diesen LF-Effekt bleibt zurückgestellt. Bestand hat Vorrang vor einer kleinen Null-Gate-Zahl.

Die engeren neuen Eingriffe wurden einzeln gegen dieselben natürlichen Barry-, Neutral-, Herrmann- und Goldsmith-Verläufe geprüft. Quellenbesitz/freie Linienpause verändern Goldsmith nicht; auch Pedalpuls und bekannte Zielvorbereitung verändern seinen Kontrollfall nicht. [Lokale Versuche](validation/local-experiment/RESULTS.json), [Seek-Zielversuch](validation/local-experiment/SEEK_DESTINATION_RESULTS.json).

## Nicht übertragen

- Acht Piano-/alte-Träger-Übergaben aus 5.0: Keine entsprechenden Instrumente oder Pfade in 4.1.
- Erweiterte frühe Kurz-Schichtbass-Ausführung aus dem Palette-EIN-Kontext: In den entsprechenden Vierer-Prozessoraufnahmen dieser Matrix kein eigener Fehlernachweis; keine vorsorgliche Übernahme.
- Globale Umordnung von musikalischer Vorbereitung, Trägern oder Vordergrund. Keine globale Null-Gate-Filterung, keine nachträgliche künstliche Gate-Verlängerung.
- Artikulationen, technische Keyswitch-Ereignisse, Instrumentenprofile oder andere Orchestral-Colours-Zustände.

## Gezielte Tests

`MusicalPainterCorrections` prüft natürliche Vierer-Verläufe einschließlich RISS, Barry-Pedal/Puls, Neutral-Atempause und Herrmann-Seek/Loop. Die drei neuen lokalen Fehlerfälle besitzen positive Gates. Ein Golden-Test schützt den **vollständigen Goldsmith-LF-Ereignisstrom** aus 600748d, einschließlich Tonhöhen, Zeitpunkten und Velocities (FNV64:6898870309586024904). Keine Callback-Allokation und keine unbalancierte physische Note. Die gemeinsame tatsächliche 1.649-Fälle-Prüfung ist separat abgeschlossen: ausschließlich13 zusätzliche A03-Fälle gegenüber dem isolierten RISS-Stand, sämtliche Harmonieverläufe identisch und U01 vollständig MIDI-/CC-identisch. Alle15 hier untersuchten lokalen alten Null-Gates sowie zwei zusätzliche AR-Null-Gates entfallen;271 andere alte Vordergrund-Null-Gates bleiben ausdrücklich zurückgestellt. [Endbericht](IMPLEMENTATION.md), [vollständige A03-Ereignisdifferenzen](A03_ACTUAL_DELTAS.json).
