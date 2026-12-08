"""X-MAS – Morphing-Familien, Intensitätsleitern und Rhythmus-Morphs (Forschungsformat).
Zustände sind OPTIONALE Zwischenstufen. Jede Familie enthält zusätzlich den berechneten Direktsprung (Start → Ziel),
damit der Anwender jederzeit springen, umkehren oder abbrechen kann.
"""
MF = []


def F(key, name, typ, von, nach, states, rhythmus, motivik, plaus, kommentar, pedal=None, stufe='A', pflicht=False):
    MF.append(dict(key=key, name=name, typ=typ, von=von, nach=nach, states=states, rhythmus=rhythmus, motivik=motivik,
                   plausibilitaet=plaus, kommentar=kommentar, pedal=pedal, stufe=stufe, pflicht=pflicht))

# --- die acht ausdrücklich geforderten Beziehungen
F('XF01', 'Melancholie → Geborgenheit', 'Moll → Dur mit None-Polster', 'leere_strasse', 'kerzenlicht',
  '0:madd9@8 0:add9@8', 'atem bleibt → klavier_arpeggio blendet ein', 'einsamkeit_solo → kerzenlicht_melodie (gleicher Anfangston-Bereich)',
  'sehr hoch', 'Nur die Terz steigt (E♭ → E); Grundton, None und Quinte klingen weiter. Pedal C bleibt.', pedal=[0], pflicht=True)
F('XF02', 'Mystik → Weihnachtszauber', 'Farbton hinzufügen', 'eulenruf', 'glanzschleife',
  '8:M@4 8:maj7@4', 'atem → wiener_walzer_triolen', 'eulenruf_motiv → walzerzauber (Fragment, dann Walzer)',
  'hoch', 'Der dunkle A♭-Dreiklang erhält die große Septime G und wird zur Glanzfarbe; keine Stimme springt.', pflicht=True)
F('XF03', 'Einsamkeit → Hoffnung', 'terzlos → ausformuliert', 'einsame_laterne', 'heimkehr',
  '0:5@8 0:sus2@4 0:add9@4', 'stille_glocke → klavier_arpeggio', 'tauben_frage → hoffnung_antwort (Call-and-Response)',
  'sehr hoch', 'Aus der leeren Quinte wächst erst die None, dann die große Terz.', pflicht=True)
F('XF04', 'Spieluhr → orchestrales Scherzo', 'Textur- und Rhythmuswechsel bei gemeinsamer Tonika', 'funkelnder_stern', 'familien_scherzo',
  '0:add9@4 0:M@4', 'spieluhr_8 → celesta_16 → scherzo_holz', 'schneeflocke → scherzo_kichern (Diminution, Oktav-Echo)',
  'hoch', 'Harmonisch fast identisch (None fällt in den Grundton); die Verwandlung geschieht in Register, Artikulation und Rhythmus.', pflicht=True)
F('XF05', 'Pastorale Ruhe → lyrische Bewegung', 'Farbtonwanderung über gleichem Grundton', 'schneefeld', 'standardbogen',
  '0:69@8 0:maj7@4 0:7@4', 'pastoral_bass → klavier_arpeggio', 'americana_weite → kerzenlicht_melodie',
  'hoch', 'Sexte und None weichen der großen Septime (A → B, D → C), dann sinkt diese zur kleinen (B → B♭); Grundton, Terz und Quinte klingen weiter.', pflicht=True)
F('XF06', 'Ruhige Wärme → große Festlichkeit', 'modale Kadenz, Lage öffnen', 'amen_heimat', 'festliche_ankunft',
  '0:M@4 8:M@2 10:M@2 0:M@4', 'kirchen_puls → festliche_steigerung → schellen_festlich', 'hymnus_schritt → festfanfare (instrumentaler Aufbau O08)',
  'hoch', 'Dieselbe Tonika; ♭VI–♭VII als festlicher Anlauf, die Schichten kommen additiv hinzu.', pflicht=True)
F('XF07', 'Bedrohung → Rettung', 'Endungstausch (Moll → Dur)', 'einbrecher', 'rettung',
  '8:M@4 10:M@4 0:M@8', 'pizz_schleichen → heroischer_auftakt', 'schleichmotiv → vorfreude_auftakt (Endung „jubel“)',
  'sehr hoch', 'Der äolische Anlauf ♭VI–♭VII landet auf Dur statt auf Moll – der Umschwung in einem Akkord.', pflicht=True)
F('XF08', 'Nostalgie → emotionale Heimkehr', 'retrospektive Kadenz', 'goldene_leinwand', 'heimkehr',
  '2:m7@4 2:ø7@4 7:7@4 0:add9@4', 'klavier_arpeggio → kirchen_puls', 'bittersuesse_wendung → heimkehr_bogen',
  'sehr hoch', 'Dm⁷ trübt sich zu Dø⁷, G⁷ löst in Cadd9: Rückblick wird Ankunft.', pflicht=True)

# --- weitere Familien
F('XF09', 'Wintermärchen → Spuk', 'chromatische Innenstimme', 'wintermaerchen', 'schleichende_celesta',
  '0:m@4 0:mMaj7@4 0:m7@4', 'walzer_zyklus → pizz_schleichen', 'maerchenbeginn → schleichmotiv', 'hoch',
  'Die Moll-Tonika bleibt; die große Septime B setzt als neue Stimme ein und sinkt dann nach B♭.')
F('XF10', 'Magische Nacht → Sternenkette', 'Großterz-Mediante über Pedal', 'magische_nacht', 'sternenkette',
  '8:M/0@8 4:M/0@8', 'spieluhr_3achtel → harfe_triolen', 'funkeln → staunen_lydisch', 'hoch',
  'A♭ und G♯ sind derselbe Ton und bleiben liegen; C → B und E♭ → E im Halbtonschritt.', pedal=[0])
F('XF11', 'Kerzenlicht → Moll-Plagal-Seufzer', 'Moll-Plagal', 'kerzenlicht', 'moll_plagal_seufzer',
  '0:add9@4 5:M@4 5:m@4', 'atem → klavier_arpeggio', 'kerzenlicht_melodie (Endung „getruebt“)', 'hoch',
  'Von der Tonika zur IV; beim Wechsel zu deren Moll-Variante trübt sich genau ein Ton (A → A♭).')
F('XF12', 'Schneestille → Magische Nacht', 'Farbton hinzufügen', 'schneestille', 'magische_nacht',
  '0:sus2@8 0:add9@8', 'atem → spieluhr_3achtel', 'einsamkeit_solo → funkeln', 'sehr hoch',
  'Die Terz kommt zum Sekundklang hinzu; die Stille wird zur magischen Nacht.', pedal=[0])
F('XF13', 'Frostlinie → Kirchenlicht', 'Moll-Sextklang → iv⁶ → I⁶₄', 'klischee_frost', 'kirchenlicht',
  '0:m6@8 5:m/8@4 0:M/7@4', 'welle_8 → kirchen_puls', 'seufzer_gegenstimme → carol_zeile', 'mittel',
  'C bleibt liegen, A sinkt nach A♭ (Moll-Subdominante), danach öffnet sich über I⁶₄ der Choral.')
F('XF14', 'Wunderwende → Sternenwunder', 'umgelenkte Kadenz → Mediante', 'wunderwende', 'sternenwunder',
  '7:7@4 8:maj7@4 8:M@4', 'harfe_triolen → schellen_festlich', 'walzerzauber → wunder_aufstieg', 'hoch',
  'G⁷ wird nach A♭ umgelenkt; das maj7 fällt weg und A♭ wird zum Glied der Medianten-Kette.')
F('XF15', 'Dominantpedal → Festlichkeit', 'Auflösung des Dominantpedals', 'dominantpedal_wunder', 'carol_tutti',
  '0:M/7@4 7:7@4 0:M@4', 'festliche_steigerung → kirchen_puls', 'hymnus_schritt (Endung „halbschluss“ → Grundform)', 'sehr hoch',
  'I⁶₄ – V⁷ – I: die aufgebaute Spannung löst sich in den Choral.')
F('XF16', 'Scherzo → Abenteuer', 'modale Färbung', 'familien_scherzo', 'kindliches_abenteuer',
  '0:M@2 3:M@2 10:M@4', 'scherzo_holz → schlitten_galopp', 'scherzo_kichern → abenteuer_ruf', 'hoch',
  'Die Dur-Tonika öffnet sich zu ♭III und ♭VII: aus Trubel wird Abenteuer.')
F('XF17', 'Abenteuer → Wintersturm', 'Dur → Moll (P), äolische Kette', 'kindliches_abenteuer', 'wintersturm',
  '0:M@2 0:m@2 10:M@2 8:M@2', 'schlitten_galopp → sturm_wirbel', 'abenteuer_ruf → sturm_motiv', 'hoch',
  'Nur die Terz kippt (E → E♭), dann fällt der Bass in den Sturm.')
F('XF18', 'Wintersturm → Rettung', 'äolischer Anlauf → Dur', 'wintersturm', 'rettung',
  '8:M@2 10:M@2 0:M@4', 'sturm_wirbel → heroischer_auftakt', 'sturm_motiv → vorfreude_auftakt', 'sehr hoch',
  'Derselbe Anlauf ♭VI–♭VII wie im Sturm, aber die Tonika erscheint in Dur.')
F('XF19', 'Nachtzug → festliche Ankunft', 'Pedal löst sich', 'lokomotive_nacht', 'festliche_ankunft',
  '8:M/0@4 10:M/0@4 0:M@4', 'lokomotive → schellen_festlich', 'abenteuer_ruf → festfanfare', 'hoch',
  'Die äolischen Stufen über dem Pedal münden in die Dur-Tonika; das Ostinato wird zum Glockenjubel.')
F('XF20', 'Bittersüß → Heimkehr', 'Moll-Plagal → Kadenz', 'bittersuesser_stich', 'heimkehr',
  '5:M@2 5:m@2 0:M/7@4 7:sus4@2 7:7@2', 'klavier_arpeggio → kirchen_puls', 'bittersuesse_wendung → heimkehr_bogen', 'hoch',
  'IV–iv führt über I⁶₄ und den Quartvorhalt in die Heimkehr-Kadenz.')
F('XF21', 'Mondglanz → Kerzenlicht', 'lydisch → ionisch über Pedal', 'mondglanz_lydisch', 'kerzenlicht',
  '2:M/0@8 0:maj7@8 0:M6@8', 'harfe_triolen → atem', 'staunen_lydisch → kerzenlicht_melodie', 'sehr hoch',
  'F♯ löst sich nach G auf, die D-Dur-Töne sinken in die Tonika, E setzt ein; danach sinkt die Septime B nach A: vom Schweben ins Kerzenlicht.', pedal=[0])
F('XF22', 'Tin-Pan-Wärme → Zauberwalzer', 'Kadenz → Mediante', 'tin_pan_waerme', 'schneekugel_walzer',
  '7:7@2 0:M@2 3:M@4', 'klavier_arpeggio → walzer_zyklus', 'vorfreude_auftakt → walzerzauber', 'hoch',
  'V⁷–I, dann die Mediante ♭III als Märchen-Ausflug.')
F('XF23', 'Gefrorener See → Nordlicht', 'Farbton weg, Tarnhelm-Schritt', 'gefrorener_see', 'nordlicht',
  '0:madd9@8 0:m@4 8:m@4', 'schneetupfer → harfe_triolen', 'einsamkeit_solo → eulenruf_motiv', 'hoch',
  'Die None fällt weg, dann rückt c-Moll nach a♭-Moll (gemeinsamer Ton E♭).')
F('XF24', 'Kaminzimmer → Vorfreude', 'Kadenz → chromatischer Aufstieg', 'kaminzimmer_kreis', 'schritt_ins_licht',
  '7:7@4 0:M@4 1:o7@4', 'klavier_arpeggio → tuba_tapsen', 'kerzenlicht_melodie → vorfreude_auftakt', 'hoch',
  'G⁷–C, dann C♯°7: der Bass beginnt zu steigen.')
F('XF25', 'Heimkehr → Hymnenbass', 'Kadenz → Romanesca-Bass', 'heimkehr', 'hymnenbass',
  '7:7@2 0:M@2 7:M/11@4', 'kirchen_puls → feierliches_ostinato', 'heimkehr_bogen → hymnus_schritt', 'sehr hoch',
  'V⁷–I und I–V⁶: der stufig fallende Hymnenbass beginnt aus der Auflösung heraus.')
F('XF26', 'Stilles Zuhause → Spukhaus (dunkle Nachbarschaft)', 'Pedal bleibt, Oberstruktur trübt', 'stilles_zuhause', 'schleichende_celesta',
  '5:m/0@4 0:m@4 0:mMaj7@4', 'atmender_bass → pizz_schleichen', 'kerzenlicht_melodie → schleichmotiv', 'mittel',
  'C bleibt liegen, A♭ sinkt nach G und F nach E♭; danach setzt die große Septime B als neue Stimme ein. Mittlere Plausibilität: großer Farbsprung von Geborgenheit zu Spuk.')

LEITERN = [
    ('XL1', 'Geborgenheit → Fest', [0, 4, 7], ['kerzenlicht', 'amen_heimat', 'stilles_zuhause', 'kirchenlicht', 'kaminzimmer_kreis', 'tin_pan_waerme',
                                                'schritt_ins_licht', 'heimkehr', 'carol_tutti', 'festliche_ankunft']),
    ('XL2', 'Einsamkeit → Hoffnung → Heimkehr', [0, 7], ['schneestille', 'leere_strasse', 'einsame_laterne', 'klischee_frost', 'bittersuesser_stich',
                                                         'schritt_ins_licht', 'heimkehr', 'festliche_ankunft']),
    ('XL3', 'Zauber → Spuk → Rettung', [0, 7], ['magische_nacht', 'wintermaerchen', 'schleichende_celesta', 'einbrecher', 'wintersturm', 'rettung']),
    ('XL4', 'Vorfreude → Fest', [0, 4, 7], ['kaminzimmer_kreis', 'tin_pan_waerme', 'schritt_ins_licht', 'familien_scherzo', 'kindliches_abenteuer', 'glockenjubel']),
    ('XL5', 'Magie wächst', [0, 4, 7], ['mondglanz_lydisch', 'sternenkette', 'aufziehende_spieluhr', 'lichtwechsel', 'glanzschleife', 'sternenwunder']),
]

RMORPH = [
    ('XR1', 'Spieluhr → Scherzo', ['spieluhr_8', 'celesta_16', 'scherzo_holz']),
    ('XR2', 'Bass: liegend → festlich bewegt', ['bass_lang', 'atmender_bass', 'pastoral_bass', 'feierliches_ostinato']),
    ('XR3', 'Fläche → Festblock', ['atem', 'atem_versetzt', 'kirchen_puls', 'schellen_festlich']),
    ('XR4', 'Arpeggio: schwebend → lyrisch', ['schwebe_arpeggio', 'welle_8', 'klavier_arpeggio']),
    ('XR5', 'Metall: Stille → Fest', ['stille_glocke', 'herzschlag_metall', 'schellen_achtel', 'schlitten_galopp', 'festliche_steigerung']),
    ('XR6', 'Schleichen → Abenteuer', ['countdown', 'pizz_schleichen', 'tuba_tapsen', 'trommel_abenteuer']),
    ('XR7', 'Triolisch: Wiege → Walzer', ['wiege_68', 'harfe_triolen', 'wiener_walzer_triolen']),
    ('XR8', 'Nachtzug → Sturm', ['lokomotive', 'sturm_wirbel']),
]
