"""Harmonische Modelle (Forschungsformat, Phase 2).
Akkord-Token: Grundton:Qualität[/Bass]@Viertel  |  CL[Tonklassen]@Viertel  |  POLY[r:q+r:q]@Viertel
Alle Offsets relativ zum Tonzentrum 0. Takt 4/4. Pedal = gehaltene Tonklassen über die ganze Periode.
"""

REGIONS = {
    'L01': ('Verlorene Hallen', 0.10, 0.07, 'Trauer, Ruinen, dunkle Stille, Einsamkeit'),
    'L02': ('Fremder Wald', 0.33, 0.10, 'Mystik, Fremdheit, alte Magie'),
    'L03': ('Mythos-Schwebe', 0.50, 0.08, 'Geheimnis, Archaik, harmonische Schwebe'),
    'L04': ('Elbenwehmut', 0.65, 0.10, 'Sehnsucht, Abschied, geheimnisvolle Schönheit'),
    'L05': ('Herdfeuer', 0.88, 0.09, 'Heimat, Geborgenheit, Nostalgie'),
    'L06': ('Lauernde Schatten', 0.16, 0.33, 'unterschwellige Bedrohung, Beklemmung, Verführung'),
    'L07': ('Würde und Klage', 0.36, 0.32, 'Trauer, archaische Melancholie, Würde'),
    'L08': ('Weite Lande', 0.60, 0.32, 'Reise, Natur, Sehnsucht, Erhabenheit'),
    'L09': ('Aufbruch', 0.84, 0.38, 'Zuversicht, Wanderschaft, Hymne'),
    'L10': ('Abgrund', 0.18, 0.56, 'Bedrohung, Tiefe, Fremdheit in Bewegung'),
    'L11': ('Entschlossenheit', 0.52, 0.56, 'Mobilisierung, Opferbereitschaft, Trotz'),
    'L12': ('Heroische Entwicklung', 0.74, 0.66, 'Heroik, Wende zum Licht, Gemeinschaft'),
    'L13': ('Maschine', 0.07, 0.82, 'Industrie, Krieg, mechanische Gewalt'),
    'L14': ('Übermacht', 0.26, 0.88, 'Zerstörung, Verzweiflung, Belagerung'),
    'L15': ('Konflikt', 0.52, 0.85, 'Konflikt, Opfer, dramatische Spannung'),
    'L16': ('Triumph', 0.88, 0.88, 'Triumph, monumentale Erhabenheit'),
}

M = []


def H(key, name, region, x, y, system, modus, seq, ausdruck, rhythmen, profil, stufe, sich, begr, quelle,
      pedal=None, lage=0, vtyp='eng', additiv=None, hinweis='', sequenz=False):
    M.append(dict(key=key, name=name, region=region, x=x, y=y, system=system, modus=modus, seq=seq,
                  ausdruck=ausdruck, rhythmen=rhythmen, profil=profil, stufe=stufe, sicherheit=sich,
                  begruendung=begr, quelle=quelle, pedal=pedal, lage=lage, vtyp=vtyp, additiv=additiv,
                  hinweis=hinweis, sequenz=sequenz))

# ---------------- L01 Verlorene Hallen -----------------
H('versunkene_halle', 'Versunkene Halle', 'L01', 0.08, 0.04, 'modal', 'äolisch über Bordun',
  '0:5@8 0:m@8 8:M/0@8 0:m@8', 'Trauer, verlorene Welt', ['atem', 'bass_lang', 'stoerung'], 'T_still', 'A', 'A',
  'Terzloser Beginn, Terz tritt erst im 2. Feld ein; ♭VI über Pedal reibt mit der gehaltenen Quinte (Halbton A♭–G).',
  'Q2 (offene Harmonien, Moria), Q6 (Pedalstatik)', pedal=[0, 7], lage=-3)
H('aschenatem', 'Aschenatem', 'L01', 0.04, 0.08, 'modal', 'phrygisch über Pedal',
  '0:m@8 1:M/0@8 0:m@8 10:m/0@8', 'Unheil in Ruhe, Leere', ['atem', 'bass_lang'], 'T_still', 'A', 'A',
  'Phrygische ♭II über Tonika-Pedal: große Septime zum Bass als dunkle, aber leise Farbe.',
  'Q4 (secundal/close-spaced harmonies als Bedrohungsfarbe), eigene Analyse', pedal=[0], lage=-4)
H('leere_ebene', 'Leere Ebene', 'L01', 0.16, 0.02, 'modal', 'offen (Grundton-Zentrum ohne feste Terz)',
  '0:5@8 0:sus2@8 0:5@8 0:madd9@8', 'Einsamkeit, Weite ohne Trost', ['atem', 'bass_lang', 'glocken'], 'T_still', 'A', 'D',
  'Nahezu statisch, aber jede 2 Takte ändert sich eine Farbstimme (None kommt, geht, Moll-Terz erscheint zuletzt).',
  'Q2 (open fourths and fifths)', pedal=[0], lage=-2)
H('tarnhelm_daemmer', 'Tarnhelm-Dämmer', 'L01', 0.14, 0.13, 'chromatisch-mediantisch', 'Moll-Moll-Großterzbeziehung',
  '0:m@8 8:m@8 0:m@8 4:m@8', 'Unheimlichkeit, Fluch', ['atem', 'stoerung'], 'T_mystisch', 'A', 'B',
  'Zwei Moll-Dreiklänge im Großterzabstand teilen einen Ton; zwei Stimmen bewegen sich im Halbton.',
  'Q5 Kap. 6, Q8, Q11 (Tarnhelm-Klasse)', lage=-2)
H('grabgesang', 'Grabgesang', 'L01', 0.22, 0.09, 'modal', 'äolisch mit Moll-v',
  '0:m@8 7:m@8 8:M@8 3:M/7@4 7:m@4', 'Trauer, Abschied von Toten', ['atem', 'bass_wandernd', 'prozession'], 'T_lyrisch', 'A', 'A',
  'Moll-v statt Dominante vermeidet Leitton (archaisch); E♭/G hält den Bass auf G.',
  'Q1 (Menschen = äolisch/dorisch)', lage=-2)
H('verlassene_kapelle', 'Verlassene Kapelle', 'L01', 0.27, 0.05, 'diatonisch', 'natürliches Moll',
  '0:m@8 5:m@8 10:M@8 3:M@8', 'Melancholie, Erinnerung an Größe', ['atem', 'hymnenpuls'], 'T_lyrisch', 'A', 'A',
  'Rein diatonisch und dunkel: zeigt, dass Diatonik nicht automatisch hell ist (X-Achse entkoppelt).',
  'eigene Analyse; Q1', lage=-1)
H('sumpflicht', 'Sumpflicht', 'L01', 0.20, 0.17, 'chromatisch-mediantisch', 'Tritonus-Achse, terzlos',
  '0:sus2@8 6:sus2@8 0:sus2@8 9:sus2@8', 'Verlorene Seelen, Irrlichter', ['atem', 'harfe_sparsam'], 'T_mystisch', 'B', 'D',
  'Terzlose Klänge im Tritonus- und Kleinterzabstand: unbestimmt, gespenstisch, ohne Dissonanzschärfe.',
  'freie Ableitung aus Q1 (Kleinterz-Achsen) und Q2 (offene Klänge)', lage=0)

# ---------------- L02 Fremder Wald -----------------
H('kleinterz_rotation', 'Kleinterz-Rotation', 'L02', 0.32, 0.12, 'chromatisch-mediantisch', 'Kleinterzzyklus (oktatonisch nah)',
  '0:m@8 9:m@8 6:m@8 3:m@8', 'Mystik, Fremdheit', ['atem', 'hemiole3'], 'T_mystisch', 'A', 'B',
  'Moll-Dreiklänge im Kleinterzabstand abwärts; je Wechsel ein gemeinsamer Ton.', 'Q1 (Lothlórien-Kleinterzen)', lage=0)
H('hijaz_bordun', 'Hijaz-Bordun', 'L02', 0.36, 0.05, 'modal', 'Hijaz (1 ♭2 3 4 5 ♭6 ♭7)',
  '0:M@8 1:M/0@4 0:M@4 10:m/0@8 0:M@8', 'alte Fremde, entrückte Trauer', ['atem', 'bass_lang', 'harfe_sparsam'], 'T_mystisch', 'A', 'B',
  'Dur-Tonika mit ♭II und ♭vii über Quint-Bordun; die Farbe entsteht durch die übermäßige Sekunde ♭2–3.',
  'Q2 (FOTR CR D3/T2: adaptiertes Maqam Hijaz über Bordun)', pedal=[0, 7], lage=0)
H('hexatonischer_zyklus', 'Hexatonischer Zyklus', 'L02', 0.42, 0.18, 'chromatisch-mediantisch', 'hexatonisch (Neo-Riemann L/P)',
  '0:m@4 8:M@4 8:m@4 4:M@4 4:m@4 0:M@4', 'Verzauberung, Zwielicht', ['welle_8', 'atem'], 'T_mystisch', 'A', 'B',
  'Vollständiger hexatonischer Zyklus; jeder Schritt bewegt genau eine Stimme um einen Halbton.',
  'Q6 (Pantriadik/Wunder), Neo-Riemann-Analyse (eigene)', lage=1)
H('quartenturm', 'Quartenturm', 'L02', 0.40, 0.07, 'modal', 'quartal über Pedal',
  '0:7sus4@8 7:7sus4/0@8 2:7sus4/0@8 7:7sus4/0@8', 'archaische Magie, Stein', ['atem', 'glocken'], 'T_still', 'A', 'D',
  'Reine Quartenstapel wandern über Pedal; keine Terzen, keine Leittöne.', 'Q2 (offene Quarten/Quinten), freie Ableitung',
  pedal=[0], lage=0, vtyp='quartal')
H('moos_und_stein', 'Moos und Stein', 'L02', 0.30, 0.21, 'diatonisch', 'äolisch mit Farbtönen',
  '0:madd9@8 10:sus2@8 8:maj7@8 10:sus2@8', 'Natur in Dunkelheit, alter Wald', ['welle_8', 'harfe_sparsam'], 'T_mystisch', 'A', 'D',
  'Diatonische Stufen mit Nonen/Septimen; Sus-Klang auf ♭VII hält die Mehrdeutigkeit.', 'eigene Ableitung', lage=1)

# ---------------- L03 Mythos-Schwebe -----------------
H('terzlose_schwebe', 'Terzlose Schwebe', 'L03', 0.48, 0.04, 'modal', 'mixolydisch/dorisch offen',
  '0:sus2@8 5:sus2/0@8 10:sus2/0@8 0:sus4@4 0:5@4', 'neutrales Mythos, Erwartung', ['atem', 'bass_lang'], 'T_still', 'A', 'A',
  'Nur Sekund-/Quartklänge über Pedal; die fehlende Terz lässt Dur und Moll offen.', 'Q2 (offene Harmonien)', pedal=[0], lage=1)
H('necker_wuerfel', 'Necker-Würfel', 'L03', 0.52, 0.12, 'diatonisch', 'ionisch/äolisch mehrdeutig über Bass E',
  '0:M/4@8 4:m@8 0:M/4@8 9:m/4@8', 'Ambivalenz, Schwebe', ['atem', 'welle_8'], 'T_lyrisch', 'A', 'B',
  'Bass bleibt auf der 3. Stufe; Oberstimme wechselt die Deutung (L-Schritt), ohne dass der Bass etwas bestätigt.',
  'Q1 (Fig. 10, Necker-Würfel)', pedal=[4], lage=1)
H('nebelmediante', 'Nebelmediante', 'L03', 0.46, 0.15, 'chromatisch-mediantisch', 'Großterz-Medianten, terzlos',
  '0:sus2@8 8:sus2@8 0:sus2@8 4:sus2@8', 'Geheimnis zwischen Hell und Dunkel', ['atem', 'harfe_sparsam'], 'T_mystisch', 'A', 'D',
  'Mediantenbewegung ohne Terzen: weder Elben-Glanz noch Tarnhelm-Schatten – reine Farbe.', 'freie Ableitung aus Q1/Q6', lage=1)

# ---------------- L04 Elbenwehmut -----------------
H('ferne_mediante', 'Ferne Mediante', 'L04', 0.66, 0.14, 'chromatisch-mediantisch', 'Großterz-Oszillation (Dur)',
  '0:M@8 4:M@8 0:M@8 8:M@8', 'Elbenwunder, Ferne', ['welle_8', 'atem'], 'T_lyrisch', 'A', 'B',
  'Dur-Dreiklänge im Großterzabstand, gemeinsamer Ton, zwei Halbtonbewegungen.', 'Q1 (Fig. 7, Bruchtal F↔A)', lage=2)
H('sternenlicht', 'Sternenlicht über Ruinen', 'L04', 0.60, 0.08, 'chromatisch-mediantisch', 'Dur-Septimenklänge mit Medianten',
  '0:maj7@8 4:M@8 0:maj7@8 8:maj7/0@8', 'geheimnisvolle Schönheit', ['welle_tri', 'atem'], 'T_lyrisch', 'B', 'D',
  'maj7-Klang enthält bereits die Töne der Oberterz-Mediante; der Wechsel klingt wie Lichtbrechung.', 'freie Ableitung', lage=2)
H('abschiedsglanz', 'Abschiedsglanz', 'L04', 0.72, 0.16, 'modal', 'mixolydisch-♭6 (I–♭VII–iiø7–I)',
  '0:M@8 10:M@4 2:ø7@4 0:M@16', 'Abschied, Transzendenz', ['atem', 'welle_8'], 'T_lyrisch', 'A', 'B',
  'Halbverminderter Septakkord auf der II (Moll-Plagal-Farbe) vor langer Tonika.',
  'Q6 Afterword (Fig. A.1: I–♭VII–iiø7–I)', lage=2)
H('wehmuetiger_abstieg', 'Wehmütiger Abstieg', 'L04', 0.64, 0.22, 'diatonisch', 'ionisch mit Moll-Plagal',
  '0:add9@8 4:m/11@8 9:m@8 5:M@4 5:m@4', 'Sehnsucht, Rückblick', ['welle_8', 'bass_wandernd'], 'T_lyrisch', 'A', 'A',
  'Bass steigt stufig ab (C–B–A–F), am Ende wird die IV zur iv getrübt.', 'Q6 (Moll-Plagal = bittersüß)', lage=1)
H('lydische_lichtung', 'Lydische Lichtung', 'L04', 0.70, 0.05, 'modal', 'lydisch über Pedal',
  '0:M@8 2:M/0@8 0:maj7@8 2:M/0@8', 'Staunen, Reinheit', ['atem', 'harfe_sparsam'], 'T_still', 'A', 'D',
  'Dur-II über Tonika-Pedal (♯4) als schwebende Aufhellung; maj7 verbindet die beiden Klänge.', 'freie Ableitung', pedal=[0], lage=3)
H('mondlicht_pedal', 'Mondlicht-Pedal', 'L04', 0.58, 0.03, 'diatonisch', 'ionisch über Pedal (Oberstruktur wandert)',
  '0:sus2@8 4:m/0@8 9:m/0@8 5:M/0@8', 'stille Ambivalenz, Nacht', ['atem', 'bass_lang'], 'T_still', 'A', 'A',
  'Oberstruktur wandert über unverändertem Pedal; jede Stufe ändert ein bis zwei Töne.', 'Q2/Q4 (Pedalbehandlung)', pedal=[0], lage=1)

# ---------------- L05 Herdfeuer -----------------
H('herdfeuer', 'Herdfeuer-Bordun', 'L05', 0.90, 0.05, 'diatonisch', 'ionisch über Quint-Bordun',
  '0:M@8 5:M/0@4 0:M@4 0:add9@8 7:sus4/0@4 7:M/0@4', 'Heimat, Geborgenheit', ['musette', 'atem', 'herzschlag'], 'T_pastoral', 'A', 'B',
  'Diatonik über Bordun; Bewegung entsteht über Farbstimmen (None, Quartvorhalt).', 'Q1 (Hobbits = diatonisch), Q2 (Bordun, offene Quinten)',
  pedal=[0, 7], lage=2)
H('pentatonische_weide', 'Pentatonische Weide', 'L05', 0.84, 0.12, 'diatonisch', 'pentatonisch (C D E G A)',
  '0:add9@8 9:m7@8 2:7sus4@8 0:add9@8', 'Natur, Unbeschwertheit', ['welle_8', 'pastorale_128'], 'T_pastoral', 'A', 'A',
  'Alle Klänge aus derselben Pentatonik: keine Halbtonreibung, maximale Ruhe.', 'Q2 (Instrumente/Volksmusik), eigene Analyse', lage=2)
H('erinnerungsdaemmerung', 'Erinnerungsdämmerung', 'L05', 0.76, 0.07, 'diatonisch', 'ionisch mit Moll-Plagal über Pedal',
  '0:M@8 5:M/0@4 5:m/0@4 0:M@8 0:add9@8', 'Nostalgie', ['atem', 'lyrisch_begl'], 'T_lyrisch', 'A', 'B',
  'Nur die Terz der IV sinkt (A→A♭); der Rest bleibt liegen.', 'Q6 (Moll-Plagal)', pedal=[0], lage=1)
H('hobbit_pastorale', 'Hobbit-Pastorale', 'L05', 0.92, 0.20, 'diatonisch', 'ionisch, stufiger Bass',
  '0:M@4 7:M/11@4 9:m@4 5:M@4 0:M/7@4 2:m7@2 7:M@2', 'Alltag, Wärme, Gemeinschaft', ['dorfschritt', 'pastorale_128'], 'T_pastoral', 'A', 'A',
  'Bass schreitet stufig abwärts (C–B–A–F–G–D–G), Oberstimmen bleiben eng.', 'Q1, eigene Analyse', lage=2)
H('kaminglut', 'Kaminglut', 'L05', 0.96, 0.02, 'diatonisch', 'ionisch über Pedal',
  '0:M6@8 5:add9/0@8', 'tiefe Geborgenheit, Schlaf', ['atem', 'bass_lang'], 'T_still', 'A', 'D',
  'Zwei Klänge mit drei gemeinsamen Tönen (C, A und G/E-Austausch); minimale Bewegung.', 'freie Ableitung', pedal=[0], lage=2)

# ---------------- L06 Lauernde Schatten -----------------
H('halbton_sog', 'Halbton-Sog', 'L06', 0.14, 0.24, 'chromatisch-dissonant', 'chromatisch über Pedal',
  '0:m@8 11:m/0@4 0:m@4 1:m/0@8 0:m@8', 'Verführung, Last', ['atem', 'luecke'], 'T_mystisch', 'A', 'B',
  'Moll-Dreiklänge im Halbtonabstand über gehaltenem Grundton.', 'Q5 Kap. 1 (Ring-Thema: Moll-Dreiklänge im Halbtonabstand)', pedal=[0], lage=-1)
H('schattenplagal', 'Schattenplagal', 'L06', 0.20, 0.34, 'modal', 'äolisch, Moll-Plagal',
  '5:madd9/0@8 0:m@8', 'lauernde Gefahr', ['luecke', 'stoerung'], 'T_schwer', 'A', 'A',
  'iv(add9) über Tonika-Pedal; die None reibt an der Moll-Terz der Tonika.', 'Q9 [FAN] (Moll-add9, Moll-Plagal)', pedal=[0], lage=-1)
H('chromatische_innenstimme', 'Chromatische Innenstimme', 'L06', 0.26, 0.30, 'diatonisch', 'harmonisch/melodisch Moll',
  '0:m@4 0:mMaj7@4 0:m7@4 0:m6@4', 'schleichende Unruhe, Grübeln', ['lyrisch_begl', 'luecke'], 'T_lyrisch', 'A', 'D',
  'Eine Innenstimme sinkt chromatisch (C–B–B♭–A), Grundklang bleibt.', 'freie Ableitung (Stimmführungsmodell)', lage=0)
H('ringgeister_sekunden', 'Ringgeister-Sekunden', 'L06', 0.08, 0.40, 'modal', 'äolisch mit Sekundklängen',
  '0:madd9@4 5:madd9@4 0:madd9@4 1:sus2@4', 'nächtliche Bedrohung', ['luecke', 'stoerung'], 'T_schwer', 'A', 'B',
  'Enge Sekundklänge (Ganzton- und Halbtonreibungen) im Chorsatz.', 'Q4 (close-spaced/secundal harmonies), Q9 [FAN]', lage=-1)
H('verminderte_schlinge', 'Verminderte Schlinge', 'L06', 0.22, 0.44, 'diatonisch', 'harmonisch Moll',
  '0:m@4 11:o7@4 0:m@2 2:ø7@2 7:M@4', 'Bedrängnis, Falle', ['luecke', 'trauermarsch'], 'T_schwer', 'A', 'D',
  'Vollverminderter VII⁷ und halbverminderter II⁷ als tonale Spannung; klare Unterscheidung o7/ø7.', 'freie Ableitung', lage=0)

# ---------------- L07 Würde und Klage -----------------
H('edle_trauer', 'Edle Trauer', 'L07', 0.37, 0.30, 'modal', 'dorisch → Moll-v',
  '0:m@4 5:M@4 3:M@4 7:sus4@2 7:m@2', 'Opfer, Würde', ['prozession', 'lyrisch_begl'], 'T_lyrisch', 'A', 'A',
  'Dorische Dur-IV, dann Quartvorhalt löst in Moll-v (kein Leitton).', 'Q1 (Rohan dorisch), Q7/Q12 (i–IV)', lage=0)
H('ruinenkoenig', 'Ruinenkönig', 'L07', 0.33, 0.26, 'modal', 'äolisch',
  '0:m@8 8:M@4 3:M@4 5:m@4 7:m@4 0:m@8', 'verblasste Größe, Niedergang', ['prozession', 'bass_wandernd'], 'T_lyrisch', 'A', 'B',
  'Äolische ♭VI–♭III–iv–v–i: Würdeformel im Niedergang, ohne Leitton.', 'Q1 (Fig. 6, Gondor äolisch), Q4', lage=0)
H('neapolitanische_klage', 'Neapolitanische Klage', 'L07', 0.29, 0.38, 'diatonisch', 'harmonisch Moll mit ♭II⁶',
  '0:m@8 5:m@4 1:M/5@4 0:m/7@4 7:M@4 0:m@8', 'Klage, Schicksal', ['trauermarsch', 'lyrisch_begl'], 'T_lyrisch', 'A', 'D',
  'Neapolitanischer Sextakkord (D♭/F) über Subdominantbass, Kadenz über Quartsextvorhalt.', 'freie Ableitung', lage=0)
H('quintsaeulen', 'Grenzwacht-Quintsäulen', 'L07', 0.34, 0.47, 'modal', 'äolisch, terzlos',
  '0:5@4 10:5@4 8:5@4 10:5@4', 'Zwergenwürde, Stein, Wacht', ['archaisch332', 'prozession'], 'T_schwer', 'A', 'B',
  'Parallele Quintklänge ohne Terz; Würde ohne Emotionalisierung.', 'Q2 (open harmonies), Q9 [FAN]', lage=-2)
H('dorischer_horizont', 'Dorischer Horizont', 'L07', 0.48, 0.26, 'modal', 'dorisch',
  '0:m@8 5:M@8', 'Weite, Stolz, leise', ['reiter', 'atem', 'welle_tri'], 'T_lyrisch', 'A', 'B',
  'Moll-Tonika zu Dur-Subdominante: Grundton bleibt liegen, nur zwei Stimmen steigen je einen Ganzton.',
  'Q1 (Fig. 4), Q12 (i–IV = wonderment/transcendence)', lage=0,
  hinweis='Stimmführungsangabe siehe berechnete Bewegung im Katalog.')

# ---------------- L08 Weite Lande -----------------
H('sehnsuchtsweite', 'Sehnsuchtsweite', 'L08', 0.55, 0.24, 'diatonisch', 'äolisch mit Farbtönen',
  '0:madd9@8 8:maj7@8 3:M@4 10:sus4@2 10:M@2', 'Sehnsucht, Fernweh', ['welle_8', 'bass_wandernd'], 'T_lyrisch', 'A', 'D',
  'Moll mit None öffnet zu ♭VI-maj7 und ♭III; Quartvorhalt auf ♭VII.', 'freie Ableitung', lage=1)
H('lydische_weite', 'Lydische Weite', 'L08', 0.70, 0.31, 'modal', 'lydisch mit bewegtem Bass',
  '0:M@4 2:M@4 9:m@4 2:M/6@4', 'Natur, Weite, Staunen', ['welle_8', 'reiter'], 'T_lyrisch', 'A', 'D',
  'Dur-II als lydische Aufhellung, vi als Ruhepunkt, D/F♯ führt zurück.', 'freie Ableitung', lage=2)
H('wuerdiges_ankommen', 'Würdiges Ankommen', 'L08', 0.72, 0.43, 'modal', 'äolisch-Dur-Mischung (♭VI–♭VII–I)',
  '0:M@4 9:m@4 8:M@4 10:M@4', 'Ankunft, Erhabenheit', ['hymnenpuls', 'prozession'], 'T_heroisch', 'A', 'B',
  'Von vi rückt der Bass chromatisch auf ♭VI; ♭VII führt zurück zur Tonika.', 'Q1 (Fig. 6), Q6 (♭VII = antik)', lage=1)
H('tritonus_pendel', 'Tritonus-Pendel', 'L08', 0.44, 0.38, 'chromatisch-mediantisch', 'Dur-Dreiklänge im Tritonusabstand',
  '0:M@8 6:M@8', 'uralte Natur, erwachende Wesen', ['prozession', 'hemiole3'], 'T_schwer', 'A', 'B',
  'Kein gemeinsamer Ton; Verbindung nur über stufige Stimmen. Fremd, aber nicht bedrohlich.', 'Q9 [FAN] (Ents: Dur-Triaden im Tritonus)', lage=0)

# ---------------- L09 Aufbruch -----------------
H('hymnische_waerme', 'Hymnische Wärme', 'L09', 0.82, 0.30, 'diatonisch', 'ionisch',
  '0:M@4 4:m@4 5:M@4 0:M/4@4 2:m7@4 7:sus4@2 7:M@2 0:M@8', 'Geborgenheit, Dank', ['hymnenpuls', 'schreitbass'], 'T_pastoral', 'A', 'A',
  'Choralsatz mit Gegenbewegung von Sopran und Bass, Quartvorhalt vor der Dominante.', 'Q2 (Hymn-Setting, Adams)', lage=1)
H('laendliches_kreisen', 'Ländliches Kreisen', 'L09', 0.80, 0.41, 'modal', 'mixolydisch',
  '0:M@4 10:M@4 5:M@4 0:M@4', 'Wanderlust, Alltag', ['dorfschritt', 'ostinato8'], 'T_pastoral', 'A', 'B',
  'Doppelt-plagale Kreisbewegung I–♭VII–IV–I.', 'Q6 (♭VII = folk)', lage=1)
H('morgengrauen', 'Morgengrauen', 'L09', 0.67, 0.45, 'hybrid', 'Moll → terzlos → Dur',
  '0:m@4 5:M@4 0:sus2@4 0:M@4', 'Hoffnung keimt', ['anschwellen', 'welle_8'], 'T_lyrisch', 'A', 'D',
  'Terz verschwindet (sus2) und kehrt als Dur-Terz zurück: Hoffnung ohne Kitsch.', 'freie Ableitung aus Q5 (Moll→Dur-Erlösung)', lage=1)
H('aufbruchsfanfare', 'Aufbruchsfanfare', 'L09', 0.84, 0.54, 'modal', 'mixolydisch',
  '0:M@4 10:M@2 5:M@2 0:M@4 7:sus4@2 7:M@2', 'Aufbruch, Zuversicht', ['heldengeste', 'reiter'], 'T_heroisch', 'A', 'A',
  '♭VII–IV als Volkston, Dominante nur mit Vorhalt.', 'Q6', lage=2)

# ---------------- L10 Abgrund -----------------
H('abgrund_abstieg', 'Abgrund-Abstieg', 'L10', 0.18, 0.56, 'modal', 'äolisch → Tritonus, terzlos',
  '0:5@4 10:5@4 8:5@4 7:5@2 6:tt@2', 'Tiefe, Gefahr', ['archaisch332', 'stoerung'], 'T_schwer', 'A', 'A',
  'Parallele Quinten fallen; die letzte Quinte schrumpft zum Tritonus.', 'Q9 [FAN] (Moria: Quinte fällt zum Tritonus)', lage=-3)
H('phrygische_drohung', 'Phrygische Drohung', 'L10', 0.12, 0.50, 'modal', 'phrygisch',
  '0:m@4 1:M@4 8:M@4 7:o@2 1:M@2', 'Bedrohung, Fremdheit', ['luecke', 'trauermarsch'], 'T_schwer', 'A', 'D',
  'Phrygische ♭II und verminderter v als modale (nicht dominantische) Spannung.', 'freie Ableitung', lage=-2)
H('wuestenzug', 'Wüstenzug', 'L10', 0.30, 0.54, 'modal', 'Hijaz in Bewegung',
  '0:M@4 5:m@4 1:M@2 10:m@2 0:M@4', 'Fremde Heere, alte Kulturen', ['archaisch332', 'hinkend7'], 'T_schwer', 'A', 'B',
  'Akkorde ausschließlich aus Hijaz-Tonvorrat; Dur-Tonika klingt durch ♭2 und ♭6 dunkel.', 'Q2 (Hijaz), Q4 (östliche Modalität Mordor)', lage=-1)
H('bedrohte_wacht', 'Bedrohte Wacht', 'L10', 0.24, 0.63, 'chromatisch-dissonant', 'Moll mit Tritonus-Klang über Pedal',
  '0:m@4 6:M/0@4 0:m@4 2:ø7/0@4', 'Belauerung, Eingeschlossensein', ['luecke', 'schmiede32'], 'T_schwer', 'A', 'D',
  'F♯-Dur über C-Pedal (Tritonus zum Bass) wechselt mit Moll-Tonika; Dø7 als Zwischenstufe.', 'freie Ableitung', pedal=[0], lage=-1)

# ---------------- L11 Entschlossenheit -----------------
H('dorischer_aufstieg', 'Dorischer Aufstieg', 'L11', 0.54, 0.52, 'modal', 'dorisch',
  '0:m@4 10:M@4 3:M@4 5:M@4', 'Entschlossenheit', ['reiter', 'marsch'], 'T_heroisch', 'A', 'A',
  'Moll-Tonika, ♭VII, ♭III, Dur-IV: Oberstimme steigt pro Akkord.', 'Q1, Q12', lage=0)
H('aeolischer_schub', 'Äolischer Schub', 'L11', 0.46, 0.62, 'modal', 'äolisch',
  '8:M@4 10:M@4 0:m@8', 'Mobilisierung', ['marsch', 'machina'], 'T_marsch', 'A', 'B',
  '♭VI–♭VII–i: stufig steigender Bass in die Moll-Tonika.', 'Q1 (Fig. 6)', lage=0)
H('hoffnung_im_moll', 'Hoffnung im Moll', 'L11', 0.56, 0.45, 'hybrid', 'äolisch → Dur-V',
  '0:m@4 5:m@4 8:M@4 10:M@2 7:M@2', 'Trotz, Morgengrauen', ['marsch', 'schreitbass'], 'T_heroisch', 'A', 'B',
  'Leitton erscheint erst am Schluss (Dur-V), die Periode endet offen.', 'Q1 (Gondor-Schluss auf Dur-V)', lage=0)
H('fall_und_erloesung', 'Fall und Erlösung', 'L11', 0.58, 0.57, 'hybrid', 'Dur mit ♭6-Färbung',
  '0:M@2 0:aug@2 5:M@4 0:m@4 0:M@4', 'Opfermut, Läuterung', ['lyrisch_begl', 'heldengeste'], 'T_heroisch', 'A', 'B',
  'Quinte steigt zur kleinen Sexte (übermäßiger Dreiklang), Moll-Einschub, Dur-Rückkehr.', 'Q4 (ROTK D1/T15: Dreiklang + kleine Sexte)', lage=1)
H('edles_opfer', 'Edles Opfer', 'L11', 0.48, 0.72, 'diatonisch', 'harmonisch Moll',
  '0:m@4 8:M@2 5:m@2 7:sus4@2 7:M@2 0:m@4', 'Opferbereitschaft', ['trauermarsch', 'heldengeste'], 'T_heroisch', 'A', 'D',
  'Kadenz mit Vorhalt; das Moll wird nicht erlöst.', 'freie Ableitung', lage=0)

# ---------------- L12 Heroische Entwicklung -----------------
H('dur_erloesung', 'Dur-Erlösung', 'L12', 0.66, 0.62, 'hybrid', 'Moll → Dur (gleicher Grundton)',
  '0:m@8 0:M@8', 'Wende zum Licht', ['marsch', 'anschwellen'], 'T_heroisch', 'A', 'B',
  'Nur die Terz steigt um einen Halbton.', 'Q5 Kap. 1 (Ring-Material von Moll nach Dur gewendet)', lage=1)
H('pantriadische_bruecke', 'Pantriadische Brücke', 'L12', 0.72, 0.58, 'chromatisch-mediantisch', 'pantriadisch, Zentrumswechsel',
  '0:M@4 4:M@4 8:M@4 2:M@4', 'Wunder, Wende', ['welle_tri', 'machina'], 'T_heroisch', 'A', 'B',
  'Dur-Dreiklänge in Großterzen, dann Ganzton-Schritt in ein neues Zentrum (D).', 'Q6 Kap. 5 (Gandalf’s Escape, pantriadisch)', lage=2,
  hinweis='Endet auf neuem Zentrum (+2). Für Loop: Periode transponiert sich bei Wiederholung um +2 oder kehrt per regulärem Wechsel zurück.', sequenz=True)
H('ganztonbund', 'Ganztonbund', 'L12', 0.62, 0.70, 'chromatisch-mediantisch', 'Ganzton-Kette von Dur-Dreiklängen',
  '0:M@2 2:M@2 4:M@2 6:M@2 8:M@2 10:M@2', 'Bündnis, Aufbruch ins Ungewisse', ['machina', 'reiter'], 'T_heroisch', 'B', 'A',
  'Parallel geführte Dur-Dreiklänge im Ganztonabstand; Zyklus schließt nach 6 Schritten.', 'Q9 [FAN] (Ganzton-Akkordkette)', lage=1, sequenz=True,
  hinweis='Sequenzmodell: bei Wiederholung Oktavversetzung der Oberstimmen (Registerwechsel) statt Rücksprung im Satz.')
H('gefaehrten_sammlung', 'Gefährten-Sammlung', 'L12', 0.76, 0.64, 'modal', 'Dur mit ♭III und ♭VII',
  '0:M@4 3:M@4 5:M@2 7:M@2 0:M@4', 'Zusammenhalt, Gemeinschaft', ['heldengeste', 'marsch'], 'T_heroisch', 'A', 'B',
  'Bass steigt I–♭III–IV–V–I; ♭III als heroische Mediante.', 'Q9 [FAN] (I–♭III–I-Färbung), Q6', lage=1)
H('reiter_morgenlicht', 'Reiter im Morgenlicht', 'L12', 0.66, 0.76, 'modal', 'dorisch → Dur',
  '0:m@2 10:M@2 5:M@2 0:M@2', 'Angriff, Durchbruch', ['reiter', 'kriegsverdichtung'], 'T_heroisch', 'A', 'B',
  'Schnelle dorische Kette, Picardie-Schluss auf Dur.', 'Q1 (Rohan dorisch), Q3 (Rohan-Klage↔Angriff)', lage=1)
H('aufsteigender_bass', 'Aufsteigender Bass zum Licht', 'L12', 0.80, 0.70, 'diatonisch', 'ionisch mit ♭VII',
  '0:M@2 0:M/4@2 5:M@2 5:M/9@2 10:M@2 7:M/11@2 0:M@4', 'Heroische Steigerung', ['heldengeste', 'machina'], 'T_heroisch', 'A', 'D',
  'Bass steigt C–E–F–A–B♭–B–C; Oberstimmen gegenläufig.', 'freie Ableitung', lage=1)

# ---------------- L13 Maschine -----------------
H('hammer_wechsel', 'Hammer-Wechsel', 'L13', 0.06, 0.78, 'chromatisch-dissonant', 'Moll-Moll Kleinterz',
  '0:m@2 3:m@2', 'Industrie, Kampf', ['schmiede32', 'schmiede23', 'machina'], 'T_maschine', 'A', 'A',
  'Zwei Moll-Dreiklänge im Kleinterzabstand, gehämmert.', 'Q9 [FAN] (Uruk-hai), Q2 (Isengart-Rhythmus)', lage=-2)
H('eisenschritt', 'Eisenschritt', 'L13', 0.10, 0.70, 'chromatisch-dissonant', 'chromatische Quintklänge',
  '0:5@4 1:5@2 0:5@2 10:5@2 11:5@2 0:5@4', 'mechanische Bedrohung', ['schmiede32', 'hinkend7'], 'T_maschine', 'A', 'D',
  'Terzlose Quintklänge im Halbtonumfeld der Tonika.', 'freie Ableitung', lage=-3)
H('sekundmacht', 'Sekundmacht', 'L13', 0.04, 0.92, 'chromatisch-dissonant', 'Cluster über Pedal',
  'CL[0,1,3,7]@8 1:m/0@4 CL[0,1,3,7]@4', 'Unterdrückung', ['kriegsverdichtung', 'schmiede32'], 'T_tutti', 'A', 'B',
  'Cluster aus Grundton, ♭2, ♭3, 5; Wechsel zu C♯-Moll über C-Pedal.', 'Q4 (secundal harmonies)', pedal=[0], lage=-2)
H('dunkler_marsch', 'Dunkler Marsch', 'L13', 0.20, 0.76, 'diatonisch', 'harmonisch Moll',
  '0:m@4 8:M@4 1:M@2 7:M@2 0:m@4', 'Heer, Gewalt', ['marsch', 'kriegsverdichtung'], 'T_marsch', 'A', 'D',
  '♭VI und neapolitanische ♭II vor Dur-V; Schwere durch Bass und Rhythmus, nicht durch Dissonanz.', 'freie Ableitung', lage=-1)

# ---------------- L14 Übermacht -----------------
H('pedal_pyramide', 'Pedal-Pyramide', 'L14', 0.26, 0.70, 'chromatisch-dissonant', 'äolisch/phrygisch → Cluster (additiv)',
  'CL[10]/0@2 CL[8,10]/0@2 CL[7,8,10]/0@2 CL[5,7,8,10]/0@2 CL[3,5,7,8,10]/0@2 CL[1,3,5,7,8,10]/0@6',
  'Niedergang, Erdrückung', ['stoerung', 'glocken'], 'T_schwer', 'B', 'B',
  'Eine absteigende Linie (B♭–A♭–G–F–E♭–D♭) hält jeden Ton: aus einer Melodie wird ein Cluster.',
  'Q4 (ROTK D1/T10: Pedal C → pyramid cluster), Q2 (Howard Divisi)', pedal=[0], lage=0,
  additiv=[(10, 0, 16), (8, 2, 14), (7, 4, 12), (5, 6, 10), (3, 8, 8), (1, 10, 6)])
H('untergang', 'Untergang', 'L14', 0.12, 0.96, 'chromatisch-dissonant', 'chromatisch fallende Molltriaden über Pedal',
  '0:m@2 11:m/0@2 10:m/0@2 9:m/0@2', 'Verzweiflung, Krieg', ['kriegsverdichtung', 'machina'], 'T_tutti', 'A', 'B',
  'Parallele Moll-Dreiklänge fallen chromatisch über Pauken-Pedal.', 'Q4 (ROTK D2/T1: chromatically descending pyramid)', pedal=[0], lage=-1)
H('bitonale_mauer', 'Bitonale Mauer', 'L14', 0.24, 0.86, 'chromatisch-dissonant', 'bitonal (Tritonus-Polyakkord)',
  'POLY[0:m+6:M]@8 POLY[1:m+7:M]@8', 'Übermacht, Wahnsinn', ['kriegsverdichtung', 'poly35'], 'T_tutti', 'B', 'D',
  'Zwei Dreiklänge im Tritonusabstand gleichzeitig; Wechsel um einen Halbton.', 'Q9 [FAN] (bitonal), freie Ableitung', lage=-1)
H('belagerung', 'Belagerung', 'L14', 0.32, 0.90, 'modal', 'phrygisch über Pedal',
  '0:m@2 6:o/0@2 1:M/0@2 0:m@2', 'Belagerung, Ansturm', ['kriegsverdichtung', 'marsch'], 'T_tutti', 'A', 'D',
  'Verminderter Klang auf ♯4 und ♭II über Pedal im Halbtaktwechsel.', 'freie Ableitung', pedal=[0], lage=-1)
# ---------------- L15 Konflikt -----------------
H('verzweifelter_widerstand', 'Verzweifelter Widerstand', 'L15', 0.44, 0.84, 'hybrid', 'dorisch-harmonisch Moll',
  '0:m@2 5:M@2 8:M@2 7:M@2', 'Widerstand gegen Übermacht', ['kriegsverdichtung', 'reiter'], 'T_tutti', 'A', 'D',
  'Dorische IV, ♭VI und Dur-V in Halbtaktfolge.', 'freie Ableitung', lage=0)
H('wende_konvergenz', 'Wende (Konvergenz)', 'L15', 0.56, 0.88, 'chromatisch-mediantisch', 'hexatonischer Pol → Dur',
  '0:m@4 4:M@4 9:m@4 0:M@4', 'Umschlag, Opfer und Sieg', ['heldengeste', 'kriegsverdichtung'], 'T_tutti', 'A', 'B',
  'Moll-Tonika springt zum hexatonischen Pol (E-Dur) und erreicht über a-Moll das Dur der Tonika.', 'Q6 (Pol als Staunen), Q4 (Konvergenz)', lage=1)
H('sieg_mit_narben', 'Sieg mit Narben', 'L15', 0.70, 0.86, 'hybrid', 'Dur mit ♭III und iv',
  '0:M@4 3:M@4 5:m@4 0:M@4', 'bittersüßer Triumph', ['heldengeste', 'hymnenpuls'], 'T_heroisch', 'A', 'A',
  'Dur-Tonika mit Moll-Entlehnungen (♭III, iv).', 'Q6 (Moll-Plagal)', lage=1)

# ---------------- L16 Triumph -----------------
H('aeolische_kroenung', 'Äolische Krönung', 'L16', 0.90, 0.90, 'modal', 'äolisch → Dur',
  '8:M@4 10:M@4 0:M@4 5:M@2 0:M@2', 'Triumph', ['kriegsverdichtung', 'heldengeste'], 'T_tutti', 'A', 'B',
  '♭VI–♭VII–I mit plagaler Bestätigung.', 'Q1 (Fig. 6), Q6', lage=2)
H('lichtdurchbruch', 'Lichtdurchbruch', 'L16', 0.86, 0.80, 'chromatisch-mediantisch', 'Dur mit Dur-III und vi',
  '0:M@4 4:M@4 9:m@4 5:M@2 7:M@2', 'Erhabenheit, Durchbruch', ['hymnenpuls', 'glocken'], 'T_tutti', 'A', 'D',
  'Dur-III (E-Dur) als chromatische Mediante bricht die Kadenz auf; vi und IV–V führen zurück.', 'Q6 (Mediantik = Wunder)', lage=2)
H('triumph_mediante', 'Triumph-Mediante', 'L16', 0.96, 0.96, 'chromatisch-mediantisch', 'Dur mit chromatischer Mediante VI',
  '0:M@4 9:M@4 5:M@4 0:M@4', 'Glanz, Wunder im Sieg', ['heldengeste', 'kriegsverdichtung'], 'T_tutti', 'A', 'B',
  'Dur-VI (A-Dur) als chromatische Mediante leuchtet über die Kadenz.', 'Q6 (Mediantik = Wunder)', lage=2)
H('kroenungsglocken', 'Krönungsglocken', 'L16', 0.94, 0.74, 'modal', 'lydisch über Pedal',
  '0:add9@4 2:M/0@4 0:add9@4 7:M/0@4', 'feierlicher Glanz', ['glocken', 'hymnenpuls'], 'T_heroisch', 'A', 'D',
  'Lydische II und Dur-V über Tonika-Pedal: helle Spannung ohne Auflösungsdruck.', 'freie Ableitung', pedal=[0], lage=3)

# ---------------- Zusatz: weitere ruhige und mittlere Zustände -----------------
H('einsamer_wanderer', 'Einsamer Wanderer', 'L01', 0.24, 0.12, 'modal', 'dorisch, sehr langsam',
  '0:m@8 2:m/5@8 0:m/3@8 5:M/0@8', 'Einsamkeit, Weg ohne Ziel', ['atem', 'bass_wandernd'], 'T_lyrisch', 'A', 'D',
  'Dorische ii mit Terzbass, Moll-Tonika mit Terzbass, Dur-IV über Grundton; Bass wandert C–F–E♭–C.', 'freie Ableitung aus Q1', lage=0)
H('nebelhorn', 'Nebelhorn', 'L02', 0.26, 0.11, 'modal', 'äolisch, Hornquinten',
  '0:5@8 3:M/10@8 8:M/0@8 10:5@8', 'Ferne Rufe, verborgene Gefahr', ['atem', 'glocken'], 'T_still', 'A', 'D',
  'Terzlose Rahmenklänge, dazwischen Dur-Klänge auf Nebenbässen.', 'freie Ableitung', lage=-1)
H('lauernde_stille', 'Lauernde Stille', 'L06', 0.10, 0.20, 'chromatisch-dissonant', 'Moll mit Halbtonnachbar im Pedal',
  '0:m@8 0:madd9@8 8:M/0@8 0:m@8', 'Beklemmung in Ruhe', ['atem', 'stoerung'], 'T_still', 'A', 'D',
  'Pedal aus Grundton und ♭2 (C+D♭) erzeugt unterschwellige Reibung unter ruhigen Akkorden.', 'freie Ableitung (Q4: close-spaced)',
  pedal=[0, 1], lage=-1)
H('ahnung', 'Ahnung', 'L06', 0.22, 0.26, 'diatonisch', 'äolisch mit Vorhalten',
  '0:m@4 0:sus4@4 8:M@4 7:sus4@2 7:m@2', 'Vorahnung, Unsicherheit', ['lyrisch_begl', 'luecke'], 'T_lyrisch', 'A', 'D',
  'Quartvorhalte verzögern jede Bestätigung; Moll-v statt Dominante.', 'freie Ableitung', lage=0)
H('trotzige_wacht', 'Trotzige Wacht', 'L11', 0.40, 0.58, 'modal', 'dorisch mit Moll-v',
  '0:5@2 0:m@2 10:5@2 10:M@2 8:5@2 8:M@2 7:5@2 7:m@2', 'Standhalten', ['marsch', 'archaisch332'], 'T_marsch', 'A', 'D',
  'Jede Stufe erscheint erst terzlos, dann ausformuliert: Klangöffnung als Trotzgeste.', 'freie Ableitung', lage=-1)
H('weite_der_reiter', 'Weite der Reiter', 'L11', 0.60, 0.66, 'modal', 'dorisch im Galopp',
  '0:m@4 5:M@4 2:m/5@4 7:sus4@2 7:m@2', 'Ritt, Entschlossenheit', ['reiter', 'kriegsverdichtung'], 'T_heroisch', 'A', 'B',
  'Dorische i–IV–ii⁶, Quartvorhalt auf Moll-v.', 'Q1, Q3 (Rohan, 6er-Takt)', lage=0)
