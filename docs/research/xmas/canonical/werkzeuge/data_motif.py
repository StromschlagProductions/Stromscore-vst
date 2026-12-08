"""X-MAS – motivischer Materialkatalog (Forschungsformat).
Note = (Offset zum Tonzentrum, Einsatz, Dauer) im Raster (16 = Sechzehntel, 12 = Achteltriolen).
Stütze = (Einsatz, Dauer, Akkord-Token). Schwerpunkte: Raster 16 → Viertel 1 und 3; Raster 12 → Schritt 0 und 6;
Walzer-Zyklus (zyklus=12) → jeweils die Eins des Walzertakts.
Entwicklungsoperatoren sind KEINE eigenen Motivformen (siehe Operatorentabelle).
"""
MO = []


def Mo(key, name, raster, takte, noten, skala, stuetze, ausdruck, rolle, profil, xy, operatoren, quelle, sich='D', stufe='A',
       endungen=None, paar=None, zyklus=None, chrom_ok=False, hinweis=''):
    MO.append(dict(key=key, name=name, raster=raster, takte=takte, noten=noten, skala=skala, stuetze=stuetze, ausdruck=ausdruck,
                   rolle=rolle, profil=profil, xy=xy, operatoren=operatoren, quelle=quelle, sicherheit=sich, stufe=stufe,
                   endungen=endungen or {}, paar=paar, zyklus=zyklus, chrom_ok=chrom_ok, hinweis=hinweis))

E = lambda ab, noten, stuetze: dict(ab=ab, noten=noten, stuetze=stuetze)

# ---------------- Spieluhr, Celesta, Funkeln
Mo('schneeflocke', 'Schneeflocke', 16, 1, [(12, 0, 2), (16, 2, 2), (14, 4, 4), (19, 8, 2), (16, 10, 2), (14, 12, 4)],
   'ionisch', [(0, 16, '0:add9')], 'Funkeln, Spieluhr-Fragment', 'Tupfer', 'X', (0.60, 0.08), ['O01', 'O06', 'O10'], 'M6 (verspielte Zelle)')
Mo('spieluhr_frage', 'Spieluhr-Frage', 16, 2,
   [(7, 0, 2), (9, 2, 2), (12, 4, 4), (11, 8, 2), (9, 10, 2), (7, 12, 4), (4, 16, 4), (5, 20, 2), (7, 22, 2), (9, 24, 8)],
   'dur-moll', [(0, 8, '0:M'), (8, 8, '7:M'), (16, 8, '0:M'), (24, 8, '5:M')], 'Neugier, Kinderzimmer', 'Hauptmelodie', 'X', (0.62, 0.14),
   ['O03', 'O06', 'O09'], 'M1/M6', paar='spieluhr_antwort',
   endungen={'offen': E(24, [(11, 24, 8)], [(24, 8, '7:M')]), 'moll_plagal': E(24, [(8, 24, 8)], [(24, 8, '5:m')])})
Mo('spieluhr_antwort', 'Spieluhr-Antwort', 16, 2,
   [(12, 0, 2), (11, 2, 2), (9, 4, 4), (7, 8, 2), (5, 10, 2), (4, 12, 4), (2, 16, 4), (4, 20, 2), (5, 22, 2), (4, 24, 8)],
   'ionisch', [(0, 8, '0:M'), (8, 8, '0:M'), (16, 8, '7:7'), (24, 8, '0:M')], 'Antwort, Heimkehr ins Kinderzimmer', 'Hauptmelodie', 'X', (0.66, 0.14),
   ['O03', 'O06'], 'M9 (Call-and-Response)', paar='spieluhr_frage')
Mo('funkeln', 'Funkeln', 16, 1, [(19, 0, 1), (21, 1, 1), (19, 2, 2), (16, 4, 4), (24, 8, 8)],
   'pentatonik-dur', [(0, 16, '0:69')], 'Sternfunkeln, Sexte aufwärts', 'Tupfer', 'X', (0.58, 0.06), ['O01', 'O09'], 'M6, märchenhafter Sprung')
Mo('glockenkaskade', 'Glockenkaskade', 16, 1, [(24, 0, 2), (19, 2, 2), (16, 4, 2), (12, 6, 2), (21, 8, 2), (17, 10, 2), (14, 12, 2), (9, 14, 2)],
   'ionisch', [(0, 8, '0:M'), (8, 8, '2:m7')], 'Glocken, Festvorbereitung', 'Arpeggio', 'X', (0.86, 0.70), ['O06', 'O09'], 'R16/M6')

# ---------------- Wiegen, Kerzenlicht, Erinnerung
Mo('wiegenlied', 'Wiegenlied (6/8)', 12, 2,
   [(4, 0, 2), (5, 2, 1), (7, 3, 3), (9, 6, 2), (7, 8, 1), (4, 9, 3), (2, 12, 2), (0, 14, 1), (2, 15, 3), (4, 18, 6)],
   'ionisch', [(0, 6, '0:M'), (6, 6, '5:M'), (12, 6, '7:M'), (18, 6, '0:M')], 'Wiegenlied, Geborgenheit', 'Hauptmelodie', 'XA', (0.86, 0.10),
   ['O06', 'O10'], 'R7 (6/8-Wiege), M2')
Mo('kerzenlicht_melodie', 'Kerzenlicht-Melodie', 16, 2,
   [(4, 0, 6), (2, 6, 2), (4, 8, 4), (7, 12, 4), (9, 16, 8), (7, 24, 4), (4, 28, 4)],
   'dur-moll', [(0, 16, '0:maj7'), (16, 8, '5:maj7'), (24, 8, '0:M6')], 'Wärme, Kerzenlicht', 'Hauptmelodie', 'X', (0.82, 0.08),
   ['O04', 'O06'], 'M2',
   endungen={'aufgehellt': E(24, [(12, 24, 8)], [(24, 8, '0:M6')]), 'getruebt': E(16, [(8, 16, 8), (7, 24, 8)], [(16, 8, '5:m'), (24, 8, '0:M')])})
Mo('erinnerungssexte', 'Erinnerungssexte', 16, 2,
   [(-5, 0, 4), (4, 4, 8), (2, 12, 2), (4, 14, 2), (5, 16, 6), (4, 22, 2), (2, 24, 8)],
   'ionisch', [(0, 16, '0:M'), (16, 8, '5:M'), (24, 8, '7:sus4')], 'Nostalgie, warmer Bogen', 'Hauptmelodie', 'XA', (0.74, 0.20),
   ['O03', 'O05', 'O10'], 'M1 (warmer Bogen: Sexte aufwärts)',
   endungen={'heimkehr': E(24, [(0, 24, 8)], [(24, 8, '0:M')])})
Mo('bittersuesse_wendung', 'Bittersüße Wendung', 16, 3,
   [(9, 0, 4), (7, 4, 4), (5, 8, 4), (4, 12, 4), (8, 16, 8), (5, 24, 8), (7, 32, 16)],
   'dur-moll', [(0, 16, '5:M'), (16, 16, '5:m'), (32, 16, '0:M')], 'Rührung, Erinnerung', 'Gegenstimme', 'XA', (0.70, 0.16),
   ['O04', 'O07'], 'M8 (6–♭6–5), Q1 Lehman (Moll-Plagal)')
Mo('seufzer_gegenstimme', 'Seufzer-Gegenstimme', 16, 2, [(9, 0, 8), (8, 8, 8), (7, 16, 16)],
   'dur-moll', [(0, 8, '5:M'), (8, 8, '5:m'), (16, 16, '0:M')], 'Seufzer, Innenstimme', 'Gegenstimme', 'XA', (0.74, 0.08),
   ['O06', 'O07'], 'M8, Q1 Lehman Ex. 3')
Mo('bittersuess_schluss', 'Offener Schluss', 16, 2,
   [(12, 0, 6), (9, 6, 2), (7, 8, 8), (5, 16, 4), (4, 20, 4), (8, 24, 8)],
   'dur-moll', [(0, 16, '0:M'), (16, 8, '5:M'), (24, 8, '8:maj7')], 'bittersüßer Ausklang, Schluss auf ♭VI', 'Hauptmelodie', 'X', (0.34, 0.12),
   ['O03', 'O04'], 'M5, K46',
   endungen={'heimkehr': E(24, [(4, 24, 8)], [(24, 8, '0:M')])})

# ---------------- Hymnisch, Carol, Heimkehr
Mo('hymnus_schritt', 'Hymnischer Schritt', 16, 2,
   [(4, 0, 4), (7, 4, 4), (9, 8, 6), (7, 14, 2), (5, 16, 4), (4, 20, 2), (2, 22, 2), (0, 24, 8)],
   'ionisch', [(0, 8, '0:M'), (8, 8, '5:M'), (16, 8, '2:m7'), (24, 8, '0:M')], 'Gemeinschaft, Hymne', 'Hauptmelodie', 'XA', (0.78, 0.66),
   ['O08', 'O06'], 'M2 (hymnischer Schritt)',
   endungen={'halbschluss': E(24, [(2, 24, 8)], [(24, 8, '7:M')])})
Mo('carol_zeile', 'Carol-Zeile', 16, 2,
   [(7, 0, 6), (11, 6, 2), (12, 8, 4), (9, 12, 4), (7, 16, 4), (5, 20, 4), (4, 24, 8)],
   'ionisch', [(0, 16, '0:M'), (16, 8, '7:7'), (24, 8, '0:M')], 'Carol, Kirche', 'Hauptmelodie', 'X', (0.82, 0.24),
   ['O08', 'O04'], 'K42 (Q8: Carol im Burt-Stil – nur Gattungsprinzip)')
Mo('heimkehr_bogen', 'Heimkehr-Bogen', 16, 2,
   [(4, 0, 4), (7, 4, 4), (12, 8, 8), (11, 16, 4), (9, 20, 2), (7, 22, 2), (4, 24, 4), (5, 28, 2), (4, 30, 2)],
   'ionisch', [(0, 8, '0:M'), (8, 8, '5:M'), (16, 8, '7:7'), (24, 8, '0:M')], 'emotionale Heimkehr', 'Hauptmelodie', 'XA', (0.68, 0.66),
   ['O08', 'O03'], 'M1/M2',
   endungen={'offen': E(24, [(2, 24, 8)], [(24, 8, '7:sus4')])})
Mo('festfanfare', 'Festfanfare', 16, 2,
   [(0, 0, 3), (7, 3, 1), (12, 4, 6), (11, 10, 2), (12, 12, 4), (16, 16, 4), (14, 20, 2), (12, 22, 2), (14, 24, 8)],
   'ionisch', [(0, 16, '0:M'), (16, 8, '0:M'), (24, 8, '7:M')], 'Festlichkeit, Jubel', 'Hauptmelodie', 'X', (0.90, 0.88),
   ['O08', 'O03'], 'M7 (Hoffnung/Heroik)')

# ---------------- Staunen, Zauber, Wunder
Mo('staunen_lydisch', 'Lydisches Staunen', 16, 2,
   [(0, 0, 4), (4, 4, 4), (7, 8, 4), (6, 12, 2), (7, 14, 2), (11, 16, 4), (9, 20, 4), (7, 24, 8)],
   'lydisch', [(0, 16, '0:add#11'), (16, 16, '0:maj7')], 'Staunen, Flug', 'Hauptmelodie', 'XA', (0.50, 0.12),
   ['O05', 'O06'], 'M4 (Q3 Schneller: lydische Erhöhung)',
   endungen={'aufschweben': E(24, [(6, 24, 8)], [(24, 8, '2:M/0')])})
Mo('wunder_aufstieg', 'Wunder-Aufstieg', 12, 2,
   [(0, 0, 1), (4, 1, 1), (7, 2, 1), (12, 3, 3), (11, 6, 1), (9, 7, 1), (8, 8, 4), (7, 12, 12)],
   'chromatisch', [(0, 6, '0:M'), (6, 6, '4:M'), (12, 12, '0:M')], 'Weihnachtswunder, Aufleuchten', 'Hauptmelodie', 'X', (0.50, 0.84),
   ['O06', 'O08'], 'K24 (Q2: Dur-Mediante = Staunen)', chrom_ok=True)
Mo('walzerzauber', 'Walzerzauber (3/4-Zyklus)', 16, 1.5, [(7, 0, 4), (12, 4, 4), (16, 8, 4), (19, 12, 8), (15, 20, 4)],
   'dur-moll', [(0, 16, '0:M'), (16, 8, '3:M')], 'Walzer, Zauber', 'Hauptmelodie', 'X', (0.50, 0.36), ['O06', 'O09'], 'R6 (Walzer)',
   zyklus=12, hinweis='Unabhängiger 3/4-Zyklus (12 Sechzehntel je Walzertakt); Schwerpunkte auf der Walzer-Eins.')

# ---------------- Spuk, Schleichen, Abenteuer, Sturm
Mo('eulenruf_motiv', 'Eulenruf', 16, 1, [(7, 0, 6), (3, 6, 2), (4, 8, 4), (8, 12, 4)],
   'hexatonisch', [(0, 8, '0:m'), (8, 8, '4:M')], 'Geheimnis, Wald bei Nacht', 'Gegenstimme', 'X', (0.12, 0.24), ['O01', 'O12'],
   'Q4 (hexatonischer Pol)')
Mo('maerchenbeginn', 'Märchenbeginn', 16, 2,
   [(0, 0, 4), (3, 4, 4), (7, 8, 6), (8, 14, 2), (7, 16, 4), (5, 20, 2), (3, 22, 2), (2, 24, 4), (-1, 28, 4)],
   'dur-moll', [(0, 16, '0:m'), (16, 8, '0:m'), (24, 8, '7:M')], 'Märchen, Erzählton', 'Hauptmelodie', 'X', (0.18, 0.30),
   ['O03', 'O05'], 'K20/Märchenmoll',
   endungen={'dur_wende': E(24, [(4, 24, 8)], [(24, 8, '0:M')])})
Mo('schleichmotiv', 'Schleichmotiv', 16, 1, [(0, 0, 1), (3, 2, 1), (2, 3, 1), (0, 4, 2), (2, 8, 1), (0, 9, 1), (-1, 10, 1), (0, 12, 2), (5, 14, 2)],
   'chromatisch', [(0, 8, '0:m'), (8, 8, '2:ø7')], 'listiges Schleichen', 'Gegenstimme', 'X', (0.30, 0.52), ['O06', 'O12'],
   'Q8 (listiges Schurkenmotiv, Prinzip)', chrom_ok=True)
Mo('tapsmotiv', 'Tapsmotiv', 16, 1, [(-12, 0, 3), (-5, 4, 3), (-8, 8, 2), (-7, 10, 2), (-5, 12, 4)],
   'ionisch', [(0, 16, '0:M')], 'Tapsigkeit, kindlicher Mut', 'Gegenstimme', 'X', (0.80, 0.50), ['O06', 'O09'], 'R9 (Tuba-Abenteuer, Q8)')
Mo('scherzo_kichern', 'Kichern', 16, 1, [(12, 0, 1), (14, 1, 1), (12, 2, 2), (7, 4, 2), (19, 6, 2), (12, 8, 1), (11, 9, 1), (12, 10, 2), (16, 12, 4)],
   'ionisch', [(0, 16, '0:M')], 'Verspieltheit, Lachen', 'Tupfer', 'X', (0.74, 0.58), ['O06', 'O09'], 'M6 (Repetition, Nebenton, Oktav-Echo)')
Mo('abenteuer_ruf', 'Abenteuerruf', 16, 2,
   [(0, 0, 2), (7, 2, 2), (10, 4, 4), (9, 8, 2), (7, 10, 2), (5, 12, 4), (3, 16, 4), (5, 20, 4), (7, 24, 8)],
   'dur-moll', [(0, 8, '0:M'), (8, 8, '5:M'), (16, 8, '3:M'), (24, 8, '0:M')], 'Abenteuer, Mut', 'Hauptmelodie', 'X', (0.42, 0.72),
   ['O02', 'O08'], 'K25/K18 (modale Abenteuerfarbe)')
Mo('sturm_motiv', 'Sturmmotiv', 16, 1, [(0, 0, 2), (1, 2, 2), (0, 4, 2), (-1, 6, 2), (-2, 8, 4), (2, 12, 2), (5, 14, 2)],
   'chromatisch', [(0, 8, '0:m'), (8, 8, '10:M')], 'Sturm, Gefahr', 'Hauptmelodie', 'X', (0.10, 0.80), ['O06', 'O12'], 'eigene Ableitung', chrom_ok=True)
Mo('jagd_motiv', 'Jagdmotiv', 16, 1, [(7, 0, 1), (8, 1, 1), (7, 2, 2), (3, 4, 2), (1, 6, 2), (0, 8, 4), (3, 12, 4)],
   'phrygisch', [(0, 16, '0:m')], 'Verfolgung über das Eis', 'Gegenstimme', 'X', (0.16, 0.86), ['O06', 'O09'], 'eigene Ableitung')

# ---------------- Einsamkeit und Hoffnung
Mo('einsamkeit_solo', 'Einsame Solostimme', 16, 2, [(7, 0, 8), (3, 8, 4), (2, 12, 4), (0, 16, 8), (3, 24, 4), (2, 28, 4)],
   'äolisch', [(0, 32, '0:m')], 'Einsamkeit, Solo über Moll-Bordun, endet offen auf der None', 'Hauptmelodie', 'XA', (0.10, 0.06),
   ['O01', 'O10'], 'Analyse: unbegleitete Solostimme über Bordun (Home Alone 2, Einsamkeits-Cues)')
Mo('tauben_frage', 'Einsame Frage', 16, 2, [(0, 0, 4), (3, 4, 4), (2, 8, 6), (7, 14, 2), (8, 16, 8), (7, 24, 8)],
   'äolisch', [(0, 8, '0:m'), (8, 8, '7:sus4'), (16, 8, '8:M'), (24, 8, '0:m')], 'Einsamkeit, Frage', 'Hauptmelodie', 'XA', (0.24, 0.16),
   ['O03', 'O05'], 'M9 (Frage)', paar='hoffnung_antwort',
   endungen={'hoffnung': E(16, [(8, 16, 4), (10, 20, 4), (12, 24, 8)], [(16, 8, '8:M'), (24, 8, '0:M')])})
Mo('hoffnung_antwort', 'Antwort der Hoffnung', 16, 2, [(4, 0, 4), (7, 4, 4), (9, 8, 6), (7, 14, 2), (12, 16, 8), (11, 24, 4), (12, 28, 4)],
   'ionisch', [(0, 8, '0:M'), (8, 8, '5:M'), (16, 8, '0:M'), (24, 8, '7:M')], 'Hoffnung, Zuwendung', 'Hauptmelodie', 'XA', (0.60, 0.40),
   ['O03', 'O08'], 'M7/M9 (Antwort)', paar='tauben_frage')
Mo('vorfreude_auftakt', 'Vorfreude-Auftakt', 16, 2, [(-5, 0, 3), (0, 3, 1), (7, 4, 8), (5, 12, 2), (4, 14, 2), (2, 16, 4), (7, 20, 4), (12, 24, 8)],
   'ionisch', [(0, 16, '0:M'), (16, 8, '7:7'), (24, 8, '0:M')], 'Vorfreude, Aufbruch', 'Hauptmelodie', 'XA', (0.84, 0.46),
   ['O02', 'O08'], 'M7 (Quarte, dann Quinte aufwärts)',
   endungen={'jubel': E(24, [(16, 24, 8)], [(24, 8, '0:M')]), 'zoegernd': E(24, [(14, 24, 8)], [(24, 8, '7:sus4')])})

# ---------------- Warme Americana-Melodik (gemeinsame Bibliothek)
Mo('americana_weite', 'Weite (pentatonisch)', 16, 2, [(0, 0, 4), (7, 4, 4), (9, 8, 8), (7, 16, 4), (4, 20, 4), (2, 24, 4), (0, 28, 4)],
   'pentatonik-dur', [(0, 8, '0:add9'), (8, 8, '5:M/9'), (16, 8, '0:M'), (24, 8, '7:sus4')], 'Weite, Sehnsucht', 'Hauptmelodie', 'XA', (0.66, 0.06),
   ['O05', 'O06'], 'M3 (Pentatonik, Q1 Lehman §4.1)',
   endungen={'sehnsucht': E(24, [(4, 24, 8)], [(24, 8, '9:m')])})
Mo('veranda_melodie', 'Veranda (6/8)', 12, 2, [(0, 0, 3), (4, 3, 2), (7, 5, 1), (9, 6, 6), (7, 12, 3), (5, 15, 2), (4, 17, 1), (2, 18, 6)],
   'ionisch', [(0, 6, '0:M'), (6, 6, '9:m'), (12, 6, '0:M'), (18, 6, '7:M')], 'Heimat, Sommerabend, Erinnerung', 'Hauptmelodie', 'XA', (0.88, 0.20),
   ['O06', 'O04'], 'R7 (6/8), M2')
