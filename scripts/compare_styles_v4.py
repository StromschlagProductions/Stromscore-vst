"""Full ordered MIDI bytes against v3.0, using the same probe/compiler/options."""
from pathlib import Path
import argparse,hashlib,itertools,json,subprocess,tempfile
from reference_headers import header_snapshot
p=argparse.ArgumentParser();p.add_argument('--probe',required=True);p.add_argument('--compiler',default='c++');p.add_argument('--output',required=True);p.add_argument('--reference',default='v3.0');p.add_argument('--strict',action='store_true');p.add_argument('--profiles',type=int,default=8);a=p.parse_args();root=Path(__file__).resolve().parents[1];out=Path(a.output);out.mkdir(parents=True,exist_ok=True);rows=[]
def compare(old,new,args):
 if old==new:return 'byte_identical'
 # Auftrag 03 deliberately changes only Auto bass handovers during Dark
 # Synth XYZ motion. Keep every historical case; verify all other events,
 # including bass CC, and complete bass ownership instead of demanding the bug.
 if not a.strict and args[0]==5 and args[1]==0 and args[2]in(1,2):
  streams=[[tuple(map(int,line.split(b',')))for line in data.splitlines()]for data in(old,new)]
  bass=lambda r:r[1]in(2,3)and r[5]==0
  if sorted(r for r in streams[0]if not bass(r))==sorted(r for r in streams[1]if not bass(r)):
   for stream in streams:
    held=set()
    for r in stream:
     if not bass(r):continue
     key=(r[1],r[2],r[3])
     if r[4]:assert key not in held,('overlapping bass',args,r);held.add(key)
     else:assert key in held,('unowned bass release',args,r);held.remove(key)
    assert not held,('held bass at stop',args,held)
   return 'intentional_bass_transition'
 (out/'before.csv').write_bytes(old);(out/'after.csv').write_bytes(new);raise AssertionError(('MIDI changed',args))
with tempfile.TemporaryDirectory() as tmp:
 tmp=Path(tmp)
 for name,data in header_snapshot(root,a.reference).items():(tmp/name).write_bytes(data)
 before=tmp/'reference';subprocess.run([a.compiler,'-std=c++17','-O2','-I',str(tmp),str(root/'tools/style_regression_probe.cpp'),'-o',str(before)],check=True)
 cases=[]
 for style,scenario,key,meter in itertools.product(range(a.profiles),range(7),(0,2,11),((4,4),(3,8),(5,8),(7,8))):
  # Variation and variety deliberately differ throughout the full field/meter matrix.
  cases.append([style if a.profiles!=8 or style<7 else 0,int(a.profiles==8 and style==7),scenario,key,*meter,(1,9,16)[(scenario+key)%3],512])
 for args in cases:
  old=subprocess.check_output([str(before),*map(str,args)]);new=subprocess.check_output([a.probe,*map(str,args)])
  comparison=compare(old,new,args)
  rows.append({'args':args,'events':len(old.splitlines()),'sha256':hashlib.sha256(old).hexdigest(),'after_sha256':hashlib.sha256(new).hexdigest(),'comparison':comparison})
  if len(rows)%100==0:print('Exact style comparisons',len(rows),'/',len(cases),flush=True)
 # Additional scheduling block sizes, identical complete event positions.
 for style,scenario,block in itertools.product(range(a.profiles),(0,1,4,6),(127,1024)):
  args=[style if a.profiles!=8 or style<7 else 0,int(a.profiles==8 and style==7),scenario,2,4,4,9,block]
  old=subprocess.check_output([str(before),*map(str,args)]);new=subprocess.check_output([a.probe,*map(str,args)]);comparison=compare(old,new,args)
  rows.append({'args':args,'events':len(old.splitlines()),'sha256':hashlib.sha256(old).hexdigest(),'after_sha256':hashlib.sha256(new).hexdigest(),'comparison':comparison})
changed=sum(r['comparison']=='intentional_bass_transition'for r in rows)
(out/'summary.json').write_text(json.dumps({'reference':a.reference,'ordered_event_comparisons':len(rows),'byte_identical_cases':len(rows)-changed,'intentional_dark_synth_bass_transition_cases':changed,'includes':['notes','CC','custom harmony','static/slow/fast XYZ','low/max intensity','variation/variety','three keys','4/4 and odd eighth meters','loop','multiple block sizes'],'results':rows},indent=2)+'\n')
print('All',len(rows),'MIDI comparisons passed;',len(rows)-changed,'byte-identical;',changed,'intentional bass-only handovers',flush=True)
