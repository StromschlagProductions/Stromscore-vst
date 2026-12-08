"""CINEMATIC AMERICANA – rhythmische Modelle (Forschungsformat).
Raster: 16 = Sechzehntel je 4/4-Takt · 12 = Achteltriolen je 4/4-Takt · 24 = Sechzehnteltriolen je 4/4-Takt.
Art (musikalische Zeitstruktur, streng unterschieden):
  '4/4'          binär, Periode = Vielfaches eines Takts (Primärmaterial)
  'Triolen'      ternäre Unterteilung im binären 4/4 (Raster 12/24), Schwerpunkte auf jeder Viertel
  '6/8-Gefühl'   Raster 12, Gruppen zu 3 Achteltriolen, Schwerpunkte 1 und 4 jeder 6er-Gruppe (lang–kurz-Wiegen)
  'Zyklus n'     unabhängige Periode, die über den 4/4-Takt hinweg weiterläuft (ergänzend, vollständig ausnotiert)
Ereignis = (Einsatz, Dauer, Velocity, Tonfunktion). Kein Modell setzt ein anderes DAW-Tempo oder eine andere Taktart voraus.
"""
R = []


def Rh(key, name, raster, periode, art, lanes, funktion, ausdruck, profil, stufe, sich, quelle, voraussetzung='beliebiger Akkordwechsel',
       variation='', lane_perioden=None):
    R.append(dict(key=key, name=name, raster=raster, periode=periode, art=art, lanes=lanes, funktion=funktion, ausdruck=ausdruck,
                  profil=profil, stufe=stufe, sicherheit=sich, quelle=quelle, voraussetzung=voraussetzung, variation=variation,
                  lane_perioden=lane_perioden or {}))

# ======================= Ruhige Landschaft (Y 0–20 %) ===========================
Rh('praerie_atem', 'Prärie-Atem', 16, 32, '4/4', {'Lange Fläche': [(0, 32, 56, 'V')]},
   'Gehaltene Fläche über zwei Takte; Schwellverlauf per Velocity-Kurve oder CC der DAW.', 'Weite, Stille', 'A', 'A', 'A',
   'QA10 (Ruhe statt Zielstreben)', voraussetzung='Akkordwechsel nicht öfter als alle 2 Takte')
Rh('quint_bordun', 'Quint-Bordun', 16, 64, '4/4', {'Langer Bass': [(0, 64, 58, 'B')], 'Lange Fläche': [(16, 48, 48, 'V-')]},
   'Bass liegt vier Takte, die Fläche setzt erst im zweiten Takt ein: Schichten kommen hinzu, statt dass Akkorde wechseln.', 'Weite, Ursprung', 'A', 'A', 'B',
   'QA8 (Sacred Harp: Zweiklänge), QA33', voraussetzung='Pedalmodelle oder Wechsel alle 4 Takte')
Rh('fernruf', 'Fernruf', 16, 64, '4/4', {'Gegenstimme': [(8, 20, 52, 'A*'), (40, 16, 48, 'A2')]},
   'Zwei lange, späte Töne der Gegenstimme in vier Takten – ein fernes Horn oder eine Solotrompete.', 'Ferne, Erinnerung', 'A', 'A', 'B',
   'QA5 (lyrisches Horn im Pastoraltopos), QA35 (Solotrompete)')
Rh('weiter_himmel', 'Weiter Himmel', 16, 64, '4/4', {'Lange Fläche': [(0, 64, 50, 'V-')], 'Tupfer': [(28, 6, 42, 'A*'), (52, 8, 40, 'A*+1')]},
   'Liegende Fläche, zwei hohe Einzeltöne an unvorhersehbaren Stellen.', 'Himmel, Licht', 'A', 'A', 'A', 'eigene Ableitung')
Rh('pastoral_bass_am', 'Pastoraler Bass', 16, 32, '4/4', {'Langer Bass': [(0, 12, 62, 'B'), (12, 4, 50, 'Q'), (16, 16, 58, 'B')]},
   'Grundton, kurze Quinte als Atemzug, erneuter Grundton: der Bass bewegt sich, ohne zu pulsieren.', 'Wärme, Natur', 'A', 'A', 'A', 'eigene Ableitung')
Rh('dezimen_bass', 'Dezimenbass', 16, 16, '4/4', {'Kurzer Bass': [(0, 8, 62, 'B'), (8, 8, 54, 'NX')], 'Gegenstimme': [(0, 8, 54, 'T+12'), (8, 8, 50, 'A2')]},
   'Halbe Noten im Bass mit Hinführung zum nächsten Basston; die Gegenstimme läuft in Dezimen darüber.', 'lyrische Bassführung', 'A', 'A', 'A',
   'eigene Ableitung (Dezimenkontrapunkt)')
Rh('stufenbass', 'Stufenbass', 16, 16, '4/4', {'Kurzer Bass': [(0, 4, 64, 'B'), (4, 4, 54, 'Q'), (8, 4, 58, 'B+12'), (12, 4, 54, 'NX')]},
   'Viertelbass mit Quinte, Oktave und Hinführung – dezent volkstümlich, ohne Hoedown-Charakter.', 'Gehen, Alltag', 'A', 'A', 'A', 'QA27')
Rh('klavier_einzeln', 'Einzelne Klaviertöne', 16, 32, '4/4',
   {'Arpeggio': [(0, 4, 52, 'A1'), (6, 4, 46, 'A3'), (12, 4, 48, 'A2'), (20, 6, 44, 'A*'), (28, 4, 42, 'A2')]},
   'Fünf einzelne Klaviertöne in zwei Takten, unregelmäßig verteilt – „ein Ton nach dem anderen“.', 'Kinderperspektive, Einsamkeit', 'A', 'A', 'B',
   'QA12 (Bernstein: Klavier Ton für Ton als Kinderperspektive)')
Rh('klavier_wiege', 'Klavier-Wiege', 16, 16, '4/4',
   {'Arpeggio': [(0, 2, 60, 'A1'), (2, 2, 50, 'A2'), (4, 2, 54, 'A3'), (6, 2, 50, 'A*'), (8, 2, 56, 'A1'), (10, 2, 48, 'A2'), (12, 2, 52, 'A3'), (14, 2, 46, 'A2')],
    'Kurzer Bass': [(0, 8, 58, 'B'), (8, 8, 52, 'Q')]},
   'Gebrochene Achtel aufwärts und zurück, darunter halbe Noten im Bass.', 'Geborgenheit, intime Klavierlage', 'A', 'A', 'A', 'QA16, eigene Ableitung')
Rh('grusin_klavier', 'Klavier-Ballade (synkopiert)', 16, 16, '4/4',
   {'Kurze Fläche': [(0, 6, 58, 'V-'), (6, 2, 50, 'V-'), (10, 6, 54, 'V')], 'Langer Bass': [(0, 16, 58, 'B')]},
   'Akkordanschlag auf 1, Antizipation auf 2-und, Nachschlag auf 3-und; Bass liegt. Jazznahe Ballade.', 'Intimität, Nachdenklichkeit', 'A', 'A', 'A',
   'QA16 (Grusin: jazzbeeinflusste Klavierharmonik)')
Rh('klavier_teppich', 'Klavierteppich', 16, 32, '4/4',
   {'Arpeggio': [(0, 2, 54, 'A1'), (2, 2, 46, 'A3'), (4, 2, 50, 'A2'), (6, 2, 46, 'A*'), (8, 2, 52, 'A1'), (10, 2, 46, 'A3'), (12, 2, 48, 'A2'), (14, 2, 44, 'A3'),
                 (16, 2, 54, 'A1'), (18, 2, 46, 'A2'), (20, 2, 50, 'A3'), (22, 2, 46, 'A*'), (24, 2, 52, 'A2'), (26, 2, 46, 'A3'), (28, 2, 48, 'A1'), (30, 2, 44, 'A2')]},
   'Ununterbrochene, leise Achtelbewegung, deren Tonfolge sich im zweiten Takt verschiebt – ein „mäanderndes Klavierbett“.', 'Natur, Fluss, Zeit', 'A', 'A', 'B',
   'QA19 (Isham: mäanderndes Klavierbett), QA14')
Rh('rubato_332', 'Weiche 3+3+2-Gruppen', 16, 16, '4/4',
   {'Arpeggio': [(0, 2, 60, 'A1'), (2, 2, 48, 'A2'), (4, 2, 48, 'A3'), (6, 2, 56, 'A1'), (8, 2, 46, 'A2'), (10, 2, 46, 'A3'), (12, 2, 54, 'A2'), (14, 2, 46, 'A*')]},
   'Achtel in Gruppen 3+3+2, leise und gebunden: die Copland-Akzentgruppe als sanfte Bewegung.', 'Unruhe der Gedanken, Unterwegssein', 'A', 'A', 'A',
   'QA33/QA35 (Copland-Rhythmik), eigene Ableitung')
Rh('gitarre_picking', 'Gitarren-Picking', 16, 16, '4/4',
   {'Kurzer Bass': [(0, 4, 62, 'B'), (4, 4, 54, 'Q'), (8, 4, 58, 'B'), (12, 4, 54, 'Q')],
    'Arpeggio': [(2, 2, 48, 'A2'), (5, 1, 44, 'A3'), (6, 2, 46, 'A*'), (10, 2, 48, 'A2'), (13, 1, 44, 'A3'), (14, 2, 46, 'A*')]},
   'Wechselbass auf den Vierteln, Diskant auf den Achteln dazwischen – akustische Gitarre, sehr leise spielbar.', 'Veranda, Folk-Wärme', 'A', 'A', 'B',
   'QA15 (The River: gitarrengeführte Intimität), QA27')
Rh('gitarre_strum', 'Sanfter Gitarrenanschlag', 16, 16, '4/4',
   {'Kurze Fläche': [(0, 3, 56, 'V'), (4, 2, 44, 'V-'), (6, 2, 46, 'V'), (10, 2, 44, 'V-'), (12, 4, 50, 'V')]},
   'Anschläge auf 1, 2, 2-und, 3-und, 4 – weich, ohne Country-Backbeat.', 'Freundschaft, Lagerfeuer', 'A', 'A', 'A', 'QA27')
Rh('harfe_welle', 'Harfenwelle', 16, 16, '4/4',
   {'Arpeggio': [(0, 1, 54, 'A1'), (1, 1, 46, 'A2'), (2, 1, 48, 'A3'), (3, 1, 46, 'A*'), (4, 1, 50, 'A3'), (5, 1, 44, 'A2'), (6, 1, 46, 'A1'), (7, 1, 40, 'A2'),
                 (8, 1, 52, 'A2'), (9, 1, 44, 'A3'), (10, 1, 48, 'A*'), (11, 1, 44, 'A*+1'), (12, 1, 48, 'A*'), (13, 1, 42, 'A3'), (14, 1, 44, 'A2'), (15, 1, 40, 'A1')]},
   'Sechzehntel auf und ab, im zweiten Halbtakt mit Nebenton über der Spitze.', 'Wasser, Licht, Staunen', 'A', 'A', 'A', 'QA24 (Always: Harfe, Celesta, Klavier)')
Rh('synth_puls', 'Synthesizer-Puls', 16, 16, '4/4',
   {'Kurze Fläche': [(0, 2, 52, 'V-'), (2, 2, 42, 'V-'), (4, 2, 46, 'V-'), (6, 2, 42, 'V-'), (8, 2, 48, 'V-'), (10, 2, 42, 'V-'), (12, 2, 46, 'V-'), (14, 2, 42, 'V-')]},
   'Weiche, gleichmäßige Achtel einer Synthesizerfläche, kaum akzentuiert.', 'Ahnung, Traum, Feld', 'A', 'A', 'B',
   'QA14 (Field of Dreams: elektronisch), QA22 (Hoosiers: Orchester-Elektronik-Hybrid)')
Rh('mundharmonika_atem', 'Atmende Gegenstimme', 16, 32, '4/4', {'Gegenstimme': [(0, 12, 50, 'A2'), (12, 4, 44, 'A3'), (16, 16, 48, 'A3')]},
   'Lange Töne mit Wechsel zum Nachbarton im Akkord – Akkordeon, Harmonium oder dezente Mundharmonika.', 'Ländliche Nähe', 'A', 'B', 'B',
   'QA27 (Poledouris: Akkordeon statt Mundharmonika)')
Rh('pauke_fern', 'Fernes Grollen', 16, 64, '4/4', {'Drums': [(0, 8, 40, 'DR:pauke'), (36, 4, 34, 'DR:pauke'), (40, 8, 38, 'DR:pauke')]},
   'Drei leise Paukenschläge in vier Takten – Gewitter am Horizont.', 'ferne Bedrohung der Weite', 'A', 'A', 'A', 'eigene Ableitung')

# ======================= Dreier, Sechser, Zyklen ================================
Rh('walzer_veranda', 'Veranda-Walzer (3/4-Zyklus)', 16, 12, 'Zyklus 3/4',
   {'Kurzer Bass': [(0, 4, 62, 'B')], 'Kurze Fläche': [(4, 4, 48, 'V-'), (8, 4, 46, 'V-')]},
   'Walzerfigur als eigener Zyklus von drei Vierteln über dem 4/4-Takt; Wiederkehr der Takteins nach 3 Takten.', 'Erinnerung, Schaukelstuhl', 'A', 'B', 'B',
   'QA12 (Walzer in Mockingbird als Erinnerungsfigur)', voraussetzung='Akkordwechsel ≥ 1 Takt')
Rh('wiege_68_am', 'Wiege (6/8-Gefühl)', 12, 12, '6/8-Gefühl',
   {'Arpeggio': [(0, 2, 58, 'A1'), (2, 1, 44, 'A2'), (3, 2, 48, 'A3'), (5, 1, 42, 'A2'), (6, 2, 54, 'A1'), (8, 1, 44, 'A3'), (9, 2, 46, 'A*'), (11, 1, 40, 'A2')],
    'Langer Bass': [(0, 12, 52, 'B')]},
   'Lang–kurz-Gruppen zu drei Achteltriolen; Schwerpunkte auf Gruppe 1 und 4.', 'Wiegen, Familie', 'A', 'A', 'A', 'eigene Ableitung')
Rh('triolen_harfe', 'Harfentriolen', 12, 12, 'Triolen',
   {'Arpeggio': [(0, 1, 58, 'A1'), (1, 1, 44, 'A2'), (2, 1, 46, 'A3'), (3, 1, 52, 'A2'), (4, 1, 44, 'A3'), (5, 1, 46, 'A*'), (6, 1, 54, 'A1'), (7, 1, 44, 'A3'),
                 (8, 1, 46, 'A*'), (9, 1, 50, 'A3'), (10, 1, 44, 'A2'), (11, 1, 42, 'A1')]},
   'Achteltriolen, jede Viertel leicht betont, im binären Takt.', 'Fluss, Bewegung', 'A', 'A', 'A', 'eigene Ableitung')
Rh('zyklus_5_klavier', 'Klavier gegen den Takt (5/8-Zyklus)', 16, 10, 'Zyklus 5/8',
   {'Arpeggio': [(0, 2, 56, 'A1'), (2, 2, 46, 'A3'), (4, 2, 50, 'A2'), (6, 2, 46, 'A*'), (8, 2, 44, 'A3')]},
   'Fünf Achtel als eigener Zyklus; die Figur verschiebt sich gegen den Takt und trifft nach 5 Takten wieder die Eins.', 'Zeitlosigkeit, Erinnerungsschleife', 'A', 'B', 'D',
   'eigene Ableitung', voraussetzung='Akkordwechsel ≥ 1 Takt')

# ======================= Familie, Freundschaft, Kleinstadt ======================
Rh('folk_schaukel', 'Folk-Schaukel', 16, 16, '4/4', {'Kurzer Bass': [(0, 8, 60, 'B'), (8, 8, 54, 'Q')], 'Kurze Fläche': [(4, 12, 44, 'V-')]},
   'Halbe Noten im Bass, der Akkord setzt gebunden auf Zählzeit 2 ein und klingt bis zum Taktende – Zweierbewegung ohne Boom-Chick-Wechsel.',
   'Freundschaft, Alltag', 'A', 'A', 'A', 'QA27, QA37 (Western-Marker vermeiden), eigene Ableitung')
Rh('kinder_pizz', 'Kinder-Pizzicato', 16, 16, '4/4',
   {'Kurzer Bass': [(0, 1, 70, 'B'), (4, 1, 60, 'Q'), (6, 1, 56, 'B+12'), (8, 1, 66, 'B'), (12, 1, 58, 'Q'), (14, 1, 54, 'NX')]},
   'Kurze Pizzicati mit Oktavsprung und Hinführung – verspielt.', 'Kinder, Neugier', 'A', 'A', 'A', 'QA21 (Broughton: Humor und Wärme)')
Rh('holz_staccato', 'Holzbläser-Staccato', 16, 16, '4/4',
   {'Gegenstimme': [(2, 1, 58, 'A*'), (3, 1, 52, 'A*-1'), (4, 2, 60, 'A*'), (10, 1, 56, 'A3'), (11, 1, 50, 'A2'), (12, 2, 58, 'A3')]},
   'Kurze Holzbläserfiguren mit Nebenton, je zweimal pro Takt.', 'Kleinstadtleben, Schmunzeln', 'A', 'A', 'A', 'eigene Ableitung')
Rh('kleinstadt_marsch', 'Kleinstadt-Schritt', 16, 16, '4/4',
   {'Kurzer Bass': [(0, 4, 72, 'B'), (8, 4, 66, 'Q')], 'Kurze Fläche': [(4, 2, 56, 'V-'), (12, 2, 56, 'V-')],
    'Drums': [(0, 2, 40, 'DR:besen'), (4, 2, 50, 'DR:rim'), (8, 2, 40, 'DR:besen'), (12, 2, 50, 'DR:rim')]},
   'Leichter Zweierschritt mit Besen und Randschlag; kein Marschpathos. Nähe zum Boom-Chick-Wechsel: punktuell einsetzen.', 'Hauptstraße, Begegnung', 'A', 'A', 'A', 'eigene Ableitung')
Rh('besen_puls', 'Besen-Puls', 16, 16, '4/4',
   {'Drums': [(0, 2, 40, 'DR:besen'), (2, 2, 34, 'DR:besen'), (4, 2, 46, 'DR:besen'), (6, 2, 34, 'DR:besen'), (8, 2, 40, 'DR:besen'), (10, 2, 34, 'DR:besen'),
              (12, 2, 46, 'DR:besen'), (14, 2, 34, 'DR:besen')]},
   'Achtel mit Besen, 2 und 4 leicht betont – weiche Perkussion für familiäre Szenen.', 'Gemütlichkeit', 'A', 'A', 'A', 'eigene Ableitung')

# ======================= Aufbruch, Abenteuer, Drama =============================
Rh('aufbruch_achtel', 'Aufbruch-Achtel', 16, 16, '4/4',
   {'Kurze Fläche': [(0, 2, 84, 'V'), (2, 2, 62, 'V-'), (4, 2, 66, 'V-'), (6, 2, 62, 'V-'), (8, 2, 78, 'V'), (10, 2, 62, 'V-'), (12, 2, 66, 'V-'), (14, 2, 62, 'V-')],
    'Langer Bass': [(0, 8, 76, 'B'), (8, 8, 70, 'Q')]},
   'Gleichmäßige Streicherachtel mit Betonung auf 1 und 3, halbe Noten im Bass.', 'optimistischer Aufbruch', 'A', 'A', 'A', 'eigene Ableitung')
Rh('copland_332', 'Copland-Akzentgruppen', 16, 16, '4/4',
   {'Kurze Fläche': [(0, 2, 96, 'V'), (2, 2, 60, 'V-'), (4, 2, 60, 'V-'), (6, 2, 92, 'V'), (8, 2, 60, 'V-'), (10, 2, 60, 'V-'), (12, 2, 90, 'V'), (14, 2, 62, 'V-')],
    'Kurzer Bass': [(0, 2, 96, 'B'), (6, 2, 90, 'B'), (12, 2, 88, 'Q')]},
   'Achtel in 3+3+2 mit starken Akzenten auf 1, 2-und und 4: energische Americana-Rhythmik.', 'Abenteuer, Weite in Bewegung', 'A', 'A', 'B',
   'QA35 (rhythmisch bewegte Westernpartituren), QA3, QA33')
Rh('praerie_galopp', 'Prärie-Galopp', 16, 16, '4/4',
   {'Kurzer Bass': [(0, 2, 88, 'B'), (2, 1, 64, 'B'), (3, 1, 66, 'B'), (4, 2, 84, 'Q'), (6, 1, 62, 'Q'), (7, 1, 64, 'Q'),
                    (8, 2, 86, 'B'), (10, 1, 62, 'B'), (11, 1, 64, 'B'), (12, 2, 82, 'Q'), (14, 1, 62, 'Q'), (15, 1, 64, 'Q')]},
   'Lang–kurz–kurz im Bass. Bewusst nur punktuell einsetzen (Western-Anklang), nie als Grundrhythmus des Profils.', 'Ritt, Galopp', 'A', 'B', 'B',
   'QA30 (Silverado), QA27')
Rh('trommel_abenteuer', 'Abenteuer-Trommel', 16, 16, '4/4',
   {'Drums': [(0, 1, 90, 'DR:snare'), (2, 1, 60, 'DR:snare'), (3, 1, 64, 'DR:snare'), (4, 2, 80, 'DR:snare'), (6, 2, 60, 'DR:snare'), (8, 1, 86, 'DR:snare'),
              (10, 1, 60, 'DR:snare'), (11, 1, 64, 'DR:snare'), (12, 2, 80, 'DR:snare'), (14, 2, 60, 'DR:snare'), (0, 4, 96, 'DR:tief'), (8, 4, 90, 'DR:tief')]},
   'Kleine Trommel mit Vorschlägen, große Trommel auf 1 und 3.', 'Abenteuer, Entschlossenheit', 'A', 'A', 'A', 'eigene Ableitung')
Rh('drama_ostinato', 'Drama-Ostinato', 16, 16, '4/4',
   {'Kurzer Bass': [(0, 2, 90, 'B'), (2, 2, 70, 'B+12'), (4, 2, 84, 'B'), (6, 2, 70, 'B+12'), (8, 2, 88, 'B'), (10, 2, 70, 'B+12'), (12, 2, 84, 'B'), (14, 2, 70, 'B+12')]},
   'Oktavierende Achtel im Bass, gleichmäßig drängend.', 'Gefahr, Schicksal', 'A', 'A', 'A', 'eigene Ableitung')
Rh('pauke_drama', 'Pauken-Drama', 16, 32, '4/4',
   {'Drums': [(0, 8, 100, 'DR:pauke'), (24, 1, 64, 'DR:pauke'), (25, 1, 68, 'DR:pauke'), (26, 1, 72, 'DR:pauke'), (27, 1, 76, 'DR:pauke'), (28, 1, 80, 'DR:pauke'),
              (29, 1, 84, 'DR:pauke'), (30, 1, 88, 'DR:pauke'), (31, 1, 92, 'DR:pauke')], 'Langer Bass': [(0, 32, 80, 'B')]},
   'Paukenschlag auf der Eins, Crescendo-Wirbel im zweiten Takt in den nächsten Schlag.', 'Schicksal, Tragödie', 'A', 'A', 'A', 'eigene Ableitung')
Rh('blech_ruf', 'Blechruf', 16, 32, '4/4', {'Stich': [(0, 2, 104, 'A*'), (3, 1, 90, 'A*'), (4, 4, 100, 'A*'), (16, 6, 96, 'A3'), (24, 4, 88, 'A*')]},
   'Kurz–kurz–lang auf dem Spitzenton, ein zweiter Ruf eine Stimme tiefer.', 'heroischer, aber menschlicher Ruf', 'A', 'A', 'B',
   'QA23 (The Natural: aufsteigende Blechfanfare), QA35')

# ======================= Unheimlich ===========================================
Rh('herzschlag_tief', 'Tiefer Herzschlag', 16, 16, '4/4', {'Drums': [(0, 1, 70, 'DR:tief'), (3, 1, 56, 'DR:tief')]},
   'Ein Herzschlag pro Takt (lang–kurz); Instrument frei (große Trommel, tiefe Pauke, Synth-Bass-Drum).', 'Anspannung, Unbehagen', 'A', 'A', 'A', 'eigene Ableitung')
Rh('uhr_ticken', 'Uhr im Flur', 16, 16, '4/4',
   {'Drums': [(0, 1, 50, 'DR:holz'), (4, 1, 40, 'DR:holz'), (8, 1, 46, 'DR:holz'), (12, 1, 40, 'DR:holz')], 'Tupfer': [(14, 2, 36, 'A*+1')]},
   'Holzblock auf jeder Viertel wie eine Pendeluhr, ein leiser Nebenton im Tupfer kurz vor der Eins.', 'Warten, Kleinstadtstille', 'A', 'A', 'A', 'eigene Ableitung')

# ======================= Hymnus, große Auflösung ===============================
Rh('hymnus_halbe', 'Choral in Halben', 16, 16, '4/4', {'Lange Fläche': [(0, 8, 64, 'V'), (8, 8, 60, 'V')], 'Langer Bass': [(0, 8, 66, 'B'), (8, 8, 62, 'B')]},
   'Akkordischer Choralsatz in halben Noten – Gemeindegesang, Hymnus.', 'Würde, Gemeinschaft', 'A', 'A', 'B', 'QA4, QA7')
Rh('hymnus_viertel', 'Choral in Vierteln', 16, 16, '4/4',
   {'Kurze Fläche': [(0, 4, 72, 'V'), (4, 4, 62, 'V'), (8, 4, 68, 'V'), (12, 4, 62, 'V')], 'Kurzer Bass': [(0, 4, 72, 'B'), (4, 4, 62, 'B'), (8, 4, 68, 'B'), (12, 4, 62, 'NX')]},
   'Viertelchoral, Bass führt zum nächsten Akkord hin.', 'Feierlichkeit, Aufrichtung', 'A', 'A', 'B', 'QA4, QA7')
Rh('grosse_aufloesung', 'Große Auflösung', 16, 64, '4/4',
   {'Lange Fläche': [(0, 64, 90, 'V')], 'Langer Bass': [(0, 64, 92, 'B')],
    'Drums': [(0, 8, 96, 'DR:becken'), (0, 16, 100, 'DR:pauke'), (56, 8, 80, 'DR:becken')]},
   'Vier Takte Tutti-Klang, Becken und Pauke auf der Eins, Beckenschwell in den nächsten Einsatz.', 'Erfüllung, Triumph', 'A', 'A', 'A', 'eigene Ableitung')


# ======================= Langsame Verdichtung (8 Takte) ========================
def _verdichtung():
    arp = []
    # Takte 1–2: Viertel, Takte 3–4: Viertel + Achtel-Nachschläge, Takte 5–6: Achtel, Takte 7–8: Achtel mit Sechzehntel-Vorschlägen
    seqA = ['A1', 'A2', 'A3', 'A*']
    for bar in range(8):
        base = bar * 16
        if bar < 2:
            for k in range(4):
                arp.append((base + 4 * k, 4, 44 + 2 * bar, seqA[k]))
        elif bar < 4:
            for k in range(4):
                arp.append((base + 4 * k, 2, 48, seqA[k]))
                arp.append((base + 4 * k + 2, 2, 42, seqA[(k + 1) % 4]))
        elif bar < 6:
            for k in range(8):
                arp.append((base + 2 * k, 2, 56 if k % 2 == 0 else 48, seqA[k % 4]))
        else:
            for k in range(8):
                arp.append((base + 2 * k, 1, 64 if k % 2 == 0 else 54, seqA[k % 4]))
                arp.append((base + 2 * k + 1, 1, 50, seqA[(k + 2) % 4]))
    bass = [(64, 16, 60, 'B'), (80, 16, 60, 'B'), (96, 8, 66, 'B'), (104, 8, 62, 'Q'), (112, 8, 72, 'B'), (120, 8, 68, 'NX')]
    return {'Arpeggio': arp, 'Kurzer Bass': bass}


Rh('langsame_verdichtung', 'Langsame Verdichtung (8 Takte)', 16, 128, '4/4', _verdichtung(),
   'Acht Takte, in denen das Arpeggio von Vierteln über Achtel zu Sechzehnteln verdichtet; der Bass kommt in Takt 5 hinzu. Kein Pflichtablauf: '
   'die Phase läuft mit, ein Sprung übernimmt die aktuelle Position.', 'organisches Wachsen, Intimität → Größe', 'A', 'B', 'D', 'eigene Ableitung')


# Unverbindliche Tempoempfehlungen (BPM, Viertel). Die DAW-Taktart und das DAW-Tempo bleiben immer unverändert;
# Steigerungen entstehen durch Notenwerte, Verdichtung, Akzente und Schichten, nie durch Tempowechsel.
TEMPO = {
    'praerie_atem': '50–66', 'quint_bordun': '50–66', 'fernruf': '50–66', 'weiter_himmel': '50–66', 'pastoral_bass_am': '60–76', 'dezimen_bass': '60–76',
    'stufenbass': '66–88', 'klavier_einzeln': '56–72', 'klavier_wiege': '60–80', 'grusin_klavier': '56–72 (rubato)', 'klavier_teppich': '60–80',
    'rubato_332': '66–88', 'gitarre_picking': '66–88', 'gitarre_strum': '72–96', 'harfe_welle': '60–80', 'synth_puls': '60–84', 'mundharmonika_atem': '56–72',
    'pauke_fern': '50–66', 'walzer_veranda': '84–108 (Zyklus-Viertel)', 'wiege_68_am': '50–66 (punktierte Viertel des Gefühls = halbe Viertelzahl)',
    'triolen_harfe': '56–76', 'zyklus_5_klavier': '60–80', 'folk_schaukel': '72–96', 'kinder_pizz': '84–112', 'holz_staccato': '84–112',
    'kleinstadt_marsch': '84–108', 'besen_puls': '72–96', 'aufbruch_achtel': '96–126', 'copland_332': '100–132', 'praerie_galopp': '108–132',
    'trommel_abenteuer': '100–132', 'drama_ostinato': '72–100', 'pauke_drama': '60–90', 'blech_ruf': '72–100', 'herzschlag_tief': '50–72',
    'uhr_ticken': '56–72', 'hymnus_halbe': '56–72', 'hymnus_viertel': '56–72', 'grosse_aufloesung': '56–76', 'langsame_verdichtung': '60–84',
}
