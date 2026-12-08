"""Erzeugt das komplette Datenpaket: JSON, CSV, MIDI-Hörproben, XY-Abbildung, generierte Katalog-Markdowns
und den Konsistenzprüfbericht."""
import os as _os
BASE = _os.path.dirname(_os.path.abspath(__file__))
import json, csv, math, os, re, shutil
from collections import Counter, defaultdict
import mido
import harm, proc, data_harm, data_tex, data_morph
from theory import parse, Chord, pname, gen_upper, QUAL_DE, SCALES, MINORISH, SUFFIX

OUT = _os.path.join(BASE, 'out', 'STROMSCORE_Shore_Phase2')
D = OUT + '/daten'
MID = OUT + '/midi'
ABB = OUT + '/abbildungen'
for d in (OUT, D, MID + '/harmonik', MID + '/motive', MID + '/rhythmen', MID + '/morphing', ABB):
    os.makedirs(d, exist_ok=True)
REF = 48  # Tonzentrum 0 = MIDI 48 im Beispiel C

# ------------------------------------------------------------------ Aufbau & Prüfung
models, hkey = harm.build_models()
for m in models:
    harm.validate_model(m)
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

# Rhythmus-Referenzen der Modelle prüfen
for m in models:
    for rk in m['rhythmen']:
        if rk not in rkey:
            harm.issue('FEHLER', 'Verweise', m['id'], f'Rhythmus {rk} unbekannt')
    if m['profil'] not in data_tex.PROFILE:
        harm.issue('FEHLER', 'Verweise', m['id'], f'Texturprofil {m["profil"]} unbekannt')
for f in mfs:
    for rk in re.findall(r'[a-z][a-z_0-9]*[0-9_][a-z_0-9]*|[a-z]+', f['rhythmus']):
        if ('_' in rk or any(ch.isdigit() for ch in rk)) and rk not in rkey:
            harm.issue('FEHLER', 'Verweise', f['key'], f'Rhythmusverweis „{rk}“ unbekannt')
    for rk in re.findall(r'[a-z]+', f['rhythmus']):
        if rk in rkey:
            pass

for f in mfs:
    f['rhythmus'] = re.sub(r'[a-z][a-z_0-9]*', lambda mm: f"{rkey[mm.group(0)]} {rby[mm.group(0)]['name']}" if mm.group(0) in rkey else mm.group(0), f['rhythmus'])

# ------------------------------------------------------------------ Einflussradien und Abdeckung
pts = [(m['x'], m['y']) for m in models]
for m in models:
    ds = sorted(math.hypot(m['x'] - x, m['y'] - y) for (x, y) in pts if (x, y) != (m['x'], m['y']))
    m['sigma'] = round(min(0.15, max(0.06, 0.7 * ds[2])), 3)
cover = []
for gy in range(21):
    for gx in range(21):
        X, Y = gx / 20, gy / 20
        ws = sorted((math.exp(-((m['x'] - X) ** 2 + (m['y'] - Y) ** 2) / (2 * m['sigma'] ** 2)), m['id']) for m in models)
        cover.append((X, Y, ws[-1][0], ws[-1][1], sum(1 for w, _ in ws if w >= 0.3)))
xy['abdeckung_max_w_ge_05'] = round(sum(1 for c in cover if c[2] >= 0.5) / len(cover), 3)
xy['abdeckung_max_w_ge_03'] = round(sum(1 for c in cover if c[2] >= 0.3) / len(cover), 3)
xy['schwach_abgedeckt'] = [(c[0], c[1], round(c[2], 2)) for c in cover if c[2] < 0.3]
if xy['abdeckung_max_w_ge_03'] < 0.9:
    harm.issue('WARNUNG', 'XY-Feld', '—', f'nur {xy["abdeckung_max_w_ge_03"]*100:.0f} % des Feldes mit Gewicht ≥ 0,3 abgedeckt')

# ------------------------------------------------------------------ Hilfen
def notename(p):
    return pname(p % 12)


def vstr(v):
    return f'{REF + v["bass"]} {notename(v["bass"])} | ' + ' · '.join(f'{REF + p} {notename(p)}' for p in v['ober'])


def chord_rows(m):
    rows = []
    t = 0
    for i, (c, v) in enumerate(zip(m['chords'], m['voicings'])):
        rows.append(dict(index=i + 1, start_viertel=t, dauer_viertel=c.beats, code=c.code(), symbol_c=c.name_c(),
                         grundton=c.root, qualitaet=c.q, qualitaet_de=QUAL_DE[c.q], tonklassen=c.pcs,
                         bass_tonklasse=c.bass_pc, voicing_bass=v['bass'], voicing_ober=v['ober'],
                         midi_beispiel_c=[REF + v['bass']] + [REF + p for p in v['ober']]))
        t += c.beats
    return rows


def region_name(r):
    return data_harm.REGIONS[r][0]


# ------------------------------------------------------------------ UNRUHE-Beispiele (berechnet)
def unruhe_examples():
    FL = ['C', 'D♭', 'D', 'E♭', 'E', 'F', 'G♭', 'G', 'A♭', 'A', 'B♭', 'C♭']
    out = []
    for key in ('herdfeuer', 'dorischer_horizont', 'abschiedsglanz', 'kleinterz_rotation'):
        m = bykey[key]
        hell = m['x'] >= 0.5
        base = [c.name_c() for c in m['chords']]
        def u01(c):
            if c.q in ('M', 'm'):
                q = 'sus4' if hell else 'sus2'
                s_ = Chord(c.root, q, c.beats, c.bass_pc).name_c()
                return f'{s_}→{c.name_c()}' if hell else s_
            return c.name_c()
        def u03(c):
            if c.root != 0 and c.q in ('M', 'm'):
                return Chord(c.root, 'm' if c.q == 'M' else 'M', c.beats, c.bass_pc).name_c()
            return c.name_c()
        def u05(c):
            if hell and c.root == 0:
                return c.name_c()
            return c.name_c() + f' + {FL[(c.root + 1) % 12]} (♭9)'
        def u08():
            ch = list(m['chords'])
            idx = 2 if len(ch) > 2 else len(ch) - 1
            res = [c.name_c() for c in ch]
            res[idx] = Chord(8, 'm', 4).name_c() + ' (Einschub' + (', nur jede 2. Periode)' if hell else ')')
            return res
        def u09():
            ped = (m['pedal'] or [m['chords'][0].bass_pc])[0]
            if m['x'] < 0.2:
                return f'Gegenpedal {FL[(ped + 1) % 12]} (♭2) über {pname(ped)}'
            return f'Gegenpedal {pname(ped + 6)} (Tritonus) über {pname(ped)}' + (' – bei hellem X erst ab UNRUHE 65' if hell else '')
        def u12(c):
            return c.name_c() + (f' + {pname(c.root + 2)} (Ganzton)' if hell else f' + {FL[(c.root + 1) % 12]} (Halbton)')
        def u13(c):
            return f'{c.name_c()} ‖ {pname(c.root + 6)}-Dur'
        out.append(dict(modell=m['id'], name=m['name'] + (' (hell, X ≥ 0,5)' if hell else ' (dunkel/mittel, X < 0,5)'), basis=base,
                        U01=[u01(c) for c in m['chords']], U03=[u03(c) for c in m['chords']],
                        U05=[u05(c) for c in m['chords']], U08=u08(), U09=u09(),
                        U12=[u12(c) for c in m['chords']], U13=[u13(c) for c in m['chords']]))
    return out


UEX = unruhe_examples()


# ------------------------------------------------------------------ JSON
def dump(name, obj):
    with open(f'{D}/{name}.json', 'w', encoding='utf-8') as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=1)


H_JSON = []
for m in models:
    H_JSON.append(dict(
        id=m['id'], schluessel=m['key'], name=m['name'], region=m['region'], region_name=region_name(m['region']),
        x=m['x'], y=m['y'], einflussradius_sigma=m['sigma'], harmoniesystem=m['system'], modus=m['modus'],
        pedal_tonklassen=m['pedal'] or [], pedal_offsets=m['pedal_pitches'], periode_takte=m['periode_takte'],
        taktart='4/4', akkorde=chord_rows(m), stimmbewegung_je_wechsel=m['stimmbewegung'],
        sequenzmodell=bool(m.get('sequenz')), additive_toene=[dict(offset=p, start_viertel=s, dauer_viertel=d) for (p, s, d) in (m['additiv'] or [])],
        rhythmen=[rkey[k] for k in m['rhythmen']], texturprofil=m['profil'], ausdruck=m['ausdruck'],
        umsetzungsstufe=m['stufe'], sicherheit=m['sicherheit'], begruendung=m['begruendung'], quellenbezug=m['quelle'],
        hinweis=m['hinweis'], morph_nachbarn=m['nachbarn']))
dump('harmonische_modelle', dict(
    konventionen=dict(tonzentrum='Offset 0; Beispieltonart C; MIDI-Beispiel: Offset 0 = MIDI 48',
                      dauer='Viertel im 4/4-Takt', voicing='Offsets in Halbtönen relativ zum Tonzentrum (Bass separat)',
                      sicherheit={'B': 'Progressionsklasse durch Quelle belegt', 'A': 'eigene Analyse auf Basis belegter Merkmale', 'D': 'freie kompositorische Ableitung'},
                      umsetzungsstufe={'A': 'Grundmaterial erste spielbare Version', 'B': 'Erweiterung mit vorhandenen Verfahren wahrscheinlich umsetzbar', 'C': 'experimentell, Machbarkeit offen'},
                      qualitaeten={k: dict(intervalle=v, name=QUAL_DE[k]) for k, v in __import__('theory').QUAL.items()}),
    modelle=H_JSON))

R_JSON = []
for r in rhythms:
    R_JSON.append(dict(id=r['id'], schluessel=r['key'], name=r['name'], raster_pro_takt=r['raster'],
                       raster_name='Sechzehntel' if r['raster'] == 16 else 'Achteltriolen', taktbezug=r['takt'],
                       periode_schritte=r['periode'], spur_perioden=r['lane_perioden'], wiederkehr_nach_takten=r['wiederkehr_takte'],
                       spuren={role: [dict(einsatz=a, dauer=b, velocity=c, tonfunktion=d) for (a, b, c, d) in sorted(evs)] for role, evs in r['lanes'].items()},
                       akzente_ge_90=r['akzente'], funktion=r['funktion'], ausdruck=r['ausdruck'], variation=r['variation'],
                       harmonische_voraussetzung=r['voraussetzung'], umsetzungsstufe=r['stufe'], sicherheit=r['sicherheit'], quellenbezug=r['quelle']))
dump('rhythmische_modelle', dict(konventionen=dict(
    tonfunktionen={'B': 'Basston des aktuellen Akkords', 'B+12': 'Bass eine Oktave höher', 'B-12': 'Bass eine Oktave tiefer',
                   'Q': 'Quinte über dem Bass (fehlt sie: nächster Akkordton über Bass+7)', 'T': 'Terz (terzlos: None bzw. Vorhaltston)',
                   'A1..A6': 'Oberstimmen der aktuellen Voicing von unten', 'A*': 'höchste Oberstimme', 'P': 'tiefster Pedalton',
                   'NX': 'Skalenschritt zum Basston des nächsten Akkords (nächstgelegen); ohne Wechsel: B', 'V': 'alle Oberstimmen', 'V-': 'Oberstimmen ohne höchste',
                   'DR:tief/mittel/hoch/metall/fell': 'Drum-Funktionsspuren, Instrument wählt der Anwender'},
    velocity='X ≈ 100–110 Akzent, x ≈ 70–90 normal, g ≈ 40–55 Geisterschlag'), modelle=R_JSON))

M_JSON = []
for m in motifs:
    M_JSON.append(dict(id=m['id'], schluessel=m['key'], name=m['name'], raster_pro_takt=m['raster'], laenge_schritte=m['laenge_schritte'],
                       unabhaengiger_zyklus=m['zyklus'], noten=[dict(offset=p, einsatz=o, dauer=d) for (p, o, d) in m['noten']],
                       skala=m['skala'], skala_tonklassen=SCALES[m['skala']], stuetzakkorde=[dict(einsatz=a, dauer=b, akkord=t, symbol_c=proc.tok_chord(t).name_c()) for (a, b, t) in m['stuetze']],
                       reharmonisierung=[dict(einsatz=a, dauer=b, akkord=t, symbol_c=proc.tok_chord(t).name_c()) for (a, b, t) in (m['reharm'] or [])],
                       endungen={k: dict(ab=e['ab'], noten=[dict(offset=p, einsatz=o, dauer=d) for (p, o, d) in e['noten']],
                                        stuetze=[dict(einsatz=a, dauer=b, akkord=t) for (a, b, t) in e['stuetze']]) for k, e in m['endungen'].items()},
                       intervalle=m['intervalle'], kontur=m['kontur'], ambitus=m['ambitus'], ausdruck=m['ausdruck'], rolle=m['rolle'],
                       xy=m['xy'], operatoren=m['operatoren'], partner=mkey.get(m['paar']) if m['paar'] else None,
                       kompatible_modelle=m['kompatible_modelle'], umsetzungsstufe=m['stufe'], sicherheit=m['sicherheit'],
                       quellenbezug=m['quelle'], hinweis=m['hinweis']))
OPS = [
    ('O01', 'Fragmentierung', 'Nur die ersten 2–3 Noten, Rest Pause; Fragment darf auf jedem Schwerpunkt neu ansetzen.', 'Q2 (Fragmente des Mitleid-Themas)'),
    ('O02', 'Intervalldehnung', 'Größter Sprung wird um 1–2 HT auf den nächsten Skalenton vergrößert (z. B. kl. Terz → Quarte).', 'Q4 (Rohan in Dunharrow: kl. Terz → Quarte)'),
    ('O03', 'Endungstausch', 'Noten ab Schritt „ab“ durch eine hinterlegte Endung ersetzen (steigend ↔ fallend, offen ↔ geschlossen).', 'Q4 (Gondor in Decline/Ascension)'),
    ('O04', 'Reharmonisierung', 'Gleiche Noten, alternative Stütze; Schwerpunkttöne müssen Akkordtöne bleiben (geprüft).', 'Q4 (Beacons)'),
    ('O05', 'Modus-Umfärbung', 'Tonklassen schrittweise abbilden: ionisch → mixolydisch (11→10) → dorisch (4→3) → äolisch (9→8) → phrygisch (2→1).', 'Q1 (Kulturstufen), eigene Ableitung'),
    ('O06', 'Augmentation / Diminution', 'Alle Dauern ×2 bzw. ×½ (Raster bleibt).', 'Standardverfahren'),
    ('O07', 'Kanon / Gegenbewegung', 'Kopie in der Gegenstimme mit 8 oder 16 Schritten Versatz, −5 oder −12 HT; alternativ Spiegelung um den Anfangston.', 'Q4 (Gondor-Kanon)'),
    ('O08', 'Instrumentaler Aufbau', 'Gleiche Linie: 1 Stimme → Oktavverdopplung → Terz-/Sextparallele → Tutti (über Rollen, nicht über Instrumente).', 'Q2 (Fellowship: 1 Horn → 3 Hörner → Tutti)'),
    ('O09', 'Sequenzierung', 'Motiv auf der nächsten Skalenstufe wiederholen (diatonisch), höchstens zweimal.', 'Standardverfahren'),
    ('O10', 'Pinched / eingeengt', 'Ambitus halbieren (Sprünge → Schritte), Dauern ×½, Velocity −20, enges Register.', 'Q4 (eingeengte Fassungen des History-Themas)'),
    ('O11', 'Hybridisierung', 'Kopf von Motiv A + Schluss von Motiv B, wenn der Anschlusston ≤ 2 HT entfernt ist.', 'Q4 (Konvergenz im dritten Film)'),
    ('O12', 'Chromatische Verzerrung', 'Ein Ton pro Takt um ±1 HT alteriert (Verstümmelung), nur bei UNRUHE ≥ 40.', 'Q14 (Gollum-Thema bewusst verstümmelt)'),
]
dump('motive', dict(operatoren=[dict(id=a, name=b, regel=c, vorbild=d) for a, b, c, d in OPS], motive=M_JSON))

MF_JSON = []
for f in mfs:
    MF_JSON.append(dict(id=f['key'], name=f['name'], typ=f['typ'], von=f['von_id'], nach=f['nach_id'], pedal=f['pedal'],
                        zustaende=[dict(code=c.code(), symbol_c=c.name_c(), dauer_viertel=c.beats, bass=v['bass'], ober=v['ober'])
                                   for c, v in zip(f['chords'], f['voicings'])],
                        schritte=f['schritte'], dauer_takte=f['dauer_takte'], dauern_vereinbar=f['dauern_vereinbar'],
                        rhythmische_entwicklung=f['rhythmus'], plausibilitaet=f['plausibilitaet'], kommentar=f['kommentar'],
                        umsetzungsstufe=f['stufe']))
dump('morphing', dict(familien=MF_JSON, intensitaetsleitern=ladders, rhythmus_morphs=rmorphs,
                      regulaere_wechsel=[dict(a=a, b=b, xy_abstand=d, stimmfuehrungsdistanz=v) for a, b, d, v in regular],
                      modell_nachbarn={m['id']: m['nachbarn'] for m in models}))
dump('xy_feld', dict(regionen={k: dict(name=v[0], x=v[1], y=v[2], ausdruck=v[3]) for k, v in data_harm.REGIONS.items()},
                     modelle=[dict(id=m['id'], name=m['name'], x=m['x'], y=m['y'], sigma=m['sigma'], region=m['region']) for m in models],
                     gewichtung='w_i = exp(-d_i^2 / (2 sigma_i^2)); normiert; Hysterese empfohlen', statistik=xy))
dump('unruhe', dict(operatoren=data_tex.UNRUHE, beispiele=UEX))
dump('texturprofile', {k: dict(name=v[0], beschreibung=v[1], rollen=v[2]) for k, v in data_tex.PROFILE.items()})

# ------------------------------------------------------------------ CSV
def wcsv(name, header, rows):
    with open(f'{D}/{name}.csv', 'w', encoding='utf-8-sig', newline='') as fh:
        w = csv.writer(fh, delimiter=';')
        w.writerow(header)
        for r in rows:
            w.writerow(r)

wcsv('harmonische_modelle', ['id', 'name', 'region', 'x', 'y', 'sigma', 'system', 'modus', 'pedal', 'periode_takte', 'folge_code', 'folge_c',
                             'rhythmen', 'texturprofil', 'ausdruck', 'stufe', 'sicherheit', 'nachbarn', 'quellenbezug'],
     [[m['id'], m['name'], m['region'], m['x'], m['y'], m['sigma'], m['system'], m['modus'], ','.join(map(str, m['pedal'] or [])),
       m['periode_takte'], ' '.join(f'{c.code()}@{c.beats}' for c in m['chords']), ' | '.join(c.name_c() for c in m['chords']),
       ','.join(rkey[k] for k in m['rhythmen']), m['profil'], m['ausdruck'], m['stufe'], m['sicherheit'],
       ','.join(n['id'] for n in m['nachbarn']), m['quelle']] for m in models])
wcsv('harmonische_akkorde', ['modell', 'index', 'start_viertel', 'dauer_viertel', 'code', 'symbol_c', 'grundton', 'qualitaet', 'tonklassen', 'bass_tonklasse', 'voicing_bass', 'voicing_ober', 'midi_beispiel_c'],
     [[m['id'], r['index'], r['start_viertel'], r['dauer_viertel'], r['code'], r['symbol_c'], r['grundton'], r['qualitaet'],
       ','.join(map(str, r['tonklassen'])), r['bass_tonklasse'], r['voicing_bass'], ','.join(map(str, r['voicing_ober'])),
       ','.join(map(str, r['midi_beispiel_c']))] for m in models for r in chord_rows(m)])
wcsv('rhythmische_modelle', ['id', 'name', 'raster', 'taktbezug', 'periode_schritte', 'wiederkehr_takte', 'spuren', 'funktion', 'voraussetzung', 'stufe', 'sicherheit', 'quelle'],
     [[r['id'], r['name'], r['raster'], r['takt'], r['periode'], r['wiederkehr_takte'], ','.join(r['lanes']), r['funktion'], r['voraussetzung'], r['stufe'], r['sicherheit'], r['quelle']] for r in rhythms])
wcsv('rhythmus_ereignisse', ['rhythmus', 'spur', 'spur_periode', 'einsatz', 'dauer', 'velocity', 'tonfunktion'],
     [[r['id'], role, r['lane_perioden'].get(role, r['periode']), a, b, c, d] for r in rhythms for role, evs in r['lanes'].items() for (a, b, c, d) in sorted(evs)])
wcsv('motive', ['id', 'name', 'raster', 'laenge_schritte', 'skala', 'rolle', 'x', 'y', 'intervalle', 'kontur', 'ambitus', 'operatoren', 'partner', 'kompatible_modelle_vollstaendig', 'stufe', 'sicherheit', 'quelle'],
     [[m['id'], m['name'], m['raster'], m['laenge_schritte'], m['skala'], m['rolle'], m['xy'][0], m['xy'][1], ','.join(map(str, m['intervalle'])), m['kontur'],
       m['ambitus'], ','.join(m['operatoren']), mkey.get(m['paar'], '') if m['paar'] else '', ','.join(i for i, k in m['kompatible_modelle'] if k == 'vollständig'),
       m['stufe'], m['sicherheit'], m['quelle']] for m in motifs])
wcsv('motiv_noten', ['motiv', 'fassung', 'offset', 'einsatz', 'dauer'],
     [[m['id'], 'Grundform', p, o, d] for m in motifs for (p, o, d) in m['noten']] +
     [[m['id'], f'Endung {k}', p, o, d] for m in motifs for k, e in m['endungen'].items() for (p, o, d) in e['volle_noten']])
wcsv('motiv_stuetzen', ['motiv', 'fassung', 'einsatz', 'dauer', 'akkord', 'symbol_c'],
     [[m['id'], 'Grundform', a, b, t, proc.tok_chord(t).name_c()] for m in motifs for (a, b, t) in m['stuetze']] +
     [[m['id'], 'Reharmonisierung', a, b, t, proc.tok_chord(t).name_c()] for m in motifs for (a, b, t) in (m['reharm'] or [])])
wcsv('morphing_familien', ['id', 'name', 'typ', 'von', 'nach', 'zustaende', 'dauer_takte', 'rhythmus', 'plausibilitaet', 'stufe'],
     [[f['key'], f['name'], f['typ'], f['von_id'], f['nach_id'], ' → '.join(c.name_c() for c in f['chords']), f['dauer_takte'], f['rhythmus'], f['plausibilitaet'], f['stufe']] for f in mfs])
wcsv('morphing_schritte', ['familie', 'schritt', 'von', 'nach', 'gehaltene_toene', 'bewegte_stimmen', 'endende', 'einsetzende', 'summe_ht', 'max_ht', 'gemeinsame_tonklassen'],
     [[f['key'], i + 1, s['von'], s['nach'], ','.join(map(str, s['gehaltene_toene'])), ' '.join(f'{a}>{b}({d:+d})' for a, b, d in s['bewegte_stimmen']),
       ','.join(map(str, s['endende_stimmen'])), ','.join(map(str, s['einsetzende_stimmen'])), s['summe_ht'], s['max_ht'], ','.join(map(str, s['gemeinsame_tonklassen']))]
      for f in mfs for i, s in enumerate(f['schritte'])])
wcsv('modell_nachbarn', ['modell', 'nachbar', 'pivot_von', 'pivot_nach', 'stimmfuehrungsdistanz', 'gemeinsame_toene', 'xy_abstand', 'empfehlung'],
     [[m['id'], n['id'], n['pivot_von'], n['pivot_nach'], n['stimmfuehrungsdistanz'], n['gemeinsame_toene'], n['xy_abstand'], n['empfehlung']] for m in models for n in m['nachbarn']])
wcsv('xy_regionen', ['id', 'name', 'x', 'y', 'ausdruck'], [[k, v[0], v[1], v[2], v[3]] for k, v in data_harm.REGIONS.items()])
wcsv('unruhe_operatoren', ['id', 'name', 'band_von', 'band_bis', 'stufe', 'regel', 'x_regel', 'y_regel', 'vorbild'],
     [[u['id'], u['name'], u['band'][0], u['band'][1], u['stufe'], u['regel'], u['x_regel'], u['y_regel'], u['vorbild']] for u in data_tex.UNRUHE])
wcsv('texturprofile', ['profil', 'name', 'rolle', 'ein_von', 'ein_voll', 'aus_von', 'aus_weg', 'max_dichte'],
     [[k, v[0], role, p['ein'][0], p['ein'][1], p.get('aus', ('', ''))[0], p.get('aus', ('', ''))[1], p['max']] for k, v in data_tex.PROFILE.items() for role, p in v[2].items()])

# ------------------------------------------------------------------ MIDI
TPQ = 480


def safe(s):
    s = s.replace('ä', 'ae').replace('ö', 'oe').replace('ü', 'ue').replace('Ä', 'Ae').replace('Ö', 'Oe').replace('Ü', 'Ue').replace('ß', 'ss')
    s = s.replace('→', '-').replace('♭', 'b').replace('♯', 's')
    s = re.sub(r'[^A-Za-z0-9 ._-]', '', s).strip().replace(' ', '_')
    return re.sub('_+', '_', s)


def write_mid(path, tracks, bpm=72):
    mf = mido.MidiFile(ticks_per_beat=TPQ)
    tempo = mido.MidiTrack()
    tempo.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(bpm), time=0))
    tempo.append(mido.MetaMessage('time_signature', numerator=4, denominator=4, time=0))
    mf.tracks.append(tempo)
    for name, ch, notes in tracks:
        tr = mido.MidiTrack()
        tr.append(mido.MetaMessage('track_name', name=safe(name), time=0))
        ev = []
        for (pitch, start, dur, vel) in notes:
            ev.append((int(start), 1, pitch, vel))
            ev.append((int(start + dur), 0, pitch, 0))
        ev.sort(key=lambda e: (e[0], e[1]))
        t = 0
        for (tick, on, pitch, vel) in ev:
            tr.append(mido.Message('note_on' if on else 'note_off', channel=ch, note=max(0, min(127, pitch)), velocity=vel, time=tick - t))
            t = tick
        mf.tracks.append(tr)
    mf.save(path)


for m in models:
    bass, upper = [], []
    t = 0
    for rep in range(2):
        for c, v in zip(m['chords'], m['voicings']):
            d = c.beats * TPQ
            if not m['pedal']:
                bass.append((REF + v['bass'], t, d - 10, 70))
            if not m['additiv']:
                for p in v['ober']:
                    upper.append((REF + p, t, d - 10, 62))
            t += d
    total = t
    if m['pedal']:
        per = sum(c.beats for c in m['chords']) * TPQ
        for rep in range(2):
            for p in m['pedal_pitches']:
                bass.append((REF + p, rep * per, per - 10, 66))
    if m['additiv']:
        per = sum(c.beats for c in m['chords']) * TPQ
        for rep in range(2):
            for (p, s, d) in m['additiv']:
                upper.append((REF + p, rep * per + s * TPQ, d * TPQ - 10, 62))
    write_mid(f'{MID}/harmonik/{m["id"]}_{safe(m["name"])}.mid', [('Langer Bass / Pedal', 0, bass), ('Lange Flaeche', 1, upper)])

for mo in motifs:
    step = TPQ // 4 if mo['raster'] == 16 else TPQ // 3
    mel = [(REF + 24 + p, o * step, d * step - 5, 84) for (p, o, d) in mo['noten']]
    acc = []
    prev = None
    for (a, b, tok) in mo['stuetze']:
        c = proc.tok_chord(tok)
        up = gen_upper(c, 4, prev, target=10)
        prev = up
        for p in up:
            acc.append((REF + p, a * step, b * step - 5, 56))
        acc.append((REF - 12 + c.bass_pc, a * step, b * step - 5, 60))
    tracks = [('Hauptmelodie', 0, mel), ('Stuetzakkorde', 1, acc)]
    off = mo['laenge_schritte'] * step + TPQ * 4
    for k, e in mo['endungen'].items():
        tracks.append((f'Endung {k}', 2, [(REF + 24 + p, off + o * step, d * step - 5, 84) for (p, o, d) in e['volle_noten']]))
        off += mo['laenge_schritte'] * step + TPQ * 4
    write_mid(f'{MID}/motive/{mo["id"]}_{safe(mo["name"])}.mid', tracks, bpm=84)

DRUM = {'DR:tief': 41, 'DR:fell': 45, 'DR:mittel': 47, 'DR:hoch': 50, 'DR:metall': 56}
DEMO = dict(bass=-12, ober=[0, 3, 7, 12])
def fpitch(fn):
    b, o = DEMO['bass'], DEMO['ober']
    return {'B': [b], 'B+12': [b + 12], 'B-12': [b - 12], 'Q': [b + 7], 'T': [b + 15], 'P': [b], 'NX': [b + 2],
            'A1': [o[0]], 'A2': [o[1]], 'A3': [o[2]], 'A4': [o[3]], 'A5': [o[3] + 3], 'A6': [o[3] + 7], 'A*': [o[-1]],
            'V': o, 'V-': o[:-1]}.get(fn, [b])
for r in rhythms:
    step = TPQ // 4 if r['raster'] == 16 else TPQ // 3
    tracks = []
    reps_total = r['periode'] * max(1, (64 // r['periode']) + 1)
    for li, (role, evs) in enumerate(r['lanes'].items()):
        per = r['lane_perioden'].get(role, r['periode'])
        notes = []
        for rep in range(reps_total // per):
            for (a, b, c, d) in evs:
                st = (rep * per + a) * step
                if role == 'Drums':
                    notes.append((DRUM[d], st, max(30, b * step - 10), c))
                else:
                    for p in fpitch(d):
                        notes.append((REF + p, st, b * step - 10, c))
        tracks.append((role, 9 if role == 'Drums' else li, notes))
    write_mid(f'{MID}/rhythmen/{r["id"]}_{safe(r["name"])}.mid', tracks, bpm=84)

for f in mfs:
    bass, up = [], []
    t = 0
    for c, v in zip(f['chords'], f['voicings']):
        d = c.beats * TPQ
        bass.append((REF + v['bass'], t, d - 10, 66))
        for p in v['ober']:
            up.append((REF + p, t, d - 10, 62))
        t += d
    write_mid(f'{MID}/morphing/{f["key"]}_{safe(f["name"])}.mid', [('Bass', 0, bass), ('Flaeche', 1, up)])

# ------------------------------------------------------------------ Abbildung XY
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
COL = {'diatonisch': '#2f7d4f', 'modal': '#3b5ba5', 'chromatisch-mediantisch': '#9b4fb0', 'chromatisch-dissonant': '#b23a3a', 'hybrid': '#c08a1e'}
fig, ax = plt.subplots(figsize=(12, 11.6), dpi=130)
import numpy as np
gx = np.linspace(0, 1, 101)
G = np.zeros((101, 101))
for i, Y in enumerate(gx):
    for j, X in enumerate(gx):
        G[i, j] = max(math.exp(-((m['x'] - X) ** 2 + (m['y'] - Y) ** 2) / (2 * m['sigma'] ** 2)) for m in models)
ax.imshow(G, origin='lower', extent=(0, 1, 0, 1), cmap='Greys', alpha=0.18, vmin=0, vmax=1)
for k, (nm, rx, ry, _) in data_harm.REGIONS.items():
    ax.text(rx, ry + 0.035, nm, ha='center', va='center', fontsize=9, color='#555', style='italic', alpha=0.9)
for m in models:
    ax.scatter(m['x'], m['y'], s=60, color=COL[m['system']], edgecolor='white', linewidth=0.8, zorder=3)
    ax.text(m['x'] + 0.008, m['y'] - 0.012, m['id'], fontsize=7, zorder=4)
for s, c in COL.items():
    ax.scatter([], [], color=c, label=s)
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.06), ncol=5, fontsize=9, frameon=False)
ax.set_xlim(-0.02, 1.02); ax.set_ylim(-0.02, 1.02)
ax.set_xlabel('X – Färbung (dunkel → hell)'); ax.set_ylabel('Y – Intensität (ruhig → dramatisch)')
ax.set_title('STROMSCORE · Stilprofil „Shore / Mittelerde“ · Phase 2 · 80 harmonische Modelle')
ax.grid(alpha=0.15)
fig.tight_layout()
fig.savefig(f'{ABB}/xy_feld.png')

# ------------------------------------------------------------------ Ergebnis für Dokumente
import pickle
pickle.dump(dict(models=models, rhythms=rhythms, motifs=motifs, mfs=mfs, ladders=ladders, rmorphs=rmorphs, regular=regular,
                 xy=xy, sims=sims, issues=harm.ISSUES, uex=UEX, ops=OPS, hkey=hkey, rkey=rkey, mkey=mkey),
            open(_os.path.join(BASE, 'state.pkl'), 'wb'))
print('Issues:', Counter(i[0] for i in harm.ISSUES))
for i in harm.ISSUES:
    print(i)
print({k: v for k, v in xy.items() if k not in ('raster5x5', 'schwach_abgedeckt')})
print('schwach:', xy['schwach_abgedeckt'][:30], len(xy['schwach_abgedeckt']))
print('regular', len(regular))
