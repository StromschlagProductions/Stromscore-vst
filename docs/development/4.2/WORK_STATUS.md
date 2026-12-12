# 4.2 DEV – gesicherter Integrationsstand

Grundlage: unverändertes offizielles Release v4.1/e7748438c. Arbeitsbranch develop/stromscore-4.2; main und v4.1 bleiben unangetastet. Der vollständige Auftrag steht in AUFTRAG.md.

Implementiert: freier asynchroner MIDI-Export (1–4096 Takte) mit Snapshot, Fortschritt und Abbruch; begrenzter Mitschnitt der endgültigen MIDI-Ausgabe; private Anfangsrekonstruktion und sichere Take-Enden; monotone Aufnahmetimeline über Host-Sprünge; separate Wiedergabe ohne Generator; kompakter MIDI/REC/Wiedergabe-Bereich. Versionskennung 4.2 DEV.

Bereits nachgewiesen: erste tatsächliche Prozessor-Ausgaben 4.1/4.2 aus/4.2 REC geordnet bytegleich; gezielte Buffer-, Session-, Datei- und Produktionspfadtests bestanden, inzwischen erweitert und erneut in Prüfung. Ein Wiedergabe-Rundungsfehler an Blockgrenzen wurde innerhalb der neuen Funktion korrigiert. ScoreEngine.h und musikalische Daten sind gegenüber v4.1 unverändert.

Noch offen: Abschluss der erweiterten Tests, vollständiger gepaarter Profil-/CUSTOM-Vergleich, Release-Performance-Messungen, visuelle Abschlussprüfung beider Themes/Skalierungen, Windows-Build und pluginval/Paketprüfung. Dieser Zwischenstand ist keine abgeschlossene Auslieferung.

Ressourcen: 2.097.152 Kanalereignisse plus 2.064 reservierte Abschlussereignisse und 65.536 Tempo-/Taktkontexte, ca. 49,55 MiB pro vorallokiertem Take. Vorallokation nur beim expliziten Scharfstellen auf dem GUI-Thread. Alte Takes bleiben bei Writer/Wiedergabe durch gemeinsame unveränderliche Eigentümerschaft erhalten; maximal vier Takes bei überlappender Vorbereitung/Wiedergabe/Export, etwa 198,2 MiB zuzüglich MIDI-Dateierzeugung. Keine dauerhafte Aufnahme, keine Dateioperationen oder Locks im Audio-Pfad.

Workspace: ausschließlich reproduzierbare alte CMake-/Objektdateien, Shared-Code-Archive und alte Test-/CMake-Hilfsprogramme bereinigt. Quellen, Referenzen, Prüfergebnisse, installierbare Plugins und gesicherte Entwicklungsergebnisse wurden erhalten.
