"""Complete exact event regression against the musically accepted 5ed30a1.
Usage: python scripts/compare_production_midi.py BEFORE AFTER OUTPUT.json
All seven profile identities in both genres; native automatic selection.
"""
from pathlib import Path
import json,subprocess,sys,hashlib
root=Path(__file__).resolve().parents[1];before,after=map(Path,sys.argv[1:3]);out=Path(sys.argv[3]);catalog=json.loads((root/'data/harmony/catalog.json').read_text());profiles=json.loads((root/'data/harmony/profiles.json').read_text())['profiles'];cases=[]
def args(p,g,path=13,bars=16,key=2,meter=(4,4),xyz=(.8,.8,.8),routing=0,voices=3,manual=0,follow=1):
 return [p,path,voices,128,bars,g,3,manual,follow,.6,*meter,1,0,0,key,0,100,0,0,*xyz,routing,.5,0,-1,127,follow,1]
for p in range(7):
 for g in range(2):
  pool=catalog['pools']['pop_rock']if g else profiles[p].get('score_pool',catalog['pools']['score'])
  for index in range(len(pool)):cases.append([p,100+index,3,512,8,g])
  for key in range(12):
   for meter in ((4,4),(3,8),(5,8),(7,8)):cases.append(args(p,g,key=key,meter=meter))
  for xyz in [(0,0,0),(.2,.2,.2),(.8,.2,.8),(.2,.8,.8),(.8,.8,.2),(.8,.8,.8),(.5,.5,.5)]:
   for mode in range(4):cases.append(args(p,g,xyz=xyz,voices=mode))
  for path in(11,12):
   for routing in(0,5,6):cases.append(args(p,g,path=path,routing=routing,bars=32))
  for manual,follow in((1,1),(0,0)):cases.append(args(p,g,manual=manual,follow=follow))
  cases.append(args(p,g,path=12,bars=128))
records=[]
for i,a in enumerate(cases):
 old=subprocess.run([str(before),*map(str,a)],capture_output=True);new=subprocess.run([str(after),*map(str,a)],capture_output=True)
 assert old.returncode==new.returncode==0,(a,old.returncode,new.returncode,old.stderr[-300:],new.stderr[-300:])
 assert old.stdout==new.stdout,('MIDI regression',a)
 records.append(dict(args=a,events=len(old.stdout.splitlines()),sha256=hashlib.sha256(old.stdout).hexdigest()))
 if i%100==0:print(i,len(cases),flush=True)
out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(dict(reference='5ed30a1',passed=len(records),comparison='Exact complete ordered sample/output/channel/note-or-CC/value/type bytes',cases=records),indent=2)+'\n');print('Exact production MIDI regressions',len(records),flush=True)
