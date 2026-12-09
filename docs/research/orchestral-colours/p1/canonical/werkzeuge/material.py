"""Definition der Piano-Module (Auftrag A) und Blechsätze (Auftrag B).

Herkunftscodes: Q = unveränderte Quelldaten; QP = Quelldaten, auf neuen Träger projiziert (Töne/Rhythmus unverändert);
E = eigene Satzkonstruktion für STROMSCORE (ausdrücklich keine Quelle).
Tonreferenz (Basis/Oktave/Diatonisch) ist strikt von der Tonabsicht A/T/V/F/U getrennt:
Die Quellbezeichnung „V“ (alle Oberstimmen) ist eine REFERENZ, die Tonabsicht „V“ ein auflösender Verbindungston.
"""
from satz import Q, S16, BAR

RT_INDEX = {0: 'A1', 1: 'A2', 2: 'A3', -1: 'A*'}


def ref(basis, oktave=0, diatonisch=0):
    return {'basis': basis, 'oktave': oktave, 'diatonisch': diatonisch}


def ref_aus_quelle(tf):
    """Kanonische Tonfunktion -> strukturierte Referenz (keine Mehrdeutigkeit wie T+12, siehe AM-ERRATA)."""
    if tf == 'B+12':
        return ref('B', 1)
    if tf in ('B', 'Q', 'V', 'V-', 'A*', 'NX') or (tf.startswith('A') and tf[1:].isdigit()):
        return ref(tf)
    raise ValueError(f'Tonfunktion {tf} wird in P1 nicht verwendet')


def ev(at, dauer, vel, r, absicht='A', ziel=None, quelle=None, quelle_ref=None, herkunft='Q'):
    return {'at': at, 'dauer': dauer, 'vel': vel, 'ref': r, 'absicht': absicht, 'ziel': ziel,
            'quelle': quelle, 'quelle_ref': quelle_ref, 'herkunft': herkunft}


def aus_rhythmus(R, rid, spur, auswahl=None, herkunft='QP'):
    out = []
    for i, e in enumerate(R[rid]['spuren'][spur]):
        if auswahl and e['tonfunktion'] not in auswahl:
            continue
        out.append(ev(e['einsatz'] * S16, e['dauer'] * S16, e['velocity'], ref_aus_quelle(e['tonfunktion']),
                      quelle={'id': rid, 'spur': spur, 'index': i}, quelle_ref=e['tonfunktion'], herkunft=herkunft))
    return out


def aus_laufzeit(F, fid, herkunft='Q'):
    f = F[str(fid)]
    out = []
    for i, e in enumerate(f['ereignisse']):
        if e['referenz'] == 'voicingTone':
            r = ref(RT_INDEX[e['index']])
        elif e['referenz'] == 'bass':
            r = ref('B', e['index'] // 12)
        elif e['referenz'] == 'nearestBassFifth':
            r = ref('Q')
        else:
            raise ValueError(e['referenz'])
        out.append(ev(e['at'], e['dauer'], e['velocity'], r, quelle={'id': str(fid), 'index': i},
                      quelle_ref=e['referenz'], herkunft=herkunft))
    return out


UEBERGANG_STANDARD = {
    'hinein': 'Eintritt am nächsten Phasenpunkt der laufenden Quellperiode (Phase läuft ab Szenenursprung weiter, keine Rücksetzung auf die Takteins). '
              'Bei einem neuen harmonischen Gedanken am Wechselraster; kein Einblenden über mehrere Takte.',
    'heraus': 'Ab dem eingestellten Wechselraster keine neuen Anschläge; bereits klingende Töne enden mit ihrer notierten Dauer '
              '(bzw. an der Harmoniegrenze, falls ihr Ton im Folgeakkord fehlt). Kein Abschneiden, keine Abschlussfloskel.',
    'richtungsumkehr': 'Kein eigener Vorgang: Umkehr der XY-Bewegung wird wie jeder andere Feldwechsel behandelt; das Modul bleibt bis zum Wechselraster derselbe Gedanke.',
    'positionssprung': 'Deutlicher Sprung wirkt am eingestellten Wechselraster: Modul wird verlassen (Regel „heraus“) oder in der neuen Harmonie mit laufender Phase fortgesetzt, '
                       'wenn das Zielbündel es enthält. Keine obligatorische mehrtaktige Zwischenkette.',
    'statisches_xyz': 'Vollständige Zellen wiederholen sich bis zur vorhandenen Phrasenfälligkeit an einem abgeschlossenen Umlauf (Qualitätsrevision 600748d); '
                      'kein neuer Materialwurf je Umlauf, keine Mindestverweildauer.',
    'morphing': 'Das Modul ist harmonierelativ: bei Musical Morphing folgt es der gemeinsamen Harmoniezeitachse ohne eigene Akkordwahl; '
                'Zellidentität und Phase bleiben erhalten.',
    'unruhe': 'UNRUHE ist unabhängig: keine Pflichtschwelle für Ein-/Ausschalten. Vorbereitete Zwillingszellen werden nur dort verwendet, wo sie als Quelle existieren; '
              'beide Hände wechseln gemeinsam.',
}


def piano_module(R, F, FR):
    M = []
    # ---------------------------------------------------------------- P01
    M.append({
        'id': 'OC-P01', 'name': 'Einzelne Klaviertöne', 'kategorie': 'sparsame Einzeltöne',
        'zellen': [{
            'zelle': 'OC-P01', 'quelle': 'AM-R08', 'laufzeit_projektion': ['121084 (AR)'], 'periode': 7680, 'zyklisch': True,
            'haende': {'RH': aus_rhythmus(R, 'AM-R08', 'Arpeggio'), 'LH': []},
            'lh_rolle': 'keine linke Hand: der Bass bleibt beim bestehenden Langen Bass bzw. fehlt, wenn das Bündel (z. B. AM-H03: R08+R01) keinen Bass vorsieht.',
        }],
        'herkunft': 'QP: Töne, Einsätze, Dauern und Velocitys unverändert aus AM-R08; nur der Träger wechselt von AR zu PIANO.',
        'zweck': 'Ein Ton nach dem anderen; Kinderperspektive, Einsamkeit. Trägt bereits bei Y nahe null.',
        'xy': {'x': [0.0, 0.45], 'y': [0.0, 0.35]}, 'unruhe': 'Eignung 0–0,5 (Quelle Z-Anker 0,1); keine Schwelle.',
        'harmonische_voraussetzung': 'beliebiger Akkordwechsel (Quelle); Töne werden beim Einsatz gegen das aktuelle Quellvoicing aufgelöst.',
        'empfohlene_harmonien': ['AM-H03', 'AM-H05', 'AM-H07', 'AM-H32'],
        'uebernahme': {'ersetzt': ['AR (Figur 121084) für diesen Gedanken – keine AR-Kopie daneben'],
                       'unabhaengig': ['LF (z. B. R01 Prärie-Atem)', 'LB, falls das Bündel ihn enthält', 'HM/GS'],
                       'bei_deaktivierter_farbe': 'AR spielt wie bisher 121084 (Ausgabe identisch zu 600748d).'},
        'polyphonie': {'max_gleichzeitig': 1, 'hinweis': 'einstimmig; Töne überlappen nicht.'},
        'pedal': 'nicht nötig; Nachklang ausschließlich über die notierten Dauern (4–6 Sechzehntel).',
        'lagen': 'Quelllage des Voicings (Oberstimmen). Ganzfigur-Oktavlage +1 als Benutzerregister zulässig, keine Einzeltonfaltung.',
        'uebergaenge': dict(UEBERGANG_STANDARD),
    })
    # ---------------------------------------------------------------- P02 (zwei Quellzellen einer Funktion)
    tw_rh = aus_laufzeit(F, 121594)
    tw_lh = aus_laufzeit(F, 121593)
    M.append({
        'id': 'OC-P02', 'name': 'LH/RH-Wiege', 'kategorie': 'gemeinsame LH/RH-Wiege (gebrochene Akkorde)',
        'zellen': [
            {'zelle': 'OC-P02a', 'quelle': 'AM-R09', 'laufzeit_projektion': ['121094 (AR)', '121093 (KB)'], 'periode': 3840, 'zyklisch': True,
             'haende': {'RH': aus_rhythmus(R, 'AM-R09', 'Arpeggio'), 'LH': aus_rhythmus(R, 'AM-R09', 'Kurzer Bass')},
             'lh_rolle': 'LH übernimmt die Bassfunktion (B in Halben, dann Q). Bestehender KB und LB ruhen für diesen Gedanken; keine doppelten Basswürfe.',
             'unruhe_zwilling': {'quelle': ['121594 (AR-Zwilling)', '121593 (KB-Zwilling)'], 'unrest_low': 0.425,
                                 'haende': {'RH': tw_rh, 'LH': tw_lh},
                                 'regel': 'Beide Hände wechseln gemeinsam in die vorbereitete Zwillingszelle (Quelle 600748d); keine Einzelhand-Zwillinge.'}},
            {'zelle': 'OC-P02b', 'quelle': 'XM-R14', 'laufzeit_projektion': ['111144 (AR)'], 'periode': 3840, 'zyklisch': True,
             'haende': {'LH': aus_rhythmus(R, 'XM-R14', 'Arpeggio', auswahl={'B', 'Q', 'B+12'}),
                        'RH': aus_rhythmus(R, 'XM-R14', 'Arpeggio', auswahl={'A2', 'A3', 'A*'})},
             'lh_rolle': 'LH spielt den Aufgang B–Q–B+12 und übernimmt damit die Bassfunktion; LB/KB ruhen. RH setzt den Bogen A2–A3–A*–A3–A2 fort.'},
        ],
        'herkunft': 'QP: beide Zellen unverändert (AM-R09 bzw. XM-R14). Neu ist nur die Handzuordnung (E) – die Quelle selbst kennt keine Hände.',
        'zweck': 'Geborgenheit/Kaminzimmer: das Klavier trägt allein Bewegung und Bass. Americana (P02a) und X-MAS (P02b) besitzen damit schon bei Y nahe null eine eigene Klavierfarbe.',
        'xy': {'x': [0.45, 1.0], 'y': [0.0, 0.7]}, 'unruhe': 'P02a: Zwilling ab der Quellgrenze 0,425 (vorhanden); P02b: kein Zwilling vorhanden, Zelle bleibt.',
        'harmonische_voraussetzung': 'beliebiger Akkordwechsel (beide Quellen).',
        'empfohlene_harmonien': ['AM-H15', 'AM-H19', 'AM-H21', 'AM-H23', 'AM-H24', 'AM-H40', 'AM-H41', 'XM-H14', 'XM-H17', 'XM-H19', 'XM-H31', 'XM-H32', 'XM-H33', 'XM-H35'],
        'uebernahme': {'ersetzt': ['AR (121094 bzw. 111144)', 'KB (121093)', 'LB für diesen Gedanken'],
                       'unabhaengig': ['LF', 'TU', 'HM/GS'],
                       'bei_deaktivierter_farbe': 'AR/KB spielen wie bisher dieselben Zellen.'},
        'polyphonie': {'max_gleichzeitig': 2, 'hinweis': 'je Hand einstimmig; LH-Halbe und RH-Achtel klingen gleichzeitig. Gleiche Taste beider Hände wird geprüft (Befund, falls vorhanden).'},
        'pedal': 'nicht nötig; Halbe in der LH ersetzen den Pedalnachklang.',
        'lagen': 'Quelllage. LH: Bass/Quinte (P02a) bzw. B, Q, B+12 (P02b); RH: Oberstimmen des Quellvoicings. Registerkreuzung LH/RH kann bei P02b am Ton B+12 vs. A2 auftreten und wird je Studie dokumentiert.',
        'uebergaenge': dict(UEBERGANG_STANDARD),
    })
    # ---------------------------------------------------------------- P03 (AM-R10)
    M.append({
        'id': 'OC-P03', 'name': 'Synkopierte warme Akkorde', 'kategorie': 'synkopierte warme Akkorde (jazzgefärbte Ballade)',
        'zellen': [{'zelle': 'OC-P03', 'quelle': 'AM-R10', 'laufzeit_projektion': ['121101 (KF)', '121102 (LB)'], 'periode': 3840, 'zyklisch': True,
                    'haende': {'RH': aus_rhythmus(R, 'AM-R10', 'Kurze Fläche'), 'LH': aus_rhythmus(R, 'AM-R10', 'Langer Bass')},
                    'lh_rolle': 'LH hält den Bass (B, ganze Note je Takt) und übernimmt damit LB; der bestehende LB ruht.',
                    'bindungsform_morricone': {
                        'herkunft': 'E (neue Satzkonstruktion, keine Transkription)',
                        'regel': 'Liefert die Harmonie eine Angabe „gehalten aus Vorgänger“ (z. B. EM-H051), wird ein RH-Ton, der am Ende der vorigen Periode klingt '
                                 'und im ersten Anschlag der neuen Harmonie wiederkehrt, nicht neu angeschlagen, sondern gebunden. Nur an Akkordwechseln.'}}],
        'herkunft': 'QP: Anschläge 0/6/10 (V-/V-/V) und Bass B unverändert aus AM-R10; Morricone-Bindungsform E.',
        'zweck': 'Intime, nachdenkliche Klavierballade: Akkord auf 1, Antizipation auf 2-und, Nachschlag auf 3-und, liegender Bass.',
        'xy': {'x': [0.2, 0.7], 'y': [0.0, 0.45]}, 'unruhe': 'Eignung 0–0,4; kein Zwilling in der Quelle.',
        'harmonische_voraussetzung': 'beliebiger Akkordwechsel; volle Septim-/Nonenfarben bleiben im RH-Akkord erhalten (V enthält alle Oberstimmen).',
        'empfohlene_harmonien': ['AM-H06', 'AM-H16', 'AM-H19', 'AM-H21', 'AM-H39', 'EM-H051 (Bindungsform)', 'JB-H03'],
        'uebernahme': {'ersetzt': ['KF (121101)', 'LB (121102)'], 'unabhaengig': ['LF darf leise weiterklingen, wenn sie nicht denselben vollständigen Akkord verdoppelt; im Standard ruht LF', 'HM/GS'],
                       'bei_deaktivierter_farbe': 'KF/LB spielen wie bisher 121101/121102.'},
        'polyphonie': {'max_gleichzeitig': 7, 'hinweis': 'RH bis 5 Töne, LH 1 Ton. Gleiche Tasten bei Schritt 6 werden mit Note-off vor Note-on am selben Tick neu angeschlagen (keine Überlappung).'},
        'pedal': 'Wirkung über Dauern: Akkord 1 klingt 6 Sechzehntel, Bass liegt den ganzen Takt. CC64 nicht erforderlich.',
        'lagen': 'Quelllage; RH-Spannweite bis zur Dezime (16 Halbtöne) zulässig und im Prüfbericht ausgewiesen.',
        'uebergaenge': dict(UEBERGANG_STANDARD),
    })
    # ---------------------------------------------------------------- P04 (AM-R11)
    lh_e = [ev(0, BAR, 50, ref('B'), herkunft='E', quelle_ref='LH-Übernahme'),
            ev(BAR, BAR, 46, ref('B'), herkunft='E', quelle_ref='LH-Übernahme')]
    M.append({
        'id': 'OC-P04', 'name': 'Mäandernder Klavierteppich', 'kategorie': 'zwei Takte mäandernde (nostalgische) Begleitung',
        'zellen': [{'zelle': 'OC-P04', 'quelle': 'AM-R11', 'laufzeit_projektion': ['121114 (AR)'], 'periode': 7680, 'zyklisch': True,
                    'haende': {'RH': aus_rhythmus(R, 'AM-R11', 'Arpeggio'), 'LH': lh_e},
                    'lh_nur_bei_uebernahme': True,
                    'lh_rolle': 'LH (E) nur, wenn das Klavier den Bass übernimmt (Minimalbesetzung, Y nahe null): ganze Noten auf B je Takt. '
                                'Bei klingendem LB entfällt die LH vollständig – keine Konkurrenz zum Bass.',
                    'unruhe_zwilling': {'quelle': ['121614 (AR-Zwilling)'], 'unrest_low': 0.425,
                                        'haende': {'RH': aus_laufzeit(F, 121614), 'LH': lh_e},
                                        'regel': 'RH wechselt in den vorbereiteten Zwilling; die LH-Übernahme bleibt unverändert.'}}],
        'herkunft': 'QP: 16 Achtel mit veränderter Tonordnung im zweiten Takt unverändert aus AM-R11; LH-Übernahme E.',
        'zweck': 'Mäanderndes Klavierbett (Natur, Fluss, Zeit). Gelegentlich tragend statt generell zusätzlicher Motor.',
        'xy': {'x': [0.15, 0.7], 'y': [0.0, 0.45]}, 'unruhe': 'Zwilling ab 0,425 (Quelle).',
        'harmonische_voraussetzung': 'beliebiger Akkordwechsel.',
        'empfohlene_harmonien': ['AM-H13', 'AM-H14', 'AM-H18', 'AM-H34', 'AM-H36', 'AM-H38'],
        'uebernahme': {'ersetzt': ['AR (121114)', 'LB nur in der Übernahmeform'], 'unabhaengig': ['LF', 'LB (Standard)', 'HM/GS'],
                       'bei_deaktivierter_farbe': 'AR spielt 121114.'},
        'polyphonie': {'max_gleichzeitig': 2, 'hinweis': 'RH einstimmig in Achteln; LH ein Ton.'},
        'pedal': 'nicht nötig.', 'lagen': 'Quelllage; Übernahme-LH in Basslage des Voicings.',
        'uebergaenge': dict(UEBERGANG_STANDARD, heraus=UEBERGANG_STANDARD['heraus'] + ' Bevorzugter Austritt am Hauptakzent 0 oder 16 der Zweitaktzelle, sofern das Wechselraster es zulässt.'),
    })
    # ---------------------------------------------------------------- P05 (AM-R22)
    M.append({
        'id': 'OC-P05', 'name': 'Klavier gegen den Takt (5/8-Zyklus)', 'kategorie': 'unveränderter 5/8-Zyklus',
        'zellen': [{'zelle': 'OC-P05', 'quelle': 'AM-R22', 'laufzeit_projektion': ['121224 (AR)'], 'periode': 2400, 'zyklisch': True,
                    'haende': {'RH': aus_rhythmus(R, 'AM-R22', 'Arpeggio'), 'LH': []},
                    'lh_rolle': 'keine LH; Bass bleibt beim bestehenden LB.'}],
        'herkunft': 'QP: fünf Achtel, Periode 2400 Ticks, unverändert. Die Phase läuft über Takte und Akkordwechsel weiter und trifft nach fünf Takten (19200 Ticks) wieder die Eins.',
        'zweck': 'Zeitlosigkeit, Erinnerungsschleife; das Klavier verschiebt sich gegen den Takt.',
        'xy': {'x': [0.3, 0.75], 'y': [0.1, 0.5]}, 'unruhe': 'Eignung 0–0,5; kein Zwilling.',
        'harmonische_voraussetzung': 'Akkordwechsel ≥ 1 Takt (Quelle). Ton wird beim jeweiligen Einsatz aufgelöst; da Einsätze auf dem Achtelraster liegen und Akkorde auf Taktgrenzen wechseln, überschreitet keine Note eine Harmoniegrenze.',
        'empfohlene_harmonien': ['AM-H13', 'AM-H18 (eigene Zuordnung, Quelle nennt kein Modell)'],
        'uebernahme': {'ersetzt': ['AR (121224)'], 'unabhaengig': ['LF', 'LB', 'HM/GS'], 'bei_deaktivierter_farbe': 'AR spielt 121224.'},
        'polyphonie': {'max_gleichzeitig': 1, 'hinweis': 'einstimmig.'},
        'pedal': 'nicht nötig.', 'lagen': 'Quelllage.',
        'uebergaenge': dict(UEBERGANG_STANDARD, hinein='Phase wird vom Szenenursprung weitergezählt, niemals beim Eintritt oder an Taktgrenzen zurückgesetzt (Periode 2400).'),
    })
    # ---------------------------------------------------------------- P06 Antwort
    M.append({
        'id': 'OC-P06', 'name': 'Kurze melodische Antwort', 'kategorie': 'kurze Antwort auf die Hauptmelodie',
        'zellen': [{'zelle': 'OC-P06', 'quelle': None, 'laufzeit_projektion': [], 'periode': None, 'zyklisch': False,
                    'haende': {'RH': [ev(0, 240, 50, ref('A*', 1, 1), absicht='V', ziel=1, herkunft='E', quelle_ref='A*+1 (diatonischer Nachbar, AM-Konvention)'),
                                      ev(240, 720, 56, ref('A*', 1), herkunft='E', quelle_ref='A*'),
                                      ev(960, 960, 44, ref('A3', 1), herkunft='E', quelle_ref='A3')],
                               'LH': []},
                    'lh_rolle': 'keine LH.'}],
        'herkunft': 'E: eigene Konstruktion aus vorhandenen Tonreferenzen (AM-Konvention A*+1 = diatonischer Nachbar im Modelltonvorrat). Keine Filmthemen-Nachbildung.',
        'zweck': 'Seufzer und Nachklang als Antwort in einer Pause der Hauptmelodie; keine zweite Melodie.',
        'platzierung': {'mit_hm': 'Start auf dem ersten Viertelschlag ≥ eine Achtel nach dem Ende einer HM-Note, wenn bis zur nächsten HM-Note mindestens 1920 Ticks frei sind. '
                                  'Höchstens eine Antwort je HM-Phrase. Nie gleichzeitig mit klingenden HM-Tönen.',
                        'ohne_hm': 'Höchstens einmal je vier Takte auf Schlag 3 des zweiten Taktes der Phrase (Ticks 5760 + n·15360) als kleine Erinnerung.'},
        'xy': {'x': [0.4, 0.9], 'y': [0.05, 0.6]}, 'unruhe': 'Eignung 0–0,45.',
        'harmonische_voraussetzung': 'Akkord am Antwortstart bleibt mindestens 1920 Ticks bestehen; sonst entfällt die Antwort (keine Umdeutung).',
        'empfohlene_harmonien': ['AM-H15', 'AM-H16', 'AM-H24', 'AM-H41'],
        'uebernahme': {'ersetzt': [], 'unabhaengig': ['alle bestehenden Rollen'], 'bei_deaktivierter_farbe': 'keine Antwort (kein Ersatzträger).'},
        'polyphonie': {'max_gleichzeitig': 1, 'hinweis': 'einstimmig.'},
        'pedal': 'nicht nötig.', 'lagen': 'Ganzfigur-Oktavlage +1 gegenüber dem Quellvoicing (über der Fläche, im Antwortfenster der HM).',
        'uebergaenge': dict(UEBERGANG_STANDARD, hinein='Nur im Antwortfenster; kein Phaseneintritt.', heraus='Endet mit ihrer letzten Note; bei Feldwechsel im Fenster entfällt die Antwort vollständig.'),
    })
    # ---------------------------------------------------------------- P07 tiefe Einzeltöne (JW-R47)
    tu = FR['JW-R47']['spuren']['TU']['ereignisse']
    M.append({
        'id': 'OC-P07', 'name': 'Tiefe Einzeltöne unter hoher Fläche', 'kategorie': 'geheimnisvolle/dissonante Geste mit konkretem Kontext',
        'zellen': [{'zelle': 'OC-P07', 'quelle': 'JW-R47', 'laufzeit_projektion': [], 'periode': 7680, 'zyklisch': True,
                    'haende': {'LH': [ev(tu[0]['einsatz'] * S16, 9 * S16, 40, ref('B'), herkunft='E', quelle={'id': 'JW-R47', 'spur': 'TU', 'index': 0}, quelle_ref='TU x (Schritt 10)'),
                                      ev(tu[1]['einsatz'] * S16, 13 * S16, 36, ref('A1', -1), herkunft='E', quelle={'id': 'JW-R47', 'spur': 'TU', 'index': 1}, quelle_ref='TU x (Schritt 19)')],
                               'RH': []},
                    'lh_rolle': 'LH allein; LF bleibt als hohe Fläche (Quelle: „LF hoch, TU tief (Klavier)“).'}],
        'herkunft': 'Rhythmus: Forschungsraster JW-R47 (Einsätze Schritt 10 und 19, Verfahren N). Tonbezug und Dauern E: Basston, dann tiefster Oberstimmenton eine Oktave tiefer. '
                    'Die Dissonanz entsteht ausschließlich aus der autorisierten Harmonie (Pedal/Fremdbass), keine freie Fremdtonfreigabe.',
        'zweck': 'Lauschen, Geheimnis; mit Herrmann-Fremdbass (HE-H18) als dissonante Reibung.',
        'kontexte': {'JW-H61': 'leise Reibung Pedal C gegen Sus-Farbwechsel', 'HE-H18': 'C♯-Fremdbass unter C+: kleine None aus autorisierter Harmonie', 'HE-H67': 'Moll über Halbtonpedal (gleiches Prinzip)'},
        'xy': {'x': [0.1, 0.75], 'y': [0.0, 0.3]}, 'unruhe': 'Eignung 0,3–0,8 (Quelle JW-R47 Z 0,55); keine Schwelle.',
        'harmonische_voraussetzung': 'Pedal oder autorisierter Fremdbass (Quelle: „Pedal, leise Reibung“). Liegt ein Ton über eine Harmoniegrenze, muss er im Folgeakkord enthalten sein (Pedal), sonst endet er an der Grenze.',
        'empfohlene_harmonien': ['JW-H61', 'JW-H03', 'HE-H18', 'HE-H67', 'HE-H05'],
        'uebernahme': {'ersetzt': ['TU (die Quelle sieht TU als Klavier vor)'], 'unabhaengig': ['LF hoch', 'LB'],
                       'bei_deaktivierter_farbe': 'TU-Träger spielt wie bisher.'},
        'polyphonie': {'max_gleichzeitig': 2, 'hinweis': 'zwei Einzeltöne, deren Nachklang sich kurz überschneiden darf.'},
        'pedal': 'Nachklang über Dauern (9 bzw. 13 Sechzehntel).', 'lagen': 'tiefe LH-Lage; HE-H18 erreicht MIDI 25 (C♯1) aus der Laufzeitbindung.',
        'uebergaenge': dict(UEBERGANG_STANDARD),
    })
    # ---------------------------------------------------------------- P08 dramatischer Akzent
    M.append({
        'id': 'OC-P08', 'name': 'Dramatischer Akkordakzent', 'kategorie': 'dramatischer, aber nicht permanenter Akkordakzent',
        'zellen': [{'zelle': 'OC-P08', 'quelle': None, 'laufzeit_projektion': [], 'periode': None, 'zyklisch': False,
                    'haende': {'LH': [ev(0, BAR, 100, ref('B', -1), herkunft='E', quelle_ref='B −1 Okt.'), ev(0, BAR, 96, ref('B'), herkunft='E', quelle_ref='B')],
                               'RH': [ev(0, 1920, 96, ref('V'), herkunft='E', quelle_ref='V (alle Oberstimmen)')]},
                    'lh_rolle': 'LH Bass-Oktave als Gewicht; ergänzt LB/LF, ersetzt nichts.'}],
        'herkunft': 'E: einzelner Anschlag aus dem vorhandenen Voicing und Bass; kein neues Harmoniematerial.',
        'zweck': 'Ein einziger schwerer Akzent beim Eintritt eines dramatischen Gedankens.',
        'platzierung': {'regel': 'Einmal beim Eintritt eines harmonischen Gedankens (erster Akkord); frühestens beim nächsten Gedanken erneut. '
                                 'Mit HM nur auf deren Phrasenbeginn oder in einer HM-Pause, nie mitten in einen HM-Ton.'},
        'xy': {'x': [0.0, 0.6], 'y': [0.6, 1.0]}, 'unruhe': 'unabhängig; keine Schwelle.',
        'harmonische_voraussetzung': 'erster Akkord des Gedankens dauert mindestens einen Takt; sonst LH-Dauer bis zur Akkordgrenze.',
        'empfohlene_harmonien': ['AM-H53', 'AM-H54', 'JW-H56', 'HS-H70'],
        'uebernahme': {'ersetzt': [], 'unabhaengig': ['alle bestehenden Rollen'], 'bei_deaktivierter_farbe': 'kein Akzent.'},
        'polyphonie': {'max_gleichzeitig': 7, 'hinweis': 'LH Oktave + RH bis 5 Töne.'},
        'pedal': 'Nachklang über LH-Dauer eines Taktes.', 'lagen': 'RH Quelllage, LH Bass und Unteroktave.',
        'uebergaenge': dict(UEBERGANG_STANDARD, hinein='nur am Gedankenbeginn', heraus='einmaliger Anschlag, keine Fortsetzung'),
    })
    return M


# ====================================================================== BLECH
def rhythmus_angriffe(R, rid, spur, indizes=None, dauer_max=None, velocity=None):
    out = []
    for i, e in enumerate(R[rid]['spuren'][spur]):
        if indizes is not None and i not in indizes:
            continue
        d = e['dauer'] * S16
        if dauer_max:
            d = min(d, dauer_max)
        out.append({'at': e['einsatz'] * S16, 'dauer': d, 'quell_dauer': e['dauer'] * S16, 'vel': velocity or e['velocity'],
                    'quelle': {'id': rid, 'spur': spur, 'index': i}, 'tonfunktion_quelle': e['tonfunktion']})
    return out


def raster_angriffe(FR, rid, spur, velocity, dauer_max=None):
    out = []
    for i, e in enumerate(FR[rid]['spuren'][spur]['ereignisse']):
        d = e['dauer'] * S16
        if dauer_max:
            d = min(d, dauer_max)
        out.append({'at': e['einsatz'] * S16, 'dauer': d, 'quell_dauer': e['dauer'] * S16, 'vel': velocity,
                    'quelle': {'id': rid, 'spur': spur, 'index': i}, 'tonfunktion_quelle': 'X' if e['akzent'] else 'x'})
    return out


SEKTIONEN = ['HORNS', 'TRUMPETS', 'LOW BRASS']
ARTIKULATION_P1 = {'HORNS': 'Long (gehalten)', 'TRUMPETS': 'Short Marcato (kurz/akzentuiert, Notendauer ≤ 480 Ticks)', 'LOW BRASS': 'Long (gehalten)'}
REG = {'HORNS': (48, 74), 'TRUMPETS': (55, 86), 'LOW BRASS': (24, 60)}


def blech_saetze(R, FR):
    B = []
    # ---------------------------------------------------------------- B01
    B.append({
        'id': 'OC-B01', 'traeger': 'HORNS', 'name': 'Warmer Hornchoral', 'quelle_rhythmus': 'AM-R37', 'periode': 3840,
        'formen': {
            'voll': {'beschreibung': 'Vier Hörner tragen den Oberstimmensatz ohne Bass und übernehmen die Lange Fläche.',
                     'HORNS': {'stimmen': 4, 'plan': [['T', 'SUS'], ['S', 'N', 'SX', 'X', 'R'], ['Q', 'R'], ['R', 'Q', 'T']],
                               'register': (50, 72), 'zentrum': 61, 'gebunden': True,
                               'angriffe': rhythmus_angriffe(R, 'AM-R37', 'Lange Fläche')}},
            'ergaenzung': {'beschreibung': 'Zwei Hörner nur mit Farbtönen (Terz/Sus und Septime/None/Sexte) neben einer weiterklingenden Fläche – keine Akkordverdopplung.',
                           'HORNS': {'stimmen': 2, 'plan': [['T', 'SUS'], ['S', 'N', 'SX', 'X', 'Q']], 'register': (52, 70), 'zentrum': 60, 'gebunden': True,
                                     'angriffe': rhythmus_angriffe(R, 'AM-R37', 'Lange Fläche')}},
        },
        'schweigen': {'TRUMPETS': 'bewusst: warmer Satz ohne Glanzfarbe', 'LOW BRASS': 'bewusst: der Streicherbass (R37 LB) bleibt; keine Celloverdopplung durch Posaunen'},
        'farbtraeger': 'Terz/Sus und Septime/None/Sexte liegen immer in den Hörnern (beide Formen).',
        'bindung': 'Gleichbleibende Hornstimmen werden über Raster und Akkordwechsel physisch gehalten (keine Neuanschläge gemeinsamer Töne). Nicht über Phrasengrenzen.',
        'atem': 'Phrasen zu vier Takten: alle Hornstimmen enden 240 Ticks vor jeder Phrasengrenze (gemeinsamer Atem), danach Neuanschlag.',
        'trompeten': 'schweigen', 'low_brass': 'schweigt; LB-Streicher bleibt Bassträger',
        'uebernahme': {'voll': {'ersetzt': ['LF für diesen Gedanken'], 'unabhaengig': ['LB (R37)', 'HM/GS']},
                       'ergaenzung': {'ersetzt': [], 'unabhaengig': ['LF/KF bleibt Akkordträger', 'LB', 'HM/GS']}},
        'grand_brass': 'Grand-Brass-ähnlicher Hornträger mit eingebauter tieferer Tuba: dann entfällt zusätzliches LOW BRASS ohnehin; die eingebaute Unteroktave verdoppelt die Hornstimmen eine Oktave tiefer – in der Vollform nur verwenden, wenn der LB-Streicherbass ruht, sonst Thematic-/Foundations-Hörner.',
        'xy': {'x': [0.45, 0.95], 'y': [0.15, 0.65]}, 'unruhe': '0–0,4 bevorzugt; keine Schwelle.',
        'empfohlene_harmonien': ['AM-H42', 'AM-H40', 'AM-H43', 'AM-H08', 'HS-H41 (Ergänzung neben HS-R11-Puls)', 'JB-H04/JB-H03 (Ergänzung, Barry)', 'XM-H18'],
        'harmonische_voraussetzung': 'beliebiger Akkordwechsel (R37).',
    })
    # ---------------------------------------------------------------- B02
    B.append({
        'id': 'OC-B02', 'traeger': 'HORNS', 'name': 'Lyrischer Hornruf', 'quelle_rhythmus': 'AM-R34', 'periode': 7680,
        'formen': {'voll': {'beschreibung': 'Ein Hornruf (zwei Hörner unisono, eine MIDI-Stimme) übernimmt den vollständigen Blechruf AM-R34.',
                            'HORNS': {'stimmen': 1, 'linie': [ref_aus_quelle(e['tonfunktion']) for e in R['AM-R34']['spuren']['Stich']],
                                      'register': (50, 74), 'ganzfigur_oktave': 'kleinste Verschiebung, bei der alle Rufnoten in 50–74 liegen; einmal je Ruf festgelegt',
                                      'angriffe': rhythmus_angriffe(R, 'AM-R34', 'Stich')}}},
        'schweigen': {'TRUMPETS': 'in P1 nicht als Träger: feste Short-Marcato-Artikulation kann die Dauern 4–6 Sechzehntel nicht halten (Trompetenträger → P2 mit Long/Legato)',
                      'LOW BRASS': 'bewusst'},
        'farbtraeger': 'einstimmig: A* und A3 des aktuellen Quellvoicings; Farbtöne bleiben im Streichersatz.',
        'bindung': 'keine (getrennte Rufe); Tonwiederholung A* wird neu angestoßen (Quelle kurz–kurz–lang).',
        'atem': 'zwischen den Rufen (Schritt 8–16 und 22–24) natürlich vorhanden.',
        'platzierung': 'Ein Ruf (zwei Takte) je harmonischem Gedanken, höchstens einmal je vier Takte. Mit HM nur in einer HM-Pause von mindestens zwei Takten.',
        'uebernahme': {'voll': {'ersetzt': ['zurückgestellte ST-Spur AM-R34 (wird nicht in den festen ST-Trigger gequetscht)'], 'unabhaengig': ['KF/LB (z. B. AM-R28)', 'HM/GS']}},
        'grand_brass': 'Thematic Horns Long oder Grand Brass als Hornträger möglich; Legato-Patches sind monophon und erst mit P2-Artikulationsvertrag zulässig.',
        'xy': {'x': [0.35, 0.95], 'y': [0.45, 0.95]}, 'unruhe': 'unabhängig.',
        'empfohlene_harmonien': ['AM-H60', 'AM-H61', 'AM-H69'],
        'harmonische_voraussetzung': 'beliebiger Akkordwechsel; Ton beim Einsatz gegen das Quellvoicing aufgelöst.',
    })
    # ---------------------------------------------------------------- B03
    B.append({
        'id': 'OC-B03', 'traeger': 'TRUMPETS', 'name': 'Punktierte Trompetengeste', 'quelle_rhythmus': 'HS-R26', 'periode': 3840,
        'formen': {'voll': {'beschreibung': 'Trompeten spielen die ganze punktierte Figur als Dreiklang; Hörner übernehmen den Haltewert, Low Brass stützt 1 und 3.',
                            'TRUMPETS': {'stimmen': 3, 'plan': [['R'], ['T', 'SUS', 'N'], ['Q', 'R']], 'register': (60, 81), 'zentrum': 71, 'gebunden': False,
                                         'angriffe': rhythmus_angriffe(R, 'HS-R26', 'Kurze Fläche', dauer_max=480)},
                            'HORNS': {'stimmen': 2, 'plan': [['T', 'SUS'], ['S', 'N', 'SX', 'X', 'Q']], 'register': (52, 70), 'zentrum': 60, 'gebunden': True,
                                      'angriffe': rhythmus_angriffe(R, 'HS-R26', 'Kurze Fläche', indizes={2, 3})},
                            'LOW BRASS': {'stimmen': 1, 'bass': True, 'register': (28, 48),
                                          'angriffe': rhythmus_angriffe(R, 'HS-R26', 'Kurze Fläche', indizes={0, 3})}}},
        'schweigen': {},
        'farbtraeger': 'Terz in Trompeten und Hörnern; Septime/None (falls vorhanden) nur in den Hörnern. Drumspur von HS-R26 bleibt zurückgestellt und wird nicht aktiviert.',
        'bindung': 'Hörner binden gleichbleibende Töne von Schritt 4 zu Schritt 8.',
        'atem': 'Trompeten kurz; Hörner atmen in den 4 Sechzehnteln vor jeder Takteins nicht → Hornnoten enden an der Taktgrenze, neue Figur setzt neu an.',
        'haltewert': 'Feste Short-Marcato-Trompeten: Haltewerte (Schritt 0: 720, Schritt 8: 1920 Ticks) werden auf 480 Ticks gekürzt; den Haltewert ab Schritt 4/8 tragen die Hörner (Long). Einsatzrhythmus vollständig erhalten.',
        'uebernahme': {'voll': {'ersetzt': ['KF (101261) für diesen Gedanken'], 'unabhaengig': ['LB-Streicher (Low Brass verstärkt nur 1 und 3 im Einklang)', 'HM/GS']}},
        'grand_brass': 'Bei Grand-Brass-Hörnern (mit Tuba-Unteroktave) entfällt die Low-Brass-Stütze.',
        'xy': {'x': [0.5, 1.0], 'y': [0.5, 1.0]}, 'unruhe': 'unabhängig.',
        'empfohlene_harmonien': ['HS-H44', 'HS-H57', 'HS-H59', 'HS-H71', 'XM-H49', 'AM-H61'],
        'harmonische_voraussetzung': 'beliebiger Akkordwechsel (HS-R26).',
    })
    # ---------------------------------------------------------------- B04
    B.append({
        'id': 'OC-B04', 'traeger': 'LOW BRASS', 'name': 'Rhythmischer Teilakkord', 'quelle_rhythmus': 'AM-R29', 'periode': 3840,
        'formen': {'voll': {'beschreibung': 'Trompeten setzen nur die drei Akzente der 3+3+2-Gruppen als Zweiklang; Low Brass übernimmt den Kurzen Bass; Streicher-KF spielt weiter alle Achtel.',
                            'TRUMPETS': {'stimmen': 2, 'plan': [['T', 'SUS'], ['Q', 'R']], 'register': (62, 81), 'zentrum': 71, 'gebunden': False,
                                         'angriffe': rhythmus_angriffe(R, 'AM-R29', 'Kurze Fläche', indizes={0, 3, 6})},
                            'LOW BRASS': {'stimmen': 1, 'bass_linie': [ref_aus_quelle(e['tonfunktion']) for e in R['AM-R29']['spuren']['Kurzer Bass']],
                                          'register': (28, 52), 'angriffe': rhythmus_angriffe(R, 'AM-R29', 'Kurzer Bass')}}},
        'schweigen': {'HORNS': 'bewusst: Atem für folgende Choral-/Kulminationsgedanken; keine Mittelstimmen-Verdopplung der KF-Achtel'},
        'farbtraeger': 'Vollständiger Akkord bleibt in der Streicher-KF; Trompeten tragen Terz (bzw. Sus) und Quinte als Glanz.',
        'bindung': 'keine.', 'atem': 'Trompeten kurz, Pausen von 4 bzw. 2 Sechzehnteln.',
        'uebernahme': {'voll': {'ersetzt': ['KB (Kurzer Bass aus AM-R29)'], 'unabhaengig': ['KF (AM-R29 vollständig)', 'HM/GS']}},
        'grand_brass': 'nicht verwenden (kurze Akzente, Low Brass ist eigener Bassträger).',
        'xy': {'x': [0.25, 0.6], 'y': [0.65, 1.0]}, 'unruhe': 'unabhängig.',
        'empfohlene_harmonien': ['AM-H58', 'AM-H56', 'AM-H59', 'AM-H63'],
        'harmonische_voraussetzung': 'beliebiger Akkordwechsel (AM-R29). Low-Brass-Ton Q: nächstgelegene Quinte über dem Bass.',
    })
    # ---------------------------------------------------------------- B05
    B.append({
        'id': 'OC-B05', 'traeger': 'LOW BRASS', 'name': 'Tiefer Bläserblock', 'quelle_rhythmus': 'JW-R46', 'periode': 7680,
        'formen': {'voll': {'beschreibung': 'Low Brass trägt allein einen vierstimmigen tiefen Block in Halben (Forschungsraster „KF (Blech)“).',
                            'LOW BRASS': {'stimmen': 4, 'bass': True, 'plan': [['Q', 'R'], ['R', 'Q'], ['T', 'SUS']], 'register': (43, 62), 'zentrum': 52, 'gebunden': False,
                                          'angriffe': raster_angriffe(FR, 'JW-R46', 'KF', velocity=80)}}},
        'schweigen': {'HORNS': 'bewusst: Schwere ohne Glanz; Hörner nur bei ausdrücklichem Steigerungsgedanken (nicht Teil dieses Satzes)',
                      'TRUMPETS': 'bewusst'},
        'farbtraeger': 'Terz im obersten Low-Brass-Ton; Grundton und Quinte darunter, Bass unten.',
        'bindung': 'keine: Halbe Noten werden als Schwerpunkte neu angesetzt (Quellraster X-------X-------).',
        'atem': 'Note-off und Note-on am selben Tick; Atem nach jedem zweiten Takt (letzte Halbe −240 Ticks).',
        'stich': 'Die ST-Spur von JW-R46 bleibt fester, nicht transponierter Stich-Trigger und gehört nicht zum Blechsatz.',
        'velocity': 'Forschungsraster ohne Velocity; Akzent X → 80 (eigene Festlegung E).',
        'uebernahme': {'voll': {'ersetzt': ['KF', 'LB für diesen Gedanken (Low Brass trägt Bass und Akkord)'], 'unabhaengig': ['ST', 'HM/GS']}},
        'grand_brass': 'Grand Brass ist kein Ersatz: es ist eine Hornfarbe mit Tuba-Unteroktave, kein vierstimmiges Posaunenfundament.',
        'xy': {'x': [0.0, 0.4], 'y': [0.55, 1.0]}, 'unruhe': '0–0,4 bevorzugt.',
        'empfohlene_harmonien': ['JW-H56', 'HS-H06', 'AM-H54'],
        'harmonische_voraussetzung': 'langsamer harmonischer Rhythmus (Quelle).',
    })
    # ---------------------------------------------------------------- B06
    B.append({
        'id': 'OC-B06', 'traeger': 'TRUMPETS', 'name': 'Bedrohlicher geschichteter Klang', 'quelle_rhythmus': 'HE-R18', 'periode': 15360,
        'formen': {'voll': {'beschreibung': 'Low Brass hält die untere Komponente (Cm) samt Bass mit versetzter Atmung; Trompeten setzen die obere Komponente (F♯m) vereinzelt im Raster HE-R18.',
                            'LOW BRASS': {'stimmen': 4, 'komponente': 'unten', 'halte_plan': {'B': [4], 'K-unten-1': [2, 6], 'K-unten-2': [3, 7], 'K-unten-3': [5]},
                                          'velocity': 46, 'register': (24, 60)},
                            'TRUMPETS': {'stimmen': 1, 'komponente': 'oben', 'linie': [ref('K-oben-3'), ref('K-oben-2'), ref('K-oben-1'), ref('K-oben-2')],
                                         'angriffe': raster_angriffe(FR, 'HE-R18', 'TU', velocity=66)}}},
        'schweigen': {'HORNS': 'bewusst: zwei klar getrennte Schichten (Quelle: Abstand > 1 Oktave)'},
        'farbtraeger': 'Polychord: untere Komponente C–E♭–G vollständig in Low Brass, obere Komponente F♯–A–C♯ vollständig in den Trompeten (über die vier Einsätze verteilt).',
        'bindung': 'Low-Brass-Stimmen halten bis zu ihrem Atem; versetzt, damit die untere Komponente nie vollständig verschwindet.',
        'atem': 'je Stimme 240 Ticks vor den Takten 2/3/4/5/6/7 (versetzt, siehe halte_plan); längste Haltekette 4 Takte.',
        'register_hinweis': 'Obere Komponente in Quelllage MIDI 78–85 (F♯5–C♯6 wissenschaftlich; STROMSCORE-Anzeige F♯4–C♯5). Am tatsächlichen Trompetenpatch zu prüfen (P); keine Oktavfaltung als Reparatur.',
        'uebernahme': {'voll': {'ersetzt': ['LF (untere Komponente)', 'LB (Bass C2)', 'TU (obere Komponente vereinzelt)'], 'unabhaengig': ['HM/GS']}},
        'grand_brass': 'nicht verwenden.',
        'xy': {'x': [0.0, 0.35], 'y': [0.1, 0.5]}, 'unruhe': 'Quelle Z 0,65; Eignung 0,4–1,0; keine Schwelle.',
        'empfohlene_harmonien': ['HE-H51'],
        'harmonische_voraussetzung': 'getrennte Komponenten (HarmonicLayerBinding upper_root/upper_notes); obere Schicht setzt nie mit der unteren ein.',
    })
    # ---------------------------------------------------------------- B07
    B.append({
        'id': 'OC-B07', 'traeger': 'HORNS', 'name': 'Hymnische Kulmination', 'quelle_rhythmus': 'AM-R38', 'periode': 3840,
        'formen': {'voll': {'beschreibung': 'Hörner tragen den Viertelchoral, Trompeten markieren 1 und 3 als Zweiklang, Low Brass führt den Choralbass mit Posaunen-Halben.',
                            'HORNS': {'stimmen': 3, 'plan': [['T', 'SUS'], ['Q', 'R'], ['S', 'N', 'SX', 'X', 'R']], 'register': (52, 72), 'zentrum': 62, 'gebunden': False,
                                      'angriffe': rhythmus_angriffe(R, 'AM-R38', 'Kurze Fläche')},
                            'TRUMPETS': {'stimmen': 2, 'plan': [['R', 'Q'], ['T', 'SUS']], 'register': (64, 82), 'zentrum': 73, 'gebunden': False,
                                         'angriffe': rhythmus_angriffe(R, 'AM-R38', 'Kurze Fläche', indizes={0, 2}, dauer_max=480)},
                            'LOW BRASS': {'stimmen': 2, 'bass_linie': [ref_aus_quelle(e['tonfunktion']) for e in R['AM-R38']['spuren']['Kurzer Bass']],
                                          'register': (28, 48), 'angriffe': rhythmus_angriffe(R, 'AM-R38', 'Kurzer Bass'),
                                          'posaune': {'plan': [['R', 'Q']], 'register': (45, 58), 'zentrum': 52,
                                                      'angriffe': [{'at': 0, 'dauer': 1920, 'vel': 68, 'quelle': {'id': 'AM-R38', 'spur': 'Kurzer Bass', 'index': 0}},
                                                                   {'at': 1920, 'dauer': 1920, 'vel': 64, 'quelle': {'id': 'AM-R38', 'spur': 'Kurzer Bass', 'index': 2}}]}}}},
        'schweigen': {},
        'farbtraeger': 'Terz und Septime/None/Sus in den Hörnern; Trompeten Grundton/Quinte + Terz; Low Brass Bass und Grundton/Quinte.',
        'bindung': 'keine im Viertelchoral; Posaunen-Halbe binden nicht.',
        'atem': 'Atem am Ende jedes vierten Taktes (−240 Ticks) für Hörner und Low Brass.',
        'haltewert': 'Trompeten (Short Marcato) nur auf 1 und 3, Dauer 480.',
        'uebernahme': {'voll': {'ersetzt': ['KF (121381)', 'KB', 'LF ruht in der Kulmination (sonst doppelter vollständiger Akkord)'], 'unabhaengig': ['HM/GS']}},
        'grand_brass': 'Grand Brass als Hornträger ersetzt dann die Posaunen-Halben von Low Brass (eingebaute Tuba-Unteroktave); der Choralbass bleibt.',
        'xy': {'x': [0.55, 1.0], 'y': [0.75, 1.0]}, 'unruhe': '0–0,4 bevorzugt.',
        'empfohlene_harmonien': ['AM-H70', 'AM-H62', 'AM-H44', 'XM-H49', 'XM-H50'],
        'harmonische_voraussetzung': 'beliebiger Akkordwechsel. NX: diatonischer Schritt (Modelltonvorrat) zum nächsten Basston; Tonabsicht V mit Ziel, falls nicht Akkordton.',
    })
    # ---------------------------------------------------------------- B08
    B.append({
        'id': 'OC-B08', 'traeger': None, 'name': 'Ruhiger archaischer Satz', 'quelle_rhythmus': 'JG-H-065 (Akkorddauern)', 'periode': 23040,
        'formen': {'voll': {'beschreibung': 'Exakter vierstimmiger Quellsatz JG-H-065: Bassstimme in Low Brass, drei Oberstimmen in den Hörnern; gestaffelter Eintritt tief zuerst.',
                            'LOW BRASS': {'stimmen': 1, 'quellstimmen': ['B'], 'staffel': [0]},
                            'HORNS': {'stimmen': 3, 'quellstimmen': ['A1', 'A2', 'A3'], 'staffel': [160, 320, 480]}},
                   'ausgeduennt': {'beschreibung': 'Mit Lead JG-M-017: Mittelstimmen entfallen (Quelle: „Mittelstimmen dürfen ausgedünnt werden, Bass und Spitzenton bleiben“). '
                                                  'Eine Mittelstimme bleibt nur, wenn sie die Terz trägt – sonst verlöre der Gesamtsatz seine Farbe (Dm ohne F).',
                                   'LOW BRASS': {'stimmen': 1, 'quellstimmen': ['B'], 'staffel': [0]},
                                   'HORNS': {'stimmen': 2, 'quellstimmen': ['A1', 'A2', 'A3'], 'auswahl': 'spitze+terz', 'staffel': [160, 320, 480]}}},
        'schweigen': {'TRUMPETS': 'bewusst: ruhiger Satz ohne Glanz'},
        'farbtraeger': 'Terz jedes Dreiklangs liegt in den Hörnern (Quellvoicing).',
        'bindung': 'Am Periodenwechsel Dm → Dm halten alle Stimmen (Quelle: physisch gehalten D3, F3, A3, D4).',
        'atem': 'Gemeinsamer Atem 240 Ticks vor Takt 3 und Takt 5 jeder Periode; längste Haltekette 4 Takte.',
        'velocity': 'ruhig 58 (eigene Festlegung E; Katalog ohne Velocity).',
        'uebernahme': {'voll': {'ersetzt': ['LF (Choral)', 'LB'], 'unabhaengig': ['HM (Lead JG-M-017, dann Ausdünnung)']}},
        'grand_brass': 'Grand Brass als Hornträger: die eingebaute Tuba-Unteroktave verdoppelt die Oberstimmen eine Oktave tiefer und läge im Bereich des Basses – nur verwenden, wenn Low Brass dann schweigt.',
        'xy': {'x': [0.0, 0.5], 'y': [0.4, 1.0]}, 'unruhe': 'Quelle Z 0,0–0,3.',
        'empfohlene_harmonien': ['JG-H-065', 'HS-H06 (gleiche Satzlogik, nur bei vorhandenem 4-stimmigem Quellvoicing)'],
        'harmonische_voraussetzung': 'vollständiges vierstimmiges Quellvoicing.',
    })
    return B
