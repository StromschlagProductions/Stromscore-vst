# Windows-DEV-Validierung – reine A2-Fassung

Runtime: `0f95979abe6eb6558b0875a0112663940c649201`; Sourcebaum `131617351cfc6c826e081bb8569faa39503a1ff4`. [Erfolgreicher Workflow](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48502840785).

- 86/86 gezielte native Windows-Funktionstests bestanden; keine Fehler oder übersprungenen Tests im heruntergeladenen JUnit-Ergebnis.
- 9/9 bidirektionale LIVE-Prüfgruppen mit zwei tatsächlichen Plugininstanzen bestanden.
- pluginval Strictness8: vollständiges SUCCESS, keine gemeldeten Fehlschläge.
- Release-Prüfer, Windows-VST3-Versionsprüfung und Installations-ZIP-Prüfung bestanden.
- Der heruntergeladene ZIP-Inhalt wurde lokal erneut mit `scripts/validate_release.py` geprüft.

Paket: `Stromscore-v4.1-DEV-0f95979-Windows-VST3.zip`

SHA256: `b42adc7fd1e771e068d13727fb9c7c5a2ee061a2e328cf3b055d4b09031629b2`

[Direktes GitHub-Aktionsartefakt](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/48502840785/artifacts/16384477133). Das innere Installations-ZIP sowie die unveränderte CI-Prüfsummendatei liegen dauerhaft unter `windows/`. Die separaten Checks-/pluginval-ZIP-Dateien enthalten die Originalprotokolle. Vollständiges Joblog: `evidence/WINDOWS_RUN.log.gz`; API-Metadaten und überprüfte Artefaktdigests liegen daneben.

Die Cloud-CLI konnte die temporären Azure-Weiterleitungen nicht abrufen. Deshalb wurden die drei offiziellen Artefakte über den vorhandenen GitHub-Connector geladen und anschließend in den Workspace übernommen. Größen und SHA256-Digests stimmen exakt mit der GitHub-Artefaktmetadaten überein. Kein erneuter Build und keine Veränderung am Plugin zur Umgehung dieses reinen Transferproblems.

Der Build enthält ausschließlich die performanceneutrale musikalische A2-Ausführung, keinen B1-Rollenversuch und keine B2-Phasenänderung. Offizielles Release4.0, installierbare bisherige4.1 und Goldreferenz600748d bleiben unverändert. Kein Tag und keine Veröffentlichung.

## Kurzer Praxistest

Ein bestehendes4.1-Projekt mit denselben Instrumenten und Einstellungen öffnen. Die musikalische Ausgabe soll unverändert bleiben. CPU-Verhalten bei64/128 Samples getrennt für Wiedergabestart, statische Positionen und schnelle Feldfahrten vergleichen; besonders Herrmann, Williams, Goldsmith und CUSTOM. Die Laborergebnisse garantieren keine Beseitigung aller Startlasten oder seltenen Systemspitzen auf dem späteren Laptop.

Die experimentellen MIDI-A/B-Dateien gehören zur getrennten Morphing-Untersuchung, nicht zum Verhalten dieses installierbaren Builds.
