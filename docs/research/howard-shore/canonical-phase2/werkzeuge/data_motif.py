"""Motivischer Materialkatalog (Forschungsformat, Phase 2).
Note = (Tonhöhe relativ zum Tonzentrum in HT, Einsatz, Dauer) im Raster (16 = Sechzehntel / 4/4; 12 = Achteltriolen / 4/4).
Stütze = (Einsatz, Dauer, Akkord-Token ohne @). Schwerpunkte: Raster 16 → Einsatz % 8 == 0; Raster 12 → % 6 == 0.
Endungen ersetzen alle Noten ab Schritt 'ab' (Stütze ebenso).
"""
MO = []


def Mo(key, name, raster, takte, noten, skala, stuetze, ausdruck, rolle, xy, operatoren, quelle, sich='D', stufe='A',
       endungen=None, reharm=None, paar=None, zyklus=None, chrom_ok=False, hinweis=''):
    MO.append(dict(key=key, name=name, raster=raster, takte=takte, noten=noten, skala=skala, stuetze=stuetze,
                   ausdruck=ausdruck, rolle=rolle, xy=xy, operatoren=operatoren, quelle=quelle, sicherheit=sich,
                   stufe=stufe, endungen=endungen or {}, reharm=reharm, paar=paar, zyklus=zyklus, chrom_ok=chrom_ok,
                   hinweis=hinweis))

# ---------- Pastorale, nostalgische Melodik ----------
Mo('feldweg', 'Feldweg (Frage)', 16, 2,
   [(7, 0, 4), (9, 4, 2), (7, 6, 2), (4, 8, 6), (2, 14, 2), (4, 16, 4), (7, 20, 4), (2, 24, 8)],
   'ionisch', [(0, 24, '0:M'), (24, 8, '7:M')], 'Heimat, Frage', 'Hauptmelodie', (0.88, 0.15),
   ['O01', 'O05', 'O08'], 'Q1 (diatonisch-pentatonische Hobbit-Melodik), freie Ableitung', paar='feldweg_antwort',
   reharm=[(0, 8, '0:M'), (8, 8, '9:m'), (16, 8, '4:m'), (24, 8, '7:sus4')])
Mo('feldweg_antwort', 'Feldweg (Antwort)', 16, 2,
   [(9, 0, 2), (7, 2, 2), (4, 4, 4), (5, 8, 2), (4, 10, 2), (2, 12, 4), (0, 16, 16)],
   'ionisch', [(0, 8, '9:m'), (8, 8, '5:M'), (16, 16, '0:M')], 'Heimkehr, Antwort', 'Hauptmelodie', (0.88, 0.15),
   ['O05', 'O06'], 'freie Ableitung', paar='feldweg',
   endungen={'offen': dict(ab=16, noten=[(2, 16, 16)], stuetze=[(16, 16, '7:sus4')]),
             'moll_plagal': dict(ab=16, noten=[(0, 16, 16)], stuetze=[(16, 16, '5:m/0')])})
Mo('huegelchen', 'Hügelchen', 12, 2,
   [(0, 0, 2), (2, 2, 1), (4, 3, 2), (7, 5, 1), (4, 6, 3), (2, 9, 3), (0, 12, 6), (2, 18, 3), (0, 21, 3)],
   'pentatonik-dur', [(0, 18, '0:M'), (18, 6, '7:M')], 'Tanz, Unbeschwertheit', 'Hauptmelodie', (0.92, 0.32),
   ['O06', 'O09'], 'Q2 (Tanzfiguren Auenland), freie Ableitung')
Mo('kaminlied', 'Kaminlied', 16, 2,
   [(4, 0, 8), (5, 8, 4), (4, 12, 4), (2, 16, 8), (0, 24, 8)],
   'ionisch', [(0, 8, '0:M'), (8, 8, '5:M/0'), (16, 8, '7:sus4'), (24, 8, '0:M')], 'Geborgenheit, Ruhe', 'Hauptmelodie', (0.94, 0.05),
   ['O06', 'O04'], 'freie Ableitung', hinweis='Sehr einfache Linie; trägt durch Dauer und Harmonik, nicht durch Kontur.')
Mo('erinnerungsbogen', 'Erinnerungsbogen', 16, 2,
   [(-5, 0, 4), (4, 4, 8), (2, 12, 2), (0, 14, 2), (2, 16, 6), (-1, 22, 2), (0, 24, 8)],
   'harmonisch-dur', [(0, 16, '0:M'), (16, 8, '7:M'), (24, 8, '0:M')], 'Nostalgie', 'Hauptmelodie', (0.76, 0.10),
   ['O03', 'O05', 'O10'], 'freie Ableitung',
   endungen={'getruebt': dict(ab=16, noten=[(8, 16, 6), (7, 22, 2), (4, 24, 8)], stuetze=[(16, 8, '5:m'), (24, 8, '0:M')])})

# ---------- Lyrische, melancholische Melodik ----------
Mo('klagebogen', 'Klagebogen', 16, 2,
   [(7, 0, 4), (5, 4, 2), (3, 6, 2), (2, 8, 4), (3, 12, 4), (0, 16, 16)],
   'äolisch', [(0, 8, '0:m'), (8, 8, '7:sus4'), (16, 16, '0:m')], 'Trauer', 'Hauptmelodie', (0.30, 0.22),
   ['O01', 'O06', 'O10'], 'freie Ableitung (Phase-1-Zelle M13 überarbeitet)')
Mo('seufzerkette', 'Seufzerkette', 16, 2,
   [(8, 0, 6), (7, 6, 2), (5, 8, 6), (3, 14, 2), (2, 16, 6), (0, 22, 2), (-2, 24, 8)],
   'äolisch', [(0, 8, '8:M'), (8, 8, '5:m'), (16, 16, '10:M')], 'Melancholie', 'Gegenstimme', (0.35, 0.25),
   ['O07', 'O11'], 'freie Ableitung')
Mo('verlorene_frage', 'Verlorene Frage', 16, 2,
   [(0, 0, 4), (3, 4, 4), (5, 8, 2), (7, 10, 2), (9, 12, 4), (7, 16, 12), (5, 28, 4)],
   'dorisch', [(0, 8, '0:m'), (8, 8, '5:M'), (16, 16, '0:m')], 'Sehnsucht, offene Frage', 'Hauptmelodie', (0.48, 0.22),
   ['O02', 'O03'], 'Q1 (dorische Färbung), freie Ableitung',
   endungen={'antwort_abwaerts': dict(ab=16, noten=[(7, 16, 4), (3, 20, 4), (2, 24, 4), (0, 28, 4)], stuetze=[(16, 8, '0:m'), (24, 8, '7:sus4')]),
             'antwort_hell': dict(ab=16, noten=[(9, 16, 8), (12, 24, 8)], stuetze=[(16, 8, '5:M'), (24, 8, '5:M')])})
Mo('schmerzliche_sexte', 'Schmerzliche Sexte', 16, 2,
   [(3, 0, 6), (2, 6, 2), (0, 8, 4), (8, 12, 4), (7, 16, 16)],
   'äolisch', [(0, 16, '0:m'), (16, 16, '3:M/7')], 'Schmerz, Erinnerung', 'Hauptmelodie', (0.25, 0.15),
   ['O02', 'O06'], 'freie Ableitung')
Mo('abschiedswendung', 'Abschiedswendung', 16, 2,
   [(4, 0, 4), (7, 4, 4), (9, 8, 4), (8, 12, 4), (7, 16, 16)],
   'dur-moll', [(0, 8, '0:M'), (8, 4, '5:M'), (12, 4, '5:m'), (16, 16, '0:M')], 'Abschied, bittersüß', 'Hauptmelodie', (0.72, 0.14),
   ['O04', 'O06'], 'Q6 (Moll-Plagal), freie Ableitung')

# ---------- Archaische, modale Gesten ----------
Mo('waechterruf', 'Wächterruf', 16, 2,
   [(0, 0, 6), (7, 6, 2), (5, 8, 8), (0, 16, 4), (-5, 20, 4), (0, 24, 8)],
   'mixolydisch', [(0, 8, '0:5'), (8, 8, '10:M'), (16, 16, '0:5')], 'Ruf, Wacht, Archaik', 'Hauptmelodie', (0.40, 0.40),
   ['O02', 'O08', 'O09'], 'Q2 (Hornrufe, Quarten/Quinten), freie Ableitung', paar='gegenruf')
Mo('gegenruf', 'Gegenruf', 16, 1,
   [(5, 0, 2), (7, 2, 2), (0, 4, 12)],
   'mixolydisch', [(0, 4, '10:M'), (4, 12, '0:5')], 'Antwort aus der Ferne', 'Gegenstimme', (0.40, 0.40),
   ['O01', 'O07'], 'freie Ableitung', paar='waechterruf')
Mo('steinerne_inschrift', 'Steinerne Inschrift', 16, 2,
   [(0, 0, 4), (5, 4, 4), (3, 8, 2), (5, 10, 2), (7, 12, 4), (10, 16, 6), (9, 22, 2), (7, 24, 8)],
   'dorisch', [(0, 16, '0:m'), (16, 8, '10:M'), (24, 8, '0:m')], 'Würde, alte Völker', 'Hauptmelodie', (0.45, 0.35),
   ['O02', 'O03', 'O07'], 'Q1 (modale Menschen-Melodik), freie Ableitung',
   endungen={'aufgehellt': dict(ab=24, noten=[(9, 24, 8)], stuetze=[(24, 8, '5:M')])})
Mo('quintenpfad', 'Quintenpfad', 16, 2,
   [(0, 0, 8), (-2, 8, 4), (-4, 12, 4), (-5, 16, 8), (-2, 24, 4), (0, 28, 4)],
   'äolisch', [(0, 8, '0:5'), (8, 4, '10:5'), (12, 4, '8:5'), (16, 8, '0:5'), (24, 8, '10:5')], 'Zwergenwürde, Tiefe', 'Hauptmelodie', (0.32, 0.46),
   ['O06', 'O07'], 'Q2 (offene Quinten Moria), freie Ableitung', hinweis='Für Parallelführung in Quinten (Gegenstimme = Motiv −5 bzw. +7) geeignet.')
Mo('mixolydischer_gruss', 'Mixolydischer Gruß', 16, 2,
   [(7, 0, 2), (10, 2, 2), (12, 4, 8), (10, 12, 4), (9, 16, 4), (7, 20, 4), (5, 24, 4), (7, 28, 4)],
   'mixolydisch', [(0, 16, '0:M'), (16, 8, '5:M'), (24, 8, '10:M')], 'Aufbruch, Volkston', 'Hauptmelodie', (0.80, 0.45),
   ['O05', 'O09'], 'Q6 (♭VII = folk), freie Ableitung')

# ---------- Geheimnisvolle Fragmente ----------
Mo('hijaz_seufzer', 'Hijaz-Seufzer', 16, 2,
   [(7, 0, 6), (8, 6, 2), (5, 8, 4), (4, 12, 8), (1, 20, 4), (0, 24, 8)],
   'hijaz', [(0, 8, '0:M'), (8, 8, '1:M'), (16, 16, '0:M')], 'Fremdheit, Klage', 'Hauptmelodie', (0.36, 0.10),
   ['O01', 'O06'], 'Q2 (Hijaz, FOTR CR D3/T2), freie Ableitung')
Mo('kleinterz_spiegel', 'Kleinterz-Spiegel', 16, 2,
   [(7, 0, 8), (3, 8, 4), (4, 12, 4), (9, 16, 8), (6, 24, 8)],
   'oktatonisch-HG', [(0, 12, '0:m'), (12, 12, '9:m'), (24, 8, '6:m')], 'Mystik, Zauber', 'Hauptmelodie', (0.32, 0.12),
   ['O01', 'O11'], 'Q1 (Kleinterz-Achsen), freie Ableitung')
Mo('glimmen', 'Glimmen', 16, 1, [(14, 0, 2), (12, 4, 2), (19, 8, 8)],
   'pentatonik-dur', [(0, 16, '0:add9')], 'Funkeln, Hoffnungsschimmer', 'Tupfer', (0.70, 0.06),
   ['O01', 'O09'], 'freie Ableitung')
Mo('ungeloeste_frage', 'Ungelöste Frage', 16, 2,
   [(5, 0, 8), (7, 8, 4), (2, 12, 4), (0, 16, 4), (2, 20, 12)],
   'äolisch', [(0, 8, '5:sus2'), (8, 8, '0:5'), (16, 16, '0:sus2')], 'Geheimnis, Erwartung', 'Hauptmelodie', (0.50, 0.06),
   ['O03', 'O06'], 'freie Ableitung')

# ---------- Chromatische Bedrohung ----------
Mo('halbtonkreis', 'Halbtonkreis', 16, 2,
   [(7, 0, 8), (8, 8, 4), (7, 12, 4), (6, 16, 4), (7, 20, 12)],
   'chromatisch', [(0, 8, '0:m'), (8, 8, '8:m'), (16, 8, '11:m'), (24, 8, '0:m')], 'Verführung, Beklemmung', 'Gegenstimme', (0.16, 0.24),
   ['O06', 'O12'], 'Q5 (Halbtonbewegung des Ring-Materials, nur Prinzip), freie Ableitung', chrom_ok=True)
Mo('sekundpfahl', 'Sekundpfahl', 16, 2, [(0, 0, 4), (1, 4, 4), (0, 8, 2), (1, 10, 2), (0, 12, 4), (-1, 16, 4), (0, 20, 12)],
   'chromatisch', [(0, 16, '0:m'), (16, 8, '7:M'), (24, 8, '0:m')], 'Bedrohung, Starre', 'Gegenstimme', (0.08, 0.50),
   ['O06', 'O12'], 'freie Ableitung', chrom_ok=True)
Mo('schmiedestoss', 'Schmiedestoß (5er-Zyklus)', 16, 1.25,
   [(0, 0, 2), (3, 2, 2), (1, 4, 4), (0, 8, 4), (0, 12, 2), (-1, 14, 2), (0, 16, 4)],
   'chromatisch', [(0, 20, '0:m')], 'Maschine', 'Stich', (0.06, 0.78), ['O06', 'O12'], 'Q2 (Five Beat Pattern), freie Ableitung',
   zyklus=20, chrom_ok=True, hinweis='Unabhängiger 5/4-Zyklus; Schwerpunkte Viertel 1 und 4 (Schritt 0 und 12).')
Mo('abstiegsfluch', 'Abstiegsfluch', 16, 1, [(7, 0, 4), (0, 4, 4), (6, 8, 8)],
   'chromatisch', [(0, 8, '0:5'), (8, 8, '6:tt')], 'Abgrund', 'Hauptmelodie', (0.18, 0.56), ['O02', 'O06'],
   'Q9 [FAN] (Quinte → Tritonus als Prinzip), freie Ableitung', chrom_ok=True)

# ---------- Heroische Entwicklung ----------
Mo('aufbruchsprung', 'Aufbruchsprung', 16, 2,
   [(0, 0, 6), (7, 6, 2), (9, 8, 2), (10, 10, 2), (12, 12, 4), (14, 16, 6), (12, 22, 2), (10, 24, 8)],
   'mixolydisch', [(0, 8, '0:M'), (8, 8, '5:M'), (16, 16, '10:M')], 'Aufbruch, Mut', 'Hauptmelodie', (0.80, 0.58),
   ['O03', 'O08', 'O02'], 'freie Ableitung',
   endungen={'ankunft': dict(ab=16, noten=[(14, 16, 4), (16, 20, 4), (19, 24, 8)], stuetze=[(16, 4, '10:M'), (20, 12, '0:M')]),
             'rueckzug': dict(ab=16, noten=[(10, 16, 4), (9, 20, 4), (7, 24, 8)], stuetze=[(16, 8, '10:M'), (24, 8, '0:M')])})
Mo('bannerlinie', 'Bannerlinie', 16, 2,
   [(0, 0, 3), (0, 3, 1), (7, 4, 8), (5, 12, 2), (4, 14, 2), (5, 16, 4), (9, 20, 4), (7, 24, 8)],
   'ionisch', [(0, 16, '0:M'), (16, 8, '5:M'), (24, 8, '0:M')], 'Heroik, Fanfare', 'Hauptmelodie', (0.82, 0.70),
   ['O02', 'O08', 'O07'], 'freie Ableitung')
Mo('kroenungsplateau', 'Krönungsplateau', 16, 2,
   [(12, 0, 4), (12, 4, 2), (14, 6, 2), (16, 8, 8), (14, 16, 4), (12, 20, 12)],
   'mixolydisch', [(0, 16, '0:M'), (16, 8, '10:M'), (24, 8, '0:M')], 'Triumph', 'Hauptmelodie', (0.90, 0.90),
   ['O06', 'O08'], 'freie Ableitung (Phase-1-Zelle M16 überarbeitet)')
Mo('heldenwende', 'Heldenwende (Moll → Dur)', 16, 2,
   [(0, 0, 4), (3, 4, 4), (7, 8, 8), (0, 16, 4), (4, 20, 4), (7, 24, 8)],
   'dur-moll', [(0, 16, '0:m'), (16, 16, '0:M')], 'Wende zum Licht', 'Hauptmelodie', (0.64, 0.62),
   ['O04', 'O05'], 'Q5 (Moll→Dur-Erlösung als Prinzip), freie Ableitung')

# ---------- Gegenstimmen, Naturlinien ----------
Mo('innere_stimme', 'Innere Stimme', 16, 2, [(4, 0, 8), (5, 8, 8), (7, 16, 8), (5, 24, 8)],
   'ionisch', [(0, 8, '0:M'), (8, 8, '5:M'), (16, 8, '0:M/4'), (24, 8, '2:m7')], 'Wärme, Gegenbewegung', 'Gegenstimme', (0.82, 0.30),
   ['O07'], 'Q2 (Holzbläser-Gegenstimmen), freie Ableitung')
Mo('klarinettenlinie', 'Klarinettenlinie', 16, 2,
   [(3, 0, 4), (2, 4, 4), (0, 8, 8), (-2, 16, 8), (-4, 24, 4), (-5, 28, 4)],
   'äolisch', [(0, 8, '0:m'), (8, 8, '8:M'), (16, 8, '10:M'), (24, 8, '8:M')], 'Melancholie, Innenleben', 'Gegenstimme', (0.36, 0.30),
   ['O07', 'O11'], 'freie Ableitung')
Mo('wellenlinie', 'Wellenlinie', 16, 2,
   [(0, 0, 2), (2, 2, 2), (4, 4, 2), (7, 6, 2), (9, 8, 4), (7, 12, 2), (4, 14, 2), (2, 16, 4), (4, 20, 2), (2, 22, 2), (0, 24, 8)],
   'pentatonik-dur', [(0, 8, '0:add9'), (8, 8, '9:m7'), (16, 8, '2:7sus4'), (24, 8, '0:add9')], 'Natur, Reinheit', 'Hauptmelodie', (0.86, 0.18),
   ['O06', 'O10'], 'Q2 (Nature’s Reclamation: stufiges Auf- und Absteigen, nur Prinzip), freie Ableitung')
Mo('trauerruf', 'Trauerruf', 16, 2, [(7, 0, 8), (3, 8, 4), (2, 12, 4), (0, 16, 8), (-5, 24, 8)],
   'dorisch', [(0, 8, '0:m'), (8, 8, '0:m'), (16, 8, '5:M/0'), (24, 8, '0:m')], 'Totenklage, Würde', 'Hauptmelodie', (0.30, 0.30),
   ['O02', 'O06', 'O10'], 'freie Ableitung')
