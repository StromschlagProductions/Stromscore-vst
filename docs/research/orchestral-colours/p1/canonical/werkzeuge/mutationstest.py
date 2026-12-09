"""Mutationstest: verändert eine Kopie des Exports absichtlich und verlangt, dass pruefe_export.py jede
Veränderung erkennt (Exitcode 1 UND „Befunde: n“ mit n > 0). Aufruf: python3 mutationstest.py <paket> [<repository>]"""
import csv, json, os, re, shutil, struct, subprocess, sys, tempfile

SRC = sys.argv[1]
REPO = sys.argv[2] if len(sys.argv) > 2 else ''
HIER = os.path.dirname(os.path.abspath(__file__))
PRUEFER = os.path.join(HIER, 'pruefe_export.py')


def lies_csv(p):
    rows = list(csv.DictReader(open(f'{p}/daten/studien_noten.csv', encoding='utf-8'), delimiter=';'))
    return rows


def schreibe_csv(p, rows):
    with open(f'{p}/daten/studien_noten.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter=';')
        w.writeheader()
        w.writerows(rows)


def vlq(n):
    b = [n & 0x7F]
    n >>= 7
    while n:
        b.append((n & 0x7F) | 0x80)
        n >>= 7
    return bytes(reversed(b))


def midi_aus_csv(p, studie):
    """Schreibt die MIDI-Datei einer Studie konsistent aus der (mutierten) CSV neu."""
    st = next(s for s in json.load(open(f'{p}/daten/studien.json'))['studien'] if s['id'] == studie)
    rows = [r for r in lies_csv(p) if r['studie'] == studie]
    by = {}
    for r in rows:
        by.setdefault(int(r['kanal']), []).append(r)
    chunks = []
    for ch, rs in sorted(by.items()):
        ev = []
        for r in rs:
            s, d, pi, v = int(r['start']), int(r['dauer']), int(r['pitch']), int(r['vel'])
            ev.append((s, 1, bytes([0x90 | (ch - 1), pi, v])))
            ev.append((s + d, 0, bytes([0x80 | (ch - 1), pi, 0])))
        ev.sort(key=lambda x: (x[0], x[1]))
        data, last = b'', 0
        for t, _, b in ev:
            data += vlq(t - last) + b
            last = t
        data += b'\x00\xff\x2f\x00'
        chunks.append(b'MTrk' + struct.pack('>I', len(data)) + data)
    open(f'{p}/{st["datei"]}', 'wb').write(b'MThd' + struct.pack('>IHHH', 6, 1, len(chunks), 960) + b''.join(chunks))


def csv_mut(studie, fn):
    def m(p):
        rows = lies_csv(p)
        fn([r for r in rows if r['studie'] == studie], rows)
        schreibe_csv(p, rows)
        midi_aus_csv(p, studie)
        d = json.load(open(f'{p}/daten/studien.json'))
        for s in d['studien']:
            if s['id'] == studie:
                s['notenzahl'] = len([r for r in rows if r['studie'] == studie])
        json.dump(d, open(f'{p}/daten/studien.json', 'w'), ensure_ascii=False)
    return m


def json_mut(datei, fn):
    def m(p):
        d = json.load(open(f'{p}/daten/{datei}', encoding='utf-8'))
        fn(d)
        json.dump(d, open(f'{p}/daten/{datei}', 'w', encoding='utf-8'), ensure_ascii=False)
    return m


def mid_byte(p):
    f = f'{p}/midi/piano/P01_AM-H03_minimal.mid'
    d = bytearray(open(f, 'rb').read())
    i = d.index(bytes([0x9A]))
    d[i + 1] += 1
    open(f, 'wb').write(bytes(d))


def nur_csv_vel(p):
    rows = lies_csv(p)
    rows[10]['vel'] = str(int(rows[10]['vel']) + 1)
    schreibe_csv(p, rows)


def erste(rows, **kw):
    return next(r for r in rows if all(r[k] == v for k, v in kw.items()))


def phase_reset(sel, rows):
    for r in sel:
        if r['spur'] == 'PIANO' and 3840 <= int(r['start']) < 7680:
            r['start'] = str(int(r['start']) - 3840 + 3840 - (int(r['start']) - 3840) % 2400 + 0)
    # erste Note im Takt 2 auf die Takteins ziehen (Phasenrücksetzung)
    k = [r for r in sel if r['spur'] == 'PIANO' and 3840 < int(r['start']) < 4400]
    if k:
        k[0]['start'] = '3840'


def falscher_ton(sel, rows):
    r = erste(sel, spur='PIANO')
    r['pitch'] = str(int(r['pitch']) + 1)


def trompete_lang(sel, rows):
    erste(sel, spur='TRUMPETS')['dauer'] = '960'


def verdopplung(sel, rows):
    t = [r for r in sel if r['spur'] == 'TRUMPETS' and r['start'] == '0']
    for r in t:
        n = dict(r)
        n['spur'], n['kanal'], n['pitch'], n['stimme'] = 'HORNS', '12', str(int(r['pitch']) - 12), '9'
        rows.append(n)


def farbe_weg(sel, rows):
    for r in [r for r in sel if r['spur'] == 'HORNS' and int(r['start']) < 3840 and int(r['pitch']) % 12 == 4]:
        rows.remove(r)


def taste_ueberlappt(sel, rows):
    r = dict(erste(sel, spur='PIANO'))
    r['start'] = str(int(r['start']) + 120)
    rows.append(r)


def grenze(sel, rows):
    r = [r for r in sel if r['spur'] == 'PIANO' and r['akkord'] == 'Cm'][0]
    r['dauer'] = str(int(r['dauer']) + 7680)


def zwilling_gleich(p):
    rows = lies_csv(p)
    a = [r for r in rows if r['studie'] == 'P02a_AM-H19_AB_A_Original']
    rows = [r for r in rows if not (r['studie'] == 'P02a_AM-H19_AB_B_Zwilling' and r['spur'] == 'PIANO')]
    for r in a:
        if r['spur'] == 'PIANO':
            n = dict(r)
            n['studie'] = 'P02a_AM-H19_AB_B_Zwilling'
            rows.append(n)
    schreibe_csv(p, rows)
    midi_aus_csv(p, 'P02a_AM-H19_AB_B_Zwilling')
    d = json.load(open(f'{p}/daten/studien.json'))
    for s in d['studien']:
        if s['id'] == 'P02a_AM-H19_AB_B_Zwilling':
            s['notenzahl'] = len([r for r in rows if r['studie'] == s['id']])
    json.dump(d, open(f'{p}/daten/studien.json', 'w'), ensure_ascii=False)


def kanal(sel, rows):
    r = erste(sel, spur='PIANO')
    r['kanal'] = '12'


def transposition(sel, rows):
    erste(sel, spur='HORNS')['pitch'] = str(int(erste(sel, spur='HORNS')['pitch']) + 12)


def atem_weg(sel, rows):
    for r in sel:
        if r['spur'] == 'LOW BRASS' and r['stimme'] == '1' and r['atem']:
            r['dauer'] = str(int(r['dauer']) + 240)


def lb_dazu(sel, rows):
    r = dict(erste(sel, spur='LF'))
    r['spur'], r['kanal'], r['pitch'] = 'LB', '3', '36'
    rows.append(r)


def antwort_auf_hm(sel, rows):
    for r in sel:
        if r['spur'] == 'PIANO':
            r['start'] = str(int(r['start']) - 4800)


def polychord(sel, rows):
    erste(sel, spur='TRUMPETS')['start'] = '0'


def spannweite(sel, rows):
    r = dict(erste(sel, spur='PIANO', hand='RH'))
    r['pitch'] = str(int(r['pitch']) + 26)
    r['ereignis'] = erste(sel, spur='PIANO', hand='RH')['ereignis']
    rows.append(r)


def hm_minimal(p):
    d = json.load(open(f'{p}/daten/studien.json'))
    s = next(s for s in d['studien'] if s['id'] == 'P01_AM-H03_koordiniert')
    s['variante'] = 'minimal'
    json.dump(d, open(f'{p}/daten/studien.json', 'w'), ensure_ascii=False)


def bericht(p):
    f = f'{p}/06_Konsistenzbericht.md'
    t = open(f, encoding='utf-8').read()
    t = re.sub(r'\| Studien \| (\d+) \|', lambda m: f'| Studien | {int(m.group(1)) + 1} |', t)
    open(f, 'w', encoding='utf-8').write(t)


MUT = [
    ('MIDI-Byte (Tonhöhe) nur in der MIDI', mid_byte, ['CSV','MIDI']),
    ('CSV-Velocity nur in der CSV', nur_csv_vel, ['CSV']),
    ('MIDI-Datei gelöscht', lambda p: os.remove(f'{p}/midi/blech/B05_JW-H56_minimal.mid'), ['Struktur']),
    ('zusätzliche MIDI-Datei', lambda p: shutil.copy(f'{p}/midi/blech/B05_JW-H56_minimal.mid', f'{p}/midi/blech/B05_Kopie.mid'), ['Struktur']),
    ('doppelte Studien-ID', json_mut('studien.json', lambda d: d['studien'].append(dict(d['studien'][0]))), ['Struktur']),
    ('5/8-Phase auf die Takteins zurückgesetzt', csv_mut('P05_AM-H13_minimal_10Takte', phase_reset), ['Periode']),
    ('falscher Klavierton (MIDI und CSV konsistent)', csv_mut('P01_AM-H03_minimal', falscher_ton), ['Harmonik','Auflösung']),
    ('Trompetennote länger als Short-Marcato', csv_mut('B03_HS-H44_minimal', trompete_lang), ['Artikulation']),
    ('vollständiger Akkord in zwei Sektionen', csv_mut('B03_HS-H44_minimal', verdopplung), ['Verdopplung']),
    ('Terz aus dem Hornchoral entfernt', csv_mut('B01_AM-H42_voll_minimal', farbe_weg), ['Farbtöne']),
    ('gleiche Taste überlappt', csv_mut('P04_AM-H18_minimal_LH_Uebernahme', taste_ueberlappt), ['Taste','MIDI']),
    ('Klavierton über Harmoniegrenze ohne Lizenz', csv_mut('P01_AM-H03_minimal', grenze), ['Harmoniegrenze']),
    ('Quellvelocity im Modul verändert', json_mut('piano_module.json', lambda d: d['module'][0]['zellen'][0]['haende']['RH'][2].update(vel=99)), ['Quelltreue']),
    ('UNRUHE-Zwilling identisch mit Original', zwilling_gleich, ['A/B']),
    ('falscher MIDI-Kanal', csv_mut('P03_AM-H06_minimal', kanal), ['Kanal']),
    ('Transposition gebrochen', csv_mut('B07_AM-H70_transponiert_D', transposition), ['Transposition']),
    ('Atem im Low Brass entfernt', csv_mut('B06_HE-H51_minimal', atem_weg), ['Atem']),
    ('LH übernimmt Bass, LB klingt zusätzlich', csv_mut('P02a_AM-H19_minimal', lb_dazu), ['Übernahme']),
    ('Antwort überlappt die Hauptmelodie', csv_mut('P06_AM-H15_koordiniert', antwort_auf_hm), ['Antwort']),
    ('Prüfsumme im Quellenauszug verfälscht', json_mut('quellen_auszug.json', lambda d: d['dateien']['AM_RHY'].update(sha256='0' * 64)), ['Quelle']),
    ('Stilprofil Shore entfernt', json_mut('stilregeln.json', lambda d: d.__setitem__('profile', [x for x in d['profile'] if x['id'] != 8])), ['Stile']),
    ('obere Polychord-Komponente setzt mit der unteren ein', csv_mut('B06_HE-H51_minimal', polychord), ['Polychord']),
    ('RH-Griff über zwei Oktaven', csv_mut('P03_AM-H06_minimal', spannweite), ['Spannweite']),
    ('Minimalvariante mit Hauptmelodie', hm_minimal, ['Variante']),
    ('Zahl im Konsistenzbericht verfälscht', bericht, ['Text']),
    ('Blech-Angriff weicht von der Quelle ab', json_mut('blechsaetze.json', lambda d: d['saetze'][2]['formen']['voll']['TRUMPETS']['angriffe'][1].update(at=840)), ['Quelltreue']),
]

erkannt = 0
for name, fn, kat in MUT:
    tmp = tempfile.mkdtemp()
    p = os.path.join(tmp, 'paket')
    shutil.copytree(SRC, p)
    try:
        fn(p)
    except Exception as e:
        print(f'FEHLER Mutation {name}: {e}')
        continue
    r = subprocess.run([sys.executable, PRUEFER, p] + ([REPO] if REPO else []), capture_output=True, text=True)
    m = re.search(r'Befunde: (\d+)', r.stdout)
    ok = r.returncode == 1 and m and int(m.group(1)) > 0 and any(f'[{k}]' in r.stdout for k in kat)
    erkannt += bool(ok)
    erster = next((z for z in r.stdout.splitlines() if z.startswith('BEFUND') and any(f'[{k}]' in z for k in kat)),
                  next((z for z in r.stdout.splitlines() if z.startswith('BEFUND')), ''))
    print(f'{"ERKANNT" if ok else "NICHT ERKANNT"}: {name} | {erster[:150]}')
    shutil.rmtree(tmp)
print(f'Mutationen erkannt: {erkannt}/{len(MUT)}')
sys.exit(0 if erkannt == len(MUT) else 1)
