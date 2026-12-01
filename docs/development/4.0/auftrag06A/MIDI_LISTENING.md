# Auftrag 06A – A/B-Hörvergleich

A = Referenz `aa93e9c` / `359f73c`, Variation 1. B = automatische Materialentwicklung des neuen Standes. Beide D, 100 BPM, 4/4, 10 % Abwechslung, ohne Fahrt/Aufbau und ohne begrenzte Szenenlänge. Die XYZ-Bewegungen werden als fest zeitgestempelter Kontrollverlauf zugespielt. Hauptmelodie-Motiv ist EIN, Dialog-Motiv AUS; die archivierte Neutral-Einzelbeobachtung hat keine aktive Hauptmelodie. Alle neun Stimmen verwenden die standardmäßigen MIDI-Kanäle 1–9, ohne Festlegung externer Instrumente.

## In Studio One

1. [DEVELOPMENT_AB_MIDI.zip](analysis/DEVELOPMENT_AB_MIDI.zip) entpacken und ein A/B-Paar in getrennte, gleich geroutete MIDI-Spuren importieren. Die Dateien enthalten Tempo und Taktart. Nur jeweils eine Version abspielen. A/B dürfen unterschiedliche Harmonieentscheidungen haben; die übrigen Einstellungen sind identisch.
2. Für einen kurzen Eindruck zunächst die ersten 8–16 Takte hören; für natürliche Wiederkehr und Entwicklung 64–128 Takte. 128 Takte bei 100 BPM entsprechen 5:07 Minuten. Nicht nur die erste Note vergleichen.
3. Empfohlen: Neutral P1, Williams P1, Herrmann P5, DarkSynth P1 und Morricone P7. P0/P1/P2 sind feste Stimmungen; P5/P6 langsame/schnelle Bewegung, P7 wiederholte Rückkehr. Die `buttons`-Paare enthalten ALT nach Takt 8/16/40 und BACK nach 24/48.
4. Beim Plugin-Hörtest SPIELART · AUTO, 10 % Abwechslung, Aufbau AUS, Länge unbegrenzt, zunächst keine Fahrt. Kleine Bewegungen und größere Stimmungswechsel getrennt testen. Expertenmodus ist vorläufiger Vergleichszugang; er ist keine geplante dauerhafte zweite Bedienebene.

Das MIDI enthält CC1/CC11. Falls externe Instrumente darauf reagieren, deren Klangbelegung und CC-Ranges für A und B gleich halten. Wissenschaftliche Notennamen unten verwenden MIDI 60 = C4; DAW-Oktavbeschriftungen können abweichen.

## Konkrete tatsächlich gespielte Figuren

Notation: `(Einsatz in Vierteln ab Ausschnittbeginn, MIDI/Name, Dauer in Vierteln)`. Dauer stammt aus der tatsächlichen Note-on/off-Zuordnung, keine angenommene Gate-Länge. Die Beispiele zeigen geänderte Auswahl und erkennbare vorhandene Konturen; sie sind keine neue Motivvorlage und kein subjektives Qualitätsurteil.

### Neutral, Hauptmelodie, erste Vorstellung

- **A Referenz**, Harmonieplan-ID 1016: `(0, 78/F#5, 2); (2, 74/D5, 1); (3, 70/Bb4, 0.5); (3.5, 78/F#5, 0.5); (4, 81/A5, 4)`.
- **B Auto**, Harmonieplan-ID 1025: `(0, 69/A4, 2); (2, 73/C#5, 1); (3, 81/A5, 0.5); (3.5, 77/F5, 0.5); (4, 69/A4, 4)`.

### Williams, Hauptmelodie, erste Vorstellung

- **A Referenz**, Harmonieplan-ID 40016: `(0, 78/F#5, 2); (2, 74/D5, 1); (3, 69/A4, 0.5); (3.5, 78/F#5, 0.5); (4, 81/A5, 4)`.
- **B Auto**, Harmonieplan-ID 40016: `(0, 74/D5, 1); (1, 69/A4, 1); (2, 78/F#5, 1); (3, 81/A5, 1); (4, 81/A5, 4)`.

### Herrmann, AR-Zelle ab Takt 3

- **A Referenz**, Harmonieplan-ID 70015: `(0, 77/F5, 0.25); (0.5, 81/A5, 0.25); (1, 85/C#6, 0.25); (1.5, 89/F6, 0.25); (2, 73/C#5, 0.25); (2.5, 77/F5, 0.25); (3, 81/A5, 0.25); (3.5, 85/C#6, 0.25)`.
- **B Auto**, Harmonieplan-ID 70093: `(0, 68/Ab4, 0.25); (0.5, 72/C5, 0.25); (1, 76/E5, 0.25); (1.5, 80/Ab5, 0.25); (2, 64/E4, 0.25); (2.5, 68/Ab4, 0.25); (3, 72/C5, 0.25); (3.5, 76/E5, 0.25)`.

### Dark Synth, AR-Zelle ab Takt 1

- **A Referenz**, Harmonieplan-ID 60030: `(0, 62/D4, 0.0875); (0.5, 74/D5, 0.0875); (1.25, 69/A4, 0.0875); (1.75, 74/D5, 0.0875); (2.5, 62/D4, 0.0875); (3, 74/D5, 0.0875)`.
- **B Auto**, Harmonieplan-ID 60030: `(0, 74/D5, 0.0875); (0.75, 69/A4, 0.0875); (1.25, 65/F4, 0.0875); (2, 69/A4, 0.0875); (2.5, 72/C5, 0.0875); (3, 74/D5, 0.0875)`.

### Dark Synth, GS-Zelle ab Takt 1

- **A Referenz**, Harmonieplan-ID 60030: `(0, 86/D6, 0.0875); (0.75, 81/A5, 0.0875); (1.25, 77/F5, 0.0875); (2, 81/A5, 0.0875); (2.5, 84/C6, 0.0875); (3, 86/D6, 0.0875)`.
- **B Auto**, Harmonieplan-ID 60030: `(0, 74/D5, 0.0875); (0.5, 86/D6, 0.0875); (1.25, 81/A5, 0.0875); (1.75, 86/D6, 0.0875); (2.5, 74/D5, 0.0875); (3, 86/D6, 0.0875)`.

## Was die Beispiele nicht beweisen

Die Unterschiede entstehen aus vorhandenen musikalischen Inhalten, anderem Begleitrezept und tatsächlicher Nutzungsgeschichte. Gleiche Statistik oder geringere Notenzahl wäre kein Kohärenznachweis. Die ursprünglichen Motive bleiben nach ihrer tatsächlichen Einführung gebunden; es gibt keine Zwangsablösung für mehr Vielfalt. Eine vollständige autonome Ablösung sämtlicher 16 Expertenvariationen ist nicht nachgewiesen. Die musikalische Hörabnahme durch den Anwender steht aus.

Die vollständige [Materialanalyse](MATERIAL_ANALYSIS.md) und [Performanceeinordnung](PERFORMANCE.md) trennen gespielte Inhalte, Stock-Muster, Harmonieplanabschnitte und noch offene Zugriffe. Rohdaten: [RAW_RENDERINGS.zip](analysis/RAW_RENDERINGS.zip).
