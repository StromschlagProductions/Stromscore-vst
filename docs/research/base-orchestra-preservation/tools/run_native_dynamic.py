"""Factorial actual-processor reproduction; never modifies product sources."""
from pathlib import Path
import subprocess,concurrent.futures,json,gzip,csv,hashlib,collections
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());O=R/'docs/research/base-orchestra-preservation';W=Path('/workspace/work/base-preservation');D=O/'native-dynamic';D.mkdir(exist_ok=True)
cases=[]
for s in range(12):
 for mode in range(4):
  c=dict(id=f'dynamic-s{s}-m{mode}',style=s,seed=23,bars=32,path=2,x=.5,y=.7,z=.85,block=64,sr=48000,bpm=100,field=str(R/'docs/research/orchestral-intelligence/inputs/CUSTOM-Referenz.stromscore-field'),dynamicMode=mode)
  cases.append(c);(O/'inputs'/(c['id']+'.json')).write_text(json.dumps(c,indent=2)+'\n')
(O/'NATIVE_DYNAMIC_CASES.json').write_text(json.dumps(cases,indent=2)+'\n')
def run(item):
 ref,c=item;f=D/ref/c['id'];f.mkdir(parents=True,exist_ok=True);p=O/'inputs'/(c['id']+'.json')
 if not(f/'DONE.json').exists():
  cmd=[str(W/ref/'ProductionDynamic'),str(p),str(f)];r=subprocess.run(cmd,cwd=R,capture_output=True,text=True)
  if r.returncode:raise RuntimeError((ref,c['id'],r.stderr[-1000:]))
  for n in ['events.csv','states.jsonl']:
   x=f/n
   with gzip.open(str(x)+'.gz','wb')as z:z.write(x.read_bytes())
   x.unlink()
  (f/'DONE.json').write_text(json.dumps(dict(command=cmd,input_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),stdout=r.stdout),indent=2)+'\n')
 return ref,c['id']
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:
 for i,v in enumerate(pool.map(run,[(r,c)for r in ['600748d','97f5f0f','056b185']for c in cases])):
  if i%12==0:print(i+1,'/144',v,flush=True)
def read(ref,s,m):
 f=D/ref/f'dynamic-s{s}-m{m}'/'events.csv.gz';return[tuple(int(r[k])for k in ['sample','status','note','value'])for r in csv.DictReader(gzip.open(f,'rt'))]
result=[]
for ref in ['600748d','97f5f0f','056b185']:
 for s in range(12):
  a=read(ref,s,0)
  for m in range(1,4):
   b=read(ref,s,m);removed=list((collections.Counter(a)-collections.Counter(b)).elements());added=list((collections.Counter(b)-collections.Counter(a)).elements())
   result.append(dict(source=ref,style=s,mode=m,equal=a==b,removed=removed,added=added))
(D/'RESULTS.json').write_text(json.dumps(result,indent=2)+'\n');print('DONE',[(r['source'],r['style'],r['mode'],len(r['removed']),len(r['added']))for r in result if not r['equal']],flush=True)
