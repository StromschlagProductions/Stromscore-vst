# Abschließende Testpflege: fünf veraltete Erwartungen

Separater Branch `maintenance/musical-painter-4.1-test-oracles`, Grundlage a065c6ba. Runtime und Produktdaten unverändert gegenüber a2358685. Kein Merge in `develop/musical-painter-4.1`, kein neuer Windows-/Plugin-Build.

## Fachliche Änderungen

1. Kalter Fallbackstart: erwarteten musikalischen Ursprung aus der tatsächlichen Startposition bestimmen und den Einsatz mit der vorhandenen absoluten Swing-Abbildung in Samples übersetzen. Keine36.000-Sample-Wartezeit bei q16,5. Exakter Samplevergleich jetzt auch für Swing, statt die Prüfung dort auszulassen.
2. 3/8,5/8,7/8: keine Periode ab dem fremden absoluten Ursprung q0 verwenden. Kalter Start, bekannter Rücksprung zum eigenen Beginn und expliziter Reset prüfen denselben musikalischen Ursprung und dieselben exakten Einsätze.
3. Pop-Hook: den klingenden Zustand an der Zielposition zwischen Aufführungen **mit gleichem bekannten Ursprung** vergleichen. Den kalten Start separat auf eigenen Ursprung und ersten Akkord prüfen, ohne ihm den Legato-Ausklang einer anderen Aufführung aufzuzwingen.
4. Hook-Akzent: identische Taste und genaue Velocity an der richtigen rhythmischen Stelle bei bekanntem Seek weiterhin streng prüfen. Kein Vergleich eines frischen Anfangsakzents mit einem anders positionierten Akzent aus einer seit q0 laufenden Aufführung.
5. Bass-/Arp-/Flächenmuster: gleiche bekannte harmonische Aufführungsphase für den vollständigen Gate-/Tonhöhenvergleich verwenden. Kalte neue Aufführung separat auf ihren ersten Akkord prüfen. Zusätzlicher konkreter Test: eine neue F-Moll→C-Dur-Idee in Tonart C beginnt bei Host q12,5 tatsächlich mit F-Moll und einem Bass der Tonklasse F, nicht automatisch mit dem Grundakkord der Tonart.

Keine großzügigere Sample-, Pitch-, Velocity- oder Gate-Toleranz. Die vollständigen Zustandsvergleiche, Freigaben, Blockgrößenprüfungen, Motiv-/Feinzeitprüfungen und Allokationswächter bleiben bestehen. Drei nur im kopierten Testheader zugängliche lesende Helfer prüfen Ursprung, Slot und Grundton; keine Erweiterung der Plugin-API.

## Ergebnis

Das **vollständige ursprüngliche `ExecutionTests`-Programm** läuft mit diesen fachlichen Testkorrekturen erfolgreich durch, einschließlich der zuvor nicht mehr erreichten Folgeabschnitte. Derselbe vollständige Test wurde separat gegen a2358685 und gegen600748d kompiliert und ausgeführt: beide bestanden. Nicht nur die272 zusätzlichen Kontrollbeobachtungen wurden wiederholt.

[Compilerbefehle, Test-/Binärprüfsummen und Fixture-Parität](test-validation/RESULTS.json), [vollständiger Lauf a2358685](test-validation/a235868-execution.log), [vollständiger Lauf600748d](test-validation/600748d-execution.log).

Die eingefrorenen Fixture-Header sind bis auf den vorhandenen privaten Test-Friend bytegleich zum jeweiligen Produktstand. Keine Produktänderung zur Erfüllung eines alten Oracles; Source/Data/Version/Workflows bleiben unverändert. Die Testpflege ist separat gesichert und wurde nicht in den laufenden 4.1-Produktbranch übernommen.
