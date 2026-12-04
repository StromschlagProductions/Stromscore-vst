"""Observation neutrality, block partitions, archive integrity and immutable product proof."""
from pathlib import Path
import subprocess,csv,io,zipfile,gzip,json,hashlib
here=Path(__file__).resolve().parent;repo=here.parents[3];out=here/'results';records=[]
original='/tmp/stromscore-field-audit/probe';observed='/tmp/stromscore-field-audit/unrest-probe'
def run(binary,args):return list(csv.reader(io.StringIO(subprocess.check_output([binary,*map(str,args)]).decode())))
def notes(rows):return [tuple(map(int,r[1:])) for r in rows if r[0]=='E']
for s in range(8):
 for z in (0,.8,1):
  args=['render',s,0,0,0,z,16,0,.2,.2,7200];a=notes(run(original,args));b=notes(run(observed,args));assert a==b,(s,z);records.append(dict(test='observation',style=s,z=z,exact_events=len(a)))
 for scenario in (0,3,16):
  args=['render',s,0,scenario,0,1 if scenario==0 else 0,32,0,.2,.2,7200];a=notes(run(observed,args));args[10]=127;b=notes(run(observed,args));assert len(a)==len(b),(s,scenario,len(a),len(b))
  delta=0
  for x,y in zip(a,b):assert x[1:]==y[1:],(s,scenario,x,y);delta=max(delta,abs(x[0]-y[0]))
  assert delta<=1,(s,scenario,delta);records.append(dict(test='blocks_127_7200',style=s,scenario=scenario,maximum_sample_delta=delta))
manifest=json.loads((here/'MANIFEST.json').read_text());assert all(hashlib.sha256((repo/'Source'/n).read_bytes()).hexdigest()==v for n,v in manifest['source_files'].items())
subprocess.run(['git','diff','--exit-code','9c4022c','--','Source','data','Tests','tools','CMakeLists.txt','VERSION'],cwd=repo,check=True)
archives=[]
for path in sorted(out.glob('*_RAW.zip')):
 with zipfile.ZipFile(path) as z:assert z.testzip() is None;archives.append(dict(file=path.name,cases=len(z.namelist()),sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
result=dict(checks=records,archives=archives,renderings=sum(r['cases'] for r in archives),source_unchanged=True,plugin_built=False,product_changed=False)
(out/'VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n');print(len(records),'focused checks passed;',result['renderings'],'archived real/diagnostic renderings; product unchanged')
