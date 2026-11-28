"""Compare automatic real-processor traces from 866166c and the Stich fix."""
import csv,json,sys,collections
from pathlib import Path
def read(path):
 groups=collections.defaultdict(list)
 for row in csv.reader(open(path)):
  c,key,fixed,*event=map(int,row);groups[c,key,fixed].append(tuple(event))
 return groups
before,after=read(sys.argv[1]),read(sys.argv[2]);assert before.keys()==after.keys()and len(before)==168
names=['Neutral SCORE','John Barry','Bernard Herrmann','John Williams','Ennio Morricone','Dark Synth','Neutral POP/ROCK']
report={'reference':'866166c','cases':len(before),'profiles':[]}
for c,name in enumerate(names):
 counts={}
 for fixed in (1,0):
  for key in range(12):
   a,b=before[c,key,fixed],after[c,key,fixed]
   if fixed or c!=5:assert a==b,(c,key,fixed,'unexpected MIDI change')
   else:
    assert [e for e in a if e[2]!=7]==[e for e in b if e[2]!=7],('non-ST change',key)
    times=lambda events:[(t,kind,value)for t,kind,ch,note,value in events if ch==7]
    assert times(b)==times(before[c,key,1]),('changed accent placement/gate/velocity',key)
   # Registers in these cases contain every pitch class. Transposition must
   # preserve the complete accent pitch-class sequence, not invent new tones.
   if not fixed:
    pcs=[(e[3]-key)%12 for e in b if e[1]==1 and e[2]==7]
    base=[e[3]%12 for e in after[c,0,0]if e[1]==1 and e[2]==7]
    assert pcs==base,('transposition changed harmonic accent',c,key)
  for label,groups in [('before',before),('after',after)]:
   counts[('fixed_'if fixed else 'chord_')+label]=sum(e[1]==1 and e[2]==7 for key in range(12)for e in groups[c,key,fixed])
 report['profiles'].append(dict(profile=name,**counts))
Path(sys.argv[3]).write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(report,indent=2,ensure_ascii=False))
