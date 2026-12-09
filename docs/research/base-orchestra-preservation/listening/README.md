# Direkte MIDI-A/B-Hörbeispiele

Diese Dateien stammen aus neuen Aufnahmen des tatsächlichen STROMSCORE-Prozessors. Kein Instrument wurde isoliert erzwungen und kein Katalogindex festgesetzt. Standard: D, 4/4, 100 BPM, Seed 23, Dichte 100 %, alle Basisrollen AUTO, Melodie/Motive aktiv, MIDI/CC eingeschaltet (60–127). Orchestral-Colours-Palette AUS.

Die sieben Paare stehen zusätzlich gemeinsam in [BASE_ORCHESTRA_AB.zip](../BASE_ORCHESTRA_AB.zip). Alle Konfigurationen und Rohdaten sind unter [INDEX.json](INDEX.json) beziehungsweise im Vergleichsbericht verlinkt.

1. **Williams Ruhig:** 32 Takte XY 50/50 %, UNRUHE 0. A und B vollständig MIDI-/CC-bytegleich. Kontrollbeispiel für erhaltene Basisfunktion.
2. **Barry RISS und Übergänge:** 64 Takte, UNRUHE 100; je Takt Sprünge durch acht XY-Positionen. A = 600748d, B = aktueller 5.0-Stand. In B reißen unabhängige KF-Einwürfe die LF nicht mehr ab. Deshalb deutlich längere gültige Flächen und weniger LF-Neuanschläge; reguläre KF-Folgevoicings können sich ändern. Kein Nachweis eines neu blockierten Basses.
3. **Neutral RISS:** 32 Takte XY 80/60 %, UNRUHE 100. Gleiche 445 KF-Anschläge, aber zuvor im selben Sample beendete Ansprüche haben in B die vorgesehene Dauer.
4. **Dark Synth Quellgate:** 64 Takte langsame horizontale Hin-/Rückfahrt bei Y35 %, UNRUHE 0. Korrigierte AR-Null-Gates und HM-Quellnoten; keine neue Motivfunktion.
5. **CUSTOM Langfläche:** 32 Takte unterer linker Punkt im tatsächlich gespeicherten Referenzfeld, CUSTOM-UNRUHE 50 %. In B bleiben die vier gültigen Flächentöne erhalten, statt vom RISS abgebrochen zu werden. Große hörbare Texturwirkung einer beauftragten Fehlerkorrektur.
6. **Herrmann Inaktive Artikulationen:** Beide Dateien aus dem **aktuellen** 5.0-Prozessor, 32 Takte XY 50/70 %, UNRUHE 85 %, Palette stets AUS. In A bleiben die unsichtbaren Zusatzkonfigurationen unverändert; in B wechseln nur deren Artikulationseinstellungen. Frühe LF-Note-offs und verschobene Bass-CC sind eine **unbeabsichtigte Wirkung**, keine musikalisch gewünschte Variante.
7. **Goldsmith Klärungsfall:** 32 Takte schnelle sinusförmige XY-Fahrt, UNRUHE 0, A = 600748d, B = aktueller Stand. Bei q76/Takt20-Anfang zusätzliche kurze LF-Artikulation, deren Notwendigkeit noch nicht nachgewiesen ist. Keine akustische „Verbesserung“ unterstellen.

## Studio One

- Jeweils A oder B in ein identisches leeres Testprojekt importieren; nicht beide gleichzeitig abspielen.
- MIDI-Kanäle auf dieselben externen Instrumente routen: 1 LF, 2 KF, 3 LB, 4 KB, 5 AR, 6 TU, 7 ST, 8 GS, 9 HM. Kanal 7 enthält den festen Effekttrigger; kein tonales Streicherinstrument als Beweis seiner Harmonik verwenden.
- Lautstärke, Instrumente, Artikulationspatches und CC-Verarbeitung für beide Seiten gleich lassen. Die Dateien enthalten ihre wirklichen CC-Verläufe einschließlich Sicherheitswerten; keinen zusätzlich laufenden STROMSCORE-Generator einspeisen.
- Zunächst mit voller Textur hören, danach bei Bedarf LF/KF oder GS/HM getrennt vergleichen. Gerade im CUSTOM-Beispiel sind längere LF-Gates eine reale Texturänderung, keine geänderte Harmonieauswahl.
- Auf früher abgebrochene Stimmen, erneute Anschläge und den Zusammenhang der Ebenen achten. Ein ausgeglichener Notenzähler allein ist kein musikalisches Qualitätsurteil.

MIDI-Hördateien: 960 PPQ, maximal eine halbe Tickbreite Rundung gegenüber Samplepositionen (bei 100 BPM 0,3125 ms). Die archivierten CSV-Daten sind samplegenau und maßgeblich für technische Vergleiche. Keine Orchestral-Colours-Palette freigegeben, kein neuer Pluginbuild.
