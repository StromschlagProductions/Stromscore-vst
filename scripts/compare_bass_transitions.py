"""Ordered unchanged regressions and explicit Dark Synth bass transition A/Bs."""
from pathlib import Path
import json,subprocess,tempfile,itertools,hashlib,sys,collections
from reference_headers import header_snapshot
from summarize_identity_v4 import midi

root=Path(__file__).resolve().parents[1]
out=root/'docs/development/4.0/auftrag03';out.mkdir(exist_ok=True)
def notes(text):return [tuple(map(int,l.split(',')[1:]))for l in text.splitlines()if l.startswith('N,')]
def checked_notes(text):
 rows=notes(text);held={}
 for at,o,n,v,kind in rows:
  if kind:continue
  if v:assert(o,n)not in held;held[o,n]=at
  else:assert(o,n)in held;del held[o,n]
 assert not held
 return rows
def long_retriggers(rows):
 off={(at,n)for at,o,n,v,k in rows if o==2 and k==0 and v==0}
 return {(at,n)for at,o,n,v,k in rows if o==2 and k==0 and v>0 and(at,n)in off}
with tempfile.TemporaryDirectory()as d:
 d=Path(d);bins=[]
 for tag,revision in [('before','aba076b'),('after',None)]:
  headers=d/tag;headers.mkdir()
  for name,data in header_snapshot(root,revision).items():(headers/name).write_bytes(data)
  flags=[]
  if revision is None:
   p=headers/'ScoreEngine.h';s=p.read_text();needle='class Generator\n{\npublic:';assert s.count(needle)==1;p.write_text(s.replace(needle,'class Generator\n{\n    friend struct ExecutionTestAccess;\npublic:',1));flags=['-DSTROMSCORE_TRANSITION_OBSERVER']
  binary=d/(tag+'-probe');subprocess.run(['c++','-std=c++17','-O2',*flags,'-I',str(headers),str(root/'tools/bass_transition_probe.cpp'),'-o',str(binary)],check=True);bins.append(binary)
 def render(args):return [subprocess.check_output([str(b),*map(str,args)],text=True)for b in bins]
 result=[]
 for style,variation,variety in itertools.product(range(8),(1,3,16),(.1,.5,1.)):
  args=[style,2,variation,variety,0,128,0];a,b=render(args);assert a==b,('static regression',args)
  result.append({'args':args,'sha256':hashlib.sha256(a.encode()).hexdigest(),'byte_identical':True})
 for style,path,variation in itertools.product((0,1,2,3,4,6,7),(1,2,3),(1,3,16)):
  args=[style,2,variation,.5,path,32,0];a,b=render(args);assert a==b,('other style regression',args)
  result.append({'args':args,'sha256':hashlib.sha256(a.encode()).hexdigest(),'byte_identical':True})
 paths=[]
 for path in(1,2,3):
  args=[5,2,3,.1,path,64,1];a,b=render(args);old,new=checked_notes(a),checked_notes(b)
  # Ownership retirement may permute simultaneous note-offs on independent
  # channels. Pitches, velocities and exact timestamps of other roles are fixed.
  assert sorted(n for n in old if n[1]not in(2,3))==sorted(n for n in new if n[1]not in(2,3)),('non-bass changed',path)
  assert [l.split(',')[2]for l in a.splitlines()if l.startswith('U,')]==[l.split(',')[2]for l in b.splitlines()if l.startswith('U,')],('harmony changed',path)
  for label,text,rows in [('before',a,old),('after',b,new)]:
   (out/f'PATH_{path}_{label}.csv').write_text(text);midi(out/f'PATH_{path}_{label}.mid',rows)
  transitions=[];last=None
  for l in b.splitlines():
   if not l.startswith('T,'):continue
   fields=list(map(int,l.split(',')[1:]));key=tuple(fields[1:])
   if key!=last:transitions.append(fields);last=key
  removed=list((collections.Counter(old)-collections.Counter(new)).elements());added=list((collections.Counter(new)-collections.Counter(old)).elements())
  assert all(n[1]in(2,3)for n in removed+added)
  assert not(long_retriggers(new)-long_retriggers(old)),('new unnecessary long-bass retrigger',path)
  paths.append({'path':path,'args':args,'before_sha256':hashlib.sha256(a.encode()).hexdigest(),'after_sha256':hashlib.sha256(b.encode()).hexdigest(),
   'removed_bass_events':removed,'added_bass_events':added,'non_bass_events_unchanged':True,'harmony_ids_unchanged':True,'transitions':transitions})
 (out/'REGRESSION.json').write_text(json.dumps({'reference':'aba076b','ordered_unchanged_cases':len(result),'results':result,'paths':paths},indent=2)+'\n')
 print(len(result),'ordered regression cases; 3 bass-only movement paths; complete MIDI balances passed')
