"""Morphing-Familien (harmonisch), Intensitätsleitern und Rhythmus-Morphs (Forschungsformat, Phase 2).
Zustände als Akkord-Token mit Dauer. Voicings werden ausgehend vom tatsächlichen Voicing des Quellmodells
mit minimaler Stimmbewegung berechnet und anschließend geprüft (gemeinsame Töne, Halbtonbewegungen).
"""
MF = []


def F(key, name, typ, von, nach, states, rhythmus, plaus, kommentar, pedal=None, stufe='A'):
    MF.append(dict(key=key, name=name, typ=typ, von=von, nach=nach, states=states, rhythmus=rhythmus,
                   plausibilitaet=plaus, kommentar=kommentar, pedal=pedal, stufe=stufe))

F('MF01', 'Heimat → Nostalgie', 'Moll-Dur / Moll-Plagal', 'herdfeuer', 'erinnerungsdaemmerung',
  '0:M@8 5:M/0@4 5:m/0@4 0:M@8', 'herzschlag dünnt aus → atem; Quinte im Bordun tritt zurück',
  'sehr hoch', 'Nur die Terz der IV sinkt um einen Halbton; Bass und Grundton liegen durchgehend.', pedal=[0])
F('MF02', 'Nostalgie → Elbenwehmut', 'Neo-Riemann L, P', 'erinnerungsdaemmerung', 'ferne_mediante',
  '0:M@8 4:m@4 4:M@4', 'atem → welle_8 (halbe Dichte)', 'hoch',
  'L-Schritt (C→B) macht aus C-Dur e-Moll, P-Schritt (G→G♯) hellt zu E-Dur auf: Mediante ohne Sprung.')
F('MF03', 'Wunder → Fremdheit (korrigiert)', 'Neo-Riemann P, R, P', 'ferne_mediante', 'kleinterz_rotation',
  '0:M@8 0:m@8 3:M@8 3:m@8', 'welle_8 → atem, Arpeggio zieht sich zurück', 'hoch',
  'Korrektur zu Phase 1: Zielklang E♭-Moll wirklich als E♭–G♭–B♭; jeder Schritt bewegt genau eine Tonklasse.')
F('MF04', 'Mystik → Bedrohung', 'Neo-Riemann L, P (Tarnhelm-Klasse)', 'kleinterz_rotation', 'tarnhelm_daemmer',
  '0:m@8 8:M@8 8:m@8', 'atem + stoerung kommt hinzu', 'hoch',
  'c-Moll → A♭-Dur (G→A♭) → a♭-Moll (C→C♭/B): Großterz-Moll-Paar über zwei Einzelschritte.')
F('MF05', 'Bedrohung → Aktion', 'Neo-Riemann R, P + Rhythmusaufbau', 'halbton_sog', 'hammer_wechsel',
  '0:m@8 3:M@4 3:m@4', 'stoerung → luecke → schmiede32', 'hoch',
  'Das Pedal löst sich; harmonisch nur zwei Einzelschritte, die eigentliche Verwandlung leistet der Rhythmus (additive Schichten).')
F('MF06', 'Landschaft → Monument', 'modal → Dur, Oberstimme steigt', 'dorischer_horizont', 'aeolische_kroenung',
  '0:m@8 5:M@8 8:M@4 10:M@4 0:M@8', 'reiter → marsch → kriegsverdichtung', 'sehr hoch',
  'Dorisches Pendel öffnet sich in die äolische Kadenz mit Dur-Schluss; der Grundton C bleibt in einer Stimme bis zum ♭VI.')
F('MF07', 'Melancholie → Hoffnung', 'Vorhalt, Moll-v → Dur-V', 'edle_trauer', 'dur_erloesung',
  '0:m@4 7:sus4@2 7:M@2 0:M@8', 'prozession → hymnenpuls', 'hoch',
  'Der Quartvorhalt entscheidet sich zur Dur-Terz (Leitton) statt zur Moll-Terz; die Tonika wird als Dur erreicht.')
F('MF08', 'Mobilisierung ↔ Maschine', 'Kleinterz-Rückung + Metrumwechsel als Überlagerung', 'aeolischer_schub', 'hammer_wechsel',
  '0:m@8 3:m@8', 'marsch → marsch + schmiede32 (leise) → schmiede32', 'mittel',
  'Zwei Stimmen bewegen sich (C→B♭, G→G♭); der 5er-Zyklus wird überlagert, nicht in den 4/4-Takt gepresst.')
F('MF09', 'Würde → Abgrund', 'Parallelität, Quinte → Tritonus', 'quintsaeulen', 'abgrund_abstieg',
  '10:5@4 8:5@4 7:5@2 6:tt@2', 'archaisch332 bleibt, stoerung kommt hinzu', 'hoch',
  'Parallele Quinten fallen stufig; der letzte Schritt verkleinert die Quinte zum Tritonus.')
F('MF10', 'Niedergang → Verzweiflung', 'Cluster kollabiert in Mollklang', 'pedal_pyramide', 'untergang',
  'CL[1,3,5,7,8,10]/0@4 0:m@2 11:m/0@2', 'stoerung → kriegsverdichtung', 'hoch',
  'Sechs gehaltene Clustertöne ziehen sich auf c-Moll zusammen; zwei Stimmen enden dabei (Schichtabbau), danach chromatischer Fall.', pedal=[0], stufe='B')
F('MF11', 'Hymne ↔ Wandern', 'P, R', 'hymnische_waerme', 'laendliches_kreisen',
  '7:M@4 7:m@2 10:M@2', 'hymnenpuls → dorfschritt', 'sehr hoch',
  'Dur-V trübt sich zu Moll-v und kippt per R-Schritt zur ♭VII: vom Choral zum Volkston.')
F('MF12', 'Alte Fremde → Übermacht', 'additive Sekunden', 'hijaz_bordun', 'sekundmacht',
  '0:M@4 1:M/0@4 CL[0,1,4,7]@4 CL[0,1,3,7]@4', 'harfe_sparsam → hemiole3 → kriegsverdichtung', 'hoch',
  '♭2 der Hijaz-Skala bleibt liegen und wird zum Clusterbestandteil; zuletzt sinkt die Dur-Terz.', pedal=[0], stufe='B')
F('MF13', 'Elbenlicht → Zwielicht', 'hexatonische Brücke', 'ferne_mediante', 'hexatonischer_zyklus',
  '0:M@8 4:m@4 4:M@4', 'welle_8 bleibt', 'hoch', 'Tritt in den hexatonischen Kreis ein, ohne einen Ton zu springen.')
F('MF14', 'Terzlos → Dur', 'offen → ausformuliert', 'terzlose_schwebe', 'herdfeuer',
  '0:sus2@4 0:add9@4 0:M@8', 'atem → musette', 'sehr hoch', 'Die Terz tritt neben die None, dann löst die None in die Terz.', pedal=[0])
F('MF15', 'Terzlos → Moll', 'offen → ausformuliert', 'leere_ebene', 'versunkene_halle',
  '0:5@8 0:sus4@8 0:m@8', 'atem bleibt', 'hoch', 'Quartvorhalt sinkt zur kleinen Terz: dunkle Färbung ohne Sprung.', pedal=[0])
F('MF16', 'Quarten → Dreiklang', 'quartal → tertial', 'quartenturm', 'lydische_lichtung',
  '0:7sus4@8 0:sus4@8 0:M@8', 'glocken → harfe_sparsam', 'hoch',
  'Septime fällt weg, dann löst der Quartvorhalt zur großen Terz: Stein wird Licht.', pedal=[0])
F('MF17', 'Moll → Dur mit None-Polster', 'P mit Farbton', 'sehnsuchtsweite', 'pentatonische_weide',
  '0:madd9@8 0:add9@8', 'welle_8 bleibt', 'sehr hoch', 'Nur die Terz bewegt sich; None und Quinte bleiben als Polster.')
F('MF18', 'Modale Verdunkelung (dorisch → äolisch → phrygisch)', 'modale Umfärbung', 'dorischer_horizont', 'aschenatem',
  '0:m@8 5:M/0@8 5:m/0@8 1:M/0@8', 'welle_tri → atem', 'hoch',
  'Pro Schritt ändert sich genau eine Skalenstufe: A → A♭ (dorisch → äolisch), D → D♭ (äolisch → phrygisch).', pedal=[0])
F('MF19', 'Modale Aufhellung (ionisch → mixolydisch → lydisch)', 'modale Umfärbung', 'laendliches_kreisen', 'lydische_lichtung',
  '0:M@4 10:M/0@4 0:M@4 2:M/0@4', 'dorfschritt → atem', 'hoch', 'Über liegendem Grundton erst ♭7, dann ♯4 als Farbstufe.', pedal=[0])
F('MF20', 'Pedal mit wandernder Oberstruktur', 'Pedaltransformation', 'herdfeuer', 'mondlicht_pedal',
  '0:M@8 4:m/0@8 9:m/0@8 5:M/0@8', 'musette → atem', 'sehr hoch', 'Grundton liegt; die Oberstruktur wandert stufenweise mit 1–2 Tönen pro Schritt.', pedal=[0])
F('MF21', 'Chromatische Innenstimme → dorische Öffnung', 'chromatische Innenstimme', 'chromatische_innenstimme', 'dorischer_horizont',
  '0:m@4 0:mMaj7@4 0:m7@4 0:m6@4 5:M@4', 'lyrisch_begl → welle_tri', 'hoch', 'Die sinkende Linie C–B–B♭–A endet als Terz der Dur-IV.')
F('MF22', 'Lyrisch → heroisch', 'Texturwechsel bei gemeinsamer Harmonik', 'hymnische_waerme', 'aufbruchsfanfare',
  '7:sus4@2 7:M@2 0:M@4 10:M@4', 'hymnenpuls → heldengeste', 'hoch', 'Harmonisch fast identisch; der Charakter wechselt über Rhythmus und Register.')
F('MF23', 'Verdunkelung durch Terzentzug', 'Dur → terzlos → Moll', 'erinnerungsdaemmerung', 'verlassene_kapelle',
  '0:M@4 0:5@4 0:m@8', 'atem bleibt', 'hoch', 'Die Dur-Terz verschwindet, der neutrale Quintklang erlaubt die Moll-Terz ohne hörbaren Halbtonschritt.')
F('MF24', 'Hexatonischer Pol-Umweg (Dunkel → Licht)', 'Neo-Riemann L, P, L', 'kleinterz_rotation', 'ferne_mediante',
  '0:m@8 8:M@8 8:m@8 4:M@8', 'atem → welle_8', 'hoch', 'c-Moll erreicht seinen hexatonischen Pol E-Dur in drei Einzelschritten.')
F('MF25', 'Sekundreibung wächst', 'Farbton → Sekundklang', 'versunkene_halle', 'ringgeister_sekunden',
  '0:m@4 0:madd9@4 5:madd9@8', 'atem → luecke', 'hoch', 'None tritt hinzu und bleibt als gemeinsamer Ton im Sekundklang der iv liegen.')
F('MF26', 'Krieg → Triumph (Endungstausch)', 'gleicher Anlauf, andere Endung', 'aeolischer_schub', 'aeolische_kroenung',
  '8:M@4 10:M@4 0:M@8', 'marsch → kriegsverdichtung', 'sehr hoch',
  'Derselbe Anlauf ♭VI–♭VII endet in Dur statt Moll – das Gondor-Prinzip „Niedergang/Aufstieg durch die Endung“ als Harmoniemodell.')
F('MF27', 'Weite → Angriff', 'Intensivierung innerhalb dorischer Farbe', 'weite_der_reiter', 'reiter_morgenlicht',
  '5:M@4 0:m@2 10:M@2 5:M@2 0:M@2', 'reiter → kriegsverdichtung', 'hoch', 'Harmonischer Rhythmus halbiert sich; Picardie-Schluss als Durchbruch.')
F('MF28', 'Natur → monumentale Erhabenheit', 'Farbton weg, L, P', 'pentatonische_weide', 'lichtdurchbruch',
  '0:add9@8 0:M@4 4:m@2 4:M@2', 'welle_8 → anschwellen → heldengeste', 'hoch',
  'Aus der pentatonischen Ruhe wird die Dur-III der Erhabenheit, ohne dass eine Stimme springt.')
F('MF29', 'Bedrängnis → Klage', 'Auflösung verminderter Spannung', 'verminderte_schlinge', 'neapolitanische_klage',
  '11:o7@4 0:m@4 5:m@4 1:M/5@4', 'luecke → trauermarsch', 'hoch', 'Vollverminderter Akkord löst regulär in die Tonika, dann subdominantische Klage.')
F('MF30', 'Fremdheit → Würde (Hijaz → dorisch)', 'modale Umfärbung', 'wuestenzug', 'edle_trauer',
  '0:M@4 5:m@4 0:m@4 5:M@4', 'archaisch332 → prozession', 'mittel',
  'Hijaz-Dur wird zu Moll; die iv wird zur dorischen Dur-IV. Zwei Schritte mit je einem Halbton.')

LEITERN = [
    ('LE1', 'Heimat-Leiter', '0:M', ['herdfeuer', 'hobbit_pastorale', 'hymnische_waerme', 'laendliches_kreisen', 'aufbruchsfanfare',
                                      'gefaehrten_sammlung', 'triumph_mediante']),
    ('LE2', 'Bedrohungs-Leiter', '0:m', ['versunkene_halle', 'halbton_sog', 'schattenplagal', 'phrygische_drohung', 'hammer_wechsel', 'untergang']),
    ('LE3', 'Hijaz-/Phrygisch-Leiter', '1:M', ['hijaz_bordun', 'phrygische_drohung', 'wuestenzug', 'belagerung']),
    ('LE4', 'Dorische Würde-Leiter', '0:m', ['dorischer_horizont', 'edle_trauer', 'dorischer_aufstieg', 'weite_der_reiter',
                                             'reiter_morgenlicht', 'verzweifelter_widerstand']),
    ('LE5', 'Elbenlicht-Leiter', '0:M', ['lydische_lichtung', 'ferne_mediante', 'abschiedsglanz', 'pantriadische_bruecke',
                                          'lichtdurchbruch', 'triumph_mediante']),
    ('LE6', 'Trauer-Leiter', '0:m', ['grabgesang', 'ruinenkoenig', 'neapolitanische_klage', 'edles_opfer', 'dunkler_marsch']),
]

RMORPH = [
    ('MR01', 'Bass: liegend → bewegt', 'Bass', ['bass_lang', 'bass_auftakt', 'bass_wandernd', 'schreitbass', 'ostinato8']),
    ('MR02', 'Fläche: Atem → Geste', 'Fläche', ['atem', 'atem_spaet', 'lyrisch_begl', 'hymnenpuls', 'heldengeste']),
    ('MR03', 'Arpeggio: Tupfer → Machina', 'Arpeggio/Tupfer', ['tropfen', 'harfe_sparsam', 'welle_8', 'anschwellen', 'machina']),
    ('MR04', 'Drums: Ferne → Krieg', 'Drums', ['stoerung', 'prozession', 'trauermarsch', 'marsch', 'kriegsverdichtung']),
    ('MR05', 'Triolisch: Wiege → Galopp', 'Arpeggio/Bass (12er-Raster)', ['wiege', 'pastorale_128', 'reiter']),
    ('MR06', '4/4 → 5er-Zyklus (Überlagerung)', 'Drums', ['prozession', 'schmiede32']),
]
