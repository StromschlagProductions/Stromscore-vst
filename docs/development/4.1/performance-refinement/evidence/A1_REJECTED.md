# A1 – neutraler Kurzschluss, als Runtimeänderung verworfen

Vollständige1869-Fälle-Abnahme bestanden. Die indirekten Wirkungen wurden geprüft; keine musikalische Abweichung festgestellt. Trotzdem reicht semantische Plausibilität nicht als Performancebegründung.

567 uninstrumentierte Vergleichsläufe: 63 Produktionskontexte ×3 Varianten ×3 Wiederholungen, ohne parallele lokale Builds/Tests. Ausgewählte CPU-Mittelwerte in µs/Callback, Median der Wiederholungen:

| Kontext | aktuelle4.1 | nur A1 | A1+A2 |
|---|---:|---:|---:|
| s2-64-p5 | 40.378 | 40.073 | 36.902 |
| s3-64-p5 | 18.230 | 17.702 | 17.838 |
| s6-64-p5 | 39.022 | 39.984 | 35.877 |
| s8-startup | 1796.397 | 1929.184 | 1873.591 |
| s2-64-extreme | 30.527 | 28.714 | 27.274 |
| s6-64-extreme | 36.747 | 35.984 | 32.526 |
| four-instances | 144.011 | 149.338 | 135.104 |

Bei extremer UNRUHE gibt es einzelne Einsparungen. Im schnellen Herrmann-Verlauf ist der A1-Effekt dagegen klein; Goldsmith und vier Instanzen werden im Median teurer. Die Profilierung allein konnte nicht vorhersagen, wie klein der isolierte reale Nutzen ausfällt. Reihenfolge/Codegenerierung und vollständige Produktionskosten zählen ebenfalls.

**A1 nicht übernehmen.** Die Verbesserung des kombinierten A1+A2-Kandidaten darf keinen unzureichend belegten Einzelkandidaten rechtfertigen. Vollständiger Patch, Neutralitätsbeweise und Messdaten bleiben erhalten. Anschließend wird die reine A2-Fassung eigenständig gebaut, geordnet gegen alle1869 Referenzen verglichen und erneut uninstrumentiert gemessen. Keine musikalische Kompensation.
