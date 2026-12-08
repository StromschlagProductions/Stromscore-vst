"""Verarbeitung und Prüfung: Rhythmen, Motive, Morphing, XY-Verteilung."""
import math
from math import gcd
from collections import Counter
from theory import parse, Chord, gen_upper, place_bass, motion, SCALES, set_vl_distance, match_voices
from harm import issue
import data_rhythm, data_motif, data_morph

FUNCS_OK = {'B', 'B+12', 'B-12', 'B+24', 'B+1', 'B-1', 'Q', 'T', 'T+12', 'A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'A*', 'A*+1', 'A*-1',
            'P', 'NX', 'V', 'V-', 'DR:tief', 'DR:fell', 'DR:snare', 'DR:pauke', 'DR:becken', 'DR:schelle', 'DR:glocke',
            'DR:triangel', 'DR:holz', 'DR:tamburin', 'DR:besen', 'DR:rim', 'DR:shaker'}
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
    art = r['art']
    zyklus = art.startswith('Zyklus')
    if art in ('6/8-Gefühl',) and bar != 12:
        issue('FEHLER', 'Rhythmik', ident, '6/8-Gefühl verlangt Raster 12')
    if art == 'Triolen' and bar not in (12, 24):
        issue('FEHLER', 'Rhythmik', ident, 'Triolen verlangen Raster 12 oder 24')
    if not zyklus and r['periode'] % bar:
        issue('FEHLER', 'Rhythmik', ident, f'Periode {r["periode"]} kein Vielfaches des Takts ({bar})')
    if zyklus:
        if r['periode'] % bar == 0:
            issue('FEHLER', 'Rhythmik', ident, 'als Zyklus markiert, aber taktgleich')
        r['wiederkehr_takte'] = lcm(r['periode'], bar) // bar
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
    allev = [e for evs in r['lanes'].values() for e in evs]
    vmax = max(e[2] for e in allev)
    top = sorted({e[0] for e in allev if e[2] == vmax})
    if art == '6/8-Gefühl' and any(t % 6 for t in top):
        issue('FEHLER', 'Rhythmik', ident, f'6/8-Gefühl, aber Hauptakzent nicht auf Gruppenbeginn ({top})')
    if art == 'Triolen' and any(t % (bar // 4) for t in top):
        issue('FEHLER', 'Rhythmik', ident, f'Triolen, aber Hauptakzent nicht auf einer Viertel ({top})')
    r['hauptakzente'] = top
    r['akzente'] = {role: [on for (on, du, vel, fn) in evs if vel >= 90] for role, evs in r['lanes'].items()}


def bar_positions(r):
    """Einsatzpositionen normiert auf 48 Teile je 4/4-Takt (exakt für Raster 12, 16, 24)."""
    out = set()
    for role, evs in r['lanes'].items():
        for (on, du, vel, fn) in evs:
            out.add(int(on * 48 // r['raster']) % 48)
    return out


def rhythm_morphs(rs):
    by = {r['key']: r for r in rs}
    out = []
    for mid, name, chain in data_morph.RMORPH:
        steps = []
        for a, b in zip(chain, chain[1:]):
            ra, rb = by[a], by[b]
            oa, ob = bar_positions(ra), bar_positions(rb)
            common = sorted(oa & ob)
            steps.append(dict(von=ra['id'], nach=rb['id'], gemeinsame_taktpositionen_48=common,
                              anteil_erhalten=round(len(common) / len(oa), 2) if oa else 0,
                              neu=sorted(ob - oa), entfallen=sorted(oa - ob)))
            if not common:
                issue('HINWEIS', 'Rhythmus-Morph', mid, f'{ra["id"]}→{rb["id"]} ohne gemeinsame Taktposition')
        out.append(dict(id=mid, name=name, kette=[by[k]['id'] for k in chain], schritte=steps))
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
        m['risikomuster'] = risk_check(m)
        if m['risikomuster']:
            issue('WARNUNG', 'Ähnlichkeit', m['id'], f'Risikomuster {m["risikomuster"]} – Motiv variieren')
        for e_name, e in m['endungen'].items():
            mm = dict(m, noten=e['volle_noten'])
            if risk_check(mm):
                issue('WARNUNG', 'Ähnlichkeit', m['id'], f'Endung {e_name}: Risikomuster')
    # Paare
    for m in ms:
        if m['paar'] and m['paar'] not in keymap:
            issue('FEHLER', 'Motivik', m['id'], 'Partner fehlt')
    distinct_motifs(ms)
    return ms, keymap


def strong(m, on):
    if m['zyklus']:
        return on % m['zyklus'] == 0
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
        if not m['chrom_ok'] and clash(p % 12, ch, du * 4 / m['raster'] >= 1):
            issue('FEHLER', 'Motivik', ident, f'{label}: Ton {p} bei {on} widerspricht der Akkordqualität von {tok}')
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
    length = int(m['takte'] * m['raster'])
    m['laenge_schritte'] = length
    check_notes(m, m['noten'], m['stuetze'], 'Grundform', length)
    if m.get('reharm'):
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


def model_chord_at(h, q):
    """Akkord des Modells zur Zeit q (Viertel, periodisch)."""
    per = sum(c.beats for c in h['chords'])
    q = q % per
    t = 0
    for c in h['chords']:
        if t <= q < t + c.beats:
            return c
        t += c.beats
    return h['chords'][-1]


def model_change_times(h):
    out, t = [], 0
    for c in h['chords']:
        out.append(t)
        t += c.beats
    return out, t


def clash(pc, ch, lang=True):
    """Nicht-Akkordton, der einer Qualitätsstufe des Akkords widerspricht: Dur-/Moll-Terz immer,
    Quint-Nachbarn (♭5/♯5) nur bei langen Werten (ab einer Viertel)."""
    if pc in ch.pcs:
        return False
    r, P = ch.root, set(ch.pcs)
    bad = set()
    if (r + 4) % 12 in P:
        bad.add((r + 3) % 12)
    if (r + 3) % 12 in P:
        bad.add((r + 4) % 12)
    if (r + 7) % 12 in P and lang:
        bad |= {(r + 6) % 12, (r + 8) % 12}
    return pc in bad


def sounding(noten, step):
    for (p, on, du) in noten:
        if on <= step < on + du:
            return p
    return None


def compatible_models(m, models):
    """Verträglichkeit über den ZEITLICHEN Harmonieverlauf: Das Motiv wird an jeder Taktposition des Modells
    angesetzt. An jedem Schwerpunkt des Motivs und an jedem Akkordwechsel des Modells während des Motivs muss der
    klingende Motivton Akkordton des dann klingenden Modellakkords sein."""
    q_per_step = 4 / m['raster']
    length = m['laenge_schritte']
    out = []
    for h in models:
        changes, per = model_change_times(h)
        good = []
        for bar in range(int(per // 4)):
            off = bar * 4
            ok = True
            pts = [st for st in range(length) if strong(m, st)]
            pts += [int(round((c - off) / q_per_step)) for c in changes for k in (0, 1)
                    for c in [c + k * per] if 0 <= (c - off) / q_per_step < length]
            for st in sorted(set(pts)):
                p = sounding(m['noten'], st)
                if p is None:
                    continue
                ch = model_chord_at(h, off + st * q_per_step)
                if p % 12 not in ch.pcs:
                    ok = False
                    break
            if ok:
                for (p, on, du) in m['noten']:
                    for k in range(du):
                        ch = model_chord_at(h, off + (on + k) * q_per_step)
                        if clash(p % 12, ch, du * q_per_step >= 1):
                            ok = False
                            break
                    if not ok:
                        break
            if ok:
                good.append(bar)
        if good:
            out.append((h['id'], good))
    return out


RISIKO = [
    ('P1', 'Kopf aus drei gleichen Tönen in gleichem Rhythmus'),
    ('P2', 'Vierton-Ostinato (Sekunde ab, Sekunde auf, Terz ab) in gleichen Werten, mehrfach'),
    ('P3', 'Choralkopf Ganzton auf – Ganzton ab – kleine Terz ab mit gedehntem Anfangston'),
    ('P4', 'vier oder mehr Halbtonschritte abwärts in kurzen Werten (Staccato-Chromatik)'),
    ('P5', 'Stufenkopf Ton–Ton–Sekunde–Sekunde aufwärts (Tonwiederholung + Skala)'),
]


def risk_check(m):
    hits = []
    ns = sorted(m['noten'], key=lambda n: n[1])
    ps = [n[0] for n in ns]
    ds = [n[2] for n in ns]
    iv = [b - a for a, b in zip(ps, ps[1:])]
    if len(ps) >= 3 and ps[0] == ps[1] == ps[2] and ds[0] == ds[1]:
        hits.append('P1')
    cnt = 0
    for i in range(len(iv) - 2):
        if iv[i] in (-1, -2) and iv[i + 1] in (1, 2) and iv[i + 2] in (-3, -4) and len(set(ds[i:i + 4])) == 1:
            cnt += 1
    if cnt >= 2:
        hits.append('P2')
    if len(iv) >= 3 and iv[0] == 2 and iv[1] == -2 and iv[2] == -3 and ds[0] > ds[1]:
        hits.append('P3')
    run = 0
    for i, x in enumerate(iv):
        run = run + 1 if (x == -1 and ds[i] <= 2) else 0
        if run >= 4:
            hits.append('P4')
            break
    if len(iv) >= 3 and iv[0] == 0 and iv[1] in (1, 2) and iv[2] in (1, 2):
        hits.append('P5')
    return hits


# ------------------------------------------------------------------ Morphing
def step_analysis(a, b, ca, cb):
    pairs = match_voices(a['ober'], b['ober'])
    held = [x for x, y in pairs if x is not None and y is not None and x == y]
    moved = [(x, y, y - x) for x, y in pairs if x is not None and y is not None and x != y]
    ends = [x for x, y in pairs if y is None]
    starts = [y for x, y in pairs if x is None]
    mv = [abs(d) for _, _, d in moved] or [0]
    return dict(von=ca.code(), nach=cb.code(), gehaltene_toene=held, bewegte_stimmen=moved, endende_stimmen=ends,
                einsetzende_stimmen=starts, summe_ht=sum(mv), max_ht=max(mv),
                gemeinsame_tonklassen=sorted(set(ca.pcs) & set(cb.pcs)), bass_von=a['bass'], bass_nach=b['bass'],
                bass_gehalten=a['bass'] == b['bass'])


def build_morphs(models, mkey):
    by = {m['key']: m for m in models}
    out = []
    for f in data_morph.MF:
        f = dict(f)
        src, dst = by[f['von']], by[f['nach']]
        f['von_id'], f['nach_id'] = src['id'], dst['id']
        states = parse(f['states'])
        f['chords'] = states
        start_idx = next((i for i, c in enumerate(src['chords'])
                          if set(c.pcs) == set(states[0].pcs) and c.bass_pc == states[0].bass_pc), None)
        if start_idx is None:
            issue('FEHLER', 'Morphing', f['key'], f'Startklang {states[0].code()} nicht im Quellmodell {src["id"]}')
            continue
        end_idx = next((i for i, c in enumerate(dst['chords'])
                        if set(c.pcs) == set(states[-1].pcs) and c.bass_pc == states[-1].bass_pc), None)
        if end_idx is None:
            issue('FEHLER', 'Morphing', f['key'], f'Zielklang {states[-1].code()} nicht im Zielmodell {dst["id"]}')
            continue
        f['start_akkord_index'], f['ziel_akkord_index'] = start_idx + 1, end_idx + 1
        v0 = src['voicings'][start_idx]
        lo = -5
        pedp = []
        if f['pedal']:
            pedp = src['pedal_pitches'][:1] if src['pedal_pitches'] else [v0['bass']]
            lo = max(lo, pedp[0] + 1)
        vs = [{'bass': v0['bass'], 'ober': list(v0['ober'])}]
        prev_b = v0['bass']
        for c in states[1:]:
            prev = vs[-1]['ober']
            nn = min(6, max(len(c.pcs), len(prev)))
            if len(set(c.pcs) - {p % 12 for p in prev}) > 0 and len(c.pcs) > len({p % 12 for p in prev}) and nn < 6:
                nn = len(prev) + 1          # hinzukommender Farbton erhält eine eigene, neu einsetzende Stimme
            mg = max([12] + [b - a for a, b in zip(prev, prev[1:])])
            lo_eff = lo if pedp else max(-10, min(lo, prev[0] - 3))
            u = gen_upper(c, nn, prev, lo=lo_eff, hi=max(26, max(prev) + 2), maxgap=mg)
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
        f['schritte'] = [step_analysis(a, b, states[i], states[i + 1]) for i, (a, b) in enumerate(zip(vs, vs[1:]))]
        for i, st in enumerate(f['schritte']):
            if st['max_ht'] > 4:
                issue('HINWEIS', 'Morphing', f['key'], f'Schritt {i+1}: Einzelstimme bewegt sich {st["max_ht"]} HT')
        # Direktsprung (Start → Ziel ohne Zwischenstufen) – jederzeit möglich
        mg0 = max([12] + [b - a for a, b in zip(v0['ober'], v0['ober'][1:])])
        nd = min(6, max(len(states[-1].pcs), len(v0['ober'])))
        if len(states[-1].pcs) > len({p % 12 for p in v0['ober']}) and nd < 6:
            nd = len(v0['ober']) + 1
        vd = {'bass': vs[-1]['bass'], 'ober': gen_upper(states[-1], nd, v0['ober'], lo=lo, hi=max(26, max(v0['ober']) + 2), maxgap=mg0)}
        f['direktsprung'] = step_analysis(v0, vd, states[0], states[-1])
        f['direktsprung']['voicing_ziel'] = vd
        # zeitliche Verträglichkeit
        tot = sum(c.beats for c in states)
        f['dauer_takte'] = tot / 4
        if tot % 4:
            issue('FEHLER', 'Morphing', f['key'], f'Gesamtdauer {tot} Viertel nicht taktgleich')
        lo_b = min(min(c.beats for c in src['chords']), min(c.beats for c in dst['chords']))
        f['dauern_vereinbar'] = all(c.beats >= lo_b for c in states)
        if not f['dauern_vereinbar']:
            issue('HINWEIS', 'Morphing', f['key'], f'Zustandsdauer kürzer als kleinster harmonischer Rhythmus ({lo_b})')
        out.append(f)
    return out


def ladders(models):
    by = {m['key']: m for m in models}
    out = []
    for lid, name, anker, chain in data_morph.LEITERN:
        ids, ys, piv = [], [], []
        for k in chain:
            h = by[k]
            ids.append(h['id'])
            ys.append(h['y'])
            hit = [i + 1 for i, c in enumerate(h['chords']) if set(anker) <= set(c.pcs)]
            piv.append(hit)
            if not hit:
                issue('FEHLER', 'Leiter', lid, f'{h["id"]} enthält keinen Akkord mit dem Ankerkern {anker}')
        if ys != sorted(ys):
            issue('HINWEIS', 'Leiter', lid, 'Intensität nicht monoton steigend')
        out.append(dict(id=lid, name=name, ankerkern=anker, kette=ids, y=ys, ankerakkorde=piv))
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
