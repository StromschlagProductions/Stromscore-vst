"""Verarbeitung und Prüfung: Rhythmen, Motive, Morphing, XY-Verteilung."""
import math
from math import gcd
from collections import Counter
from theory import parse, Chord, gen_upper, place_bass, motion, SCALES, set_vl_distance, match_voices
from harm import issue
import data_rhythm, data_motif, data_morph

FUNCS_OK = {'B', 'B+12', 'B-12', 'Q', 'T', 'A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'A*', 'P', 'NX', 'V', 'V-',
            'DR:tief', 'DR:mittel', 'DR:hoch', 'DR:metall', 'DR:fell'}
MONO_ROLES = {'Kurzer Bass', 'Langer Bass', 'Hauptmelodie', 'Gegenstimme', 'Arpeggio', 'Tupfer', 'Stich'}


def lcm(a, b):
    return a * b // gcd(a, b)


# ------------------------------------------------------------------ Rhythmen
def build_rhythms():
    rs = []
    for i, r in enumerate(data_rhythm.R, 1):
        r = dict(r)
        r['id'] = f'R{i:02d}'
        rs.append(r)
    keymap = {r['key']: r['id'] for r in rs}
    for r in rs:
        validate_rhythm(r)
    return rs, keymap


def validate_rhythm(r):
    ident = r['id']
    bar = r['raster']
    zyklus = r['takt'] != '4/4'
    if not zyklus and r['periode'] % bar:
        issue('FEHLER', 'Rhythmik', ident, f'Periode {r["periode"]} kein Vielfaches des Takts ({bar})')
    if zyklus:
        per = r['periode']
        r['wiederkehr_takte'] = lcm(per, bar) // bar
        if per % bar == 0:
            issue('FEHLER', 'Rhythmik', ident, 'als Zyklus markiert, aber taktgleich')
    else:
        r['wiederkehr_takte'] = r['periode'] // bar
    if r['lane_perioden']:
        L = 1
        for v in r['lane_perioden'].values():
            L = lcm(L, v)
        if L != r['periode']:
            issue('FEHLER', 'Rhythmik', ident, f'Gesamtperiode {r["periode"]} ≠ kgV der Spurperioden {L}')
    for role, evs in r['lanes'].items():
        per = r['lane_perioden'].get(role, r['periode'])
        last_end = -1
        for (on, du, vel, fn) in sorted(evs):
            if fn not in FUNCS_OK:
                issue('FEHLER', 'Rhythmik', ident, f'{role}: unbekannte Tonfunktion {fn}')
            if not (0 <= on < per):
                issue('FEHLER', 'Rhythmik', ident, f'{role}: Einsatz {on} außerhalb der Periode {per}')
            if on + du > per:
                issue('FEHLER', 'Rhythmik', ident, f'{role}: Ereignis {on}+{du} überschreitet Periode {per}')
            if du <= 0:
                issue('FEHLER', 'Rhythmik', ident, f'{role}: Dauer ≤ 0')
            if not (1 <= vel <= 127):
                issue('FEHLER', 'Rhythmik', ident, f'{role}: Velocity {vel}')
            if role in MONO_ROLES and on < last_end:
                issue('FEHLER', 'Rhythmik', ident, f'{role}: Überlappung bei {on}')
            last_end = max(last_end, on + du)
            if role == 'Drums' and not fn.startswith('DR:'):
                issue('FEHLER', 'Rhythmik', ident, 'Drums mit Tonfunktion')
            if role != 'Drums' and fn.startswith('DR:'):
                issue('FEHLER', 'Rhythmik', ident, f'{role} mit Drum-Funktion')
    # Akzentstruktur
    r['akzente'] = {role: [on for (on, du, vel, fn) in evs if vel >= 90] for role, evs in r['lanes'].items()}


def rhythm_morphs(rs):
    by = {r['key']: r for r in rs}
    out = []
    for mid, name, rolle, chain in data_morph.RMORPH:
        steps = []
        for a, b in zip(chain, chain[1:]):
            ra, rb = by[a], by[b]
            def onsets(r):
                s = set()
                L = r['periode']
                for role, evs in r['lanes'].items():
                    for (on, du, vel, fn) in evs:
                        # auf Taktposition (4/4) normieren
                        s.add(round(on / r['raster'] * 16) % 16)
                return s
            oa, ob = onsets(ra), onsets(rb)
            common = sorted(oa & ob)
            steps.append(dict(von=ra['id'], nach=rb['id'], gemeinsame_taktpositionen=common,
                              neu=sorted(ob - oa), entfallen=sorted(oa - ob)))
            if not common:
                issue('HINWEIS', 'Rhythmus-Morph', mid, f'{ra["id"]}→{rb["id"]} ohne gemeinsame Taktposition')
        out.append(dict(id=mid, name=name, rolle=rolle, kette=[by[k]['id'] for k in chain], schritte=steps))
    return out


# ------------------------------------------------------------------ Motive
def chord_at(stuetze, t):
    for (st, du, tok) in stuetze:
        if st <= t < st + du:
            return tok
    return None


def tok_chord(tok):
    return parse(tok + '@4')[0]


def build_motifs(models):
    ms = []
    for i, m in enumerate(data_motif.MO, 1):
        m = dict(m)
        m['id'] = f'M{i:02d}'
        ms.append(m)
    keymap = {m['key']: m['id'] for m in ms}
    for m in ms:
        validate_motif(m)
        m['kompatible_modelle'] = compatible_models(m, models)
    # Paare
    for m in ms:
        if m['paar'] and m['paar'] not in keymap:
            issue('FEHLER', 'Motivik', m['id'], 'Partner fehlt')
    distinct_motifs(ms)
    return ms, keymap


def strong(m, on):
    if m['zyklus'] == 20:
        return on % 20 in (0, 12)
    return on % (8 if m['raster'] == 16 else 6) == 0


def check_notes(m, noten, stuetze, label, length):
    ident = m['id']
    scale = set(SCALES[m['skala']])
    last_end = 0
    for (p, on, du) in sorted(noten, key=lambda n: n[1]):
        if on < last_end:
            issue('FEHLER', 'Motivik', ident, f'{label}: Überlappung bei {on}')
        last_end = on + du
        if on + du > length:
            issue('FEHLER', 'Motivik', ident, f'{label}: Note bei {on} überschreitet Länge {length}')
        if p % 12 not in scale:
            issue('FEHLER', 'Motivik', ident, f'{label}: Ton {p} nicht in Skala {m["skala"]}')
        tok = chord_at(stuetze, on)
        if tok is None:
            issue('FEHLER', 'Motivik', ident, f'{label}: keine Stütze bei {on}')
            continue
        ch = tok_chord(tok)
        if strong(m, on) and p % 12 not in ch.pcs:
            issue('FEHLER', 'Motivik', ident, f'{label}: Schwerpunktton {p} bei {on} kein Akkordton von {tok}')
    # Stütze lückenlos
    t = 0
    for (st, du, tok) in sorted(stuetze):
        if st != t:
            issue('FEHLER', 'Motivik', ident, f'{label}: Stütze lückenhaft bei {t}')
        t = st + du
    if t != length:
        issue('FEHLER', 'Motivik', ident, f'{label}: Stütze endet bei {t}, Länge {length}')


def validate_motif(m):
    length = m['zyklus'] or int(m['takte'] * m['raster'])
    m['laenge_schritte'] = length
    check_notes(m, m['noten'], m['stuetze'], 'Grundform', length)
    if m['reharm']:
        check_notes(m, m['noten'], m['reharm'], 'Reharmonisierung', length)
    for name, e in m['endungen'].items():
        noten = [n for n in m['noten'] if n[1] < e['ab']] + e['noten']
        st = [s for s in m['stuetze'] if s[0] < e['ab']]
        # Stützen, die über 'ab' hinausreichen, kürzen
        st = [(a, min(d, e['ab'] - a), t) for (a, d, t) in st]
        st += e['stuetze']
        check_notes(m, noten, st, f'Endung {name}', length)
        e['volle_noten'] = sorted(noten, key=lambda n: n[1])
    # Kenngrößen
    ps = [n[0] for n in sorted(m['noten'], key=lambda n: n[1])]
    m['intervalle'] = [b - a for a, b in zip(ps, ps[1:])]
    m['ambitus'] = max(ps) - min(ps)
    m['kontur'] = ''.join('+' if x > 0 else '-' if x < 0 else '=' for x in m['intervalle'])


def distinct_motifs(ms):
    for i, a in enumerate(ms):
        for b in ms[i + 1:]:
            if a['intervalle'] == b['intervalle'] and [n[2] for n in a['noten']] == [n[2] for n in b['noten']]:
                issue('FEHLER', 'Motivik', a['id'], f'identisch (transponiert) mit {b["id"]}')
            n = min(len(a['intervalle']), len(b['intervalle']), 4)
            if n >= 3 and a['intervalle'][:n] == b['intervalle'][:n]:
                issue('HINWEIS', 'Motivik', a['id'], f'gleicher Kopf (erste {n} Intervalle) wie {b["id"]}')


def compatible_models(m, models):
    need = [frozenset(tok_chord(t).pcs) for (_, _, t) in m['stuetze']]
    out = []
    for h in models:
        have = {frozenset(c.pcs) for c in h['chords']}
        k = sum(1 for x in need if x in have)
        if k == len(need):
            out.append((h['id'], 'vollständig'))
        elif k >= max(1, len(set(need)) - 1) and len(set(need)) >= 2:
            out.append((h['id'], 'teilweise'))
    return out


# ------------------------------------------------------------------ Morphing
def build_morphs(models, mkey):
    by = {m['key']: m for m in models}
    out = []
    for f in data_morph.MF:
        f = dict(f)
        src, dst = by[f['von']], by[f['nach']]
        f['von_id'], f['nach_id'] = src['id'], dst['id']
        states = parse(f['states'])
        f['chords'] = states
        # Startvoicing aus Quellmodell
        start_idx = None
        for i, c in enumerate(src['chords']):
            if set(c.pcs) == set(states[0].pcs) and c.bass_pc == states[0].bass_pc:
                start_idx = i
                break
        if start_idx is None:
            issue('FEHLER', 'Morphing', f['key'], f'Startklang {states[0].code()} nicht im Quellmodell {src["id"]}')
            continue
        end_ok = any(set(c.pcs) == set(states[-1].pcs) and c.bass_pc == states[-1].bass_pc for c in dst['chords'])
        if not end_ok:
            issue('FEHLER', 'Morphing', f['key'], f'Zielklang {states[-1].code()} nicht im Zielmodell {dst["id"]}')
        v0 = src['voicings'][start_idx]
        n = max(len(v0['ober']), max(len(c.pcs) for c in states))
        up = v0['ober']
        if len(up) < n:
            up = gen_upper(states[0], n, None, target=sum(up) / len(up))
        lo = -5
        pedp = []
        if f['pedal']:
            pedp = src['pedal_pitches'][:len(f['pedal'])] if src['pedal_pitches'] else [place_bass(f['pedal'][0])]
            lo = max(lo, max(pedp) + 1)
        vs = [{'bass': pedp[0] if pedp else v0['bass'], 'ober': up}]
        prev_b = vs[0]['bass']
        for c in states[1:]:
            nn = max(4, len(c.pcs))
            lo_eff = lo if pedp else max(-10, min(lo, vs[-1]['ober'][0] - 3))
            u = gen_upper(c, nn, vs[-1]['ober'], lo=lo_eff)
            if pedp:
                b = pedp[0]
                if c.bass_pc != f['pedal'][0]:
                    issue('FEHLER', 'Morphing', f['key'], f'{c.code()} Bass ≠ Pedal')
            else:
                b = place_bass(c.bass_pc, prev_b)
            while b >= u[0]:
                b -= 12
            vs.append({'bass': b, 'ober': u})
            prev_b = b
        f['voicings'] = vs
        steps = []
        for i, (a, b) in enumerate(zip(vs, vs[1:])):
            pairs = match_voices(a['ober'], b['ober'])
            held = [x for x, y in pairs if x is not None and y is not None and x == y]
            moved = [(x, y, y - x) for x, y in pairs if x is not None and y is not None and x != y]
            ends = [x for x, y in pairs if y is None]
            starts = [y for x, y in pairs if x is None]
            mv = [abs(d) for _, _, d in moved] or [0]
            common_pc = sorted(set(states[i].pcs) & set(states[i + 1].pcs))
            steps.append(dict(von=states[i].code(), nach=states[i + 1].code(), gehaltene_toene=held,
                              bewegte_stimmen=moved, endende_stimmen=ends, einsetzende_stimmen=starts,
                              summe_ht=sum(mv), max_ht=max(mv),
                              gemeinsame_tonklassen=common_pc, bass_von=a['bass'], bass_nach=b['bass']))
            if max(mv) > 4:
                issue('HINWEIS', 'Morphing', f['key'], f'Schritt {i+1}: Einzelstimme bewegt sich {max(mv)} HT')
        f['schritte'] = steps
        # Dauern
        tot = sum(c.beats for c in states)
        if tot % 4:
            issue('FEHLER', 'Morphing', f['key'], f'Gesamtdauer {tot} Viertel nicht taktgleich')
        f['dauer_takte'] = tot / 4
        hr_src = min(c.beats for c in src['chords'])
        hr_dst = min(c.beats for c in dst['chords'])
        lo_b, hi_b = min(hr_src, hr_dst), max(c.beats for c in src['chords'] + dst['chords'])
        bad = [c.beats for c in states if c.beats < lo_b]
        f['dauern_vereinbar'] = not bad
        if bad:
            issue('HINWEIS', 'Morphing', f['key'], f'Zustandsdauer {bad} kürzer als harmonischer Rhythmus beider Modelle ({lo_b})')
        out.append(f)
    return out


def ladders(models):
    by = {m['key']: m for m in models}
    out = []
    for lid, name, anchor, chain in data_morph.LEITERN:
        a = parse(anchor + '@4')[0]
        ids = []
        for k in chain:
            h = by[k]
            ids.append(h['id'])
            if not any(set(c.pcs) == set(a.pcs) for c in h['chords']):
                issue('FEHLER', 'Leiter', lid, f'{h["id"]} enthält Anker {anchor} nicht')
        ys = [by[k]['y'] for k in chain]
        if ys != sorted(ys):
            issue('HINWEIS', 'Leiter', lid, 'Intensität nicht monoton steigend')
        out.append(dict(id=lid, name=name, anker=anchor, anker_c=a.name_c(), kette=ids, y=ys))
    return out


def regular_changes(models):
    """Paare mit großem XY-Abstand und ohne gemeinsamen Drehpunkt: regulärer Wechsel empfohlen."""
    out = []
    for i, a in enumerate(models):
        for b in models[i + 1:]:
            xy = math.hypot(a['x'] - b['x'], a['y'] - b['y'])
            if xy < 0.45:
                continue
            ta = {p for c in a['chords'] for p in c.pcs}
            tb = {p for c in b['chords'] for p in c.pcs}
            best = min(set_vl_distance(c.pcs, d.pcs) for c in a['chords'][:3] for d in b['chords'][:3])
            if best >= 4:
                out.append((a['id'], b['id'], round(xy, 2), best))
    return out


# ------------------------------------------------------------------ XY
def xy_stats(models):
    st = {}
    st['gesamt'] = len(models)
    st['y_unter_010'] = sum(1 for m in models if m['y'] < 0.10)
    st['y_unter_020'] = sum(1 for m in models if m['y'] < 0.20)
    st['unten_links'] = sum(1 for m in models if m['y'] < 0.33 and m['x'] < 0.33)
    st['oben'] = sum(1 for m in models if m['y'] >= 0.66)
    grid = Counter()
    for m in models:
        gx = min(int(m['x'] * 5), 4)
        gy = min(int(m['y'] * 5), 4)
        grid[(gx, gy)] += 1
    st['raster5x5'] = {f'{gx},{gy}': grid[(gx, gy)] for gx in range(5) for gy in range(5)}
    empty = [k for k, v in st['raster5x5'].items() if v == 0]
    st['leere_zellen'] = empty
    sysx = {}
    for m in models:
        sysx.setdefault(m['system'], []).append(m['x'])
    st['system_x'] = {k: (round(min(v), 2), round(max(v), 2), len(v)) for k, v in sysx.items()}
    for k, (lo, hi, n) in st['system_x'].items():
        if k in ('diatonisch', 'modal', 'chromatisch-mediantisch') and hi - lo < 0.6:
            issue('WARNUNG', 'XY-Feld', k, f'Systemtyp deckt nur X {lo}–{hi} ab')
    return st
