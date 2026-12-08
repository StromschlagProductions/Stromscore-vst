"""Unabhängige Prüfung der EXPORTIERTEN Dateien (daten/*.json, daten/*.csv).
Verwendet keine Module des Generators – nur die Dateien selbst (MIDI-Dateien werden mit einem eigenen Minimal-Parser gelesen). Aufruf: python3 pruefe_export.py [Paketordner]
Schreibt 11b_Exportpruefung.md in den Paketordner und endet mit Exitcode 1 bei Fehlern.
"""
import json, csv, sys, os, math, itertools, re
from collections import Counter

PKG = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', 'STROMSCORE_AMERICANA')
D = os.path.join(PKG, 'daten')
F = []          # Befunde
N = Counter()   # Anzahl Prüfungen je Bereich


def err(area, txt):
    F.append((area, txt))


def J(name):
    return json.load(open(os.path.join(D, name + '.json'), encoding='utf-8'))


def C(name):
    with open(os.path.join(D, name + '.csv'), encoding='utf-8-sig') as fh:
        return list(csv.DictReader(fh, delimiter=';'))


H, R, MO, MF, XY, U, T, SZ = (J('harmonische_modelle'), J('rhythmische_modelle'), J('motive'), J('morphing'), J('xy_feld_americana'),
                              J('unruhe'), J('texturprofile'), J('szenen'))
Q = {k: v['intervalle'] for k, v in H['konventionen']['qualitaeten'].items()}
SYM = {'aug', 'o7'}
models = {m['id']: m for m in H['modelle']}
rhy = {r['id']: r for r in R['modelle']}
mot = {m['id']: m for m in MO['motive']}

# ---------------------------------------------------------------- IDs
allids = [m['id'] for m in H['modelle']] + [r['id'] for r in R['modelle']] + [m['id'] for m in MO['motive']] + [f['id'] for f in MF['familien']] + [l['id'] for l in MF['intensitaetsleitern']] + \
         [r['id'] for r in MF['rhythmus_morphs']] + [u['id'] for u in U['operatoren']]
N['IDs'] += len(allids)
for k, v in Counter(allids).items():
    if v > 1:
        err('IDs', f'ID {k} mehrfach vergeben')
if F:   # bei doppelten IDs sind alle weiteren Zuordnungen mehrdeutig: hier abbrechen
    print(f'Befunde: {len(F)}')
    for a, b in F:
        print(a, '|', b)
    open(os.path.join(PKG, '11b_Exportpruefung.md'), 'w', encoding='utf-8').write(
        '# 11b · Unabhängige Exportprüfung\n\nAbbruch: doppelte IDs.\n\n' + '\n'.join(f'- {a}: {b}' for a, b in F) + '\n')
    sys.exit(1)

# ---------------------------------------------------------------- Harmonik
for m in H['modelle']:
    t = 0
    for c in m['akkorde']:
        N['Akkorde'] += 1
        q = c['qualitaet']
        if q == 'POLY':
            parts = [x.split(':') for x in c['code'][5:c['code'].index(']')].split('+')]
            exp = sorted({(int(r) + i) % 12 for r, qq in parts for i in Q[qq]})
            if exp != c['tonklassen']:
                err('Akkorde', f'{m["id"]}/{c["index"]}: Polyakkord-Tonklassen ≠ Bestandteile')
            q = None
        if q is None:
            pass
        elif q not in Q:
            err('Akkorde', f'{m["id"]}/{c["index"]}: undefinierte Qualität {q}')
            continue
        else:
            exp = sorted({(c['grundton'] + i) % 12 for i in Q[q]})
        if exp != c['tonklassen']:
            err('Akkorde', f'{m["id"]}/{c["index"]}: Tonklassen {c["tonklassen"]} ≠ Qualität {q} auf {c["grundton"]} ({exp})')
        if sorted({p % 12 for p in c['voicing_ober']}) != c['tonklassen']:
            err('Voicings', f'{m["id"]}/{c["index"]}: Voicing-Tonklassen ≠ Tonklassen')
        if c['voicing_ober'] != sorted(c['voicing_ober']):
            err('Voicings', f'{m["id"]}/{c["index"]}: Voicing nicht aufsteigend')
        if c['voicing_bass'] % 12 != c['bass_tonklasse']:
            err('Bass', f'{m["id"]}/{c["index"]}: Basston ≠ Bass-Tonklasse')
        if c['voicing_bass'] >= min(c['voicing_ober']):
            err('Bass', f'{m["id"]}/{c["index"]}: Bass nicht tiefste Stimme')
        if m['pedal_tonklassen'] and c['bass_tonklasse'] != m['pedal_tonklassen'][0]:
            err('Bass', f'{m["id"]}/{c["index"]}: Bass ≠ Pedal')
        if q in SYM and c['grundton'] != c['bass_tonklasse']:
            err('Akkorde', f'{m["id"]}/{c["index"]}: symmetrischer Akkord nicht kanonisch (Grundton ≠ Bass)')
        if c['start_viertel'] != t or c['dauer_viertel'] <= 0:
            err('Dauern', f'{m["id"]}/{c["index"]}: Start/Dauer lückenhaft')
        t += c['dauer_viertel']
    N['Dauern'] += 1
    if t != m['periode_takte'] * 4:
        err('Dauern', f'{m["id"]}: Summe {t} ≠ Periode {m["periode_takte"]} Takte')
    if not any(c['grundton'] == 0 or c['bass_tonklasse'] == 0 for c in m['akkorde']):
        err('Tonartanker', f'{m["id"]}: keine Tonika')
    # Stimmbewegungen neu berechnen
    A = m['akkorde']
    for i, mv in enumerate(m['stimmbewegung_je_wechsel']):
        a, b = A[i], A[(i + 1) % len(A)]
        N['Stimmbewegungen'] += 1
        if mv is None:
            continue
        if [y - x for x, y in zip(a['voicing_ober'], b['voicing_ober'])] != mv:
            err('Stimmbewegungen', f'{m["id"]}: Wechsel {i+1} – exportierte Bewegung stimmt nicht mit Voicings überein')
    for i, a in enumerate(A):
        b = A[(i + 1) % len(A)]
        if len(A) > 1 and a['tonklassen'] == b['tonklassen'] and a['bass_tonklasse'] == b['bass_tonklasse']:
            err('Akkorde', f'{m["id"]}: Wechsel {i+1} ohne Änderung von Tonmenge und Bass')
    for r in m['rhythmen']:
        N['Querverweise'] += 1
        if r not in rhy:
            err('Querverweise', f'{m["id"]}: Rhythmus {r} fehlt')
    if m['texturprofil'] not in T:
        err('Querverweise', f'{m["id"]}: Texturprofil fehlt')
    for n in m['morph_nachbarn']:
        N['Querverweise'] += 1
        if n['id'] not in models:
            err('Querverweise', f'{m["id"]}: Nachbar {n["id"]} fehlt')
    # Zwillinge
    if m['zwillinge']:
        for st, cs in m['zwillinge'].items():
            for i, (tc, bc) in enumerate(zip(cs, A)):
                N['Zwillinge'] += 1
                if sorted({p % 12 for p in tc['voicing_ober']}) != tc['tonklassen']:
                    err('Zwillinge', f'{m["id"]} {st}/{i+1}: Voicing ≠ Tonklassen')
                if tc['voicing_bass'] != bc['voicing_bass']:
                    err('Zwillinge', f'{m["id"]} {st}/{i+1}: Bass verändert')
                if tc['gemeinsame_tonklassen'] != sorted(set(tc['tonklassen']) & set(bc['tonklassen'])):
                    err('Zwillinge', f'{m["id"]} {st}/{i+1}: Gemeinsamtonangabe falsch')
                moved = sum(1 for x, y in zip(bc['voicing_ober'], tc['voicing_ober']) if x != y)
                if len(tc['voicing_ober']) != len(bc['voicing_ober']) or any(abs(y - x) > 1 for x, y in zip(bc['voicing_ober'], tc['voicing_ober'])):
                    err('Zwillinge', f'{m["id"]} {st}/{i+1}: Zwilling verändert mehr als Halbtonschritte')
                diff = set(bc['tonklassen']) ^ set(tc['tonklassen'])
                if len(diff) > 2 * len(tc['operationen']):
                    err('Zwillinge', f'{m["id"]} {st}/{i+1}: mehr veränderte Tonklassen als Operationen')

# ---------------------------------------------------------------- Rhythmik
for r in R['modelle']:
    bar = r['raster_pro_takt']
    zy = r['zeitart'].startswith('Zyklus')
    if not zy and r['periode_schritte'] % bar:
        err('Rhythmik', f'{r["id"]}: Periode nicht taktgleich')
    if zy and r['periode_schritte'] % bar == 0:
        err('Rhythmik', f'{r["id"]}: Zyklus taktgleich')
    exp_w = (r['periode_schritte'] * bar // math.gcd(r['periode_schritte'], bar)) // bar
    if r['wiederkehr_nach_takten'] != exp_w:
        err('Rhythmik', f'{r["id"]}: Wiederkehr {r["wiederkehr_nach_takten"]} ≠ {exp_w}')
    allev = []
    for role, evs in r['spuren'].items():
        per = r['spur_perioden'].get(role, r['periode_schritte'])
        end = -1
        for e in evs:
            N['Rhythmus-Ereignisse'] += 1
            allev.append(e)
            if not (0 <= e['einsatz'] < per) or e['einsatz'] + e['dauer'] > per or e['dauer'] <= 0:
                err('Rhythmik', f'{r["id"]} {role}: Ereignis {e} außerhalb der Periode')
            if not 1 <= e['velocity'] <= 127:
                err('Rhythmik', f'{r["id"]} {role}: Velocity')
            if role not in ('Lange Fläche', 'Kurze Fläche', 'Drums') and e['einsatz'] < end:
                err('Rhythmik', f'{r["id"]} {role}: Überlappung in einstimmiger Rolle')
            end = max(end, e['einsatz'] + e['dauer'])
            if (role == 'Drums') != e['tonfunktion'].startswith('DR:'):
                err('Rhythmik', f'{r["id"]} {role}: Funktion passt nicht zur Rolle')
            if e['tonfunktion'] not in R['konventionen']['tonfunktionen'] and not e['tonfunktion'].startswith('DR:') and \
                    e['tonfunktion'] not in ('B+12', 'B-12', 'B+24', 'B+1', 'B-1', 'A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'A*+1', 'A*-1'):
                err('Rhythmik', f'{r["id"]}: undefinierte Tonfunktion {e["tonfunktion"]}')
    vmax = max(e['velocity'] for e in allev)
    top = sorted({e['einsatz'] for e in allev if e['velocity'] == vmax})
    if top != r['hauptakzente']:
        err('Rhythmik', f'{r["id"]}: Hauptakzente stimmen nicht')
    if r['zeitart'] == '6/8-Gefühl' and (bar != 12 or any(t % 6 for t in top)):
        err('Rhythmik', f'{r["id"]}: 6/8-Gefühl nicht eingehalten')
    if r['zeitart'] == 'Triolen' and (bar not in (12, 24) or any(t % (bar // 4) for t in top)):
        err('Rhythmik', f'{r["id"]}: Triolen-Schwerpunkte nicht auf Vierteln')

# ---------------------------------------------------------------- Motive (zeitlicher Harmonieverlauf)
def chord_at_model(m, q):
    per = m['periode_takte'] * 4
    q %= per
    for c in m['akkorde']:
        if c['start_viertel'] <= q < c['start_viertel'] + c['dauer_viertel']:
            return c
    return m['akkorde'][-1]


def clash(pc, c, lang):
    P = set(c['tonklassen'])
    if pc in P:
        return False
    r = c['grundton']
    bad = set()
    if (r + 4) % 12 in P:
        bad.add((r + 3) % 12)
    if (r + 3) % 12 in P:
        bad.add((r + 4) % 12)
    if (r + 7) % 12 in P and lang:
        bad |= {(r + 6) % 12, (r + 8) % 12}
    return pc in bad


def strong(mo, st):
    if mo['walzer_zyklus']:
        return st % mo['walzer_zyklus'] == 0
    return st % (8 if mo['raster_pro_takt'] == 16 else 6) == 0


def sounding(noten, st):
    for n in noten:
        if n['einsatz'] <= st < n['einsatz'] + n['dauer']:
            return n['offset']
    return None


def compat(mo, m):
    qps = 4 / mo['raster_pro_takt']
    L = mo['laenge_schritte']
    per = m['periode_takte'] * 4
    changes = [c['start_viertel'] for c in m['akkorde']]
    good = []
    for bar in range(int(per // 4)):
        off = bar * 4
        pts = {st for st in range(L) if strong(mo, st)}
        for c in changes:
            for t in (c, c + per):
                x = (t - off) / qps
                if 0 <= x < L:
                    pts.add(int(round(x)))
        ok = True
        for st in sorted(pts):
            p = sounding(mo['noten'], st)
            if p is not None and p % 12 not in chord_at_model(m, off + st * qps)['tonklassen']:
                ok = False
                break
        if ok:
            for n in mo['noten']:
                for k in range(n['dauer']):
                    if clash(n['offset'] % 12, chord_at_model(m, off + (n['einsatz'] + k) * qps), n['dauer'] * qps >= 1):
                        ok = False
                        break
                if not ok:
                    break
        if ok:
            good.append(bar)
    return good


for mo in MO['motive']:
    N['Motive'] += 1
    sc = set(mo['skala_tonklassen'])
    end = 0
    for n in sorted(mo['noten'], key=lambda n: n['einsatz']):
        if n['einsatz'] < end:
            err('Motive', f'{mo["id"]}: Überlappung')
        end = n['einsatz'] + n['dauer']
        if end > mo['laenge_schritte']:
            err('Motive', f'{mo["id"]}: Note über Länge hinaus')
        if n['offset'] % 12 not in sc:
            err('Motive', f'{mo["id"]}: Ton außerhalb der Skala')
        st = next((s for s in mo['stuetzakkorde'] if s['einsatz'] <= n['einsatz'] < s['einsatz'] + s['dauer']), None)
        if st is None:
            err('Motive', f'{mo["id"]}: keine Stütze bei {n["einsatz"]}')
        elif strong(mo, n['einsatz']) and n['offset'] % 12 not in st['tonklassen']:
            err('Motive', f'{mo["id"]}: Schwerpunkt {n["einsatz"]} kein Stützakkordton')
    exported = {x['modell']: x['takt_offsets'] for x in mo['zeitlich_kompatible_modelle']}
    recomputed = {}
    for m in H['modelle']:
        g = compat(mo, m)
        if g:
            recomputed[m['id']] = g
    N['Motiv-Modell-Paare'] += len(H['modelle'])
    if exported != recomputed:
        err('Motivverträglichkeit', f'{mo["id"]}: exportierte Verträglichkeit weicht von Neuberechnung ab')
    if mo['partner'] and mo['partner'] not in mot:
        err('Querverweise', f'{mo["id"]}: Partner fehlt')

# ---------------------------------------------------------------- Morphing (aus exportierten Voicings neu berechnet)
def match(a, b):
    if len(a) == len(b):
        return list(zip(a, b))
    small, large, flip = (a, b, False) if len(a) < len(b) else (b, a, True)
    best, bc = None, 1e9
    for idx in itertools.combinations(range(len(large)), len(small)):
        c = sum(abs(small[i] - large[j]) for i, j in enumerate(idx))
        if c < bc:
            best, bc = idx, c
    pairs = [((large[j], small[i]) if flip else (small[i], large[j])) for i, j in enumerate(best)]
    pairs += [((large[j], None) if flip else (None, large[j])) for j in range(len(large)) if j not in best]
    return pairs


for f in MF['familien']:
    N['Morphing'] += 1
    for k in ('von', 'nach'):
        if f[k] not in models:
            err('Querverweise', f'{f["id"]}: Modell {f[k]} fehlt')
    src, dst = models[f['von']], models[f['nach']]
    z = f['zustaende']
    sa = src['akkorde'][f['start_akkord'] - 1]
    if sa['tonklassen'] != z[0]['tonklassen'] or sa['bass_tonklasse'] != z[0]['bass'] % 12 or sa['voicing_ober'] != z[0]['ober']:
        err('Morphing', f'{f["id"]}: Start stimmt nicht mit Quellmodell überein')
    da = dst['akkorde'][f['ziel_akkord'] - 1]
    if da['tonklassen'] != z[-1]['tonklassen'] or da['bass_tonklasse'] != z[-1]['bass'] % 12:
        err('Morphing', f'{f["id"]}: Ziel stimmt nicht mit Zielmodell überein')
    for zz in z:
        if sorted({p % 12 for p in zz['ober']}) != zz['tonklassen']:
            err('Morphing', f'{f["id"]}: Zustand {zz["code"]} Voicing ≠ Tonklassen')
    for i, s in enumerate(f['schritte']):
        a, b = z[i], z[i + 1]
        pr = match(a['ober'], b['ober'])
        held = [x for x, y in pr if x is not None and y is not None and x == y]
        moved = [[x, y, y - x] for x, y in pr if x is not None and y is not None and x != y]
        if held != s['gehaltene_toene'] or moved != [list(t) for t in s['bewegte_stimmen']]:
            err('Morphing', f'{f["id"]} Schritt {i+1}: gehaltene/bewegte Töne stimmen nicht mit Voicings überein')
        if s['gemeinsame_tonklassen'] != sorted(set(a['tonklassen']) & set(b['tonklassen'])):
            err('Morphing', f'{f["id"]} Schritt {i+1}: Gemeinsamtonmenge falsch')
    if sum(zz['dauer_viertel'] for zz in z) % 4:
        err('Morphing', f'{f["id"]}: Dauer nicht taktgleich')
    dj = f['direktsprung']
    pr = match(z[0]['ober'], dj['voicing_ziel']['ober'])
    if [x for x, y in pr if x is not None and y is not None and x == y] != dj['gehaltene_toene']:
        err('Morphing', f'{f["id"]}: Direktsprung-Gemeinsamtöne stimmen nicht')
for l in MF['intensitaetsleitern']:
    for i in l['kette']:
        if i not in models:
            err('Querverweise', f'{l["id"]}: {i} fehlt')
    for i, piv in zip(l['kette'], l['ankerakkorde']):
        for p in piv:
            if not set(l['ankerkern']) <= set(models[i]['akkorde'][p - 1]['tonklassen']):
                err('Morphing', f'{l["id"]}: Anker nicht in {i}/{p}')
for rm in MF['rhythmus_morphs']:
    for i in rm['kette']:
        if i not in rhy:
            err('Querverweise', f'{rm["id"]}: {i} fehlt')

# ---------------------------------------------------------------- XY
regs = XY['regionen']
for m in H['modelle']:
    N['XY'] += 1
    if not (0 <= m['x'] <= 1 and 0 <= m['y'] <= 1):
        err('XY', f'{m["id"]}: Koordinate außerhalb')
    near = sorted(regs, key=lambda k: math.hypot(m['x'] - regs[k]['x'], m['y'] - regs[k]['y']))[:2]
    if m['region'] not in near:
        err('XY', f'{m["id"]}: Region passt nicht zur Koordinate')
cells = Counter((min(int(m['x'] * 5), 4), min(int(m['y'] * 5), 4)) for m in H['modelle'])
empty = [(x, y) for x in range(5) for y in range(5) if not cells[(x, y)]]
if empty:
    err('XY', f'leere Rasterzellen {empty}')
low = sum(1 for m in H['modelle'] if m['y'] < 0.2)

# ---------------------------------------------------------------- MIDI (eigener Parser, unabhängig von mido)
def vlq(b, i):
    v = 0
    while True:
        x = b[i]; i += 1
        v = (v << 7) | (x & 0x7F)
        if x < 0x80:
            return v, i


def read_midi(path):
    """Gibt (Noten, Überlappungen) zurück. Note = (Kanal, Tonhöhe, Start, Ende)."""
    b = open(path, 'rb').read()
    assert b[:4] == b'MThd'
    ntr = int.from_bytes(b[10:12], 'big')
    i = 14
    notes, overl = [], []
    for _ in range(ntr):
        assert b[i:i + 4] == b'MTrk'
        ln = int.from_bytes(b[i + 4:i + 8], 'big')
        j, end, t, run = i + 8, i + 8 + ln, 0, None
        active = {}
        while j < end:
            d, j = vlq(b, j)
            t += d
            st = b[j]
            if st == 0xFF:
                ln2, j2 = vlq(b, j + 2)
                j = j2 + ln2
                continue
            if st in (0xF0, 0xF7):
                ln2, j2 = vlq(b, j + 1)
                j = j2 + ln2
                continue
            if st & 0x80:
                run = st
                j += 1
            kind, ch = run & 0xF0, run & 0x0F
            if kind in (0x80, 0x90):
                p, v = b[j], b[j + 1]
                j += 2
                key = (ch, p)
                if kind == 0x90 and v > 0:
                    if key in active:
                        overl.append((ch, p, t))
                    active[key] = t
                else:
                    if key in active:
                        notes.append((ch, p, active.pop(key), t))
            elif kind in (0xC0, 0xD0):
                j += 1
            else:
                j += 2
        i = end
    return notes, overl


MIDS = []
for root, _, files in os.walk(os.path.join(PKG, 'midi')):
    for fn in files:
        if fn.endswith('.mid'):
            MIDS.append(os.path.join(root, fn))
for path in MIDS:
    N['MIDI-Dateien'] += 1
    ns, ov = read_midi(path)
    if ov:
        err('MIDI', f'{os.path.relpath(path, PKG)}: {len(ov)} überlappende Anschläge derselben Note auf demselben Kanal')
    if not ns:
        err('MIDI', f'{os.path.relpath(path, PKG)}: keine Noten')

# Morphing: gemeinsame Töne müssen im Hörbeispiel tatsächlich weiterklingen
REF = 48
for f in MF['familien']:
    path = os.path.join(PKG, 'midi', 'morphing', f['midi']['datei'])
    if not os.path.exists(path):
        err('MIDI', f'{f["id"]}: Morph-Datei fehlt')
        continue
    ns, _ = read_midi(path)
    ch_o, ch_b = f['midi']['kanal_zustaende'] - 1, f['midi']['kanal_bass'] - 1
    t = 0
    for i, s in enumerate(f['schritte']):
        t += f['zustaende'][i]['dauer_viertel'] * 480
        for p in s['gehaltene_toene']:
            N['Morph-Haltetöne (MIDI)'] += 1
            if not any(c == ch_o and q == REF + p and a < t < e for c, q, a, e in ns):
                err('MIDI', f'{f["id"]} Schritt {i+1}: gemeinsamer Ton {p} wird im Hörbeispiel neu angeschlagen statt gehalten')
        if s['bass_gehalten']:
            N['Morph-Haltetöne (MIDI)'] += 1
            if not any(c == ch_b and q == REF + s['bass_von'] and a < t < e for c, q, a, e in ns):
                err('MIDI', f'{f["id"]} Schritt {i+1}: gehaltener Bass wird neu angeschlagen')

# ---------------------------------------------------------------- Szenen und A/B-Paare
def rhythm_profile(path):
    ns, _ = read_midi(path)
    prof = {}
    for c, p, a, e in ns:
        prof.setdefault(c, []).append((a, e))
    return {c: sorted(v) for c, v in prof.items()}, ns


for s in SZ['szenen']:
    if s['modell'] not in models or s['motiv'] not in mot or any(r not in rhy for r in s['rhythmen']):
        err('Querverweise', f'Szene {s["datei_a"]}: Verweis fehlt')
    elif s['motiv_offset_takt'] not in {x['modell']: x['takt_offsets'] for x in mot[s['motiv']]['zeitlich_kompatible_modelle']}.get(s['modell'], []):
        err('Motivverträglichkeit', f'Szene {s["datei_a"]}: Motiv nicht an dieser Stelle verträglich')
    pa = os.path.join(PKG, 'midi', 'szenen', s['datei_a'])
    if not os.path.exists(pa):
        err('MIDI', f'Szene {s["datei_a"]} fehlt')
        continue
    if s['datei_b']:
        N['A/B-Vergleiche'] += 1
        pb = os.path.join(PKG, 'midi', 'szenen', s['datei_b'])
        ra, na = rhythm_profile(pa)
        rb, nb = rhythm_profile(pb)
        if ra != rb:
            err('A/B', f'Szene {s["datei_a"]}: A und B unterscheiden sich in Rollen, Einsätzen oder Dauern')
        if sorted(na) == sorted(nb):
            err('A/B', f'Szene {s["datei_a"]}: B ist mit A identisch (Zwilling ohne Wirkung)')
for ab in SZ['unruhe_ab']:
    N['A/B-Vergleiche'] += 1
    paths = [os.path.join(PKG, 'midi', 'unruhe_ab', d) for d in ab['dateien']]
    if not all(os.path.exists(x) for x in paths):
        err('MIDI', f'A/B {ab["modell"]}: Datei fehlt')
        continue
    profs = [rhythm_profile(x)[0] for x in paths]
    if not (profs[0] == profs[1] == profs[2]):
        err('A/B', f'A/B {ab["modell"]}: Varianten unterscheiden sich in Rollen, Einsätzen oder Dauern')
    if ab['modell'] not in models or not models[ab['modell']]['zwillinge']:
        err('Querverweise', f'A/B {ab["modell"]}: Modell ohne Zwilling')

# ---------------------------------------------------------------- Motivische Operatoren (Stichproben neu berechnet)
SC = {'pentatonik-dur': [0, 2, 4, 7, 9], 'mixolydisch': [0, 2, 4, 5, 7, 9, 10], 'chromatisch': list(range(12))}
for d in MO['operator_beispiele']:
    N['Operator-Beispiele'] += 1
    mo = mot[d['motiv']]
    base = sorted(mo['noten'], key=lambda n: n['einsatz'])
    res = d['noten']
    sc = SC.get(d['ziel_skala'], mo['skala_tonklassen'])
    if d['alle_toene_in_skala'] != all(n['offset'] % 12 in sc for n in res):
        err('Operatoren', f'{d["operator"]}/{d["motiv"]}: Skalenangabe falsch')
    if d['operator'] == 'O06' and res != [dict(offset=n['offset'], einsatz=2 * n['einsatz'], dauer=2 * n['dauer']) for n in base]:
        err('Operatoren', f'O06/{d["motiv"]}: Augmentation falsch')
    if d['operator'] == 'O01' and res != base[:3]:
        err('Operatoren', f'O01/{d["motiv"]}: Fragment falsch')
    if d['operator'] == 'O15':
        t = 0
        for n in res:
            if n['einsatz'] != t or n['dauer'] % 4:
                err('Operatoren', f'O15/{d["motiv"]}: Hymnisierung nicht in ganzen Vierteln')
                break
            t += n['dauer']

# ---------------------------------------------------------------- CSV ↔ JSON
ca = C('harmonische_akkorde')
N['CSV'] += len(ca)
if len(ca) != sum(len(m['akkorde']) for m in H['modelle']):
    err('CSV', 'harmonische_akkorde.csv: Zeilenzahl ≠ JSON')
for row in ca:
    c = models[row['modell']]['akkorde'][int(row['index']) - 1]
    exp = dict(start_viertel=str(c['start_viertel']), dauer_viertel=str(c['dauer_viertel']), code=c['code'], symbol_c=c['symbol_c'], grundton=str(c['grundton']),
               qualitaet=c['qualitaet'], tonklassen=','.join(map(str, c['tonklassen'])), bass_tonklasse=str(c['bass_tonklasse']),
               voicing_bass=str(c['voicing_bass']), voicing_ober=','.join(map(str, c['voicing_ober'])))
    if any(row.get(k) != v for k, v in exp.items()):
        err('CSV', f'harmonische_akkorde.csv: Abweichung bei {row["modell"]}/{row["index"]}')
re_ = C('rhythmus_ereignisse')
N['CSV'] += len(re_)
if sorted((x['rhythmus'], x['spur'], int(x['einsatz']), int(x['dauer']), int(x['velocity']), x['tonfunktion']) for x in re_) != \
        sorted((r['id'], role, e['einsatz'], e['dauer'], e['velocity'], e['tonfunktion']) for r in R['modelle'] for role, ev in r['spuren'].items() for e in ev):
    err('CSV', 'rhythmus_ereignisse.csv: Inhalt ≠ JSON')
mn = [r for r in C('motiv_noten') if r['fassung'] == 'Grundform']
N['CSV'] += len(mn)
if len(mn) != sum(len(m['noten']) for m in MO['motive']):
    err('CSV', 'motiv_noten.csv: Zeilenzahl ≠ JSON')
ms = C('morphing_schritte')
N['CSV'] += len(ms)
if len(ms) != sum(len(f['schritte']) for f in MF['familien']):
    err('CSV', 'morphing_schritte.csv: Zeilenzahl ≠ JSON')
hm = C('harmonische_modelle')
if [r['id'] for r in hm] != [m['id'] for m in H['modelle']]:
    err('CSV', 'harmonische_modelle.csv: IDs ≠ JSON')
zw = C('zwillinge')
N['CSV'] += len(zw)
if len(zw) != sum(2 * len(m['akkorde']) for m in H['modelle'] if m['zwillinge']):
    err('CSV', 'zwillinge.csv: Zeilenzahl ≠ JSON')

# ---------------------------------------------------------------- Vollständigkeit: MIDI-Ordner ↔ Verzeichnisse
def listdir(sub):
    p = os.path.join(PKG, 'midi', sub)
    return sorted(f for f in os.listdir(p) if f.endswith('.mid')) if os.path.isdir(p) else []


def by_prefix(sub, ids):
    files = listdir(sub)
    for i in ids:
        hits = [f for f in files if f.startswith(i + '_')]
        if len(hits) != 1:
            err('Verzeichnis', f'midi/{sub}: {len(hits)} Dateien für {i} (erwartet 1)')
    extra = [f for f in files if not any(f.startswith(i + '_') for i in ids)]
    for f in extra:
        err('Verzeichnis', f'midi/{sub}/{f}: keinem Eintrag zugeordnet')
    N['Verzeichnis↔Dateien'] += len(files)


by_prefix('harmonik', list(models))
for i, m in models.items():
    zf = [f for f in listdir('zwillinge') if f.startswith(i + '_')]
    if m['zwillinge'] and len(zf) != 2 or not m['zwillinge'] and zf:
        err('Verzeichnis', f'midi/zwillinge: {len(zf)} Dateien für {i}')
for f in listdir('zwillinge'):
    if not any(f.startswith(i + '_') for i in models):
        err('Verzeichnis', f'midi/zwillinge/{f}: keinem Modell zugeordnet')
N['Verzeichnis↔Dateien'] += len(listdir('zwillinge'))
by_prefix('rhythmen', list(rhy))
by_prefix('motive', list(mot))
exp_morph = {f['midi']['datei'] for f in MF['familien']}
if set(listdir('morphing')) != exp_morph:
    err('Verzeichnis', f'midi/morphing ≠ morphing.json (fehlend {sorted(exp_morph - set(listdir("morphing")))}, zusätzlich {sorted(set(listdir("morphing")) - exp_morph)})')
exp_sz = {s['datei_a'] for s in SZ['szenen']} | {s['datei_b'] for s in SZ['szenen'] if s['datei_b']}
if set(listdir('szenen')) != exp_sz:
    err('Verzeichnis', f'midi/szenen ≠ szenen.json (fehlend {sorted(exp_sz - set(listdir("szenen")))}, zusätzlich {sorted(set(listdir("szenen")) - exp_sz)})')
exp_ab = {d for a in SZ['unruhe_ab'] for d in a['dateien']}
if set(listdir('unruhe_ab')) != exp_ab:
    err('Verzeichnis', 'midi/unruhe_ab ≠ szenen.json (unruhe_ab)')
exp_bv = {b['datei_a'] for b in U['bedrohte_varianten']} | {b['datei_b'] for b in U['bedrohte_varianten']}
if set(listdir('bedrohte_varianten')) != exp_bv:
    err('Verzeichnis', 'midi/bedrohte_varianten ≠ unruhe.json (bedrohte_varianten)')
N['Verzeichnis↔Dateien'] += len(exp_morph) + len(exp_sz) + len(exp_ab) + len(exp_bv)

# ---------------------------------------------------------------- Bedrohte Varianten und rhythmische Zwillinge
for tw in U['rhythmische_zwillinge']:
    N['Rhythmische Zwillinge'] += 1
    r = rhy.get(tw['rhythmus'])
    if not r:
        err('Querverweise', f'rhythmischer Zwilling: {tw["rhythmus"]} fehlt')
        continue
    if set(tw['spuren']) != set(r['spuren']):
        err('Rhythmische Zwillinge', f'{tw["rhythmus"]}/{tw["stufe"]}: andere Rollen als das Original')
    for role, evs in tw['spuren'].items():
        orig = r['spuren'][role]
        per = r['spur_perioden'].get(role, r['periode_schritte'])
        if len(evs) != len(orig):
            err('Rhythmische Zwillinge', f'{tw["rhythmus"]}/{role}: Ereigniszahl verändert')
            continue
        last = -1
        if sorted(e['velocity'] for e in evs) != sorted(e['velocity'] for e in orig):
            err('Rhythmische Zwillinge', f'{tw["rhythmus"]}/{role}: Velocity-Vorrat verändert (nur Akzentverschiebung erlaubt)')
        for a, b in zip(orig, evs):
            if b['einsatz'] - a['einsatz'] not in (0, 1) or b['tonfunktion'] != a['tonfunktion']:
                err('Rhythmische Zwillinge', f'{tw["rhythmus"]}/{role}: Ereignis weicht mehr als einen Rasterschritt ab')
            if b['einsatz'] + b['dauer'] > per:
                err('Rhythmische Zwillinge', f'{tw["rhythmus"]}/{role}: Ereignis ragt über die Periode')
            if role not in ('Drums', 'Lange Fläche', 'Kurze Fläche') and b['einsatz'] < last:
                err('Rhythmische Zwillinge', f'{tw["rhythmus"]}/{role}: Überlappung')
            last = b['einsatz'] + b['dauer']
    if all(a == b for role in tw['spuren'] for a, b in zip(r['spuren'][role], tw['spuren'][role])):
        err('Rhythmische Zwillinge', f'{tw["rhythmus"]}/{tw["stufe"]}: identisch mit dem Original')
twk = {(t['rhythmus'], t['stufe']) for t in U['rhythmische_zwillinge']}
for b in U['bedrohte_varianten']:
    N['Bedrohte Varianten'] += 1
    m = models.get(b['modell'])
    if not m or not m['zwillinge'] or b['harmonischer_zwilling'] not in m['zwillinge']:
        err('Querverweise', f'{b["id"]}: Modell oder harmonischer Zwilling fehlt')
        continue
    if b['rhythmen'] != m['rhythmen']:
        err('Querverweise', f'{b["id"]}: Rhythmen ≠ Modell')
    for rid in b['rhythmen']:
        if (rid, b['rhythmischer_zwilling']) not in twk:
            err('Querverweise', f'{b["id"]}: rhythmischer Zwilling {rid}/{b["rhythmischer_zwilling"]} fehlt')
    ops = {o['id'] for o in U['operatoren']}
    if not set(b['unruhe_operatoren']) <= ops:
        err('Querverweise', f'{b["id"]}: unbekannter UNRUHE-Operator')
    pa = os.path.join(PKG, 'midi', 'bedrohte_varianten', b['datei_a'])
    pb = os.path.join(PKG, 'midi', 'bedrohte_varianten', b['datei_b'])
    if os.path.exists(pa) and os.path.exists(pb):
        ra, rb = rhythm_profile(pa)[0], rhythm_profile(pb)[0]
        if set(ra) != set(rb) or any(len(ra[c]) != len(rb[c]) for c in ra):
            err('A/B', f'{b["id"]}: Rollenbesetzung oder Anschlagzahl von A und B verschieden')

# ---------------------------------------------------------------- Tempoangaben (nur Empfehlung)
for r in R['modelle']:
    N['Tempoempfehlungen'] += 1
    if not re.match(r'^\d+–\d+', r.get('tempo_empfehlung_bpm', '')):
        err('Rhythmik', f'{r["id"]}: Tempoempfehlung fehlt oder ist unlesbar')

# ---------------------------------------------------------------- Textbehauptungen über Töne (Begründungen, Morph-Kommentare)
NAME = r'[A-G][♭♯]?(?![\w♭♯-])'
PCN = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def pc_of(n):
    return (PCN[n[0]] + (1 if '♯' in n else -1 if '♭' in n else 0)) % 12


MOVE = re.compile(rf'(?<![\w♭♯])({NAME})\s*(?:→|steigt nach|sinkt nach|gleitet nach|fällt nach|löst sich nach|rückt nach|weiter nach)\s*({NAME})')
HOLD = re.compile(rf'(?<![\w♭♯])((?:{NAME}(?:,\s*|\s+und\s+))*{NAME})\s+(?:bleibt|bleiben|klingt|klingen)')


def check_text(where, text, pairs, holds):
    for a, b in MOVE.findall(text):
        N['Textbehauptungen'] += 1
        if (pc_of(a), pc_of(b)) not in pairs:
            err('Textbehauptung', f'{where}: „{a} → {b}“ kommt in keinem Wechsel vor')
    for grp in HOLD.findall(text):
        for n in re.findall(NAME, grp):
            N['Textbehauptungen'] += 1
            if pc_of(n) not in holds:
                err('Textbehauptung', f'{where}: „{n} bleibt“ ist weder gemeinsamer Ton noch Pedal')


def pcs_tok(code):
    if code.startswith('POLY'):
        parts = [x.split(':') for x in code[5:code.index(']')].split('+')]
        return {(int(r) + i) % 12 for r, q in parts for i in Q[q]}
    head = code.split('/')[0]
    r, q = head.split(':')
    return {(int(r) + i) % 12 for i in Q[q]} | ({int(code.split('/')[1]) % 12} if '/' in code.split(']')[-1] else set())


for f in MF['familien']:
    pairs, holds = set(), set(f['pedal'] or [])
    seq = [z['code'] for z in f['zustaende']]
    for i, st in enumerate(f['schritte'] + [f['direktsprung']]):
        A, B = pcs_tok(st['von']), pcs_tok(st['nach'])
        pairs |= {(x, y) for x in A for y in B}
        holds |= {p % 12 for p in st['gehaltene_toene']}
        if st['bass_gehalten']:
            holds.add(st['bass_von'] % 12)
    check_text(f['id'], f['kommentar'], pairs, holds)
for m in H['modelle']:
    ak = m['akkorde']
    pairs, holds = set(), set(m['pedal_tonklassen'])
    for i in range(len(ak)):
        A = set(ak[i]['tonklassen']) | {ak[i]['bass_tonklasse']}
        B = set(ak[(i + 1) % len(ak)]['tonklassen']) | {ak[(i + 1) % len(ak)]['bass_tonklasse']}
        pairs |= {(x, y) for x in A for y in B}
        holds |= A & B
    check_text(m['id'], m['begruendung'], pairs, holds)

# ---------------------------------------------------------------- Bericht
L = ['# 11b · Unabhängige Exportprüfung', '',
     'Erzeugt von `werkzeuge/pruefe_export.py`. Das Skript liest ausschließlich die exportierten Dateien in `daten/` (JSON und CSV) '
     'sowie alle MIDI-Dateien (eigener Parser) und berechnet Tonmengen, Stimmbewegungen, Gemeinsamtöne, Dauern, Motivverträglichkeit, Querverweise, '
     'Verzeichnisabgleich, gehaltene Töne in Morph-Beispielen, A/B-Bedingungen, rhythmische Zwillinge und Textbehauptungen über Töne **neu** – ohne die Erzeugungsmodule zu verwenden.', '',
     f'**Ergebnis: {len(F)} Befunde.**', '',
     '| Bereich | Anzahl geprüfter Elemente |', '|---|---|'] + [f'| {k} | {v} |' for k, v in sorted(N.items())] + ['']
L += ['## Kennzahlen aus den Exportdateien', '',
      f'- Harmoniemodelle: {len(models)} · Rhythmusmodelle: {len(rhy)} · Motive: {len(mot)} · Morphing-Familien: {len(MF["familien"])}',
      f'- Modelle mit Y < 0,20: {low} · leere 5×5-Rasterzellen: {len(empty)}',
      f'- Zwillinge (bedrohte Varianten): {sum(1 for m in H["modelle"] if m["zwillinge"])} Modelle', '']
if F:
    L += ['## Befunde', '', '| Bereich | Befund |', '|---|---|'] + [f'| {a} | {b} |' for a, b in F]
else:
    L += ['Keine Befunde: Alle exportierten Daten sind in sich konsistent und stimmen mit der Neuberechnung überein.']
open(os.path.join(PKG, '11b_Exportpruefung.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print(f'Befunde: {len(F)}')
for a, b in F[:40]:
    print(a, '|', b)
sys.exit(1 if F else 0)
