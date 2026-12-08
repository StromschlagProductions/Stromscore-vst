"""CINEMATIC AMERICANA – Morphing-Familien, Intensitätsleitern und Rhythmus-Morphs (Forschungsformat).
Zustände sind OPTIONALE Zwischenstufen. Jede Familie enthält zusätzlich den berechneten Direktsprung (Start → Ziel),
damit der Anwender jederzeit springen, umkehren oder abbrechen kann. Alle Familien funktionieren bei UNRUHE 0.
Die Kommentare wurden gegen die berechneten Stimmbewegungen (Kapitel 08) abgeglichen.
"""
MF = []


def F(key, name, typ, von, nach, states, rhythmus, motivik, plaus, kommentar, pedal=None, stufe='A', pflicht=False):
    MF.append(dict(key=key, name=name, typ=typ, von=von, nach=nach, states=states, rhythmus=rhythmus, motivik=motivik,
                   plausibilitaet=plaus, kommentar=kommentar, pedal=pedal, stufe=stufe, pflicht=pflicht))

# --- die dreizehn ausdrücklich genannten Beziehungen
F('AF01', 'Einsamkeit → Geborgenheit', 'Moll → Dur über Pedal (Terzwechsel)', 'einsame_landstrasse', 'veranda_abend',
  '0:madd9@8 0:add9@8', 'praerie_atem bleibt → gitarre_picking blendet ein', 'einsames_horn → hoffnungsantwort (Frage–Antwort)',
  'sehr hoch', 'Nur die Terz steigt (E♭ → E); Grundton, None und Quinte klingen weiter, das Pedal C bleibt.', pedal=[0], pflicht=True)
F('AF02', 'Verlust → Hoffnung', 'terzlos → ausformuliert', 'verlassene_farm', 'stille_sehnsucht',
  '0:5@8 0:sus2@4 0:add9@4', 'quint_bordun → klavier_teppich', 'weite_quinte (Fragment O01) → sehnsuchtsbogen',
  'sehr hoch', 'Aus der leeren Quinte wächst erst die None (D), dann die große Terz (E); keine Stimme springt.', pflicht=True)
F('AF03', 'Weite Landschaft → Bewegung', 'Farbton hinzu, Bass beginnt zu gehen', 'weite_praerie', 'landstrasse_aufbruch',
  '0:sus2@4 0:add9@4 0:M@8', 'praerie_atem → rubato_332 → aufbruch_achtel', 'weite_quinte → aufbruchsruf (Diminution O06)',
  'hoch', 'Die Terz kommt zum Sekundklang hinzu, dann fällt die None weg; die Bewegung entsteht im Rhythmus, nicht in der Harmonie.', pflicht=True)
F('AF04', 'Kindheitserinnerung → Familienidylle', 'Dominantpedal löst sich', 'erinnerung_sommer', 'grossmutters_kueche',
  '0:M/7@4 7:sus4@2 7:M@2 0:M@8', 'klavier_wiege bleibt → dezimen_bass', 'sehnsuchtsbogen (Endung „heimkehr“) → klischee_gegenstimme',
  'hoch', 'Der erinnerte Quartsextklang wird über den Quartvorhalt zur echten Tonika: der Bass fällt von G nach C.', pflicht=True)
F('AF05', 'Melancholie → emotionale Wärme', 'Farbton weg, Terz hellt auf', 'regen_am_fenster', 'stiller_teich',
  '0:m9@4 0:madd9@4 0:add9@8', 'grusin_klavier → klavier_wiege', 'regen_motiv → abendlied',
  'sehr hoch', 'Zuerst verschwindet die Septime B♭, dann steigt die Terz E♭ nach E; C, D und G klingen durch.', pflicht=True)
F('AF06', 'Pastorale Ruhe → kindliches Abenteuer', 'Farbton weg, Textur und Rhythmus wechseln', 'sommernachmittag', 'baumhaus',
  '0:69@4 0:add9@4 0:M@8', 'gitarre_picking → kinder_pizz → holz_staccato', 'sommerflug → kinderlied_hell (Sequenz O09)',
  'hoch', 'Die Sexte A weicht (eine Stimme nach C, eine nach D), dann teilt sich die None D nach C und E: die Harmonie wird schlichter, das Abenteuer kommt aus Register und Artikulation.', pflicht=True)
F('AF07', 'Heimkehr → große emotionale Auflösung', 'Dominant-Vorhalte → 6/9-Tonika', 'heimkehr_am', 'erfuellung',
  '7:sus4@2 7:7@2 0:69@4', 'hymnus_halbe → grosse_aufloesung', 'heimkehr_hymne (Endung „aufgeloest“) → erfuellungsbogen (Aufbau O08)',
  'sehr hoch', 'Der Quartvorhalt löst sich in die Terz B, die Septime F tritt dazu; die Auflösung öffnet in C6/9.', pflicht=True)
F('AF08', 'Intime Klaviermusik → orchestrale Entwicklung', 'Kadenz bei gleichbleibender Tonika, Lage öffnet sich', 'stiller_teich', 'hymne_der_ebene',
  '0:add9@4 5:add9@4 7:sus4@4 0:M@4', 'klavier_wiege → hymnus_viertel → grosse_aufloesung', 'abendlied → praerie_hymne (Hymnisierung O15, Aufbau O08)',
  'hoch', 'Harmonisch eine schlichte Kadenz mit Vorhalt; die Verwandlung geschieht durch Schichten (Rollenkurven), nicht durch neue Akkorde.', pflicht=True)
F('AF09', 'Ruhige Bordunharmonik → lyrische Bassbewegung', 'Pedal löst sich in stufigen Bass', 'abendlicht_fluss', 'brief_von_zuhause',
  '0:M6@4 0:M@4 7:M/2@4 0:M/4@4', 'quint_bordun → pastoral_bass_am → dezimen_bass', 'abendlied → sehnsuchtsbogen',
  'hoch', 'Die Sexte A sinkt nach G (eine weitere Stimme rückt von G nach E), dann beginnt der Bass zu steigen (C–D–E); G bleibt in den Oberstimmen durchgehend liegen.', pflicht=True)
F('AF10', 'Offene Quinten → warme ausformulierte Akkorde', 'terzlos → add9', 'fernes_gewitter', 'veranda_abend',
  '0:5@4 0:sus2@4 0:add9@8', 'quint_bordun → gitarre_picking', 'praerie_ruf → veranda_frage', 'sehr hoch',
  'Zur leeren Quinte treten nacheinander None und Terz; Grundton und Quinte bleiben, das Pedal bleibt.', pflicht=True)
F('AF11', 'Moll-Plagalharmonik → hymnische Erhebung', 'iv⁶ → I⁶₄ → Vorhalt → I', 'bittersuesse_nostalgie', 'hymne_der_ebene',
  '5:m6@4 0:M/7@4 7:sus4@4 0:M@4', 'klavier_teppich → hymnus_viertel', 'chromatischer_seufzer → praerie_hymne', 'hoch',
  'A♭ sinkt nach G, F nach E, D nach C; C bleibt liegen. Danach Quartvorhalt D–E über dem Bass F–G–G–C: Moll-Schatten wird Choral.', pflicht=True)
F('AF12', 'Unsicherheit → Entschlossenheit', 'P-Wechsel → ♭VI–♭VII–I', 'zweifel', 'entschlossenheit',
  '0:madd9@4 8:M@4 10:M@4 0:M@4', 'rubato_332 → aufbruch_achtel', 'einsames_horn → aufbruchsruf', 'hoch',
  'Der Moll-Klang wird über die äolischen Stufen A♭ und B♭ in Dur geführt; die Terz hellt sich erst im letzten Schritt auf.', pflicht=True)
F('AF13', 'Persönliche Krise → emotionale Überwindung', 'hexatonischer Weg Moll → Dur', 'schicksal', 'ueberwindung',
  '0:m@4 8:M@4 4:M@4 0:M@4', 'pauke_drama → grosse_aufloesung', 'schicksal_motiv → triumph_ruf (Endung, Aufbau O08)', 'hoch',
  'c-Moll – A♭ – E – C: jeder Schritt hält einen Ton (C, dann G♯/A♭, dann E); die Krise öffnet sich über das Staunen.', pflicht=True)

# --- weitere Familien
F('AF14', 'Prärie → Morgendämmerung', 'Farbton hinzu', 'weite_praerie', 'polychord_morgen',
  '0:sus2@8 0:add9@8', 'praerie_atem → harfe_welle', 'weite_quinte → entdeckung_lydisch (Fragment)', 'sehr hoch',
  'Die Terz E tritt als neue Stimme hinzu; alle anderen Töne bleiben.', pedal=[0])
F('AF15', 'Landstraße → Zugfenster', 'Moll → Dur', 'einsame_landstrasse', 'zugfenster',
  '0:m@4 0:madd9@4 0:add9@8', 'klavier_einzeln → klavier_teppich', 'einsames_horn (Endung „aufgehellt“)', 'hoch',
  'Eine Stimme gleitet von E♭ zur None D, eine neue Stimme verdoppelt C; danach steigt die verbliebene Terz E♭ nach E.')
F('AF16', 'Kleinstadt → unheimliche Kleinstadt', 'Dur → übermäßig → hexatonischer Pol', 'kleinstadt', 'leere_hauptstrasse',
  '0:M@4 0:aug@4 4:M/0@8', 'kleinstadt_marsch → uhr_ticken', 'kleinstadt_pfiff → schatten_motiv', 'mittel',
  'G steigt nach G♯, dann C nach B: aus C-Dur wird über C+ ein E-Dur-Klang über C – die vertraute Straße verfremdet sich. '
  'Mittlere Plausibilität: großer Farbsprung.')
F('AF17', 'Zweifel → innerer Konflikt', 'Moll-Subdominante → ♭VI maj7', 'zweifel', 'innerer_konflikt',
  '5:m@4 8:maj7@4', 'pastoral_bass_am → dezimen_bass', 'chromatischer_seufzer', 'hoch',
  'A♭ und C bleiben liegen, F sinkt nach E♭ und die große Septime G tritt als neue Stimme hinzu; der Bass geht von F nach A♭.')
F('AF18', 'Gefahr → Abenteuer', 'Moll → Dur über ♭VII', 'gefahr', 'abenteuer',
  '0:m@4 10:M@4 0:M@8', 'drama_ostinato → copland_332', 'gefahr_motiv → aufbruchsruf', 'hoch',
  'c-Moll über B♭-Dur nach C-Dur: kein gemeinsamer Ton, alle Stimmen gleiten in Ganz- und Halbtonschritten; die Terz kehrt als E zurück.')
F('AF19', 'Abenteuer → Triumph', 'subtonale Kadenz', 'abenteuer', 'triumph',
  '10:M@4 5:M@4 0:M@8', 'copland_332 → grosse_aufloesung', 'aufbruchsruf → triumph_ruf', 'sehr hoch', '♭VII–IV–I: dieselbe Geste, größer gesetzt.')
F('AF20', 'Sturm → Kampf um die Farm', 'äolischer Anlauf → Dur', 'sturm_ueber_feldern', 'kampf_um_die_farm',
  '8:M@4 10:M@4 0:M@8', 'pauke_drama → copland_332', 'gewitter_motiv → triumph_ruf', 'hoch',
  'Der Anlauf ♭VI–♭VII endet diesmal in Dur statt in Moll.')
F('AF21', 'Uhr im Flur → Verfolgung', 'Moll → Kleinterzkette', 'uhr_im_flur', 'verfolgung',
  '0:m@4 3:m@4', 'uhr_ticken → drama_ostinato', 'schatten_motiv → gefahr_motiv', 'hoch',
  'c-Moll nach es-Moll: E♭ bleibt, die anderen Stimmen gleiten.')
F('AF22', 'Flussnebel → Abendlicht', 'lydisch → ionisch über Pedal', 'flussnebel', 'abendlicht_fluss',
  '2:add9/0@8 0:maj7@4 0:M6@4', 'harfe_welle → klavier_teppich', 'entdeckung_lydisch → abendlied', 'sehr hoch',
  'E bleibt liegen, F♯ löst sich nach G, D sinkt nach C, A teilt sich nach B und G; danach weicht die Septime B der Sexte A.', pedal=[0])
F('AF23', 'Kornfeld → Würde', 'gleicher Klang, neuer Bass, dann Choral', 'kornfeld_wind', 'wuerde',
  '0:sus2/7@4 7:sus4@4 0:M@8', 'synth_puls → hymnus_halbe', 'weite_quinte → wuerde_melodie', 'hoch',
  'Über G liegt die Fläche, der Quartvorhalt bündelt sie, dann der Choral auf C.')
F('AF24', 'Leere Straße → Schicksal', 'Moll-Medianten → Neapolitaner', 'leere_hauptstrasse', 'schicksal',
  '0:m@8 8:M@4 1:M/5@4', 'herzschlag_tief → pauke_drama', 'schatten_motiv → schicksal_motiv', 'mittel',
  'Vom Pedal-Moll über ♭VI in den neapolitanischen Sextakkord – die Bedrohung wird Tragödie.')
F('AF25', 'Veranda → Kleinstadt', 'Pedal löst sich, Bass beginnt zu gehen', 'veranda_abend', 'kleinstadt',
  '0:M@4 9:m7@4 2:m7@4 7:7@4', 'gitarre_picking → kleinstadt_marsch', 'veranda_frage → kleinstadt_pfiff', 'hoch',
  'Zur Tonika tritt A als neue Stimme (Am7 über A), dann Quintfallkette mit Sekundschritten; der Bass verlässt das Pedal.')
F('AF26', 'Lamento → Versöhnung', 'Moll-Klage → Dur-Septnonklang', 'leeres_klassenzimmer', 'versoehnung',
  '8:maj7@4 5:maj9@4 0:M/4@4 0:add9@4', 'klavier_einzeln → klavier_wiege', 'einsames_horn → hoffnungsantwort', 'hoch',
  'A♭maj7 und Fmaj9 teilen C und G; A♭ steigt nach A, E♭ nach E – der Schmerz wird weich.')
F('AF27', 'Würde → Heimkehr', 'Choral → Hymnus mit Moll-Plagal', 'wuerde', 'heimkehr_am',
  '9:m@4 5:M@4 5:m@4 0:M/7@4', 'hymnus_halbe → hymnus_viertel', 'wuerde_melodie → heimkehr_hymne', 'sehr hoch',
  'a-Moll und F-Dur teilen A und C, E steigt nach F; dann sinkt A nach A♭ (iv) und weiter nach G (I⁶₄).')
F('AF28', 'Schaukelstuhl → Album der Großeltern', 'Dreier bleibt, Harmonik wird jazzig', 'schaukelstuhl', 'album_der_grosseltern',
  '9:m@4 9:m7@4 2:m7@4 7:7@4', 'walzer_veranda bleibt', 'erinnerungssexte_am → warme_gegenstimme', 'hoch',
  'Zur a-Moll-Tonika tritt die Septime G, dann führt die Quintfallkette weiter.')
F('AF29', 'Unheimliches Kinderlied → Sommernachmittag (Rückweg)', 'Tritonus-Pedal → Tonika-Pedal', 'unheimliches_kinderlied', 'sommernachmittag',
  '0:M/6@4 0:M@4 0:69@8', 'uhr_ticken → gitarre_picking', 'kinderlied_verzerrt → sommerflug', 'mittel',
  'Nur der Bass wechselt (F♯ → C), dann treten Sexte und None hinzu. Die Oberstimmen bleiben.')
F('AF30', 'Entdeckung → Überwindung', 'lydisch → Medianten', 'entdeckung', 'ueberwindung',
  '0:maj7@4 4:M@4 8:M@4 0:M@4', 'harfe_welle → grosse_aufloesung', 'entdeckung_lydisch → erfuellungsbogen', 'hoch',
  'Cmaj7 enthält E und B – daraus wird E-Dur; dann die Großterzkette zurück nach C.')

LEITERN = [
    ('AL1', 'Geborgenheit → Erfüllung', [0, 4, 7], ['veranda_abend', 'grossmutters_kueche', 'kleinstadt', 'wuerde', 'heimkehr_am', 'triumph', 'hymne_der_ebene']),
    ('AL2', 'Weite → Abenteuer', [0, 7], ['weite_praerie', 'polychord_morgen', 'kornfeld_wind', 'landstrasse_aufbruch', 'abenteuer', 'ritt_ueber_die_ebene']),
    ('AL3', 'Einsamkeit → Überwindung', [0, 7], ['verlassene_farm', 'einsame_landstrasse', 'innerer_konflikt', 'zweifel', 'entschlossenheit', 'ueberwindung']),
    ('AL4', 'Unheimlich → Gefahr → Schicksal', [0, 3, 7], ['leere_hauptstrasse', 'uhr_im_flur', 'gefahr', 'schicksal', 'verlust']),
    ('AL5', 'Intimes Klavier → Orchester', [0, 4, 7], ['stiller_teich', 'brief_von_zuhause', 'bittersuesse_nostalgie', 'zwei_freunde', 'wuerde', 'heimkehr_am',
                                                     'erfuellung', 'hymne_der_ebene']),
]

RMORPH = [
    ('AR1', 'Weite → Bewegung', ['praerie_atem', 'quint_bordun', 'klavier_teppich', 'aufbruch_achtel', 'copland_332']),
    ('AR2', 'Intimes Klavier → Orchester', ['klavier_einzeln', 'klavier_wiege', 'harfe_welle', 'aufbruch_achtel', 'grosse_aufloesung']),
    ('AR3', 'Bordun → lyrischer Bass', ['quint_bordun', 'pastoral_bass_am', 'dezimen_bass', 'stufenbass']),
    ('AR4', 'Folk: Gitarre → Kleinstadt', ['gitarre_picking', 'folk_schaukel', 'kleinstadt_marsch']),
    ('AR5', 'Hymnus wächst', ['hymnus_halbe', 'hymnus_viertel', 'grosse_aufloesung']),
    ('AR6', 'Unsicherheit → Entschlossenheit', ['herzschlag_tief', 'rubato_332', 'drama_ostinato', 'trommel_abenteuer']),
    ('AR7', 'Triolisch: Wiege → Harfe', ['wiege_68_am', 'triolen_harfe']),
    ('AR8', 'Langsame Verdichtung', ['klavier_teppich', 'langsame_verdichtung', 'aufbruch_achtel']),
]
