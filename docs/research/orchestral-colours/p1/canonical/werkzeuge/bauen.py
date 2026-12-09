"""Erzeugt STROMSCORE ORCHESTRAL COLOURS P1: Daten (JSON/CSV), Studien-MIDI (960 PPQ) und Quellenauszug.

Aufruf: python3 bauen.py <ausgabeordner>
"""
import csv, json, os, shutil, struct, sys
import quellen
from satz import Harmonie, aufloesen, ref_text, rollen, rollen_waehlen, stimmfuehrung, charakteristisch, Q, S16, BAR
import material

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/oc/out'
KANAL = {'LF': 1, 'KF': 2, 'LB': 3, 'KB': 4, 'AR': 5, 'TU': 6, 'ST': 7, 'GS': 8, 'HM': 9,
         'PIANO': 11, 'HORNS': 12, 'TRUMPETS': 13, 'LOW BRASS': 14}
SPURNAME = {'LF': 'Kontext Lange Fläche', 'KF': 'Kontext Kurze Fläche', 'LB': 'Kontext Langer Bass', 'KB': 'Kontext Kurzer Bass',
            'HM': 'Kontext Hauptmelodie', 'PIANO': 'PIANO', 'HORNS': 'HORNS', 'TRUMPETS': 'TRUMPETS', 'LOW BRASS': 'LOW BRASS'}

A = quellen.auszug()
R, H, F, M, FR = A['rhythmen'], A['harmonien'], A['figuren'], A['motive'], A['forschungsraster']
PIANO = material.piano_module(R, F, FR)
BLECH = material.blech_saetze(R, FR)
PI = {m['id']: m for m in PIANO}
BL = {b['id']: b for b in BLECH}


def zelle(mid, zid=None):
    m = PI[mid]
    return next(z for z in m['zellen'] if zid is None or z['zelle'] == zid)


def note(spur, start, dauer, pitch, vel, **kw):
    d = {'spur': spur, 'kanal': KANAL[spur], 'start': int(start), 'dauer': int(dauer), 'pitch': int(pitch), 'vel': int(vel)}
    d.update(kw)
    return d


def grenze(harm, t, ende, pitch):
    """Ende einer Note: Überschreitet sie eine Harmoniegrenze, bleibt sie nur, wenn ihr Ton in jedem Folgeakkord liegt."""
    a = harm.bei(t)
    g = a['start'] + a['dauer']
    while g < ende:
        if g >= harm.ende:
            return g
        b = harm.bei(g)
        if pitch % 12 not in Harmonie.akkordtoene(b):
            return g
        g = b['start'] + b['dauer']
    return ende


# ======================================================================= PIANO
def piano_realisieren(harm, cell, origin, ende, haende=('RH', 'LH'), ereignisse=None, oktave=0, morricone=False, info=None):
    out = []
    per = cell['periode']
    starts = [origin] if not cell['zyklisch'] else None
    k = 0
    while True:
        o = origin + k * per if cell['zyklisch'] else starts[0]
        if o >= ende:
            break
        hn = ereignisse or cell['haende']
        for hand in haende:
            evs = hn.get(hand, [])
            # V-Ziele innerhalb derselben Hand/desselben Umlaufs
            aufg = []
            for i, e in enumerate(evs):
                t = o + e['at']
                if t >= ende:
                    aufg.append(None)
                    continue
                a = harm.bei(t)
                r = dict(e['ref'])
                r['oktave'] = r.get('oktave', 0) + oktave
                aufg.append((t, a, aufloesen(r, a, harm, harm.nach(a))))
            for i, e in enumerate(evs):
                if aufg[i] is None:
                    continue
                t, a, ps = aufg[i]
                for p in ps:
                    end = min(grenze(harm, t, t + e['dauer'], p), ende)
                    zt = None
                    if e['absicht'] == 'V':
                        zt = aufg[e['ziel']][2][0]
                    out.append(note('PIANO', t, end - t, p, e['vel'], hand=hand, quellhand=hand, absicht=e['absicht'], ziel_ton=zt,
                                    ref=ref_text(e['ref']) + (f' (Lage {oktave:+d} Okt.)' if oktave else ''), akkord=a['symbol'],
                                    modul=info, ereignis=i, herkunft=e['herkunft'], quelle=e.get('quelle')))
        if not cell['zyklisch']:
            break
        k += 1
    if morricone:
        out = morricone_binden(harm, out)
    out = haende_verteilen(out)
    return tastenbesitz(out)


def haende_verteilen(ns):
    """RH-Griff über einer Dezime (16 Halbtöne): der tiefste RH-Ton wandert in die LH, wenn deren Griff damit ≤ 16 bleibt.
    Tonhöhen und Zeiten bleiben unverändert (gemeinsamer Kanal); nur die Handzuordnung ändert sich."""
    for t in sorted({n['start'] for n in ns}):
        rh = sorted([n for n in ns if n['hand'] == 'RH' and n['start'] <= t < n['start'] + n['dauer']], key=lambda n: n['pitch'])
        lh = [n for n in ns if n['hand'] == 'LH' and n['start'] <= t < n['start'] + n['dauer']]
        while len(rh) > 1 and rh[-1]['pitch'] - rh[0]['pitch'] > 16:
            k = rh[0]
            if k['start'] != t:
                break
            lp = [n['pitch'] for n in lh] + [k['pitch']]
            if max(lp) - min(lp) <= 16 and len(lp) <= 5:
                k['hand'] = 'LH'
                k['umverteilt'] = 'tiefster RH-Ton in die LH (Griffweite)'
                lh.append(k)
                rh = rh[1:]
            else:
                break
    return ns


def tastenbesitz(ns):
    """Gleiche Taste, gemeinsamer Kanal (ein Klavier):
    - gleicher Einsatz in beiden Händen: ein Anschlag (Unisono), die längere Dauer bleibt;
    - späterer Anschlag auf eine noch gehaltene Taste: Neuanschlag, die ältere Note endet am selben Tick und
      der neue Anschlag übernimmt die verbleibende Haltedauer (kein verlorener Basston)."""
    ns.sort(key=lambda n: (n['start'], n['pitch'], -n['dauer']))
    weg = set()
    for i, n in enumerate(ns):
        if id(n) in weg:
            continue
        for m in ns[i + 1:]:
            if m['start'] >= n['start'] + n['dauer']:
                break
            if id(m) in weg or m['pitch'] != n['pitch']:
                continue
            if m['start'] == n['start']:
                weg.add(id(m))
                n['tastenkonflikt'] = f'Unisono {n["hand"]}/{m["hand"]}: ein Anschlag'
                continue
            ende = max(n['start'] + n['dauer'], m['start'] + m['dauer'])
            n['dauer'] = m['start'] - n['start']
            m['dauer'] = ende - m['start']
            m['tastenkonflikt'] = f'Neuanschlag übernimmt gehaltene Taste ({n["hand"]}) bis {ende}'
            break
    return [n for n in ns if id(n) not in weg]


def morricone_binden(harm, ns):
    rh = sorted([n for n in ns if n['hand'] == 'RH'], key=lambda n: (n['start'], n['pitch']))
    weg = set()
    for a in harm.akkorde:
        if not a['gehalten_aus_vorgaenger'] or a['start'] == 0:
            continue
        for n in rh:
            if n['start'] == a['start'] and n['pitch'] in a['gehalten_aus_vorgaenger']:
                vor = [m for m in rh if m['pitch'] == n['pitch'] and m['start'] + m['dauer'] == a['start'] and id(m) not in weg]
                if vor:
                    vor[0]['dauer'] += n['dauer']
                    vor[0]['gebunden'] = 'Morricone-Bindung (gehalten aus Vorgänger)'
                    weg.add(id(n))
    return [n for n in ns if id(n) not in weg]


# ======================================================================= KONTEXT
def kontext_gehalten(harm, rolle, ende, vel=48):
    out = []
    offen = {}
    for a in harm.akkorde:
        if a['start'] >= ende:
            break
        ps = a['ober'] if rolle == 'LF' else [a['bass']]
        e = min(a['start'] + a['dauer'], ende)
        neu = {}
        for p in ps:
            if p in offen and offen[p]['start'] + offen[p]['dauer'] == a['start']:
                offen[p]['dauer'] = e - offen[p]['start']
                neu[p] = offen[p]
            else:
                n = note(rolle, a['start'], e - a['start'], p, vel, absicht='A', akkord=a['symbol'], modul='Kontext gehalten')
                out.append(n)
                neu[p] = n
        offen = neu
    return out


def kontext_rhythmus(harm, rid, spur, rolle, ende):
    r = R[rid]
    per = r['periode_schritte'] * S16
    out = []
    k = 0
    while k * per < ende:
        for i, e in enumerate(r['spuren'][spur]):
            t = k * per + e['einsatz'] * S16
            if t >= ende:
                continue
            a = harm.bei(t)
            f = harm.bei(t + e['dauer'] * S16) if t + e['dauer'] * S16 < harm.ende else None
            for p in aufloesen(material.ref_aus_quelle(e['tonfunktion']), a, harm, f if f is not a else harm.nach(a)):
                end = min(grenze(harm, t, t + e['dauer'] * S16, p), ende)
                ab = 'A' if p % 12 in Harmonie.akkordtoene(a) else 'V'
                out.append(note(rolle, t, end - t, p, e['velocity'], absicht=ab, akkord=a['symbol'], modul=f'Kontext {rid} {spur}',
                                ziel_ton=None))
        k += 1
    for n in out:
        if n['absicht'] == 'V':
            nach = [m for m in out if m['start'] >= n['start'] + n['dauer'] and m['spur'] == n['spur']]
            n['ziel_ton'] = min(nach, key=lambda m: m['start'])['pitch'] if nach else None
    return out


def hm_noten(mid, takte):
    mo = M[mid]
    out = []
    if 'offset' in mo['noten'][0]:
        mx = max(n['offset'] for n in mo['noten'])
        k = 0
        while 60 + mx + 12 * k < 72:
            k += 1
        lage = 60 + 12 * k
    for t0 in takte:
        for i, n in enumerate(mo['noten']):
            p = lage + n['offset'] if 'offset' in n else n['pitch']
            out.append(note('HM', t0 * BAR + n['at'], n['dauer'], p, n.get('velocity', 72), absicht='Kontext', modul=f'HM {mid}', ereignis=i))
    return out


# ======================================================================= BLECH
def atem(noten, origin, takte, laenge=240):
    for n in noten:
        g = n['start'] + n['dauer']
        rel = g - origin
        if rel > 0 and rel % (takte * BAR) == 0 and n['dauer'] > 2 * laenge:
            n['dauer'] -= laenge
            n['atem'] = f'Atem {laenge} Ticks vor Phrasengrenze'
    return noten


def sektion_plan(harm, sek, s, origin, ende, periode, info, atem_takte=None):
    out = []
    vor = None
    offen = {}
    k = 0
    while origin + k * periode < ende:
        for ai, ag in enumerate(s['angriffe']):
            t = origin + k * periode + ag['at']
            if t >= ende:
                continue
            a = harm.bei(t)
            gew = rollen_waehlen(a, s['plan'])
            pcs = [g[0] for g in gew]
            reg = s['register']
            if s.get('bass'):
                bp = a['bass']
                while bp > 48:
                    bp -= 12
                reg = (max(reg[0], bp + 3), reg[1])
            ps = stimmfuehrung(pcs, vor, reg, s['zentrum'])
            vor = ps
            frei = list(gew)
            ro_v = []
            for p in ps:
                j = next(i for i, g in enumerate(frei) if g[0] == p % 12)
                ro_v.append(frei.pop(j)[1])
            stimmen = list(enumerate(ps))
            if s.get('bass'):
                stimmen = [(-1, bp)] + stimmen
            for vi, p in stimmen:
                end = min(grenze(harm, t, t + ag['dauer'], p), ende)
                rolle = 'Bass' if vi < 0 else ro_v[vi]
                prev = offen.get(vi)
                phrase = atem_takte and (t - origin) % (atem_takte * BAR) == 0
                if s.get('gebunden') and prev and prev['pitch'] == p and prev['start'] + prev['dauer'] == t and not phrase:
                    prev['dauer'] = end - prev['start']
                    prev['gebunden'] = 'gemeinsamer Ton gehalten'
                    continue
                n = note(sek, t, end - t, p, ag['vel'], stimme=vi + 1, rolle=rolle, absicht='A', akkord=a['symbol'],
                         modul=info, angriff=ai, quelle=ag['quelle'], ziel_ton=None)
                out.append(n)
                offen[vi] = n
        k += 1
    if atem_takte:
        atem(out, origin, atem_takte)
    return out


def bass_linie(harm, sek, refs, angriffe, origin, ende, periode, info, stimme=1, atem_takte=None):
    out = []
    k = 0
    while origin + k * periode < ende:
        for ai, ag in enumerate(angriffe):
            t = origin + k * periode + ag['at']
            if t >= ende:
                continue
            a = harm.bei(t)
            nt = t + ag['dauer']
            folge = harm.bei(nt) if nt < harm.ende else None
            p = aufloesen(refs[ai], a, harm, folge)[0]
            ab = 'A' if p % 12 in Harmonie.akkordtoene(a) else 'V'
            end = min(grenze(harm, t, nt, p), ende)
            out.append(note(sek, t, end - t, p, ag['vel'], stimme=stimme, rolle='Bass' if refs[ai]['basis'] == 'B' else refs[ai]['basis'],
                            absicht=ab, akkord=a['symbol'], modul=info, angriff=ai, quelle=ag['quelle'], ziel_ton=None, ref=ref_text(refs[ai])))
        k += 1
    for i, n in enumerate(out):
        if n['absicht'] == 'V':
            n['ziel_ton'] = out[i + 1]['pitch'] if i + 1 < len(out) else None
    if atem_takte:
        atem(out, origin, atem_takte)
    return out


def blech_realisieren(harm, bid, form, origin, ende, info=None):
    b = BL[bid]
    f = b['formen'][form]
    per = b['periode']
    info = info or f'{bid}/{form}'
    out = []
    if bid == 'OC-B02':
        s = f['HORNS']
        k = 0
        for t0 in info_rufe(origin, ende):
            roh = []
            for ai, ag in enumerate(s['angriffe']):
                t = t0 + ag['at']
                a = harm.bei(t)
                roh.append((t, ag, a, aufloesen(s['linie'][ai], a, harm)[0]))
            lo, hi = s['register']
            for kk in (0, -1, 1, -2):
                if all(lo <= p + 12 * kk <= hi for _, _, _, p in roh):
                    break
            for ai, (t, ag, a, p) in enumerate(roh):
                p2 = p + 12 * kk
                end = min(grenze(harm, t, t + ag['dauer'], p2), ende)
                out.append(note('HORNS', t, end - t, p2, ag['vel'], stimme=1, rolle=ref_text(s['linie'][ai]) + f' (Ruf-Lage {kk:+d} Okt.)',
                                absicht='A', akkord=a['symbol'], modul=info, angriff=ai, quelle=ag['quelle'], ziel_ton=None))
        return out
    if bid == 'OC-B06':
        lb = f['LOW BRASS']
        a = harm.akkorde[0]
        tone = {'B': a['bass'], 'K-unten-1': harm.komponenten['unten']['toene'][0], 'K-unten-2': harm.komponenten['unten']['toene'][1],
                'K-unten-3': harm.komponenten['unten']['toene'][2]}
        for vi, (rk, brs) in enumerate(lb['halte_plan'].items()):
            grenzen = [0] + [x * BAR for x in brs if x * BAR < ende - origin] + [ende - origin]
            for gi in range(len(grenzen) - 1):
                s0, s1 = origin + grenzen[gi], origin + grenzen[gi + 1]
                d = s1 - s0 - (240 if s1 < ende else 0)
                out.append(note('LOW BRASS', s0, d, tone[rk], lb['velocity'], stimme=vi + 1, rolle=rk, absicht='A',
                                komponente='unten', akkord='Cm (untere Komponente)', modul=info, angriff=gi, quelle={'id': 'HE-H51', 'komponente': 'unten'},
                                atem='versetzter Atem' if s1 < ende else None, ziel_ton=None))
        tp = f['TRUMPETS']
        k = 0
        while origin + k * per < ende:
            for ai, ag in enumerate(tp['angriffe']):
                t = origin + k * per + ag['at']
                if t >= ende:
                    continue
                p = aufloesen(tp['linie'][ai], harm.bei(t), harm)[0]
                out.append(note('TRUMPETS', t, ag['dauer'], p, ag['vel'], stimme=1, rolle=tp['linie'][ai]['basis'], absicht='A',
                                komponente='oben', akkord='F♯m (obere Komponente)', modul=info, angriff=ai, quelle=ag['quelle'], ziel_ton=None))
            k += 1
        return out
    if bid == 'OC-B08':
        kette = {}
        for sek in ('LOW BRASS', 'HORNS'):
            s = f[sek]
            for vi, qs in enumerate(s['quellstimmen']):
                prev = None
                for a in harm.akkorde:
                    if a['start'] >= ende:
                        break
                    p = aufloesen(material.ref(qs), a, harm)[0]
                    if s.get('auswahl') == 'spitze+terz' and qs != 'A3':
                        terz = rollen(a).get('T', [None])[0]
                        if p % 12 != terz:
                            prev = None
                            continue
                    t = a['start'] + (s['staffel'][vi] if a['start'] == origin else 0)
                    end = min(a['start'] + a['dauer'], ende)
                    if prev and prev['pitch'] == p and prev['start'] + prev['dauer'] == a['start']:
                        prev['dauer'] = end - prev['start']
                        prev['gebunden'] = 'Periodenwechsel Dm→Dm physisch gehalten'
                        continue
                    prev = note(sek, t, end - t, p, 58, stimme=vi + 1, rolle=qs, absicht='A', akkord=a['symbol'], modul=info,
                                quelle={'id': 'JG-H-065', 'akkord': a['index'], 'stimme': qs}, ziel_ton=None,
                                staffel=s['staffel'][vi] if a['start'] == origin else 0)
                    out.append(prev)
        # gemeinsamer Atem vor Takt 3 und 5 jeder Periode
        for n in out:
            for w in range(0, ende, harm.periode):
                for g in (w + 2 * BAR, w + 4 * BAR):
                    if n['start'] < g - 240 < n['start'] + n['dauer'] <= g + 0 and n['start'] + n['dauer'] == g:
                        n['dauer'] -= 240
                        n['atem'] = 'gemeinsamer Atem'
                    elif n['start'] < g - 240 and n['start'] + n['dauer'] > g:
                        # gehaltene Note über die Atemgrenze: teilen
                        rest = n['start'] + n['dauer'] - g
                        n['dauer'] = g - 240 - n['start']
                        n['atem'] = 'gemeinsamer Atem'
                        m = dict(n)
                        m['start'] = g
                        m['dauer'] = rest
                        m['staffel'] = 0
                        m.pop('atem', None)
                        m['gebunden'] = None
                        out.append(m)
        return sorted(out, key=lambda n: (n['start'], n['spur'], n['pitch']))
    atem_t = {'OC-B01': 4, 'OC-B05': 2, 'OC-B07': 4}.get(bid)
    for sek in material.SEKTIONEN:
        s = f.get(sek)
        if not s:
            continue
        if sek == 'LOW BRASS' and 'bass_linie' in s:
            out += bass_linie(harm, sek, s['bass_linie'], s['angriffe'], origin, ende, per, info, atem_takte=atem_t)
            if 'posaune' in s:
                po = s['posaune']
                ps = dict(po, gebunden=False)
                out += [dict(n, stimme=2) for n in sektion_plan(harm, sek, ps, origin, ende, per, info, atem_takte=atem_t)]
            continue
        if s.get('bass') and 'plan' not in s:
            ns = []
            k = 0
            while origin + k * per < ende:
                for ai, ag in enumerate(s['angriffe']):
                    t = origin + k * per + ag['at']
                    if t >= ende:
                        continue
                    a = harm.bei(t)
                    p = a['bass']
                    end = min(grenze(harm, t, t + ag['dauer'], p), ende)
                    ns.append(note(sek, t, end - t, p, ag['vel'], stimme=1, rolle='Bass', absicht='A', akkord=a['symbol'], modul=info,
                                   angriff=ai, quelle=ag['quelle'], ziel_ton=None))
                k += 1
            out += ns
            continue
        out += sektion_plan(harm, sek, s, origin, ende, per, info, atem_takte=atem_t)
    return out


RUFE = {}


def info_rufe(origin, ende):
    return RUFE.get('aktuell', [origin])


# ======================================================================= STUDIEN
def S(**kw):
    kw.setdefault('trans', 0)
    kw.setdefault('kontext', [])
    kw.setdefault('hm', None)
    kw.setdefault('tempo', 72)
    return kw


STUDIEN = [
    # ---- Piano
    S(id='P01_AM-H03_minimal', objekt='OC-P01', zelle='OC-P01', variante='minimal', harmonie='AM-H03', takte=6, tempo=64,
      kontext=[('LF', 'gehalten')], ersetzt=['AR'], tragend=True),
    S(id='P01_AM-H03_koordiniert', objekt='OC-P01', zelle='OC-P01', variante='koordiniert', harmonie='AM-H03', takte=6, tempo=64,
      kontext=[('LF', 'gehalten')], hm=('AM-M01', [0, 4]), ersetzt=['AR']),
    S(id='P01_AM-H05_minimal', objekt='OC-P01', zelle='OC-P01', variante='kontext', harmonie='AM-H05', takte=8, tempo=64,
      kontext=[('LF', 'gehalten')], ersetzt=['AR']),
    S(id='P02a_AM-H19_minimal', objekt='OC-P02', zelle='OC-P02a', variante='minimal', harmonie='AM-H19', takte=8, tempo=70,
      kontext=[('LF', 'gehalten')], ersetzt=['AR', 'KB', 'LB'], tragend=True),
    S(id='P02a_AM-H19_koordiniert', objekt='OC-P02', zelle='OC-P02a', variante='koordiniert', harmonie='AM-H19', takte=8, tempo=70,
      kontext=[('LF', 'gehalten')], hm=('AM-M01', [0]), ersetzt=['AR', 'KB', 'LB']),
    S(id='P02a_AM-H19_AB_A_Original', objekt='OC-P02', zelle='OC-P02a', variante='ab_original', harmonie='AM-H19', takte=8, tempo=70,
      kontext=[('LF', 'gehalten')], ersetzt=['AR', 'KB', 'LB'], ab='P02a'),
    S(id='P02a_AM-H19_AB_B_Zwilling', objekt='OC-P02', zelle='OC-P02a', variante='ab_zwilling', harmonie='AM-H19', takte=8, tempo=70,
      kontext=[('LF', 'gehalten')], ersetzt=['AR', 'KB', 'LB'], ab='P02a', zwilling=True),
    S(id='P02a_AM-H19_transponiert_Es', objekt='OC-P02', zelle='OC-P02a', variante='transponiert', harmonie='AM-H19', takte=8, tempo=70, trans=3,
      kontext=[('LF', 'gehalten')], ersetzt=['AR', 'KB', 'LB'], transponiert_von='P02a_AM-H19_minimal'),
    S(id='P02a_AM-H24_minimal', objekt='OC-P02', zelle='OC-P02a', variante='kontext', harmonie='AM-H24', takte=8, tempo=70,
      kontext=[('LF', 'gehalten')], ersetzt=['AR', 'KB', 'LB']),
    S(id='P02b_XM-H14_minimal', objekt='OC-P02', zelle='OC-P02b', variante='minimal', harmonie='XM-H14', takte=8, tempo=66,
      kontext=[('LF', 'gehalten')], ersetzt=['AR', 'KB', 'LB'], tragend=True),
    S(id='P02b_XM-H14_koordiniert', objekt='OC-P02', zelle='OC-P02b', variante='koordiniert', harmonie='XM-H14', takte=8, tempo=66,
      kontext=[('LF', 'gehalten')], hm=('XM-M01', [0, 2, 4, 6]), ersetzt=['AR', 'KB', 'LB']),
    S(id='P02b_XM-H19_minimal', objekt='OC-P02', zelle='OC-P02b', variante='kontext', harmonie='XM-H19', takte=8, tempo=76,
      kontext=[('LF', 'gehalten')], ersetzt=['AR', 'KB', 'LB'], wiederholungen=2),
    S(id='P03_AM-H06_minimal', objekt='OC-P03', zelle='OC-P03', variante='minimal', harmonie='AM-H06', takte=8, tempo=62,
      kontext=[], ersetzt=['KF', 'LB', 'LF'], tragend=True),
    S(id='P03_AM-H06_koordiniert', objekt='OC-P03', zelle='OC-P03', variante='koordiniert', harmonie='AM-H06', takte=8, tempo=62,
      kontext=[], hm=('AM-M01', [0, 6]), ersetzt=['KF', 'LB', 'LF']),
    S(id='P03_EM-H051_Morricone_Bindung', objekt='OC-P03', zelle='OC-P03', variante='bindungsform', harmonie='EM-H051', takte=8, tempo=60,
      kontext=[], ersetzt=['KF', 'LB', 'LF'], morricone=True),
    S(id='P04_AM-H18_minimal_LH_Uebernahme', objekt='OC-P04', zelle='OC-P04', variante='minimal', harmonie='AM-H18', takte=8, tempo=72,
      kontext=[('LF', 'gehalten')], ersetzt=['AR', 'LB'], lh=True, tragend=True),
    S(id='P04_AM-H18_koordiniert', objekt='OC-P04', zelle='OC-P04', variante='koordiniert', harmonie='AM-H18', takte=8, tempo=72,
      kontext=[('LF', 'gehalten'), ('LB', 'gehalten')], hm=('AM-M09', [0, 4]), ersetzt=['AR'], lh=False),
    S(id='P04_AM-H18_AB_A_Original', objekt='OC-P04', zelle='OC-P04', variante='ab_original', harmonie='AM-H18', takte=8, tempo=72,
      kontext=[('LF', 'gehalten'), ('LB', 'gehalten')], ersetzt=['AR'], lh=False, ab='P04'),
    S(id='P04_AM-H18_AB_B_Zwilling', objekt='OC-P04', zelle='OC-P04', variante='ab_zwilling', harmonie='AM-H18', takte=8, tempo=72,
      kontext=[('LF', 'gehalten'), ('LB', 'gehalten')], ersetzt=['AR'], lh=False, ab='P04', zwilling=True),
    S(id='P05_AM-H13_minimal_10Takte', objekt='OC-P05', zelle='OC-P05', variante='minimal', harmonie='AM-H13', takte=10, tempo=72,
      kontext=[('LF', 'gehalten'), ('LB', 'gehalten')], ersetzt=['AR'], wiederholungen=2),
    S(id='P05_AM-H13_koordiniert_10Takte', objekt='OC-P05', zelle='OC-P05', variante='koordiniert', harmonie='AM-H13', takte=10, tempo=72,
      kontext=[('LF', 'gehalten'), ('LB', 'gehalten')], hm=('AM-M01', [0, 4, 8]), ersetzt=['AR'], wiederholungen=2),
    S(id='P06_AM-H15_minimal', objekt='OC-P06', zelle='OC-P06', variante='minimal', harmonie='AM-H15', takte=8, tempo=70,
      kontext=[('LF', 'gehalten'), ('LB', 'gehalten')], ersetzt=[], antwort='ohne_hm'),
    S(id='P06_AM-H15_koordiniert', objekt='OC-P06', zelle='OC-P06', variante='koordiniert', harmonie='AM-H15', takte=8, tempo=70,
      kontext=[('LF', 'gehalten'), ('LB', 'gehalten')], hm=('AM-M09', [0, 4]), ersetzt=[], antwort='mit_hm'),
    S(id='P07_JW-H61_minimal', objekt='OC-P07', zelle='OC-P07', variante='minimal', harmonie='JW-H61', takte=8, tempo=60,
      kontext=[('LF', 'gehalten')], ersetzt=['TU']),
    S(id='P07_JW-H61_koordiniert', objekt='OC-P07', zelle='OC-P07', variante='koordiniert', harmonie='JW-H61', takte=8, tempo=60,
      kontext=[('LF', 'gehalten')], hm=('JW-M36', [0, 4]), ersetzt=['TU']),
    S(id='P07_HE-H18_dissonant', objekt='OC-P07', zelle='OC-P07', variante='kontext', harmonie='HE-H18', takte=8, tempo=56,
      kontext=[('LF', 'gehalten')], ersetzt=['TU']),
    S(id='P08_AM-H53_minimal', objekt='OC-P08', zelle='OC-P08', variante='minimal', harmonie='AM-H53', takte=8, tempo=66,
      kontext=[('LF', 'gehalten'), ('LB', 'gehalten')], ersetzt=[], akzente=[0]),
    S(id='P08_AM-H53_koordiniert', objekt='OC-P08', zelle='OC-P08', variante='koordiniert', harmonie='AM-H53', takte=8, tempo=66,
      kontext=[('LF', 'gehalten'), ('LB', 'gehalten')], hm=('AM-M03', [0]), ersetzt=[], akzente=[0]),
    S(id='P08_JW-H56_minimal', objekt='OC-P08', zelle='OC-P08', variante='kontext', harmonie='JW-H56', takte=8, tempo=66,
      kontext=[('LF', 'gehalten'), ('LB', 'gehalten')], ersetzt=[], akzente=[0]),
    # ---- Blech
    S(id='B01_AM-H42_voll_minimal', objekt='OC-B01', form='voll', variante='minimal', harmonie='AM-H42', takte=8, tempo=66,
      kontext=[('LB', 'AM-R37', 'Langer Bass')], ersetzt=['LF']),
    S(id='B01_AM-H42_voll_koordiniert', objekt='OC-B01', form='voll', variante='koordiniert', harmonie='AM-H42', takte=8, tempo=66,
      kontext=[('LB', 'AM-R37', 'Langer Bass')], hm=('AM-M09', [0, 4]), ersetzt=['LF']),
    S(id='B01_HS-H41_ergaenzung_Shore', objekt='OC-B01', form='ergaenzung', variante='kontext', harmonie='HS-H41', takte=8, tempo=66,
      kontext=[('KF', 'HS-R11', 'Kurze Fläche'), ('LB', 'gehalten')], ersetzt=[]),
    S(id='B01_JB-H04_ergaenzung_Barry', objekt='OC-B01', form='ergaenzung', variante='kontext', harmonie='JB-H04', takte=8, tempo=60,
      kontext=[('LF', 'gehalten'), ('LB', 'gehalten')], ersetzt=[]),
    S(id='B02_AM-H60_minimal', objekt='OC-B02', form='voll', variante='minimal', harmonie='AM-H60', takte=8, tempo=88,
      kontext=[('KF', 'AM-R28', 'Kurze Fläche'), ('LB', 'AM-R28', 'Langer Bass')], ersetzt=[], rufe=[0, 4]),
    S(id='B02_AM-H60_koordiniert', objekt='OC-B02', form='voll', variante='koordiniert', harmonie='AM-H60', takte=8, tempo=88,
      kontext=[('KF', 'AM-R28', 'Kurze Fläche'), ('LB', 'AM-R28', 'Langer Bass')], hm=('AM-M09', [0, 4]), ersetzt=[], rufe=[2, 6]),
    S(id='B02_AM-H61_minimal', objekt='OC-B02', form='voll', variante='kontext', harmonie='AM-H61', takte=8, tempo=88,
      kontext=[('LF', 'gehalten'), ('LB', 'gehalten')], ersetzt=[], rufe=[0, 4]),
    S(id='B03_HS-H44_minimal', objekt='OC-B03', form='voll', variante='minimal', harmonie='HS-H44', takte=4, tempo=96,
      kontext=[('LB', 'gehalten')], ersetzt=['KF']),
    S(id='B03_HS-H44_koordiniert', objekt='OC-B03', form='voll', variante='koordiniert', harmonie='HS-H44', takte=4, tempo=96,
      kontext=[('LB', 'gehalten')], hm=('HS-M01', [0]), ersetzt=['KF']),
    S(id='B03_XM-H49_festlich', objekt='OC-B03', form='voll', variante='kontext', harmonie='XM-H49', takte=4, tempo=96,
      kontext=[('LB', 'gehalten')], ersetzt=['KF']),
    S(id='B04_AM-H58_minimal', objekt='OC-B04', form='voll', variante='minimal', harmonie='AM-H58', takte=8, tempo=116,
      kontext=[('KF', 'AM-R29', 'Kurze Fläche')], ersetzt=['KB']),
    S(id='B04_AM-H58_koordiniert', objekt='OC-B04', form='voll', variante='koordiniert', harmonie='AM-H58', takte=8, tempo=116,
      kontext=[('KF', 'AM-R29', 'Kurze Fläche')], hm=('AM-M04', [0]), ersetzt=['KB']),
    S(id='B05_JW-H56_minimal', objekt='OC-B05', form='voll', variante='minimal', harmonie='JW-H56', takte=8, tempo=66,
      kontext=[], ersetzt=['KF', 'LB']),
    S(id='B05_JW-H56_koordiniert', objekt='OC-B05', form='voll', variante='koordiniert', harmonie='JW-H56', takte=8, tempo=66,
      kontext=[], hm=('JW-M43', [3]), ersetzt=['KF', 'LB']),
    S(id='B05_HS-H06_archaisch', objekt='OC-B05', form='voll', variante='kontext', harmonie='HS-H06', takte=8, tempo=60,
      kontext=[], ersetzt=['KF', 'LB']),
    S(id='B06_HE-H51_minimal', objekt='OC-B06', form='voll', variante='minimal', harmonie='HE-H51', takte=8, tempo=60,
      kontext=[], ersetzt=['LF', 'LB', 'TU']),
    S(id='B06_HE-H51_koordiniert', objekt='OC-B06', form='voll', variante='koordiniert', harmonie='HE-H51', takte=8, tempo=60,
      kontext=[], hm=('HE-M13', [2, 6]), ersetzt=['LF', 'LB', 'TU']),
    S(id='B07_AM-H70_minimal', objekt='OC-B07', form='voll', variante='minimal', harmonie='AM-H70', takte=8, tempo=72,
      kontext=[], ersetzt=['KF', 'KB', 'LF']),
    S(id='B07_AM-H70_koordiniert', objekt='OC-B07', form='voll', variante='koordiniert', harmonie='AM-H70', takte=8, tempo=72,
      kontext=[], hm=('AM-M09', [0, 4]), ersetzt=['KF', 'KB', 'LF']),
    S(id='B07_AM-H70_transponiert_D', objekt='OC-B07', form='voll', variante='transponiert', harmonie='AM-H70', takte=8, tempo=72, trans=2,
      kontext=[], ersetzt=['KF', 'KB', 'LF'], transponiert_von='B07_AM-H70_minimal'),
    S(id='B07_XM-H49_carol', objekt='OC-B07', form='voll', variante='kontext', harmonie='XM-H49', takte=8, tempo=72,
      kontext=[], ersetzt=['KF', 'KB', 'LF'], wiederholungen=2),
    S(id='B08_JG-H-065_minimal_12Takte', objekt='OC-B08', form='voll', variante='minimal', harmonie='JG-H-065', takte=12, tempo=60,
      kontext=[], ersetzt=['LF', 'LB'], wiederholungen=2),
    S(id='B08_JG-H-065_koordiniert_ausgeduennt', objekt='OC-B08', form='ausgeduennt', variante='koordiniert', harmonie='JG-H-065', takte=6, tempo=60,
      kontext=[], hm=('JG-M-017', [0]), ersetzt=['LF', 'LB']),
]


def studie_bauen(st):
    harm = Harmonie(H[st['harmonie']], st['trans'], st.get('wiederholungen', 1))
    ende = st['takte'] * BAR
    if ende > harm.ende:
        raise SystemExit(f'{st["id"]}: Studie länger als Harmonie')
    noten = []
    obj = st['objekt']
    if obj.startswith('OC-P'):
        z = zelle(obj, st['zelle'])
        haende = ('RH', 'LH')
        if z.get('lh_nur_bei_uebernahme') and not st.get('lh'):
            haende = ('RH',)
        evs = z['unruhe_zwilling']['haende'] if st.get('zwilling') else None
        if obj == 'OC-P06':
            for t in antwort_starts(st, harm, ende):
                noten += piano_realisieren(harm, z, t, ende, haende, info=st['zelle'])
        elif obj == 'OC-P08':
            for tk in st['akzente']:
                noten += piano_realisieren(harm, z, tk * BAR, ende, haende, info=st['zelle'])
        else:
            noten += piano_realisieren(harm, z, 0, ende, haende, ereignisse=evs, morricone=st.get('morricone', False), info=st['zelle'])
    else:
        if obj == 'OC-B02':
            RUFE['aktuell'] = [x * BAR for x in st['rufe']]
        if st['trans']:
            h0 = Harmonie(H[st['harmonie']], 0, st.get('wiederholungen', 1))
            tr = st['trans'] if st['trans'] <= 6 else st['trans'] - 12
            for n in blech_realisieren(h0, obj, st['form'], 0, ende):
                n['pitch'] += tr
                if n.get('ziel_ton') is not None:
                    n['ziel_ton'] += tr
                n['akkord'] = harm.bei(n['start'])['symbol']
                n['transposition'] = f'Ganzsatz {tr:+d}'
                noten.append(n)
        else:
            noten += blech_realisieren(harm, obj, st['form'], 0, ende)
    for k in st['kontext']:
        if k[1] == 'gehalten':
            noten += kontext_gehalten(harm, k[0], ende)
        else:
            noten += kontext_rhythmus(harm, k[1], k[2], k[0], ende)
    if st['hm']:
        noten += [n for n in hm_noten(st['hm'][0], st['hm'][1]) if n['start'] < ende]
    noten.sort(key=lambda n: (n['start'], n['kanal'], n['pitch']))
    return harm, noten


HM_CACHE = {}


def antwort_starts(st, harm, ende):
    if st['antwort'] == 'ohne_hm':
        return [t for t in range(5760, ende, 4 * BAR) if t + 1920 <= ende]
    hm = sorted(hm_noten(st['hm'][0], st['hm'][1]), key=lambda n: n['start'])
    starts = []
    for i, n in enumerate(hm):
        e = n['start'] + n['dauer']
        nxt = hm[i + 1]['start'] if i + 1 < len(hm) else ende
        t = -(-(e + 480) // Q) * Q
        if t + 1920 <= nxt and t + 1920 <= ende and (not starts or t - starts[-1] >= 4 * BAR):
            a = harm.bei(t)
            if a['start'] + a['dauer'] >= t + 1920:
                starts.append(t)
    return starts


# ======================================================================= MIDI
def vlq(n):
    b = [n & 0x7F]
    n >>= 7
    while n:
        b.append((n & 0x7F) | 0x80)
        n >>= 7
    return bytes(reversed(b))


def schreibe_midi(pfad, noten, tempo, titel):
    spuren = []
    for sp in ['LF', 'KF', 'LB', 'KB', 'HM', 'PIANO', 'HORNS', 'TRUMPETS', 'LOW BRASS']:
        ns = [n for n in noten if n['spur'] == sp]
        if ns:
            spuren.append((sp, ns))
    def chunk(evs):
        data = b''
        last = 0
        for t, b in evs:
            data += vlq(t - last) + b
            last = t
        data += vlq(0) + b'\xff\x2f\x00'
        return b'MTrk' + struct.pack('>I', len(data)) + data
    t0 = [(0, b'\xff\x03' + vlq(len(titel.encode())) + titel.encode()),
          (0, b'\xff\x51\x03' + struct.pack('>I', int(60000000 / tempo))[1:]),
          (0, b'\xff\x58\x04\x04\x02\x18\x08')]
    chunks = [chunk(t0)]
    for sp, ns in spuren:
        ch = KANAL[sp] - 1
        nm = SPURNAME[sp].encode()
        evs = [(0, b'\xff\x03' + vlq(len(nm)) + nm)]
        roh = []
        for n in ns:
            roh.append((n['start'], 1, bytes([0x90 | ch, n['pitch'], n['vel']])))
            roh.append((n['start'] + n['dauer'], 0, bytes([0x80 | ch, n['pitch'], 0])))
        roh.sort(key=lambda x: (x[0], x[1], x[2][1]))
        evs += [(t, b) for t, _, b in roh]
        chunks.append(chunk(evs))
    with open(pfad, 'wb') as f:
        f.write(b'MThd' + struct.pack('>IHHH', 6, 1, len(chunks), 960) + b''.join(chunks))


# ======================================================================= EXPORT
def harm_export(harm, ende):
    return {'id': harm.id, 'transposition': harm.trans, 'tonvorrat': harm.tonvorrat, 'komponenten': harm.komponenten,
            'voicing_herkunft': harm.quelle['voicing_herkunft'],
            'akkorde': [{'start': a['start'], 'dauer': a['dauer'], 'symbol': a['symbol'], 'grundton': a['grundton'],
                         'tonklassen': a['tonklassen'], 'bass': a['bass'], 'ober': a['ober'],
                         'gehalten_aus_vorgaenger': a['gehalten_aus_vorgaenger'], 'quelle_index': a['index']}
                        for a in harm.akkorde if a['start'] < ende]}


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    for d in ('daten', 'midi/piano', 'midi/blech'):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    json.dump(A, open(f'{OUT}/daten/quellen_auszug.json', 'w'), ensure_ascii=False, indent=1)
    json.dump({'module': PIANO, 'uebergang_standard': material.UEBERGANG_STANDARD}, open(f'{OUT}/daten/piano_module.json', 'w'), ensure_ascii=False, indent=1)
    json.dump({'saetze': BLECH, 'artikulation_p1': material.ARTIKULATION_P1, 'register_weich': material.REG,
               'uebergang_standard': material.UEBERGANG_STANDARD}, open(f'{OUT}/daten/blechsaetze.json', 'w'), ensure_ascii=False, indent=1)
    import stile
    json.dump({'profile': stile.STILE, 'custom': stile.CUSTOM}, open(f'{OUT}/daten/stilregeln.json', 'w'), ensure_ascii=False, indent=1)
    # symbolische Ereignistabellen
    with open(f'{OUT}/daten/piano_ereignisse.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, delimiter=';')
        w.writerow(['modul', 'zelle', 'form', 'hand', 'nr', 'einsatz_ticks', 'dauer_ticks', 'velocity', 'basis', 'oktave', 'diatonisch',
                    'tonabsicht', 'ziel_ereignis', 'herkunft', 'quelle_id', 'quelle_index', 'quelle_bezeichnung', 'periode_ticks'])
        for m in PIANO:
            for z in m['zellen']:
                for form, hs in [('Grundform', z['haende'])] + ([('UNRUHE-Zwilling', z['unruhe_zwilling']['haende'])] if 'unruhe_zwilling' in z else []):
                    for hand in ('LH', 'RH'):
                        for i, e in enumerate(hs.get(hand, [])):
                            q = e.get('quelle') or {}
                            w.writerow([m['id'], z['zelle'], form, hand, i, e['at'], e['dauer'], e['vel'], e['ref']['basis'], e['ref']['oktave'],
                                        e['ref']['diatonisch'], e['absicht'], '' if e['ziel'] is None else e['ziel'], e['herkunft'],
                                        q.get('id', ''), q.get('index', ''), e.get('quelle_ref') or '', z['periode'] or ''])
    with open(f'{OUT}/daten/blech_angriffe.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, delimiter=';')
        w.writerow(['satz', 'form', 'sektion', 'nr', 'einsatz_ticks', 'dauer_ticks', 'quell_dauer_ticks', 'velocity', 'stimmen', 'funktionsplan',
                    'quelle_id', 'quelle_spur', 'quelle_index'])
        for b in BLECH:
            for fn, fo in b['formen'].items():
                for sek in material.SEKTIONEN:
                    s = fo.get(sek)
                    if not s or 'angriffe' not in s:
                        continue
                    plan = ' | '.join('/'.join(x) for x in s.get('plan', [])) or ' '.join(r['basis'] for r in s.get('linie', s.get('bass_linie', [])))
                    for i, ag in enumerate(s['angriffe']):
                        w.writerow([b['id'], fn, sek, i, ag['at'], ag['dauer'], ag['quell_dauer'] if 'quell_dauer' in ag else ag['dauer'], ag['vel'],
                                    s['stimmen'], plan, ag['quelle']['id'], ag['quelle'].get('spur', ''), ag['quelle'].get('index', '')])
    studien = []
    alle = []
    for st in STUDIEN:
        harm, noten = studie_bauen(st)
        ordner = 'piano' if st['objekt'].startswith('OC-P') else 'blech'
        datei = f'midi/{ordner}/{st["id"]}.mid'
        schreibe_midi(f'{OUT}/{datei}', noten, st['tempo'], f'STROMSCORE OC P1 {st["id"]}')
        eintrag = {k: v for k, v in st.items()}
        eintrag['hm'] = list(st['hm']) if st['hm'] else None
        eintrag['kontext'] = [list(k) for k in st['kontext']]
        eintrag['datei'] = datei
        eintrag['harmonie_zeitachse'] = harm_export(harm, st['takte'] * BAR)
        eintrag['spuren'] = sorted({n['spur'] for n in noten})
        eintrag['notenzahl'] = len(noten)
        studien.append(eintrag)
        for n in noten:
            alle.append(dict(n, studie=st['id']))
    json.dump({'ppq': 960, 'kanaele': KANAL, 'studien': studien}, open(f'{OUT}/daten/studien.json', 'w'), ensure_ascii=False, indent=1)
    felder = ['studie', 'spur', 'kanal', 'start', 'dauer', 'pitch', 'ton', 'vel', 'hand', 'stimme', 'rolle', 'komponente', 'ref', 'absicht', 'ziel_ton',
              'akkord', 'modul', 'ereignis', 'angriff', 'herkunft', 'gebunden', 'atem', 'staffel', 'umverteilt', 'tastenkonflikt', 'transposition', 'quellhand']
    with open(f'{OUT}/daten/studien_noten.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, delimiter=';')
        w.writerow(felder)
        for n in alle:
            n['ton'] = quellen.ton_name(n['pitch'], kreuz='♯' in (n.get('akkord') or ''))
            w.writerow(['' if n.get(k) is None else n.get(k) for k in felder])
    print('Studien:', len(studien), 'Noten:', len(alle))


if __name__ == '__main__':
    main()
