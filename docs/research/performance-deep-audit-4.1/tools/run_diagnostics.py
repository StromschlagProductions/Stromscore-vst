from pathlib import Path
import subprocess,json,os,gzip,shutil
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/performance-deep-audit-4.1';O=D/'diagnostics';O.mkdir(exist_ok=True)
env=os.environ|{'DISPLAY':':99','XDG_CONFIG_HOME':'/workspace/work/config','XDG_CACHE_HOME':'/workspace/work/cache','LD_LIBRARY_PATH':'/workspace/work/sysroot/usr/lib/x86_64-linux-gnu'}
cases=json.loads((D/'measurements/CASES.json').read_text());cases=[c for c in cases if (c['id'].startswith('all-')and c['config']['block']==64)or c['id']in ['transport-styles','repeat-s7-44100-z0-r0','repeat-s2-48000-z1-r0','repeat-s3-48000-z1-r0']]
results=[]
for i,c in enumerate(cases):
 d=O/c['id'];d.mkdir(exist_ok=True)
 if not(d/'timing.json').exists():
  with(d/'run.log').open('w')as f:subprocess.run(['/workspace/work/deep-audit-lab/diagnostic/runner',str(D/'measurements'/c['id']/'input.json'),str(d)],env=env,stdout=f,stderr=f,check=True)
 a=json.loads((D/'measurements'/c['id']/'timing.json').read_text());b=json.loads((d/'timing.json').read_text());assert a['hash']==b['hash'],c['id']
 for name in ['counts.jsonl','states.jsonl']:
  p=d/name
  if p.exists():
   with p.open('rb')as a,gzip.open(str(p)+'.gz','wb',compresslevel=6)as b:shutil.copyfileobj(a,b)
   p.unlink()
 results.append(dict(id=c['id'],midi_cc_hash_identical=True,hash=json.loads((d/'timing.json').read_text())['hash']))
 (D/'evidence/DIAGNOSTIC_PARITY.json').write_text(json.dumps(results,indent=2)+'\n');print(i+1,len(cases),c['id'],flush=True)
