"""Unabhängige Prüfung des Exports ORCHESTRAL COLOURS P1.

Importiert KEINEN Generatorcode (kein bauen/material/satz). Eigener MIDI-Parser, eigene Tonauflösung,
eigene Rollenberechnung. Aufruf: python3 pruefe_export.py <paketordner> [<repository>]
Rückgabe: Exitcode 1 bei mindestens einem Befund. Ausgabe endet mit „Befunde: n“.
"""
import csv, glob, hashlib, json, os, struct, sys
from collections import Counter, defaultdict
from itertools import permutations, product

P = sys.argv[1] if len(sys.argv) > 1 else '.'
REPO = sys.argv[2] if len(sys.argv) > 2 else None
BEF, HIN = [], []
Q, BAR = 960, 3840
BLECH = ('HORNS', 'TRUMPETS', 'LOW BRASS')


def befund(bereich, text):
    BEF.append(f'[{bereich}] {text}')


def hinweis(bereich, text):
    HIN.append(f'[{bereich}] {text}')


def lade(n):
    return json.load(open(os.path.join(P, 'daten', n), encoding='utf-8'))


# ------------------------------------------------------------------ MIDI-Parser (eigen)
def lies_midi(pfad):
    d = open(pfad, 'rb').read()
    if d[:4] != b'MThd':
        raise ValueError('kein MThd')
    ln, fmt, ntr, div = struct.unpack('>IHHH', d[4:14])
    pos = 8 + ln
    noten, offen = [], {}
    bilanz = 0
    for _ in range(ntr):
        if d[pos:pos + 4] != b'MTrk':
            raise ValueError('kein MTrk')
        tl = struct.unpack('>I', d[pos + 4:pos + 8])[0]
        i, end, t, rs = pos + 8, pos + 8 + tl, 0, None
        while i < end:
            v = 0
            while True:
                b = d[i]; i += 1
                v = (v << 7) | (b & 0x7F)
                if not b & 0x80:
                    break
            t += v
            st = d[i]
            if st == 0xFF:
                ln2 = 0; i += 2
                while True:
                    b = d[i]; i += 1
                    ln2 = (ln2 << 7) | (b & 0x7F)
                    if not b & 0x80:
                        break
                i += ln2
                continue
            if st & 0x80:
                rs = st; i += 1
            typ, ch = rs & 0xF0, rs & 0x0F
            a, b2 = d[i], d[i + 1]; i += 2
            if typ == 0x90 and b2 > 0:
                bilanz += 1
                if (ch, a) in offen:
                    befund('MIDI', f'{os.path.basename(pfad)}: Überlappung gleicher Taste {a} auf Kanal {ch + 1} bei {t}')
                offen[(ch, a)] = (t, b2)
            elif typ in (0x80, 0x90):
                bilanz -= 1
                if (ch, a) not in offen:
                    befund('MIDI', f'{os.path.basename(pfad)}: Note-off ohne Note-on {a}')
                    continue
                s, vel = offen.pop((ch, a))
                noten.append((ch + 1, s, t - s, a, vel))
        pos = end
    if bilanz or offen:
        befund('MIDI', f'{os.path.basename(pfad)}: Notenbilanz {bilanz}, offen {len(offen)}')
    return div, noten


# ------------------------------------------------------------------ Harmonik (eigen)
def akkord_bei(ach, t):
    for a in ach:
        if a['start'] <= t < a['start'] + a['dauer']:
            return a
    return None


def toene(a):
    return set(a['tonklassen']) | {a['bass'] % 12}


def diat(p, n, tv):
    q = p
    for _ in range(abs(n)):
        q += 1 if n > 0 else -1
        while q % 12 not in tv:
            q += 1 if n > 0 else -1
    return q


def quinte(a):
    z = a['bass'] + 7
    if z % 12 in a['tonklassen']:
        return z
    return min((p for p in range(z - 12, z + 13) if p % 12 in a['tonklassen']), key=lambda p: (abs(p - z), p))


def loese(r, a, tv, komp):
    b = r['basis']
    if b == 'B':
        ps = [a['bass']]
    elif b == 'Q':
        ps = [quinte(a)]
    elif b == 'A*':
        ps = [a['ober'][-1]]
    elif b == 'V':
        ps = list(a['ober'])
    elif b == 'V-':
        ps = list(a['ober'][:-1])
    elif b[0] == 'A':
        ps = [a['ober'][int(b[1:]) - 1]]
    else:
        raise ValueError(b)
    ps = [p + 12 * r['oktave'] for p in ps]
    return [diat(p, r['diatonisch'], tv) if r['diatonisch'] else p for p in ps]


def rollen(a):
    r = a['grundton']
    iv = {(p - r) % 12 for p in a['tonklassen']}
    h3 = 3 in iv or 4 in iv
    out = {}
    for i in iv:
        pc = (r + i) % 12
        if i == 0: x = 'R'
        elif i == 4: x = 'T'
        elif i == 3: x = 'T' if 4 not in iv else 'X'
        elif i == 7: x = 'Q'
        elif i in (6, 8): x = 'Q' if 7 not in iv else 'X'
        elif i in (10, 11): x = 'S'
        elif i == 9: x = 'S' if {3, 6} <= iv else 'SX'
        elif i == 2: x = 'N' if h3 else 'SUS'
        elif i == 5: x = 'X' if h3 else 'SUS'
        elif i == 1: x = 'N'
        else: x = 'X'
        out.setdefault(x, []).append(pc)
    return out


def charakter(a):
    ro = rollen(a)
    s = set()
    for k in ('T', 'S', 'N', 'SUS', 'SX', 'X'):
        s |= set(ro.get(k, []))
    for pc in ro.get('Q', []):
        if (pc - a['grundton']) % 12 != 7:
            s.add(pc)
    return s


def plan_pcs(a, plan):
    ro = rollen(a)
    g, used = [None] * len(plan), set()
    for i, alt in enumerate(plan):
        for r in alt:
            k = [a['bass'] % 12] if r == 'B' else [x for x in ro.get(r, [])]
            k = [x for x in k if x not in used]
            if k:
                g[i] = k[0]; used.add(k[0]); break
    for i, alt in enumerate(plan):
        if g[i] is None:
            for r in alt + ['R', 'Q']:
                k = ro.get(r, [])
                if k:
                    g[i] = k[0]; break
    return Counter(g)


# ------------------------------------------------------------------ Laden
try:
    MOD = lade('piano_module.json')
    BS = lade('blechsaetze.json')
    STU = lade('studien.json')
    AUS = lade('quellen_auszug.json')
    STI = lade('stilregeln.json')
except Exception as e:
    befund('Struktur', f'Daten nicht lesbar: {e}')
    print('\n'.join(BEF)); print(f'Befunde: {len(BEF)}'); sys.exit(1)

ids = [m['id'] for m in MOD['module']] + [b['id'] for b in BS['saetze']] + [s['id'] for s in STU['studien']]
zids = [z['zelle'] for m in MOD['module'] for z in m['zellen']]
dup = [k for k, v in Counter(ids + zids).items() if v > 1 and k not in [m['id'] for m in MOD['module']]]
dup += [k for k, v in Counter(ids).items() if v > 1]
if dup:
    befund('Struktur', f'doppelte IDs {sorted(set(dup))} – Prüfung abgebrochen')
    print('\n'.join(BEF)); print(f'Befunde: {len(BEF)}'); sys.exit(1)

if STU['ppq'] != 960:
    befund('Struktur', 'PPQ ist nicht 960')

# ------------------------------------------------------------------ Ordner <-> JSON
gelistet = {s['datei'] for s in STU['studien']}
vorhanden = {os.path.relpath(f, P) for f in glob.glob(os.path.join(P, 'midi', '**', '*.mid'), recursive=True)}
for f in sorted(gelistet - vorhanden):
    befund('Struktur', f'gelistete MIDI fehlt: {f}')
for f in sorted(vorhanden - gelistet):
    befund('Struktur', f'MIDI nicht im Verzeichnis: {f}')

# ------------------------------------------------------------------ Quellen gegen Repository
if REPO and os.path.isdir(REPO):
    for k, v in AUS['dateien'].items():
        p = os.path.join(REPO, v['pfad'])
        if not os.path.exists(p):
            befund('Quelle', f'Datei fehlt im Repository: {v["pfad"]}')
        elif hashlib.sha256(open(p, 'rb').read()).hexdigest() != v['sha256']:
            befund('Quelle', f'SHA256 weicht ab: {v["pfad"]}')
    for rid, r in AUS['rhythmen'].items():
        st, num = rid.split('-')
        f = {'AM': 'docs/research/americana/canonical/daten/rhythmische_modelle.json',
             'XM': 'docs/research/xmas/canonical/daten/rhythmische_modelle.json',
             'HS': 'docs/research/howard-shore/canonical-phase2/daten/rhythmische_modelle.json'}[st]
        orig = next(m for m in json.load(open(os.path.join(REPO, f)))['modelle'] if m['id'] == num)
        if orig['spuren'] != r['spuren'] or orig['periode_schritte'] != r['periode_schritte']:
            befund('Quelle', f'Auszug {rid} weicht vom Repository ab')
    rt = {}
    for f in ('data/americana/vocabulary.json', 'data/xmas/vocabulary.json', 'data/shore/vocabulary.json', 'data/herrmann/vocabulary.json'):
        for x in json.load(open(os.path.join(REPO, f)))['figures']:
            rt[str(x['id'])] = x
    for fid, x in AUS['figuren'].items():
        o = rt.get(fid)
        if not o or [(e['at'], e['duration'], e['velocity']) for e in o['events']] != [(e['at'], e['dauer'], e['velocity']) for e in x['ereignisse']]:
            befund('Quelle', f'Laufzeitfigur {fid} weicht ab')
else:
    hinweis('Quelle', 'Repository nicht angegeben: Prüfsummen nur aus dem Auszug übernommen')

# ------------------------------------------------------------------ Quelltreue Piano
TF = {'B': ('B', 0), 'Q': ('Q', 0), 'B+12': ('B', 1), 'V': ('V', 0), 'V-': ('V-', 0), 'A*': ('A*', 0), 'A1': ('A1', 0), 'A2': ('A2', 0), 'A3': ('A3', 0)}
RTI = {0: 'A1', 1: 'A2', 2: 'A3', -1: 'A*'}
for m in MOD['module']:
    for z in m['zellen']:
        alle = [(h, i, e) for h in ('RH', 'LH') for i, e in enumerate(z['haende'].get(h, []))]
        for h in ('RH', 'LH'):
            if len(z['haende'].get(h, [])) > 64:
                befund('Umfang', f'{z["zelle"]} {h}: mehr als 64 Anschläge')
        if z['periode']:
            for h, i, e in alle:
                if not 0 <= e['at'] < z['periode']:
                    befund('Periode', f'{z["zelle"]} {h}#{i} außerhalb der Periode')
        q = z.get('quelle')
        if q and q in AUS['rhythmen']:
            r = AUS['rhythmen'][q]
            if r['periode_schritte'] * 240 != z['periode']:
                befund('Quelltreue', f'{z["zelle"]}: Periode {z["periode"]} ≠ Quelle {r["periode_schritte"] * 240}')
            benutzt = Counter()
            for h, i, e in alle:
                qq = e.get('quelle')
                if not qq or qq.get('id') != q:
                    continue
                src = r['spuren'][qq['spur']][qq['index']]
                benutzt[(qq['spur'], qq['index'])] += 1
                b, o = TF[src['tonfunktion']]
                if (e['at'], e['dauer'], e['vel']) != (src['einsatz'] * 240, src['dauer'] * 240, src['velocity']) or \
                        (e['ref']['basis'], e['ref']['oktave'], e['ref']['diatonisch']) != (b, o, 0) or e['absicht'] != 'A':
                    befund('Quelltreue', f'{z["zelle"]} {h}#{i} weicht von {q} {qq["spur"]}[{qq["index"]}] ab')
            for sp, evs in r['spuren'].items():
                if any(k[0] == sp for k in benutzt):
                    for i in range(len(evs)):
                        if benutzt[(sp, i)] != 1:
                            befund('Quelltreue', f'{z["zelle"]}: Quellereignis {q} {sp}[{i}] {benutzt[(sp, i)]}× übernommen (erwartet 1×)')
        # Laufzeitprojektionen
        for proj in z.get('laufzeit_projektion', []):
            fid = proj.split()[0]
            f = AUS['figuren'].get(fid)
            if not f:
                befund('Quelltreue', f'{z["zelle"]}: Laufzeitfigur {fid} fehlt im Auszug'); continue
            ev = sorted((e['at'], e['dauer'], e['velocity']) for e in f['ereignisse'])
            kand = {'RH': sorted((e['at'], e['dauer'], e['vel']) for e in z['haende'].get('RH', [])),
                    'LH': sorted((e['at'], e['dauer'], e['vel']) for e in z['haende'].get('LH', [])),
                    'beide': sorted((e['at'], e['dauer'], e['vel']) for h in ('RH', 'LH') for e in z['haende'].get(h, []))}
            if ev not in kand.values():
                befund('Quelltreue', f'{z["zelle"]}: Laufzeitfigur {fid} nicht exakt enthalten')
        tw = z.get('unruhe_zwilling')
        if tw:
            for i, proj in enumerate(tw['quelle']):
                fid = proj.split()[0]
                f = AUS['figuren'][fid]
                h = 'RH' if 'AR' in proj else 'LH'
                ev = [(e['at'], e['dauer'], e['velocity'], RTI.get(e['index']) if e['referenz'] == 'voicingTone' else ('B' if e['referenz'] == 'bass' else 'Q')) for e in f['ereignisse']]
                mine = [(e['at'], e['dauer'], e['vel'], e['ref']['basis']) for e in tw['haende'][h]]
                if ev != mine:
                    befund('Quelltreue', f'{z["zelle"]}: Zwilling {fid} weicht ab')
        # V-Absichten haben Ziel
        for h, i, e in alle:
            if e['absicht'] == 'V' and (e['ziel'] is None or e['ziel'] >= len(z['haende'][h])):
                befund('Tonabsicht', f'{z["zelle"]} {h}#{i}: V ohne gültiges Ziel')

# Quelltreue Blech-Angriffe
for b in BS['saetze']:
    for fn, fo in b['formen'].items():
        for sek in BLECH:
            s = fo.get(sek)
            if not s or 'angriffe' not in s:
                continue
            if len(s['angriffe']) > 64:
                befund('Umfang', f'{b["id"]} {sek}: mehr als 64 Anschläge')
            for ag in s['angriffe']:
                q = ag['quelle']
                if q['id'] in AUS['rhythmen']:
                    src = AUS['rhythmen'][q['id']]['spuren'][q['spur']][q['index']]
                    if ag['at'] != src['einsatz'] * 240 or ag['quell_dauer'] != src['dauer'] * 240:
                        befund('Quelltreue', f'{b["id"]} {sek}: Angriff weicht von {q["id"]} ab')
                elif q['id'] in AUS['forschungsraster']:
                    src = AUS['forschungsraster'][q['id']]['spuren'][q['spur']]['ereignisse'][q['index']]
                    if ag['at'] != src['einsatz'] * 240:
                        befund('Quelltreue', f'{b["id"]} {sek}: Angriff weicht von {q["id"]} ab')
                if sek == 'TRUMPETS' and ag['dauer'] > 480:
                    befund('Artikulation', f'{b["id"]}: Trompetenangriff länger als 480 Ticks (feste Short-Marcato-Artikulation)')
            if b['traeger'] == sek:
                q0 = s['angriffe'][0]['quelle']
                if q0['id'] in AUS['rhythmen']:
                    n = len(AUS['rhythmen'][q0['id']]['spuren'][q0['spur']])
                elif q0['id'] in AUS['forschungsraster']:
                    n = len(AUS['forschungsraster'][q0['id']]['spuren'][q0['spur']]['ereignisse'])
                else:
                    n = 0
                if len({a['quelle']['index'] for a in s['angriffe']}) != n:
                    befund('Fanfare', f'{b["id"]}: Trägersektion {sek} spielt den Quellrhythmus {q0["id"]} nicht vollständig')

# ------------------------------------------------------------------ Studien
rows = list(csv.DictReader(open(os.path.join(P, 'daten', 'studien_noten.csv'), encoding='utf-8'), delimiter=';'))
CSV = defaultdict(list)
for r in rows:
    CSV[r['studie']].append(r)
modzell = {z['zelle']: (m, z) for m in MOD['module'] for z in m['zellen']}
satz = {b['id']: b for b in BS['saetze']}
notensaetze = {}

for st in STU['studien']:
    sid = st['id']
    pf = os.path.join(P, st['datei'])
    if not os.path.exists(pf):
        continue
    try:
        div, mid = lies_midi(pf)
    except Exception as e:
        befund('MIDI', f'{sid}: nicht lesbar ({e})'); continue
    if div != 960:
        befund('MIDI', f'{sid}: Division {div}')
    cs = CSV[sid]
    a1 = Counter(mid)
    a2 = Counter((int(r['kanal']), int(r['start']), int(r['dauer']), int(r['pitch']), int(r['vel'])) for r in cs)
    if a1 != a2:
        befund('CSV', f'{sid}: MIDI ≠ CSV ({sum((a1 - a2).values())} nur MIDI, {sum((a2 - a1).values())} nur CSV)')
    if len(cs) != st['notenzahl']:
        befund('CSV', f'{sid}: Notenzahl JSON {st["notenzahl"]} ≠ CSV {len(cs)}')
    ach = st['harmonie_zeitachse']['akkorde']
    tv = set(st['harmonie_zeitachse']['tonvorrat'])
    komp = st['harmonie_zeitachse']['komponenten']
    ende = st['takte'] * BAR
    N = [dict(r, start=int(r['start']), dauer=int(r['dauer']), pitch=int(r['pitch']), vel=int(r['vel'])) for r in cs]
    notensaetze[sid] = N
    spuren = {n['spur'] for n in N}
    for n in N:
        if int(n['kanal']) != STU['kanaele'][n['spur']]:
            befund('Kanal', f'{sid}: {n["spur"]} auf Kanal {n["kanal"]} statt {STU["kanaele"][n["spur"]]}')
            break
    for r in st['ersetzt']:
        if r in spuren:
            befund('Übernahme', f'{sid}: ersetzte Rolle {r} klingt trotzdem')
    for k in st['kontext']:
        if k[0] not in spuren:
            befund('Übernahme', f'{sid}: unabhängige Kontextrolle {k[0]} fehlt')
    if bool(st['hm']) != ('HM' in spuren):
        befund('Variante', f'{sid}: HM-Angabe und MIDI stimmen nicht überein')
    if st['variante'] == 'minimal' and st['hm']:
        befund('Variante', f'{sid}: Minimalvariante enthält HM')
    for n in N:
        if n['start'] + n['dauer'] > ende:
            befund('Zeit', f'{sid}: Note über das Studienende')
            break
    # Tonabsichten und Harmoniegrenzen
    for n in N:
        if n['spur'] == 'HM':
            continue
        a = akkord_bei(ach, n['start'])
        if a is None:
            befund('Harmonik', f'{sid}: Note ohne Akkord bei {n["start"]}'); continue
        pc = n['pitch'] % 12
        ab = n['absicht']
        if n['komponente']:
            ok = pc in set(komp[n['komponente']]['tonklassen'])
            if n['komponente'] == 'unten' and pc == a['bass'] % 12:
                ok = True
            if not ok:
                befund('Harmonik', f'{sid}: {n["spur"]} {n["ton"]} nicht in Komponente {n["komponente"]}')
        elif ab == 'A':
            if pc not in toene(a):
                befund('Harmonik', f'{sid}: {n["spur"]} {n["ton"]}@{n["start"]} als A, aber nicht in {a["symbol"]}')
        elif ab == 'V':
            zt = n['ziel_ton']
            ziel = [m for m in N if m['spur'] == n['spur'] and n['start'] < m['start'] <= n['start'] + n['dauer'] + Q and zt and m['pitch'] == int(zt)]
            if not zt or not 1 <= abs(int(zt) - n['pitch']) <= 2 or not ziel or pc not in tv:
                befund('Tonabsicht', f'{sid}: V {n["ton"]}@{n["start"]} ohne gültige Auflösung')
            else:
                za = akkord_bei(ach, ziel[0]['start'])
                if int(zt) % 12 not in toene(za):
                    befund('Tonabsicht', f'{sid}: V-Ziel {zt} ist kein Akkordton')
        else:
            befund('Tonabsicht', f'{sid}: unbekannte Absicht {ab}')
        # Harmoniegrenze
        e = n['start'] + n['dauer']
        g = a['start'] + a['dauer']
        while g < e and not n['komponente']:
            b2 = akkord_bei(ach, g)
            if b2 is None:
                break
            if pc not in toene(b2):
                befund('Harmoniegrenze', f'{sid}: {n["spur"]} {n["ton"]}@{n["start"]} klingt in {b2["symbol"]} ohne Lizenz')
                break
            g = b2['start'] + b2['dauer']
    # gleiche Taste auf demselben Kanal
    byk = defaultdict(list)
    for n in N:
        byk[(n['kanal'], n['pitch'])].append(n)
    for k, ns in byk.items():
        ns.sort(key=lambda n: n['start'])
        for x, y in zip(ns, ns[1:]):
            if y['start'] < x['start'] + x['dauer']:
                befund('Taste', f'{sid}: Kanal {k[0]} Taste {k[1]} überlappt bei {y["start"]}')
    obj = st['objekt']
    # ---------------------------------------------- Piano-spezifisch
    if obj.startswith('OC-P'):
        m, z = modzell[st['zelle']]
        hs = z['unruhe_zwilling']['haende'] if st.get('zwilling') else z['haende']
        pn = [n for n in N if n['spur'] == 'PIANO']
        if not pn:
            befund('Piano', f'{sid}: kein Klavier')
        for n in pn:
            e = hs[n['quellhand'] or n['hand']][int(n['ereignis'])]
            if n['quellhand'] != n['hand'] and not n['umverteilt']:
                befund('Hände', f'{sid}: Handwechsel ohne Begründung bei {n["start"]}')
            if z['periode'] and (n['start'] - e['at']) % z['periode']:
                befund('Periode', f'{sid}: Einsatz {n["start"]} passt nicht zur Periode {z["periode"]} (Ereignis {n["hand"]}#{n["ereignis"]})')
            a = akkord_bei(ach, n['start'])
            r = dict(e['ref'])
            try:
                erw = loese(r, a, tv, komp)
            except Exception as ex:
                befund('Auflösung', f'{sid}: {ex}'); continue
            if n['pitch'] not in erw:
                befund('Auflösung', f'{sid}: {n["hand"]}#{n["ereignis"]} {n["ton"]} ≠ unabhängig aufgelöst {erw}')
        # Vollständigkeit zyklischer Zellen
        if z['zyklisch']:
            aktiv = {n['quellhand'] or n['hand'] for n in pn}
            erw_n = set()
            for h in aktiv:
                for e in hs[h]:
                    t = e['at']
                    while t < ende:
                        a = akkord_bei(ach, t)
                        erw_n |= {(t, p) for p in loese(e['ref'], a, tv, komp)}
                        t += z['periode']
            ist_n = {(n['start'], n['pitch']) for n in pn}
            if not st.get('morricone') and (erw_n != ist_n or len(ist_n) != len(pn)):
                befund('Vollständigkeit', f'{sid}: {len(ist_n)} Klavieranschläge statt {len(erw_n)}')
            if st.get('morricone') and not ist_n <= erw_n:
                befund('Vollständigkeit', f'{sid}: Anschläge außerhalb der Zelle')
        # Polyphonie und Spannweite
        zeiten = sorted({n['start'] for n in pn})
        for t in zeiten:
            kl = [n for n in pn if n['start'] <= t < n['start'] + n['dauer']]
            for h in ('RH', 'LH'):
                hh = [n['pitch'] for n in kl if n['hand'] == h]
                if len(hh) > 5:
                    befund('Polyphonie', f'{sid}: {h} {len(hh)} Töne bei {t}')
                if hh and max(hh) - min(hh) > 24:
                    befund('Spannweite', f'{sid}: {h} Spannweite {max(hh) - min(hh)} bei {t}')
                elif hh and max(hh) - min(hh) > 16:
                    hinweis('Griffweite', f'{sid}: {h} Spannweite {max(hh) - min(hh)} bei {t} (über einer Dezime)')
            if len(kl) > 10:
                befund('Polyphonie', f'{sid}: {len(kl)} Klaviertöne bei {t}')
        lh_bass = any(n['quellhand'] == 'LH' and n['ref'].startswith('B') for n in pn) and st['zelle'] in ('OC-P02a', 'OC-P02b', 'OC-P03', 'OC-P04')
        if lh_bass and ({'LB', 'KB'} & spuren):
            befund('Übernahme', f'{sid}: LH übernimmt Bass, aber LB/KB klingt zusätzlich')
        if st['objekt'] == 'OC-P06':
            hm = [n for n in N if n['spur'] == 'HM']
            for n in pn:
                for h in hm:
                    if n['start'] < h['start'] + h['dauer'] and h['start'] < n['start'] + n['dauer']:
                        befund('Antwort', f'{sid}: Antwort überlappt HM bei {n["start"]}')
            if not pn:
                befund('Antwort', f'{sid}: keine Antwort platziert')
        if st['objekt'] == 'OC-P05':
            takteins = [n['start'] for n in pn if n['start'] % BAR == 0]
            if any((t % 2400) not in {e['at'] for e in hs['RH']} for t in takteins):
                befund('Periode', f'{sid}: Phasenrücksetzung auf Takteins')
            if len({n['start'] % BAR for n in pn}) < 6:
                befund('Periode', f'{sid}: 5/8-Zyklus verschiebt sich nicht gegen den Takt')
    # ---------------------------------------------- Blech-spezifisch
    else:
        b = satz[obj]
        fo = b['formen'][st['form']]
        bn = [n for n in N if n['spur'] in BLECH]
        for sek in BLECH:
            s = fo.get(sek)
            sn = [n for n in bn if n['spur'] == sek]
            if not s and sn:
                befund('Satz', f'{sid}: {sek} klingt, obwohl die Form schweigt')
            if s and not sn:
                befund('Satz', f'{sid}: {sek} fehlt')
            if not s:
                continue
            # gleichzeitige Stimmen
            for t in sorted({n['start'] for n in sn}):
                kl = [n for n in sn if n['start'] <= t < n['start'] + n['dauer']]
                mx = s['stimmen'] + (1 if s.get('bass') and 'plan' in s else 0)
                if len(kl) > mx:
                    befund('Satz', f'{sid}: {sek} {len(kl)} Stimmen bei {t} (erlaubt {mx})')
            if sek == 'TRUMPETS' and any(n['dauer'] > 480 for n in sn):
                befund('Artikulation', f'{sid}: Trompetennote > 480 Ticks')
            # Funktionsplan unabhängig nachrechnen
            if 'plan' in s:
                byt = defaultdict(list)
                for n in sn:
                    if n['stimme'] and int(n['stimme']) >= 1 and n['rolle'] != 'Bass':
                        byt[(n['start'], n['angriff'])].append(n)
                for (t, ai), ns in byt.items():
                    if int(ai) >= len(s['angriffe']) or s['angriffe'][int(ai)]['at'] != t % b['periode']:
                        continue
                    a = akkord_bei(ach, t)
                    erw = plan_pcs(a, s['plan'])
                    ist = Counter(n['pitch'] % 12 for n in ns)
                    if len(ns) == len(s['plan']) and ist != erw:
                        befund('Funktionsplan', f'{sid}: {sek}@{t} Tonklassen {dict(ist)} ≠ Plan {dict(erw)}')
                    ps = [n['pitch'] for n in sorted(ns, key=lambda n: int(n['stimme']))]
                    if ps != sorted(ps) or len(set(ps)) != len(ps):
                        befund('Stimmkreuzung', f'{sid}: {sek}@{t} Stimmen nicht aufsteigend {ps}')
            # Atem: Haltekette je Stimme
            bys = defaultdict(list)
            for n in sn:
                bys[n['stimme']].append(n)
            for v, ns in bys.items():
                ns.sort(key=lambda n: n['start'])
                k0 = ns[0]['start']; e0 = ns[0]['start'] + ns[0]['dauer']
                for n in ns[1:]:
                    if n['start'] - e0 < 240:
                        e0 = max(e0, n['start'] + n['dauer'])
                    else:
                        k0, e0 = n['start'], n['start'] + n['dauer']
                    if e0 - k0 > 4 * BAR:
                        befund('Atem', f'{sid}: {sek} Stimme {v} ohne Atem länger als 4 Takte ab {k0}')
                        break
            lo, hi = BS['register_weich'][sek]
            ausser = [n for n in sn if not lo <= n['pitch'] <= hi]
            if ausser:
                hinweis('Register', f'{sid}: {sek} {len(ausser)} Töne außerhalb der weichen Arbeitslage {lo}–{hi} (z. B. {ausser[0]["ton"]})')
        # vollständige Akkordverdopplung und Farbtöne im Gesamtsatz
        traeger = [x for x in ('LF', 'KF', 'PIANO') + BLECH if x in spuren]
        grenzen = sorted({n['start'] for n in N} | {n['start'] + n['dauer'] for n in N} | {a['start'] for a in ach})
        for t in grenzen:
            if t >= ende:
                continue
            a = akkord_bei(ach, t)
            if komp:
                continue
            voll = set(a['tonklassen'])
            kl = [n for n in N if n['start'] <= t < n['start'] + n['dauer'] and n['spur'] != 'HM']
            volle = [x for x in traeger if voll <= {n['pitch'] % 12 for n in kl if n['spur'] == x}]
            if len(volle) > 1:
                befund('Verdopplung', f'{sid}: vollständiger Akkord {a["symbol"]} gleichzeitig in {volle} bei {t}')
        for a in ach:
            if komp:
                break
            kl = {n['pitch'] % 12 for n in N if n['spur'] != 'HM' and n['start'] < a['start'] + a['dauer'] and a['start'] < n['start'] + n['dauer']}
            fehlt = charakter(a) - kl
            if fehlt:
                befund('Farbtöne', f'{sid}: {a["symbol"]} ohne charakteristische Töne {sorted(fehlt)} im Gesamtsatz')
        if komp:
            for k, v in komp.items():
                kl = {n['pitch'] % 12 for n in bn if n['komponente'] == k}
                if not set(v['tonklassen']) <= kl:
                    befund('Polychord', f'{sid}: Komponente {k} unvollständig')
            unten = [n['start'] for n in bn if n['komponente'] == 'unten']
            for n in bn:
                if n['komponente'] == 'oben' and n['start'] in unten:
                    befund('Polychord', f'{sid}: obere Komponente setzt mit der unteren ein ({n["start"]})')
        if obj == 'OC-B02' and st['hm']:
            hm = [n for n in N if n['spur'] == 'HM']
            for n in bn:
                if any(n['start'] < h['start'] + h['dauer'] and h['start'] < n['start'] + n['dauer'] for h in hm):
                    befund('Ruf', f'{sid}: Hornruf überlappt HM bei {n["start"]}')

# ------------------------------------------------------------------ Transposition und A/B
byid = {s['id']: s for s in STU['studien']}
for st in STU['studien']:
    if st.get('transponiert_von'):
        o = notensaetze.get(st['transponiert_von'], [])
        t = notensaetze.get(st['id'], [])
        mods = ('PIANO',) + BLECH
        a = sorted((n['spur'], n['start'], n['dauer'], n['pitch'] + st['trans']) for n in o if n['spur'] in mods)
        b = sorted((n['spur'], n['start'], n['dauer'], n['pitch']) for n in t if n['spur'] in mods)
        if a != b:
            befund('Transposition', f'{st["id"]} ist keine exakte Transposition von {st["transponiert_von"]}')
paare = defaultdict(list)
for st in STU['studien']:
    if st.get('ab'):
        paare[st['ab']].append(st)
for k, (x, y) in paare.items():
    nx, ny = notensaetze[x['id']], notensaetze[y['id']]
    if {n['spur'] for n in nx} != {n['spur'] for n in ny}:
        befund('A/B', f'{k}: Rollen unterschiedlich')
    kx = sorted((n['spur'], n['start'], n['pitch']) for n in nx if n['spur'] != 'PIANO')
    ky = sorted((n['spur'], n['start'], n['pitch']) for n in ny if n['spur'] != 'PIANO')
    if kx != ky:
        befund('A/B', f'{k}: Kontext unterschiedlich')
    if sorted((n['start'], n['pitch']) for n in nx if n['spur'] == 'PIANO') == sorted((n['start'], n['pitch']) for n in ny if n['spur'] == 'PIANO'):
        befund('A/B', f'{k}: Zwilling identisch mit Original')

# ------------------------------------------------------------------ Stilregeln
pids = {p['id'] for p in STI['profile']}
if pids != {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11}:
    befund('Stile', f'Profil-IDs {sorted(pids)} ≠ 0–9, 11')
if STI['custom']['id'] != 10:
    befund('Stile', 'CUSTOM nicht als ID 10 ausgewiesen')
modids = {m['id'] for m in MOD['module']}
for p in STI['profile']:
    for e in p['piano']:
        if e['modul'] != '(keins)' and e['modul'] not in modids:
            befund('Stile', f'{p["name"]}: unbekanntes Modul {e["modul"]}')
    for e in p['blech']:
        if e['satz'] not in satz or e['form'] not in satz[e['satz']]['formen']:
            befund('Stile', f'{p["name"]}: unbekannter Satz {e["satz"]}/{e["form"]}')
sig = Counter(json.dumps([sorted((e['modul'], e['regel']) for e in p['piano']), sorted((e['satz'], e['regel']) for e in p['blech'])]) for p in STI['profile'])
if max(sig.values()) > 1:
    befund('Stile', 'mindestens zwei Profile mit identischen Regeln (Pauschalregel)')
KUERZEL = {1: ('JB-',), 2: ('HE-',), 3: ('JW-',), 4: ('EM-',), 6: ('JG-',), 8: ('HS-',), 9: ('XM-',), 11: ('AM-',)}
for p in STI['profile']:
    if p['vertiefung']:
        if not any(st['harmonie'].startswith(KUERZEL[p['id']]) for st in STU['studien']):
            befund('Stile', f'{p["name"]}: keine Studie im Profilkontext')

# ------------------------------------------------------------------ Textangaben im Bericht
bericht = os.path.join(P, '06_Konsistenzbericht.md')
if os.path.exists(bericht):
    txt = open(bericht, encoding='utf-8').read()
    for key, wert in (('Studien', len(STU['studien'])), ('Piano-Module', len(MOD['module'])), ('Blechsätze', len(BS['saetze'])), ('Noten', len(rows))):
        import re
        m = re.search(r'\| ' + key + r' \| (\d+) \|', txt)
        if m and int(m.group(1)) != wert:
            befund('Text', f'Bericht nennt {key} {m.group(1)}, Daten {wert}')

for h in HIN:
    print('HINWEIS', h)
for b in BEF:
    print('BEFUND', b)
print(f'Studien geprüft: {len(STU["studien"])}, Noten: {len(rows)}, Hinweise: {len(HIN)}')
print(f'Befunde: {len(BEF)}')
sys.exit(1 if BEF else 0)
