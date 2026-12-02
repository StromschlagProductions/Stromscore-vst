"""Targeted offline evidence, actual Generator binaries; no independent music model.
Usage: python scripts/check_expression09.py BASE_PROBE NEW_PROBE OUTPUT_DIRECTORY
Build tools/expression09_probe.cpp once with aa1c7d3:Source, once with current Source.
"""
import collections
import hashlib
import json
from pathlib import Path
import struct
import subprocess
import sys
import zipfile

base, current, directory = sys.argv[1:]
out = Path(directory)
out.mkdir(parents=True, exist_ok=True)

def render(binary, block=512, cc=0, style=5, drive=1, swing=.6, key=0, density=1, held=0):
    return subprocess.check_output([binary, *map(str, (block, cc, style, drive, swing, key, density, held))], stderr=subprocess.DEVNULL)

def rows(data):
    return [tuple(map(int, row.split(','))) for row in data.decode().splitlines()]

def vlq(n):
    result = [n & 127]
    while n >> 7:
        n >>= 7
        result.insert(0, 128 | (n & 127))
    return bytes(result)

def midi(data, destination):
    events = rows(data)
    tracks = []
    conductor = b'\x00\xff\x51\x03' + (600000).to_bytes(3, 'big') + b'\x00\xff\x58\x04\x04\x02\x18\x08\x00\xff\x2f\x00'
    tracks.append(conductor)
    for channel in sorted({e[2] for e in events}):
        content, previous = bytearray(), 0
        for tick, kind, ch, note, velocity in sorted((e for e in events if e[2] == channel), key=lambda e: e[0]):
            status = 0xb0 if kind else 0x90 if velocity else 0x80
            content.extend(vlq(tick - previous) + bytes((status | (channel - 1), note, velocity)))
            previous = tick
        content.extend(vlq(max(0, 153600 - previous)) + b'\xff\x2f\x00')
        tracks.append(bytes(content))
    blob = b'MThd' + struct.pack('>IHHH', 6, 1, len(tracks), 960)
    blob += b''.join(b'MTrk' + struct.pack('>I', len(t)) + t for t in tracks)
    destination.write_bytes(blob)

regression = []
for style in range(8):
    for drive in (0, 1):
        before, after = render(base, style=style, drive=drive), render(current, style=style, drive=drive)
        assert before == after, (style, drive, 'CC-OFF notes changed')
        regression.append(dict(style=style, drive=drive, bars=40, byte_equal=True,
                               sha256=hashlib.sha256(after).hexdigest()))
(out / 'NOTE_REGRESSION.json').write_text(json.dumps(regression, indent=2) + '\n')
old480, old512 = render(base, 480), render(base, 512)
new480, new512 = render(current, 480), render(current, 512)
assert new480 == new512 == old512
missing = list((collections.Counter(rows(old512)) - collections.Counter(rows(old480))).elements())
assert missing == [(134976, 0, 6, 115, 50), (135043, 0, 6, 115, 0)], missing
(out / 'ECHO_REGRESSION.json').write_text(json.dumps(dict(old480_events=len(rows(old480)),
    old512_events=len(rows(old512)), new480_events=len(rows(new480)), new512_events=len(rows(new512)),
    exact_after_fix=True, restored_events=missing), indent=2) + '\n')

examples = []
for name, style, drive, held in [('Neutral_Liegeklang', 0, 0, 1), ('Williams_Phrasen', 3, 0, 1), ('Dark_Synth_Fahrt', 5, 1, 0)]:
    entry = dict(name=name, style=style, bars=40, bpm=100, key='C', swing=.6, cc_range=[0, 127], held=bool(held), versions={})
    for version, binary in [('A_bisher', base), ('B_Ausdruck09', current)]:
        data = render(binary, cc=1, style=style, drive=drive, held=held)
        path = out / f'{name}_{version}.mid'
        midi(data, path)
        performance = rows(data)
        controls = collections.defaultdict(list)
        for tick, kind, channel, controller, value in performance:
            if kind:
                controls[channel, controller].append((tick, value))
        entry['versions'][version] = dict(file=path.name, sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
            note_ons=sum(kind == 0 and value > 0 for tick, kind, channel, note, value in performance),
            controls=[dict(channel=c, controller=k, events=len(v), low=min(x[1] for x in v), high=max(x[1] for x in v), distinct_values=len({x[1] for x in v})) for (c, k), v in sorted(controls.items())])
    examples.append(entry)
(out / 'EXAMPLES.json').write_text(json.dumps(examples, indent=2) + '\n')
with zipfile.ZipFile(out / 'EXPRESSION_09_MIDI_AB.zip', 'w', compression=zipfile.ZIP_DEFLATED) as z:
    for p in sorted(out.glob('*.mid')):
        z.write(p, p.name)
print('16/16 CC-OFF regressions exact; swing echo restored with full 480/512 equality; six actual-engine MIDI examples written.')
