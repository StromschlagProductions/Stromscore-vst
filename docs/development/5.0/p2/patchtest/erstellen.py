#!/usr/bin/env python3
"""Offline-Patchprüfung, keine STROMSCORE-Runtime. Nur Python-Standardbibliothek."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import struct

HERE = Path(__file__).resolve().parent
PPQ, BPM, END = 960, 100, 32 * 4 * 960


def plan():
    actions, cases = [], []

    def at(bar, beat=1):
        return round(((bar - 1) * 4 + beat - 1) * PPQ)

    def add(tick, kind, **kw):
        actions.append(dict(tick=tick, kind=kind, order=len(actions), **kw))

    def case(cid, bar, title):
        cases.append(dict(id=cid, bar=bar, title=title))
        add(at(bar), 'marker', text=f'{cid}: {title}')

    def switch(bar, beat, articulation, tick=None, hold=None):
        kw = dict(articulation=articulation)
        if hold is not None:
            kw['hold'] = hold
        add(at(bar, beat) if tick is None else tick, 'switch', **kw)

    def note(bar, beat, interval, duration, intent):
        add(at(bar, beat), 'music', interval=interval, duration=round(duration * PPQ),
            velocity=80, intent=intent)

    add(0, 'marker', text='Ein Takt Vorlauf; keine Hersteller-Keyswitches vorausgesetzt')
    case('T01', 2, 'Long und Short getrennt')
    switch(1, 4, 'long'); note(2, 1, 0, 2, 'long')
    switch(2, 4, 'short'); note(3, 1, 4, .25, 'short')
    case('T02', 4, 'Long klingt weiter, dann Short auf anderer Tonhöhe')
    switch(3, 4, 'long'); note(4, 1, 0, 6, 'long')
    switch(4, 3, 'short'); note(5, 1, 7, .25, 'short')
    case('T03', 6, 'Short-Gate und neue Long-Note überlappen')
    switch(5, 4, 'short'); note(6, 1, 4, 1, 'short')
    switch(6, 1.5, 'long', tick=at(6, 1.5) - 1)
    note(6, 1.5, 0, 2, 'long')
    case('T04a', 8, 'Gleicher Tick: KS Long, Note, KS Short, Note')
    switch(8, 1, 'long'); note(8, 1, 0, 2, 'long')
    switch(8, 1, 'short'); note(8, 1, 4, .5, 'short')
    case('T04b', 9, 'Umgekehrte Reihenfolge am selben Tick')
    switch(9, 1, 'short'); note(9, 1, 4, .5, 'short')
    switch(9, 1, 'long'); note(9, 1, 0, 2, 'long')
    case('T05', 10, 'Identische Tonhöhe, explizites Off vor Neuanschlag')
    switch(9, 4, 'long'); note(10, 1, 0, 1, 'long')
    switch(10, 2, 'short'); note(10, 2, 0, .25, 'short')
    switch(10, 4, 'long'); note(11, 1, 0, 1, 'long')
    case('T06', 12, 'Identische Tonhöhe absichtlich überlappend: MIDI-Grenzfall')
    switch(11, 4, 'long'); note(12, 1, 0, 4, 'long')
    switch(12, 3, 'short', tick=at(12, 3) - 1)
    note(12, 3, 0, .5, 'short')
    case('T07', 14, 'Long-Dreiklang und kurzer Einwurf')
    switch(13, 4, 'long')
    for pitch in (0, 4, 7):
        note(14, 1, pitch, 4, 'long')
    switch(14, 3, 'short'); note(14, 3, 2, .25, 'short')
    # 100 BPM / 960 PPQ: 1 Tick = 0,625 ms. Auf gemeinsame Zeitbasis runden.
    leads = []
    for index, ms in enumerate((0, 1, 2, 5, 10, 20, 50)):
        bar = 16 + index
        ticks = round(ms * BPM * PPQ / 60000)
        cid = f'T08-{ms}ms'
        case(cid, bar, f'Short-Vorlauf Soll {ms} ms, Ist {ticks} Ticks')
        switch(bar, 1, 'long'); note(bar, 1.5, 0, .5, 'long')
        switch(bar, 3, 'short', tick=at(bar, 3) - ticks)
        note(bar, 3, 4, .25, 'short')
        leads.append(dict(case=cid, requested_ms=ms, ticks=ticks,
                          actual_ms=ticks * 60000 / BPM / PPQ))
    case('T09', 23, 'Short-Taste zwei Viertel halten, dann Rückkehr prüfen')
    switch(22, 4, 'long'); switch(23, 1, 'short', hold=2 * PPQ)
    note(23, 1.5, 4, .25, 'short')
    note(23, 3.5, 4, .25, 'nach KS-Off: Patchverhalten unbekannt')
    case('T10', 25, 'STOP/PLAY manuell bei 25.3 und mitten im Long-Feld')
    switch(24, 4, 'long'); note(25, 1, 0, 6, 'long')
    add(at(25, 3), 'marker', text='Hier manuell STOP; unverändert PLAY; separater Versuch ab 25.3')
    switch(26, 1, 'short'); note(26, 2, 7, .25, 'short')
    case('T11', 28, 'Seek und Loop: 28.1 bis 30.1; anschließend Start 29.2')
    switch(27, 4, 'long'); note(28, 1, 0, 3, 'long')
    switch(29, 1, 'short'); note(29, 2, 4, .25, 'short')
    add(at(31), 'marker', text='Geplante Töne beendet; Ausklang; keine CC-Resets')
    return dict(schema=1, ppq=PPQ, bpm=BPM, end_tick=END, bars=32, meter=[4, 4],
                music_intervals=[0, 2, 4, 7], cases=cases, leads=leads, actions=actions)


def validate(config, switches):
    if type(config.get('schema')) is not int or config['schema'] != 1:
        raise ValueError('Unbekannte Profilversion')
    for key, lo, hi in [('channel', 1, 16), ('music_base', 0, 120),
                        ('switch_velocity', 1, 127), ('pulse_ms', 1, 500)]:
        value = config.get(key)
        if type(value) is not int or not lo <= value <= hi:
            raise ValueError(f'{key}: ganze Zahl {lo} bis {hi} erforderlich')
    if config.get('mode') not in ('pulse', 'held'):
        raise ValueError('mode: pulse oder held erforderlich')
    if not switches:
        return
    notes = [config.get('long_note'), config.get('short_note')]
    if any(type(n) is not int or not 0 <= n <= 127 for n in notes):
        raise ValueError('Beide tatsächlichen Keyswitch-Noten als MIDI 0–127 eintragen')
    if notes[0] == notes[1]:
        raise ValueError('Dieses Prüfmodell benötigt zwei verschiedene Umschalttasten')
    if set(notes) & {config['music_base'] + i for i in (0, 2, 4, 7)}:
        raise ValueError('Keyswitch kollidiert mit einem Musikton; Testlage ändern')
    if config.get('mapping_confirmed') is not True:
        raise ValueError('Tatsächliche Patchzuordnung zuerst ausdrücklich bestätigen')


def resolve(data, config, switches):
    validate(config, switches)
    rows = []

    def emit(tick, phase, order, sub, kind, **kw):
        rows.append(dict(tick=tick, phase=phase, order=order, sub=sub, kind=kind, **kw))

    for a in data['actions']:
        tick, order = a['tick'], a['order']
        if a['kind'] == 'marker':
            emit(tick, -20, order, 0, 'marker', text=a['text'])
        elif a['kind'] == 'music':
            pitch = config['music_base'] + a['interval']
            emit(tick, 10, order, 1, 'music_on', note=pitch, velocity=a['velocity'], intent=a['intent'])
            emit(tick + a['duration'], -10, order, 0, 'music_off', note=pitch, velocity=0, intent=a['intent'])
    requests = sorted((a for a in data['actions'] if a['kind'] == 'switch'),
                      key=lambda a: (a['tick'], a['order'])) if switches else []
    for index, a in enumerate(requests):
        tick, order = a['tick'], a['order']
        note = config[a['articulation'] + '_note']
        emit(tick, 10, order, 1, 'switch_on', note=note,
             velocity=config['switch_velocity'], intent=a['articulation'])
        duration = a.get('hold', round(config['pulse_ms'] * data['bpm'] * data['ppq'] / 60000)
                         if config['mode'] == 'pulse' else data['end_tick'] - tick)
        end = min(data['end_tick'], tick + max(1, duration))
        nxt = requests[index + 1] if index + 1 < len(requests) else None
        # Bei neuer Umschaltung alte technische Taste zuerst freigeben. T04
        # enthält absichtlich mehrere geordnete Befehle auf demselben Tick.
        if nxt and end >= nxt['tick']:
            emit(nxt['tick'], 10, nxt['order'], 0, 'switch_off', note=note,
                 velocity=0, intent=a['articulation'])
        else:
            emit(end, 0, order, 0, 'switch_off', note=note, velocity=0, intent=a['articulation'])
    return sorted(rows, key=lambda a: (a['tick'], a['phase'], a['order'], a['sub']))


def vlq(value):
    result = [value & 127]
    while value >> 7:
        value >>= 7
        result.insert(0, (value & 127) | 128)
    return bytes(result)


def midi(data, config, switches):
    track = bytearray()

    def meta(kind, content):
        return bytes([255, kind]) + vlq(len(content)) + content

    track.extend(b'\0' + meta(3, b'STROMSCORE P2 Horns Patchpruefung - keine Factory-Map'))
    track.extend(b'\0' + meta(0x51, round(60000000 / data['bpm']).to_bytes(3, 'big')))
    track.extend(b'\0' + meta(0x58, bytes([4, 2, 24, 8])))
    previous = 0
    rows = resolve(data, config, switches)
    for a in rows:
        track.extend(vlq(a['tick'] - previous)); previous = a['tick']
        if a['kind'] == 'marker':
            track.extend(meta(6, a['text'].encode('utf-8')))
        else:
            status = (0x90 if a['kind'].endswith('_on') else 0x80) + config['channel'] - 1
            track.extend(bytes([status, a['note'], a['velocity']]))
    track.extend(vlq(data['end_tick'] - previous) + b'\xff\x2f\0')
    return b'MThd' + struct.pack('>IHHH', 6, 0, 1, data['ppq']) + b'MTrk' + struct.pack('>I', len(track)) + track


def event_csv(data, config, switches):
    out = io.StringIO(newline='')
    writer = csv.writer(out, lineterminator='\n')
    writer.writerow(['tick', 'takt', 'viertel_im_takt', 'ereignis', 'midi_note', 'velocity', 'absicht'])
    for a in resolve(data, config, switches):
        writer.writerow([a['tick'], a['tick'] // 3840 + 1,
                         1 + a['tick'] % 3840 / 960, a['kind'], a.get('note', ''),
                         a.get('velocity', ''), a.get('intent', a.get('text', ''))])
    return out.getvalue()


def prepare():
    data = plan()
    (HERE / 'pruefablauf.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    template = json.loads((HERE / 'patchprofil_LEER.json').read_text())
    (HERE / '00_HORNS_MUSIK_OHNE_KEYSWITCH.mid').write_bytes(midi(data, template, False))
    (HERE / '00_MUSIK_EREIGNISSE.csv').write_text(event_csv(data, template, False))
    html = (HERE / 'konfigurator.template.html').read_text()
    html = html.replace('__PLAN__', json.dumps(data, ensure_ascii=False))
    html = html.replace('__CORE__', (HERE / 'patchtest.js').read_text())
    (HERE / 'PATCHTEST_KONFIGURIEREN.html').write_text(html)
    with (HERE / 'ERGEBNISSE_LEER.csv').open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['test', 'starttakt', 'gegenstand', 'modus', 'gehoert', 'gehaltene_toene_unveraendert',
                    'umschaltung_rechtzeitig', 'haenger', 'bemerkung'])
        for c in data['cases']:
            w.writerow([c['id'], c['bar'], c['title'], '', '', '', '', '', ''])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--profile', type=Path, help='Eigene bestätigte Zuordnung, niemals Factorydefaults')
    parser.add_argument('--output', type=Path, default=Path('HORNS_PATCHTEST.mid'))
    args = parser.parse_args()
    if not args.profile:
        prepare()
        print('Musikreferenz, leerer Prüfablauf und Offline-Konfigurator erzeugt; keine Keyswitch-Nummern erfunden.')
    else:
        config = json.loads(args.profile.read_text())
        try:
            content = midi(plan(), config, True)
        except ValueError as exc:
            parser.error(str(exc))
        args.output.write_bytes(content)
        args.output.with_suffix('.csv').write_text(event_csv(plan(), config, True))
        print(f'{args.output}: {len(content)} Bytes, SHA256 {hashlib.sha256(content).hexdigest()}')


if __name__ == '__main__':
    main()
