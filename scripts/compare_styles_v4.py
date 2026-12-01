"""Full ordered MIDI bytes against v3.0, using the same probe/compiler/options."""
from pathlib import Path
import argparse,hashlib,itertools,json,subprocess,tempfile
from reference_headers import header_snapshot
p=argparse.ArgumentParser();p.add_argument('--probe',required=True);p.add_argument('--compiler',default='c++');p.add_argument('--output',required=True);a=p.parse_args();root=Path(__file__).resolve().parents[1];out=Path(a.output);out.mkdir(parents=True,exist_ok=True);rows=[]
with tempfile.TemporaryDirectory() as tmp:
 tmp=Path(tmp)
 for name,data in header_snapshot(root,'v3.0').items():(tmp/name).write_bytes(data)
 before=tmp/'reference';subprocess.run([a.compiler,'-std=c++17','-O2','-I',str(tmp),str(root/'tools/style_regression_probe.cpp'),'-o',str(before)],check=True)
 cases=[]
 for style,scenario,key,meter in itertools.product(range(8),range(7),(0,2,11),((4,4),(3,8),(5,8),(7,8))):
  # Variation and variety deliberately differ throughout the full field/meter matrix.
  cases.append([style if style<7 else 0,int(style==7),scenario,key,*meter,(1,9,16)[(scenario+key)%3],512])
 for args in cases:
  old=subprocess.check_output([str(before),*map(str,args)]);new=subprocess.check_output([a.probe,*map(str,args)])
  if old!=new:
   (out/'before.csv').write_bytes(old);(out/'after.csv').write_bytes(new);raise AssertionError(('MIDI changed',args))
  rows.append({'args':args,'events':len(old.splitlines()),'sha256':hashlib.sha256(old).hexdigest()})
  if len(rows)%100==0:print('Exact style comparisons',len(rows),'/',len(cases),flush=True)
 # Additional scheduling block sizes, identical complete event positions.
 for style,scenario,block in itertools.product(range(8),(0,1,4,6),(127,1024)):
  args=[style if style<7 else 0,int(style==7),scenario,2,4,4,9,block]
  old=subprocess.check_output([str(before),*map(str,args)]);new=subprocess.check_output([a.probe,*map(str,args)]);assert old==new,('block/transport',args)
  rows.append({'args':args,'events':len(old.splitlines()),'sha256':hashlib.sha256(old).hexdigest()})
(out/'summary.json').write_text(json.dumps({'reference':'v3.0','ordered_event_comparisons':len(rows),'all_byte_identical':True,'includes':['notes','CC','custom harmony','static/slow/fast XYZ','low/max intensity','variation/variety','three keys','4/4 and odd eighth meters','loop','multiple block sizes'],'results':rows},indent=2)+'\n')
print('All',len(rows),'ordered MIDI comparisons byte-identical',flush=True)
