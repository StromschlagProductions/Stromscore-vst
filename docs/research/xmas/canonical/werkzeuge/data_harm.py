"""X-MAS – harmonische Modelle (Forschungsformat).
Akkord-Token: Grundton:Qualität[/Bass]@Viertel. Offsets relativ zum Tonzentrum 0 (= globale Tonart des Anwenders).
Symmetrische Akkorde (aug, o7) werden immer mit Grundton = Bass notiert (kanonische Benennung).
Profil: X = besonders X-MAS, XA = in X-MAS und AMERICANA verwendbar.
Klassen K… verweisen auf die Harmonieklassen des Grundlagenberichts (01).
"""

REGIONS = {
    'W01': ('Schneestille', 0.08, 0.05, 'stille Winterlandschaft, Leere'),
    'W02': ('Einsame Laterne', 0.27, 0.11, 'Einsamkeit, winterliche Melancholie'),
    'W03': ('Magische Nacht', 0.46, 0.08, 'magische Nacht, schwebende Winteratmosphäre'),
    'W04': ('Schneefeld im Mondlicht', 0.63, 0.08, 'Staunen, kindliche Neugier, Schneefall'),
    'W05': ('Kerzenlicht', 0.83, 0.06, 'Geborgenheit, Kerzenlicht'),
    'W06': ('Kaminzimmer', 0.90, 0.22, 'Kindheitserinnerung, Nostalgie, Wärme'),
    'W07': ('Wintermärchen', 0.18, 0.32, 'geheimnisvolles Wintermärchen, unterschwellige Spannung'),
    'W08': ('Spukhaus', 0.28, 0.50, 'Schleichen, Spuk mit Augenzwinkern'),
    'W09': ('Weihnachtszauber', 0.50, 0.40, 'Weihnachtszauber, märchenhafte Entwicklung'),
    'W10': ('Bittersüße Erinnerung', 0.64, 0.24, 'Nostalgie, bittersüße Sehnsucht'),
    'W11': ('Vorfreude', 0.85, 0.42, 'Familienidylle, Vorfreude'),
    'W12': ('Scherzo', 0.74, 0.58, 'humorvolle Verspieltheit, Trubel'),
    'W13': ('Wintersturm', 0.10, 0.82, 'Sturm, Gefahr'),
    'W14': ('Abenteuer', 0.32, 0.72, 'kindliches Abenteuer, Verfolgung'),
    'W15': ('Wunder und Wende', 0.52, 0.85, 'Aufregung, emotionale Wende, Weihnachtswunder'),
    'W16': ('Heimkehr', 0.68, 0.70, 'emotionale Heimkehr, Versöhnung'),
    'W17': ('Festlichkeit', 0.88, 0.88, 'Festlichkeit, große Auflösung'),
}

M = []


def H(key, name, region, x, y, profil, system, modus, seq, ausdruck, rhythmen, textur, stufe, prio, sich, begr, quelle,
      pedal=None, lage=0, vtyp='eng', zwilling=None, hinweis=''):
    M.append(dict(key=key, name=name, region=region, x=x, y=y, profil=profil, system=system, modus=modus, seq=seq,
                  ausdruck=ausdruck, rhythmen=rhythmen, textur=textur, stufe=stufe, prio=prio, sicherheit=sich,
                  begruendung=begr, quelle=quelle, pedal=pedal, lage=lage, vtyp=vtyp, zwilling=zwilling, hinweis=hinweis))

# ---------------------------------------------------------------- W01 Schneestille
H('schneestille', 'Schneestille', 'W01', 0.06, 0.03, 'XA', 'modal', 'offen, Bordun aus Grundton und Quinte',
  '0:5@8 0:sus2@8 5:sus2/0@8 10:sus2/0@8', 'Stille, Leere, Schnee', ['atem', 'bass_lang', 'stille_glocke'], 'T_schneestille', 'A', 1, 'B',
  'Leere Quinte mit wandernder Sekundfarbe; keine Terz, kein Leitton – Kälte ohne Bedrohung.',
  'K5 (leere Quinte, Q15/Q16), Q5 (Winter-Topic: Hall, spärliche Textur)', pedal=[0, 7], lage=-1)
H('gefrorener_see', 'Gefrorener See', 'W01', 0.11, 0.09, 'X', 'diatonisch', 'äolisch mit Septimenfarben',
  '0:madd9@8 3:maj7@8 8:maj7@8 7:sus4@8', 'Kälte, Weite, glitzernde Melancholie', ['atem', 'schneetupfer'], 'T_schneestille', 'A', 2, 'D',
  'Moll mit None, dann zwei große Septakkorde der Moll-Medianten; Quartvorhalt auf V bleibt ungelöst.',
  'K20/K13 (äolisch, ♭VI maj7), eigene Ableitung', lage=1)
H('leere_strasse', 'Leere Straße', 'W01', 0.17, 0.06, 'XA', 'modal', 'äolisch über Pedal',
  '0:m@8 5:m/0@8 8:maj7/0@8 0:madd9@8', 'Einsamkeit, Wintermelancholie', ['atem', 'bass_lang', 'schneetupfer'], 'T_schneestille', 'A', 1, 'A',
  'Moll-Tonika, Moll-iv und ♭VI(maj7) über gehaltenem Grundton: Einsamkeit ohne Drama (Prinzip der einsamen Solo-Linie über Bordun).',
  'K10, K13; Q8/Q10 (Home Alone 2: Einsamkeits-Cues), Analyse', pedal=[0], lage=0)

# ---------------------------------------------------------------- W02 Einsame Laterne
H('klischee_frost', 'Frostlinie', 'W02', 0.22, 0.14, 'XA', 'diatonisch', 'Moll mit chromatischer Innenstimme 1–7–♭7–6',
  '0:m@8 0:mMaj7@8 0:m7@8 0:m6@8', 'winterliche Melancholie, Grübeln', ['atem', 'welle_8'], 'T_bittersuess', 'A', 1, 'A',
  'Eine Innenstimme sinkt chromatisch (C–B–B♭–A), der Moll-Klang bleibt stehen.',
  'K34 (Klischee-Moll), Tin-Pan-Alley-Harmonik (Q2 Kap. 1)', lage=0)
H('offener_schluss', 'Offener Winterschluss', 'W02', 0.32, 0.12, 'X', 'diatonisch', 'äolisch, Schluss auf ♭VI',
  '0:m@4 3:M@4 10:M@4 8:maj7@4', 'bittersüßer, unaufgelöster Abschied', ['welle_8', 'atem_versetzt'], 'T_bittersuess', 'A', 1, 'A',
  'Die Periode endet auf ♭VI(maj7) statt auf der Tonika – das Thema „schließt nicht“.',
  'K46 (Schluss auf IV/♭VI; Q19 Elfman [FAN])', lage=1)
H('einsame_laterne', 'Einsame Laterne', 'W02', 0.30, 0.07, 'X', 'diatonisch', 'Dur mit Moll-Plagal, terzloser Ausklang',
  '0:add9@8 5:m/0@8 0:sus2@8 0:5@8', 'allein, aber nicht verloren', ['atem', 'stille_glocke'], 'T_schneestille', 'A', 1, 'D',
  'Dur-Tonika wird durch iv eingetrübt und verliert dann ihre Terz: Wärme zieht sich zurück.',
  'K10, K5, eigene Ableitung', pedal=[0], lage=1)

# ---------------------------------------------------------------- W03 Magische Nacht
H('magische_nacht', 'Magische Nacht', 'W03', 0.44, 0.05, 'X', 'chromatisch-mediantisch', 'I–♭VI über liegendem Grundton',
  '0:add9@8 8:M/0@8 0:add9@8 8:maj7/0@8', 'sanfte Magie, Schneefall', ['atem', 'spieluhr_3achtel'], 'T_spieluhr_nacht', 'A', 1, 'B',
  'A♭-Dur über C: der Grundton liegt, Terz und Quinte rücken um einen Halbton – Magie ohne Funktionsdruck.',
  'K23 (Q2 S. 167: Dreiklangschromatik = Staunen)', pedal=[0], lage=2, zwilling=['9>b9', '5>#5'])
H('mondglanz_lydisch', 'Mondglanz', 'W03', 0.50, 0.12, 'XA', 'modal', 'lydisch über Pedal',
  '0:maj7@8 2:M/0@8 0:69@8 2:M/0@8', 'Schweben, Flug, Staunen', ['harfe_triolen', 'schneetupfer'], 'T_spieluhr_nacht', 'A', 1, 'B',
  'Dur-II über der Tonika bringt die ♯4: Schweben und Flug.', 'K4/K28 (Q3 Schneller: lydische II = Magie/Flug)', pedal=[0], lage=2, zwilling=['5>#5', '9>b9'])
H('sternenkette', 'Sternenkette', 'W03', 0.40, 0.16, 'X', 'chromatisch-mediantisch', 'Großterz-Medianten über Pedal',
  '0:M@8 8:M/0@8 4:M/0@8 0:add9@8', 'Zeitlupe, Wunder', ['harfe_triolen', 'atem'], 'T_spieluhr_nacht', 'B', 2, 'A',
  'C – A♭ – E über C-Pedal: der hexatonische Kreis der Dur-Dreiklänge; E-Dur über C klingt wie Cmaj7(♯5).',
  'K27 (Q2 S. 186)', pedal=[0], lage=2)

# ---------------------------------------------------------------- W04 Schneefeld im Mondlicht
H('funkelnder_stern', 'Funkelnder Stern', 'W04', 0.58, 0.07, 'X', 'diatonisch', 'Dur mit gemeinsamtönigem °7',
  '0:M@4 0:o7@4 0:M@4 0:add9@4', 'Funkeln, Spieluhr-Zwinkern', ['spieluhr_8', 'schneetupfer'], 'T_spieluhr_nacht', 'A', 1, 'A',
  'Gemeinsamtöniger vollverminderter Septakkord (funktional ♯ii°7, kanonisch C°7 über C): C bleibt liegen, Terz und Quinte sinken um einen Halbton, die Sexte A tritt hinzu – ein kurzes Funkeln.',
  'K29', pedal=[0], lage=3, zwilling=['5>b5', '9>b9'])
H('schneefeld', 'Schneefeld', 'W04', 0.66, 0.04, 'XA', 'diatonisch', 'pentatonisch-offen über Pedal',
  '0:sus2@8 0:add9@8 5:sus2/0@8 0:69@8', 'Weite, Neuschnee, Morgen', ['atem', 'pastoral_bass'], 'T_schneestille', 'A', 2, 'A',
  'Terz kommt spät und mit None und Sexte; weite Lage empfohlen (Copland-Prinzip).',
  'K3/K7 (Q16 Copland: leere Quarten/Quinten)', pedal=[0], lage=2, vtyp='offen', zwilling=['9>b9', '5>b5'])
H('aufziehende_spieluhr', 'Aufziehende Spieluhr', 'W04', 0.62, 0.17, 'X', 'diatonisch', 'Dur, chromatische Linie 5–♯5–6–♭7',
  '0:M@4 0:aug@4 0:M6@4 0:7@4 5:M@8 5:m@8', 'Neugier, Erwartung, Märchenbeginn', ['spieluhr_8', 'celesta_16'], 'T_spieluhr_nacht', 'A', 1, 'A',
  'Die Quinte steigt chromatisch (G–G♯–A–B♭) bis zur Dominantwirkung auf IV; danach Moll-Plagal.',
  'K33, K10', lage=2, zwilling=['5>b5', '3>b3'])
H('schneekugel', 'Schneekugel', 'W04', 0.60, 0.15, 'X', 'diatonisch', 'Dur mit chromatisch fallendem Bass',
  '0:add9@4 9:m@4 8:M@4 7:sus4@4', 'Schütteln, Staunen, Wirbel', ['spieluhr_5achtel', 'welle_8'], 'T_spieluhr_nacht', 'A', 2, 'D',
  'Bass C–A–A♭–G: vi und ♭VI teilen C und E/E♭-Spannung; Quartvorhalt auf V hält offen.', 'K13, eigene Ableitung', lage=2)

# ---------------------------------------------------------------- W05 Kerzenlicht
H('kerzenlicht', 'Kerzenlicht', 'W05', 0.84, 0.04, 'X', 'diatonisch', 'Dur-Tonika mit Farbstimme 7–6–9 über Pedal',
  '0:maj7@8 0:M6@8 0:add9@8 5:maj9/0@8', 'Geborgenheit, Kerzenflackern', ['atem', 'klavier_arpeggio'], 'T_kerzenlicht', 'A', 1, 'A',
  'Die Farbe wandert von der großen Septime über die Sexte zur None; E und G klingen durchgehend, das Pedal C bleibt; Fmaj9/C als warme Öffnung.',
  'K1, K2', pedal=[0], lage=1, zwilling=['5>#5', '9>b9'])
H('stilles_zuhause', 'Stilles Zuhause', 'W05', 0.78, 0.12, 'XA', 'diatonisch', 'Pedal mit rotierender Oberharmonie',
  '0:M@4 5:M/0@4 2:m7/0@4 10:M/0@4 5:m/0@4 0:add9@4', 'Geborgenheit mit Farbwechsel', ['atmender_bass', 'welle_8'], 'T_kerzenlicht', 'A', 1, 'A',
  'Grundton liegt, darüber F – Dm7 – B♭ – Fm: Farbe wechselt, Halt bleibt.', 'K8', pedal=[0], lage=1, zwilling=['5>#5', '9>b9'])
H('amen_heimat', 'Amen-Heimat', 'W05', 0.92, 0.09, 'XA', 'diatonisch', 'plagal mit Sexten und Nonen',
  '0:M6@8 5:add9/0@8 0:M@8 5:M6@4 0:M@4', 'Heimat, Ruhe, Dank', ['kirchen_puls', 'atem'], 'T_kerzenlicht', 'A', 2, 'A',
  'Rein plagal (I–IV–I), Farbe durch Sexte und None.', 'K9 (Q1 Lehman: Plagalschluss)', lage=1, zwilling=['5>#5', '9>b9'])
H('moll_plagal_seufzer', 'Moll-Plagal-Seufzer', 'W05', 0.74, 0.07, 'X', 'diatonisch', 'gemischter Plagalschluss IV–iv–I',
  '0:add9@4 5:M@4 5:m@4 0:M@4', 'bittersüße Rührung', ['klavier_arpeggio', 'atem'], 'T_kerzenlicht', 'A', 1, 'B',
  'Innenstimme 6–♭6–5 (A–A♭–G): Erhebung mit Resignation.', 'K10/K11 (Q1 Lehman §1.3–1.6, Ex. 3)', lage=1, zwilling=['5>#5', '3>b3'])
H('kirchenlicht', 'Kirchenlicht', 'W05', 0.80, 0.20, 'X', 'diatonisch', 'Choralkadenz mit iv⁶',
  '0:M@4 5:m/8@4 0:M/7@4 7:7@4', 'Kirche, Andacht, Versöhnung', ['kirchen_puls', 'atem'], 'T_hymnus', 'A', 1, 'A',
  'I – iv⁶ (Fm/A♭) – I⁶₄ – V⁷, Auflösung beim Wiederbeginn: Kirchen-Nostalgie im Carol-Satz.', 'K15/K42 (Q8: Carols im Stil Alfred Burts)', lage=1, zwilling=['5>b5', '3>b3'])

# ---------------------------------------------------------------- W06 Kaminzimmer
H('kaminzimmer_kreis', 'Kaminzimmer-Kreis', 'W06', 0.90, 0.25, 'X', 'diatonisch', 'Tin-Pan-Alley-Turnaround I–VI⁷–ii⁷–V⁷',
  '0:maj7@4 9:7@4 2:m7@4 7:7@4', 'Kaminzimmer, gemütliche Erinnerung', ['klavier_arpeggio', 'atmender_bass'], 'T_kerzenlicht', 'A', 1, 'A',
  'Sekundärdominante A⁷ führt in den Quintfall; Standard-Weihnachtswärme ohne Melodiezitat.', 'K36 (Q2 Kap. 1: Popularmusik als Vorläufer)', lage=1, zwilling=['5>b5', '9>b9'])
H('tritonus_waerme', 'Tritonus-Wärme', 'W06', 0.96, 0.38, 'X', 'diatonisch', 'Tritonus-Substitution',
  '0:M@4 1:7@4 0:M@4 8:7@2 7:7@2', 'weiche Basschromatik, Augenzwinkern', ['atmender_bass', 'tuba_tapsen'], 'T_familien_scherzo', 'B', 2, 'A',
  'D♭⁷ als Tritonus-Vertreter der Dominante; A♭⁷ gleitet chromatisch nach G⁷.', 'K39', lage=1)

# ---------------------------------------------------------------- W07 Wintermärchen
H('wintermaerchen', 'Wintermärchen', 'W07', 0.18, 0.30, 'X', 'diatonisch', 'harmonisch Moll (Märchenmoll)',
  '0:m@4 3:M@4 8:M@4 7:M@4', 'Märchen, Geheimnis, Erzählung', ['walzer_zyklus', 'pizz_schleichen'], 'T_spukhaus', 'A', 1, 'A',
  'i–♭III–♭VI–V: Moll mit Dur-Dominante als klassischer Erzählton.', 'K20 + eigene Analyse', lage=0)
H('eulenruf', 'Eulenruf', 'W07', 0.12, 0.24, 'X', 'chromatisch-mediantisch', 'hexatonischer Pol über Moll',
  '0:m@4 4:M@4 0:m@4 8:M@4', 'Geheimnis, Waldnacht', ['atem', 'stille_glocke'], 'T_spukhaus', 'A', 1, 'B',
  'c-Moll ↔ E-Dur (hexatonischer Pol), dann A♭: unheimlich, aber nicht bedrohlich.', 'Q4 (Murphy 2014: hexatonischer Pol)', lage=0)
H('nordlicht', 'Nordlicht', 'W07', 0.24, 0.38, 'X', 'chromatisch-mediantisch', 'Moll-Medianten mit gemeinsamem Ton',
  '0:m@4 8:m@4 0:m@4 3:m@4', 'kaltes Leuchten, fremde Schönheit', ['harfe_triolen', 'spieluhr_5achtel'], 'T_spukhaus', 'B', 2, 'B',
  'c-Moll → a♭-Moll (Tarnhelm-Klasse) → c-Moll → e♭-Moll: Glanz mit Schatten.', 'Q4 (Tarnhelm via Murphy/Bribitzer-Stull)', lage=1)

# ---------------------------------------------------------------- W08 Spukhaus
H('schleichende_celesta', 'Schleichende Celesta', 'W08', 0.26, 0.46, 'X', 'diatonisch', 'Moll-Klischee mit Kadenz',
  '0:m@2 0:mMaj7@2 0:m7@2 0:m6@2 8:M@4 7:7@4', 'Spuk mit Augenzwinkern', ['pizz_schleichen', 'celesta_16'], 'T_spukhaus', 'A', 1, 'A',
  'Schnelle Klischee-Linie, dann ♭VI–V⁷: das Haus knarrt, aber man lächelt.', 'K34; Q11 (The House: hohe Holzbläser, Celesta, Pizzicati)', lage=1)
H('einbrecher', 'Einbrecher-Schleichen', 'W08', 0.32, 0.54, 'X', 'diatonisch', 'harmonisch Moll mit ♭II',
  '0:m@2 2:ø7@2 7:7@2 0:m@2 8:M@2 1:M@2 7:7@4', 'listige Schurken, Spannung mit Humor', ['pizz_schleichen', 'tuba_tapsen'], 'T_spukhaus', 'A', 1, 'A',
  'Halbverminderte ii⁷ (Dø7) und neapolitanische ♭II vor V⁷: Schurken-Kadenz im Prokofjew-Sinn.',
  'Q8 (listiges Schurkenmotiv à la Peter und der Wolf), eigene Ableitung', lage=0)
H('knarrende_treppe', 'Knarrende Treppe', 'W08', 0.18, 0.54, 'X', 'diatonisch', 'Moll mit vollvermindertem Durchgang',
  '0:m@4 11:o7@2 0:m@2 6:o7@2 7:sus4@2 7:7@4', 'Vorsicht, Dunkelheit, Kinderangst', ['countdown', 'pizz_schleichen'], 'T_spukhaus', 'A', 2, 'D',
  'Zwei vollverminderte Septakkorde (B°7, F♯°7 – verschiedene Tonmengen) als Wackelstufen vor der Dominante.', 'K30-Prinzip in Moll', lage=0)

# ---------------------------------------------------------------- W09 Weihnachtszauber
H('schneekugel_walzer', 'Zauberwalzer', 'W09', 0.48, 0.34, 'X', 'diatonisch', 'Dur mit I–♭III–IV',
  '0:M@4 3:M@4 5:M@4 7:7@4', 'märchenhafter Ausflug, Tanz', ['walzer_zyklus', 'spieluhr_8'], 'T_walzerzauber', 'A', 1, 'A',
  'Die Mediante ♭III als Märchen-Ausflug, über IV und V⁷ zurück in die Heimat.', 'K25', lage=1, zwilling=['5>b5', '3>b3'])
H('glanzschleife', 'Glanzschleife', 'W09', 0.56, 0.44, 'X', 'chromatisch-mediantisch', 'maj7-Klänge in Medianten',
  '0:maj7@4 8:maj7@4 5:maj7@4 7:7sus4@4', 'Weihnachtszauber, Glanz', ['wiener_walzer_triolen', 'harfe_triolen'], 'T_walzerzauber', 'A', 1, 'D',
  'Drei große Septakkorde (C, A♭, F) teilen jeweils zwei Töne; 7sus4 auf V schwebt zurück.', 'K13/K23 erweitert', lage=1, zwilling=['5>#5', '9>b9'])
H('wunderwende', 'Wunderwende', 'W09', 0.46, 0.48, 'X', 'chromatisch-mediantisch', 'umgelenkte Kadenz (CMCR)',
  '0:M@4 2:m7@2 7:7@2 8:maj7@4 7:sus4@2 7:7@2', 'Weihnachtswunder: die Auflösung geht in die Ferne', ['wiener_walzer_triolen', 'harfe_triolen'], 'T_walzerzauber', 'B', 1, 'B',
  'ii⁷–V⁷ erwarten C, landen aber auf A♭maj7; danach V zurück. Tonartanker bleibt C.', 'K26 (Q1 Lehman §5–6, CMCR)', lage=1)
H('lichtwechsel', 'Lichtwechsel', 'W11', 0.76, 0.34, 'XA', 'chromatisch-mediantisch', 'Dur-Medianten III und VI',
  '0:M@4 4:M@4 0:M@4 9:M@4', '„Licht geht an“, Staunen', ['harfe_triolen', 'atem'], 'T_walzerzauber', 'A', 2, 'B',
  'Dur-III (E) und Dur-VI (A) als chromatische Medianten mit je einem gemeinsamen Ton.', 'K24 (Q2)', lage=2)

# ---------------------------------------------------------------- W10 Bittersüße Erinnerung
H('bittersuesser_stich', 'Bittersüßer Stich', 'W10', 0.58, 0.26, 'XA', 'diatonisch', 'III⁷–vi mit Moll-Plagal',
  '0:M@4 4:7@4 9:m@4 5:M@2 5:m@2', 'bittersüße Erinnerung', ['klavier_arpeggio', 'welle_8'], 'T_bittersuess', 'A', 1, 'A',
  'E⁷ führt nach a-Moll (Stich ins Herz), IV–iv führt zurück.', 'K37, K10', lage=1)
H('goldene_leinwand', 'Goldene Leinwand', 'W10', 0.70, 0.18, 'X', 'diatonisch', 'ii⁷–iiø⁷–V⁷(♭9)–I',
  '2:m7@4 2:ø7@4 7:7b9@4 0:maj9@4', 'Rückblick, nostalgische Rührung', ['klavier_arpeggio', 'atem_versetzt'], 'T_bittersuess', 'A', 1, 'B',
  'Dm⁷ trübt sich zu Dø⁷ (A→A♭), G⁷(♭9) behält A♭: retrospektive Kadenz.', 'K12 (Q1 Lehman §1.3)', lage=1)
H('standardbogen', 'Standardbogen', 'W10', 0.74, 0.30, 'X', 'diatonisch', 'Imaj⁷–I⁷–IVmaj⁷–iv⁶',
  '0:maj7@4 0:7@4 5:maj7@4 5:m6@4', 'Hoffnung kippt in Rührung', ['klavier_arpeggio', 'atmender_bass'], 'T_bittersuess', 'A', 2, 'A',
  'Septime sinkt (B→B♭), dann IV wird iv⁶: zwei einzelne Halbtonschritte tragen den Bogen.', 'K38', lage=1)
# ---------------------------------------------------------------- W11 Vorfreude
H('schritt_ins_licht', 'Schritt ins Licht', 'W11', 0.84, 0.48, 'X', 'diatonisch', 'steigender Bass mit ♯i°7',
  '0:M@4 1:o7@4 2:m7@4 7:7@4', 'Vorfreude, Aufbruch', ['tuba_tapsen', 'spieluhr_8'], 'T_familien_scherzo', 'A', 1, 'A',
  'C – C♯°7 – Dm⁷ – G⁷: der Bass steigt chromatisch, die Spannung wächst freundlich.', 'K31', lage=1)
H('tin_pan_waerme', 'Tin-Pan-Wärme', 'W11', 0.80, 0.40, 'X', 'diatonisch', 'IV–♯iv°7–I⁶₄–V⁷–I',
  '5:M@4 6:o7@4 0:M/7@4 7:7@2 0:M@2', 'Familienidylle, Weihnachtsstandard-Wärme', ['klavier_arpeggio', 'walzer_zyklus'], 'T_kerzenlicht', 'A', 1, 'A',
  'Vollverminderter Durchgang F♯°7 zwischen IV und I⁶₄ (Bass F–F♯–G).', 'K30', lage=1)
# ---------------------------------------------------------------- W12 Scherzo
H('familien_scherzo', 'Familien-Scherzo', 'W12', 0.72, 0.60, 'X', 'diatonisch', 'Dur mit stufigem Bass',
  '0:M@2 7:7/11@2 0:M@2 5:M/9@2 0:M/7@2 2:m7@2 7:7@4', 'Trubel, Hektik, Familienchaos', ['scherzo_holz', 'tuba_tapsen'], 'T_familien_scherzo', 'A', 1, 'A',
  'Bass C–B–C–A–G–D–G; schneller harmonischer Rhythmus für Staccato-Texturen.', 'Q8 (burleske Komödiensequenzen), eigene Ableitung', lage=1, zwilling=['5>b5', '3>b3'])
H('schelmenkadenz', 'Schelmenkadenz', 'W12', 0.66, 0.52, 'X', 'diatonisch', 'Dur mit chromatischen Dominanten',
  '0:M@2 8:7@2 7:7@2 0:M@2 4:7@2 9:m@2 2:7@2 7:7@2', 'Schalk, Mickey-Mousing', ['scherzo_holz', 'mickey_stich'], 'T_familien_scherzo', 'B', 2, 'D',
  'Sekundärdominanten (E⁷, D⁷) und ♭VI⁷ als chromatischer Weg zur V: Slapstick-Harmonik.', 'K39-Prinzip, eigene Ableitung', lage=1)

# ---------------------------------------------------------------- W13 Wintersturm
H('wintersturm', 'Wintersturm', 'W13', 0.10, 0.80, 'X', 'diatonisch', 'Moll mit absteigendem Bass und Dur-V',
  '0:m@2 10:M@2 8:M@2 7:M@2', 'Sturm, Gefahr', ['sturm_wirbel', 'lokomotive'], 'T_sturm', 'A', 1, 'A',
  'Absteigender Bass C–B♭–A♭–G mit Dur-Dominante: Sturz in den Sturm.', 'eigene Analyse', lage=-1)
H('eisige_jagd', 'Eisige Jagd', 'W13', 0.24, 0.90, 'X', 'modal', 'phrygisch',
  '0:m@2 1:M@2 10:m@2 8:M@2', 'Verfolgung über das Eis', ['sturm_wirbel', 'trommel_abenteuer'], 'T_sturm', 'A', 2, 'D',
  'Phrygische ♭II, ♭vii und ♭VI um die Tonika: dunkle Gefahr ohne Dominantauflösung.', 'eigene Ableitung', lage=-1)
H('frostklirren', 'Frostklirren', 'W13', 0.04, 0.70, 'X', 'chromatisch-dissonant', 'Tritonus- und ♭II-Klänge über Pedal',
  '0:m@4 6:M/0@4 0:m@4 1:M/0@4', 'eisige Bedrohung', ['sturm_wirbel', 'stille_glocke'], 'T_sturm', 'B', 2, 'B',
  'F♯-Dur über C-Pedal (Tritonus zum Bass) und D♭/C: das Eis klirrt.', 'Q4 (Murphy 2006: Dur-Tritonus-Beziehung), eigene Ableitung',
  pedal=[0], lage=0)

# ---------------------------------------------------------------- W14 Abenteuer
H('lokomotive_nacht', 'Nachtzug', 'W14', 0.30, 0.66, 'X', 'modal', 'äolisch über Pedal',
  '0:m@4 5:m/0@4 8:M/0@4 10:M/0@4', 'Reise ins Ungewisse, Abenteuer bei Nacht', ['lokomotive', 'schellen_achtel'], 'T_sturm', 'A', 1, 'A',
  'Pedal C trägt i–iv–♭VI–♭VII: die Bewegung kommt aus dem Ostinato, nicht aus der Harmonik.', 'Q19 (Polar Express: Glocken über tiefem Ostinato [FAN])', pedal=[0], lage=0)
H('kindliches_abenteuer', 'Kindliches Abenteuer', 'W14', 0.42, 0.74, 'X', 'modal', 'mixolydisch mit ♭III',
  '0:M@2 3:M@2 10:M@2 5:M@2', 'Mut, Streich, Abenteuer', ['schlitten_galopp', 'trommel_abenteuer'], 'T_familien_scherzo', 'A', 1, 'A',
  'Dur-Tonika mit ♭III und ♭VII: kecke modale Abenteuerfarbe.', 'K25/K18', lage=0)
# ---------------------------------------------------------------- W15 Wunder und Wende
H('dominantpedal_wunder', 'Wunder über der Dominante', 'W15', 0.50, 0.80, 'X', 'diatonisch', 'Dominantpedal mit wechselnden Oberklängen',
  '7:M@4 8:M/7@4 5:M/7@2 0:M/7@2 7:7@4', 'Aufbau, offenes Ziel, Erwartung', ['festliche_steigerung', 'schellen_festlich'], 'T_hymnus', 'A', 1, 'B',
  'G liegt im Bass, oben A♭ – F – C: Spannung baut sich auf, die Tonika erscheint nur über der Dominante.', 'K44 (Q1 Lehman §2.3)', pedal=[7], lage=1)
H('rettung', 'Rettung', 'W15', 0.64, 0.86, 'X', 'hybrid', 'Moll → Dur über Mediante',
  '0:m@4 8:M@4 10:M@4 0:M@4', 'Rettung in letzter Sekunde', ['festliche_steigerung', 'heroischer_auftakt'], 'T_hymnus', 'A', 1, 'A',
  'Äolischer Anlauf ♭VI–♭VII endet in Dur statt Moll: der Umschwung.', 'K21/K17', lage=1)
H('sternenwunder', 'Sternenwunder', 'W15', 0.70, 0.92, 'X', 'chromatisch-mediantisch', 'Dur-Medianten im Tutti',
  '0:M@4 4:M@4 8:M@4 10:M@2 7:7@2', 'Weihnachtswunder, Überwältigung', ['schellen_festlich', 'festliche_steigerung'], 'T_hymnus', 'B', 2, 'B',
  'Dur-Dreiklänge im Großterzabstand (C–E–A♭), dann ♭VII–V⁷ zurück: Triadenchromatik als Staunen.', 'K24/K27 (Q2 S. 167)', lage=2)

# ---------------------------------------------------------------- W16 Heimkehr
H('heimkehr', 'Heimkehr', 'W16', 0.68, 0.66, 'XA', 'diatonisch', 'Choralbogen mit Moll-Plagal',
  '0:add9@4 4:m/11@4 9:m@4 5:M@2 5:m@2 0:M/7@4 7:sus4@2 7:7@2 0:M@8', 'emotionale Heimkehr', ['kirchen_puls', 'klavier_arpeggio'], 'T_hymnus', 'A', 1, 'A',
  'Stufiger Bass C–B–A–F, Moll-Plagal, Kadenz mit Vorhalt: Rührung, die sich auflöst.', 'K11, K42', lage=1)
H('hymnenbass', 'Hymnenbass', 'W16', 0.76, 0.74, 'XA', 'diatonisch', 'Hymnen-/Romanesca-Bass',
  '0:M@2 7:M/11@2 9:m@2 4:m/7@2 5:M@2 0:M/4@2 2:m@2 7:M@2', 'Gemeinschaft, Feier', ['kirchen_puls', 'feierliches_ostinato'], 'T_hymnus', 'A', 1, 'B',
  'I–V⁶–vi–iii⁶–IV–I⁶–ii–V: stufig fallender Bass, Hymnen-Gemeinschaft.', 'K41 (Hymnen-/Romanesca-Modell, Sánchez-Kisielewska via Bericht)', lage=1, zwilling=['5>b5', '3>b3'])
# ---------------------------------------------------------------- W17 Festlichkeit
H('festliche_ankunft', 'Festliche Ankunft', 'W17', 0.86, 0.92, 'X', 'modal', 'I–♭VI–♭VII–I mit plagaler Bestätigung',
  '0:M@4 8:M@2 10:M@2 0:M@4 5:m/0@4', 'Festlichkeit, Triumph', ['schellen_festlich', 'heroischer_auftakt'], 'T_hymnus', 'A', 1, 'A',
  '♭VI–♭VII–I ohne Leitton, am Ende Moll-Plagal über Pedal-Bass.', 'K13/K17', lage=2)
H('carol_tutti', 'Carol-Tutti', 'W17', 0.92, 0.76, 'X', 'diatonisch', 'Choral-Ganzschluss',
  '0:M@4 5:M/9@2 7:M/11@2 0:M@2 9:m@2 2:m7@2 7:7@2', 'Carol, Gemeinschaft, Kirche', ['kirchen_puls', 'schellen_achtel'], 'T_hymnus', 'A', 1, 'A',
  'Choralsatz mit Bass C–A–B–C, dann Rückführung über vi–ii⁷–V⁷ zum Ganzschluss.', 'K42 (Q8: Carol-Stil)', lage=2, zwilling=['5>#5', '3>b3'])
H('glockenjubel', 'Glockenjubel', 'W17', 0.96, 0.94, 'X', 'diatonisch', 'Dur mit chromatischer Quintlinie im Tutti',
  '0:M@2 0:aug@2 0:M6@2 0:7@2 5:M@2 6:o7@2 0:M/7@2 7:7@2', 'Jubel, Glocken, Finale', ['schellen_festlich', 'kirchen_puls'], 'T_hymnus', 'A', 2, 'A',
  'Quinte steigt G–G♯–A–B♭ zur IV, ♯iv°7 führt zum Kadenz-Quartsextakkord.', 'K33 + K30', lage=2)
