from pathlib import Path
import subprocess,os,json,gzip,shutil,csv,bisect
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/performance-deep-audit-4.1';O=D/'focused';O.mkdir(exist_ok=True)
env=os.environ|{'DISPLAY':':99','XDG_CONFIG_HOME':'/workspace/work/config','XDG_CACHE_HOME':'/workspace/work/cache','LD_LIBRARY_PATH':'/workspace/work/sysroot/usr/lib/x86_64-linux-gnu'}
results=[]
for id,at in [('all-s2-b64-p5',404480),('all-s3-b64-p5',611712),('all-s10-b64-p0',770368),('all-s8-b64-p0',0)]:
 cfg=json.loads((D/'measurements'/id/'input.json').read_text());cfg.update(profileAll=True,capture=True);d=O/id;d.mkdir(exist_ok=True);p=d/'input.json';p.write_text(json.dumps(cfg,indent=2)+'\n')
 with(d/'run.log').open('w')as f:subprocess.run(['/workspace/work/deep-audit-lab/focused/runner',str(p),str(d)],env=env,stdout=f,stderr=f,check=True)
 ref=json.loads((D/'measurements'/id/'timing.json').read_text());got=json.loads((d/'timing.json').read_text());assert ref['hash']==got['hash'],id
 with(d/'counts.jsonl').open()as f:counts=[json.loads(line)for line in f]
 nearest=sorted(counts,key=lambda x:abs(x['sample']-at))[:3]
 with(d/'states.jsonl').open()as f:states=[json.loads(line)for line in f]
 ix=bisect.bisect_right([s['sample']for s in states],at)-1;state=states[max(0,ix)]
 result=dict(id=id,target_sample=at,counts=nearest,state=state,hash_identical=True);results.append(result)
 for name in ['counts.jsonl','states.jsonl','events.csv']:
  src=d/name
  with src.open('rb')as a,gzip.open(str(src)+'.gz','wb',compresslevel=6)as b:shutil.copyfileobj(a,b)
  src.unlink()
 print(id,flush=True)
(D/'evidence/FOCUSED_BLOCKS.json').write_text(json.dumps(results,indent=2)+'\n')
