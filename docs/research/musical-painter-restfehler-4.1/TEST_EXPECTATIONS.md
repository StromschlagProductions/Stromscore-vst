# Veraltete Testerwartungen und tatsächliche Laufzeitfehler unterscheiden

Die bisher dokumentierte rote historische `Execution`-Prüfung wurde nicht durch Herabsetzen von Anforderungen grün gemacht. Die Repository-Tests bleiben unverändert. Stattdessen wurden ihre betroffenen Abschnitte separat als Diagnose ausgeführt, jeweils gegen eingefrorene Header von **600748d** und **a235868**, mit identischen Eingaben. Nur die fraglichen Vergleichsstellen liefern dort Beobachtungen statt sofort abzubrechen. Bestehende Sicherheitsprüfungen, Notenbilanz und Blockgrößenvergleiche dieser Abschnitte bleiben bestehen. Keine Plugin-Binärdatei wurde neu gebaut.

Die vollständigen Beobachtungen beider Stände sind identisch: [TEST_ORACLES.json](TEST_ORACLES.json), [600748d](evidence/contexts-600748d.log), [4.1](evidence/contexts-a235868.log). Daraus folgt kein allgemeiner Beweis, dass jeder alte Test oder jeder Seek fehlerfrei ist. Es klärt die hier konkret untersuchten Annahmen.

## Gemeinsame Ursache: verschiedene musikalische Zeitursprünge

Die freigegebene Transportsemantik aus `886e5116` verwendet bei einer kalten neuen Aufführung einen gemeinsamen musikalischen Ursprung `sceneTime = destination`. Bekannte Aufführungen behalten beim Seek ihren Ursprung. Die metrische DAW-Zeit und die Swing-Abbildung bleiben absolut. Ein frischer Generator an Position q16,5 ist deshalb nicht derselbe musikalische Aufführungszustand wie ein seit q0 laufender Generator an q16,5.

Genau diese Unterscheidung ist in den folgenden alten Annahmen nicht berücksichtigt. Die Testabschnitte stammen aus dem früheren Scheduler-/Fallback-Kontext (`edeb8e05` und älter); sie wurden bei der späteren Transportumstellung nicht durchgängig angepasst. `03d62ffb` ergänzte die separate Rundungsgrenzenprüfung, änderte die fragliche 36.000-Sample-Erwartung aber nicht fachlich, sondern nur ihre Fehlerausgabe.

## T01 – erster freier Fallback bei q16,5

[ExecutionTests.cpp:186](../../../Tests/ExecutionTests.cpp#L186) erwartet ohne Swing für q16,5 pauschal erst nach **36.000 Samples**, also 1,5 Vierteln bei 48kHz/120BPM, den ersten Einsatz. Beide heutigen Referenzen liefern **Sample0**. Die neue Szene beginnt an der Startposition, nicht am alten absoluten Acht-Takt-Phrasenraster.

6 von36 ausdrücklich auf exakten Samplewert geprüften Fällen widersprechen dem alten Oracle: zwei Rollen × drei Blockgrößen für q16,5. Alle 72 untersuchten Varianten einschließlich Swing besitzen gültigen Fallback, vollständige Notenfreigabe und unverändert kein künstlich erfundenes Motivgedächtnis. Die übrigen30 ungeswingten Fälle entsprechen bereits der alten Sample0-Erwartung.

**Befund:** veraltete Erwartung; kein nachgewiesener Startverzögerungsfehler. **Kleinster Vorschlag:** den erwarteten Einsatz aus dem tatsächlichen neuen musikalischen Ursprung und dem bestehenden Fallback-Termin berechnen. Die Prüfung „kein neues gespeichertes Motiv“, Notenbilanz und Blockgrößenvergleich behalten. Nicht die Runtime um1,5 Viertel verzögern, um den alten Zahlenwert wiederherzustellen. Nutzen hoch, musikalisches Risiko einer reinen Testkorrektur sehr gering.

## T02 – Fallback in 3/8, 5/8 und 7/8

[ExecutionTests.cpp:198](../../../Tests/ExecutionTests.cpp#L198) berechnet den erwarteten Termin als nächstes Vielfaches einer Periode **ab absolut q0**. Der kalte Start liegt dagegen bei q4,625 / q7,625 / q10,625 und begründet dort eine neue musikalische Aufführung.

108 Beobachtungen: drei Taktarten × zwei Rollen × zwei Swingwerte × drei Blockgrößen × kalt/bekannter Rücksprung/neuer Reset. Alle 108 alten Sampleerwartungen sind falsch; die Wiederholbarkeit zwischen den drei Durchläufen ist erhalten. Tatsächlicher erster Einsatz jeweils Sample0 ohne Swing bzw. Sample1500 bei Swing0,5. Bei 48kHz/120BPM sind1500 Samples = 62,5 Tausendstel Vierteln. Das ist die vorhandene absolute Swing-Verschiebung des an der musikalischen Startposition beginnenden Ereignisses, keine neu eingeführte Latenz.

**Befund:** veralteter Zeitursprung im Test, kein nachgewiesener Fehler der Achtel-Taktarten. **Kleinster Vorschlag:** Ursprung und konkrete nominelle Einsatzposition getrennt bestimmen und erst danach mit `execution::quarters(..., groove, swing)` in das erwartete Sample umrechnen. Nicht pauschal überall Sample0 verlangen; damit würde der Test das vorhandene Swing-Verhalten missachten. Risiko einer sauberen Testkorrektur gering; Risiko einer pauschalen Formeländerung ohne Ursprungsprüfung mittel.

## T03 – kalte Pop-Hook-Rekonstruktion

[ExecutionTests.cpp:247](../../../Tests/ExecutionTests.cpp#L247) vergleicht den klingenden Zustand einer linearen Wiedergabe ab q0 mit einem frischen Generator bei Sample10250 / q0,427083…. Die beobachteten Ursprünge sind **Tick0** bzw. **Tick410**. Bei Legato besitzt die lineare Fassung noch einen gebundenen Ton; die neue Aufführung muss diesen fremden Aufführungsrest nicht erfinden.

8 von16 alten Vergleichen sind unterschiedlich, jeweils bei eingeschaltetem Legato. Die zugehörigen16 Kontrollfälle mit zuvor initialisiertem Generator ab q0 und anschließendem echten Seek an dieselbe Zielposition stimmen **16/16** exakt mit der linearen Fassung überein, in beiden Referenzen.

**Befund:** falscher Vergleich zweier Aufführungen, kein in diesen Fällen nachgewiesener Warm-Chase-Fehler. **Kleinster Vorschlag:** den vorhandenen strengen Zustandsvergleich als echten bekannten Seek testen; den kalten Neueinstieg separat auf seinen eigenen ersten Akkord, eigene Phrase und sichere Notenbilanz prüfen. Keine alte Note in eine neue Szene hineinzwängen. Nutzen hoch, Runtime-Risiko bei reiner Testtrennung null.

## T04 – identische Hook-Taste und Akzentvelocity

[ExecutionTests.cpp:260](../../../Tests/ExecutionTests.cpp#L260) will zu Recht verhindern, dass ein rekonstruierter Legato-Ausklang den wirklichen Akzent derselben Taste verschluckt. Der alte Test verwendet dafür wieder einen frischen Generator am Ziel q0,5. Dessen Ursprung liegt bei **Tick480**, der lineare Ursprung beiTick0. Es werden ein frischer Anfang und ein vorhandener rhythmischer Akzent verglichen.

Alle 16 alten Varianten unterscheiden sich. Bei gleichem bekannten Ursprung stimmen dieselben16 Seek-/Akzentkontrollen einschließlich Tonhöhe und Velocity **16/16** überein.

**Befund:** musikalische Zielprüfung weiterhin richtig, verwendeter kalter Vergleichsaufbau überholt. **Kleinster Vorschlag:** dieselbe Szene am Anfang initialisieren und dann den exakten rhythmischen Einsatz anspringen. Exakte Velocity-Prüfung behalten, keine Toleranz oder Akzentabsenkung einführen. Nutzen hoch, musikalisches Risiko einer reinen Testkorrektur gering.

## T05 – manuelle Bass-/Arp-/Flächenmuster über eine Akkordgrenze

[ExecutionTests.cpp:273](../../../Tests/ExecutionTests.cpp#L273) verwendet eine eigene Zweiklangfolge C-Dur → F-Moll und springt etwas mehr als einen Takt nach q0. In der linearen Aufführung erklingt bereits der zweite Akkord. Ein frischer Generator an dieser Stelle beginnt seine neue Idee richtigerweise mit dem ersten Akkord. Das erklärt auch unterschiedliche Tonhöhen, nicht nur unterschiedliche Gate-Enden.

240 Muster-/Taktart-/Swing-Kontexte wurden geprüft. 224 alte kalte Vergleiche unterscheiden sich, zusammen416 ungleiche Kanal-/Tonhöhenzustände. Beim gleichen bekannten Ursprung stimmen dieselben Muster **240/240** überein. Das gilt gleichermaßen für600748d und4.1.

**Befund:** wieder ein Vergleich verschiedener harmonischer Aufführungsphasen, kein hier nachgewiesener Verlust der vorhandenen Muster-Chase-Funktion. **Kleinster Vorschlag:** alten Vergleich auf echten bekannten Seek umstellen; kalte neue Szene separat und streng gegen ersten Akkord/eigene musikalische Phase prüfen. Keine Änderung der Muster, Bassführung, Stimmführung oder harmonischen Eintrittsregeln. Risiko gering.

## Konsequenz

Die **272** zusätzlichen bekannten Seek-Kontrollen (16 Hookzustand +16 Akzent +240 Stock-Muster) sind pro Referenz vollständig gleich zur jeweiligen linearen Aufführung. Die Beobachtungsdateien beider Referenzen sind insgesamt byteidentisch. Die Alt-Oracles erklären die beobachteten roten Testabschnitte ohne daraus eine neue Runtime-Reparatur abzuleiten.

Eine spätere Testpflege sollte diese fünf Abschnitte in fachlich benannte Kaltstart-/bekannte-Seek-Prüfungen aufteilen. Das ist keine neue Produktfunktion. Das gesamte alte `Execution`-Programm wird hier **nicht** als bestanden deklariert: Es bleibt unverändert und bricht weiterhin am ersten überholten Oracle ab. Die letzten, nicht zum vorliegenden Befund gehörenden Abschnitte wurden nicht pauschal neu abgenommen. Die separate gültige Release-Rundungsgrenzenprüfung wird durch diese Einordnung nicht geschwächt.
