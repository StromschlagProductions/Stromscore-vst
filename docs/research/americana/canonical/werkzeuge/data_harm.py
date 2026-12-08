"""CINEMATIC AMERICANA – harmonische Modelle (Forschungsformat).
Akkord-Token: Grundton:Qualität[/Bass]@Viertel. Offsets relativ zum Tonzentrum 0 (= globale Tonart des Anwenders).
Symmetrische Akkorde (aug, o7) werden immer mit Grundton = Bass notiert (kanonische Benennung).
Quartenklänge Q3/Q4: Grundton = tiefster Ton der Quartenschichtung.
Profil: A = AMERICANA-eigen, XA = Harmonieklasse gemeinsam mit X-MAS, hier mit eigener Americana-Fassung und Feldposition.
Quellen QA… siehe 02_Quellenverzeichnis; Klassen K… verweisen auf den gemeinsamen Grundlagenbericht X-MAS/AMERICANA.
"""

REGIONS = {
    'A01': ('Vergessene Orte', 0.07, 0.05, 'Verlust, verlassene Orte, Leere'),
    'A02': ('Leise Melancholie', 0.22, 0.12, 'Einsamkeit, schmerzliche Erinnerung'),
    'A03': ('Weite Prärie', 0.38, 0.05, 'Weite, friedliche Natur, offene Räume'),
    'A04': ('Stille Sehnsucht', 0.52, 0.14, 'Sehnsucht, nachdenkliche Erinnerung'),
    'A05': ('Abendlicht am Fluss', 0.66, 0.05, 'Ruhe, Natur, warmes Abendlicht'),
    'A06': ('Veranda', 0.80, 0.13, 'Heimat, Geborgenheit, Familienwärme'),
    'A07': ('Sommernachmittag', 0.93, 0.05, 'Kindheit, friedlicher Sommernachmittag'),
    'A08': ('Unheimliche Kleinstadt', 0.08, 0.40, 'unterschwellige Bedrohung, Geheimnis'),
    'A09': ('Innerer Konflikt', 0.25, 0.30, 'Unsicherheit, emotionale Belastung'),
    'A10': ('Unterwegs', 0.42, 0.38, 'Reise, Landstraße, Bewegung'),
    'A11': ('Bittersüße Nostalgie', 0.56, 0.27, 'Erinnerung, bittersüße Nostalgie'),
    'A12': ('Würde', 0.62, 0.50, 'persönliche Entwicklung, Würde'),
    'A13': ('Kleinstadt', 0.78, 0.33, 'Kleinstadt, Freundschaft, Begegnung'),
    'A14': ('Entdeckungsfreude', 0.92, 0.45, 'kindliche Entdeckung, Lebensfreude'),
    'A15': ('Schicksalsschlag', 0.08, 0.82, 'Tragödie, Schicksalsschlag'),
    'A16': ('Gefahr', 0.24, 0.65, 'Gefahr, Konflikt'),
    'A17': ('Abenteuer', 0.42, 0.76, 'Abenteuer, Entschlossenheit'),
    'A18': ('Überwindung', 0.56, 0.92, 'persönliche Überwindung, Durchbruch'),
    'A19': ('Heimkehr', 0.72, 0.70, 'emotionale Heimkehr'),
    'A20': ('Triumph und Erfüllung', 0.90, 0.88, 'Hoffnung, Triumph, große Erfüllung'),
}

M = []


def H(key, name, region, x, y, profil, system, modus, seq, ausdruck, rhythmen, textur, stufe, prio, sich, begr, quelle,
      pedal=None, lage=0, vtyp='eng', zwilling=None, hinweis=''):
    M.append(dict(key=key, name=name, region=region, x=x, y=y, profil=profil, system=system, modus=modus, seq=seq,
                  ausdruck=ausdruck, rhythmen=rhythmen, textur=textur, stufe=stufe, prio=prio, sicherheit=sich,
                  begruendung=begr, quelle=quelle, pedal=pedal, lage=lage, vtyp=vtyp, zwilling=zwilling, hinweis=hinweis))

# ================================================================ A01 Vergessene Orte
H('verlassene_farm', 'Verlassene Farm', 'A01', 0.05, 0.03, 'XA', 'modal', 'äolischer Bordun, terzlos',
  '0:5@8 8:sus2/0@8 3:5/0@8 10:sus2/0@8', 'Verlust, Leere, verlassener Hof', ['quint_bordun', 'praerie_atem'], 'T_weite', 'A', 1, 'B',
  'Leere Quinten über liegendem Grundton; die Oberstimmen wandern in Ganz- und Halbtönen durch äolische Farben (♭VI, ♭III, ♭VII), ohne je eine Terz zu setzen. '
  'Zwei Töne genügen als Klang – ein Prinzip des Sacred-Harp-Satzes, hier als Leere gedeutet.',
  'QA7/QA8 (Sacred Harp: Zweiklänge, Quintparallelen), QA33 (offene Quinten), K5 (leere Quinte)', pedal=[0], lage=-1, vtyp='offen')
H('rostige_windmuehle', 'Rostige Windmühle', 'A01', 0.11, 0.08, 'A', 'modal', 'dorisch, Quartenklänge über Pedal',
  '0:Q4@8 2:Q3/0@8 5:Q3/0@8 7:Q3/0@8', 'verlassene Weite, Wind', ['praerie_atem', 'fernruf'], 'T_weite', 'B', 1, 'A',
  'Reine Quartenschichtungen über dem Grundton; jede Schicht verschiebt sich als Block. Quarten und Quinten wie in Gitarren- und Banjostimmungen '
  'sind ein Kernmittel der Copland-Weite.', 'QA11 (Copland: Quarten/Quinten wie Gitarren-/Banjostimmungen), QA6', pedal=[0], lage=-1, vtyp='quartal')
H('leeres_klassenzimmer', 'Leeres Klassenzimmer', 'A01', 0.15, 0.07, 'A', 'diatonisch', 'Moll mit Lamento-Bass (stufig abwärts)',
  '0:m@4 7:M/11@4 0:m7/10@4 9:ø7@4 8:maj7@4 7:sus4@2 7:M@2', 'schmerzliche Erinnerung, Abwesenheit', ['klavier_einzeln', 'praerie_atem'], 'T_erinnerung', 'A', 2, 'A',
  'Der Bass sinkt stufig von C bis G (C–B–B♭–A–A♭–G), darüber bewegen sich je Wechsel nur ein bis zwei Oberstimmen im Halb- oder Ganztonschritt. Aø7 ist halbvermindert (A C E♭ G), '
  'nicht vollvermindert. Ruhig gesetzt wird daraus eine leise Trauer ohne Drama.', 'Lamento-Topos (allgemein), QA12 (Einzeltöne des Klaviers als Kinderperspektive)')
H('staub_und_wind', 'Staub und Wind', 'A01', 0.03, 0.12, 'A', 'modal', 'phrygisch-äolischer Bordun',
  '0:5@8 1:M/0@8 0:sus4@8 10:m/0@8', 'Dürre, ausgedörrtes Land', ['quint_bordun', 'herzschlag_tief'], 'T_weite', 'B', 2, 'D',
  'Über dem Grundton reibt sich D♭-Dur (phrygische ♭II) an der Quinte; danach Quartvorhalt und b-Moll über C. Bild des Staubsturms als '
  'leise Bedrohung der Landschaft.', 'QA34 (Dust-Bowl-Dokumentarfilm, Thomson), eigene Ableitung', pedal=[0], lage=-1, vtyp='offen')

# ================================================================ A02 Leise Melancholie
H('einsame_landstrasse', 'Einsame Landstraße', 'A02', 0.20, 0.10, 'A', 'diatonisch', 'äolisch über Pedal, Septnonfarben',
  '0:madd9@8 3:maj7/0@8 5:m6/0@8 0:m@8', 'Einsamkeit, endlose leere Straße', ['praerie_atem', 'klavier_einzeln'], 'T_synth', 'A', 1, 'A',
  'E♭maj7 über C ergibt den Klang Cm9, Fm6 über C den Schatten der Moll-Subdominante. Der Bass liegt, nur die Farben wandern – '
  'synthetische Flächen und ein einzelnes Klavier tragen genügen.', 'QA14 (Field of Dreams: überwiegend elektronisch), QA19 (statische Strukturen)', pedal=[0])
H('regen_am_fenster', 'Regen am Fenster', 'A02', 0.26, 0.16, 'A', 'diatonisch', 'Moll mit Klischee-Innenstimme, jazzbeeinflusst',
  '0:m9@8 0:m7@4 0:m6@4 5:m9@8 7:7sus4@4 7:7b9@4', 'Grübeln, Regen, innere Stille', ['grusin_klavier', 'dezimen_bass'], 'T_erinnerung', 'A', 1, 'A',
  'Die None verschwindet, die Septime sinkt zur Sexte (B♭→A), Fm9 und die Sus-Dominante mit kleiner None schließen den Kreis. '
  'Intime, jazznahe Klavierharmonik.', 'QA16 (Grusin, Klavierlage), K34 (Klischee)')
H('verblasstes_foto', 'Verblasstes Foto', 'A02', 0.30, 0.08, 'A', 'diatonisch', 'Dur mit Moll-Subdominante',
  '0:add9@8 4:m7@8 5:m6@8 0:M/7@4 7:sus4@4', 'Erinnerung, die verblasst', ['klavier_einzeln', 'pastoral_bass_am'], 'T_erinnerung', 'A', 2, 'A',
  'Cadd9 und Em7 teilen drei Töne; Fm6 trübt mit A♭ ein, bevor I⁶₄ und der Quartvorhalt zurückführen.', 'K10 (Moll-Plagal), eigene Analyse',
  zwilling=['9>b9', '5>#5'])
H('huegel_der_ahnen', 'Hügel der Ahnen', 'A02', 0.18, 0.18, 'A', 'modal', 'Moll-Choral im Sacred-Harp-Satz, leere Schlussquinten',
  '0:m@4 10:M@4 8:M@4 7:5@4 5:m@4 3:M@4 10:5@4 0:5@4', 'Gedenken, Würde der Toten', ['hymnus_halbe'], 'T_weite', 'A', 1, 'B',
  'Modaler Choral mit terzlosen Kadenzen (G5, B♭5, C5); der Satz bleibt lange in der Tonika-Funktion und schließt auf der leeren Quinte. '
  'Tief und kompakt gesetzt; Quint- und Oktavparallelen sind ausdrücklich erlaubt.', 'QA7 (Kelley: Parallelen, unvollständige Dreiklänge, lange Tonika-Phasen), QA8', lage=-2)

# ================================================================ A03 Weite Prärie
H('weite_praerie', 'Weite Prärie', 'A03', 0.37, 0.03, 'A', 'modal', 'pandiatonische Farbwanderung über Quint-Bordun',
  '0:sus2@8 0:add9@8 0:69@8 0:sus24@8', 'Weite, offener Himmel', ['quint_bordun', 'praerie_atem', 'fernruf'], 'T_weite', 'A', 1, 'B',
  'Kein Akkordwechsel im funktionalen Sinn: über C–G kommen Terz, Sexte und Quarte hinzu und verschwinden wieder. Entwicklung allein durch '
  'Farbwechsel einzelner Stimmen – das Prinzip für sehr niedrige Intensität.', 'QA33/QA11 (offene Quinten, Weite), QA6, QA10 (Ruhe statt Zielstreben)',
  pedal=[0, 7], vtyp='offen', zwilling=['6>b6', '9>b9'])
H('polychord_morgen', 'Morgen auf der Prärie', 'A03', 0.44, 0.07, 'A', 'modal', 'Polyakkord zweier Dur-Dreiklänge im Quintabstand',
  'POLY[0:M+7:M]@8 0:add9@8 POLY[5:M+0:M]/0@8 0:sus2@8', 'Morgendämmerung, Erwachen der Landschaft', ['praerie_atem', 'harfe_welle'], 'T_weite', 'B', 1, 'B',
  'Zwei Dur-Dreiklänge im Quintabstand übereinander (C unter G, F unter C) – das Verfahren ist belegt (Kleppinger), die Lage ist eigene Ableitung. '
  'Kein Werkzitat: Tonart, Lage und Folge sind frei.', 'QA6 (Polyakkord aus zwei Dur-Dreiklängen im Quintabstand), QA33', pedal=[0])
H('stimmen_im_feld', 'Stimmen im Feld', 'A03', 0.34, 0.14, 'A', 'chromatisch-mediantisch', 'schwebend-geheimnisvoll über Pedal (Horner-Grundprinzip)',
  '0:madd9@8 8:maj7#11/0@8 0:sus24@8 5:9sus4/0@8', 'Ahnung, Geisterhaftes, Ruf aus dem Feld', ['synth_puls', 'weiter_himmel'], 'T_synth', 'A', 1, 'A',
  'Über liegendem C wechseln c-Moll mit None, A♭maj7(♯11) und terzlose Sekund-Quart-Klänge: die Terz verschwindet, Farben schweben ohne Funktion.',
  'QA14 (Field of Dreams: geisterhafte, ruhige Flächen), QA37')
H('fernes_gewitter', 'Fernes Gewitter', 'A03', 0.32, 0.03, 'A', 'modal', 'mixolydisch, ♭VII als Horizont',
  '0:5@8 10:sus2/0@8 5:sus2/0@8 0:sus2@8', 'Weite mit fernem Grollen', ['quint_bordun', 'pauke_fern'], 'T_weite', 'A', 2, 'A',
  'Quintklang, ♭VII- und IV-Sekundklänge über dem Grundton, Rückkehr zum Sekundklang der Tonika: mixolydische Weite ohne Terz; das ferne Grollen liefert die Perkussion.', 'QA33, QA11')
H('kornfeld_wind', 'Wind im Kornfeld', 'A03', 0.42, 0.11, 'A', 'hybrid', 'Sekundklang über wanderndem Bass (elektronische Fläche)',
  '0:sus2@8 0:sus2/9@8 0:sus2/5@8 0:sus2/7@8', 'Wind, Kornfeld, Ahnung', ['synth_puls', 'klavier_teppich'], 'T_synth', 'A', 1, 'A',
  'Ein einziger Klang (C–D–G) bleibt stehen, der Bass wandert A–F–G: die Fläche färbt sich zu Am7(11), Fmaj9 und Gsus4. Melodische Fragmente '
  'können frei darüber liegen.', 'QA14 (Horner: Field of Dreams großteils elektronisch, Orchester erst am Ende), eigene Analyse')

# ================================================================ A04 Stille Sehnsucht
H('stille_sehnsucht', 'Stille Sehnsucht', 'A04', 0.50, 0.12, 'A', 'diatonisch', 'Dur mit Septakkorden der VI. und III. Stufe',
  '0:add9@8 9:m7@8 4:m7@8 5:maj7@8', 'Sehnsucht, offener Schluss', ['klavier_teppich', 'praerie_atem'], 'T_synth', 'A', 1, 'A',
  'Langsame Folge I–vi⁷–iii⁷–IVmaj7: die ersten beiden Wechsel halten zwei Töne, iii⁷→IVmaj7 verschiebt alle Stimmen schrittweise; die Periode endet offen auf IVmaj7.', 'QA25/QA26 (Horner: Zurückhaltung), eigene Analyse',
  zwilling=['9>b9', '5>b5'])
H('brief_von_zuhause', 'Brief von zuhause', 'A04', 0.56, 0.18, 'A', 'diatonisch', 'stufig steigender Bass, Dezimen zur Oberstimme',
  '0:M@4 7:M/2@4 0:M/4@4 5:add9@4 0:M/7@4 9:m7@4 5:maj7@4 7:sus4@4', 'Heimweh, Zärtlichkeit', ['dezimen_bass', 'klavier_wiege'], 'T_veranda', 'A', 1, 'A',
  'Der Bass steigt C–D–E–F–G–A und fällt zum Schluss auf F und G zurück; die Gegenstimme des Rhythmus „Dezimenbass“ (Tonfunktion T+12) läuft in Dezimen mit. Lyrische Bassführung statt Akkordblöcken.',
  'eigene Ableitung (Dezimenkontrapunkt), QA16', zwilling=['5>#5', '9>b9'])
H('nachdenklich', 'Nachdenkliche Erinnerung', 'A04', 0.47, 0.19, 'A', 'diatonisch', 'Septnonakkorde, Sus-Dominante (Klavierharmonik)',
  '5:maj9@8 0:69/4@8 2:m9@8 7:9sus4@8', 'Nachdenken, Rückblick', ['grusin_klavier'], 'T_veranda', 'A', 2, 'A',
  'Fmaj9 – C6/9 über E – Dm9 – G9sus4: lauter erweiterte Klänge mit großen gemeinsamen Tonmengen; die Dominante bleibt im Quartvorhalt.', 'QA16 (Grusin), eigene Analyse')
H('lagerfeuer', 'Lagerfeuer', 'A04', 0.46, 0.10, 'A', 'modal', 'dorisch, i–IV über Pedal',
  '0:m7@8 5:M/0@8 0:m9@8 5:add9/0@8', 'Nacht unter Sternen, Gemeinschaft', ['gitarre_picking', 'mundharmonika_atem'], 'T_folk', 'A', 2, 'A',
  'Die dorische Dur-IV (F mit A) hellt den Moll-Grund auf; Gitarrenlage, eine Melodik im Stil eines Volkslieds passt darüber.', 'QA27 (Gitarre, Akkordeon statt Mundharmonika), K4 (dorisch)', pedal=[0])

# ================================================================ A05 Abendlicht am Fluss
H('abendlicht_fluss', 'Abendlicht am Fluss', 'A05', 0.64, 0.04, 'A', 'diatonisch', 'Dur über Pedal, wandernde Sexte und Septime',
  '0:M6@8 5:add9/0@8 0:maj7@8 2:m7/0@8', 'Ruhe, Wasser, warmes Licht', ['klavier_teppich', 'quint_bordun'], 'T_synth', 'A', 1, 'A',
  'Über dem Grundton wechseln C6, Fadd9, Cmaj7 und Dm7: Sexte, None und Septime lösen sich ab, der Klang bleibt hell und unbewegt.',
  'QA19 (Isham: ruhige, statische Klangbetten), eigene Analyse', pedal=[0], zwilling=['6>b6', '9>b9'])
H('morgen_am_see', 'Morgen am See', 'A05', 0.58, 0.06, 'A', 'diatonisch', 'jazzgefärbte Klavierharmonik (Grusin-Grundprinzip)',
  '0:maj9@8 5:maj7#11@8 4:m7@4 9:m9@4 2:m9@4 7:9sus4@4', 'Stille, Wasser, Morgenlicht', ['grusin_klavier', 'klavier_wiege'], 'T_veranda', 'A', 2, 'A',
  'Cmaj9 – Fmaj7(♯11) – Em7 – Am9 – Dm9 – G9sus4: Hymnenruhe mit Jazz-Voicings, die Dominante bleibt im Quartvorhalt.',
  'QA38 (Grusin: Hymnenbezug von On Golden Pond), QA16')
H('flussnebel', 'Flussnebel am Morgen', 'A05', 0.70, 0.09, 'A', 'modal', 'lydisch über Pedal',
  '0:maj7@8 2:add9/0@8 0:maj7#11@8 7:add9/0@8', 'Morgennebel, Schweben', ['harfe_welle', 'praerie_atem'], 'T_synth', 'A', 2, 'A',
  'D-Dur mit None über C bringt die ♯4; G-Dur mit None über C klingt wie Cmaj9(♯11). Schweben ohne Funktionsdruck.', 'QA2 (Lehman: Staunen), K4/K28 (lydisch)', pedal=[0])
H('stiller_teich', 'Stiller Teich', 'A05', 0.60, 0.08, 'A', 'diatonisch', 'Klavierharmonik, stufig fallender Bass',
  '0:add9@4 7:M/11@4 9:m7@4 0:M/7@4 5:maj7@4 0:M/4@4 2:m7@4 7:9sus4@4', 'Stille, Spiegelung, intime Wärme', ['klavier_wiege', 'grusin_klavier'], 'T_veranda', 'A', 1, 'A',
  'Der Bass fällt stufig C–B–A–G–F–E–D und springt zur Dominante im Quartvorhalt. Die Oberstimmen halten pro Wechsel zwei Töne. '
  'Typisch für nostalgische Klavierballaden; ruhiges Tempo.', 'QA16 (Grusin, Klavierlage), eigene Analyse', zwilling=['5>#5', '9>b9'])

# ================================================================ A06 Veranda
H('veranda_abend', 'Veranda am Abend', 'A06', 0.80, 0.10, 'XA', 'modal', 'mixolydische ♭VII und IV über Tonika-Pedal',
  '0:add9@8 5:M/0@4 10:add9/0@4 5:add9/0@8 0:M@8', 'Heimat, Abendruhe, Familie', ['gitarre_picking', 'pastoral_bass_am'], 'T_folk', 'A', 1, 'B',
  'Plagale Pendelbewegung I–IV–♭VII–IV–I über liegendem Grundton: die Kirchenschluss-Wendung wird zur Verandaruhe.', 'K10/K11 (plagal, ♭VII), QA15 (Gitarre und Flöte)',
  pedal=[0], zwilling=['5>#5', '9>b9'])
H('schaukelstuhl', 'Schaukelstuhl', 'A06', 0.86, 0.08, 'A', 'diatonisch', 'I–V⁶–vi–IV im Dreier-Zyklus',
  '0:M@4 7:M/11@4 9:m@4 5:M@4 0:M/7@4 7:sus4@2 7:M@2 0:add9@4 5:add9@4', 'Großeltern, wiegende Ruhe', ['walzer_veranda', 'klavier_wiege'], 'T_veranda', 'A', 2, 'A',
  'Bewährte Folge mit fallendem Bass C–B–A; der Walzer läuft als eigener Dreier-Zyklus über dem 4/4-Takt.', 'QA12 (Walzer als Kindheits-/Erinnerungsfigur), eigene Ableitung')
H('grossmutters_kueche', 'Großmutters Küche', 'A06', 0.76, 0.17, 'A', 'diatonisch', 'Klischee-Linie aufwärts (5–♯5–6–♭7)',
  '0:M@4 0:aug@4 0:M6@4 0:7@4 5:M@4 5:m@4 0:M/7@4 7:7@4', 'Familienwärme, Duft von früher', ['klavier_wiege', 'dezimen_bass'], 'T_veranda', 'A', 1, 'A',
  'Eine Innenstimme steigt G–G♯–A–B♭, über F-Dur trübt sich A nach A♭: sentimentale, beinahe kitschige Wärme der Tin-Pan-Alley-Harmonik.',
  'QA20 (Newman: Avalon, kleine Ensembles), K34 (Klischee)', zwilling=['6>b6', '9>b9'])

# ================================================================ A07 Sommernachmittag
H('sommernachmittag', 'Sommernachmittag', 'A07', 0.93, 0.04, 'A', 'diatonisch', 'pentatonisch-pandiatonisch, 6/9 und add9',
  '0:69@8 5:add9@8 0:add9/4@8 7:sus4@4 7:add9@4', 'Kindheit, Sommer, Sorglosigkeit', ['gitarre_picking', 'harfe_welle'], 'T_folk', 'A', 1, 'A',
  'Pentatonische Klänge ohne Leitton-Spannung; die Dominante bleibt im Quartvorhalt bzw. mit None weich.', 'QA15 (The River: Gitarre und pastorale Flöte), eigene Analyse',
  zwilling=['6>b6', '9>b9'])
H('barfuss_im_gras', 'Barfuß im Gras', 'A07', 0.88, 0.02, 'A', 'modal', 'mixolydisch, ♭VII–IV–I',
  '10:add9@4 5:add9@4 0:M@8 10:M@4 5:M/9@4 0:add9@8', 'Leichtigkeit, Sommerwiese', ['folk_schaukel', 'gitarre_picking'], 'T_folk', 'A', 2, 'A',
  'Die subtonale Kadenz ♭VII–IV–I in zwei Färbungen (mit None, dann mit Terzbass A): Folk-Wendung, sehr ruhig gesetzt.', 'K11 (♭VII–IV–I), QA27',
  zwilling=['5>#5', '9>b9'])
H('kinderspiel_im_hof', 'Kinderspiel im Hof', 'A07', 0.97, 0.10, 'A', 'diatonisch', 'Dur mit Nebendominante V/V',
  '0:M@4 4:m@4 5:M@4 0:M/7@4 9:m7@4 2:7/6@4 7:sus4@4 7:M@4', 'Kinderspiel, Unbeschwertheit', ['kinder_pizz', 'folk_schaukel'], 'T_kleinstadt', 'A', 2, 'A',
  'Einfache Kadenzharmonik mit D7/F♯ als Wärmeschub; geeignet für verspielte Fragmente.', 'eigene Ableitung', zwilling=['5>#5', '3>b3'])

# ================================================================ A08 Unheimliche Kleinstadt
H('leere_hauptstrasse', 'Leere Hauptstraße bei Nacht', 'A08', 0.06, 0.36, 'A', 'chromatisch-mediantisch', 'Moll mit hexatonischem Pol über Pedal',
  '0:m@8 4:M/0@8 0:aug@8 0:m6@8', 'Unheimliche Stille, etwas stimmt nicht', ['herzschlag_tief', 'uhr_ticken'], 'T_unheimlich', 'A', 1, 'A',
  'c-Moll und E-Dur sind hexatonische Pole: sie teilen keinen Ton, die Oberstimmen gleiten in Halbtönen (E♭→E, G→G♯). Über dem liegenden C wird E-Dur zum fremden Licht; C+ als Brücke, Cm6 als fahler Rückweg.',
  'QA2 (Lehman, pantriadische Chromatik), K27', pedal=[0])
H('uhr_im_flur', 'Uhr im Flur', 'A08', 0.12, 0.46, 'A', 'chromatisch-dissonant', 'Moll mit vollvermindertem Septakkord und Tritonus',
  '0:m@4 11:o7@4 0:m@4 8:7@4 7:sus4@4 7:7b9@4 0:m@4 6:o7@4', 'Ticken, Warten, Unbehagen', ['uhr_ticken', 'herzschlag_tief'], 'T_unheimlich', 'A', 2, 'D',
  'B°7 und F♯°7 sind vollvermindert (verschiedene Tonmengen); A♭7 als Tritonus-Schatten der Dominante.', 'eigene Ableitung')
H('geheimnis_scheune', 'Geheimnis hinter der Scheune', 'A08', 0.04, 0.30, 'A', 'modal', 'phrygisch über Pedal',
  '0:madd9@8 1:maj7/0@8 0:m@8 8:M/0@8', 'Geheimnis, Neugier mit Schauer', ['herzschlag_tief', 'praerie_atem'], 'T_unheimlich', 'B', 2, 'D',
  'D♭maj7 über C setzt die phrygische ♭II als Reibung gegen den Grundton; A♭ über C (Cm♭6) bleibt dunkel, aber nicht bedrohlich.', 'eigene Ableitung', pedal=[0])
H('unheimliches_kinderlied', 'Unheimliches Kinderlied', 'A08', 0.14, 0.48, 'A', 'chromatisch-mediantisch', 'Dur-Kinderlied über Tritonus-Pedal',
  '0:M/6@8 5:add9/6@8 0:M/6@8 2:7/6@8', 'verzerrte Unschuld, Kleinstadt-Spuk', ['uhr_ticken', 'kinder_pizz'], 'T_unheimlich', 'B', 2, 'D',
  'Harmlose Dur-Klänge über F♯ im Bass: der Tritonus unter der Tonika verwandelt das Kinderlied in eine Drohung.', 'eigene Ableitung', pedal=[6])

# ================================================================ A09 Innerer Konflikt
H('innerer_konflikt', 'Innerer Konflikt', 'A09', 0.24, 0.28, 'A', 'diatonisch', 'Moll, Lamento-Bass mit dorischer IV',
  '0:m@4 7:m/10@4 5:M/9@4 8:maj7@4 0:m/7@4 2:ø7@4 7:sus4@4 7:M@4', 'Zerrissenheit, Last', ['klavier_einzeln', 'dezimen_bass'], 'T_erinnerung', 'A', 1, 'A',
  'Bass C–B♭–A–A♭–G: dorische Dur-IV (F/A) und äolische ♭VI liegen nebeneinander; Dø7 (halbvermindert) leitet zur Dominante.', 'Lamento-Topos, eigene Analyse')
H('zweifel', 'Zweifel', 'A09', 0.30, 0.36, 'A', 'hybrid', 'Dur/Moll-Ambivalenz (P-Wechsel)',
  '0:add9@4 0:madd9@4 5:M@4 5:m@4 10:M@4 8:M@4 7:sus4@4 7:M@4', 'Unsicherheit, Schwanken', ['rubato_332', 'pastoral_bass_am'], 'T_erinnerung', 'A', 2, 'A',
  'Jede Dur-Stufe kippt nach Moll (nur die Terz wechselt); ♭VII und ♭VI führen zur unaufgelösten Dominante.', 'K23 (P-Transformation), eigene Ableitung')
H('schlaflose_nacht', 'Schlaflose Nacht', 'A09', 0.18, 0.24, 'A', 'chromatisch-mediantisch', 'Moll-Dreiklänge im Großterzabstand',
  '0:m@8 8:m@8 4:m@8 7:sus4@8', 'Grübeln, Kreisen der Gedanken', ['klavier_teppich'], 'T_synth', 'A', 2, 'A',
  'c-, as- und e-Moll teilen jeweils einen Ton mit dem Nachbarn; die Kette kreist und findet über den Quartvorhalt zurück.', 'QA2 (Lehman), K27')

# ================================================================ A10 Unterwegs
H('landstrasse_aufbruch', 'Auf der Landstraße', 'A10', 0.40, 0.36, 'A', 'modal', 'mixolydisch mit Quartvorhalten, bewegter Bass',
  '0:M@4 10:M/2@4 5:M@4 0:M/4@4 10:add9@4 5:add9/9@4 7:sus4@4 7:M@4', 'Reise, Bewegung, Fahrtwind', ['rubato_332', 'pastoral_bass_am'], 'T_aufbruch', 'A', 1, 'A',
  'Mixolydisches B♭ als Horizont, Bass C–D–F–E–B♭–A–G; die Bewegung kommt aus Bass und Rhythmus, nicht aus Spannungsakkorden.', 'QA3 (Coplandeske Weite in Williams-Westernmusik), QA33')
H('zugfenster', 'Am Zugfenster', 'A10', 0.46, 0.44, 'A', 'diatonisch', 'gleichbleibender Klang über wanderndem Bass',
  '0:add9@4 0:add9/11@4 0:add9/9@4 0:add9/7@4 5:maj7@4 5:maj7/4@4 2:m7@4 7:9sus4@4', 'vorbeiziehende Landschaft', ['klavier_teppich', 'synth_puls'], 'T_synth', 'A', 2, 'A',
  'Cadd9 bleibt über B, A und G liegen, Fmaj7 über F und E: der Bass erzählt, die Fläche bleibt.', 'QA19 (Klavierbett unter statischen Themen), eigene Analyse')
H('flussabwaerts', 'Flussabwärts', 'A10', 0.36, 0.46, 'A', 'chromatisch-mediantisch', 'Dur-Medianten im Großterzabstand',
  '0:M@4 3:M@4 0:M@4 9:M@4 2:m@4 5:M@4 7:sus4@4 7:M@4', 'Fahrt ins Unbekannte, Staunen', ['harfe_welle', 'aufbruch_achtel'], 'T_aufbruch', 'A', 2, 'B',
  'C–E♭–C–A: Kleinterz-Medianten (je ein gemeinsamer Ton) erzeugen Staunen; A-Dur kippt über d-Moll diatonisch zurück.', 'QA2 (Lehman: chromatische Medianten und Staunen)')

# ================================================================ A11 Bittersüße Nostalgie
H('bittersuesse_nostalgie', 'Bittersüße Nostalgie', 'A11', 0.56, 0.26, 'A', 'diatonisch', 'Dur mit Moll-Plagal und ♭VI–♭VII',
  '0:add9@4 4:m7@4 5:maj7@4 5:m6@4 0:M/7@4 8:maj7@4 10:add9@8', 'Nostalgie, Wehmut mit Lächeln', ['klavier_teppich', 'dezimen_bass'], 'T_erinnerung', 'A', 1, 'A',
  'IVmaj7 trübt sich zu iv⁶ (A→A♭), nach I⁶₄ führen ♭VI und ♭VII direkt zur Tonika zurück (♭VII–I, bewusst kein Western-Halbschluss ♭VII–V) – das Lächeln unter Tränen.', 'K10 (Moll-Plagal), QA25 (Horner: Sepia-Melodramatik)',
  zwilling=['5>#5', '9>b9'])
H('album_der_grosseltern', 'Album der Großeltern', 'A11', 0.52, 0.32, 'A', 'diatonisch', 'Quintfallsequenz mit Septakkorden',
  '0:maj7@4 9:m7@4 2:m7@4 7:7@4 4:m7@4 9:7@4 2:m7@4 7:9sus4@4', 'Erinnerung an frühere Generationen', ['walzer_veranda', 'grusin_klavier'], 'T_veranda', 'A', 2, 'A',
  'Quintfall I–vi–ii–V und iii–VI⁷–ii–V: Song- und Jazzharmonik einer älteren Generation.', 'QA20 (Avalon), QA23 (The Natural: Jazz-Elemente der Zeit)')
H('goldene_erinnerung', 'Goldene Erinnerung', 'A11', 0.62, 0.36, 'A', 'diatonisch', 'Hollywood-Kadenz: ii⁷ → iiø⁷ → V⁷(♭9) → I, dann IV–iv',
  '0:maj7@4 9:m7@4 2:m7@4 2:ø7@4 7:7b9@4 0:69@4 5:maj7@4 5:m6@4', 'Nostalgie, die sich erhebt', ['hymnus_halbe', 'klavier_wiege'], 'T_erinnerung', 'A', 2, 'B',
  'Gemischte Plagal- bzw. Hollywood-Kadenz: über D bleibt der Bass, A sinkt nach A♭ (ii⁷ → iiø⁷), die Dominante mit kleiner None löst in C6/9; '
  'danach IV → iv mit demselben Seufzer A → A♭. Verbreitete Folge, hier frei gesetzt.', 'QA37 (Lehman 2013: gemischte Plagalkadenz, „harmonische Nostalgie“)')
H('erinnerung_sommer', 'Erinnerung an den Sommer', 'A11', 0.62, 0.22, 'A', 'diatonisch', 'Dominantpedal, Oberstimmen fallen',
  '0:M/7@8 5:add9/7@8 9:m7/7@8 7:sus4@8', 'Erinnerung im Schwebezustand', ['praerie_atem', 'klavier_wiege'], 'T_erinnerung', 'A', 2, 'A',
  'Alles liegt über G: die Tonika erscheint als Quartsextklang, die Auflösung wird erinnert statt vollzogen.', 'eigene Ableitung', pedal=[7])

# ================================================================ A12 Würde
H('wuerde', 'Würde', 'A12', 0.60, 0.48, 'A', 'diatonisch', 'Choral mit Vorhalt, hymnische Stimmführung',
  '0:M@4 5:M/9@4 2:m7@4 7:sus4@2 7:M@2 9:m@4 4:m/7@4 5:add9@4 7:sus4@4', 'Würde, menschliche Größe', ['hymnus_halbe', 'hymnus_viertel'], 'T_hymnus', 'A', 1, 'B',
  'Vierstimmiger Choral mit gemeinsamen Tönen und Vorhalten; die Periode endet im Quartvorhalt, damit die Würde offen bleibt.',
  'QA4 (Power: Hymnodik bei Williams), QA35 (würdige Hymnen-/Choralidiome)')
H('veteran', 'Der Veteran', 'A12', 0.66, 0.56, 'A', 'diatonisch', 'Dur-Choral mit Moll-Plagal, Solo-Trompete',
  '0:M@4 4:m/11@4 9:m@4 5:M@4 5:m@4 0:M/7@4 7:sus4@4 7:M@4', 'Erinnerung an Opfer und Pflicht', ['hymnus_halbe', 'fernruf'], 'T_hymnus', 'A', 2, 'B',
  'Fallender Bass C–B–A–F, dann iv als Schatten. Die elegische Solo-Trompete ist ein belegtes Americana-Idiom.',
  'QA35 (elegische Solotrompete), QA3 (Power: Trompetenthemen, z. B. Born on the Fourth of July)')
H('stolz', 'Stolz', 'A12', 0.56, 0.56, 'A', 'hybrid', 'lydische II und Dur-Mediante',
  '0:M@4 2:M@4 0:M@4 8:M@4 5:M@4 3:M@4 7:sus4@4 7:M@4', 'Stolz, Aufrichtung', ['hymnus_viertel', 'aufbruch_achtel'], 'T_hymnus', 'A', 2, 'A',
  'D-Dur (lydische II) und A♭-, E♭-Dur (Medianten) erweitern die Kadenz zum leuchtenden Bogen.', 'QA2 (Lehman), K4')

# ================================================================ A13 Kleinstadt
H('kleinstadt', 'Kleinstadt am Morgen', 'A13', 0.78, 0.32, 'A', 'diatonisch', 'Dur mit Nebendominanten',
  '0:M@4 9:m7@4 2:m7@4 7:7@4 0:M/4@4 5:M@4 2:7/6@4 7:sus4@4', 'Kleinstadt, Hauptstraße, Begegnung', ['kleinstadt_marsch', 'holz_staccato'], 'T_kleinstadt', 'A', 1, 'A',
  'Kadenzharmonik mit Terzbass und D7/F♯: freundlich, beweglich, nie triumphal.', 'QA20/QA21 (Newman, Broughton: kleine Ensembles, Wärme), eigene Ableitung',
  zwilling=['5>#5', '3>b3'])
H('zwei_freunde', 'Zwei Freunde', 'A13', 0.74, 0.40, 'A', 'diatonisch', 'Plagales Pendel und Terzbass',
  '0:M@4 5:M/0@4 0:M@4 4:m@4 5:M@4 2:m7@4 0:M/7@4 7:M@4', 'Freundschaft, Zusammenhalt', ['folk_schaukel', 'gitarre_strum'], 'T_folk', 'A', 2, 'A',
  'I–IV⁶₄–I als Pendel, dann iii und IV: einfache, warme Harmonik für Freundschaftsszenen.', 'eigene Ableitung', zwilling=['5>#5', '9>b9'])
H('kleinstadtkirche', 'Kleinstadtkirche', 'A13', 0.84, 0.28, 'XA', 'diatonisch', 'Dur-Choral mit leeren Quinten (Sacred-Harp-Satz)',
  '0:M@4 5:M@4 0:5@4 7:M@4 9:m@4 5:M@4 7:5@4 0:5@4', 'Gemeinde, Sonntag', ['hymnus_viertel'], 'T_hymnus', 'A', 2, 'B',
  'Dur-Choral mit terzlosen Zwischen- und Schlussklängen; Quinten statt Terzen geben den archaischen Gemeindeklang.', 'QA7/QA8 (Sacred Harp)')
H('schulweg', 'Schulweg', 'A13', 0.86, 0.38, 'A', 'diatonisch', 'Folk-Zweierschritt',
  '0:M@4 5:M@4 7:M@4 9:m@4 5:M@4 0:M/4@4 2:m@4 7:M@4', 'Lebensfreude, Alltag', ['folk_schaukel', 'kinder_pizz'], 'T_kleinstadt', 'A', 2, 'A',
  'Grundkadenzen im Zweierschritt; Terzbass und ii für Leichtigkeit.', 'eigene Ableitung', zwilling=['5>#5', '3>b3'])

# ================================================================ A14 Entdeckungsfreude
H('entdeckung', 'Entdeckungsfreude', 'A14', 0.92, 0.44, 'A', 'modal', 'lydische II über Pedal, dann Kadenz',
  '0:add9@4 2:M/0@4 0:maj7@4 2:M/0@4 9:m7@4 7:M@4 5:add9@4 7:sus4@4', 'Staunen, Entdeckung, Neugier', ['harfe_welle', 'holz_staccato'], 'T_kleinstadt', 'A', 1, 'A',
  'D-Dur über C bringt das lydische F♯ (Staunen, Flug); danach erdet die Kadenz.', 'QA2 (Lehman), QA31 (Goldsmith: Explorers, Kinderfantasie)', zwilling=['5>#5', '9>b9'])
H('baumhaus', 'Baumhaus', 'A14', 0.88, 0.52, 'A', 'diatonisch', 'verspielt, chromatischer Bass aufwärts',
  '0:M@4 1:o7@4 2:m7@4 7:7@4 0:M/4@4 5:M@4 6:o7@4 7:7@4', 'Kinderbande, Abenteuerlust', ['kinder_pizz', 'holz_staccato'], 'T_kleinstadt', 'A', 2, 'A',
  'C♯°7 und F♯°7 (vollvermindert) schieben den Bass chromatisch nach oben – verschmitzt, nicht bedrohlich.', 'QA21 (Broughton: Wärme und Humor), eigene Ableitung',
  zwilling=['5>#5', '3>b3'])
H('drachensteigen', 'Drachensteigen', 'A14', 0.97, 0.36, 'A', 'diatonisch', 'pentatonisch, IV und vi',
  '0:69@4 5:add9@4 9:m7@4 7:M@4 0:69/4@4 5:M@4 7:sus4@4 7:add9@4', 'Wind, Spiel, Lebensfreude', ['aufbruch_achtel', 'harfe_welle'], 'T_kleinstadt', 'A', 2, 'A',
  'Durchgehend pentatonisch gefärbte Klänge; die Dominante mit None statt Septime.', 'eigene Ableitung')

# ================================================================ A15 Schicksalsschlag
H('schicksal', 'Schicksalsschlag', 'A15', 0.08, 0.80, 'A', 'diatonisch', 'Moll mit neapolitanischem Sextakkord',
  '0:m@4 8:M@4 1:M/5@4 7:7@4 0:m@4 5:m/8@4 7:sus4@4 7:7b9@4', 'Tragödie, Schicksalsschlag', ['drama_ostinato', 'pauke_drama'], 'T_drama', 'A', 1, 'A',
  'D♭/F (neapolitanischer Sextakkord) vor der Dominante, Fm/A♭ als schwerer Vorhalt: tragische Kadenz in großer Lage.', 'Standardharmonik, eigene Ableitung')
H('verlust', 'Verlust', 'A15', 0.12, 0.90, 'A', 'chromatisch-mediantisch', 'Moll-Medianten, Tutti',
  '0:m@4 8:m@4 0:m@4 4:M@4 9:m@4 5:m@4 7:sus4@4 7:M@4', 'Schmerz, Fassungslosigkeit', ['pauke_drama', 'hymnus_halbe'], 'T_drama', 'A', 2, 'A',
  'c-Moll und as-Moll pendeln (gemeinsamer Ton E♭), E-Dur reißt auf, dann Rückkehr über a- und f-Moll.', 'QA2, K27')
H('tragoedie', 'Tragödie', 'A15', 0.04, 0.70, 'A', 'diatonisch', 'Moll mit halbverminderter ii und Dominante',
  '0:m@4 5:m/8@4 2:ø7@4 7:7@4 8:M@4 3:M/7@4 5:m@4 7:7sus4@4', 'Klage, unabwendbares Leid', ['drama_ostinato', 'hymnus_halbe'], 'T_drama', 'A', 2, 'A',
  'Moll-Kadenz mit Dø7 (halbvermindert), dann ♭VI und ♭III⁶₄ als zweite, breitere Klage.', 'QA25 (Horner: tragisches Melodram), eigene Ableitung')

# ================================================================ A16 Gefahr
H('gefahr', 'Gefahr', 'A16', 0.24, 0.64, 'A', 'chromatisch-dissonant', 'Moll-Ostinato mit vollvermindertem Septakkord',
  '0:m@4 6:o7@4 0:m@4 1:M@4 0:m@4 6:o7@4 8:M@4 7:7b9@4', 'Gefahr, Bedrohung', ['drama_ostinato', 'trommel_abenteuer'], 'T_drama', 'A', 1, 'A',
  'F♯°7 (vollvermindert, Tritonus zum Grundton) und D♭-Dur umkreisen c-Moll; G7(♭9) schließt.', 'eigene Ableitung, QA30 (Western-Gefahrtopoi)')
H('sturm_ueber_feldern', 'Sturm über den Feldern', 'A16', 0.30, 0.72, 'A', 'modal', 'äolische Kette ♭VI–♭VII–i',
  '0:m@4 8:M@4 10:M@4 0:m@4 5:m@4 8:M@4 7:sus4@4 7:M@4', 'Naturgewalt, Kampf gegen das Wetter', ['copland_332', 'pauke_drama'], 'T_aufbruch', 'A', 2, 'A',
  'Äolische Stufen in kräftigen Dreiklängen; die Copland-Akzentgruppen treiben voran.', 'QA33/QA6, eigene Ableitung')
H('verfolgung', 'Verfolgung', 'A16', 0.18, 0.58, 'A', 'chromatisch-mediantisch', 'Moll-Dreiklänge im Kleinterzabstand',
  '0:m@4 3:m@4 6:m@4 9:m@4', 'Jagd, Atemlosigkeit', ['drama_ostinato', 'trommel_abenteuer'], 'T_drama', 'B', 2, 'A',
  'c-, es-, fis- und a-Moll: der Kleinterzzyklus (oktatonischer Rahmen) treibt ohne Ziel.', 'QA2 (Lehman), eigene Analyse')

# ================================================================ A17 Abenteuer
H('abenteuer', 'Abenteuer', 'A17', 0.42, 0.76, 'A', 'modal', 'mixolydisch-dorisch, Copland-Rhythmus',
  '0:M@2 10:M@2 0:M@4 5:M@2 3:M@2 10:M@4 0:M@2 7:M/11@2 9:m@2 5:M@2 7:sus4@4 7:M@4', 'Aufbruch, Entschlossenheit', ['copland_332', 'trommel_abenteuer'],
  'T_aufbruch', 'A', 1, 'A',
  '♭VII und ♭III als modale Farben im schnellen Harmonierhythmus; dazu Akzentgruppen 3+3+2.', 'QA3 (Coplandeske Westernmusik bei Williams), QA35')
H('ritt_ueber_die_ebene', 'Ritt über die Ebene', 'A17', 0.36, 0.82, 'A', 'modal', 'Quintklänge in Parallelen, ♭VII',
  '0:5@2 2:5@2 3:5@2 5:5@2 7:5@4 5:5@2 3:5@2 0:sus4@4 10:sus2@4 0:5@4 7:sus4@4', 'Galopp, Weite in Bewegung', ['praerie_galopp', 'copland_332'], 'T_aufbruch', 'A', 2, 'B',
  'Parallele leere Quinten auf den Stufen der Moll-Skala – das Verfahren ist für Copland belegt (Billy the Kid, Beginn); die Folge hier ist frei.',
  'QA6 (Kleppinger: Quintparallelen), QA8')
H('entschlossenheit', 'Entschlossenheit', 'A17', 0.48, 0.70, 'A', 'modal', 'mixolydische und äolische Leihstufen',
  '0:M@4 3:M@4 10:M@4 5:M@4 0:M@4 8:M@4 10:M@4 0:M/7@4', 'Entschluss, fester Schritt', ['aufbruch_achtel', 'blech_ruf'], 'T_aufbruch', 'A', 2, 'A',
  'Kräftige Dur-Dreiklänge auf ♭III, ♭VII, ♭VI: Moll-Leihstufen in Dur geben Kraft statt Trauer.', 'K11, eigene Ableitung')

# ================================================================ A18 Überwindung
H('ueberwindung', 'Überwindung', 'A18', 0.56, 0.90, 'A', 'chromatisch-mediantisch', 'Dur-Medianten aufwärts, Durchbruch',
  '0:M@4 4:M@4 8:M@4 0:M@4 5:M@4 5:m@4 7:sus4@4 7:M@4', 'Durchbruch, Überwindung', ['grosse_aufloesung', 'blech_ruf'], 'T_hymnus', 'A', 1, 'B',
  'C–E–A♭–C: der hexatonische Großterzzyklus der Dur-Dreiklänge als Moment des Staunens, dann IV–iv–V mit Vorhalt (gemischte Plagalfarbe statt Western-Halbschluss).', 'QA2 (Lehman: pantriadisches Staunen)')
H('durchbruch', 'Durchbruch', 'A18', 0.62, 0.96, 'A', 'diatonisch', 'Dominantpedal-Steigerung, dann I',
  '0:M/7@4 5:M/7@4 9:m/7@4 7:7sus4@4 0:M/7@4 2:m7/7@4 7:7@4 0:add9@4', 'Steigerung, Ziel in Sicht', ['grosse_aufloesung', 'hymnus_viertel'], 'T_hymnus', 'A', 2, 'A',
  'Sieben Akkorde über G im Bass bauen Spannung auf; erst der letzte erreicht die Tonika.', 'eigene Ableitung')
H('kampf_um_die_farm', 'Kampf um die Farm', 'A18', 0.48, 0.86, 'A', 'hybrid', 'Moll → Dur über ♭VI–♭VII',
  '0:m@4 5:m@4 8:M@4 10:M@4 0:m@4 8:M@4 10:M@4 0:M@4', 'Kampf, Wendung zum Guten', ['copland_332', 'pauke_drama'], 'T_drama', 'A', 2, 'A',
  'Zweimal derselbe Anlauf ♭VI–♭VII: beim ersten Mal zurück nach Moll, beim zweiten Mal in Dur.', 'eigene Ableitung')

# ================================================================ A19 Heimkehr
H('heimkehr_am', 'Heimkehr', 'A19', 0.72, 0.70, 'XA', 'diatonisch', 'Hymnus mit Moll-Plagal und Vorhalt',
  '0:M@4 5:M@4 9:m7@4 5:m@4 0:M/7@4 7:sus4@2 7:M@2 0:add9@4 5:add9/0@4', 'emotionale Heimkehr', ['hymnus_halbe', 'gitarre_strum'], 'T_hymnus', 'A', 1, 'B',
  'IV und iv nacheinander, I⁶₄ mit Quartvorhalt, Schluss auf IV über Tonika-Pedal: Heimkehr mit Tränen.', 'K10, QA4/QA5 (Hymnodik, lyrisches Horn im Pastoraltopos)',
  zwilling=['5>#5', '9>b9'])
H('versoehnung', 'Versöhnung', 'A19', 0.66, 0.64, 'A', 'diatonisch', 'Septnonklänge mit Terzbass',
  '5:maj9@4 0:M/4@4 9:m7@4 0:M/7@4 2:m9@4 7:9sus4@4 0:add9@8', 'Versöhnung, Umarmung', ['klavier_wiege', 'hymnus_halbe'], 'T_erinnerung', 'A', 2, 'A',
  'Fmaj9 und C/E teilen drei Töne (C, E, G); die Kadenz bleibt im Quartvorhalt und landet weich auf Cadd9.', 'QA16, eigene Ableitung')
H('licht_im_fenster', 'Licht im Fenster', 'A19', 0.78, 0.62, 'A', 'chromatisch-mediantisch', 'Dur-Medianten III und ♭VI als Wärmeschübe',
  '0:add9@4 4:M/8@4 9:m@4 5:M@4 8:M@4 0:M/7@4 7:sus4@4 7:M@4', 'Ankunft bei Nacht, Licht im Haus', ['hymnus_halbe', 'klavier_wiege'], 'T_hymnus', 'A', 2, 'A',
  'E-Dur (III) und A♭-Dur (♭VI) umrahmen die Tonika von beiden Seiten – helle chromatische Medianten als Wärmeschübe, nicht als Bedrohung.', 'QA2 (Lehman), K27')
H('staunende_ankunft', 'Staunende Ankunft', 'A19', 0.82, 0.58, 'A', 'chromatisch-mediantisch', 'chromatisch umgelenkte Kadenz (Dominante → Dur-Mediante)',
  '0:add9@4 2:m7@4 7:7@4 4:M@4 9:m@4 5:M@4 7:sus4@4 7:M@4', 'Ankunft, Staunen, Wunder', ['harfe_welle', 'hymnus_halbe'], 'T_hymnus', 'B', 2, 'B',
  'G7 löst sich nicht nach C, sondern nach E-Dur auf (gemeinsamer Ton B bzw. G→G♯): eine chromatisch umgelenkte Kadenz als Moment des Staunens; '
  'über a-Moll und F kehrt die Periode in die globale Tonart zurück.', 'QA37 (Lehman 2013: CMCR in Kinderfilmen von Williams)')
H('familienfest', 'Familienfest', 'A19', 0.86, 0.70, 'A', 'diatonisch', 'Dur mit Nebendominante zur VI, Sus-Dominante',
  '0:add9@4 5:M@4 0:M/4@4 2:m7@4 0:M/7@4 4:7/8@4 9:m7@4 7:9sus4@4', 'Familienfest, Wiedersehen', ['aufbruch_achtel', 'besen_puls'], 'T_kleinstadt', 'A', 2, 'A',
  'Kadenz mit Terzbass und E7/G♯; der Schluss bleibt im 9sus4 offen, damit die Freude weiterläuft.', 'eigene Ableitung', zwilling=['5>#5', '9>b9'])

# ================================================================ A20 Triumph und Erfüllung
H('triumph', 'Triumph', 'A20', 0.90, 0.88, 'A', 'modal', '♭VII–IV–I, große Lage',
  '0:M@4 10:M@4 5:M@4 0:M@4 10:M@4 5:M/9@4 7:sus4@4 7:7@4', 'Triumph, Sieg', ['grosse_aufloesung', 'blech_ruf'], 'T_hymnus', 'A', 1, 'A',
  'Die subtonale Kadenz ♭VII–IV–I als Siegesgeste; die Periode endet mit Quartvorhalt und Dominantseptakkord.', 'K11, QA23 (The Natural: aufsteigende Blechfanfare)')
H('hymne_der_ebene', 'Hymne der Ebene', 'A20', 0.84, 0.94, 'A', 'diatonisch', 'Choral-Tutti, Plagal-Amen',
  '0:M@4 5:M/9@4 10:M@4 5:M@4 0:M/4@4 2:m7@4 7:sus4@2 7:M@2 5:add9/0@4', 'Erfüllung, Gemeinschaft', ['hymnus_viertel', 'grosse_aufloesung'], 'T_hymnus', 'A', 2, 'B',
  'Vollstimmiger Choral mit ♭VII als hellem Umweg; die Periode schließt mit Fadd9 über C als Amen.', 'QA4/QA35 (Hymnenidiom), QA7')
H('erfuellung', 'Erfüllung', 'A20', 0.96, 0.80, 'A', 'diatonisch', 'Dominant-Vorhalte → Tonika mit 6/9',
  '7:sus4@4 7:9sus4@4 7:7@4 0:69@8 5:maj7@4 5:m6@4 0:add9@4', 'große Erfüllung, Tränen der Freude', ['grosse_aufloesung', 'harfe_welle'], 'T_hymnus', 'A', 2, 'A',
  'Drei Stufen der Dominantspannung, Auflösung in C6/9, danach IV und iv als Nachhall.', 'K10, eigene Ableitung')
