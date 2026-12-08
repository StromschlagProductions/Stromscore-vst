"""Mutationstest der unabhängigen Exportprüfung.

Kopiert das fertige Paket in ein temporäres Verzeichnis, baut je Durchlauf GENAU EINEN absichtlichen Fehler ein
und prüft, ob `pruefe_export.py` ihn erkennt (Rückgabecode 1 und ein passender Befund).
Ergebnis: 11c_Mutationstest.md im Paket. Rückgabecode 1, wenn eine Mutation unentdeckt bleibt.
Aufruf: python3 mutationstest.py [Paketpfad]
"""
import json, os, shutil, subprocess, sys, tempfile, glob, csv
import mido

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out', 'STROMSCORE_AMERICANA')
CHECK = os.path.join(HERE, 'pruefe_export.py')


def jload(root, name):
    return json.load(open(os.path.join(root, 'daten', name + '.json'), encoding='utf-8'))


def jsave(root, name, d):
    json.dump(d, open(os.path.join(root, 'daten', name + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def midi_notes(path):
    mf = mido.MidiFile(path)
    out = []
    for ti, tr in enumerate(mf.tracks):
        t, act = 0, {}
        for m in tr:
            t += m.time
            if m.type == 'note_on' and m.velocity > 0:
                act[(m.channel, m.note)] = (t, m.velocity)
            elif m.type in ('note_off', 'note_on') and (m.channel, m.note) in act:
                a, v = act.pop((m.channel, m.note))
                out.append((ti, m.channel, m.note, a, t, v))
    return mf, out


def midi_rewrite(path, fn):
    """fn(liste von (track, kanal, note, start, ende, vel)) -> neue Liste; schreibt die Datei neu."""
    mf, ns = midi_notes(path)
    ns = fn(ns)
    for ti, tr in enumerate(mf.tracks):
        metas = [m for m in tr if m.is_meta and m.type != 'end_of_track']
        ev = sorted([(a, 1, c, p, v) for (t, c, p, a, e, v) in ns if t == ti] + [(e, 0, c, p, 0) for (t, c, p, a, e, v) in ns if t == ti],
                    key=lambda x: (x[0], x[1]))
        nt, last = mido.MidiTrack(metas), 0
        for (tt, on, c, p, v) in ev:
            nt.append(mido.Message('note_on' if on else 'note_off', channel=c, note=p, velocity=v, time=tt - last))
            last = tt
        mf.tracks[ti] = nt
    mf.save(path)


# ------------------------------------------------------------------ Mutationen
def m_tonmenge(r):
    d = jload(r, 'harmonische_modelle'); d['modelle'][5]['akkorde'][1]['tonklassen'] = [0, 1, 6]; jsave(r, 'harmonische_modelle', d)


def m_o7_oe7(r):
    d = jload(r, 'harmonische_modelle')
    for m in d['modelle']:
        for c in m['akkorde']:
            if c['qualitaet'] == 'o7':
                c['qualitaet'] = 'ø7'; jsave(r, 'harmonische_modelle', d); return


def m_bass(r):
    d = jload(r, 'harmonische_modelle'); d['modelle'][10]['akkorde'][0]['voicing_bass'] += 2; jsave(r, 'harmonische_modelle', d)


def m_dauer(r):
    d = jload(r, 'harmonische_modelle'); d['modelle'][20]['akkorde'][1]['dauer_viertel'] += 1; jsave(r, 'harmonische_modelle', d)


def m_id(r):
    d = jload(r, 'rhythmische_modelle'); d['modelle'][3]['id'] = d['modelle'][2]['id']; jsave(r, 'rhythmische_modelle', d)


def m_verweis(r):
    d = jload(r, 'harmonische_modelle'); d['modelle'][7]['rhythmen'].append('R99'); jsave(r, 'harmonische_modelle', d)


def m_motiv(r):
    d = jload(r, 'motive'); n = d['motive'][0]['noten'][0]; n['offset'] += 1; jsave(r, 'motive', d)


def m_gemeinsam(r):
    d = jload(r, 'morphing'); d['familien'][0]['schritte'][0]['gehaltene_toene'].append(6); jsave(r, 'morphing', d)


def m_csv(r):
    p = os.path.join(r, 'daten', 'harmonische_akkorde.csv')
    rows = list(csv.reader(open(p, encoding='utf-8-sig'), delimiter=';'))
    rows[3][-2] = str(int(rows[3][-2]) + 1) if rows[3][-2].lstrip('-').isdigit() else rows[3][-2] + 'X'
    csv.writer(open(p, 'w', encoding='utf-8-sig', newline=''), delimiter=';').writerows(rows)


def m_periode(r):
    d = jload(r, 'rhythmische_modelle'); d['modelle'][0]['periode_schritte'] += 3; jsave(r, 'rhythmische_modelle', d)


def m_xy(r):
    d = jload(r, 'harmonische_modelle'); d['modelle'][0]['x'] = 0.95; d['modelle'][0]['y'] = 0.95; jsave(r, 'harmonische_modelle', d)


def m_midi_overlap(r):
    p = sorted(glob.glob(os.path.join(r, 'midi', 'harmonik', '*.mid')))[0]
    midi_rewrite(p, lambda ns: ns + [(ns[0][0], ns[0][1], ns[0][2], ns[0][3] + 10, ns[0][3] + 200, 40)])


def m_midi_haltton(r):
    f = jload(r, 'morphing')['familien'][0]
    t = f['zustaende'][0]['dauer_viertel'] * 480
    p = os.path.join(r, 'midi', 'morphing', f['midi']['datei'])
    ch = f['midi']['kanal_zustaende'] - 1

    def cut(ns):
        out = []
        for (tr, c, n, a, e, v) in ns:
            if c == ch and a < t < e:
                out += [(tr, c, n, a, t - 10, v), (tr, c, n, t, e, v)]
            else:
                out.append((tr, c, n, a, e, v))
        return out
    midi_rewrite(p, cut)


def m_ab(r):
    s = jload(r, 'szenen')['szenen']
    b = next(x for x in s if x['datei_b'])
    p = os.path.join(r, 'midi', 'szenen', b['datei_b'])
    midi_rewrite(p, lambda ns: [(t, c, n, a + 120 if i == 3 else a, e + 120 if i == 3 else e, v) for i, (t, c, n, a, e, v) in enumerate(ns)])


def m_extra_datei(r):
    src = sorted(glob.glob(os.path.join(r, 'midi', 'szenen', '*.mid')))[0]
    shutil.copy(src, os.path.join(r, 'midi', 'szenen', 'Szene_unbekannt.mid'))


def m_fehlende_datei(r):
    os.remove(sorted(glob.glob(os.path.join(r, 'midi', 'morphing', '*.mid')))[2])


def m_rhythmuszwilling(r):
    d = jload(r, 'unruhe'); tw = d['rhythmische_zwillinge'][0]
    role = next(iter(tw['spuren'])); tw['spuren'][role][0]['einsatz'] += 3; jsave(r, 'unruhe', d)


def m_textbehauptung(r):
    d = jload(r, 'morphing'); d['familien'][0]['kommentar'] = 'F♯ bleibt liegen, B♭ → D♭.'; jsave(r, 'morphing', d)


def m_bedroht(r):
    b = jload(r, 'unruhe')['bedrohte_varianten'][0]
    p = os.path.join(r, 'midi', 'bedrohte_varianten', b['datei_b'])
    midi_rewrite(p, lambda ns: ns[:-3])


def m_zwilling(r):
    d = jload(r, 'harmonische_modelle')
    m = next(x for x in d['modelle'] if x['zwillinge'])
    m['zwillinge']['leicht'][0]['voicing_bass'] += 1
    jsave(r, 'harmonische_modelle', d)


MUT = [('Tonmenge eines Akkords verändert', m_tonmenge), ('vollvermindert als halbvermindert ausgegeben', m_o7_oe7),
       ('Voicing-Bass verschoben', m_bass), ('Akkorddauer verlängert (Lücke/Überhang)', m_dauer), ('doppelte Rhythmus-ID', m_id),
       ('ungültiger Querverweis (R99)', m_verweis), ('Motivton verschoben', m_motiv), ('falscher gemeinsamer Ton im Morph-Schritt', m_gemeinsam),
       ('CSV weicht von JSON ab', m_csv), ('Rhythmusperiode verändert', m_periode), ('XY-Koordinate passt nicht zur Region', m_xy),
       ('überlappender Anschlag im MIDI', m_midi_overlap), ('gemeinsamer Ton im Morph-MIDI neu angeschlagen', m_midi_haltton),
       ('A/B-Szene mit verschobenem Einsatz', m_ab), ('MIDI-Datei ohne Verzeichniseintrag', m_extra_datei),
       ('fehlende Morph-MIDI-Datei', m_fehlende_datei), ('rhythmischer Zwilling um 3 Schritte verschoben', m_rhythmuszwilling),
       ('falsche Textbehauptung über Töne', m_textbehauptung), ('bedrohte Variante mit fehlenden Anschlägen', m_bedroht),
       ('Zwilling verändert den Bass', m_zwilling)]


def main():
    rows, missed = [], 0
    for name, fn in MUT:
        tmp = tempfile.mkdtemp()
        root = os.path.join(tmp, 'pkg')
        shutil.copytree(PKG, root)
        fn(root)
        res = subprocess.run([sys.executable, CHECK, root], capture_output=True, text=True)
        lines = res.stdout.strip().splitlines()
        found = res.returncode == 1 and bool(lines) and lines[0].startswith('Befunde: ') and lines[0] != 'Befunde: 0'
        if res.returncode not in (0, 1) or (res.returncode == 1 and not found):
            lines = ['', 'Prüfskript abgebrochen: ' + (res.stderr.strip().splitlines() or ['?'])[-1]]
        missed += not found
        rows.append((name, 'erkannt' if found else '**NICHT erkannt**', lines[1] if len(lines) > 1 else '–'))
        shutil.rmtree(tmp)
    L = ['# 11c · Mutationstest der Exportprüfung', '',
         'Je Durchlauf wird genau ein absichtlicher Fehler in eine Kopie des Pakets eingebaut und `pruefe_export.py` darauf angesetzt '
         '(Skript `werkzeuge/mutationstest.py`).', '',
         f'**Ergebnis: {len(MUT) - missed} von {len(MUT)} Mutationen erkannt.**', '',
         '| Mutation | Ergebnis | erster Befund der Prüfung |', '|---|---|---|'] + [f'| {a} | {b} | {c.replace("|", "/")} |' for a, b, c in rows]
    open(os.path.join(PKG, '11c_Mutationstest.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print(f'{len(MUT) - missed}/{len(MUT)} erkannt')
    for r in rows:
        print(' ', r[1], '·', r[0], '·', r[2][:110])
    sys.exit(1 if missed else 0)


if __name__ == '__main__':
    main()
