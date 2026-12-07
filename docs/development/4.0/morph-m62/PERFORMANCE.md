# Gezielte Performance-Regression M6.2

Referenz121671b;64Samples bei44,1/48kHz. Die bisherigen Phase2-Werkzeuge und der tatsächliche processBlock-Pfad wurden wiederverwendet. Keine neue Runtime-Optimierung, keine Quoten und kein musikalisch vereinfachtes Vergleichsmaterial. Alle Rohdaten und Quellenpins unter results/.

## Wiederverwendete und abschließende Messungen

- Linux:84 unveränderte Kontrollpaare aufc2d7936,18 aufb6accd5 nach stabiler Provenienzbenennung sowie18 abschließende Paare auff8bb321 nach der nachgewiesenen Quellkontextkorrektur. Sämtliche Kontroll-MIDI-/CC-Prüfsummen gleich121671b. Beide Raten, alle acht Stile und CUSTOM; statische und schnelle Feldbewegungen, zusätzlich128-Takt-Läufe der schwereren Gruppen.
- Windows:84 Kontrollpaare aufb6accd5, ebenfalls sämtlich MIDI-/CC-identisch. Diese Messung wird weiterverwendet: danach wurden ausschließlich die zwei gespeicherten Quellkoordinaten beim Erfassen abgeleiteter CUSTOM-Spielarten korrigiert, keine Harmonieprüfung, Figurenauswahl, Wiederkehr, Ausführung oder Morphing-Berechnung geändert. Der endgültige Pluginstand erhält eigene native Funktions-/Paket-/pluginval-Prüfungen.
- Zusätzlich neun vollständige Extrembereichs-Ereignisstromvergleiche je Plattform: nur die ausdrücklich freigegebene RISS-Velocity weicht ab, einschließlich aller CC und Stop-Freigaben.
- Neue harmonische CUSTOM-Ausgaben werden gesondert gemessen. Sie dürfen musikalisch von der alten regulären Übergabe abweichen; daraus wird kein angeblicher Optimierungsgewinn berechnet.

## Windows-Kontrollgruppen (b6accd5)

Je Gruppe Median des gepaarten Verhältnisses der mittleren hochauflösenden Wandzeit. Maxima sind jeweils das größte Einzelblockmaximum, keine Mittelwerte. Alle Werte inµs. GetThreadTimes ist für einzelne kleine Blöcke zu grob; Roh-Zykluszähler und Wandzeit werden zusätzlich erhalten.

| Stil | Fälle | Mittel-Verhältnis nach/vor | Maximum vor/nach | Budgetüberschreitungen vor/nach |
|---|---:|---:|---:|---:|
| Neutral | 8 | 0.998 | 462.2 / 485.0 | 0 / 0 |
| Barry | 8 | 1.015 | 958.6 / 968.3 | 0 / 0 |
| Herrmann | 12 | 1.007 | 1687.9 / 1576.7 | 10 / 9 |
| Williams | 12 | 1.006 | 2162.7 / 2183.2 | 13 / 12 |
| Morricone | 8 | 1.006 | 732.8 / 378.5 | 0 / 0 |
| Dark Synth | 8 | 0.998 | 955.4 / 1131.2 | 0 / 0 |
| Goldsmith | 8 | 0.987 | 748.9 / 715.4 | 0 / 0 |
| 80s Pop-Rock | 8 | 1.008 | 1018.3 / 972.4 | 0 / 0 |
| CUSTOM | 12 | 1.017 | 1399.7 / 6748.6 | 2 / 1 |

20 der22 nachher gemessenen Windows-Überschreitungen liegen im ersten Callback (vorher21 von25). Die beiden laufenden Ausreißer haben geringe Zykluszahlen: Herrmann1503,1µs bei423.719Zyklen und CUSTOM6748,6µs bei129.096Zyklen. Der CUSTOM-Lauf hat sein CPU-Zyklusmaximum stattdessen beim Start (703.671Zyklen, Referenz751.104). Die6,75ms Wandzeit dürfen somit nicht als6,75ms musikalischer Rechenaufwand ausgegeben werden. Eine vollständige harte Echtzeitgarantie folgt daraus dennoch nicht.

## Tatsächlich neue harmonische CUSTOM-Felder

Windows:18 getrennte128-Takt-Paare, drei Wiederholungen pro Rate/Feldweg. Nachher keine einzige64-Sample-Budgetüberschreitung in dieser Teilmenge.

| Rate | mittlere Wandzeit vor/nach | p99,9 vor/nach | Maximum vor/nach |
|---|---:|---:|---:|
| 44100 | 3.72 / 3.91 | 23.80 / 31.70 | 3377.80 / 343.70 |
| 48000 | 3.76 / 3.88 | 20.30 / 31.40 | 238.80 / 365.50 |

Die absoluten neuen Blockkosten liegen hier typischerweise unter4µs; das64-Sample-Budget beträgt1451,25µs bei44,1kHz bzw.1333,33µs bei48kHz. Diese Werte ersetzen keinen Test auf dem tatsächlichen schwächeren Laptop.

## Linux und verbleibende Grenzen

Die Linux-Reihe zeigt weiterhin seltene große Einzelmaxima, sowohl vor als auch nach den Änderungen. Beispielsweise wurden im ersten Vergleich nachher65,9ms (Williams) und51,9ms (Goldsmith) gemessen. Diese Extrempunkte traten bei identischen Eingaben in drei gezielten Wiederholungspaaren nicht erneut an denselben musikalischen Positionen auf; größte Wiederholungsmaxima nachher: Herrmann5,05ms, Williams5,98ms, Goldsmith3,10ms. Auch im weiteren Finalvergleich gibt es einzelne große Maxima. Es wird ausdrücklich **nicht** behauptet, die Linux-Ausreißer seien gelöst oder ausschließlich normale Betriebssystem-Preemption. Die bereits dokumentierten Grenzen der zugänglichen Systemdiagnostik gelten weiter.

Die mittleren Kosten der unveränderten Windows-Gruppen bleiben nahe der Referenz; musikalische Entscheidungen wurden nicht zugunsten niedriger Messwerte gestrichen. Für neue harmonische Beziehungen kommt begrenzte, notwendige Performerarbeit hinzu. Keine Wiederholung der Materialanalyse pro Audioblock, keine neuen unbeschränkten Suchvorgänge, kein neuer blockübergreifender musikalischer Ergebniscache. Umfangreiche Analyse/Validierung verbleibt auf dem Dokument-Writer. Die vorhandenen NoAllocations-/NoCHeap-Prüfungen im tatsächlichen Prozessorkanal bestehen.

Offen bleiben schwächerer Laptop, Startlast und seltene Linux-Ausreißer gemäß akzeptierter Referenz. Diese Punkte werden nicht stillschweigend als bestanden umdefiniert. M6.3/M7/ORCHESTRAL COLOURS und weitere Performance-Optimierung wurden nicht begonnen.
