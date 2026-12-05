# Nicht freigegebener erster Windows-Lauf

Commit `c68922b`, [Run 47503307984](https://github.com/StromschlagProductions/Stromscore-vst/actions/runs/47503307984).

42/44 CTests bestanden. `BassTransitions` und `CompositionDensity` fehlgeschlagen; die neuen Transport- und Tooltip-Prüfungen bestanden. LIVE: 9/9 Gruppen bestanden. Der Workflow ist insgesamt rot, das bereits gepackte Artefakt wird **nicht als geprüfter Testbuild freigegeben**.

Die beiden Befunde wurden lokal mit unveränderten bestehenden Tests reproduziert (`local-seek-before.*` im Elternverzeichnis). Bei echten Positionssprüngen wurden eine zukünftige Bassaufführung und eine alte Dichteentscheidung unzulässig erhalten. Wiederhergestellt werden ausschließlich die vorhandenen Seek-Schutzregeln. Fortsetzen am unveränderten Ort bewahrt weiter gültige Pläne; die Tooltip-Einstellung bleibt unverändert. Kein Herabsetzen von Testanforderungen.
