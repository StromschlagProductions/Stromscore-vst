"""Liest die kanonischen Quelldaten aus dem Repository-Stand a3b7b2e und erzeugt einen
Quellenauszug mit SHA256-Prüfsummen. Es werden keine Quelldaten verändert oder ergänzt.

Zeitbasis des Auszugs: 960 PPQ, Sechzehntel = 240 Ticks, 4/4-Takt = 3840 Ticks.
"""
import csv, hashlib, json, os, re

REPO = os.environ.get('STROMSCORE_REPO', '/home/claude/stromschlagproductions/stromscore-vst')
COMMIT = 'a3b7b2e8dc677dee254f52b893ea66a5d29e2fa1'
Q = 960
S16 = 240
BAR = 3840

DATEIEN = {
    'AM_RHY': 'docs/research/americana/canonical/daten/rhythmische_modelle.json',
    'AM_HARM': 'docs/research/americana/canonical/daten/harmonische_modelle.json',
    'AM_MOT': 'docs/research/americana/canonical/daten/motiv_noten.csv',
    'AM_ERRATA': 'docs/research/americana/ERRATA.md',
    'XM_RHY': 'docs/research/xmas/canonical/daten/rhythmische_modelle.json',
    'XM_HARM': 'docs/research/xmas/canonical/daten/harmonische_modelle.json',
    'XM_MOT': 'docs/research/xmas/canonical/daten/motiv_noten.csv',
    'HS_RHY': 'docs/research/howard-shore/canonical-phase2/daten/rhythmische_modelle.json',
    'HS_HARM': 'docs/research/howard-shore/canonical-phase2/daten/harmonische_modelle.json',
    'HS_MOT': 'docs/research/howard-shore/canonical-phase2/daten/motiv_noten.csv',
    'KATALOG': 'data/harmony/catalog.json',
    'TYPEN': 'data/harmony/chord_types.json',
    'RT_AM': 'data/americana/vocabulary.json',
    'RT_XM': 'data/xmas/vocabulary.json',
    'RT_HS': 'data/shore/vocabulary.json',
    'RT_HE': 'data/herrmann/vocabulary.json',
    'RT_JG': 'data/goldsmith/vocabulary.json',
    'RT_JW': 'data/williams/motifs.json',
    'RT_JB': 'data/barry/vocabulary.json',
    'JW_KAN': 'docs/research/john-williams/STROMSCORE_John_Williams_Profil_Kanonisch.md',
    'HE_KAN': 'docs/research/bernard-herrmann/STROMSCORE_Bernard_Herrmann_Vokabular_Kanonisch.md',
    'JG_KAN': 'docs/research/jerry-goldsmith/STROMSCORE_Jerry_Goldsmith_Vokabular.md',
    'OC_MATERIAL': 'docs/research/orchestral-colours/MATERIALBESTAND.md',
    'OC_AUFTRAG': 'docs/research/orchestral-colours/CLAUDE_FOLGEAUFTRAEGE.md',
    'OC_ARCH': 'docs/research/orchestral-colours/ARCHITEKTUR.md',
    'OC_INSTR': 'docs/research/orchestral-colours/INSTRUMENTE.md',
    'OC_PLAN': 'docs/research/orchestral-colours/ENTWICKLUNGSPLAN.md',
    'QR_REPORT': 'docs/development/4.0/quality-revision/REPORT.md',
    'LAYERPLAN': 'Source/LayerPlan.h',
}

# Verwendete Quellobjekte (IDs bleiben unverändert)
RHYTHMEN = {'AM': ['R08', 'R09', 'R10', 'R11', 'R22', 'R28', 'R29', 'R34', 'R37', 'R38'],
            'XM': ['R14', 'R18', 'R31'],
            'HS': ['R11', 'R26']}
HARMONIEN = {'AM': ['H03', 'H05', 'H06', 'H13', 'H15', 'H18', 'H19', 'H24', 'H42', 'H53', 'H58', 'H60', 'H61', 'H70'],
             'XM': ['H14', 'H18', 'H19', 'H49'],
             'HS': ['H06', 'H41', 'H44']}
KATALOG_IDS = {90065: 'JG-H-065', 40056: 'JW-H56', 40061: 'JW-H61', 70051: 'HE-H51', 70018: 'HE-H18',
               50051: 'EM-H051', 30004: 'JB-H04', 30003: 'JB-H03'}
RT_FIGUREN = {'RT_AM': [121084, 121094, 121093, 121594, 121593, 121101, 121102, 121114, 121614, 121224,
                        121370, 121372, 121381],
              'RT_XM': [111144, 111311, 111312],
              'RT_HS': [101111, 101261],
              'RT_HE': [80180, 80090]}
MOTIVE = {'AM': ['M01', 'M03', 'M04', 'M09'], 'XM': ['M01'], 'HS': ['M01']}
FORSCHUNGSRASTER = {'JW-R10': 'JW_KAN', 'JW-R46': 'JW_KAN', 'JW-R47': 'JW_KAN', 'HE-R18': 'HE_KAN', 'HE-R09': 'HE_KAN'}

NAMEN_B = ['C', 'D♭', 'D', 'E♭', 'E', 'F', 'G♭', 'G', 'A♭', 'A', 'B♭', 'B']
NAMEN_K = ['C', 'C♯', 'D', 'E♭', 'E', 'F', 'F♯', 'G', 'A♭', 'A', 'B♭', 'B']


def pfad(k):
    return os.path.join(REPO, DATEIEN[k])


def sha(k):
    return hashlib.sha256(open(pfad(k), 'rb').read()).hexdigest()


def lade(k):
    return json.load(open(pfad(k), encoding='utf-8'))


def ton_name(midi, kreuz=False):
    n = (NAMEN_K if kreuz else NAMEN_B)[midi % 12]
    return f'{n}{midi // 12 - 1}'


def raster_parsen(zeile):
    """Parst eine Forschungs-Rasterzeile (X/x = Einsatz, - = Haltedauer, . = Pause, | = Taktstrich)."""
    s = zeile.replace('|', '')
    ev = []
    for i, c in enumerate(s):
        if c in 'Xx':
            ev.append({'einsatz': i, 'dauer': 1, 'akzent': c == 'X'})
        elif c == '-' and ev:
            ev[-1]['dauer'] += 1
    return {'schritte': len(s), 'ereignisse': ev}


def forschungsraster(rid, k):
    txt = open(pfad(k), encoding='utf-8').read()
    m = re.search(r'^#### ' + re.escape(rid) + r' · (.+)$', txt, re.M)
    if not m:
        raise SystemExit(f'Forschungsraster {rid} nicht gefunden – kein Ersatz erfunden.')
    block = txt[m.end():m.end() + 2000]
    code = re.search(r'```\n(.*?)```', block, re.S).group(1)
    spuren = {}
    for z in code.strip().split('\n'):
        rolle, raster = z.split(None, 1)
        spuren[rolle] = raster_parsen(raster.strip())
        spuren[rolle]['raster_text'] = raster.strip()
    zeile = lambda key: (re.search(r'- \*\*' + key + r':\*\* (.+)', block) or [None, ''])[1]
    return {'id': rid, 'name': m.group(1).strip(), 'spuren': spuren, 'rollen': zeile('Rollen'),
            'harmonische_voraussetzung': zeile('Harmonische Voraussetzung'), 'wirkung': zeile('Wirkung'),
            'quelle_datei': DATEIEN[k]}


def typen():
    t = lade('TYPEN')['types']
    return {x['id']: x for x in t}


def akkord_symbol(root, typ, bass, ty):
    s = NAMEN_K[root] + ty[typ]['suffix']
    if bass % 12 != root % 12:
        s += '/' + NAMEN_K[bass % 12]
    return s


def kontextvoicing(pcs_folge, lo=55, hi=69):
    """Eigene Realisierung für Katalogvorlagen ohne Quellvoicing: je Akkord alle Tonklassen einmal,
    Startlage im Fenster [lo,hi], danach kleinste Bewegung je Ton. Ausdrücklich keine Quelle."""
    out = []
    prev = None
    for pcs in pcs_folge:
        cand = []
        for pc in pcs:
            opts = [p for p in range(lo - 3, hi + 4) if p % 12 == pc]
            if prev is None:
                ziel = (lo + hi) / 2
                p = min(opts, key=lambda q: (abs(q - ziel), q))
            else:
                p = min(opts, key=lambda q: (min(abs(q - r) for r in prev), q))
            cand.append(p)
        cand = sorted(set(cand))
        out.append(cand)
        prev = cand
    return out


def harmonie_kanonisch(stil, mid):
    k = {'AM': 'AM_HARM', 'XM': 'XM_HARM', 'HS': 'HS_HARM'}[stil]
    d = lade(k)
    m = next(x for x in d['modelle'] if x['id'] == mid)
    ak = []
    union = set()
    for i, a in enumerate(m['akkorde']):
        mb = a['midi_beispiel_c']
        pcs = sorted(set(a['tonklassen']) | {a['bass_tonklasse']})
        union |= set(pcs)
        ak.append({'index': i, 'start': int(a['start_viertel'] * Q), 'dauer': int(a['dauer_viertel'] * Q),
                   'symbol': a['symbol_c'], 'grundton': a['grundton'], 'qualitaet': a['qualitaet'],
                   'tonklassen': sorted(set(a['tonklassen'])), 'bass': mb[0], 'ober': mb[1:],
                   'gehalten_aus_vorgaenger': []})
    return {'id': f'{stil}-{mid}', 'stil': stil, 'name': m['name'], 'schluessel': m['schluessel'],
            'xy': [m['x'], m['y']], 'takte': m['periode_takte'], 'modus': m['modus'],
            'pedal_tonklassen': m['pedal_tonklassen'], 'akkorde': ak, 'tonvorrat': sorted(union),
            'empfohlene_rhythmen': m.get('rhythmen', []), 'texturprofil': m.get('texturprofil'),
            'motive_zeitlich_kompatibel': m.get('motive_zeitlich_kompatibel'),
            'voicing_herkunft': 'Quelle (midi_beispiel_c, Bass = erster Ton)', 'quelle_datei': DATEIEN[k],
            'komponenten': None}


def harmonie_katalog(cid):
    kat = lade('KATALOG')
    ty = typen()
    t = next(x for x in kat['templates'] if x['id'] == cid)
    ak = []
    start = 0
    pcs_folge = []
    for c in t['chords']:
        pcs_folge.append(sorted({(c['root'] + i) % 12 for i in ty[c['type']]['intervals']}))
    vh = 'Quelle (Katalogvoicing relativ zu MIDI 60)'
    vs = t.get('voicings')
    if not vs:
        kv = kontextvoicing(pcs_folge)
        vh = 'Kontextvoicing (eigene Realisierung; Katalog liefert nur Tonklassen und Bass)'
    union = set()
    for i, c in enumerate(t['chords']):
        tk = pcs_folge[i]
        if vs:
            v = vs[i]
            bass = 60 + v['bass']
            noten = [60 + n for n in v['notes']]
            ober = [n for n in noten if n != bass]
            geh = [60 + n for n in v.get('held', [])]
        else:
            bass = 36 + (c['bass'] % 12)
            ober = kv[i]
            geh = []
        union |= set(tk) | {c['bass'] % 12}
        dauer = c['bars'] * BAR
        ak.append({'index': i, 'start': start, 'dauer': dauer,
                   'symbol': akkord_symbol(c['root'], c['type'], c['bass'], ty), 'grundton': c['root'],
                   'qualitaet': c['type'], 'tonklassen': tk, 'bass': bass, 'ober': sorted(ober),
                   'gehalten_aus_vorgaenger': sorted(geh)})
        start += dauer
    return {'id': KATALOG_IDS[cid], 'katalog_id': cid, 'stil': KATALOG_IDS[cid].split('-')[0],
            'name': t['name'], 'xy': t['xyz'][:2], 'z': t['xyz'][2], 'takte': start // BAR, 'modus': '',
            'pedal_tonklassen': [], 'akkorde': ak, 'tonvorrat': sorted(union), 'empfohlene_rhythmen': [],
            'voicing_herkunft': vh, 'quelle_datei': DATEIEN['KATALOG'], 'komponenten': None,
            'motive_zeitlich_kompatibel': None}


def bindungen_he():
    h = lade('RT_HE')
    return {x['source']: x for x in h['harmonies'] if x['source'] in ('HE-H51', 'HE-H18')}


def harmonien_alle():
    H = {}
    for stil, ids in HARMONIEN.items():
        for i in ids:
            h = harmonie_kanonisch(stil, i)
            H[h['id']] = h
    for cid in KATALOG_IDS:
        h = harmonie_katalog(cid)
        H[h['id']] = h
    b = bindungen_he()
    # HE-H51: zwei getrennte Komponenten (Laufzeitbindung), Bass C2 aus bass_notes
    he = H['HE-H51']
    bb = b['HE-H51']
    a = he['akkorde'][0]
    a['bass'] = bb['bass_notes'][0]
    oben = sorted(bb['upper_notes'])
    he['komponenten'] = {
        'unten': {'tonklassen': [0, 3, 7], 'toene': a['ober'], 'symbol': 'Cm', 'rolle_quelle': 'LF (gehalten)'},
        'oben': {'tonklassen': sorted({p % 12 for p in oben}), 'toene': oben, 'symbol': 'F♯m',
                 'rolle_quelle': 'TU oder AR (vereinzelt)',
                 'regel_quelle': 'obere Schicht setzt nie mit der unteren ein; Abstand > 1 Oktave'}}
    a['symbol'] = 'F♯m|Cm'
    he['tonvorrat'] = sorted(set(he['tonvorrat']) | set(he['komponenten']['oben']['tonklassen']))
    he['voicing_herkunft'] = 'Quelle (Katalogvoicing + Laufzeitbindung bass_notes/upper_notes)'
    h18 = H['HE-H18']
    h18['akkorde'][0]['bass'] = b['HE-H18']['bass_notes'][0]
    h18['voicing_herkunft'] = 'Quelle (Katalogvoicing + Laufzeitbindung bass_notes)'
    return H


def rhythmen_alle():
    R = {}
    for stil, ids in RHYTHMEN.items():
        k = {'AM': 'AM_RHY', 'XM': 'XM_RHY', 'HS': 'HS_RHY'}[stil]
        d = lade(k)
        for m in d['modelle']:
            if m['id'] in ids:
                rid = f'{stil}-{m["id"]}'
                R[rid] = {'id': rid, 'schluessel': m['schluessel'], 'name': m['name'],
                          'raster_pro_takt': m['raster_pro_takt'], 'periode_schritte': m['periode_schritte'],
                          'zeitart': m.get('zeitart', m.get('taktbezug')), 'spuren': m['spuren'],
                          'funktion': m.get('funktion'), 'ausdruck': m.get('ausdruck'),
                          'harmonische_voraussetzung': m.get('harmonische_voraussetzung'),
                          'quellenbezug': m.get('quellenbezug'), 'quelle_datei': DATEIEN[k]}
    return R


def figuren_alle():
    F = {}
    for k, ids in RT_FIGUREN.items():
        d = lade(k)
        for f in d['figures']:
            if f['id'] in ids:
                F[str(f['id'])] = {'id': f['id'], 'quelle': f['source'], 'part': f['part'], 'periode': f['period'],
                                   'ereignisse': [{'at': e['at'], 'dauer': e['duration'], 'velocity': e['velocity'],
                                                   'referenz': e.get('reference'), 'index': e.get('pitch'),
                                                   'funktion': e.get('function', 'A')} for e in f['events']],
                                   'unrest_low': f.get('unrest_low'), 'unrest_high': f.get('unrest_high'),
                                   'unrest_base': f.get('unrest_base'), 'bundle': f.get('bundle'),
                                   'quelle_datei': DATEIEN[k]}
    return F


def motive_alle():
    M = {}
    for stil, ids in MOTIVE.items():
        k = {'AM': 'AM_MOT', 'XM': 'XM_MOT', 'HS': 'HS_MOT'}[stil]
        rows = list(csv.DictReader(open(pfad(k), encoding='utf-8-sig'), delimiter=';'))
        for i in ids:
            noten = [{'offset': int(r['offset']), 'at': int(r['einsatz']) * S16, 'dauer': int(r['dauer']) * S16}
                     for r in rows if r['motiv'] == i and r['fassung'] == 'Grundform']
            M[f'{stil}-{i}'] = {'id': f'{stil}-{i}', 'noten': noten, 'quelle_datei': DATEIEN[k],
                                'lage_regel': 'Kontext-Hauptmelodie: MIDI 72 + Offset (Referenz C wie in den kanonischen Szenen)'}
    jw = lade('RT_JW')['motifs']
    for m in jw:
        if m['id'] in ('JW-M43', 'JW-M36'):
            M[m['id']] = {'id': m['id'], 'runtime_id': m['runtime_id'], 'kontext': m['context'],
                           'noten': [{'pitch': n['pitch'], 'at': n['at_ticks'], 'dauer': n['length_ticks']} for n in m['notes']],
                           'quelle_datei': DATEIEN['RT_JW']}
    he = lade('RT_HE')['motifs']
    for m in he:
        if m['source'] == 'HE-M13':
            nn = {'C4': 60, 'Eb4': 63}
            M['HE-M13'] = {'id': 'HE-M13', 'runtime_id': m['id'],
                           'noten': [{'pitch': nn[n['pitch']], 'at': n['at_ticks'], 'dauer': n['duration_ticks']} for n in m['notes']],
                           'funktionen': m['functions'], 'quelle_datei': DATEIEN['RT_HE']}
    jg = lade('RT_JG')['leads']
    for m in jg:
        if m['source'] == 'JG-M-017':
            M['JG-M-017'] = {'id': 'JG-M-017', 'runtime_id': m['id'],
                             'noten': [{'pitch': n['note'], 'at': n['start'], 'dauer': n['dur'], 'velocity': n['vel'],
                                        'absicht': n['intent'], 'kontext': n['context']} for n in m['notes']],
                             'quelle_datei': DATEIEN['RT_JG']}
    return M


def auszug():
    return {
        'repository_commit': COMMIT,
        'zeitbasis': {'ppq': Q, 'sechzehntel': S16, 'takt_4_4': BAR},
        'dateien': {k: {'pfad': v, 'sha256': sha(k)} for k, v in DATEIEN.items()},
        'rhythmen': rhythmen_alle(),
        'harmonien': harmonien_alle(),
        'figuren': figuren_alle(),
        'motive': motive_alle(),
        'forschungsraster': {r: forschungsraster(r, k) for r, k in FORSCHUNGSRASTER.items()},
        'zurueckgestellt_in_quelle': {
            'XM-R18': 'Tuba-Tapsen: B-1 (Schritt 3) und NX (Schritt 11) benötigen eine künftige Bass-/chromatische Zielauflösung; '
                      'kanonisch archiviert, als KB-Spur zurückgestellt (MATERIALBESTAND).'},
    }


if __name__ == '__main__':
    a = auszug()
    print(len(a['rhythmen']), len(a['harmonien']), len(a['figuren']), len(a['motive']), len(a['forschungsraster']))
