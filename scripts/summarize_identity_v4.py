"""Summarize Auftrag 02 evidence; compile only the offline selection probe.

Run after audit_identity_v4.py. --selection-csv reuses a raw probe run.
No product files or parameters are modified.
"""
from pathlib import Path
import argparse
import collections
import csv
import itertools
import json
import statistics
import struct
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/development/4.0/auftrag02'
NAMES = ['Neutral', 'John Barry', 'Bernard Herrmann', 'John Williams',
         'Ennio Morricone', 'Dark Synth', 'Jerry Goldsmith', '80s Pop-Rock']


def write(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')


def selection(path):
    groups = collections.defaultdict(list)
    with path.open() as stream:
        for row in csv.reader(stream):
            style, variety, variation = int(row[0]), float(row[1]), int(row[2])
            groups[style, variety].append((variation, list(map(int, row[3:]))))
    assert sum(map(len, groups.values())) == 48000
    result = []
    for (style, variety), rows in groups.items():
        first = [r for v, r in rows if v == 1]
        assert len(first) == 125
        counts = {tuple(r[:3]): r[3] for r in first}
        assert all(counts[tuple(r[:3])] == r[3] for v, r in rows)
        by_variation = {v: sorted({i for vv, r in rows if vv == v for i in r[4:]})
                        for v in range(1, 17)}
        result.append(dict(style=style, name=NAMES[style], variety=variety,
                           candidate_min=min(counts.values()),
                           candidate_median=statistics.median(counts.values()),
                           candidate_max=max(counts.values()),
                           singleton_grid_points=sum(n == 1 for n in counts.values()),
                           grid=[dict(x=x/4, y=y/4, z=z/4, candidates=n)
                                 for (x, y, z), n in counts.items()],
                           selected_ids_by_variation=by_variation,
                           selected_union_ids=sorted({i for ids in by_variation.values() for i in ids})))
    write('SELECTION_SUMMARY.json', result)
    return result


def variation():
    rows = json.loads((OUT / 'VARIATION_MATRIX.json').read_text())
    assert len(rows) == 384
    result = []
    for style, variety in itertools.product(range(8), (.1, .5, 1.)):
        group = [r for r in rows if r['style'] == style and r['variety'] == variety]
        sets = [set(r['harmony_ids']) for r in group]
        overlap = [len(a & b) / len(a | b) for a, b in itertools.combinations(sets, 2)]
        result.append(dict(style=style, name=NAMES[style], variety=variety,
                           harmony_union_ids=sorted(set.union(*sets)),
                           one_variation_min=min(map(len, sets)),
                           one_variation_median=statistics.median(map(len, sets)),
                           one_variation_max=max(map(len, sets)),
                           mean_pairwise_id_jaccard=statistics.mean(overlap),
                           median_id_changes=statistics.median(r['harmony_changes'] for r in group),
                           unique_midi_hashes=len({r['hash'] for r in group}),
                           sequence_union_ids=sorted({i for r in group for i in r['sequence_ids']})))
    write('VARIATION_SUMMARY.json', result)
    return result


def vlq(n):
    assert n >= 0
    a = [n & 127]
    while n >> 7:
        n >>= 7
        a.insert(0, 128 | (n & 127))
    return bytes(a)


def midi(path, notes):
    # Default channels are 1..9; preserve actual ordered note and controller events.
    # At 100 BPM / 48 kHz one tick is exactly 30 samples. No musical quantization.
    events = [(0, b'\xff\x51\x03' + (600000).to_bytes(3, 'big')),
              (0, b'\xff\x58\x04\x04\x02\x18\x08')]
    for sample, output, pitch, velocity, kind in notes:
        assert sample % 30 == 0
        status = (0xb0 if kind else (0x90 if velocity else 0x80)) | output
        events.append((sample // 30, bytes((status, pitch, velocity))))
    data = b''
    previous = 0
    for tick, event in events:
        data += vlq(tick - previous) + event
        previous = tick
    data += b'\x00\xff\x2f\x00'
    path.write_bytes(b'MThd' + struct.pack('>IHHH', 6, 0, 1, 960) +
                     b'MTrk' + struct.pack('>I', len(data)) + data)


def dark():
    result = []
    for number in (1, 2, 3):
        ds, notes, reasons, admissions = [], [], [], []
        for line in (OUT / f'DARK_SYNTH_PATH_{number}.csv').read_text().splitlines():
            tag, *fields = line.split(',')
            if tag == 'D':
                ds.append([float(x) if i in (1, 2, 3) else int(x) for i, x in enumerate(fields)])
            elif tag == 'N':
                notes.append(tuple(map(int, fields)))
            elif tag == 'R':
                reasons.append(list(map(int, fields)))
            elif tag == 'Q':
                admissions.append(list(map(int, fields)))
        assert reasons and admissions
        bass_releases = [r for r in reasons if r[1] == 3]
        assert all((r[0] - r[4]) % r[5] == 0 for r in bass_releases if r[3] == 1)
        changes = []
        for a, b in zip(ds, ds[1:]):
            if a[15] != b[15]:
                changes.append(dict(bar=b[0]/115200, xyz=b[1:4],
                                    previous_id=a[15], next_id=b[15],
                                    harmony_ids=[a[5], b[5]], chord_indices=[a[6], b[6]],
                                    origins=[a[16], b[16]], cycles=[a[17], b[17]],
                                    bass_eligibility=[a[25], b[25]]))
        active = {}
        intervals = []
        for at, output, note, velocity, kind in notes:
            if kind:
                continue
            key = output, note
            if velocity:
                assert key not in active, (number, key, at, 'unreleased same-output pitch')
                active[key] = at
            else:
                assert key in active, (number, key, at, 'note-off without note-on')
                begin = active.pop(key)
                intervals.append(dict(begin=begin/115200, end=at/115200,
                                      output=output, note=note, quarters=(at-begin)/28800))
        assert not active, (number, 'stop did not release all observed notes')
        midi(OUT / f'DARK_SYNTH_PATH_{number}.mid', notes)
        result.append(dict(path=number,
                           onsets_by_output=dict(collections.Counter(n[1] for n in notes if n[4] == 0 and n[3] > 0)),
                           bass_source_id_changes=len(changes),
                           harmony_id_changes=sum(a[5] != b[5] for a, b in zip(ds, ds[1:])),
                           bass_eligibility_changes=sum(a[25] != b[25] for a, b in zip(ds, ds[1:])),
                           bass_release_causes=dict(collections.Counter(r[3] for r in bass_releases)),
                           bass_releases_inside_cycle=[r for r in bass_releases if (r[0]-r[4]) % r[5]],
                           bass_admissions=[r for r in admissions if r[1] == 3],
                           changes=changes,
                           bass_intervals=[i for i in intervals if i['output'] in (2, 3)]))
    write('TEXTURE_SUMMARY.json', result)
    return result


def main():
    assert subprocess.check_output(['git', 'rev-parse', '5a17f8f:Source'], cwd=ROOT) == subprocess.check_output(['git', 'rev-parse', 'HEAD:Source'], cwd=ROOT)
    assert not subprocess.check_output(['git', 'diff', 'HEAD', '--', 'Source'], cwd=ROOT)
    parser = argparse.ArgumentParser()
    parser.add_argument('--selection-csv', type=Path)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as directory:
        path = args.selection_csv
        if path is None:
            binary = Path(directory) / 'selection'
            subprocess.run(['c++', '-std=c++17', '-O2', '-I', str(ROOT/'Source'),
                            str(ROOT/'tools/diagnostics/selection_coverage.cpp'), '-o', str(binary)], check=True)
            path = Path(directory) / 'selection.csv'
            with path.open('w') as stream:
                subprocess.run([str(binary)], stdout=stream, check=True)
        selection(path)
    variation()
    dark()
    print('48,000 selection rows, 384 renders, 3 texture traces summarized; note ownership closed at stop.')


if __name__ == '__main__':
    main()
