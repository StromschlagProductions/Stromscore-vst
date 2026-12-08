"""X-MAS – Erzeugung des Datenpakets: Prüfung, JSON/CSV-Export, MIDI-Hörproben (inkl. realisierter Szenen), Abbildung.
Aufruf: python3 build.py   (danach python3 pruefe_export.py und python3 gen_docs.py)
"""
import os as _os
BASE = _os.path.dirname(_os.path.abspath(__file__))
import json, csv, math, re, pickle
from collections import Counter
import mido
import harm, proc, data_harm, data_tex, data_morph
from theory import parse, Chord, pname, gen_upper, QUAL_DE, QUAL, SCALES

OUT = _os.path.join(BASE, 'out', 'STROMSCORE_XMAS')
D, MID, ABB = OUT + '/daten', OUT + '/midi', OUT + '/abbildungen'
for d in (D, MID + '/harmonik', MID + '/zwillinge', MID + '/motive', MID + '/rhythmen', MID + '/morphing', MID + '/szenen', ABB):
    _os.makedirs(d, exist_ok=True)
REF = 48

# ------------------------------------------------------------------ Aufbau und Prüfung
models, hkey = harm.build_models()
for m in models:
    harm.validate_model(m)
    harm.xmas_checks(m)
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
        'DR:triangel': 81, 'DR:holz': 76, 'DR:tamburin': 54}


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


def realize(m, r, bars, voicings=None, vel_scale=1.0):
    """Realisiert ein Rhythmusmodell über dem tatsächlichen Akkordverlauf eines Harmoniemodells."""
    notes = []
    total = bars * r['raster']
    tick = TPQ * 4 / r['raster']
    for role, evs in r['lanes'].items():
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


def chords_track(m, bars, voicings=None, ch=0, vel=56, bass_ch=2):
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
    return notes


def motif_track(mo, start_q, ch=8, transp=24):
    step = TPQ * 4 / mo['raster']
    return [(ch, REF + transp + p, int(start_q * TPQ + o * step), int(d * step) - 8, 86) for (p, o, d) in mo['noten']]


def safe(s):
    for a, b in (('ä', 'ae'), ('ö', 'oe'), ('ü', 'ue'), ('Ä', 'Ae'), ('Ö', 'Oe'), ('Ü', 'Ue'), ('ß', 'ss'), ('→', '-'), ('♭', 'b'), ('♯', 's')):
        s = s.replace(a, b)
    s = re.sub(r'[^A-Za-z0-9 ._-]', '', s).strip().replace(' ', '_')
    return re.sub('_+', '_', s)


def write_mid(path, notes, bpm=76, names=None):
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
            ev.append((st + max(10, du), 0, p, 0))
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
    host = next((m for m in models if r['key'] in m['rhythmen']), bykey['kerzenlicht'])
    r['hoerprobe_modell'] = host['id']
    bars = max(4, min(8, r['wiederkehr_takte'] * 2))
    notes = realize(host, r, bars)
    if not any(role in ('Lange Fläche',) for role in r['lanes']):
        notes += [(0, p, st, du, 38) for (_, p, st, du, v) in chords_track(host, bars) if _ == 0]
    write_mid(f'{MID}/rhythmen/{r["id"]}_{safe(r["name"])}.mid', notes, bpm=84)

# --- MIDI: Morphing (optionale Zwischenzustände, danach Direktsprung)
for f in mfs:
    notes, t = [], 0
    for c, v in zip(f['chords'], f['voicings']):
        d = c.beats * TPQ
        for p in v['ober']:
            notes.append((0, REF + p, t, d - 10, 58))
        notes.append((2, REF + v['bass'], t, d - 10, 62))
        t += d
    t += 2 * TPQ
    v0, vd = f['voicings'][0], f['direktsprung']['voicing_ziel']
    for vv, d in ((v0, 4 * TPQ), (vd, 4 * TPQ)):
        for p in vv['ober']:
            notes.append((1, REF + p, t, d - 10, 58))
        notes.append((2, REF + vv['bass'], t, d - 10, 62))
        t += d
    write_mid(f'{MID}/morphing/{f["key"]}_{safe(f["name"])}.mid', notes, names={0: 'Zwischenzustaende', 1: 'Direktsprung', 2: 'Bass'})

# --- MIDI: Szenen (Modell + seine Rhythmen + kompatibles Motiv; je Texturprofil), plus bedrohter Zwilling
SZENEN = [('T_schneestille', ['leere_strasse', 'schneestille', 'einsame_laterne'], ['einsamkeit_solo', 'tauben_frage']),
          ('T_spieluhr_nacht', ['funkelnder_stern', 'magische_nacht', 'aufziehende_spieluhr'], ['schneeflocke', 'funkeln', 'spieluhr_frage']),
          ('T_kerzenlicht', ['kerzenlicht', 'stilles_zuhause', 'amen_heimat'], ['kerzenlicht_melodie', 'wiegenlied', 'carol_zeile']),
          ('T_bittersuess', ['moll_plagal_seufzer', 'bittersuesser_stich', 'goldene_leinwand'], ['bittersuesse_wendung', 'erinnerungssexte', 'bittersuess_schluss']),
          ('T_spukhaus', ['einbrecher', 'schleichende_celesta', 'wintermaerchen'], ['schleichmotiv', 'maerchenbeginn', 'eulenruf_motiv']),
          ('T_walzerzauber', ['schneekugel_walzer', 'glanzschleife', 'wunderwende', 'lichtwechsel'], ['walzerzauber', 'staunen_lydisch', 'wunder_aufstieg']),
          ('T_familien_scherzo', ['familien_scherzo', 'schritt_ins_licht', 'kindliches_abenteuer'], ['scherzo_kichern', 'tapsmotiv', 'abenteuer_ruf']),
          ('T_sturm', ['wintersturm', 'lokomotive_nacht', 'eisige_jagd'], ['sturm_motiv', 'jagd_motiv']),
          ('T_hymnus', ['carol_tutti', 'heimkehr', 'hymnenbass', 'kirchenlicht', 'festliche_ankunft'], ['carol_zeile', 'hymnus_schritt', 'heimkehr_bogen', 'festfanfare'])]
SZ = []
for prof, mks, moks in SZENEN:
    pick = None
    for mok in moks:
        for mk in mks:
            if bykey[mk]['id'] in dict(moby[mok]['kompatible_modelle']):
                pick = (bykey[mk], moby[mok])
                break
        if pick:
            break
    if not pick:
        harm.issue('FEHLER', 'Szenen', prof, 'kein zeitlich kompatibles Paar aus Modell und Motiv')
        continue
    m, mo = pick
    offs = dict(mo['kompatible_modelle'])[m['id']]
    bars = 8
    notes = chords_track(m, bars, vel=48)
    for rk in m['rhythmen']:
        notes += realize(m, rby[rk], bars)
    o = offs[0]
    L = mo['laenge_schritte'] * 4 / mo['raster']
    k = 0
    while (o * 4 + k * max(4, L)) + L <= bars * 4:
        notes += motif_track(mo, o * 4 + k * max(4, L))
        k += 2
    fn = f'{MID}/szenen/Szene_{safe(data_tex.PROFILE[prof][0])}_{m["id"]}.mid'
    write_mid(fn, notes, bpm=76)
    SZ.append(dict(profil=prof, modell=m['id'], motiv=mo['id'], rhythmen=[rkey[x] for x in m['rhythmen']], motiv_offset_takt=o,
                   datei=_os.path.basename(fn)))
    if m['zwillinge']:
        tv = [{'bass': c['voicing_bass'], 'ober': c['voicing_ober']} for c in m['zwillinge']['stark']]
        notes = chords_track(m, bars, voicings=tv, vel=48)
        for rk in m['rhythmen']:
            notes += realize(m, rby[rk], bars, voicings=tv)
        write_mid(f'{MID}/szenen/Szene_{safe(data_tex.PROFILE[prof][0])}_{m["id"]}_bedrohter_Zwilling.mid', notes, bpm=76)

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
            profil={'X': 'besonders X-MAS', 'XA': 'X-MAS und AMERICANA'})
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
                  umsetzungsstufe=r['stufe'], sicherheit=r['sicherheit'], quellenbezug=r['quelle'], hoerprobe_modell=r['hoerprobe_modell'])
             for r in rhythms]))
OPS = [
    ('O01', 'Fragmentierung', 'Nur Kopf (2–4 Noten); Rest Pause. Bei niedriger Intensität bevorzugt (schrittweise Themenenthüllung).', 'Q11 (Hauptthema schrittweise enthüllt)'),
    ('O02', 'Intervalldehnung', 'Größter Sprung +1/+2 HT auf nächsten Skalenton.', 'Prinzip'),
    ('O03', 'Endungstausch', 'Noten ab „ab“ durch hinterlegte Endung ersetzen (offen, geschlossen, getrübt, aufgehellt).', 'Prinzip; Q1 (offene Schlüsse)'),
    ('O04', 'Reharmonisierung', 'Gleiche Noten über anderem Modell (laut Zeitprüfung kompatibel).', 'K10/K13/K23'),
    ('O05', 'Modus-Umfärbung', 'Tonklassen abbilden: ionisch → mixolydisch (11→10) → dorisch (4→3) → äolisch (9→8); lydisch: 5→6.', 'Q3'),
    ('O06', 'Augmentation / Diminution', 'Dauern ×2 bzw. ×½ (Raster bleibt).', 'Standard'),
    ('O07', 'Kanon / Gegenbewegung', 'Kopie in Gegenstimme, Versatz 8 oder 16 Schritte, −12 HT; alternativ Spiegelung.', 'Standard'),
    ('O08', 'Instrumentaler Aufbau', 'Gleiche Linie über Rollen verdichten: Solo → Oktave → Terzparallele → Tutti.', 'Q11 (volle Fassung erst bei der Rückkehr der Mutter)'),
    ('O09', 'Sequenz / Oktav-Echo', 'Wiederholung eine Stufe höher bzw. eine Oktave höher als Echo (Tupfer).', 'M6'),
    ('O10', 'Pinched / leise', 'Ambitus halbieren, Dauern ×½, Velocity −20.', 'Prinzip'),
    ('O11', 'Call-and-Response', 'Frage in Hauptmelodie, Antwort in Gegenstimme oder Tupfer mit 1 Takt Versatz.', 'M9'),
    ('O12', 'Verzauberung / Verzerrung', 'Ein Ton pro Takt ±1 HT (nur über UNRUHE, Zwilling).', 'Q8 (Celesta-Doppelgebrauch)'),
]
dump('motive', dict(operatoren=[dict(id=a, name=b, regel=c, vorbild=d) for a, b, c, d in OPS],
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
                   plausibilitaet=f['plausibilitaet'], kommentar=f['kommentar'], umsetzungsstufe=f['stufe']) for f in mfs],
    intensitaetsleitern=ladders, rhythmus_morphs=rmorphs,
    regulaere_wechsel=[dict(a=a, b=b, xy_abstand=d, stimmfuehrungsdistanz=v) for a, b, d, v in regular],
    modell_nachbarn={m['id']: m['nachbarn'] for m in models}))
dump('xy_feld_xmas', dict(regionen={k: dict(name=v[0], x=v[1], y=v[2], ausdruck=v[3]) for k, v in data_harm.REGIONS.items()},
                          modelle=[dict(id=m['id'], name=m['name'], x=m['x'], y=m['y'], sigma=m['sigma'], region=m['region'], prioritaet=m['prio']) for m in models],
                          gewichtung='w_i = exp(-d_i^2/(2 sigma_i^2)) – Empfehlung; Umsetzung durch Codex', statistik=xy))
dump('unruhe', dict(operatoren=data_tex.UNRUHE, zwillinge={m['id']: dict(operationen=m['zwilling'], stufen=m['zwillinge']) for m in models if m['zwillinge']}))
dump('texturprofile', {k: dict(name=v[0], beschreibung=v[1], rollen=v[2], instrumentierung=v[3]) for k, v in data_tex.PROFILE.items()})
dump('szenen', SZ)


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
wcsv('xy_regionen_xmas', ['id', 'name', 'x', 'y', 'ausdruck'], [[k, *v] for k, v in data_harm.REGIONS.items()])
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
ax.scatter([], [], s=70, facecolor='white', edgecolor='black', label='Erststand (Priorität 1)')
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.06), ncol=3, fontsize=9, frameon=False)
ax.set_xlim(-0.02, 1.02); ax.set_ylim(-0.02, 1.02)
ax.set_xlabel('X – Färbung (dunkel → hell)'); ax.set_ylabel('Y – Intensität (ruhig → dramatisch)')
ax.set_title(f'STROMSCORE · X-MAS · {len(models)} harmonische Modelle')
ax.grid(alpha=0.15)
fig.tight_layout()
fig.savefig(f'{ABB}/xy_feld_xmas.png')

pickle.dump(dict(models=models, rhythms=rhythms, motifs=motifs, mfs=mfs, ladders=ladders, rmorphs=rmorphs, regular=regular, xy=xy, sims=sims,
                 issues=harm.ISSUES, ops=OPS, hkey=hkey, rkey=rkey, mkey=mkey, szenen=SZ), open(_os.path.join(BASE, 'state.pkl'), 'wb'))
print('Befunde:', Counter(i[0] for i in harm.ISSUES))
for i in harm.ISSUES:
    print(i)
print({k: v for k, v in xy.items() if k not in ('raster5x5', 'schwach')})
