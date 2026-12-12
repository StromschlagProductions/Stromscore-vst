# Lokale Nachweise

RESULTS.json: 61 direkte Referenzverläufe, jeweils 4.1 / 4.2 aus / 4.2 REC; alle vollständigen geordneten MIDI-/CC-Bytes gleich. Zwölf Menüpositionen einschließlich CUSTOM (ID10), Americana (ID11). Die ersten 50 Fälle wurden vor Korrektur des zunächst falsch benannten CUSTOM-Testparameters abgeschlossen und unverändert wiederverwendet; CUSTOM, Americana, Morricone und Exporte anschließend erfolgreich ergänzt. Der Testfehler betraf ausschließlich den neuen Diagnoseaufruf, nicht das Plugin.

EXPORT_RESULTS.json: 36 direkt gepaarte alte/neue generative Exportverläufe mit identischen musikalischen Kanalbytes/Zeitpunkten. Bewusst abweichende Dateimetadaten (vollständige Endmarkierung) sind keine musikalische Abweichung. Umgeleitete Basskanäle9/10 enthalten bei negativer Benutzeroktave tatsächlich Noten26–41 beziehungsweise26–53; Gegenstimmenkanal14 enthält49–62.

MORRICONE_EVENTS.json: Aus tatsächlichem Ausgang rekonstruierte klingende LF-/LB-Sätze, keine bloßen Auswahlstatistiken. Feste Position X50/Y65, Unruhe35, D-Dur als Transpositionsbasis, 100BPM, 4/4, Seed23, 180Sekunden; 6.701 Kanalereignisse, 1.412 Note-ons, 3.877 Controllerereignisse. 48 Veränderungen klingender LF-/LB-Zustände und acht verschiedene LF-Tonmengen. Der zugehörige echte Take liegt unter ../../listening/.

Die lokalen Prozessor-Binärdateien sind ein Debug-/O0-Aufbau mit unoptimierten Bibliotheken. Ihre CPU-Werte sind ausdrücklich keine Release-Performance-Abnahme. Maßgeblich dafür ist der separate Windows-Release-Vergleich. Die GUI-Prüfung bestand; vorhandene JUCE-Debug-String-/Shutdown-Assertions stehen unverändert im Log. Der reine Capture-Buffer besteht lokal unter ASan/UBSan; dies ist kein behaupteter kompletter neuer Sanitizer-Lauf aller unveränderten Engine-Teile.
