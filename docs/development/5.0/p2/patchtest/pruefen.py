#!/usr/bin/env python3
"""Gezielte Datei-/Werkzeugprüfung, keine akustische Patchfreigabe."""
import base64
from collections import Counter
import hashlib
import json
from pathlib import Path
import struct
import subprocess
import unittest

import erstellen

HERE = Path(__file__).resolve().parent


def read_smf(blob):
    """Unabhängiger kleiner Decoder für die tatsächlich geschriebene SMF-Datei."""
    assert blob[:4] == b'MThd'
    length, fmt, count, ppq = struct.unpack('>IHHH', blob[4:14])
    assert (length, fmt, count, ppq) == (6, 0, 1, 960)
    assert blob[14:18] == b'MTrk'
    size = int.from_bytes(blob[18:22], 'big')
    assert size == len(blob) - 22
    at, tick, events, meta = 22, 0, [], []

    def vlq():
        nonlocal at
        n = 0
        for _ in range(4):
            byte = blob[at]; at += 1
            n = n * 128 + (byte & 127)
            if byte < 128:
                return n
        raise AssertionError('Ungültiger VLQ')

    while at < len(blob):
        tick += vlq()
        status = blob[at]; at += 1
        if status == 255:
            kind = blob[at]; at += 1
            n = vlq(); content = blob[at:at+n]; at += n
            meta.append((tick, kind, content))
        else:
            assert status & 0xF0 in (0x80, 0x90), 'Unerlaubter CC/Program/SysEx oder Running Status'
            note, velocity = blob[at:at+2]; at += 2
            assert note < 128 and velocity < 128
            events.append((tick, status, note, velocity))
    assert at == len(blob)
    assert meta[-1] == (122880, 47, b'')
    assert (0, 81, bytes.fromhex('0927c0')) in meta  # 600000 us / 100 BPM
    assert (0, 88, bytes([4, 2, 24, 8])) in meta
    return events, meta


class PatchTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = erstellen.plan()
        cls.empty = json.loads((HERE / 'patchprofil_LEER.json').read_text())
        # Ausschließlich synthetischer Testvertrag. Keine Library-/Factory-Angabe;
        # diese Nummern werden nicht als spielbares Prüf-MIDI ausgeliefert.
        cls.fixture = {**cls.empty, 'long_note': 20, 'short_note': 21, 'mapping_confirmed': True}

    def ledger(self, events, config, switches):
        owners, duplicate_music, music_on = Counter(), [], 0
        technical = {config['long_note'], config['short_note']} if switches else set()
        for tick, status, note, velocity in events:
            self.assertEqual(status & 15, config['channel'] - 1)
            key = (status & 15, note)
            if status & 0xF0 == 0x90 and velocity:
                if owners[key] and note not in technical:
                    duplicate_music.append(tick)
                owners[key] += 1
                if note not in technical:
                    music_on += 1
            else:
                self.assertGreater(owners[key], 0, (tick, status, note))
                owners[key] -= 1
        self.assertFalse(any(owners.values()))
        self.assertEqual(duplicate_music, [(11 * 4 + 2) * 960])  # nur T06 absichtlich
        self.assertEqual(music_on, sum(a['kind'] == 'music' for a in self.data['actions']))

    def test_reference_has_music_only_and_expected_timing(self):
        blob = (HERE / '00_HORNS_MUSIK_OHNE_KEYSWITCH.mid').read_bytes()
        events, meta = read_smf(blob)
        self.ledger(events, self.empty, False)
        self.assertEqual({e[2] for e in events}, {60, 62, 64, 67})
        self.assertEqual(min(e[0] for e in events), 3840)  # Musik erst Takt 2
        self.assertEqual(len([m for m in meta if m[1] == 6]), 21)
        self.assertEqual(blob, erstellen.midi(self.data, self.empty, False))

    def test_keys_unchanged_under_music_transposition_and_routing(self):
        for mode in ('pulse', 'held'):
            for base in (48, 60, 72):
                for channel in (1, 12, 16):
                    config = {**self.fixture, 'music_base': base, 'channel': channel, 'mode': mode}
                    events, _ = read_smf(erstellen.midi(self.data, config, True))
                    self.ledger(events, config, True)
                    self.assertEqual({e[2] for e in events}, {20, 21, base, base+2, base+4, base+7})

    def test_lead_sweep_and_off_before_same_pitch_on(self):
        events, _ = read_smf(erstellen.midi(self.data, self.fixture, True))
        for index, lead in enumerate((0, 2, 3, 8, 16, 32, 80)):
            target = ((15+index)*4+2)*960
            switch = next(i for i,e in enumerate(events) if e[0] == target-lead and e[1] == 0x9B and e[2] == 21)
            music = next(i for i,e in enumerate(events) if e[0] == target and e[1] == 0x9B and e[2] == 64)
            self.assertLess(switch, music)
        same = [e for e in events if e[0] == (9*4+1)*960]
        self.assertEqual([(e[1] & 0xF0, e[2]) for e in same], [(0x80,60),(0x90,21),(0x90,60)])

    def test_simultaneous_order_and_explicit_release_probe(self):
        events, _ = read_smf(erstellen.midi(self.data, self.fixture, True))
        ons = [e[2] for e in events if e[0] == 7*3840 and e[1] & 0xF0 == 0x90]
        self.assertEqual(ons, [20, 60, 21, 64])
        reverse = [e[2] for e in events if e[0] == 8*3840 and e[1] & 0xF0 == 0x90]
        self.assertEqual(reverse, [21, 64, 20, 60])
        for mode in ('pulse', 'held'):
            rows = erstellen.resolve(self.data, {**self.fixture, 'mode': mode}, True)
            self.assertTrue(any(r['tick'] == 22*3840+1920 and r['kind']=='switch_off' and r['note']==21 for r in rows))

    def test_invalid_profiles_never_become_note_zero(self):
        for update in ({'long_note':None}, {'long_note':True}, {'long_note':-1},
                       {'long_note':128}, {'long_note':21}, {'long_note':60},
                       {'short_note':67}, {'channel':0}, {'channel':17},
                       {'mapping_confirmed':False}, {'mode':'geraten'}, {'pulse_ms':0}, {'schema':2}):
            with self.assertRaises(ValueError):
                erstellen.midi(self.data, {**self.fixture, **update}, True)
        with self.assertRaises(ValueError):
            erstellen.midi(self.data, self.empty, True)

    def test_node_renderer_is_byte_identical(self):
        configs = [self.empty] + [{**self.fixture, 'mode':mode, 'music_base':base} for mode in ('pulse','held') for base in (48,60)]
        program = """
const fs=require('fs'),p=JSON.parse(fs.readFileSync(0,'utf8')),r=require(process.argv[1]);
process.stdout.write(JSON.stringify(p.configs.map((c,i)=>Buffer.from(r.buildMidi(p.data,c,i!==0)).toString('base64'))));
"""
        out = subprocess.check_output(['node','-e',program,str(HERE/'patchtest.js')],
                                      input=json.dumps({'data':self.data,'configs':configs}).encode())
        for i, blob in enumerate(json.loads(out)):
            self.assertEqual(base64.b64decode(blob), erstellen.midi(self.data, configs[i], i != 0))

    def test_standalone_html_buttons_and_validation(self):
        # Echte ausgelieferte HTML-Datei inklusive eingebettetem Renderer in einem
        # kleinen DOM-Harness ausführen, nicht nur den separaten JS-Modulpfad.
        program = r"""
const fs=require('fs'),vm=require('vm'),html=fs.readFileSync(process.argv[1],'utf8');
const plan=html.match(/<script id="test-plan" type="application\/json">([\s\S]*?)<\/script>/)[1];
const script=html.match(/<script>\n([\s\S]*?)<\/script>/)[1];
const values={channel:'12',music_base:'60',long_note:'',short_note:'',mode:'pulse',pulse_ms:'50',switch_velocity:'96',patch:'Test',short_technique:'Test'};
const fields=new Map(),downloads=[],blobs=[];
const field=id=>{if(!fields.has(id))fields.set(id,{value:values[id]??'',checked:false,textContent:id==='test-plan'?plan:''});return fields.get(id);};
const context={TextEncoder,Blob,setTimeout:()=>{},URL:{createObjectURL:b=>{blobs.push(b);return 'blob:test';},revokeObjectURL:()=>{}},document:{getElementById:field,createElement:()=>({click(){downloads.push(this.download);}})}};
vm.createContext(context);vm.runInContext(script,context);
field('midi').onclick();if(downloads.length||!field('status').textContent.includes('eintragen'))throw Error('Leere Map zugelassen');
field('long_note').value='20';field('short_note').value='21';field('mapping_confirmed').checked=true;
field('midi').onclick();if(downloads[0]!=='HORNS_PATCHTEST_pulse.mid')throw Error('MIDI-Button fehlt');
Promise.all(blobs.map(b=>b.arrayBuffer())).then(a=>process.stdout.write(Buffer.from(a[0]).toString('base64'))).catch(e=>{console.error(e);process.exit(1);});
"""
        result = subprocess.check_output(['node','-e',program,str(HERE/'PATCHTEST_KONFIGURIEREN.html')])
        self.assertEqual(base64.b64decode(result), erstellen.midi(self.data, self.fixture, True))
        html = (HERE/'PATCHTEST_KONFIGURIEREN.html').read_text()
        self.assertNotIn('__PLAN__', html); self.assertNotIn('__CORE__', html)
        self.assertNotIn('<script src=', html)
        self.assertNotIn('fetch(', html)

    def test_generation_is_deterministic(self):
        paths = ['pruefablauf.json','00_HORNS_MUSIK_OHNE_KEYSWITCH.mid','00_MUSIK_EREIGNISSE.csv',
                 'PATCHTEST_KONFIGURIEREN.html','ERGEBNISSE_LEER.csv']
        before = {p:hashlib.sha256((HERE/p).read_bytes()).hexdigest() for p in paths}
        erstellen.prepare()
        self.assertEqual(before, {p:hashlib.sha256((HERE/p).read_bytes()).hexdigest() for p in paths})


if __name__ == '__main__':
    unittest.main(verbosity=2)
