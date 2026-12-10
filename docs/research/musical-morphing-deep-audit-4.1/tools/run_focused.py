from pathlib import Path
import subprocess,os,json,gzip,shutil,hashlib,sys
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/musical-morphing-deep-audit-4.1';env=os.environ|{'DISPLAY':':99','XDG_CONFIG_HOME':'/workspace/work/config','XDG_CACHE_HOME':'/workspace/work/cache','LD_LIBRARY_PATH':'/workspace/work/sysroot/usr/lib/x86_64-linux-gnu'}
results=json.loads((D/"evidence/FOCUSED_PARITY.json").read_text())if(D/"evidence/FOCUSED_PARITY.json").exists()else[]
cases=['effective-minor_colour_reference','effective-tonic_motion_reference','CUSTOM-colour-prepared','CUSTOM-colour-unprepared','relation-shore_coherent_MF22','relation-shore_coherent_MF26','relation-bernardHerrmann_70051_70053','s3-diagonal','s6-diagonal','s5-diagonal']
for id in sys.argv[1:]or cases:
 d=D/'recordings'/id/'focused';d.mkdir(exist_ok=True);p=d.parent/'input.json'
 with(d/'run.log').open('w')as f:subprocess.run(['/workspace/work/deep-audit-lab/focused/runner',str(p),str(d)],env=env,stdout=f,stderr=f,check=True)
 a=(d/'events.csv').read_bytes()
 with gzip.open(d.parent/'timing/events.csv.gz','rb')as f:b=f.read()
 assert a==b,id
 for name in ['counts.jsonl','states.jsonl','events.csv']:
  src=d/name
  with src.open('rb')as i,gzip.open(str(src)+'.gz','wb',compresslevel=6)as o:shutil.copyfileobj(i,o)
  src.unlink()
 results.append(dict(id=id,ordered_midi_cc_identical=True,sha256=hashlib.sha256(a).hexdigest()));print(id,flush=True)
(D/'evidence/FOCUSED_PARITY.json').write_text(json.dumps(results,indent=2)+'\n')
