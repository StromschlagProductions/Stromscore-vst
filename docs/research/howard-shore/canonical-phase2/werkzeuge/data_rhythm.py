"""Rhythmische Modelle (Forschungsformat, Phase 2).
Raster: 16 = Sechzehntel im 4/4-Takt; 12 = Achteltriolen im 4/4-Takt (12/8-Gefühl ohne Taktartwechsel).
Ereignis = (Einsatz, Dauer, Velocity, Tonfunktion). Einsatz/Dauer in Rasterschritten.
Unabhängige Zyklen: Periode ist kein Vielfaches eines 4/4-Takts und läuft phasenverschoben weiter.
"""

R = []
VEL = {'X': 104, 'x': 80, 'g': 50, 'o': 64}


def pat(s, func, dur=1, vel=VEL):
    """Muster-String → Ereignisliste. Zeichen: X Akzent, x normal, g Geisterschlag, o mittel, . Pause."""
    out = []
    for i, ch in enumerate(s.replace(' ', '')):
        if ch in vel:
            out.append((i, dur, vel[ch], func))
    return out


def Rh(key, name, raster, periode, lanes, funktion, ausdruck, stufe, sich, quelle, takt='4/4',
       variation='', voraussetzung='beliebiger Akkordwechsel', lane_perioden=None):
    R.append(dict(key=key, name=name, raster=raster, periode=periode, lanes=lanes, funktion=funktion,
                  ausdruck=ausdruck, stufe=stufe, sicherheit=sich, quelle=quelle, takt=takt,
                  variation=variation, voraussetzung=voraussetzung, lane_perioden=lane_perioden or {}))

# ===================== Ruhige Flächen und Bässe (4/4) =====================
Rh('atem', 'Atemfläche', 16, 32, {'Lange Fläche': [(0, 32, 60, 'V')]},
   'Gehaltene Fläche über 2 Takte; Lautstärkeverlauf (Swell) per CC oder Velocity-Kurve der DAW.',
   'Ruhe, Atem', 'A', 'B', 'Q2 (Atem-/Swell-Flächen, FOTR CR D3/T6)',
   variation='Dauer 64 (4 Takte) bei Y<0,05; Einsatz auf Schritt 8 als „spät atmende“ Variante (siehe atem_spaet).',
   voraussetzung='Akkordwechsel nicht öfter als alle 2 Takte')
Rh('atem_spaet', 'Spät einsetzende Fläche', 16, 32, {'Lange Fläche': [(8, 24, 54, 'V')], 'Langer Bass': [(0, 32, 58, 'B')]},
   'Fläche setzt erst auf Zählzeit 3 ein, Bass trägt allein den Anfang.', 'Zögern, Nachklang', 'A', 'D', 'freie Ableitung',
   voraussetzung='Akkordwechsel alle 2 Takte')
Rh('bass_lang', 'Liegender Bass', 16, 32, {'Langer Bass': [(0, 32, 62, 'B')]},
   'Ganze Doppeltakt-Note im Bass; bei Pedalmodellen identisch mit dem Pedal.', 'Grund, Bordun', 'A', 'B', 'Q2/Q4 (Bordune, Pedale)')
Rh('bass_auftakt', 'Bass mit Auftakt', 16, 16, {'Langer Bass': [(0, 14, 66, 'B'), (14, 2, 48, 'NX')]},
   'Halteton mit leiser Achtel-Hinführung zum nächsten Basston.', 'sanfte Bewegung', 'A', 'D', 'freie Ableitung',
   variation='Hinführung nur vor Akkordwechsel aktiv; sonst Halteton über 16.')
Rh('bass_wandernd', 'Wandernder Bass', 16, 16,
   {'Kurzer Bass': [(0, 8, 64, 'B'), (8, 6, 56, 'Q'), (14, 2, 46, 'NX')]},
   'Halbe auf Grundton, Halbe auf Quinte, Achtel-Hinführung: dezent unabhängige Bassbewegung.', 'Gehen, Erzählen', 'A', 'D',
   'freie Ableitung', variation='Q durch B+12 ersetzen (Oktave) für hellere Farbe.')
Rh('musette', 'Musette-Bordun', 16, 32,
   {'Langer Bass': [(0, 32, 60, 'P')], 'Tupfer': [(6, 2, 46, 'A*'), (22, 2, 42, 'A3')]},
   'Bordun mit zwei leisen Farbtupfern pro Doppeltakt.', 'ländliche Ruhe', 'A', 'A', 'Q2 (Musette, Bordun, Auenland-Instrumente)',
   voraussetzung='Pedalmodell empfohlen')

# ===================== Pastorale und lyrische Begleitungen =====================
Rh('herzschlag', 'Herzschlag', 16, 16, {'Drums': pat('X.g.....x.g.....', 'DR:fell')},
   'Doppelschlag auf 1 und 3 (Rahmentrommel-Funktion), zweiter Schlag leiser.', 'Wärme, Leben', 'A', 'A', 'Q2 (Bodhrán-Funktion), eigene Analyse')
Rh('dorfschritt', 'Dorfschritt', 16, 16,
   {'Kurzer Bass': [(0, 3, 82, 'B'), (8, 3, 72, 'Q')], 'Kurze Fläche': [(4, 2, 58, 'V'), (12, 2, 54, 'V')]},
   'Bass auf 1 und 3, Akkord auf 2 und 4 – Two-Step-Typ ohne Synkopen.', 'Alltag, Tanz', 'A', 'A', 'Q2 (keine Synkopen), eigene Analyse',
   variation='Achtel-Auftakt im Bass auf Schritt 14 (NX).')
Rh('pastorale_128', 'Pastorale im 12/8-Gefühl', 12, 12,
   {'Kurzer Bass': [(0, 5, 70, 'B'), (6, 5, 60, 'Q')], 'Kurze Fläche': [(3, 2, 50, 'V-'), (9, 2, 46, 'V-')]},
   'Wiegende Viertel-Achtel-Bewegung im Triolenraster des 4/4-Takts.', 'Wiegen, Landschaft', 'A', 'A', 'Q3 (Rohan 6er-Lilt), eigene Ableitung')
Rh('lyrisch_begl', 'Lyrische Begleitung', 16, 16,
   {'Kurze Fläche': [(0, 6, 56, 'V-'), (6, 2, 48, 'A*'), (8, 6, 52, 'V-'), (14, 2, 44, 'A*')]},
   'Akkord und hineingesetzter Oberton im Wechsel; keine Synkope, nur Nachschlag der Oberstimme.', 'Lyrik, Innigkeit', 'A', 'D', 'freie Ableitung')
Rh('hymnenpuls', 'Hymnenpuls', 16, 16,
   {'Kurze Fläche': [(0, 4, 62, 'V'), (4, 4, 50, 'V'), (8, 4, 56, 'V'), (12, 4, 50, 'V')]},
   'Choralartige Viertel ohne Pause (legato).', 'Feierlichkeit', 'A', 'A', 'Q2 (Hymn-Setting)')
Rh('schreitbass', 'Schreitbass', 16, 16,
   {'Kurzer Bass': [(0, 4, 76, 'B'), (4, 4, 60, 'B'), (8, 4, 70, 'Q'), (12, 4, 58, 'NX')]},
   'Vierteln im Bass mit Hinführung auf 4.', 'Schreiten, Zuversicht', 'A', 'D', 'freie Ableitung')
Rh('glocken', 'Glockenschläge', 16, 64,
   {'Stich': [(0, 16, 92, 'B+12')], 'Tupfer': [(40, 8, 56, 'A*')]},
   'Ein Stich alle 4 Takte, ein Nachklang-Tupfer in Takt 3.', 'Zeremonie, Zeit', 'A', 'A', 'Q2 (Einzelereignisse Glocke/Tamtam)')

# ===================== Arpeggien =====================
Rh('welle_8', 'Langsame Wellenarpeggien', 16, 16,
   {'Arpeggio': [(0, 2, 60, 'A1'), (2, 2, 52, 'A2'), (4, 2, 56, 'A3'), (6, 2, 52, 'A4'), (8, 2, 58, 'A*'),
                 (10, 2, 52, 'A4'), (12, 2, 54, 'A3'), (14, 2, 50, 'A2')]},
   'Achtel auf- und abwärts durch die Oberstimmen; Kontur als Welle.', 'Fluss, Magie', 'A', 'A', 'Q2 (Bruchtal-Arpeggien)',
   variation='Halbe Dichte (nur gerade Achtel 0,4,8,12) bei sehr geringer Intensität.')
Rh('welle_tri', 'Triolische Welle', 12, 12,
   {'Arpeggio': [(0, 1, 58, 'A1'), (1, 1, 50, 'A2'), (2, 1, 52, 'A3'), (3, 1, 56, 'A*'), (4, 1, 50, 'A3'), (5, 1, 48, 'A2'),
                 (6, 1, 56, 'A1'), (7, 1, 48, 'A3'), (8, 1, 50, 'A*'), (9, 1, 54, 'A4'), (10, 1, 48, 'A3'), (11, 1, 46, 'A2')]},
   'Achteltriolen; zweite Takthälfte mit veränderter Kontur gegen Gleichförmigkeit.', 'Glanz, Wasser, Elben', 'A', 'D', 'freie Ableitung')
Rh('harfe_sparsam', 'Harfen-Tupfer', 16, 32,
   {'Tupfer': [(6, 4, 52, 'A*'), (10, 2, 44, 'A3'), (26, 6, 48, 'A4')]},
   'Wenige gebrochene Einzeltöne pro Doppeltakt.', 'Funkeln, Geheimnis', 'A', 'A', 'Q2 (Harfe, Celesta als Glanzfarbe)')
Rh('anschwellen', 'Sanftes Anschwellen', 16, 64,
   {'Arpeggio': [(0, 4, 48, 'A1'), (8, 4, 50, 'A3'),
                 (16, 4, 52, 'A1'), (20, 4, 52, 'A2'), (24, 4, 54, 'A3'), (28, 4, 54, 'A*'),
                 (32, 2, 56, 'A1'), (34, 2, 56, 'A2'), (36, 2, 58, 'A3'), (38, 2, 58, 'A*'), (40, 2, 60, 'A3'), (42, 2, 58, 'A2'), (44, 2, 60, 'A1'), (46, 2, 60, 'A2'),
                 (48, 1, 62, 'A1'), (49, 1, 60, 'A2'), (50, 1, 62, 'A3'), (51, 1, 64, 'A*'), (52, 1, 62, 'A3'), (53, 1, 64, 'A2'), (54, 1, 66, 'A1'), (55, 1, 64, 'A2'),
                 (56, 1, 66, 'A3'), (57, 1, 68, 'A*'), (58, 1, 66, 'A3'), (59, 1, 68, 'A2'), (60, 1, 70, 'A1'), (61, 1, 70, 'A2'), (62, 1, 72, 'A3'), (63, 1, 74, 'A*')]},
   'Vier Takte Verdichtung: Halbe → Viertel → Achtel → Sechzehntel, ohne Tempoänderung.', 'sanfte rhythmische Entwicklung', 'A', 'D',
   'freie Ableitung (Q2: Schichtdramaturgie statt Synkopen)')

# ===================== Archaische Pulse und Prozessionen =====================
Rh('stoerung', 'Ferne Störung', 16, 32, {'Drums': [(0, 2, 58, 'DR:tief')], 'Stich': [(27, 4, 40, 'B-12')]},
   'Ein tiefer Schlag pro Doppeltakt, ein verschobener leiser Stich.', 'ferne Bedrohung', 'A', 'B', 'Q2 (tiefe, ferne Störung als Einzelereignis)')
Rh('prozession', 'Prozession', 16, 16,
   {'Drums': [(0, 2, 84, 'DR:tief'), (8, 2, 62, 'DR:tief')], 'Kurzer Bass': [(0, 8, 72, 'B'), (8, 8, 60, 'Q')]},
   'Halbe-Puls, schwer und gleichmäßig.', 'Würde, Trauerzug', 'A', 'A', 'Q4 (Trauermarsch, ROTK D2/T4)')
Rh('archaisch332', 'Archaischer Puls 3+3+2', 16, 16,
   {'Drums': pat('X..x..x.X..x..x.', 'DR:fell'), 'Kurzer Bass': [(0, 3, 80, 'B'), (3, 3, 62, 'B'), (6, 2, 66, 'Q'),
                                                                 (8, 3, 76, 'B'), (11, 3, 60, 'B'), (14, 2, 64, 'Q')]},
   '3+3+2-Gruppierung im 4/4-Takt: archaisch, ohne Taktartwechsel.', 'Archaik, Stein', 'A', 'D', 'freie Ableitung',
   variation='Akzente nur auf Schritt 0 und 8 (ruhigere Stufe).')
Rh('trauermarsch', 'Trauermarsch', 16, 16,
   {'Drums': pat('X.....x.X...x.x.', 'DR:fell'), 'Kurze Fläche': [(0, 6, 64, 'V'), (8, 4, 58, 'V')]},
   'Punktierte Marschfigur, langsam.', 'Trauer, Opfer', 'A', 'A', 'Q4 (Faramirs Ritt als Trauermarsch)')
Rh('luecke', 'Lauernde Lücke', 16, 16, {'Kurzer Bass': pat('..x.x.x...x.x.x.', 'B', dur=1)},
   'Puls ohne Downbeat: Erwartung ohne Halt.', 'Lauern', 'A', 'A', 'Q9 [FAN] (Prinzip des ausgelassenen Schlags), eigene Ableitung',
   variation='Dichte steigt: Takt 1 nur Schritt 2 und 10, Takt 2 vollständig.')

# ===================== Bewegung, Marsch, Heroik =====================
Rh('ostinato8', 'Achtel-Ostinato', 16, 16,
   {'Kurzer Bass': [(0, 2, 84, 'B'), (2, 2, 62, 'B'), (4, 2, 70, 'Q'), (6, 2, 62, 'B+12'), (8, 2, 78, 'B'), (10, 2, 62, 'Q'),
                    (12, 2, 66, 'B'), (14, 2, 58, 'NX')]},
   'Durchgehende Achtel mit Quinte und Oktave; Reisepuls.', 'Reise, Entschlossenheit', 'A', 'D', 'freie Ableitung')
Rh('machina', 'Machina', 16, 16,
   {'Arpeggio': [(i, 1, (100 if i in (0, 3, 6, 8, 11, 14) else 66), ('A1', 'A2', 'A3', 'A2')[i % 4]) for i in range(16)]},
   'Durchgehende Sechzehntel, Akzente 3+3+2 / 3+3+2.', 'Maschinenhaftigkeit, Drängen', 'A', 'A', 'Q4 (Leuchtfeuer: maschinenartige Bewegung)')
Rh('reiter', 'Reiterpuls', 12, 12,
   {'Kurzer Bass': [(0, 2, 92, 'B'), (2, 1, 64, 'B'), (3, 2, 82, 'Q'), (5, 1, 62, 'Q'), (6, 2, 90, 'B'), (8, 1, 64, 'B'), (9, 2, 80, 'B+12'), (11, 1, 60, 'NX')],
    'Drums': [(0, 1, 92, 'DR:tief'), (3, 1, 70, 'DR:fell'), (6, 1, 88, 'DR:tief'), (9, 1, 70, 'DR:fell')]},
   'Galopp im Triolenraster (lang-kurz).', 'Ritt, Angriff', 'A', 'B', 'Q3 (Rohan 6er-Takt)')
Rh('heldengeste', 'Heldengeste', 16, 16,
   {'Kurze Fläche': [(0, 3, 100, 'V'), (3, 1, 76, 'V'), (4, 4, 92, 'V'), (8, 8, 86, 'V')],
    'Drums': [(0, 1, 100, 'DR:tief'), (4, 1, 84, 'DR:tief'), (8, 1, 92, 'DR:metall')]},
   'Punktierte Fanfarenfigur, dann Halteklang.', 'Heroik', 'A', 'D', 'freie Ableitung (Q2: heroische Blechgesten)')
Rh('marsch', 'Marsch', 16, 16,
   {'Drums': pat('X...x.x.X...x.x.', 'DR:fell'), 'Kurzer Bass': [(0, 4, 88, 'B'), (8, 4, 80, 'Q')],
    'Kurze Fläche': [(4, 2, 64, 'V-'), (12, 2, 62, 'V-')]},
   'Gerader Marsch mit Nachschlag auf 2 und 4.', 'Mobilisierung', 'A', 'A', 'Q2 (keine Synkopen), eigene Analyse')
Rh('kriegsverdichtung', 'Kriegsverdichtung', 16, 64,
   {'Drums': [(0, 1, 100, 'DR:tief'),
              (16, 1, 100, 'DR:tief'), (24, 1, 88, 'DR:tief'),
              (32, 1, 104, 'DR:tief'), (36, 1, 78, 'DR:fell'), (40, 1, 96, 'DR:tief'), (44, 1, 78, 'DR:fell')] +
             [(48 + i, 1, (110 if i % 4 == 0 else 74), 'DR:fell') for i in range(16)],
    'Kurzer Bass': [(0, 8, 90, 'B'), (16, 4, 92, 'B'), (24, 4, 86, 'B'), (32, 2, 96, 'B'), (36, 2, 84, 'B'), (40, 2, 94, 'B'), (44, 2, 84, 'B')] +
                   [(48 + 2 * i, 2, (104 if i % 2 == 0 else 82), 'B') for i in range(8)]},
   'Vier Takte Verdichtung: Ganze → Halbe → Viertel → Sechzehntel (Drums) / Achtel (Bass).', 'Krieg, Steigerung', 'A', 'A',
   'Q2 (Schichtverdichtung)')

# ===================== Unabhängige Zyklen (4/4-Raster, eigene Periode) =====================
Rh('schmiede32', 'Schmiede 3+2 (5er-Zyklus)', 16, 20,
   {'Drums': [(0, 1, 108, 'DR:metall'), (4, 1, 72, 'DR:fell'), (8, 1, 72, 'DR:fell'), (12, 1, 104, 'DR:metall'), (16, 1, 72, 'DR:fell')],
    'Kurzer Bass': [(0, 4, 92, 'B'), (12, 4, 88, 'B')]},
   'Fünf Viertel als unabhängiger Zyklus, Akzente auf Viertel 1 und 4 (3+2). Läuft gegen den 4/4-Takt und trifft nach 5 Takten wieder die 1.',
   'mechanische Bedrohung, Isengart-Prinzip', 'B', 'B', 'Q2 (Five Beat Pattern, Akzente 1 und 4; FOTR CR D2/T2)', takt='Zyklus 5/4 über 4/4',
   voraussetzung='statische oder pedalgebundene Harmonik (Akkordwechsel nicht an den Zyklus koppeln)')
Rh('schmiede23', 'Schmiede 2+3 (5er-Zyklus)', 16, 20,
   {'Drums': [(0, 1, 108, 'DR:metall'), (4, 1, 70, 'DR:fell'), (8, 1, 100, 'DR:metall'), (12, 1, 70, 'DR:fell'), (16, 1, 70, 'DR:fell')],
    'Kurzer Bass': [(0, 3, 90, 'B'), (8, 3, 86, 'B'), (16, 2, 70, 'NX')]},
   'Gegenform 2+3; zusammen mit schmiede32 im Wechsel ergibt sich ein rotierender Akzent.', 'Maschine', 'B', 'D', 'freie Ableitung',
   takt='Zyklus 5/4 über 4/4', voraussetzung='statische Harmonik')
Rh('hinkend7', 'Hinkender Zug (7er-Zyklus)', 16, 14,
   {'Kurzer Bass': [(0, 2, 92, 'B'), (4, 2, 76, 'B'), (8, 3, 84, 'Q')], 'Drums': [(0, 1, 96, 'DR:tief'), (4, 1, 80, 'DR:fell'), (8, 1, 88, 'DR:fell')]},
   '7/8 als Achtel-Zyklus (2+2+3) über 4/4; Wiederkehr nach 7 Takten.', 'Unruhe, Fremdheit in Bewegung', 'B', 'D', 'freie Ableitung',
   takt='Zyklus 7/8 über 4/4', voraussetzung='statische Harmonik oder Akkordwechsel ≥ 2 Takte')
Rh('hemiole3', 'Hemiolen-Trommel (3er-Zyklus)', 16, 24,
   {'Drums': [(0, 1, 76, 'DR:tief'), (8, 1, 60, 'DR:tief'), (16, 1, 66, 'DR:tief')]},
   'Halbe Noten in 2×3/4 (24 Sechzehntel) gegen 4/4: Hemiole; Wiederkehr nach 3 Takten.', 'Fremdheit, Ritual', 'B', 'B',
   'Q1 (Hemiole der großen Trommel, Abschied von Lórien)', takt='Zyklus 6/4 über 4/4')
Rh('poly35', 'Polymeter 3:5', 16, 60,
   {'Drums': [(0, 1, 92, 'DR:fell'), (4, 1, 58, 'DR:fell'), (8, 1, 58, 'DR:fell')],
    'Gegenstimme': [(0, 8, 70, 'A*'), (12, 6, 60, 'A3')]},
   'Spur A wiederholt eine 3/4-Periode (12 Sechzehntel), Spur B eine 5/4-Periode (20); gemeinsamer Zyklus 60 Sechzehntel = 3,75 Takte 4/4.',
   'Kollision zweier Welten', 'C', 'B', 'Q2 (Balins Grab: 3/4 gegen 5/4, FOTR CR D2/T14)', takt='Zyklus 3:5 über 4/4',
   lane_perioden={'Drums': 12, 'Gegenstimme': 20}, voraussetzung='statische Harmonik')
Rh('fuenfer_arp', 'Fünfer-Arpeggio', 16, 10,
   {'Arpeggio': [(0, 2, 80, 'A1'), (2, 2, 62, 'A3'), (4, 2, 66, 'A2'), (6, 2, 62, 'A*'), (8, 2, 64, 'A3')]},
   '5/8-Achtelzyklus als Arpeggio-Ostinato über 4/4; Wiederkehr nach 5 Takten.', 'Unruhe ohne Gewalt', 'B', 'D', 'freie Ableitung',
   takt='Zyklus 5/8 über 4/4')

# ===================== Sehr zurückhaltende Figuren (Ergänzung) =====================
Rh('tropfen', 'Tropfen', 16, 48, {'Tupfer': [(0, 4, 44, 'A*'), (22, 4, 40, 'A2'), (38, 6, 42, 'A3')]},
   'Drei Einzeltöne in drei Takten, unregelmäßig wirkend, aber quantisiert.', 'Stille, Tau, Einsamkeit', 'A', 'D', 'freie Ableitung')
Rh('pendelbass', 'Sanfter Pendelbass', 16, 32, {'Langer Bass': [(0, 16, 60, 'B'), (16, 16, 52, 'Q')]},
   'Grundton und Quinte im Ganztaktwechsel.', 'ruhige Bewegung, Landschaft', 'A', 'D', 'freie Ableitung',
   voraussetzung='Akkordwechsel alle 2 Takte')
Rh('wiege', 'Wiegenfigur', 12, 12,
   {'Arpeggio': [(0, 2, 50, 'A1'), (2, 1, 42, 'A2'), (3, 2, 48, 'A3'), (5, 1, 40, 'A2'), (6, 2, 50, 'A1'), (8, 1, 42, 'A2'), (9, 3, 46, 'A*')]},
   'Lang-kurz-Wiegen im Triolenraster, sehr leise.', 'Geborgenheit, Schlaf', 'A', 'D', 'freie Ableitung')
