"""Actual production A/B output checks. No forced catalogue entry and no diagnostic policy override."""
from pathlib import Path
import sys,subprocess,json,zipfile,hashlib
here=Path(__file__).resolve().parent;sys.path.insert(0,str(here.parent/'field-distribution'))
from metrics import metrics
from listening import midi,readback,events
A,B=map(Path,sys.argv[1:3]);out=here/'comparison';out.mkdir(exist_ok=True)
def args(style=1,sc=3,seed=23,z=0,x=0,y=0,bars=64,protect=0,grid=0,block=7200):return ['render',str(style),str(seed),str(sc),str(grid),str(z),str(bars),'0',str(x),str(y),str(block),'16','1','-1',str(protect)]
def invoke(exe,case):return subprocess.check_output([str(exe),*case])
controls=[]
for style in [0,2,3,4,5,6,7]:
 for z in [0,.5]:controls.append(('other-style',args(style=style,z=z,bars=32)))
for p in [0,.1,.2,.35,.85]:
 for seed in [0,7,23]:controls.append(('stationary',args(sc=0,seed=seed,x=p,y=p,bars=32)))
for seed in [0,7,23]:
 controls.append(('Z-only',args(sc=16,seed=seed,x=.1,y=.1,bars=32)))
 for protect in [1,2]:controls.append(('Hold' if protect==1 else 'own-multi-chords',args(seed=seed,protect=protect,bars=32)))
results=[]
for label,c in controls:
 a,b=invoke(A,c),invoke(B,c);assert a==b,(label,c);ma,mb=metrics(a),metrics(b);results.append({'control':label,'args':c,'equal':True,'ledger_balanced':ma['ledger_balanced'] and mb['ledger_balanced'],'event_sha256':ma['event_sha256']})
active=[];provenance=[]
with zipfile.ZipFile(out/'ACTUAL_MIDI_AB.zip','w',zipfile.ZIP_DEFLATED) as mid,zipfile.ZipFile(out/'ACTUAL_RAW.zip','w',zipfile.ZIP_DEFLATED) as raw:
 for seed in [0,7,23]:
  for sc in [2,3,4]:
   c=args(seed=seed,sc=sc);a,b=invoke(A,c),invoke(B,c);ma,mb=metrics(a),metrics(b)
   active.append({'seed':seed,'scenario':sc,'different':a!=b,'A':ma,'B':mb})
   for variant,data in [('A',a),('B',b)]:
    name=f'{variant}-seed{seed}-scenario{sc}.csv';raw.writestr(name,data)
    if sc==3 or (sc==2 and seed==23):
     encoded=midi(data);decoded,ons=readback(encoded);assert sorted(decoded)==sorted((round(t/30),k,ch,n,v,o) for t,k,ch,n,v,o in events(data))
     filename=name.replace('.csv','.mid');mid.writestr(filename,encoded);provenance.append({'file':filename,'raw':name,'sha256':hashlib.sha256(encoded).hexdigest(),'note_ons':ons,'readback':True})
 changed=sum(x['different'] for x in active);assert changed>0,'V11 must be musically exercised, not just compiled'
 doc='''Barry A/B: tatsächliche produktive Implementierungen, nicht mehr nur Offline-Policy-Eingriffe.
A=V9; B=V9+V11. D, 4/4, 100 BPM, Dichte 100%, Unruhe 0%, nächster Schlag,
Auto/Follow, alle Stimmen/Motive an, CC1/CC11 60–127, ohne Aufbau/Fahrt/Szenenlimit.
64 Takte, zwei Takte Vorlauf; langsame Fahrt bis Mitte, dann Ziel halten.
scenario2: X=0, Y 0→35%; scenario3: Diagonale 0/0→35/35.
Spuren LF/KF/LB/KB/AR/TU/ST/GS/HM auf Kanälen 1–9, ST bleibt fester Trigger.
Gleiche Patches/Instrumente und Pegel verwenden. MIDI-Dateien sind Generatorausgaben
mit CC. Es wurden keine zusätzlichen Noten komponiert.
'''
 mid.writestr('BITTE_LESEN.txt',doc)
# Partition check per build, including CC and exact event content.
for exe in [A,B]:
 c=args(bars=32);a=events(invoke(exe,c));c=args(bars=32,block=512);b=events(invoke(exe,c));assert len(a)==len(b)
 assert all(x[1:]==y[1:] and abs(x[0]-y[0])<=1 for x,y in zip(a,b))
record={'A':json.loads((A.parent/'source.json').read_text()),'B':json.loads((B.parent/'source.json').read_text()),'controls':results,'active':active,'changed_active_cases':changed,'active_cases':len(active),'partition_equivalence':True,'midi':provenance}
assert record['A']['data']==record['B']['data'],'A/B must have identical musical data'
(out/'RESULTS.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
print('Identical protected controls',len(controls),'musically differing active cases',changed,'/',len(active),'partition and all MIDI ledgers passed')
