# 10 · Musikalischer Konsistenzprüfbericht

Dieser Bericht wird vom Prüfskript erzeugt, das auch alle Daten des Pakets schreibt. Alle Zahlen beziehen sich auf genau die ausgelieferten Dateien.

## Ergebnis

- **Fehler:** 0 · **Warnungen:** 0 · **Hinweise:** 0
- Geprüft: 80 Harmoniemodelle mit 356 Akkorden, 37 Rhythmusmodelle mit 259 Ereignissen, 31 Motive mit 210 Noten (inkl. Endungen), 30 Morphing-Familien mit 77 Schritten, 6 Leitern, 6 Rhythmus-Morphs.

Alle automatischen Prüfungen sind ohne Befund durchgelaufen. Befunde aus früheren Prüfläufen wurden im Material korrigiert (siehe unten).

## Prüfungen im Einzelnen

| Bereich | Prüfung | Methode | Ergebnis |
|---|---|---|---|
| Akkorddefinitionen | Qualität ↔ Tonmenge | Tonklassen der Oberstimmen = Tonmenge aus Grundton + Qualitätsintervallen (Cluster/Poly: explizite Menge) | bestanden |
| Akkorddefinitionen | o7 / ø7 getrennt | eigene Qualitätscodes mit unterschiedlichen Intervallen (0,3,6,9 / 0,3,6,10) | bestanden |
| Bass | Eindeutigkeit | Basston = deklarierte Bass-Tonklasse; Bass tiefste Stimme; bei Pedalmodellen Bass = Pedal | bestanden |
| Dauern | Periodenlänge | Summe der Akkorddauern ist Vielfaches von 4 Vierteln | bestanden |
| Additive Modelle | Einsätze/Haltedauern | Tonmenge jedes Abschnitts = Menge der zu diesem Zeitpunkt klingenden additiven Töne; alle enden am Periodenende | bestanden |
| Stimmführung | Sprünge | Einzelstimmen > 5 HT in ruhigen Modellen (Y < 0,35) bzw. > 7 HT allgemein werden gemeldet (Sequenzmodelle: Rücksprung ausgenommen) | bestanden |
| Eigenständigkeit | Dubletten | Akkordfolgen bis auf Transposition und Rotation verglichen (Tonklassenmengen relativ zum ersten Grundton) | keine Dubletten |
| Eigenständigkeit | Ähnlichkeit | Jaccard der Akkordmengen und der Akkordübergänge; kritisch = beide hoch | 30 verwandte Paare, keines kritisch (siehe unten) |
| XY-Feld | Zone ↔ Koordinate | deklarierte Region muss unter den zwei nächstgelegenen Regionszentren liegen | bestanden |
| XY-Feld | Verteilung/Abdeckung | 5×5-Raster, Gauß-Gewichte auf 21×21 Prüfpunkten | keine leere Zelle; 98.4 % Abdeckung ≥ 0,3 |
| XY-Feld | System ≠ Färbung | diatonisch, modal, chromatisch-mediantisch müssen jeweils dunkle und helle Bereiche besetzen | bestanden (siehe 07) |
| Rhythmik | Ereignisse | Einsatz innerhalb der (Spur-)Periode, keine Überschreitung, Velocity 1–127, keine Überlappung in einstimmigen Rollen, Funktionscodes bekannt | bestanden |
| Rhythmik | Zyklen | Zyklusperioden kein Vielfaches des Takts; Wiederkehr = kgV / Taktlänge; Polymeter: Gesamtperiode = kgV der Spurperioden | bestanden |
| Motivik | Skala | jede Note in der deklarierten Skala (chromatische Motive ausdrücklich markiert) | bestanden |
| Motivik | Harmonieverträglichkeit | jeder Schwerpunktton ist Akkordton der Stütze – für Grundform, Reharmonisierung und alle Endungen | bestanden |
| Motivik | Rhythmus | keine Überlappung, Länge passt, Stütze lückenlos | bestanden |
| Morphing | Start/Ziel | Startklang aus Quellmodell (Tonklassen und Bass), Endklang im Zielmodell | bestanden |
| Morphing | Stimmführung | gehaltene Töne, Halbtonbewegungen und endende Stimmen aus echten Tonhöhen berechnet (keine behaupteten Werte) | bestanden |
| Morphing | Dauern | Zustandsdauern nicht kürzer als der kleinste harmonische Rhythmus beider Modelle; Gesamtdauer taktgleich | bestanden |
| Leitern | Anker | jedes Modell der Leiter enthält den Ankerakkord; Intensität monoton steigend | bestanden |
| Verweise | IDs | alle Rhythmus-, Profil-, Modell- und Motivverweise existieren | bestanden |



## Verwandte Modellpaare (nicht kritisch)

Gemeinsame Akkorde sind in modaler Harmonik unvermeidlich (I, ♭VII, IV, i …). Gemeldet werden Paare mit Akkordmengen-Jaccard ≥ 0,6. Kritisch wäre zusätzlich eine hohe Übereinstimmung der Akkordübergänge (≥ 0,4) bei Mengengleichheit ≥ 0,75 – dieser Fall tritt nicht mehr auf.

| Modell A | Modell B | Akkordmengen | Übergänge | Unterschied |
|---|---|---|---|---|
| H05 Grabgesang | H33 Ruinenkönig | 0.8 | 0.22 | Y 0.09 / 0.26, modal / modal |
| H06 Verlassene Kapelle | H49 Dorischer Aufstieg | 0.6 | 0.14 | Y 0.05 / 0.52, diatonisch / modal |
| H09 Hijaz-Bordun | H47 Wüstenzug | 0.75 | 0.25 | Y 0.05 / 0.54, modal / modal |
| H16 Ferne Mediante | H55 Pantriadische Brücke | 0.75 | 0.14 | Y 0.14 / 0.58, chromatisch-mediantisch / chromatisch-mediantisch |
| H22 Herdfeuer-Bordun | H44 Aufbruchsfanfare | 0.67 | 0.33 | Y 0.05 / 0.54, diatonisch / modal |
| H25 Hobbit-Pastorale | H72 Lichtdurchbruch | 0.67 | 0.2 | Y 0.20 / 0.80, diatonisch / chromatisch-mediantisch |
| H32 Edle Trauer | H80 Weite der Reiter | 0.67 | 0.43 | Y 0.30 / 0.66, modal / modal |
| H34 Neapolitanische Klage | H63 Dunkler Marsch | 0.6 | 0.22 | Y 0.38 / 0.76, diatonisch / diatonisch |
| H35 Grenzwacht-Quintsäulen | H45 Abgrund-Abstieg | 0.6 | 0.29 | Y 0.47 / 0.56, modal / modal |
| H36 Dorischer Horizont | H75 Einsamer Wanderer | 0.67 | 0.5 | Y 0.26 / 0.12, modal / modal |
| H39 Würdiges Ankommen | H71 Äolische Krönung | 0.6 | 0.29 | Y 0.43 / 0.90, modal / modal |
| H42 Ländliches Kreisen | H44 Aufbruchsfanfare | 0.6 | 0.43 | Y 0.41 / 0.54, modal / modal |
| H42 Ländliches Kreisen | H58 Reiter im Morgenlicht | 0.75 | 0.33 | Y 0.41 / 0.76, modal / modal |
| H42 Ländliches Kreisen | H59 Aufsteigender Bass zum Licht | 0.75 | 0.11 | Y 0.41 / 0.70, modal / diatonisch |
| H42 Ländliches Kreisen | H71 Äolische Krönung | 0.75 | 0.12 | Y 0.41 / 0.90, modal / modal |
| H43 Morgengrauen | H52 Fall und Erlösung | 0.6 | 0.0 | Y 0.45 / 0.57, hybrid / hybrid |
| H43 Morgengrauen | H58 Reiter im Morgenlicht | 0.6 | 0.14 | Y 0.45 / 0.76, hybrid / modal |
| H44 Aufbruchsfanfare | H59 Aufsteigender Bass zum Licht | 0.8 | 0.09 | Y 0.54 / 0.70, modal / diatonisch |
| H46 Phrygische Drohung | H63 Dunkler Marsch | 0.6 | 0.0 | Y 0.50 / 0.76, modal / diatonisch |
| H49 Dorischer Aufstieg | H58 Reiter im Morgenlicht | 0.6 | 0.14 | Y 0.52 / 0.76, modal / modal |
| H50 Äolischer Schub | H51 Hoffnung im Moll | 0.6 | 0.14 | Y 0.62 / 0.45, modal / hybrid |
| H51 Hoffnung im Moll | H53 Edles Opfer | 0.67 | 0.1 | Y 0.45 / 0.72, hybrid / diatonisch |
| H52 Fall und Erlösung | H58 Reiter im Morgenlicht | 0.6 | 0.0 | Y 0.57 / 0.76, hybrid / modal |
| H55 Pantriadische Brücke | H56 Ganztonbund | 0.67 | 0.0 | Y 0.58 / 0.70, chromatisch-mediantisch / chromatisch-mediantisch |
| H57 Gefährten-Sammlung | H59 Aufsteigender Bass zum Licht | 0.6 | 0.22 | Y 0.64 / 0.70, modal / diatonisch |
| H58 Reiter im Morgenlicht | H59 Aufsteigender Bass zum Licht | 0.6 | 0.0 | Y 0.76 / 0.70, modal / diatonisch |
| H58 Reiter im Morgenlicht | H71 Äolische Krönung | 0.6 | 0.12 | Y 0.76 / 0.90, modal / modal |
| H59 Aufsteigender Bass zum Licht | H71 Äolische Krönung | 0.6 | 0.1 | Y 0.70 / 0.90, diatonisch / modal |
| H63 Dunkler Marsch | H68 Verzweifelter Widerstand | 0.6 | 0.12 | Y 0.76 / 0.84, diatonisch / hybrid |
| H75 Einsamer Wanderer | H80 Weite der Reiter | 0.6 | 0.12 | Y 0.12 / 0.66, modal / modal |

Kritische Paare (Akkordmengen ≥ 0,75 und Übergänge ≥ 0,4): **0**.

## Korrekturen gegenüber Phase 1

| Phase-1-Stelle | Problem | Korrektur in Phase 2 |
|---|---|---|
| H05 „2:o7“ | Lehmans iiø7 ist halbvermindert, notiert war vollvermindert | Modell „Abschiedsglanz“ mit `2:ø7` (D–F–A♭–C); o7/ø7 als getrennte Codes |
| H24 Pedal-Pyramide | keine Einsatzzeiten, Tonhöhen, Haltedauern | sechs additive Einsätze mit Offset, Start und Dauer; jeder Abschnitt als explizite Tonmenge |
| H23 „madd9+b2(cl)“ | undefinierte Mischbezeichnung | `CL[0,1,3,7]` mit expliziter Tonmenge und Voicing |
| H25 „5add9“ | tonklassengleich mit sus2, doppelte Bezeichnung | nur noch `sus2`; Quartenstapel als Voicing-Typ `quartal` statt eigener Qualität |
| H11 „Bass zwischen 0 und 4 unentschieden“ | Bass nicht eindeutig | Necker-Würfel mit Pedal 4 (E), alle Bässe explizit |
| H30 „…/9:m@1 + P:0“ | Dauern und Pedal mehrdeutig | Untergang: vier Akkorde à 2 Viertel über Pedal C, explizite Basszuordnung |
| MF1 | Behauptete Stimmzahl falsch | Schrittanalyse aus Tonhöhen (siehe 08) |
| MF3 | Zielakkord-Tonmenge falsch, R-Operation falsch benannt | Neue, geprüfte Kette C → c → E♭ → e♭ |
| MF14 | „harter Schnitt oder Generalpause“ | regulärer Wechsel ohne automatische Pause |
| XY-Feld | X steuerte primär den Systemtyp; 8 Modelle bei Y < 0,2, keines unter 0,1 | 25 Modelle bei Y < 0,2, 14 unter 0,1; alle drei Farbsysteme über die ganze X-Achse verteilt |
| Y-Band-Tabelle | pauschale Aktivierungsschwellen für Rollen | profilabhängige weiche Ein-/Ausblendungen (06) |
| UNRUHE 85–100 | Tempo-Drift gefordert | entfernt; keine Tempo- oder Taktartänderung; vorhandene Engine-Einwürfe genutzt |
| R12 Polymeter | Gesamtzyklus nur behauptet | Spurperioden 12 und 20, Gesamtperiode 60 geprüft |
| 5/4-Muster | teilweise auf 4/4 gedacht | als unabhängige Zyklen mit Wiederkehrangabe getrennt dokumentiert |

## Nicht geprüfte oder nur vermutete Eigenschaften

- **Klangwirkung:** Kein Modell wurde akustisch vorgehört oder von Menschen bewertet. Die MIDI-Dateien im Ordner `midi/` dienen genau dieser Prüfung. Aussagen wie „archaisch“ oder „bedrohlich“ sind musiktheoretisch begründet, aber nicht empirisch überprüft.
- **Nähe zu Originalmelodien:** Kein Abgleich mit Shore-Melodien durchgeführt (keine Partituren verfügbar). Nur interne Unterscheidbarkeit geprüft.
- **Stilnähe einzelner Ableitungen (Sicherheit D):** freie Ableitungen sind stilistisch plausibel, aber nicht belegt.
- **Fan-Quellen [FAN]:** Progressionsklassen aus Fan-Katalogen (z. B. Ganzton-Kette, Tritonus-Pendel, Moll-add9) sind unsicher, auch wenn das abgeleitete Modell geprüft ist.
- **Tonfunktion NX und Q:** in Rhythmusmodellen symbolisch; die Auflösung auf Tonhöhen hängt von der Engine ab (siehe Codex-Übergabe).
- **Einflussradien σ:** aus Nachbarabständen berechnet; die Spielgefühl-Kalibrierung steht aus.
- **Texturprofil-Kurven und UNRUHE-Bänder:** Startwerte, nicht klanglich justiert.
