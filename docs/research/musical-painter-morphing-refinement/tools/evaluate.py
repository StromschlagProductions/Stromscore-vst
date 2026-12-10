"""Ordinary plugin-input experiments; no forced material indices or disabled checks."""
from pathlib import Path
import json,subprocess,os,gzip,hashlib,sys,csv,io,collections
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/musical-painter-morphing-refinement';A=Path('/workspace/work/stromscore-morphing-deep/docs/research/musical-morphing-deep-audit-4.1');phase=sys.argv[1];V=Path('/workspace/work/morphing-refinement-lab')/phase;O=D/'recordings'/phase;O.mkdir(parents=True,exist_ok=True)
env=os.environ|{'DISPLAY':':99','XDG_CONFIG_HOME':'/workspace/work/config','XDG_CACHE_HOME':'/workspace/work/cache','LD_LIBRARY_PATH':'/workspace/work/sysroot/usr/lib/x86_64-linux-gnu'}
cases=json.loads((A/'CASES.json').read_text());results=[]
if phase=='b1-role':cases=[c for c in cases if c['config']['style']==8 or c['id'].endswith('-static') or c['id'] in ['s6-diagonal','s2-diagonal','effective-minor_colour_reference','effective-tonic_motion_reference']]
def digest(b):return hashlib.sha256(b).hexdigest()
for i,c in enumerate(cases):
 id=c['id'];work=V/'runs'/id;work.mkdir(parents=True,exist_ok=True);target=O/id;target.mkdir(exist_ok=True);config=c['config']|{'capture':True,'inspect':True};p=work/'input.json';p.write_text(json.dumps(config,indent=2)+'\n')
 if not(target/'timing.json').exists():
  subprocess.run([str(V/'AuditRunner'),str(p),str(work)],env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
  for f in work.iterdir():
   if f.suffix in('.csv','.jsonl'):
    with gzip.open(target/(f.name+'.gz'),'wb')as z:z.write(f.read_bytes())
   elif f.name in('input.json','timing.json'):(target/f.name).write_bytes(f.read_bytes())
  import shutil;shutil.rmtree(work)
 before=gzip.open(A/'recordings'/id/'timing/events.csv.gz','rb').read();after=gzip.open(target/'events.csv.gz','rb').read();states=[json.loads(line)for line in gzip.open(target/'states.jsonl.gz','rt')];sources=collections.Counter();groups=collections.Counter()
 for s in states:
  groups[s['layerGroup']]+=1
  for l in s['layers']:
   if l['admitted']:sources[l['source']]+=1
 result=dict(id=id,style=config['style'],ordered_equal=before==after,before_sha256=digest(before),after_sha256=digest(after),admitted_sources=dict(sources),layer_groups=dict(groups))
 def ledger(data):
  held={};notes=[];orphans=[];overlaps=[]
  for r in csv.DictReader(io.StringIO(data.decode())):
   at=int(r['sample']);status=int(r['status']);n=int(r['note']);v=int(r['value']);kind=status&240;key=(status&15,n)
   if kind==144 and v:
    if key in held:overlaps.append((at,key))
    held[key]=(at,v)
   elif kind==128 or(kind==144 and not v):
    if key not in held:orphans.append((at,key))
    else:
     start,vel=held.pop(key);notes.append((start,at,status&15,n,vel))
  return dict(note_ons=len(notes),hanging=len(held),orphans=len(orphans),overlaps=len(overlaps),zero_gates=sum(a==b for a,b,*_ in notes))
 result['before_ledger']=ledger(before);result['after_ledger']=ledger(after);results.append(result)
 if (i+1)%10==0 or i+1==len(cases):
  (D/'evidence'/('RESULTS_'+phase+'.json')).write_text(json.dumps(results,indent=2)+'\n');print(phase,i+1,len(cases),'identical',sum(r['ordered_equal']for r in results),flush=True)
