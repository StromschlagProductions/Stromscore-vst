"""Four-way actual MIDI/state comparison. No statistical optimisation target."""
import csv, io, json, zipfile, collections, statistics, struct, hashlib
from pathlib import Path
here=Path(__file__).resolve().parent
old=here.parent/'response-audit/results'
out=here/'results';out.mkdir(exist_ok=True)
archives={name:zipfile.ZipFile(out/(name+'_RAW.zip')) for name in ('A','B','AB')}
baseline=[zipfile.ZipFile(old/(name+'_RAW.zip')) for name in ('current','xonly_current')]
def rows(ref,case):
    pools=baseline if ref=='before' else [archives[ref]]
    for z in pools:
        if case+'.csv' in z.namelist():
            return list(csv.reader(io.StringIO(z.read(case+'.csv').decode())))
    raise KeyError((ref,case))
def notes(rs):
    active={};result=[]
    for r in rs:
        if r[0]!='E' or int(r[2]):continue
        at,kind,ch,key,vel,o=map(int,r[1:]);pair=ch,key
        if vel:
            assert pair not in active
            active[pair]=at,o,vel
        else:
            begin,output,velocity=active.pop(pair)
            result.append((begin,at,key,output,velocity))
    assert not active
    return result
def measure(ref,case):
    rs=rows(ref,case);ss=[r for r in rs if r[0]=='S'];es=[tuple(map(int,r[1:])) for r in rs if r[0]=='E'];ns=notes(rs)
    field=lambda r:(r[8],r[9])
    spans=[];start=0
    for i in range(1,len(ss)+1):
        if i==len(ss) or field(ss[i])!=field(ss[start]):
            spans.append((i-start)*.15);start=i
    # Sweep actual gates once, retaining simultaneous octave/unison doublings.
    changes=collections.defaultdict(list);attacks=set();pads=[];sounding=collections.Counter()
    for begin,end,key,o,vel in ns:
        if o in (0,1):
            changes[begin].append((key,1));changes[end].append((key,-1));attacks.add(begin)
    for at in sorted(changes):
        for key,delta in changes[at]:sounding[key]+=delta
        if at in attacks:pads.append((at,sorted(k for k,n in sounding.items() for _ in range(n))))
    return dict(case=case,reference=ref,slot0=sum(r[7]=='0' for r in ss)/len(ss),
        root0=sum(r[8]=='0' for r in ss)/len(ss),maximum_slot=max(int(r[7]) for r in ss),
        chords=len({field(r) for r in ss}),harmonic_changes=sum(field(a)!=field(b) for a,b in zip(ss,ss[1:])),
        ids=len({r[6] for r in ss}),material_changes=sum(a[6]!=b[6] for a,b in zip(ss,ss[1:])),
        maximum_harmonic_span_seconds=max(spans),median_harmonic_span_seconds=statistics.median(spans),
        note_ons=[sum(n[3]==o for n in ns) for o in range(9)],
        pad_pitch_sets=len({tuple(pitches) for at,pitches in pads}),
        pad_pc_sets=len({tuple(sorted({p%12 for p in pitches})) for at,pitches in pads}),
        events_sha256=hashlib.sha256('\n'.join(map(str,es)).encode()).hexdigest(),ledger_balanced=True)
cases=[n[:-4] for n in archives['AB'].namelist()]
measured=[measure(ref,case) for case in cases for ref in ('before','A','B','AB')]
(out/'COMPARISON.json').write_text(json.dumps(measured,indent=2)+'\n')
with (out/'COMPARISON.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=[k for k in measured[0] if k!='note_ons']);w.writeheader()
    for row in measured:w.writerow({k:v for k,v in row.items() if k!='note_ons'})
look={(r['reference'],r['case']):r for r in measured}
regression=[]
for ref in ('A','B','AB'):
    for sc in (0,9,10,101,102,103,104,111):
        cs=[c for c in cases if f'-c{sc}-' in c]
        changed=[c for c in cs if look[ref,c]['events_sha256']!=look['before',c]['events_sha256']]
        regression.append(dict(reference=ref,scenario=sc,cases=len(cs),exact_midi_equal=len(cs)-len(changed),changed=changed))
(out/'STATIC_REGRESSION.json').write_text(json.dumps(regression,indent=2)+'\n')
summary=[]
for style in range(8):
    for sc in (0,1,2,3,4,5,6,9,10,11):
        for ref in ('before','A','B','AB'):
            group=[look[ref,c] for c in cases if c.startswith(f's{style}-') and f'-c{sc}-' in c]
            if group:summary.append(dict(style=style,scenario=sc,reference=ref,
                **{k:statistics.median(x[k] for x in group) for k in ('slot0','chords','maximum_slot','harmonic_changes','maximum_harmonic_span_seconds','pad_pitch_sets')}))
(out/'MEDIANS.json').write_text(json.dumps(summary,indent=2)+'\n')
examples=[]
for style in (1,3):
    for sc in (3,4,11):
        case=f's{style}-r0-c{sc}-g0-m0'
        for ref in ('before','A','B','AB'):
            rs=rows(ref,case);ss=[r for r in rs if r[0]=='S'];ns=notes(rs);last=None;timeline=[]
            for r in ss:
                state=tuple(r[6:10])
                if state==last:continue
                at=int(r[1]);last=state
                if at>64*28800:break
                timeline.append(dict(quarter=at/28800,harmony=int(r[6]),slot=int(r[7]),root=int(r[8]),type=int(r[9]),
                    pad=sorted(n[2] for n in ns if n[3] in (0,1) and n[0]<=at<n[1]),
                    bass=sorted(n[2] for n in ns if n[3] in (2,3) and n[0]<=at<n[1]),sequence=r[25]))
            examples.append(dict(case=case,reference=ref,timeline=timeline))
(out/'MUSICAL_EXAMPLES.json').write_text(json.dumps(examples,indent=2)+'\n')
def vlq(x):
    result=[x&127];x>>=7
    while x:result.insert(0,(x&127)|128);x>>=7
    return bytes(result)
def midi(rs):
    tracks=[]
    for o,name in enumerate(('Tempo','LF','KF','LB','KB','AR','TU','ST','GS','HM')):
        title=name.encode();data=b'\0\xff\x03'+vlq(len(title))+title;previous=0
        messages=[(0,b'\xff\x51\x03\x09\x27\xc0'),(0,b'\xff\x58\x04\x04\x02\x18\x08'),(16800,b'\xff\x06\x07Request')] if o==0 else []
        if o:
            for r in rs:
                if r[0]!='E' or int(r[6])!=o-1:continue
                at,kind,ch,key,vel,output=map(int,r[1:]);messages.append((round(at/30),bytes([(0xb0 if kind else 0x90 if vel else 0x80)+ch-1,key,vel])))
        for at,msg in messages:data+=vlq(at-previous)+msg;previous=at
        data+=b'\0\xff\x2f\0';tracks.append(b'MTrk'+struct.pack('>I',len(data))+data)
    return b'MThd'+struct.pack('>IHHH',6,1,len(tracks),960)+b''.join(tracks)
with zipfile.ZipFile(out/'MIDI_LISTENING.zip','w',zipfile.ZIP_DEFLATED) as z:
    z.writestr('BITTE_LESEN.txt','''Harmonische Reaktionsfaehigkeit Schritt 1 – vier getrennte Staende
before: Ausgangsstand. A: nur gleiche ID ohne Neustart. B: nur Eintritt.
AB: beide Korrekturen. Gleiche Patches und Pegel verwenden.
64 Takte, 4/4, 100 BPM, D, 153,6 Sekunden, Dichte100, Auto/Follow,
HM/GS/Motiv/Legato EIN, keine Fahrt/Aufbau/Szenenbegrenzung/Hold.
Die Eingabefahrt wird vom Messwerkzeug samplegleich zugespielt.
X-Fahrt: ab q17,5 X=.1 bis .9 hin/zurueck, je vier Viertelnoten pro Seite;
Y=.8/Z=.5. Grosser Sprung: (.12/.3/.15) zu (.88/.92/.9) ab q17,5.
warm_threat: (.85/.3/.15) zu (.12/.92/.9) ab q17,5.
Neun getrennte Rollenspuren/Kanaele LF1 KF2 LB3 KB4 AR5 TU6 ST7 GS8 HM9.
CC AUS fuer diesen Vergleich. ST hier Akkordmodus, nicht fester Trigger.
SMF960PPQ aus tatsaechlichen samplegenauen MIDI-Ereignissen; max0,5Tick Rundung.
Keine Audioaufnahmen; musikalische Qualitaet bleibt vom Anwender zu beurteilen.
''')
    for style,name in ((1,'Barry'),(3,'Williams')):
        for sc,label in ((11,'X_Fahrt'),(3,'Grosser_Sprung'),(4,'Warm_Threat')):
            for ref in ('before','A','B','AB'):
                z.writestr(f'{name}_{label}_{ref}.mid',midi(rows(ref,f's{style}-r0-c{sc}-g0-m0')))
print('Four-way comparison:',len(measured),'balanced cases;',len(cases),'per version')
