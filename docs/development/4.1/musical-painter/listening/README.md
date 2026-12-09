# MIDI-A/B-Hörvergleich – 600748d und The Musical Painter 4.1

Sieben Paare aus tatsächlich aufgezeichneten Prozessorereignissen, keine nachkomponierten Demonstrationen. A ist die Goldreferenz 600748d, B die integrierte Vierer-Runtime. Beide Dateien eines Paars mit derselben Instrumentierung und denselben Controllerzuordnungen abspielen. Tempo 100 BPM, 4/4, MIDI-Auflösung 960 PPQ. Die samplegenauen Rohdaten sind maßgeblich; die SMF-Hörkopien runden 48-kHz-Samples auf maximal einen halben MIDI-Tick.

Alle ursprünglichen MIDI-Kanäle, Note-offs und CC-Ereignisse bleiben enthalten. Kein Lautstärkenabgleich, keine Audioeffekte und kein musikalischer Nachschnitt. CC1/CC11 am jeweiligen Zielinstrument beachten. Die Dateien dienen dem direkten Vergleich, nicht einer neuen musikalischen Abnahme.

| Paar | Aussage |
|---|---|
| 01 Williams Kontrolle | Ruhiger Kontrollfall; vollständige Ereignisgleichheit erwartet. |
| 02 Barry RISS | Die ausdrücklich angeforderten Einwürfe erhalten ihre Dauer und beenden die gültige lange Fläche nicht mehr. |
| 03 Barry Pedal und Puls | Der bereits vorgesehene zusätzliche Basspuls löscht den liegenden Bass nicht mehr. Längere Gates und daraus abgeleitete CC-Verläufe sind beabsichtigt. |
| 04 Neutral Atempause | Ein überflüssiger Gegenstimmen-Anschlag genau am Beginn der bestehenden Atempause entfällt. |
| 05 Dark Synth Quellgates | Eigenständige Figuren werden nicht zusätzlich vom normalen Morph-Vordergrundpfad bearbeitet. |
| 06 Goldsmith U01 Kontrolle | Vollständiger MIDI-/CC-Strom unverändert; die unerwünschte neue Flächenartikulation wird nicht übernommen. |
| 07 CUSTOM RISS und Langfläche | Tatsächlich gespeichertes CUSTOM-Material; bestehende Langfläche und unabhängige RISS-Gesten. |

Die Fälle, tatsächlichen Eingaben, samplegenauen Ereignisfolgen und Einzelklassifikation stehen in [CLASSIFICATION.json](../CLASSIFICATION.json) und [validation/final/recordings](../validation/final/recordings). Die sieben verwendeten Fälle sind zusätzlich im Erzeugungswerkzeug [final_report.py](../tools/final_report.py) benannt.
