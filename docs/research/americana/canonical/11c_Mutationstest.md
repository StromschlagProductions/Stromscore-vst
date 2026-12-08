# 11c · Mutationstest der Exportprüfung

Je Durchlauf wird genau ein absichtlicher Fehler in eine Kopie des Pakets eingebaut und `pruefe_export.py` darauf angesetzt (Skript `werkzeuge/mutationstest.py`).

**Ergebnis: 20 von 20 Mutationen erkannt.**

| Mutation | Ergebnis | erster Befund der Prüfung |
|---|---|---|
| Tonmenge eines Akkords verändert | erkannt | Akkorde / H06/2: Tonklassen [0, 1, 6] ≠ Qualität m7 auf 0 ([0, 3, 7, 10]) |
| vollvermindert als halbvermindert ausgegeben | erkannt | Akkorde / H29/2: Tonklassen [2, 5, 8, 11] ≠ Qualität ø7 auf 11 ([2, 5, 9, 11]) |
| Voicing-Bass verschoben | erkannt | Bass / H11/1: Basston ≠ Bass-Tonklasse |
| Akkorddauer verlängert (Lücke/Überhang) | erkannt | Dauern / H21/3: Start/Dauer lückenhaft |
| doppelte Rhythmus-ID | erkannt | IDs / ID R03 mehrfach vergeben |
| ungültiger Querverweis (R99) | erkannt | Querverweise / H08: Rhythmus R99 fehlt |
| Motivton verschoben | erkannt | Motive / M01: Ton außerhalb der Skala |
| falscher gemeinsamer Ton im Morph-Schritt | erkannt | Morphing / AF01 Schritt 1: gehaltene/bewegte Töne stimmen nicht mit Voicings überein |
| CSV weicht von JSON ab | erkannt | CSV / harmonische_akkorde.csv: Abweichung bei H01/3 |
| Rhythmusperiode verändert | erkannt | Rhythmik / R01: Periode nicht taktgleich |
| XY-Koordinate passt nicht zur Region | erkannt | XY / H01: Region passt nicht zur Koordinate |
| überlappender Anschlag im MIDI | erkannt | MIDI / midi/harmonik/H01_Verlassene_Farm.mid: 1 überlappende Anschläge derselben Note auf demselben Kanal |
| gemeinsamer Ton im Morph-MIDI neu angeschlagen | erkannt | MIDI / AF01 Schritt 1: gemeinsamer Ton 7 wird im Hörbeispiel neu angeschlagen statt gehalten |
| A/B-Szene mit verschobenem Einsatz | erkannt | A/B / Szene Szene_Praerie-Weite_H09_A_Original.mid: A und B unterscheiden sich in Rollen, Einsätzen oder Dauern |
| MIDI-Datei ohne Verzeichniseintrag | erkannt | Verzeichnis / midi/szenen ≠ szenen.json (fehlend [], zusätzlich ['Szene_unbekannt.mid']) |
| fehlende Morph-MIDI-Datei | erkannt | MIDI / AF03: Morph-Datei fehlt |
| rhythmischer Zwilling um 3 Schritte verschoben | erkannt | Rhythmische Zwillinge / R09/Arpeggio: Ereignis weicht mehr als einen Rasterschritt ab |
| falsche Textbehauptung über Töne | erkannt | Textbehauptung / AF01: „B♭ → D♭“ kommt in keinem Wechsel vor |
| bedrohte Variante mit fehlenden Anschlägen | erkannt | A/B / BV01: Rollenbesetzung oder Anschlagzahl von A und B verschieden |
| Zwilling verändert den Bass | erkannt | Zwillinge / H07 leicht/1: Bass verändert |
