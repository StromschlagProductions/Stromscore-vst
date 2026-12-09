"""Fresh actual 4.1 processor replays of the 1,649 accepted direct audit inputs."""
from pathlib import Path
import subprocess,json,gzip,csv,hashlib,collections,concurrent.futures,sys,copy
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/development/4.1/musical-painter';A=Path('/workspace/work/stromscore-final/docs/research/base-orchestra-preservation');phase=sys.argv[1];W=Path('/workspace/work/painter-replay')/phase;O=D/'validation'/phase;O.mkdir(exist_ok=True,parents=True)
cases=[c for n in ['CASES.json','SUPPLEMENTAL_CASES.json','SPECIAL_CASES.json']for c in json.loads((A/n).read_text())];canonical=D/'comparison-inputs';canonical.mkdir(exist_ok=True)
for c in cases:
 f=Path(c['field']);target=canonical/f.name
 if not target.exists():target.write_bytes(f.read_bytes())
 assert hashlib.sha256(target.read_bytes()).digest()==hashlib.sha256(f.read_bytes()).digest()
plans=[]
for c in cases:
 d=copy.deepcopy(c);d['field']=Path(c['field']).name;plans.append(d)
(D/'CASES.json').write_text(json.dumps(plans,indent=2)+'\n')
def rows(folder):return[tuple(int(r[k])for k in ['sample','status','note','value'])for r in csv.DictReader(gzip.open(folder/'events.csv.gz','rt'))]
def harmony(folder):return[(r['sample'],r['q'],r['playing'],r['harmony'])for r in (json.loads(l)for l in gzip.open(folder/'states.jsonl.gz','rt'))]
def zero(rows):
 h={};z=[];err=[]
 for at,s,n,v in rows:
  k=s%16+1,n
  if s&240==144 and v:
   if k in h:err.append(['duplicate',at,*k])
   h[k]=(at,v)
  elif s&240 in[128,144]:
   if k not in h:err.append(['orphan',at,*k]);continue
   begin,velocity=h.pop(k)
   if at==begin:z.append([at,*k,velocity])
 err.extend(['dangling',*k]for k in h);return z,err

def one(c):
 id=c['id'];f=W/'recordings'/id;f.mkdir(exist_ok=True,parents=True);cfg=copy.deepcopy(c);cfg['field']=str(canonical/Path(c['field']).name);p=f/'input.json';p.write_text(json.dumps(cfg,indent=2)+'\n');digest=hashlib.sha256(p.read_bytes()).hexdigest()
 if not(f/'DONE.json').exists():
  cmd=[str(W/'ActualProcessor'),str(p),str(f)];r=subprocess.run(cmd,cwd=R,capture_output=True,text=True)
  if r.returncode:raise RuntimeError((id,r.returncode,r.stderr[-600:]))
  for n in ['events.csv','states.jsonl']:
   x=f/n
   with gzip.open(str(x)+'.gz','wb')as z:z.write(x.read_bytes())
   x.unlink()
  (f/'DONE.json').write_text(json.dumps(dict(command=cmd,input_sha256=digest,stdout=r.stdout),indent=2)+'\n')
 else:assert json.loads((f/'DONE.json').read_text())['input_sha256']==digest
 old=A/'measurements/600748d'/id;a=rows(old);b=rows(f);eq=a==b;ha=harmony(old);hb=harmony(f);za,ea=zero(a);zb,eb=zero(b);an=collections.Counter(x for x in a if x[1]&240 in[128,144]);bn=collections.Counter(x for x in b if x[1]&240 in[128,144]);removed=list((an-bn).elements());added=list((bn-an).elements());counters=collections.Counter(b)
 result=dict(id=id,style=c['style'],path=c['path'],z=c['z'],equal=eq,harmony_equal=ha==hb,note_multiset_equal=an==bn,before_sha256=hashlib.sha256(gzip.open(old/'events.csv.gz','rb').read()).hexdigest(),after_sha256=hashlib.sha256(gzip.open(f/'events.csv.gz','rb').read()).hexdigest(),before_zeros=za,after_zeros=zb,before_ledger_errors=ea,ledger_errors=eb,changed_note_channels=sorted({x[1]%16+1 for x in removed+added}),new_note_messages=len(added),removed_note_messages=len(removed))
 if not eq:
  with gzip.open(f/'differences.json.gz','wt')as g:json.dump(dict(removed_notes=removed,added_notes=added,removed_cc=list((collections.Counter(x for x in a if x[1]&240==176)-counters).elements()),added_cc=list((collections.Counter(x for x in b if x[1]&240==176)-collections.Counter(a)).elements())),g)
 return result
results=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:
 for i,r in enumerate(pool.map(one,cases)):
  results.append(r)
  if i%60==0:print(phase,i+1,'/1649 exact',sum(x['equal']for x in results),'harmonic changes',sum(not x['harmony_equal']for x in results),flush=True)
(O/'RESULTS.json').write_text(json.dumps(results,indent=2)+'\n');(O/'BUILD.json').write_bytes((W/'BUILD.json').read_bytes())
for n in ['build.log','link.map']:
 with gzip.open(O/(n+'.gz'),'wb')as f:f.write((W/n).read_bytes())
print('DONE',phase,'exact',sum(r['equal']for r in results),'harmony',sum(r['harmony_equal']for r in results),'zeros',sum(len(r['after_zeros'])for r in results),'ledger',sum(len(r['ledger_errors'])for r in results),flush=True)
if phase=='gui':assert all(r['equal']and r['harmony_equal']for r in results)
