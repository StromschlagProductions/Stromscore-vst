"""CINEMATIC AMERICANA – Erzeugung des Datenpakets: Prüfung, JSON/CSV-Export, MIDI-Hörproben (inkl. realisierter Szenen und A/B-Paare), Abbildung.
Aufruf: python3 build.py   (danach python3 pruefe_export.py und python3 gen_docs.py)
"""
import os as _os
BASE = _os.path.dirname(_os.path.abspath(__file__))
import json, csv, math, re, pickle
from collections import Counter
import mido
import harm, proc, data_harm, data_tex, data_morph, data_rhythm
from theory import parse, Chord, pname, gen_upper, QUAL_DE, QUAL, SCALES

OUT = _os.path.join(BASE, 'out', 'STROMSCORE_AMERICANA')
D, MID, ABB = OUT + '/daten', OUT + '/midi', OUT + '/abbildungen'
for d in (D, MID + '/harmonik', MID + '/zwillinge', MID + '/motive', MID + '/rhythmen', MID + '/morphing', MID + '/szenen', MID + '/unruhe_ab', MID + '/bedrohte_varianten', ABB):
    _os.makedirs(d, exist_ok=True)
REF = 48

# ------------------------------------------------------------------ Aufbau und Prüfung
models, hkey = harm.build_models()
for m in models:
    harm.validate_model(m)
    harm.anker_checks(m)
    harm.build_twins(m)
sims = harm.distinctness(models)
harm.region_check(models, data_harm.REGIONS)
harm.neighbours(models)
rhythms, rkey = proc.build_rhythms()
rmorphs = proc.rhythm_morphs(rhythms)
motifs, mkey = proc.build_motifs(models)
mfs = proc.build_morphs(models, hkey)
ladders = proc.ladders(models)
regular = proc.regular_changes(models)
xy = proc.xy_stats(models)
byid = {m['id']: m for m in models}
bykey = {m['key']: m for m in models}
rby = {r['key']: r for r in rhythms}
rbyid = {r['id']: r for r in rhythms}
moby = {m['key']: m for m in motifs}

for m in models:
    for rk in m['rhythmen']:
        if rk not in rkey:
            harm.issue('FEHLER', 'Verweise', m['id'], f'Rhythmus {rk} unbekannt')
    if m['textur'] not in data_tex.PROFILE:
        harm.issue('FEHLER', 'Verweise', m['id'], f'Texturprofil {m["textur"]} unbekannt')


def resolve(txt):
    def rep(mm):
        w = mm.group(0)
        if w in rkey:
            return f'{rkey[w]} {rby[w]["name"]}'
        if w in mkey:
            return f'{mkey[w]} {moby[w]["name"]}'
        if '_' in w:
            harm.issue('FEHLER', 'Verweise', '—', f'Verweis „{w}“ unbekannt')
        return w
    return re.sub(r'[a-z][a-z_0-9]*', rep, txt)


for f in mfs:
    f['rhythmus'] = resolve(f['rhythmus'])
    f['motivik'] = resolve(f['motivik'])

# Einflussradien und Feldabdeckung
pts = [(m['x'], m['y']) for m in models]
for m in models:
    ds = sorted(math.hypot(m['x'] - x, m['y'] - y) for (x, y) in pts if (x, y) != (m['x'], m['y']))
    m['sigma'] = round(min(0.16, max(0.06, 0.75 * ds[2])), 3)
cover = []
for gy in range(21):
    for gx in range(21):
        X, Y = gx / 20, gy / 20
        w = max(math.exp(-((m['x'] - X) ** 2 + (m['y'] - Y) ** 2) / (2 * m['sigma'] ** 2)) for m in models)
        cover.append((X, Y, w))
xy['abdeckung_ge_03'] = round(sum(1 for c in cover if c[2] >= 0.3) / len(cover), 3)
xy['abdeckung_ge_05'] = round(sum(1 for c in cover if c[2] >= 0.5) / len(cover), 3)
xy['schwach'] = [(c[0], c[1], round(c[2], 2)) for c in cover if c[2] < 0.3]
low = [m for m in models if m['y'] < 0.2]
xy['nn_abstand_y_unter_020'] = round(sum(min(math.hypot(a['x'] - b['x'], a['y'] - b['y']) for b in low if b is not a) for a in low) / len(low), 3)
prio = [m for m in models if m['prio'] == 1]
xy['prio1'] = dict(anzahl=len(prio), regionen=sorted({m['region'] for m in prio}), y_unter_020=sum(1 for m in prio if m['y'] < 0.2))
if set(data_harm.REGIONS) - set(xy['prio1']['regionen']):
    harm.issue('FEHLER', 'Priorisierung', '—', 'Erststand deckt nicht alle Regionen ab')

# ------------------------------------------------------------------ Realisierung (für Szenen-MIDI)
TPQ = 480
ROLE_CH = {'Lange Fläche': 0, 'Kurze Fläche': 1, 'Langer Bass': 2, 'Kurzer Bass': 3, 'Arpeggio': 4, 'Tupfer': 5, 'Stich': 6,
           'Gegenstimme': 7, 'Hauptmelodie': 8, 'Drums': 9}
DRUM = {'DR:tief': 35, 'DR:fell': 45, 'DR:snare': 38, 'DR:pauke': 41, 'DR:becken': 49, 'DR:schelle': 83, 'DR:glocke': 53,
        'DR:triangel': 81, 'DR:holz': 76, 'DR:tamburin': 54, 'DR:besen': 40, 'DR:rim': 37, 'DR:shaker': 70}


def model_scale(m):
    return sorted({p for c in m['chords'] for p in c.pcs})


def chord_index_at(m, q):
    per = sum(c.beats for c in m['chords'])
    q %= per
    t = 0
    for i, c in enumerate(m['chords']):
        if t <= q < t + c.beats:
            return i
        t += c.beats
    return len(m['chords']) - 1


def step_in_scale(p, scale, up):
    x = p + (1 if up else -1)
    while x % 12 not in scale:
        x += 1 if up else -1
    return x


def fpitches(fn, m, ci, voicings=None):
    voicings = voicings or m['voicings']
    c, v = m['chords'][ci], voicings[ci]
    b, o = v['bass'], v['ober']
    sc = model_scale(m)
    if fn in ('B', 'P'):
        return [m['pedal_pitches'][0] if (fn == 'P' and m['pedal_pitches']) else b]
    if fn.startswith('B') and fn[1:] in ('+12', '-12', '+24', '+1', '-1'):
        return [b + int(fn[1:])]
    if fn == 'Q':
        for d in (7, 6, 8, 5, 9):
            if (b + d) % 12 in c.pcs:
                return [b + d]
        return [b + 12]
    if fn in ('T', 'T+12'):
        for d in (4, 3, 5, 2, 7):
            if (b + d) % 12 in c.pcs:
                return [b + d + (12 if fn == 'T+12' else 0) + 12]
    if fn == 'NX':
        nb = voicings[(ci + 1) % len(voicings)]['bass']
        if nb == b:
            return [b]
        return [step_in_scale(nb, sc, nb < b)]
    if fn == 'V':
        return list(o)
    if fn == 'V-':
        return list(o[:-1])
    if fn == 'A*':
        return [o[-1]]
    if fn == 'A*+1':
        return [step_in_scale(o[-1], sc, True)]
    if fn == 'A*-1':
        return [step_in_scale(o[-1], sc, False)]
    if fn.startswith('A') and fn[1:].isdigit():
        return [o[min(int(fn[1:]) - 1, len(o) - 1)]]
    return [b]


def realize(m, r, bars, voicings=None, vel_scale=1.0, skip=()):
    """Realisiert ein Rhythmusmodell über dem tatsächlichen Akkordverlauf eines Harmoniemodells."""
    notes = []
    total = bars * r['raster']
    tick = TPQ * 4 / r['raster']
    for role, evs in r['lanes'].items():
        if role in skip:
            continue
        per = r['lane_perioden'].get(role, r['periode'])
        ch = ROLE_CH[role]
        for k in range(total // per + 1):
            for (on, du, vel, fn) in evs:
                a = k * per + on
                if a >= total:
                    continue
                q = a * 4 / r['raster']
                ci = chord_index_at(m, q)
                st, dt = int(a * tick), max(30, int(du * tick) - 10)
                if role == 'Drums':
                    notes.append((ch, DRUM[fn], st, dt, int(vel * vel_scale)))
                else:
                    off = 12 if role in ('Tupfer',) else 0
                    for p in fpitches(fn, m, ci, voicings):
                        notes.append((ch, REF + p + off, st, dt, int(vel * vel_scale)))
    return notes


def chords_track(m, bars, voicings=None, ch=0, vel=56, bass_ch=2, halten=True):
    voicings = voicings or m['voicings']
    notes, t = [], 0
    per = sum(c.beats for c in m['chords'])
    while t < bars * 4:
        for c, v in zip(m['chords'], voicings):
            if t >= bars * 4:
                break
            d = min(c.beats, bars * 4 - t) * TPQ
            for p in v['ober']:
                notes.append((ch, REF + p, int(t * TPQ), d - 10, vel))
            if not m['pedal_pitches']:
                notes.append((bass_ch, REF + v['bass'], int(t * TPQ), d - 10, vel + 6))
            t += c.beats
    if m['pedal_pitches']:
        for p in m['pedal_pitches']:
            notes.append((bass_ch, REF + p, 0, bars * 4 * TPQ - 10, vel + 4))
    return tie(notes, chans=(ch, bass_ch)) if halten else notes


def motif_track(mo, start_q, ch=8, transp=24):
    step = TPQ * 4 / mo['raster']
    return [(ch, REF + transp + p, int(start_q * TPQ + o * step), int(d * step) - 8, 86) for (p, o, d) in mo['noten']]


def safe(s):
    for a, b in (('ä', 'ae'), ('ö', 'oe'), ('ü', 'ue'), ('Ä', 'Ae'), ('Ö', 'Oe'), ('Ü', 'Ue'), ('ß', 'ss'), ('→', '-'), ('♭', 'b'), ('♯', 's')):
        s = s.replace(a, b)
    s = re.sub(r'[^A-Za-z0-9 ._-]', '', s).strip().replace(' ', '_')
    return re.sub('_+', '_', s)


def tie(notes, chans=(0, 1, 2), gap=24):
    """Gemeinsame Töne physisch weiterklingen lassen: gleiche Tonhöhe auf demselben Kanal, die direkt anschließend
    erneut angeschlagen würde, wird zu einer Note verbunden."""
    keep = [n for n in notes if n[0] not in chans]
    groups = {}
    for n in notes:
        if n[0] in chans:
            groups.setdefault((n[0], n[1]), []).append(list(n))
    for (c, p), ns in groups.items():
        ns.sort(key=lambda n: n[2])
        cur = ns[0]
        for n in ns[1:]:
            if n[2] - (cur[2] + cur[3]) <= gap and n[2] >= cur[2]:
                cur[3] = max(cur[3], n[2] + n[3] - cur[2])
            else:
                keep.append(tuple(cur))
                cur = n
        keep.append(tuple(cur))
    return keep


def no_overlap(notes):
    """Keine überlappenden Anschläge derselben Note auf demselben Kanal: gleichzeitige Dubletten werden zusammengefasst
    (lauteste bleibt), eine noch klingende Note endet kurz vor dem erneuten Anschlag."""
    groups, out = {}, []
    for n in notes:
        groups.setdefault((n[0], n[1]), []).append(list(n))
    for (c, p), ns in groups.items():
        ns.sort(key=lambda n: (n[2], -n[4]))
        res = []
        for n in ns:
            if res and n[2] == res[-1][2]:
                res[-1][3] = max(res[-1][3], n[3])
                continue
            if res and res[-1][2] + res[-1][3] >= n[2]:
                res[-1][3] = n[2] - res[-1][2] - 5
            res.append(n)
        out += [tuple(n) for n in res if n[3] >= 5]
    return out


def write_mid(path, notes, bpm=76, names=None):
    notes = no_overlap(notes)
    mf = mido.MidiFile(ticks_per_beat=TPQ)
    t0 = mido.MidiTrack()
    t0.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(bpm), time=0))
    t0.append(mido.MetaMessage('time_signature', numerator=4, denominator=4, time=0))
    mf.tracks.append(t0)
    inv = {v: k for k, v in ROLE_CH.items()}
    for ch in sorted({n[0] for n in notes}):
        tr = mido.MidiTrack()
        tr.append(mido.MetaMessage('track_name', name=safe((names or {}).get(ch, inv.get(ch, f'Kanal {ch+1}'))), time=0))
        ev = []
        for (c, p, st, du, vel) in notes:
            if c != ch:
                continue
            ev.append((st, 1, p, max(1, min(127, vel))))
            ev.append((st + du, 0, p, 0))
        ev.sort(key=lambda e: (e[0], e[1]))
        t = 0
        for (tick, on, p, vel) in ev:
            tr.append(mido.Message('note_on' if on else 'note_off', channel=ch, note=max(0, min(127, p)), velocity=vel, time=tick - t))
            t = tick
        mf.tracks.append(tr)
    mf.save(path)


# --- MIDI: Harmonik und Zwillinge
for m in models:
    bars = int(m['periode_takte'] * 2)
    write_mid(f'{MID}/harmonik/{m["id"]}_{safe(m["name"])}.mid', chords_track(m, bars), names={0: 'Lange Flaeche', 2: 'Langer Bass Pedal'})
    if m['zwillinge']:
        for stufe in ('leicht', 'stark'):
            tv = [{'bass': c['voicing_bass'], 'ober': c['voicing_ober']} for c in m['zwillinge'][stufe]]
            # Original eine Periode, dann Zwilling eine Periode (Vergleich)
            per = int(m['periode_takte'])
            n1 = chords_track(m, per)
            n2 = [(c, p, st + per * 4 * TPQ, du, v) for (c, p, st, du, v) in chords_track(m, per, voicings=tv)]
            write_mid(f'{MID}/zwillinge/{m["id"]}_{safe(m["name"])}_Zwilling_{stufe}.mid', n1 + n2, names={0: 'Flaeche Original dann Zwilling', 2: 'Bass'})

# --- MIDI: Motive (mit Stütze und Endungen)
for mo in motifs:
    step = TPQ * 4 / mo['raster']
    notes = motif_track(mo, 0)
    prev = None
    for (a, b, tok) in mo['stuetze']:
        c = proc.tok_chord(tok)
        up = gen_upper(c, 4, prev, target=8)
        prev = up
        for p in up:
            notes.append((0, REF + p, int(a * step), int(b * step) - 8, 54))
        notes.append((2, REF - 12 + c.bass_pc, int(a * step), int(b * step) - 8, 58))
    off = mo['laenge_schritte'] * step + 2 * TPQ
    for k, e in mo['endungen'].items():
        for (p, o, d) in e['volle_noten']:
            notes.append((7, REF + 24 + p, int(off + o * step), int(d * step) - 8, 84))
        st = [s for s in mo['stuetze'] if s[0] < e['ab']] + e['stuetze']
        for (a, b, tok) in st:
            a2, b2 = a, (min(b, e['ab'] - a) if a < e['ab'] and (a, b, tok) in mo['stuetze'] else b)
            c = proc.tok_chord(tok)
            for p in gen_upper(c, 4, None, target=8):
                notes.append((0, REF + p, int(off + a2 * step), int(b2 * step) - 8, 54))
        off += mo['laenge_schritte'] * step + 2 * TPQ
    write_mid(f'{MID}/motive/{mo["id"]}_{safe(mo["name"])}.mid', notes, bpm=84,
              names={8: 'Motiv Grundform', 7: 'Motiv Endungen nacheinander', 0: 'Stuetzakkorde', 2: 'Bass'})

# --- MIDI: Rhythmen, realisiert über einem passenden Modell
for r in rhythms:
    host = next((m for m in models if r['key'] in m['rhythmen']), bykey['veranda_abend'])
    r['hoerprobe_modell'] = host['id']
    bars = max(4, min(8, r['wiederkehr_takte'] * 2))
    notes = realize(host, r, bars)
    if 'Lange Fläche' not in r['lanes']:
        notes += [(0, p, st, du, 38) for (_, p, st, du, v) in chords_track(host, bars) if _ == 0]
    write_mid(f'{MID}/rhythmen/{r["id"]}_{safe(r["name"])}.mid', notes, bpm=84)

# --- MIDI: Morphing (optionale Zwischenzustände mit gehaltenen Gemeinsamtönen, danach Direktsprung)
MORPH_PAUSE = 0          # keine Generalpause: der Direktsprung folgt unmittelbar
for f in mfs:
    notes, t = [], 0
    for c, v in zip(f['chords'], f['voicings']):
        d = c.beats * TPQ
        for p in v['ober']:
            notes.append((0, REF + p, t, d - 10, 58))
        notes.append((2, REF + v['bass'], t, d - 10, 62))
        t += d
    notes = tie(notes, chans=(0, 2))
    t += MORPH_PAUSE
    v0, vd = f['voicings'][0], f['direktsprung']['voicing_ziel']
    jump = []
    for vv, d in ((v0, 4 * TPQ), (vd, 4 * TPQ)):
        for p in vv['ober']:
            jump.append((1, REF + p, t, d - 10, 58))
        jump.append((3, REF + vv['bass'], t, d - 10, 62))
        t += d
    notes += tie(jump, chans=(1, 3))
    f['midi'] = dict(datei=f'{f["key"]}_{safe(f["name"])}.mid', kanal_zustaende=1, kanal_bass=3, kanal_direktsprung=2, kanal_direktsprung_bass=4,
                     pause_vor_direktsprung_viertel=0, direktsprung_je_klang_viertel=4)
    write_mid(f'{MID}/morphing/{f["key"]}_{safe(f["name"])}.mid', notes,
              names={0: 'Zwischenzustaende', 2: 'Bass Zwischenzustaende', 1: 'Direktsprung', 3: 'Bass Direktsprung'})

# --- MIDI: Szenen (Modell + Rhythmen + zeitlich kompatibles Motiv je Texturprofil) und A/B-Paare für UNRUHE
SZENEN = [('T_weite', ['weite_praerie', 'verlassene_farm', 'fernes_gewitter'], ['weite_quinte', 'praerie_ruf']),
          ('T_synth', ['abendlicht_fluss', 'stille_sehnsucht', 'einsame_landstrasse', 'kornfeld_wind'], ['abendlied', 'sehnsuchtsbogen', 'einsames_horn']),
          ('T_veranda', ['stiller_teich', 'grossmutters_kueche', 'brief_von_zuhause'], ['erinnerungssexte_am', 'abendlied', 'warme_gegenstimme']),
          ('T_erinnerung', ['bittersuesse_nostalgie', 'regen_am_fenster', 'verblasstes_foto'], ['chromatischer_seufzer', 'regen_motiv', 'erinnerungssexte_am']),
          ('T_folk', ['veranda_abend', 'sommernachmittag', 'barfuss_im_gras'], ['veranda_frage', 'sommerflug', 'lagerfeuer_lied']),
          ('T_kleinstadt', ['kleinstadt', 'entdeckung', 'baumhaus'], ['kleinstadt_pfiff', 'entdeckung_lydisch', 'kinderlied_hell']),
          ('T_unheimlich', ['leere_hauptstrasse', 'unheimliches_kinderlied', 'uhr_im_flur'], ['schatten_motiv', 'kinderlied_verzerrt']),
          ('T_aufbruch', ['abenteuer', 'landstrasse_aufbruch', 'flussabwaerts'], ['aufbruchsruf', 'weite_quinte']),
          ('T_drama', ['schicksal', 'gefahr', 'verlust'], ['schicksal_motiv', 'gefahr_motiv']),
          ('T_hymnus', ['heimkehr_am', 'wuerde', 'triumph', 'hymne_der_ebene'], ['heimkehr_hymne', 'praerie_hymne', 'wuerde_melodie', 'triumph_ruf'])]


def scene_notes(m, mo, offs, bars, voicings=None):
    """Szene: Rhythmen des Modells über dem (ggf. Zwillings-)Voicing; Grundklang nur in Rollen, die kein Rhythmus belegt;
    Motiv identisch. Ausgangsbedingungen für A und B sind damit gleich (gleiche Rollen, Einsätze, Dauern, Velocitys)."""
    used = {role for rk in m['rhythmen'] for role in rby[rk]['lanes']}
    base = chords_track(m, bars, voicings=voicings, vel=48, halten=False)
    notes = [n for n in base if not ((n[0] == 0 and 'Lange Fläche' in used) or (n[0] == 2 and 'Langer Bass' in used))]
    taken = set()
    for rk in m['rhythmen']:                      # eine Rolle spielt immer nur ein Rhythmusmodell (das erste der Liste)
        notes += realize(m, rby[rk], bars, voicings=voicings, skip=taken)
        taken |= set(rby[rk]['lanes'])
    o = offs[0]
    L = mo['laenge_schritte'] * 4 / mo['raster']
    k = 0
    while (o * 4 + k * max(4, L)) + L <= bars * 4:
        notes += motif_track(mo, o * 4 + k * max(4, L))
        k += 2
    return notes


SZ = []
for prof, mks, moks in SZENEN:
    pick = None
    for mok in moks:
        for mk in mks:
            L_ = moby[mok]['laenge_schritte'] * 4 / moby[mok]['raster']
            ok_offs = [o for o in dict(moby[mok]['kompatible_modelle']).get(bykey[mk]['id'], []) if o * 4 + L_ <= 32]
            if ok_offs:
                pick = (bykey[mk], moby[mok], ok_offs)
                break
        if pick:
            break
    if not pick:
        harm.issue('FEHLER', 'Szenen', prof, 'kein zeitlich kompatibles Paar aus Modell und Motiv')
        continue
    m, mo, offs = pick
    bars = 8
    base = f'Szene_{safe(data_tex.PROFILE[prof][0])}_{m["id"]}'
    entry = dict(profil=prof, modell=m['id'], motiv=mo['id'], rhythmen=[rkey[x] for x in m['rhythmen']], motiv_offset_takt=offs[0], takte=bars)
    if m['zwillinge']:
        tv = [{'bass': c['voicing_bass'], 'ober': c['voicing_ober']} for c in m['zwillinge']['stark']]
        write_mid(f'{MID}/szenen/{base}_A_Original.mid', scene_notes(m, mo, offs, bars), bpm=76)
        write_mid(f'{MID}/szenen/{base}_B_bedrohter_Zwilling.mid', scene_notes(m, mo, offs, bars, voicings=tv), bpm=76)
        entry.update(datei_a=f'{base}_A_Original.mid', datei_b=f'{base}_B_bedrohter_Zwilling.mid', zwilling_stufe='stark')
    else:
        write_mid(f'{MID}/szenen/{base}.mid', scene_notes(m, mo, offs, bars), bpm=76)
        entry.update(datei_a=f'{base}.mid', datei_b=None, zwilling_stufe=None)
    SZ.append(entry)

# --- MIDI: zusätzliche A/B-Paare (UNRUHE) für warme Modelle mit Zwilling, ohne Motiv
AB = []
for m in models:
    if not m['zwillinge'] or m['prio'] != 1:
        continue
    tv = [{'bass': c['voicing_bass'], 'ober': c['voicing_ober']} for c in m['zwillinge']['stark']]
    tl = [{'bass': c['voicing_bass'], 'ober': c['voicing_ober']} for c in m['zwillinge']['leicht']]
    bars = int(m['periode_takte'] * 2)
    for tag, vv in (('A_Original', None), ('B_Zwilling_leicht', tl), ('C_Zwilling_stark', tv)):
        notes = []
        used = {role for rk in m['rhythmen'] for role in rby[rk]['lanes']}
        notes += [n for n in chords_track(m, bars, voicings=vv, vel=48, halten=False) if not ((n[0] == 0 and 'Lange Fläche' in used) or (n[0] == 2 and 'Langer Bass' in used))]
        taken = set()
        for rk in m['rhythmen']:
            notes += realize(m, rby[rk], bars, voicings=vv, skip=taken)
            taken |= set(rby[rk]['lanes'])
        write_mid(f'{MID}/unruhe_ab/{m["id"]}_{safe(m["name"])}_{tag}.mid', notes, bpm=76)
    AB.append(dict(modell=m['id'], dateien=[f'{m["id"]}_{safe(m["name"])}_{t}.mid' for t in ('A_Original', 'B_Zwilling_leicht', 'C_Zwilling_stark')], takte=bars))

# --- Rhythmische Zwillinge und bedrohte Varianten (UNRUHE): gleiche Rollen, gleiche Ereigniszahl, Schwerpunkte verschoben
def rhythm_twin(r, stufe):
    """Vorberechneter rhythmischer Zwilling (UNRUHE). Je Spur werden Schwerpunkt-Ereignisse (außer dem ersten der Periode;
    leicht: nur eines, stark: alle) um einen Rasterschritt verzögert. Ist kein Platz (dichte Figuren), wandert stattdessen der Akzent
    auf das folgende Ereignis. Ereigniszahl, Tonfunktionen, Rollen, Tempo und Takt bleiben unverändert; nichts überlappt."""
    out = {}
    half = r['raster'] // 2 if r['art'] != 'Zyklus' and not r['art'].startswith('Zyklus') else r['periode']
    for role, evs in r['lanes'].items():
        per = r['lane_perioden'].get(role, r['periode'])
        evs = [list(e) for e in sorted(evs)]
        nxt = lambda k: evs[k + 1][0] if k + 1 < len(evs) else per
        shiftable = lambda k: evs[k][0] + 1 < nxt(k) and evs[k][1] > 1
        strong = [k for k, e in enumerate(evs) if e[0] % half == 0 and k > 0]
        if len(evs) == 1:
            strong = [0]
        cands = strong[:1] if stufe == 'leicht' else strong
        if not cands:
            cands = [next((k for k in range(len(evs)) if shiftable(k)), 0)]
        for k in cands:
            if shiftable(k):
                evs[k][0] += 1
                evs[k][1] = min(evs[k][1] - 1, nxt(k) - evs[k][0])
            elif k + 1 < len(evs):
                evs[k][2], evs[k + 1][2] = evs[k + 1][2], evs[k][2]
        out[role] = [tuple(e) for e in evs]
    return out


rby_key = {r['key']: r for r in rhythms}
RTW, BV = {}, []
for bid, bname, mk, hst, rst, ops in data_tex.BEDROHT:
    m = bykey[mk]
    if not m['zwillinge']:
        harm.issue('FEHLER', 'Bedrohte Varianten', bid, f'{mk} hat keinen Zwilling')
        continue
    tv = [{'bass': c['voicing_bass'], 'ober': c['voicing_ober']} for c in m['zwillinge'][hst]]
    bars = int(max(4, m['periode_takte'] * 2))
    files = []
    for tag, vv, rmode in (('A_Original', None, None), ('B_bedroht', tv, rst)):
        notes, taken = [], set()
        used = {role for rk in m['rhythmen'] for role in rby[rk]['lanes']}
        notes += [n for n in chords_track(m, bars, voicings=vv, vel=48, halten=False) if not ((n[0] == 0 and 'Lange Fläche' in used) or (n[0] == 2 and 'Langer Bass' in used))]
        for rk in m['rhythmen']:
            r = rby[rk]
            if rmode:
                key = f'{r["id"]}:{rmode}'
                if key not in RTW:
                    RTW[key] = dict(rhythmus=r['id'], stufe=rmode, spuren={ro: [dict(einsatz=a, dauer=b, velocity=c, tonfunktion=d) for (a, b, c, d) in ev]
                                                                          for ro, ev in rhythm_twin(r, rmode).items()})
                r = dict(r, lanes=rhythm_twin(r, rmode))
            notes += realize(m, r, bars, voicings=vv, skip=taken)
            taken |= set(r['lanes'])
        fn = f'{bid}_{safe(bname)}_{tag}.mid'
        write_mid(f'{MID}/bedrohte_varianten/{fn}', notes, bpm=76)
        files.append(fn)
    BV.append(dict(id=bid, name=bname, modell=m['id'], harmonischer_zwilling=hst, rhythmischer_zwilling=rst, rhythmen=[rkey[k] for k in m['rhythmen']],
                   unruhe_operatoren=ops, takte=bars, datei_a=files[0], datei_b=files[1]))
RTW = list(RTW.values())

# --- Offline-Risikoprüfung auf Texturebene: durchlaufendes Zweiton-Ostinato im Arpeggio (abstraktes Risikomuster, siehe 05)
for r in rhythms:
    for role in ('Arpeggio', 'Kurze Fläche'):
        fns = {e[3] for e in r['lanes'].get(role, [])}
        if len(r['lanes'].get(role, [])) >= 8 and len(fns) <= 2 and not fns & {'V', 'V-'}:
            harm.issue('HINWEIS', 'Risikomuster', r['id'], f'{role}: Zweiton-Ostinato über die ganze Periode – nicht mit hoher Kinderlied-Melodie und Harfendopplung kombinieren')

# ------------------------------------------------------------------ Export JSON
def dump(name, obj):
    with open(f'{D}/{name}.json', 'w', encoding='utf-8') as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=1)


def chord_rows(m):
    rows, t = [], 0
    for i, (c, v) in enumerate(zip(m['chords'], m['voicings'])):
        rows.append(dict(index=i + 1, start_viertel=t, dauer_viertel=c.beats, code=c.code(), symbol_c=c.name_c(), grundton=c.root,
                         qualitaet=c.q, tonklassen=c.pcs, bass_tonklasse=c.bass_pc, voicing_bass=v['bass'], voicing_ober=v['ober'],
                         midi_beispiel_c=[REF + v['bass']] + [REF + p for p in v['ober']]))
        t += c.beats
    return rows


KONV = dict(tonzentrum='Offset 0 = globale Tonart des Anwenders (Beispiel C, MIDI 48). Modelle verschieben die globale Tonart nie dauerhaft.',
            dauer='Viertel im 4/4-Takt', voicing='Halbtöne relativ zum Tonzentrum; Bass separat',
            symmetrische_akkorde='aug und o7 werden immer mit Grundton = Bass notiert; gleiche Tonmenge = gleicher Tonvorrat',
            qualitaeten={k: dict(intervalle=v, name=QUAL_DE[k]) for k, v in QUAL.items()},
            sicherheit={'B': 'Klasse durch Quelle belegt', 'A': 'eigene Analyse', 'D': 'freie Ableitung'},
            stufe={'A': 'Grundmaterial', 'B': 'Erweiterung mit vorhandenen Verfahren', 'C': 'experimentell'},
            profil={'A': 'AMERICANA-eigen', 'XA': 'Harmonieklasse gemeinsam mit X-MAS, eigene Americana-Fassung und Feldposition'})
dump('harmonische_modelle', dict(konventionen=KONV, modelle=[dict(
    id=m['id'], schluessel=m['key'], name=m['name'], profil=m['profil'], region=m['region'], region_name=data_harm.REGIONS[m['region']][0],
    x=m['x'], y=m['y'], einflussradius_sigma=m['sigma'], harmoniesystem=m['system'], modus=m['modus'],
    pedal_tonklassen=m['pedal'] or [], pedal_offsets=m['pedal_pitches'], periode_takte=m['periode_takte'], taktart='4/4',
    akkorde=chord_rows(m), stimmbewegung_je_wechsel=m['stimmbewegung'], rhythmen=[rkey[k] for k in m['rhythmen']],
    texturprofil=m['textur'], motive_zeitlich_kompatibel=[dict(motiv=mo['id'], takt_offsets=dict(mo['kompatible_modelle'])[m['id']])
                                                           for mo in motifs if m['id'] in dict(mo['kompatible_modelle'])],
    ausdruck=m['ausdruck'], prioritaet_erststand=m['prio'], umsetzungsstufe=m['stufe'], sicherheit=m['sicherheit'],
    begruendung=m['begruendung'], quellenbezug=m['quelle'], hinweis=m['hinweis'], morph_nachbarn=m['nachbarn'],
    zwilling_operationen=m['zwilling'], zwillinge=m['zwillinge']) for m in models]))
dump('rhythmische_modelle', dict(konventionen=dict(
    raster={'16': 'Sechzehntel je 4/4-Takt', '12': 'Achteltriolen je 4/4-Takt', '24': 'Sechzehnteltriolen je 4/4-Takt'},
    zeitarten={'4/4': 'binär, taktgebunden', 'Triolen': 'ternäre Unterteilung im binären Takt, Schwerpunkte auf jeder Viertel',
               '6/8-Gefühl': 'Raster 12, Gruppen zu 3, Schwerpunkte auf Gruppenbeginn (lang–kurz)',
               'Zyklus n': 'unabhängige Periode über dem 4/4-Takt; Phase läuft weiter; Wiederkehr nach angegebenen Takten'},
    tonfunktionen={'B': 'Basston', 'B±12/B+24': 'Bass oktaviert', 'B+1/B-1': 'chromatische Nachbarn des Basses', 'Q': 'Quinte über Bass (sonst nächster Akkordton um +7)',
                   'T': 'Terz über Bass (sonst sus-/None-Ton), eine Oktave höher gesetzt', 'T+12': 'Dezimenlage', 'A1..A6': 'Oberstimmen von unten', 'A*': 'höchste Oberstimme',
                   'A*+1/A*-1': 'diatonischer Nachbar der höchsten Stimme (Tonvorrat des Modells)', 'P': 'tiefster Pedalton', 'NX': 'Skalenschritt zum nächsten Basston',
                   'V': 'alle Oberstimmen', 'V-': 'alle außer der höchsten', 'DR:*': 'Perkussionsfunktion (Instrument wählt der Anwender)'}),
    modelle=[dict(id=r['id'], schluessel=r['key'], name=r['name'], profil=r['profil'], raster_pro_takt=r['raster'], zeitart=r['art'],
                  periode_schritte=r['periode'], spur_perioden=r['lane_perioden'], wiederkehr_nach_takten=r['wiederkehr_takte'],
                  spuren={role: [dict(einsatz=a, dauer=b, velocity=c, tonfunktion=d) for (a, b, c, d) in sorted(evs)] for role, evs in r['lanes'].items()},
                  hauptakzente=r['hauptakzente'], funktion=r['funktion'], ausdruck=r['ausdruck'], harmonische_voraussetzung=r['voraussetzung'],
                  umsetzungsstufe=r['stufe'], sicherheit=r['sicherheit'], quellenbezug=r['quelle'], hoerprobe_modell=r['hoerprobe_modell'],
                  tempo_empfehlung_bpm=data_rhythm.TEMPO[r['key']])
             for r in rhythms],
    tempo_hinweis='Tempoangaben sind unverbindliche Empfehlungen. DAW-Tempo und -Taktart bleiben unverändert; Steigerungen entstehen durch Notenwerte, Verdichtung, Akzente und Schichten.'))
OPS = [
    ('O01', 'Fragmentierung', 'Nur der Kopf (die ersten 2–4 Noten) erklingt, der Rest pausiert. Bei niedriger Intensität bevorzugt: das Thema enthüllt sich schrittweise.', 'Prinzip; QA14 (Orchesterthema erst am Ende)'),
    ('O02', 'Intervalldehnung', 'Größter Sprung +1/+2 HT auf den nächsten Skalenton.', 'Prinzip'),
    ('O03', 'Endungstausch', 'Noten ab „ab“ durch eine hinterlegte Endung ersetzen (offen, geschlossen, aufgehellt, Amen, Heimkehr).', 'Prinzip'),
    ('O04', 'Reharmonisierung', 'Gleiche Noten über einem anderen Modell, das laut Zeitprüfung verträglich ist (zeitlich_kompatible_modelle).', 'K10/K23'),
    ('O05', 'Modus-Umfärbung', 'Tonklassen abbilden: ionisch → mixolydisch (11→10) → dorisch (4→3) → äolisch (9→8); lydisch: 5→6.', 'K4'),
    ('O06', 'Augmentation / Diminution', 'Einsätze und Dauern ×2 bzw. ×½ (Raster bleibt).', 'Standard'),
    ('O07', 'Gegenbewegung', 'Diatonische Spiegelung um den ersten Ton innerhalb der Motivskala; als Gegenstimme mit Versatz 8 oder 16 Schritte.', 'Standard'),
    ('O08', 'Instrumentaler Aufbau', 'Gleiche Linie über Rollen verdichten: Solo → Oktave → Terzparallele → Tutti (von Intimität zu orchestraler Größe).', 'QA14, QA4'),
    ('O09', 'Sequenz', 'Diatonische Versetzung um eine Skalenstufe aufwärts (bzw. als Oktav-Echo im Tupfer).', 'Standard'),
    ('O10', 'Zurücknehmen', 'Ambitus halbieren, Dauern ×½, Velocity −20 (leise, intime Fassung).', 'QA26 (Zurückhaltung)'),
    ('O11', 'Frage und Antwort', 'Frage in der Hauptmelodie, Antwort (Partner-Motiv) in der Gegenstimme mit 2 Takten Versatz.', 'Prinzip'),
    ('O12', 'Verfremdung', 'Ein Ton pro Takt ±1 HT (nur über UNRUHE bzw. Zwilling).', 'Grundlagenbericht (bedrohte Zwillinge)'),
    ('O13', 'Pentatonisierung', 'Töne außerhalb der Dur-Pentatonik (0, 2, 4, 7, 9) entfallen; der vorige Ton wird verlängert.', 'QA33 (Folk- und Pentatonikbezug), eigene Ableitung'),
    ('O14', 'Weitung', 'Melodische Quarten werden zu Quinten, Sexten zu Oktaven (Copland-Weite); nachfolgende Töne verschieben sich mit und rasten auf den nächsten Skalenton ein.', 'QA11/QA33'),
    ('O15', 'Hymnisierung', 'Alle Dauern werden auf ganze Viertel gerundet und nacheinander gereiht: aus einer Melodie wird eine Choralzeile.', 'QA4/QA7'),
    ('O16', 'Seufzer-Anhang', 'Der Schlusston (mindestens eine Viertel) erhält einen chromatischen Vorhalt einen Halbton darüber (halbe Dauer), der sich in den Schlusston löst; bewusst skalenfremd.', 'K10, eigene Ableitung'),
]

PENTA = {0, 2, 4, 7, 9}


def op_apply(op, mo):
    ns = sorted(mo['noten'], key=lambda n: n[1])
    sc = SCALES[mo['skala']]
    if op == 'O01':
        return ns[:3], mo['skala']
    if op == 'O05':
        mp = {11: 10}
        return [((p - p % 12) + mp.get(p % 12, p % 12), o, d) for p, o, d in ns], 'mixolydisch'
    if op == 'O06':
        return [(p, o * 2, d * 2) for p, o, d in ns], mo['skala']
    if op == 'O07':
        ref = ns[0][0]
        def deg(p):
            k = p // 12
            return k * len(sc) + sc.index(p % 12)
        def from_deg(g):
            k, r = divmod(g, len(sc))
            return k * 12 + sc[r]
        return [(from_deg(2 * deg(ref) - deg(p)), o, d) for p, o, d in ns], mo['skala']
    if op == 'O09':
        def up(p):
            k, pc = divmod(p, 12)
            i2 = sc.index(pc) + 1
            return (k + i2 // len(sc)) * 12 + sc[i2 % len(sc)]
        return [(up(p), o, d) for p, o, d in ns], mo['skala']
    if op == 'O13':
        out = []
        for p, o, d in ns:
            if p % 12 in PENTA or not out:
                out.append([p, o, d])
            else:
                out[-1][2] += d
        return [tuple(x) for x in out], 'pentatonik-dur'
    if op == 'O14':
        out, shift = [], 0
        prev = None
        for p, o, d in ns:
            q = p + shift
            if prev is not None:
                iv = q - prev
                if abs(iv) == 5:
                    shift += 2 if iv > 0 else -2
                elif abs(iv) in (8, 9):
                    shift += (12 - abs(iv)) * (1 if iv > 0 else -1)
            q = p + shift
            if q % 12 not in sc:                      # auf den nächsten Skalenton in Richtung der Weitung einrasten
                step = 1 if shift >= 0 else -1
                while q % 12 not in sc:
                    q += step
                shift = q - p
            out.append((q, o, d))
            prev = q
        return out, mo['skala']
    if op == 'O15':
        out, t = [], 0
        for p, o, d in ns:
            dd = max(4, 4 * round(d / 4))
            out.append((p, t, dd))
            t += dd
        return out, mo['skala']
    if op == 'O16':
        p, o, d = ns[-1]
        if d < 4:
            return ns, mo['skala']
        return ns[:-1] + [(p + 1, o, d // 2), (p, o + d // 2, d - d // 2)], 'chromatisch'
    return ns, mo['skala']


DEMO = [('weite_quinte', ['O01', 'O06', 'O13', 'O14']), ('abendlied', ['O05', 'O07', 'O09', 'O15', 'O16']),
        ('sehnsuchtsbogen', ['O01', 'O06', 'O15']), ('veranda_frage', ['O13', 'O14', 'O09']), ('heimkehr_hymne', ['O15', 'O16', 'O07'])]
OPDEMO = []
for mk, ops in DEMO:
    mo = moby[mk]
    for op in ops:
        res, ziel = op_apply(op, mo)
        ok = all(p % 12 in SCALES[ziel] for p, o, d in res)
        if not ok:
            harm.issue('HINWEIS', 'Operatoren', mo['id'], f'{op}: Ergebnis verlässt Zielskala {ziel}')
        OPDEMO.append(dict(operator=op, motiv=mo['id'], ziel_skala=ziel, noten=[dict(offset=p, einsatz=o, dauer=d) for p, o, d in res],
                           alle_toene_in_skala=ok))
dump('motive', dict(operatoren=[dict(id=a, name=b, regel=c, vorbild=d) for a, b, c, d in OPS], operator_beispiele=OPDEMO,
                    risikomuster=[dict(id=a, beschreibung=b) for a, b in proc.RISIKO],
                    motive=[dict(id=m['id'], schluessel=m['key'], name=m['name'], profil=m['profil'], raster_pro_takt=m['raster'],
                                 laenge_schritte=m['laenge_schritte'], walzer_zyklus=m['zyklus'],
                                 noten=[dict(offset=p, einsatz=o, dauer=d) for (p, o, d) in m['noten']], skala=m['skala'], skala_tonklassen=SCALES[m['skala']],
                                 stuetzakkorde=[dict(einsatz=a, dauer=b, akkord=t, symbol_c=proc.tok_chord(t).name_c(), tonklassen=proc.tok_chord(t).pcs) for (a, b, t) in m['stuetze']],
                                 endungen={k: dict(ab=e['ab'], noten=[dict(offset=p, einsatz=o, dauer=d) for (p, o, d) in e['noten']],
                                                   stuetze=[dict(einsatz=a, dauer=b, akkord=t, tonklassen=proc.tok_chord(t).pcs) for (a, b, t) in e['stuetze']])
                                           for k, e in m['endungen'].items()},
                                 intervalle=m['intervalle'], kontur=m['kontur'], ambitus=m['ambitus'], ausdruck=m['ausdruck'], rolle=m['rolle'], xy=m['xy'],
                                 operatoren=m['operatoren'], partner=mkey.get(m['paar']) if m['paar'] else None,
                                 zeitlich_kompatible_modelle=[dict(modell=i, takt_offsets=o) for i, o in m['kompatible_modelle']],
                                 risikomuster=m['risikomuster'], umsetzungsstufe=m['stufe'], sicherheit=m['sicherheit'], quellenbezug=m['quelle'],
                                 hinweis=m['hinweis']) for m in motifs]))
dump('morphing', dict(
    regeln=dict(zwischenzustaende='optional; nie verpflichtend', sprung='Direktsprung jederzeit; gemeinsame Töne klingen weiter',
                rhythmus='Phasenerhalt: neues Muster übernimmt die aktuelle Position (Schritt mod Periode); kein Warten auf Zyklusende',
                ungeeignet='regulärer Wechsel an der nächsten Akkord- bzw. Taktgrenze, keine Zwischenharmonie, keine Pause', unruhe='funktioniert bei UNRUHE 0'),
    familien=[dict(id=f['key'], name=f['name'], typ=f['typ'], von=f['von_id'], nach=f['nach_id'], start_akkord=f['start_akkord_index'],
                   ziel_akkord=f['ziel_akkord_index'], pedal=f['pedal'], pflichtfamilie=f['pflicht'],
                   zustaende=[dict(code=c.code(), symbol_c=c.name_c(), tonklassen=c.pcs, dauer_viertel=c.beats, bass=v['bass'], ober=v['ober'])
                              for c, v in zip(f['chords'], f['voicings'])],
                   schritte=f['schritte'], direktsprung={k: v for k, v in f['direktsprung'].items()}, dauer_takte=f['dauer_takte'],
                   dauern_vereinbar=f['dauern_vereinbar'], rhythmische_entwicklung=f['rhythmus'], motivisch_textural=f['motivik'],
                   plausibilitaet=f['plausibilitaet'], kommentar=f['kommentar'], umsetzungsstufe=f['stufe'], midi=f['midi']) for f in mfs],
    intensitaetsleitern=ladders, rhythmus_morphs=rmorphs,
    regulaere_wechsel=[dict(a=a, b=b, xy_abstand=d, stimmfuehrungsdistanz=v) for a, b, d, v in regular],
    modell_nachbarn={m['id']: m['nachbarn'] for m in models}))
dump('xy_feld_americana', dict(regionen={k: dict(name=v[0], x=v[1], y=v[2], ausdruck=v[3]) for k, v in data_harm.REGIONS.items()},
                          modelle=[dict(id=m['id'], name=m['name'], x=m['x'], y=m['y'], sigma=m['sigma'], region=m['region'], prioritaet=m['prio']) for m in models],
                          gewichtung='w_i = exp(-d_i^2/(2 sigma_i^2)) – Empfehlung; Umsetzung durch Codex', statistik=xy))
dump('unruhe', dict(operatoren=data_tex.UNRUHE, zwillinge={m['id']: dict(operationen=m['zwilling'], stufen=m['zwillinge']) for m in models if m['zwillinge']},
                    rhythmische_zwillinge=RTW, bedrohte_varianten=BV))
dump('texturprofile', {k: dict(name=v[0], beschreibung=v[1], rollen=v[2], instrumentierung=v[3]) for k, v in data_tex.PROFILE.items()})
dump('szenen', dict(szenen=SZ, unruhe_ab=AB))


# ------------------------------------------------------------------ Export CSV
def wcsv(name, header, rows):
    with open(f'{D}/{name}.csv', 'w', encoding='utf-8-sig', newline='') as fh:
        w = csv.writer(fh, delimiter=';')
        w.writerow(header)
        for r in rows:
            w.writerow(r)


wcsv('harmonische_modelle', ['id', 'name', 'profil', 'region', 'x', 'y', 'sigma', 'system', 'modus', 'pedal', 'periode_takte', 'folge_code', 'folge_c', 'rhythmen',
                             'textur', 'prioritaet', 'stufe', 'sicherheit', 'zwilling'],
     [[m['id'], m['name'], m['profil'], m['region'], m['x'], m['y'], m['sigma'], m['system'], m['modus'], ','.join(map(str, m['pedal'] or [])), m['periode_takte'],
       ' '.join(f'{c.code()}@{c.beats}' for c in m['chords']), ' | '.join(c.name_c() for c in m['chords']), ','.join(rkey[k] for k in m['rhythmen']),
       m['textur'], m['prio'], m['stufe'], m['sicherheit'], ','.join(m['zwilling'] or [])] for m in models])
wcsv('harmonische_akkorde', ['modell', 'index', 'start_viertel', 'dauer_viertel', 'code', 'symbol_c', 'grundton', 'qualitaet', 'tonklassen', 'bass_tonklasse', 'voicing_bass', 'voicing_ober'],
     [[m['id'], r['index'], r['start_viertel'], r['dauer_viertel'], r['code'], r['symbol_c'], r['grundton'], r['qualitaet'], ','.join(map(str, r['tonklassen'])),
       r['bass_tonklasse'], r['voicing_bass'], ','.join(map(str, r['voicing_ober']))] for m in models for r in chord_rows(m)])
wcsv('zwillinge', ['modell', 'stufe', 'index', 'basis', 'operationen', 'tonklassen', 'voicing_bass', 'voicing_ober', 'gemeinsame_tonklassen'],
     [[m['id'], st, i + 1, c['basis'], ','.join(c['operationen']), ','.join(map(str, c['tonklassen'])), c['voicing_bass'], ','.join(map(str, c['voicing_ober'])),
       ','.join(map(str, c['gemeinsame_tonklassen']))] for m in models if m['zwillinge'] for st in ('leicht', 'stark') for i, c in enumerate(m['zwillinge'][st])])
wcsv('rhythmische_modelle', ['id', 'name', 'profil', 'raster', 'zeitart', 'periode', 'wiederkehr_takte', 'spuren', 'hauptakzente', 'voraussetzung', 'stufe', 'sicherheit'],
     [[r['id'], r['name'], r['profil'], r['raster'], r['art'], r['periode'], r['wiederkehr_takte'], ','.join(r['lanes']), ','.join(map(str, r['hauptakzente'])),
       r['voraussetzung'], r['stufe'], r['sicherheit']] for r in rhythms])
wcsv('rhythmus_ereignisse', ['rhythmus', 'spur', 'spur_periode', 'einsatz', 'dauer', 'velocity', 'tonfunktion'],
     [[r['id'], role, r['lane_perioden'].get(role, r['periode']), a, b, c, d] for r in rhythms for role, evs in r['lanes'].items() for (a, b, c, d) in sorted(evs)])
wcsv('motive', ['id', 'name', 'profil', 'raster', 'laenge', 'skala', 'rolle', 'kontur', 'operatoren', 'partner', 'kompatible_modelle', 'risikomuster'],
     [[m['id'], m['name'], m['profil'], m['raster'], m['laenge_schritte'], m['skala'], m['rolle'], m['kontur'], ','.join(m['operatoren']),
       mkey.get(m['paar'], '') if m['paar'] else '', ','.join(i for i, o in m['kompatible_modelle']), ','.join(m['risikomuster'])] for m in motifs])
wcsv('motiv_noten', ['motiv', 'fassung', 'offset', 'einsatz', 'dauer'],
     [[m['id'], 'Grundform', p, o, d] for m in motifs for (p, o, d) in m['noten']] +
     [[m['id'], f'Endung {k}', p, o, d] for m in motifs for k, e in m['endungen'].items() for (p, o, d) in e['volle_noten']])
wcsv('motiv_stuetzen', ['motiv', 'einsatz', 'dauer', 'akkord', 'symbol_c'],
     [[m['id'], a, b, t, proc.tok_chord(t).name_c()] for m in motifs for (a, b, t) in m['stuetze']])
wcsv('morphing_familien', ['id', 'name', 'von', 'nach', 'zustaende', 'dauer_takte', 'direkt_gehalten', 'direkt_bewegt', 'plausibilitaet', 'pflicht'],
     [[f['key'], f['name'], f['von_id'], f['nach_id'], ' → '.join(c.name_c() for c in f['chords']), f['dauer_takte'],
       ','.join(map(str, f['direktsprung']['gehaltene_toene'])), ' '.join(f'{a}>{b}' for a, b, d in f['direktsprung']['bewegte_stimmen']),
       f['plausibilitaet'], f['pflicht']] for f in mfs])
wcsv('morphing_schritte', ['familie', 'schritt', 'von', 'nach', 'gehalten', 'bewegt', 'endet', 'setzt_ein', 'summe_ht', 'max_ht', 'gemeinsame_tonklassen'],
     [[f['key'], i + 1, s['von'], s['nach'], ','.join(map(str, s['gehaltene_toene'])), ' '.join(f'{a}>{b}({d:+d})' for a, b, d in s['bewegte_stimmen']),
       ','.join(map(str, s['endende_stimmen'])), ','.join(map(str, s['einsetzende_stimmen'])), s['summe_ht'], s['max_ht'],
       ','.join(map(str, s['gemeinsame_tonklassen']))] for f in mfs for i, s in enumerate(f['schritte'])])
wcsv('xy_regionen_americana', ['id', 'name', 'x', 'y', 'ausdruck'], [[k, *v] for k, v in data_harm.REGIONS.items()])
wcsv('unruhe_operatoren', ['id', 'name', 'band_von', 'band_bis', 'stufe', 'regel'], [[u['id'], u['name'], u['band'][0], u['band'][1], u['stufe'], u['regel']] for u in data_tex.UNRUHE])
wcsv('texturprofile', ['profil', 'rolle', 'ein_von', 'ein_voll', 'aus_von', 'aus_weg', 'max', 'instrumentierung'],
     [[k, role, p['ein'][0], p['ein'][1], p.get('aus', ('', ''))[0], p.get('aus', ('', ''))[1], p['max'], v[3].get(role, '')]
      for k, v in data_tex.PROFILE.items() for role, p in v[2].items()])

# ------------------------------------------------------------------ Abbildung
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
COL = {'diatonisch': '#2f6f4f', 'modal': '#3b5ba5', 'chromatisch-mediantisch': '#9b4fb0', 'chromatisch-dissonant': '#b23a3a', 'hybrid': '#c08a1e'}
fig, ax = plt.subplots(figsize=(12, 11.6), dpi=130)
g = np.linspace(0, 1, 101)
G = np.array([[max(math.exp(-((m['x'] - X) ** 2 + (m['y'] - Y) ** 2) / (2 * m['sigma'] ** 2)) for m in models) for X in g] for Y in g])
ax.imshow(G, origin='lower', extent=(0, 1, 0, 1), cmap='Greys', alpha=0.18, vmin=0, vmax=1)
for k, (nm, rx, ry, _) in data_harm.REGIONS.items():
    ax.text(rx, ry + 0.035, nm, ha='center', fontsize=9, color='#555', style='italic')
for m in models:
    ax.scatter(m['x'], m['y'], s=70 if m['prio'] == 1 else 40, color=COL[m['system']], edgecolor='black' if m['prio'] == 1 else 'white', linewidth=0.8, zorder=3)
    ax.text(m['x'] + 0.008, m['y'] - 0.013, m['id'], fontsize=7, zorder=4)
for s_, c in COL.items():
    ax.scatter([], [], color=c, label=s_)
ax.scatter([], [], s=70, facecolor='white', edgecolor='black', label='Kernauswahl (Priorität 1)')
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.06), ncol=3, fontsize=9, frameon=False)
ax.set_xlim(-0.02, 1.02); ax.set_ylim(-0.02, 1.02)
ax.set_xlabel('X – Färbung (dunkel → hell)'); ax.set_ylabel('Y – Intensität (ruhig → dramatisch)')
ax.set_title(f'STROMSCORE · CINEMATIC AMERICANA · {len(models)} harmonische Modelle')
ax.grid(alpha=0.15)
fig.tight_layout()
fig.savefig(f'{ABB}/xy_feld_americana.png')

pickle.dump(dict(models=models, rhythms=rhythms, motifs=motifs, mfs=mfs, ladders=ladders, rmorphs=rmorphs, regular=regular, xy=xy, sims=sims,
                 issues=harm.ISSUES, ops=OPS, opdemo=OPDEMO, ab=AB, bv=BV, rtw=RTW, hkey=hkey, rkey=rkey, mkey=mkey, szenen=SZ), open(_os.path.join(BASE, 'state.pkl'), 'wb'))
print('Befunde:', Counter(i[0] for i in harm.ISSUES))
for i in harm.ISSUES:
    print(i)
print({k: v for k, v in xy.items() if k not in ('raster5x5', 'schwach')})
