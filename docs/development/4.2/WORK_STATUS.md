# 4.2 DEV – gesicherter Integrationsstand

Grundlage: unverändertes offizielles Release v4.1/e7748438c. Arbeitsbranch develop/stromscore-4.2; main und v4.1 bleiben unangetastet. Der vollständige Auftrag steht in AUFTRAG.md.

Implementiert: freier asynchroner MIDI-Export (1–4096 Takte) mit Snapshot, Fortschritt und Abbruch; begrenzter Mitschnitt der endgültigen MIDI-Ausgabe; private Anfangsrekonstruktion und sichere Take-Enden; monotone Aufnahmetimeline über Host-Sprünge; separate Wiedergabe ohne Generator; kompakter MIDI/REC/Wiedergabe-Bereich. Versionskennung 4.2 DEV.

Lokal erfolgreich abgeschlossen: 61 direkte tatsächliche Prozessorverläufe gegen eingefrorene 4.1, jeweils aus/REC (183 Ausführungen), sowie 36 direkt gepaarte generative Exporte. Alle vollständigen geordneten musikalischen MIDI-/CC-Bytes gleich. Hostaufnahme einschließlich aller elf Stile und CUSTOM, 44,1/48kHz, 64/128Samples, spätem Drum-Kanalwechsel sowie C-/C++-Heap-Guards bestanden. Buffer/Session/Datei/Wiedergabe, 4096-Takt-Export, Projektpersistenz und GUI-Prüfung bestanden. Buffer unter ASan/UBSan erfolgreich; Paketprüfer 7/7. Dreiminütiger tatsächlicher Morricone-Take und Rohdaten dauerhaft im Repository. Beide Themes, drei Skalierungen und Aufnahmezustände tatsächlich gerendert und betrachtet.

Windows-Release-Build und Abnahme laufen auf Produktstand b5defb72a: Actions 48949076230. Dokumentationsnachfolger ändern weder Source noch Tests. Die ersten beiden CI-Vorläufe wurden zugunsten korrigierter neuer Diagnose-/GUI-Testaufrufe vor der Abnahme abgebrochen; sie sind keine erfolgreichen Builds. Noch offen: abschließende Windows-Ergebnisse, Release-Performancevergleich, pluginval Strictness8, Paket-/Downloadprüfung. Bis dahin ausdrücklich keine fertige Auslieferung.

Ressourcen: 2.097.152 Kanalereignisse plus 2.096 reservierte Abschlussereignisse und 65.536 Tempo-/Taktkontexte, ca. 49,55 MiB pro vorallokiertem Take. Vorallokation nur beim expliziten Scharfstellen auf dem GUI-Thread. Alte Takes bleiben bei Writer/Wiedergabe durch gemeinsame unveränderliche Eigentümerschaft erhalten; maximal vier Takes bei überlappender Vorbereitung/Wiedergabe/Export, etwa 198,2 MiB zuzüglich MIDI-Dateierzeugung. Keine dauerhafte Aufnahme, keine Dateioperationen oder Locks im Audio-Pfad.

Workspace: ausschließlich reproduzierbare alte CMake-/Objektdateien, Shared-Code-Archive und alte Test-/CMake-Hilfsprogramme bereinigt. Quellen, Referenzen, Prüfergebnisse, installierbare Plugins und gesicherte Entwicklungsergebnisse wurden erhalten.


## Finaler Sicherheitsrandfall

Produktstand e9d236f52 ergänzt in der neuen Mitschnittfunktion das sichere Ende von Sostenuto/Hold2 (CC66/69) neben Sustain (CC64), ausschließlich wenn die betreffenden Pedale im Take tatsächlich betätigt wurden. Ein Note-off allein kann solche Instrumentenstimmen nicht beenden. Reserve dafür nun 2.096 Abschlussereignisse. Keine Änderung der Live-Controller oder musikalischen Engine. Lokale Buffer-/ASan-/UBSan-, Session-, Host- und Datei-/Wiedergabetests erneut bestanden; Logs mit Suffix pedals liegen unter validation/local.

Breite Windows-Abnahme b5defb72a: Actions 48949076230 läuft weiter und wird wiederverwendet. Finaler Sicherheitsstand e9d236f52: Actions 48951052927 baut das Plugin und prüft die zwölf unmittelbar betroffenen Capture-/Prozessorfälle, erneut den vollständigen gepaarten Release-MIDI-/CC-/Performancevergleich, LIVE, pluginval Strictness8 und das Paket. Kein zusätzlicher kompletter musikalischer Prüfzyklus der unveränderten Komponenten. Die Auslieferung bleibt bis zu erfolgreichen Ergebnissen und tatsächlicher Downloadprüfung offen.
