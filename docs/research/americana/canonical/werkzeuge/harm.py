"""Verarbeitet und prüft die harmonischen Modelle."""
import math
from collections import Counter
from theory import parse, gen_upper, gen_poly, place_bass, motion, set_vl_distance, Chord, SYMMETRIC, QUAL
import data_harm

ISSUES = []   # (Schwere, Bereich, ID, Text)


def issue(sev, area, ident, text):
    ISSUES.append((sev, area, ident, text))


def build_models():
    models = []
    for i, m in enumerate(data_harm.M, 1):
        m = dict(m)
        m['id'] = f'H{i:02d}'
        m['chords'] = parse(m['seq'])
        models.append(m)
    keymap = {m['key']: m['id'] for m in models}
    for m in models:
        voice_model(m)
    return models, keymap


def voice_model(m):
    chords = m['chords']
    pedal = m['pedal']
    n = max(4, max(len(c.pcs) for c in chords))
    n = min(n, 6)
    target = 10 + m['lage']
    lo = -5
    ped_pitches = []
    if pedal:
        b = place_bass(pedal[0])
        ped_pitches = [b]
        for pc in pedal[1:]:
            p = b + ((pc - b) % 12 or 12)
            if p - ped_pitches[-1] < 3:   # enge Halbton-/Ganztonpedale nicht im tiefen Register stapeln
                p += 12
            ped_pitches.append(p)
        lo = max(lo, max(ped_pitches) + 1)
    m['pedal_pitches'] = ped_pitches
    def run(first_target):
        prev_up, prev_b = None, None
        vs = []
        for ci, ch in enumerate(chords):
            if pedal:
                bass = ped_pitches[0]
            else:
                bass = place_bass(ch.bass_pc, prev_b)
            if m.get('additiv'):
                up = sorted(p for (p, st, du) in m.get('additiv') if st <= start_of(chords, ci) < st + du)
            elif ch.q == 'POLY':
                up = gen_poly(ch)
            else:
                lo_eff = lo if (pedal or prev_up is None) else max(-10, min(lo, prev_up[0] - 3))
                up = gen_upper(ch, n if ch.q != 'tt' else 4, prev_up, lo=lo_eff,
                               target=(first_target if prev_up is None else target), mode=m['vtyp'] if m['vtyp'] != 'offen' else 'eng',
                               pull=0.35)
            while bass >= up[0]:
                bass -= 12
            vs.append({'bass': bass, 'ober': up})
            prev_up, prev_b = up, bass
        return vs

    for ch in chords:
        if pedal and ch.bass_pc != pedal[0] % 12:
            issue('FEHLER', 'Harmonik', m['id'], f'Akkord {ch.code()}: Bass {ch.bass_pc} ≠ Pedal {pedal[0]}')
    best, bestc = None, 1e9
    for ft in range(target - 6, target + 7, 2):
        vs = run(ft)
        seq = vs + vs[:1]
        cost = 0
        for a, b in zip(seq, seq[1:]):
            if len(a['ober']) == len(b['ober']):
                mv = [abs(x - y) for x, y in zip(a['ober'], b['ober'])]
                cost += sum(mv) + 1.5 * max(mv)
        mean = sum(sum(v['ober']) / len(v['ober']) for v in vs) / len(vs)
        cost += 0.8 * abs(mean - target)
        if cost < bestc:
            best, bestc = vs, cost
    voicings = best
    if m['vtyp'] == 'offen':
        # weite Lage (Copland-Prinzip): unterste Oberstimme eine Oktave tiefer, Lücke zur Mittellage
        nv = []
        for v in voicings:
            o = v['ober']
            if o[0] - 12 > v['bass'] + 2:
                up = sorted([o[0] - 12] + o[1:])
            elif o[-1] + 12 <= 34:
                up = sorted([o[0]] + [p + 12 for p in o[1:]])
            else:
                up = list(o)
            nv.append({'bass': v['bass'], 'ober': up})
        voicings = nv
    m['voicings'] = voicings
    m['n_ober'] = n


def start_of(chords, idx):
    return sum(c.beats for c in chords[:idx])


def validate_model(m):
    ident = m['id']
    chords = m['chords']
    total = sum(c.beats for c in chords)
    if total % 4:
        issue('FEHLER', 'Harmonik', ident, f'Periodenlänge {total} Viertel ist kein ganzzahliges Vielfaches eines 4/4-Takts')
    m['periode_takte'] = total / 4
    for ci, (ch, v) in enumerate(zip(chords, m['voicings'])):
        up_pcs = {p % 12 for p in v['ober']}
        if ch.q == 'CL' and m.get('additiv'):
            ok = up_pcs == set(ch.pcs)
        else:
            ok = up_pcs == set(ch.pcs)
        if not ok:
            issue('FEHLER', 'Harmonik', ident, f'Akkord {ci+1} {ch.code()}: Oberstimmen {sorted(up_pcs)} ≠ Akkordtöne {ch.pcs}')
        if v['bass'] % 12 != ch.bass_pc:
            issue('FEHLER', 'Harmonik', ident, f'Akkord {ci+1}: Basston {v["bass"]%12} ≠ deklariert {ch.bass_pc}')
        if v['bass'] >= v['ober'][0]:
            issue('FEHLER', 'Harmonik', ident, f'Akkord {ci+1}: Bass nicht tiefste Stimme')
        if ch.beats <= 0:
            issue('FEHLER', 'Harmonik', ident, f'Akkord {ci+1}: Dauer ≤ 0')
    # additive Struktur prüfen
    if m.get('additiv'):
        for (p, st, du) in m.get('additiv'):
            if st + du != total:
                issue('HINWEIS', 'Harmonik', ident, f'Additiver Ton {p} endet bei {st+du}, Periode {total}')
    # Stimmführung (nur gleich große Voicings)
    vl = []
    seq = m['voicings'] + [m['voicings'][0]]
    for a, b in zip(seq, seq[1:]):
        if len(a['ober']) == len(b['ober']) and not m.get('additiv'):
            mv = motion(a['ober'], b['ober'])
            vl.append(mv)
        else:
            vl.append(None)
    m['stimmbewegung'] = vl
    quiet = m['y'] < 0.35
    for i, mv in enumerate(vl):
        if mv is None:
            continue
        if m.get('sequenz') and i == len(vl) - 1:
            continue
        mx = max(abs(x) for x in mv)
        if quiet and mx > 5:
            issue('HINWEIS', 'Stimmführung', ident, f'Übergang {i+1}→{(i+1)%len(chords)+1}: Sprung {mx} HT in ruhigem Modell')
        if mx > 7:
            issue('WARNUNG', 'Stimmführung', ident, f'Übergang {i+1}: Einzelstimme springt {mx} HT')
    # Lage
    allp = [p for v in m['voicings'] for p in v['ober']] + [v['bass'] for v in m['voicings']]
    if min(allp) < -24 or max(allp) > 34:
        issue('WARNUNG', 'Harmonik', ident, f'Lage außerhalb −24..+34: {min(allp)}..{max(allp)}')


def signature(m):
    r0 = m['chords'][0].root
    return tuple((tuple(sorted((p - r0) % 12 for p in c.pcs)), (c.bass_pc - r0) % 12) for c in m['chords'])


def distinctness(models):
    """Exakte Dubletten (bis auf Transposition/Rotation) und starke Ähnlichkeiten finden."""
    sims = []
    def rot_sigs(m):
        chs = m['chords']
        out = set()
        for k in range(len(chs)):
            rc = chs[k:] + chs[:k]
            r0 = rc[0].root
            out.add(tuple((tuple(sorted((p - r0) % 12 for p in c.pcs))) for c in rc))
        return out
    sigs = {m['id']: rot_sigs(m) for m in models}
    for i, a in enumerate(models):
        for b in models[i + 1:]:
            if sigs[a['id']] & sigs[b['id']]:
                issue('FEHLER', 'Eigenständigkeit', a['id'], f'Akkordfolge identisch (transponiert/rotiert) mit {b["id"]}')
            # Mengen-Ähnlichkeit (Akkord-Tonklassenmengen relativ zum Zentrum)
            A = {frozenset(c.pcs) for c in a['chords']}
            B = {frozenset(c.pcs) for c in b['chords']}
            j = len(A & B) / len(A | B)
            if j >= 0.6:
                sims.append((a['id'], b['id'], round(j, 2)))
    return sims


_cache = {}


def vl(A, B):
    k = (frozenset(A), frozenset(B))
    if k not in _cache:
        _cache[k] = set_vl_distance(sorted(A), sorted(B))
    return _cache[k]


def neighbours(models, k=4):
    """Berechnete Morphing-Nachbarn: harmonischer Drehpunkt (geringste Stimmführungsdistanz zwischen
    irgendeinem Akkord von A und irgendeinem von B) kombiniert mit XY-Abstand."""
    for a in models:
        cand = []
        for b in models:
            if a is b:
                continue
            best = None
            for ia, ca in enumerate(a['chords']):
                for ib, cb in enumerate(b['chords']):
                    if ca.q == 'CL' and a.get('additiv') or cb.q == 'CL' and b.get('additiv'):
                        continue
                    d = vl(ca.pcs, cb.pcs)
                    common = len(set(ca.pcs) & set(cb.pcs))
                    key = (d, -common)
                    if best is None or key < best[0]:
                        best = (key, ia, ib, d, common)
            if best is None:
                continue
            xy = math.hypot(a['x'] - b['x'], a['y'] - b['y'])
            score = xy * 10 + best[3] * 0.8 - best[4] * 0.3
            cand.append((score, b['id'], best[1], best[2], best[3], best[4], round(xy, 3)))
        cand.sort()
        a['nachbarn'] = [dict(id=c[1], pivot_von=c[2] + 1, pivot_nach=c[3] + 1, stimmfuehrungsdistanz=c[4],
                              gemeinsame_toene=c[5], xy_abstand=c[6],
                              empfehlung='Morph' if (c[4] <= 3 and c[5] >= 1) else ('Morph über Zwischenstufe' if c[4] <= 5 else 'regulärer Wechsel'))
                         for c in cand[:k]]


def region_check(models, regions):
    for m in models:
        ds = sorted((math.hypot(m['x'] - r[1], m['y'] - r[2]), key) for key, r in regions.items())
        nearest = [d[1] for d in ds[:2]]
        m['naechste_regionen'] = nearest
        if m['region'] not in nearest:
            issue('FEHLER', 'XY-Feld', m['id'], f'deklarierte Region {m["region"]} ist nicht unter den zwei nächsten ({nearest})')


# ---------------------------------------------------------------- Zwillinge und Ankerprüfung (X-MAS/AMERICANA)
FUNC = {'1': 0, '3': 4, 'b3': 3, '5': 7, '#5': 8, 'b5': 6, '9': 2, 'b9': 1, '6': 9, 'b6': 8, '7': 10, 'maj7': 11}


def apply_op(ch, voicing, op):
    """Wendet eine Zwillingsoperation (z. B. '5>#5') auf einen Akkord an, falls der Ausgangston vorkommt.
    Rückgabe (neue Tonklassen, neue Oberstimmen) oder None."""
    a, b = op.split('>')
    src = (ch.root + FUNC[a]) % 12
    dst = (ch.root + FUNC[b]) % 12
    if src not in ch.pcs or dst in ch.pcs:
        return None
    if a == '3' and ch.q not in ('M', 'add9', 'maj7', '7', 'M6', '69', 'maj9', '9', 'add#11', 'maj7#11', '7b9'):
        return None
    d = FUNC[b] - FUNC[a]
    new_up = [p + d if p % 12 == src else p for p in voicing['ober']]
    if voicing['bass'] % 12 == src:
        return None  # Bass bleibt unangetastet (Pedal-/Basserhalt)
    new_pcs = sorted((set(ch.pcs) - {src}) | {dst})
    return new_pcs, new_up


def build_twins(m):
    if not m['zwilling']:
        m['zwillinge'] = None
        return
    res = {}
    for stufe, nops in (('leicht', 1), ('stark', 2)):
        chords = []
        for ch, v in zip(m['chords'], m['voicings']):
            cur_pcs, cur_up, used = ch.pcs, v['ober'], []
            tmp = Chord(ch.root, 'CL', ch.beats, ch.bass_pc, pcs=ch.pcs)
            for op in m['zwilling']:
                if len(used) >= nops:
                    break
                r = apply_op(Chord(ch.root, 'CL', ch.beats, ch.bass_pc, pcs=cur_pcs), {'ober': cur_up, 'bass': v['bass']}, op)
                if r:
                    cur_pcs, cur_up = r
                    used.append(op)
            chords.append(dict(basis=ch.code(), operationen=used, tonklassen=cur_pcs, voicing_bass=v['bass'], voicing_ober=cur_up,
                               gemeinsame_tonklassen=sorted(set(ch.pcs) & set(cur_pcs)),
                               bewegung=[b - a for a, b in zip(v['ober'], cur_up)]))
        res[stufe] = chords
    m['zwillinge'] = res
    if all(not c['operationen'] for c in res['leicht']):
        issue('FEHLER', 'UNRUHE', m['id'], 'Zwilling ohne wirksame Operation')


def anker_checks(m):
    ident = m['id']
    # Tonartanker
    if not any(c.root == 0 or c.bass_pc == 0 for c in m['chords']):
        issue('FEHLER', 'Tonartanker', ident, 'Modell enthält weder Tonika-Grundton noch Tonika-Bass')
    # symmetrische Akkorde kanonisch
    for i, c in enumerate(m['chords']):
        if c.q in SYMMETRIC and c.root != c.bass_pc:
            issue('FEHLER', 'Symmetrische Akkorde', ident, f'Akkord {i+1} {c.code()}: symmetrischer Akkord nicht mit Grundton = Bass notiert')
    for i, (a, b) in enumerate(zip(m['chords'], m['chords'][1:] + m['chords'][:1])):
        if set(a.pcs) == set(b.pcs) and a.bass_pc == b.bass_pc and len(m['chords']) > 1:
            issue('FEHLER', 'Harmonik', ident, f'Wechsel {i+1}: identische Tonmenge und identischer Bass (kein harmonischer Wechsel)')
        if a.q in SYMMETRIC and b.q in SYMMETRIC and set(a.pcs) == set(b.pcs):
            issue('HINWEIS', 'Symmetrische Akkorde', ident, f'Wechsel {i+1}: gleiche symmetrische Tonmenge, nur Bassbewegung')
