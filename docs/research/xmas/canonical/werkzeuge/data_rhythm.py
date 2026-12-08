"""X-MAS – rhythmische Modelle (Forschungsformat).
Raster: 16 = Sechzehntel je 4/4-Takt · 12 = Achteltriolen je 4/4-Takt · 24 = Sechzehnteltriolen je 4/4-Takt.
Art (musikalische Zeitstruktur, streng unterschieden):
  '4/4'          binär, Periode = Vielfaches eines Takts
  'Triolen'      ternäre Unterteilung im binären 4/4 (Raster 12/24), Schwerpunkte auf jeder Viertel
  '6/8-Gefühl'   Raster 12, Gruppen zu 3 Achteltriolen, Schwerpunkte 1 und 4 jeder 6er-Gruppe (lang–kurz-Wiegen)
  'Zyklus n'     unabhängige Periode, die über den 4/4-Takt hinweg weiterläuft (z. B. 3/4 = 12 Sechzehntel)
Ereignis = (Einsatz, Dauer, Velocity, Tonfunktion).
"""
R = []
V = {'X': 104, 'x': 80, 'o': 64, 'g': 48}


def pat(s, func, dur=1, vel=V):
    out = []
    for i, ch in enumerate(s.replace(' ', '').replace('|', '')):
        if ch in vel:
            out.append((i, dur, vel[ch], func))
    return out


def Rh(key, name, raster, periode, art, lanes, funktion, ausdruck, profil, stufe, sich, quelle, voraussetzung='beliebiger Akkordwechsel',
       variation='', lane_perioden=None):
    R.append(dict(key=key, name=name, raster=raster, periode=periode, art=art, lanes=lanes, funktion=funktion, ausdruck=ausdruck,
                  profil=profil, stufe=stufe, sicherheit=sich, quelle=quelle, voraussetzung=voraussetzung, variation=variation,
                  lane_perioden=lane_perioden or {}))

# ======================= Winterruhe ============================================
Rh('atem', 'Atemfläche', 16, 32, '4/4', {'Lange Fläche': [(0, 32, 58, 'V')]},
   'Gehaltene Fläche über zwei Takte, Schwellverlauf per Velocity-Kurve/CC der DAW.', 'Stille, Atem', 'XA', 'A', 'A', 'R1; Q5 (Hall, lange Werte)',
   voraussetzung='Akkordwechsel nicht öfter als alle 2 Takte')
Rh('atem_versetzt', 'Versetzte Winterfläche', 16, 32, '4/4', {'Lange Fläche': [(6, 26, 52, 'V')], 'Langer Bass': [(0, 32, 56, 'B')]},
   'Fläche setzt auf 2-und ein, der Bass trägt den Taktanfang allein.', 'Zögern, Nachklang', 'XA', 'A', 'A', 'R1 (versetzte Einsätze)',
   voraussetzung='Akkordwechsel alle 2 Takte')
Rh('bass_lang', 'Liegender Bass', 16, 32, '4/4', {'Langer Bass': [(0, 32, 60, 'B')]},
   'Doppeltakt-Halteton; bei Pedalmodellen identisch mit dem Pedal.', 'Grund, Halt', 'XA', 'A', 'A', 'K8 (Pedal)')
Rh('atmender_bass', 'Atmender Bass', 16, 16, '4/4', {'Langer Bass': [(0, 10, 64, 'B'), (10, 6, 52, 'Q')]},
   'Grundton auf 1, Quinte auf 3-und – der Bass atmet ohne Puls.', 'Wärme, ruhige Bewegung', 'XA', 'A', 'A', 'R18')
Rh('schneetupfer', 'Schneetupfer', 16, 32, '4/4', {'Tupfer': [(5, 3, 46, 'A*'), (19, 2, 40, 'A3'), (29, 3, 44, 'A*+1')]},
   'Drei einzelne hohe Töne in zwei Takten, nie auf der Eins.', 'Schneeflocken, Funkeln', 'X', 'A', 'A', 'R1/R19; Q5 (metallische Einzelereignisse)')
Rh('stille_glocke', 'Stille Glocke', 16, 64, '4/4', {'Drums': [(0, 8, 46, 'DR:glocke')], 'Stich': [(40, 12, 40, 'B+24')]},
   'Ein leiser Glockenschlag pro vier Takte, ein ferner Nachklang in Takt 3.', 'Nacht, Zeit, Kirche in der Ferne', 'X', 'A', 'A',
   'Q17 (Glocken als Weihnachtskürzel), Q5 (metallische Perkussion)')
Rh('schneefall_5', 'Schneefall (5er-Zyklus)', 16, 10, 'Zyklus 5/8', {'Tupfer': [(0, 2, 50, 'A*'), (6, 2, 42, 'A3')]},
   'Zwei Tupfer pro 5 Achteln; läuft gegen den Takt und trifft nach 5 Takten wieder die Eins.', 'unregelmäßig fallender Schnee', 'X', 'B', 'D',
   'R19 (polymetrischer Schnee)', voraussetzung='beliebig (nur Akkordtöne)')

# ======================= Spieluhr und Celesta ==================================
Rh('spieluhr_8', 'Spieluhr-Ostinato', 16, 16, '4/4',
   {'Arpeggio': [(0, 2, 62, 'A2'), (2, 2, 52, 'A4'), (4, 2, 58, 'A*'), (6, 2, 50, 'A3'), (8, 2, 60, 'A2'), (10, 2, 50, 'A4'),
                 (12, 2, 56, 'A*+1'), (14, 2, 48, 'A*')]},
   'Hohe Achtel mit Nebenton auf 4 – mechanische Gleichmäßigkeit, leichte Betonung auf 1 und 3.', 'Spieluhr, Kinderzimmer', 'X', 'A', 'A',
   'R2; Q5 (Arpeggien in 62 % der Winterbeispiele)')
Rh('spieluhr_3achtel', 'Spieluhr gegen den Takt (3er-Zyklus)', 16, 6, 'Zyklus 3/8',
   {'Arpeggio': [(0, 2, 60, 'A2'), (2, 2, 50, 'A*'), (4, 2, 54, 'A3')]},
   'Drei Achtel als eigener Zyklus über 4/4: das Muster verschiebt sich jede Viertel und kehrt nach 3 Takten zurück.',
   'Verzauberung, schwebende Mechanik', 'X', 'B', 'D', 'R2 (Periode 3 Achtel gegen 4/4)', voraussetzung='Akkordwechsel ≥ 1 Takt')
Rh('spieluhr_5achtel', 'Spieluhr gegen den Takt (5er-Zyklus)', 16, 10, 'Zyklus 5/8',
   {'Arpeggio': [(0, 2, 60, 'A1'), (2, 2, 50, 'A3'), (4, 2, 54, 'A*'), (6, 2, 48, 'A3'), (8, 2, 52, 'A2')]},
   'Fünf Achtel als eigener Zyklus; Wiederkehr nach 5 Takten.', 'Schneekugel, Wirbel', 'X', 'B', 'D', 'R2', voraussetzung='Akkordwechsel ≥ 1 Takt')
Rh('celesta_16', 'Celesta-Figur', 16, 16, '4/4',
   {'Tupfer': [(0, 1, 66, 'A*'), (1, 1, 50, 'A*+1'), (2, 2, 58, 'A*'), (8, 1, 60, 'A*'), (9, 1, 46, 'A*-1'), (10, 2, 54, 'A*'),
               (12, 1, 50, 'A3'), (13, 3, 44, 'A*')]},
   'Sechzehntel-Umspielungen der höchsten Akkordstimme, dazwischen Luft.', 'Glitzern, Zauberstab', 'X', 'A', 'A', 'R3; Q18 (Celesta)')
Rh('celesta_triolen', 'Celesta-Triolen', 24, 24, 'Triolen',
   {'Tupfer': [(0, 1, 64, 'A*'), (1, 1, 50, 'A*+1'), (2, 1, 54, 'A*'), (6, 2, 52, 'A3'), (12, 1, 60, 'A*'), (13, 1, 48, 'A*-1'), (14, 1, 52, 'A*'),
               (18, 4, 46, 'A4')]},
   'Sechzehnteltriolen als Verzierung auf 1 und 3 im binären Takt.', 'Funkeln, Magie', 'X', 'A', 'D', 'R3')

# ======================= Arpeggien ============================================
Rh('welle_8', 'Lyrische Welle', 16, 16, '4/4',
   {'Arpeggio': [(0, 2, 58, 'A1'), (2, 2, 50, 'A2'), (4, 2, 54, 'A3'), (6, 2, 50, 'A4'), (8, 2, 56, 'A*'), (10, 2, 50, 'A4'), (12, 2, 52, 'A3'), (14, 2, 48, 'A2')]},
   'Achtel auf und ab durch die Oberstimmen.', 'Fluss, Erinnerung', 'XA', 'A', 'A', 'R14')
Rh('klavier_arpeggio', 'Klavier-Arpeggio', 16, 16, '4/4',
   {'Arpeggio': [(0, 2, 62, 'B'), (2, 2, 50, 'Q'), (4, 2, 54, 'B+12'), (6, 2, 50, 'A2'), (8, 2, 58, 'A3'), (10, 2, 52, 'A*'), (12, 2, 54, 'A3'), (14, 2, 48, 'A2')]},
   'Vom Bass über zwei Oktaven aufwärts und zurück; Rubato über Velocity, nicht über Timing.', 'Kaminzimmer, Erinnerung', 'XA', 'A', 'B',
   'R14 (Klavierfokus Grusin/Horner, Q20/Q21)')
Rh('harfe_triolen', 'Harfen-Triolen', 12, 12, 'Triolen',
   {'Arpeggio': [(0, 1, 60, 'A1'), (1, 1, 50, 'A2'), (2, 1, 52, 'A3'), (3, 1, 56, 'A4'), (4, 1, 50, 'A*'), (5, 1, 48, 'A4'),
                 (6, 1, 58, 'A1'), (7, 1, 48, 'A3'), (8, 1, 52, 'A*'), (9, 1, 54, 'A4'), (10, 1, 48, 'A3'), (11, 1, 46, 'A2')]},
   'Gleichmäßige Achteltriolen, Betonung auf jeder Viertel (keine 6/8-Gruppierung).', 'Glanz, Fließen', 'X', 'A', 'A', 'R14/R3')
Rh('schwebe_arpeggio', 'Schwebendes Arpeggio', 16, 32, '4/4',
   {'Arpeggio': [(0, 6, 52, 'A1'), (6, 6, 46, 'A3'), (12, 8, 50, 'A*'), (20, 6, 44, 'A2'), (26, 6, 46, 'A4')]},
   'Lange, ungleich verteilte Arpeggiotöne (punktierte Viertel), kein Puls.', 'magische Nacht', 'X', 'A', 'D', 'eigene Ableitung')

# ======================= Pizzicato, Scherzo, Humor ============================
Rh('pizz_schleichen', 'Pizzicato-Schleichen', 16, 16, '4/4',
   {'Kurzer Bass': [(0, 1, 74, 'B'), (4, 1, 60, 'B+1'), (6, 1, 66, 'B'), (10, 1, 58, 'Q'), (12, 1, 64, 'B-1'), (14, 1, 70, 'B')],
    'Tupfer': [(3, 1, 52, 'A*'), (11, 1, 48, 'A*+1')]},
   'Staccato-Achtel mit Lücken und chromatischen Nebentönen am Bass.', 'Schleichen, Spuk mit Humor', 'X', 'A', 'A',
   'R8; Q11 (The House: Celesta, Pizzicati)')
Rh('tuba_tapsen', 'Tuba-Tapsen', 16, 16, '4/4',
   {'Kurzer Bass': [(0, 3, 84, 'B'), (3, 1, 50, 'B-1'), (4, 3, 70, 'Q'), (8, 3, 80, 'B'), (11, 1, 50, 'NX'), (12, 3, 70, 'Q')]},
   'Staccato-Viertel mit Vorschlag-Sechzehnteln vor 2 und 4 (Tuba/Fagott-Gestus).', 'Tapsigkeit, Kinderabenteuer', 'X', 'A', 'B',
   'R9; Q8 (Abenteuerthema in der Tuba)')
Rh('scherzo_holz', 'Scherzo-Holz', 16, 16, '4/4',
   {'Gegenstimme': [(0, 1, 78, 'A*'), (1, 1, 60, 'A*-1'), (2, 1, 66, 'A*'), (3, 1, 60, 'A3'), (6, 1, 70, 'A*+1'), (7, 1, 58, 'A*'),
                    (8, 1, 76, 'A3'), (10, 1, 62, 'A*'), (12, 1, 72, 'A*+1'), (13, 1, 60, 'A*'), (14, 2, 66, 'A3')],
    'Kurze Fläche': [(4, 1, 70, 'V-'), (12, 1, 66, 'V-')]},
   'Humorvolle Staccato-Sechzehntel der Holzbläser, Off-beat-Tupfer der Fläche.', 'Trubel, Familienchaos', 'X', 'A', 'D', 'R8–R10; Q8 (burleske Sequenzen)')
Rh('mickey_stich', 'Mickey-Mousing-Stiche', 16, 32, '4/4',
   {'Stich': [(7, 1, 96, 'B+12'), (13, 2, 84, 'A*'), (26, 1, 100, 'V')]},
   'Drei freie Akzente in zwei Takten, absichtlich gegen die Zählzeiten.', 'Slapstick, Überraschung', 'X', 'A', 'A', 'R10 (Q1 Lehman §2.5)')
Rh('countdown', 'Countdown-Tick', 16, 16, '4/4',
   {'Drums': pat('x...o...x...o...', 'DR:holz'), 'Kurzer Bass': [(4, 1, 66, 'B'), (12, 1, 66, 'B')]},
   'Gleichmäßige Viertel im Holzblock, Pizzicato auf 2 und 4.', 'Spannung, Falle wird gestellt', 'X', 'A', 'B', 'R20 (Gremlins 2 [FAN])')

# ======================= Walzer, Triolen, 6/8 – drei verschiedene Zeitarten =====
Rh('walzer_zyklus', 'Walzer (3/4-Zyklus über 4/4)', 16, 12, 'Zyklus 3/4',
   {'Kurzer Bass': [(0, 4, 78, 'B')], 'Kurze Fläche': [(4, 3, 56, 'V-'), (8, 3, 52, 'V-')]},
   'Echter Walzer: Viertel = Walzerschlag; der Dreiertakt läuft über den 4/4-Takt weiter und trifft nach 3 Takten wieder die Eins.',
   'Tanz, Weihnachtsball, Zauber', 'X', 'B', 'B', 'R6 (Q5 §4.8–4.9: Dreiertakt im Weihnachts-/Winter-Topic)',
   voraussetzung='Akkordwechsel ≥ 1 Takt; Akkordwechsel fallen auf 4/4-Taktgrenzen, der Walzer läuft unabhängig')
Rh('wiener_walzer_triolen', 'Schneller Walzer im Triolenraster', 12, 12, 'Triolen',
   {'Kurzer Bass': [(0, 1, 76, 'B'), (3, 1, 70, 'Q'), (6, 1, 74, 'B'), (9, 1, 68, 'Q')],
    'Kurze Fläche': [(1, 1, 52, 'V-'), (2, 1, 48, 'V-'), (4, 1, 50, 'V-'), (5, 1, 46, 'V-'), (7, 1, 52, 'V-'), (8, 1, 48, 'V-'), (10, 1, 50, 'V-'), (11, 1, 46, 'V-')]},
   'Jede Viertel ist ein ganzer „Ein-Schlag-Walzertakt“ (Bass–Akkord–Akkord in Achteltriolen); bleibt taktgebunden.',
   'wirbelnder Zauber, Eislauf', 'X', 'A', 'D', 'R6 (Triolenraster-Variante)')
Rh('wiege_68', 'Wiege im 6/8-Gefühl', 12, 12, '6/8-Gefühl',
   {'Langer Bass': [(0, 6, 62, 'B'), (6, 6, 54, 'Q')], 'Arpeggio': [(0, 2, 56, 'A1'), (2, 1, 44, 'A2'), (3, 2, 50, 'A3'), (5, 1, 42, 'A2'),
                                                             (6, 2, 54, 'A1'), (8, 1, 44, 'A3'), (9, 2, 48, 'A*'), (11, 1, 40, 'A3')]},
   'Zwei 6/8-Gruppen pro 4/4-Takt: lang–kurz-Wiegen mit Schwerpunkt auf 1 und 7 von 12.', 'Wiegenlied, Hirtenmusik', 'XA', 'A', 'B',
   'R7 (Pifa-/Pastoral-Topos, Q5)')
Rh('triolen_arpeggio', 'Triolen-Begleitung (binär)', 12, 12, 'Triolen',
   {'Kurze Fläche': [(0, 1, 60, 'V-'), (1, 1, 44, 'A*'), (2, 1, 46, 'A3'), (3, 1, 58, 'V-'), (4, 1, 44, 'A*'), (5, 1, 46, 'A3'),
                     (6, 1, 58, 'V-'), (7, 1, 44, 'A*'), (8, 1, 46, 'A3'), (9, 1, 56, 'V-'), (10, 1, 44, 'A*'), (11, 1, 46, 'A3')]},
   'Triolen als gleichmäßige Unterteilung jeder Viertel (Balladen-Begleitung), keine 6/8-Gruppierung.', 'Romantik, Sentiment', 'XA', 'A', 'D',
   'eigene Ableitung (Tin-Pan-Alley-Ballade)')

# ======================= Schlitten, Schellen, Festliches ======================
Rh('schellen_achtel', 'Schlittenschellen-Achtel', 16, 16, '4/4', {'Drums': pat('X.o.x.o.X.o.x.o.', 'DR:schelle')},
   'Gleichmäßige Schellenachtel mit Akzent auf 1 und 3.', 'Schlittenfahrt, Vorfreude', 'X', 'A', 'B', 'R4 (Q5 §3.8; Q17 Schlittenschellen)')
Rh('schlitten_galopp', 'Schlittengalopp', 16, 16, '4/4',
   {'Drums': [(0, 1, 96, 'DR:schelle'), (2, 1, 62, 'DR:schelle'), (3, 1, 66, 'DR:schelle'), (4, 1, 88, 'DR:schelle'), (6, 1, 62, 'DR:schelle'), (7, 1, 66, 'DR:schelle'),
              (8, 1, 94, 'DR:schelle'), (10, 1, 62, 'DR:schelle'), (11, 1, 66, 'DR:schelle'), (12, 1, 88, 'DR:schelle'), (14, 1, 62, 'DR:schelle'), (15, 1, 66, 'DR:schelle')],
    'Kurzer Bass': [(0, 2, 84, 'B'), (2, 1, 60, 'Q'), (3, 1, 62, 'B+12'), (4, 2, 76, 'Q'), (8, 2, 82, 'B'), (10, 1, 60, 'Q'), (11, 1, 62, 'B+12'), (12, 2, 74, 'NX')]},
   'Lang–kurz–kurz (Achtel + zwei Sechzehntel) in Schellen und Bass.', 'Galopp, Übermut', 'X', 'A', 'A', 'R5')
Rh('schellen_festlich', 'Festliche Glocken', 16, 16, '4/4',
   {'Drums': [(0, 2, 104, 'DR:glocke'), (8, 2, 96, 'DR:glocke')] + [(i, 1, (82 if i % 4 == 0 else 58), 'DR:schelle') for i in range(16)],
    'Kurze Fläche': [(0, 6, 92, 'V'), (8, 6, 86, 'V')]},
   'Glocken auf den Halben, Schellen in Sechzehnteln, Akkordblöcke.', 'Festlichkeit, Jubel', 'X', 'A', 'A', 'R16')
Rh('festliche_steigerung', 'Festliche Steigerung', 16, 64, '4/4',
   {'Drums': [(0, 2, 70, 'DR:glocke')] + [(16 + 4 * i, 1, 66, 'DR:schelle') for i in range(4)] +
             [(32 + 2 * i, 1, 72, 'DR:schelle') for i in range(8)] + [(48 + i, 1, (96 if i % 4 == 0 else 70), 'DR:schelle') for i in range(16)],
    'Kurzer Bass': [(0, 16, 70, 'B'), (16, 8, 74, 'B'), (24, 8, 76, 'Q'), (32, 4, 80, 'B'), (36, 4, 78, 'Q'), (40, 4, 82, 'B'), (44, 4, 80, 'NX'),
                    (48, 2, 88, 'B'), (50, 2, 80, 'Q'), (52, 2, 86, 'B'), (54, 2, 80, 'Q'), (56, 2, 90, 'B'), (58, 2, 82, 'Q'), (60, 2, 92, 'B'), (62, 2, 84, 'NX')]},
   'Vier Takte Verdichtung: Ganze → Halbe → Viertel → Achtel bzw. Sechzehntel. Tempo bleibt.', 'Aufbau zum Wunder', 'X', 'A', 'A', 'R16')
Rh('heroischer_auftakt', 'Heroischer Auftakt', 12, 12, 'Triolen',
   {'Kurze Fläche': [(0, 6, 98, 'V'), (6, 3, 80, 'V'), (9, 1, 72, 'A*'), (10, 1, 76, 'A*'), (11, 1, 82, 'A*')],
    'Drums': [(0, 1, 100, 'DR:pauke'), (6, 1, 80, 'DR:pauke'), (9, 1, 70, 'DR:snare'), (10, 1, 74, 'DR:snare'), (11, 1, 80, 'DR:snare')]},
   'Halbe, Viertel, Triolen-Auftakt in die nächste Eins.', 'Mut, Rettung, Aufbruch', 'XA', 'A', 'D', 'R17')
Rh('kirchen_puls', 'Choral-Puls', 16, 16, '4/4', {'Kurze Fläche': [(0, 8, 66, 'V'), (8, 8, 60, 'V')], 'Langer Bass': [(0, 16, 62, 'B')]},
   'Halbe Noten im Choralsatz, Bass liegt.', 'Kirche, Carol', 'XA', 'A', 'A', 'K42 (Q8: Carol-Stil)')
Rh('feierliches_ostinato', 'Feierliches Bassostinato', 16, 16, '4/4',
   {'Kurzer Bass': [(0, 2, 82, 'B'), (2, 2, 64, 'Q'), (4, 2, 72, 'B+12'), (6, 2, 62, 'Q'), (8, 2, 80, 'B'), (10, 2, 64, 'Q'), (12, 2, 70, 'B+12'), (14, 2, 64, 'NX')]},
   'Achtel Grundton–Quinte–Oktave als festlicher Motor.', 'Feier, Gemeinschaft', 'XA', 'A', 'D', 'eigene Ableitung')
Rh('pastoral_bass', 'Pastoraler Bass', 16, 32, '4/4',
   {'Kurzer Bass': [(0, 4, 66, 'B'), (4, 4, 54, 'Q'), (8, 4, 58, 'B+12'), (12, 4, 52, 'T+12'), (16, 4, 64, 'B'), (20, 4, 52, 'Q'), (24, 8, 56, 'B+12')]},
   'Grundton–Quinte–Oktave–Dezime in ruhigen Vierteln.', 'Landschaft, Weite', 'XA', 'A', 'D', 'R11')

# ======================= Abenteuer, Sturm =====================================
Rh('lokomotive', 'Lokomotiv-Ostinato', 16, 32, '4/4',
   {'Kurzer Bass': [(2 * i, 2, (88 if i % 4 == 0 else 66), 'B') for i in range(8)] + [(16 + i, 1, (92 if i % 4 == 0 else 68), ('B' if i % 2 == 0 else 'Q')) for i in range(16)],
    'Drums': [(0, 1, 80, 'DR:schelle'), (4, 1, 60, 'DR:schelle'), (8, 1, 76, 'DR:schelle'), (12, 1, 60, 'DR:schelle')] + [(16 + 2 * i, 1, (84 if i % 2 == 0 else 62), 'DR:schelle') for i in range(8)]},
   'Tiefe Achtel, im zweiten Takt Sechzehntel: Dichte statt Tempo.', 'Zug, Nacht, Reise', 'X', 'A', 'A', 'R15 (Polar Express [FAN])')
Rh('trommel_abenteuer', 'Abenteuer-Trommeln', 16, 16, '4/4',
   {'Drums': [(0, 1, 100, 'DR:tief'), (3, 1, 70, 'DR:snare'), (4, 1, 84, 'DR:snare'), (6, 1, 66, 'DR:snare'), (8, 1, 96, 'DR:tief'), (11, 1, 70, 'DR:snare'),
              (12, 1, 86, 'DR:snare'), (14, 1, 70, 'DR:snare'), (15, 1, 74, 'DR:snare')]},
   'Marschnahe Trommeln für Abenteuer (bei X-MAS ausdrücklich zugelassen).', 'Abenteuer, Mut', 'XA', 'A', 'D', 'Anwendervorgabe; eigene Ableitung')
Rh('sturm_wirbel', 'Sturmwirbel', 16, 32, '4/4',
   {'Drums': [(i, 1, (90 if i % 8 == 0 else 58 + (i % 8) * 3), 'DR:pauke') for i in range(32)] + [(0, 8, 96, 'DR:becken')],
    'Kurzer Bass': [(i, 1, (96 if i % 4 == 0 else 70), 'B') for i in range(0, 32, 2)]},
   'Paukenwirbel als Sechzehntel-Crescendo je halbem Takt, Becken auf der Eins.', 'Wintersturm, Gefahr', 'X', 'A', 'D', 'eigene Ableitung')
Rh('herzschlag_metall', 'Metallischer Herzschlag', 16, 16, '4/4', {'Drums': pat('o.g.....o.g.....', 'DR:triangel')},
   'Leiser Doppelschlag der Triangel auf 1 und 3.', 'Leben, Erwartung', 'X', 'A', 'D', 'Q5 (metallische Perkussion statt Trommeln)')
