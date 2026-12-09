"""Aus vorhandenen Prozessoraufzeichnungen Vergleichstabellen und SMF-Hördateien bilden.

Keine Engine-Ausführung, keine Änderung von Noten, Gate oder CC. Die einzige
Zeitumrechnung ist 48-kHz-Sampleposition -> 960-PPQ-SMF bei 100 BPM.
"""
from pathlib import Path
import collections, csv, gzip, hashlib, io, json, struct, zipfile

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'Source').is_dir())
HERE = ROOT / 'docs/development/5.0/refinement-i'
BEFORE = ROOT / 'docs/research/orchestral-intelligence/measurements'
AFTER = HERE / 'validation/production-final'
NAMES = ['Neutral', 'John Barry', 'John Williams', 'Bernard Herrmann',
         'John Carpenter', 'Dark Synth', 'Ennio Morricone', 'Pop/Rock',
         'Jerry Goldsmith', 'Howard Shore', 'CUSTOM', 'Cinematic Americana']


def rows(path):
    with gzip.open(path / 'events.csv.gz', 'rt') as f:
        return [tuple(map(int, (x['sample'], x['status'], x['note'], x['value'])))
                for x in csv.DictReader(f)]


def vlq(n):
    assert 0 <= n < (1 << 28)
    data = [n & 127]
    while n >> 7:
        n >>= 7
        data.append((n & 127) | 128)
    return bytes(reversed(data))


def midi(data):
    # Type 0 retains the original event order even between different channels.
    body = bytearray(b'\x00\xff\x51\x03\x09\x27\xc0'  # 600000 us / quarter
                     b'\x00\xff\x58\x04\x04\x02\x18\x08')
    previous = 0
    expected = []
    for sample, status, note, value in data:
        tick = (sample + 15) // 30
        body.extend(vlq(tick - previous) + bytes((status, note, value)))
        expected.append((tick, status, note, value))
        previous = tick
    body.extend(b'\x00\xff\x2f\x00')
    result = struct.pack('>4sIHHH4sI', b'MThd', 6, 0, 1, 960, b'MTrk', len(body)) + body
    # Independent mido parser verifies every ordered event, tempo and PPQ.
    import mido
    parsed = mido.MidiFile(file=io.BytesIO(result))
    assert parsed.type == 0 and parsed.ticks_per_beat == 960
    found, at = [], 0
    for message in parsed.tracks[0]:
        at += message.time
        if not message.is_meta:
            found.append((at, *message.bytes()))
    assert found == expected
    return result


def main():
    result = json.loads((AFTER / 'RESULTS.json').read_text())
    controls, order_only = [], []
    for case in result:
        name = case['case']
        left, right = rows(BEFORE / name), rows(AFTER / name)
        def group(data, by_key=False):
            groups = collections.defaultdict(list)
            for x in data:
                if (x[1] & 240) in (128, 144):
                    groups[(x[1] % 16, x[2]) if by_key else x[1] % 16].append(x)
            return dict(groups)
        ordered_channels = group(left) == group(right)
        ordered_keys = group(left, True) == group(right, True)
        if case['note_multiset_equal'] and not case['note_sequence_equal']:
            order_only.append(dict(case=name, same_order_on_each_channel=ordered_channels,
                                   same_order_on_each_physical_key=ordered_keys))
        controls.append(dict(case=name, notes_exact_on_each_channel=ordered_channels,
                             notes_exact_on_each_physical_key=ordered_keys))
    assert all(x['same_order_on_each_physical_key'] for x in order_only)
    (AFTER / 'ORDER_CONTROLS.json').write_text(json.dumps({
        'cases': controls, 'simultaneous_order_only': order_only}, indent=2) + '\n')
    table = [['Stil', 'Fälle', 'Kompletter MIDI/CC-Strom exakt', 'Noten je Kanal exakt',
              'Notenereignisse zeit-/ton-/velocitygleich', 'Null-Gates vorher', 'Null-Gates nachher']]
    for style, name in enumerate(NAMES):
        group = [r for r in result if r['style'] == style]
        control = {c['case']: c for c in controls}
        table.append([name, len(group), sum(c['byte_equal'] for c in group),
                      sum(control[c['case']]['notes_exact_on_each_channel'] for c in group),
                      sum(c['note_multiset_equal'] for c in group),
                      sum(len(c['before_zero_gates']) for c in group),
                      sum(len(c['after_zero_gates']) for c in group)])
    with (HERE / 'validation/PROFILE_COMPARISON.csv').open('w') as f:
        csv.writer(f).writerows(table)
    picks = [
        ('01_Barry_RISS', 's1-p1-z1-seed23-b32-j0'),
        ('02_Neutral_RISS', 's0-p3-z1-seed23-b32-j0'),
        ('03_Neutral_Long_CC_Piano', 's0-p2-z0.5-seed23-b256-j0'),
        ('04_Herrmann_LowBrass', 's3-p6-z0-seed23-b64-j0'),
        ('05_Neutral_Gegenstimme', 's0-p8-z0.5-seed23-b64-j0'),
        ('06_DarkSynth_Quellgate', 's5-p6-z0-seed23-b64-j0'),
        ('07_Americana_Uebergabe', 's11-p6-z0.5-seed23-b64-j0'),
    ]
    dest = HERE / 'listening'
    dest.mkdir(exist_ok=True)
    manifest = []
    for label, name in picks:
        for variant, folder in [('A_97f5f0f', BEFORE), ('B_58791c6', AFTER)]:
            data = rows(folder / name)
            output = dest / f'{label}_{variant}.mid'
            output.write_bytes(midi(data))
            manifest.append(dict(file=output.name, case=name, events=len(data),
                                 sha256=hashlib.sha256(output.read_bytes()).hexdigest(),
                                 source_csv_sha256=hashlib.sha256(gzip.open(folder / name / 'events.csv.gz', 'rb').read()).hexdigest(),
                                 quantization_max_samples=max(abs(x[0] - ((x[0] + 15) // 30) * 30) for x in data)))
    (dest / 'MANIFEST.json').write_text(json.dumps(manifest, indent=2) + '\n')
    with zipfile.ZipFile(HERE / 'REFINEMENT_I_MIDI_AB.zip', 'w', zipfile.ZIP_DEFLATED) as z:
        for file in sorted(dest.glob('*')):
            z.write(file, file.name)
    with zipfile.ZipFile(HERE / 'REFINEMENT_I_MIDI_AB.zip') as z:
        assert z.testzip() is None
    print('393 comparisons; simultaneous-order-only:', len(order_only),
          '; verified SMFs:', len(manifest))
    for line in table:
        print(' | '.join(map(str, line)))


if __name__ == '__main__':
    main()
