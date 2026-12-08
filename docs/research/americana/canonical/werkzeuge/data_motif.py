"""CINEMATIC AMERICANA – motivischer Materialkatalog (Forschungsformat).
Note = (Offset zum Tonzentrum, Einsatz, Dauer) im Raster (16 = Sechzehntel, 12 = Achteltriolen).
Stütze = (Einsatz, Dauer, Akkord-Token). Schwerpunkte: Raster 16 → Viertel 1 und 3 jedes Takts; Raster 12 → Schritt 0 und 6.
Entwicklungsoperatoren (O01–O16) sind KEINE eigenen Motivformen (siehe 05b_Motivische_Entwicklungsoperatoren).
Kein Motiv bildet ein bekanntes Filmthema nach; geprüft wird offline gegen abstrakte Risikomuster (keine gespeicherten Fremdmelodien).
"""
MO = []


def Mo(key, name, raster, takte, noten, skala, stuetze, ausdruck, rolle, profil, xy, operatoren, quelle, sich='D', stufe='A',
       endungen=None, paar=None, zyklus=None, chrom_ok=False, hinweis=''):
    MO.append(dict(key=key, name=name, raster=raster, takte=takte, noten=noten, skala=skala, stuetze=stuetze, ausdruck=ausdruck,
                   rolle=rolle, profil=profil, xy=xy, operatoren=operatoren, quelle=quelle, sicherheit=sich, stufe=stufe,
                   endungen=endungen or {}, paar=paar, zyklus=zyklus, chrom_ok=chrom_ok, hinweis=hinweis))


E = lambda ab, noten, stuetze: dict(ab=ab, noten=noten, stuetze=stuetze)

# ---------------- Weite, Prärie, Ruf
Mo('weite_quinte', 'Weite Quinte', 16, 2, [(0, 0, 4), (7, 4, 8), (9, 12, 4), (7, 16, 8), (2, 24, 4), (0, 28, 4)],
   'pentatonik-dur', [(0, 32, '0:sus2')], 'Weite, Ruhe, offener Himmel', 'Hauptmelodie', 'A', (0.38, 0.05), ['O01', 'O13', 'O14', 'O06'],
   'QA33/QA11 (Quinten der Weite), QA35 (Solotrompete)', endungen={'offen': E(24, [(7, 24, 8)], [(24, 8, '0:sus2')])})
Mo('praerie_ruf', 'Prärie-Ruf', 16, 2, [(7, 0, 4), (12, 4, 8), (10, 12, 4), (12, 16, 4), (5, 20, 4), (10, 24, 8)],
   'mixolydisch', [(0, 16, '0:sus4'), (16, 16, '10:sus2/0')], 'Ruf über die Ebene', 'Hauptmelodie', 'A', (0.32, 0.06), ['O01', 'O09', 'O14'],
   'QA5 (Horn im Pastoraltopos), QA11')
Mo('einsames_horn', 'Einsames Horn', 16, 2, [(3, 0, 4), (2, 4, 2), (0, 6, 2), (7, 8, 8), (8, 16, 6), (7, 22, 2), (3, 24, 8)],
   'dur-moll', [(0, 16, '0:m'), (16, 16, '8:maj7/0')], 'Einsamkeit, Frage ins Leere', 'Hauptmelodie', 'A', (0.20, 0.10), ['O03', 'O05', 'O11'],
   'QA5 (lyrisches Horn), eigene Ableitung', paar='hoffnungsantwort',
   endungen={'aufgehellt': E(16, [(9, 16, 8), (7, 24, 8)], [(16, 16, '5:add9/0')])})
Mo('hoffnungsantwort', 'Hoffnungsantwort', 16, 2, [(7, 0, 4), (12, 4, 4), (14, 8, 8), (12, 16, 4), (9, 20, 4), (7, 24, 8)],
   'ionisch', [(0, 16, '0:add9'), (16, 16, '5:add9')], 'Antwort, Hoffnung', 'Hauptmelodie', 'A', (0.60, 0.18), ['O11', 'O08', 'O06'],
   'eigene Ableitung (Frage–Antwort)', paar='einsames_horn')

# ---------------- Abend, Veranda, Familie
Mo('abendlied', 'Abendlied am Fluss', 16, 2, [(9, 0, 6), (7, 6, 2), (4, 8, 8), (5, 16, 6), (7, 22, 2), (9, 24, 8)],
   'ionisch', [(0, 16, '0:M6'), (16, 16, '5:add9/0')], 'Ruhe, Abendlicht', 'Hauptmelodie', 'A', (0.66, 0.05), ['O06', 'O10', 'O15'],
   'eigene Ableitung')
Mo('veranda_frage', 'Veranda-Frage', 16, 2, [(4, 0, 4), (7, 4, 4), (14, 8, 8), (12, 16, 4), (9, 20, 4), (7, 24, 8)],
   'ionisch', [(0, 16, '0:add9'), (16, 8, '5:M'), (24, 8, '7:sus4')], 'Erzählen am Abend', 'Hauptmelodie', 'A', (0.80, 0.12), ['O03', 'O11', 'O04'],
   'eigene Ableitung', paar='veranda_antwort', endungen={'offen': E(24, [(2, 24, 8)], [(24, 8, '7:sus4')])})
Mo('veranda_antwort', 'Veranda-Antwort', 16, 2, [(9, 0, 4), (12, 4, 4), (7, 8, 8), (2, 16, 6), (4, 22, 2), (0, 24, 8)],
   'ionisch', [(0, 16, '5:add9'), (16, 8, '7:sus4'), (24, 8, '0:M')], 'Antwort, Geborgenheit', 'Gegenstimme', 'A', (0.82, 0.14), ['O11', 'O07'],
   'eigene Ableitung', paar='veranda_frage')
Mo('sehnsuchtsbogen', 'Sehnsuchtsbogen', 16, 3,
   [(7, 0, 4), (9, 4, 4), (14, 8, 8), (12, 16, 6), (11, 22, 2), (9, 24, 8), (7, 32, 6), (4, 38, 2), (2, 40, 8)],
   'ionisch', [(0, 16, '0:add9'), (16, 16, '9:m7'), (32, 16, '4:m7')], 'Sehnsucht, weiter Bogen', 'Hauptmelodie', 'A', (0.52, 0.14),
   ['O01', 'O03', 'O06', 'O08'], 'QA25/QA26 (Horner: lyrische Bögen, Zurückhaltung), eigene Ableitung',
   endungen={'heimkehr': E(32, [(5, 32, 8), (4, 40, 8)], [(32, 8, '5:M'), (40, 8, '0:M')])})
Mo('erinnerungssexte_am', 'Fragende Sexte', 16, 1, [(4, 0, 4), (12, 4, 8), (9, 12, 4)],
   'ionisch', [(0, 16, '5:maj7')], 'Erinnerung, die fragt', 'Gegenstimme', 'A', (0.56, 0.26), ['O09', 'O14', 'O03'], 'eigene Ableitung')
Mo('warme_gegenstimme', 'Warme Gegenstimme', 16, 2, [(-8, 0, 8), (-5, 8, 8), (-3, 16, 8), (-5, 24, 4), (-1, 28, 2), (0, 30, 2)],
   'ionisch', [(0, 16, '0:add9'), (16, 16, '9:m7')], 'Cello oder Horn unter der Melodie', 'Gegenstimme', 'A', (0.62, 0.20), ['O07', 'O08'],
   'QA5 (Horn als lyrische Stimme)')
Mo('chromatischer_seufzer', 'Chromatischer Seufzer', 16, 1, [(12, 0, 4), (9, 4, 4), (8, 8, 8)],
   'dur-moll', [(0, 8, '5:M'), (8, 8, '5:m')], 'Wehmut, sanfter Schmerz', 'Gegenstimme', 'A', (0.56, 0.24), ['O16', 'O06'], 'K10 (Moll-Plagal)')
Mo('klischee_gegenstimme', 'Klischee-Gegenstimme', 16, 1, [(7, 0, 4), (8, 4, 4), (9, 8, 4), (10, 12, 4)],
   'dur-moll', [(0, 4, '0:M'), (4, 4, '0:aug'), (8, 4, '0:M6'), (12, 4, '0:7')], 'sentimentale Innenstimme', 'Gegenstimme', 'A', (0.76, 0.17), ['O06', 'O07'],
   'K34 (Klischee), QA20')
Mo('regen_motiv', 'Regentropfen', 16, 2, [(14, 0, 6), (15, 6, 2), (14, 8, 4), (10, 12, 4), (12, 16, 8), (8, 24, 8)],
   'äolisch', [(0, 16, '0:m9'), (16, 16, '5:m9')], 'Grübeln, intime Klavierlinie', 'Hauptmelodie', 'A', (0.26, 0.16), ['O10', 'O05', 'O04'], 'QA16')

# ---------------- Sommer, Kindheit, Kleinstadt
Mo('sommerflug', 'Sommerflug', 16, 1, [(14, 0, 2), (16, 2, 2), (19, 4, 4), (21, 8, 2), (19, 10, 2), (16, 12, 4)],
   'pentatonik-dur', [(0, 16, '0:69')], 'Sommer, Leichtigkeit', 'Tupfer', 'A', (0.93, 0.05), ['O09', 'O13'], 'eigene Ableitung')
Mo('kinderlied_hell', 'Helles Kinderlied', 16, 2, [(0, 0, 2), (4, 2, 2), (7, 4, 4), (9, 8, 4), (7, 12, 2), (5, 14, 2), (2, 16, 4), (7, 20, 4), (4, 24, 8)],
   'ionisch', [(0, 8, '0:M'), (8, 8, '5:M'), (16, 8, '7:M'), (24, 8, '0:M')], 'kindliche Unbeschwertheit', 'Hauptmelodie', 'A', (0.95, 0.10), ['O06', 'O09', 'O12'],
   'QA12 (Kinderperspektive), eigene Ableitung')
Mo('kleinstadt_pfiff', 'Kleinstadt-Pfiff', 16, 1, [(12, 0, 2), (16, 2, 1), (14, 3, 1), (12, 4, 2), (9, 6, 2), (16, 8, 4), (12, 12, 4)],
   'ionisch', [(0, 8, '0:M'), (8, 8, '9:m7')], 'Kleinstadtmorgen, Schmunzeln', 'Gegenstimme', 'A', (0.78, 0.32), ['O09', 'O06'], 'QA21')
Mo('drachen_fragment', 'Drachen im Wind', 16, 1, [(16, 0, 2), (14, 2, 2), (9, 4, 2), (7, 6, 2), (9, 8, 4), (4, 12, 4)],
   'pentatonik-dur', [(0, 16, '0:69')], 'Spiel, Wind, Lebensfreude', 'Tupfer', 'A', (0.97, 0.36), ['O09', 'O13', 'O01'], 'eigene Ableitung')
Mo('entdeckung_lydisch', 'Lydische Entdeckung', 16, 2, [(0, 0, 4), (4, 4, 4), (7, 8, 4), (9, 12, 4), (6, 16, 8), (9, 24, 4), (14, 28, 4)],
   'lydisch', [(0, 16, '0:add9'), (16, 16, '2:M/0')], 'Staunen, Neugier', 'Hauptmelodie', 'A', (0.92, 0.44), ['O01', 'O09', 'O08'], 'QA2, QA31')
Mo('lagerfeuer_lied', 'Lagerfeuer-Weise', 16, 2, [(7, 0, 4), (10, 4, 4), (12, 8, 6), (10, 14, 2), (9, 16, 8), (12, 24, 4), (9, 28, 4)],
   'dorisch', [(0, 16, '0:m7'), (16, 16, '5:M/0')], 'Gemeinschaft, Erzählung', 'Hauptmelodie', 'A', (0.46, 0.10), ['O05', 'O13', 'O15'], 'QA27')

# ---------------- Würde, Hymnus, Heimkehr
Mo('praerie_hymne', 'Prärie-Hymne', 16, 2, [(4, 0, 4), (5, 4, 4), (9, 8, 4), (7, 12, 4), (4, 16, 6), (2, 22, 2), (0, 24, 4), (2, 28, 4)],
   'ionisch', [(0, 8, '0:M'), (8, 8, '5:M/9'), (16, 8, '9:m'), (24, 8, '7:sus4')], 'Choral, Gemeinschaft', 'Hauptmelodie', 'A', (0.60, 0.48),
   ['O15', 'O08', 'O04'], 'QA4, QA7', endungen={'amen': E(24, [(0, 24, 8)], [(24, 8, '5:add9/0')])})
Mo('ferne_trompete', 'Ferne Trompete', 16, 2, [(0, 0, 4), (7, 4, 8), (4, 12, 4), (5, 16, 6), (4, 22, 2), (2, 24, 8)],
   'ionisch', [(0, 16, '0:M'), (16, 8, '5:M'), (24, 8, '7:sus4')], 'Gedenken, Würde', 'Hauptmelodie', 'A', (0.66, 0.56), ['O01', 'O08', 'O03'],
   'QA35 (elegische Solotrompete), QA3', endungen={'geschlossen': E(24, [(0, 24, 8)], [(24, 8, '0:M')])})
Mo('wuerde_melodie', 'Würdige Melodie', 16, 2, [(7, 0, 6), (5, 6, 2), (9, 8, 4), (5, 12, 4), (4, 16, 8), (2, 24, 4), (0, 28, 4)],
   'ionisch', [(0, 8, '0:M'), (8, 4, '5:M/9'), (12, 4, '2:m7'), (16, 8, '9:m'), (24, 8, '7:sus4')], 'Würde, Aufrichtigkeit', 'Hauptmelodie', 'A', (0.60, 0.50),
   ['O15', 'O08'], 'QA4/QA35')
Mo('heimkehr_hymne', 'Heimkehr-Hymne', 16, 2, [(7, 0, 6), (9, 6, 2), (12, 8, 8), (16, 16, 4), (14, 20, 4), (12, 24, 8)],
   'ionisch', [(0, 8, '0:M'), (8, 8, '5:M'), (16, 8, '9:m7'), (24, 8, '5:m')], 'Heimkehr, Rührung', 'Hauptmelodie', 'A', (0.72, 0.70), ['O03', 'O08', 'O06'],
   'QA4/QA5', endungen={'offen': E(24, [(17, 24, 8)], [(24, 8, '5:m')]), 'aufgeloest': E(24, [(12, 24, 4), (16, 28, 4)], [(24, 8, '0:M/7')])})
Mo('erfuellungsbogen', 'Erfüllungsbogen', 16, 2, [(4, 0, 4), (9, 4, 4), (16, 8, 8), (17, 16, 6), (16, 22, 2), (12, 24, 8)],
   'ionisch', [(0, 16, '0:69'), (16, 16, '5:maj7')], 'große Erfüllung', 'Hauptmelodie', 'A', (0.94, 0.86), ['O08', 'O06', 'O14'], 'eigene Ableitung')

# ---------------- Aufbruch, Abenteuer, Triumph
Mo('aufbruchsruf', 'Aufbruchsruf', 16, 1, [(7, 0, 2), (12, 2, 2), (16, 4, 4), (17, 8, 4), (14, 12, 4)],
   'mixolydisch', [(0, 8, '0:M'), (8, 8, '10:M')], 'Aufbruch, Mut', 'Hauptmelodie', 'A', (0.42, 0.76), ['O09', 'O08', 'O01'], 'QA3, QA35')
Mo('triumph_ruf', 'Triumphruf', 16, 2, [(0, 0, 4), (7, 4, 4), (14, 8, 6), (12, 14, 2), (9, 16, 8), (12, 24, 8)],
   'mixolydisch', [(0, 8, '0:M'), (8, 8, '10:M'), (16, 8, '5:M'), (24, 8, '0:M')], 'Triumph, menschliche Größe', 'Hauptmelodie', 'A', (0.90, 0.88),
   ['O08', 'O14', 'O06'], 'QA23 (aufsteigende Blechfanfare als Topos), eigene Ableitung')

# ---------------- Dunkel, Unheimlich, Drama
Mo('kinderlied_verzerrt', 'Verzerrtes Kinderlied', 16, 1, [(7, 0, 4), (4, 4, 4), (7, 8, 4), (6, 12, 2), (4, 14, 2)],
   'lydisch', [(0, 16, '0:M/6')], 'Unschuld mit Schatten', 'Tupfer', 'A', (0.14, 0.48), ['O12', 'O10'], 'eigene Ableitung')
Mo('schatten_motiv', 'Schatten über der Hauptstraße', 16, 2, [(0, 0, 4), (3, 4, 4), (7, 8, 4), (2, 12, 4), (11, 16, 8), (8, 24, 8)],
   'dur-moll', [(0, 16, '0:m'), (16, 16, '4:M/0')], 'unheimliche Stille', 'Gegenstimme', 'A', (0.06, 0.36), ['O05', 'O12'], 'QA2 (hexatonische Pole)')
Mo('gewitter_motiv', 'Gewitter', 16, 1, [(0, 0, 2), (3, 2, 2), (7, 4, 2), (10, 6, 2), (8, 8, 4), (7, 12, 4)],
   'äolisch', [(0, 8, '0:m'), (8, 8, '8:M')], 'aufziehendes Unwetter', 'Gegenstimme', 'A', (0.30, 0.72), ['O09', 'O06'], 'eigene Ableitung')
Mo('schicksal_motiv', 'Schicksalsmotiv', 16, 2, [(7, 0, 8), (3, 8, 4), (2, 12, 4), (5, 16, 8), (2, 24, 4), (11, 28, 4)],
   'harmonisch-moll', [(0, 16, '0:m'), (16, 8, '1:M/5'), (24, 8, '7:7')], 'Schicksal, Schwere', 'Hauptmelodie', 'A', (0.08, 0.80), ['O06', 'O08'], 'eigene Ableitung')
Mo('gefahr_motiv', 'Gefahr', 16, 1, [(0, 0, 2), (3, 2, 2), (6, 4, 2), (3, 6, 2), (9, 8, 4), (6, 12, 4)],
   'oktatonisch-HG', [(0, 8, '0:m'), (8, 8, '6:o7')], 'Gefahr, Bedrohung', 'Gegenstimme', 'A', (0.24, 0.64), ['O09', 'O06'], 'eigene Ableitung')
