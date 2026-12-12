# 4.2 DEV – gesicherter Arbeitsbeginn

Grundlage: Release v4.1/e7748438c; Dokumentationsnachfolger c2cd175ef.
Arbeitsbranch: develop/stromscore-4.2. main und v4.1 bleiben unverändert.

Der vollständige verbindliche Auftrag steht unverändert in AUFTRAG.md.

## Tatsächlich geprüfte Einstiegspunkte

- renderMidiFile in PluginProcessor.cpp erzeugt eine neue Aufführung mit currentSettings; Oktaven werden dort bereits übernommen. Keine zusätzliche Transposition ohne konkrete MIDI-Reproduktion einführen.
- 64-Takt-Grenzen existieren beim Wiederherstellen von exportTakte und in requestedQuarters. Der GUI-Klick schaltet bisher 8/16/32 weiter.
- MidiDragBox::mouseDrag ruft render derzeit synchron auf dem GUI-Thread auf. Die bloße Anhebung der Grenze wäre deshalb keine abgeschlossene sichere Lösung. Einstellungen und CUSTOM-/Drum-Dokumente müssen vor dem Workerstart konsistent übernommen werden.
- Die Trackauswahl verwendet initiale Kanalnamen und kann leere Namenslisten verwerfen. Vor einer Korrektur tatsächliche später erzeugte Kanalereignisse prüfen.
- processBlock sammelt die endgültigen Slice-Ausgaben; processSlice beendet die Drum-Zusammenführung vor seiner Rückkehr. LIVE-Rückmeldungen sind separat auf ihre tatsächliche MIDI-/Netzwerk-Ausgabe zu prüfen, bevor der Mitschnitt eingehängt wird.
- Mitschnitt darf den Generator nicht zurücksetzen, erneut aufrufen oder Noten im tatsächlichen Ausgang zur Aufnahmeinitialisierung/-beendigung verändern.

## Noch vollständig offen

Asynchroner generativer Export (1–4096), Fortschritt/Abbruch, unveränderlicher Export-Snapshot, bounded vorallozierter Mitschnitt mit sauberer threadübergreifender Lebensdauer, Anfangsrekonstruktion, monotone Aufnahmetimeline über Seek/Loop/Tempo, separate Mitschnittwiedergabe, kompakte GUI, Regressionen/Performancevergleich und Windows-DEV-Auslieferung.

Keine Runtime-/GUI-Änderungen und kein 4.2-Build ausgeführt. Die bisherigen Release-Nachweise sind keine Abnahme der neuen Funktionen.

## Umgebung

Bei Arbeitsbeginn nur rund 35 MiB freier Platz auf dem Workspace-Dateisystem. Vor Compilerläufen ausreichend Platz schaffen; bestehende Referenz-Worktrees und Prüfarchive nicht ungezielt löschen. Der Entwicklungsauftrag ist dadurch nicht als abgeschlossen zu betrachten.
