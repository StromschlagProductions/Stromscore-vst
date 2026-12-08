# STROMSCORE · CINEMATIC AMERICANA – Forschungs- und Materialpaket

Dieses Paket enthält ein eigenständiges Stilprofil für warme, nostalgische, pastorale und auch dramatische amerikanische Filmmusik der 1970er bis frühen 1990er Jahre: Kleinstädte, Kindheit, weite Landschaften, Heimkehr, Würde und große Gefühle. Es handelt sich nicht um eine Country- oder Westernbibliothek. Das Paket ist ohne das X-MAS-Paket verwendbar.

## Umfang

| Bereich | Anzahl |
|---|---|
| Harmonische Modelle | {{N_H}} (Kernauswahl: {{N_P1}}; Y < 0,20: {{N_Y20}}, davon Y < 0,10: {{N_Y10}}) |
| Rhythmische Modelle | {{N_R}} |
| Motive | {{N_M}} vollständige Zellen, dazu 16 Entwicklungsoperatoren |
| Morphing-Familien | {{N_F}} (13 ausdrücklich geforderte Beziehungen) |
| Bedrohte Zwillinge (UNRUHE) | {{N_TW}} Modelle |
| Texturprofile | 10 |
| UNRUHE-Operatoren | 14 (inklusive der unveränderten RISS-Funktion) |
| Bedrohte Varianten | 6 konkrete Verwandlungen mit harmonischem und rhythmischem Zwilling |

## Dokumente

| Datei | Inhalt |
|---|---|
| 01_Musikwissenschaftlicher_Hauptbericht | Recherche, Werkliste mit Korrekturen, Grammatik, Belegstufen |
| 02_Quellenverzeichnis | Quellen QA1–QA36, Zugangsart, Grenzen |
| 03_Harmonischer_Materialkatalog | alle Modelle mit Akkorden, Tonmengen, Voicings, Stimmbewegung, Begründung |
| 04_Rhythmischer_Materialkatalog | alle Rhythmen mit Rasterbild und Ereignistabelle, Rhythmus-Morphs |
| 05_Motivischer_Materialkatalog | Motive, Endungen, Paare, zeitliche Verträglichkeit, Risikomuster |
| 05b_Motivische_Entwicklungsoperatoren | Operatoren O01–O16 mit berechneten Beispielen |
| 06_Texturen_und_Instrumentierung | Rollenkurven je Profil, Instrumentierungsempfehlungen |
| 07_XY_Feld_AMERICANA | Regionen, Abdeckung, Verteilung, Gewichtungsvorschlag |
| 08_Morphing_Katalog | Familien mit berechneten Stimmbewegungen, Direktsprung, Leitern, Nachbarschaften |
| 09_UNRUHE_Konzept | Operatoren, bedrohte Zwillinge, A/B-Hörbeispiele |
| 10_Stufen_und_Kernauswahl | Einordnung A/B/C, Kernauswahl, Szenen |
| 11_Konsistenzpruefbericht | Prüfung im Generator |
| 11b_Exportpruefung | unabhängige Prüfung der exportierten Dateien (inklusive MIDI und Verzeichnisabgleich) |
| 11c_Mutationstest | Nachweis, dass die Prüfung absichtlich eingebaute Fehler erkennt |
| 12_Codex_Uebergabe | Dateien, Konventionen, Stufen, Performance, offene Fragen |

## Ordner

- `daten/` – JSON- und CSV-Dateien (Forschungsformat, keine proprietären Engine-IDs).
- `midi/` – Hörbeispiele zur Dokumentation und technischen Kontrolle. Sie verteilen sich auf diese Unterordner: `harmonik`, `zwillinge`, `motive`, `rhythmen`, `morphing`, `szenen` (A/B-Paare), `unruhe_ab` (A, B leicht, C stark) und `bedrohte_varianten` (A Original, B bedroht).
- `abbildungen/` – XY-Feld.
- `werkzeuge/` – Erzeugungs- und Prüfskripte. Ablauf: `python3 build.py && python3 pruefe_export.py && python3 mutationstest.py && python3 gen_docs.py`.

## Wichtige Hinweise

- Die **globale Tonart des Anwenders ist verbindlich.** Alle Tonhöhen sind Offsets zum Tonzentrum; kein Modell verschiebt es dauerhaft.
- **Es hat keine Hörabnahme gegeben.** Die MIDI-Dateien wurden technisch geprüft (keine überlappenden Anschläge, gehaltene Gemeinsamtöne, identische A/B-Bedingungen), aber nicht angehört.
- **Kein Partiturvergleich:** Partituren der Referenzwerke waren nicht zugänglich. Die Ähnlichkeitsprüfung erfolgt offline über abstrakte Risikomuster.
- Tempoangaben sind unverbindliche Empfehlungen; DAW-Tempo und -Taktart bleiben unverändert.
- Instrumente sind nur Empfehlungen. Neue Engine-Funktionen werden nicht vorausgesetzt.
