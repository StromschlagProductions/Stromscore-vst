# STROMSCORE – Hörspiel-Underscoring

**STROMSCORE 3.0 Release Candidate.** Die kreative Entwicklung ist abgeschlossen; der musikalische Stand `5ed30a1` wurde vom Anwender in Studio One positiv abgenommen. Der technische Abschluss wird auf `develop/composition-core-prototype` geprüft. Noch kein offizielles 3.0-Release oder endgültiger Versionstag.

STROMSCORE erzeugt MIDI zur überwiegend dezenten Hörspieluntermalung. Ein gemeinsamer regelbasierter Kompositionskern versorgt Neutral, John Williams, John Barry, Jerry Goldsmith, Bernard Herrmann, Ennio Morricone und Dark Synth sowie die vorhandene POP/ROCK-Strategie. Die Instrumentierung erfolgt in der DAW. Es werden keine bekannten Filmmusikthemen kopiert.

Das XYZ-Feld steuert Färbung, Intensität und Unruhe. Harmonik, Stimmführung, Motive, Wiederkehr/Variation, unabhängige Schichten und musikalische Pausen entwickeln sich auch bei unveränderter Feldposition. Hauptmelodie und Gegenstimme sind optional; permanente Vordergrundmelodik ist kein Ziel.

Neun musikalische MIDI-Ziele: Fläche lang/kurz, Bass lang/kurz, Arp, Tupfer, Stich, Gegenstimme/Dialog und Hauptmelodie. Hinzu kommen der optionale zwölfspurige Drum-Sequencer, bestehende MIDI-CC-Steuerung, gemeinsame Mute-/Solo-Abhörmischung, MIDI-Export sowie Szenen- und Fahrtsteuerung. Beide Looks und GUI-Skalierung bleiben erhalten.

- [Aktuelle Bedienung und Installation](docs/production/3.0/USER_GUIDE.md)
- [Technischer Abschluss und bekannte Grenzen](docs/production/3.0/TECHNICAL_REVIEW.md)
- [Musikalische Anwenderabnahme](docs/production/3.0/ACCEPTED_REFERENCE.md)
- [Für nach 3.0 zurückgestellte Ideen](docs/production/3.0/DEFERRED_IDEAS.md)
- [Forschungsbibliothek](docs/research/)

## Bauen und prüfen

CMake ab 3.22 und C++17. `VERSION` enthält 3.0; JUCE 8.0.9 wird verwendet. Windows: Visual Studio x64 mit C++-Werkzeugen. `cmake -B build -A x64 -DSTROMSCORE_DEVELOPMENT_LABEL="RC1 local"`, danach `cmake --build build --config Release --parallel 2` und `ctest --test-dir build -C Release --output-on-failure`. Der RC-Workflow ergänzt Paketprüfung und pluginval Strictness 8. `scripts/validate_release.py <Plugin-ZIP> 3.0` prüft das Windows-Paket ohne Ausführung des nativen Moduls.

Unter Linux sind die üblichen JUCE-X11/Audio/Font-Abhängigkeiten und ein Display für GUI-Tests nötig. Ein vorhandener JUCE-Checkout lässt sich mit `STROMSCORE_JUCE_PATH` angeben. `ENGINE_ONLY=ON` baut die Kernprüfungen ohne JUCE. Sanitizer- und Performance-Aufbauten sind im technischen Abschluss dokumentiert; Timing-Messungen ohne parallele Compiler-/Regressionstestlast durchführen. Kleine Mittelwerte sind keine Garantie gegen seltene Blockspitzen.

## Historische Unterlagen

`docs/development/` dokumentiert die Entwicklung bis 2.2 einschließlich damaliger Messungen und offener Anwenderfälle; `docs/releases/` enthält frühere veröffentlichte Fassungen. Diese Angaben und vorhandene ältere Screenshots sind historisch, nicht die aktuelle 3.0-Bedienungsreferenz. Forschungsoriginale, Archive und kanonische Vokabulare bleiben unverändert erhalten. Frühere Releases im GitHub-Releasebereich sind kein bereits freigegebenes 3.0.

Kein offizielles Release und kein Tag vor der ausdrücklichen abschließenden Anwenderfreigabe. Danach dient STROMSCORE als persönliches musikalisches Produktionswerkzeug; weitere Entwicklung nur bei konkretem Bedarf aus der Hörspielproduktion.
