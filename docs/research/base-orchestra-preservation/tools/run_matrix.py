"""Direct replay of identical public inputs against 600748d and frozen current5.
97f5f0f is freshly replayed for every difference to separate OC from Refinement I.
"""
from pathlib import Path
import subprocess,json,gzip,csv,hashlib,collections,time,os,concurrent.futures
ROOT=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());OUT=ROOT/'docs/research/base-orchestra-preservation';WORK=Path('/workspace/work/base-preservation');cases=json.loads((OUT/os.environ.get('STROMSCORE_PRESERVATION_PLAN','CASES.json')).read_text());start=time.time();result=[]
def read(folder):
 return [tuple(map(int,[r['sample'],r['status'],r['note'],r['value']]))for r in csv.DictReader(gzip.open(folder/'events.csv.gz','rt'))]
def run(ref,c):
 folder=OUT/'measurements'/ref/c['id'];folder.mkdir(exist_ok=True,parents=True)
 if not(folder/'DONE.json').exists():
  command=[str(WORK/ref/'ProductionComparison'),str(OUT/'inputs'/(c['id']+'.json')),str(folder)]
  r=subprocess.run(command,cwd=ROOT,capture_output=True,text=True)
  if r.returncode:raise RuntimeError((c['id'],ref,r.returncode,r.stderr[-600:]))
  for name in ['events.csv','states.jsonl']:
   f=folder/name
   with gzip.open(str(f)+'.gz','wb')as z:z.write(f.read_bytes())
   f.unlink()
  (folder/'DONE.json').write_text(json.dumps({'source':ref,'input_sha256':hashlib.sha256((OUT/'inputs'/(c['id']+'.json')).read_bytes()).hexdigest(),'command':command,'stdout':r.stdout},indent=2)+'\n')
 return folder

def states(folder):
 data=[json.loads(line)for line in gzip.open(folder/'states.jsonl.gz','rt')]
 return [(r['sample'],r['q'],r['playing'],r['harmony'])for r in data]
def summary(rows):
 held={};errors=[];zeros=[];attacks=collections.Counter();gates=[]
 for at,s,n,v in rows:
  kind=s&240;key=(s%16+1,n)
  if kind==144 and v:
   if key in held:errors.append(('duplicate',at,*key))
   held[key]=(at,v);attacks[key[0]]+=1
  elif kind in[128,144]:
   if key not in held:errors.append(('orphan',at,*key));continue
   begin,vel=held.pop(key);gates.append((begin,at,*key,vel))
   if begin==at:zeros.append((at,*key,vel))
 errors.extend(('dangling',*k)for k in held)
 return dict(ledger_errors=errors,zero_gates=zeros,attacks=dict(attacks),gates=gates)
def compare_case(c):
 old=run('600748d',c);new=run('056b185',c);a=read(old);b=read(new);exact=a==b;ha=states(old);hb=states(new);sa=summary(a);sb=summary(b)
 ln=[x for x in a if x[1]&240 in[128,144]];rn=[x for x in b if x[1]&240 in[128,144]];lc=collections.Counter(ln);rc=collections.Counter(rn);removed=list((lc-rc).elements());added=list((rc-lc).elements())
 causal=None
 if not exact or ha!=hb:
  mid=run('97f5f0f',c);m=read(mid);hm=states(mid);causal=dict(pre_refinement_equals_4x=m==a,pre_refinement_harmony_equals_4x=hm==ha,current_equals_pre_refinement=b==m)
  with gzip.open(new/'differences.json.gz','wt')as f:json.dump({'removed_note_messages':removed,'added_note_messages':added,'before_gates':sa['gates'],'after_gates':sb['gates'],'before_cc':[x for x in a if x[1]&240==176],'after_cc':[x for x in b if x[1]&240==176]},f)
 r=dict(id=c['id'],style=c['style'],path=c['path'],z=c['z'],equal=exact,harmony_equal=ha==hb,note_sequence_equal=ln==rn,note_multiset_equal=lc==rc,changed_note_channels=sorted({x[1]%16+1 for x in removed+added}),changed_cc_channels=sorted({ch for ch in range(1,17)if [x for x in a if x[1]&240==176 and x[1]%16+1==ch]!=[x for x in b if x[1]&240==176 and x[1]%16+1==ch]}),before_sha256=hashlib.sha256(gzip.open(old/'events.csv.gz','rb').read()).hexdigest(),after_sha256=hashlib.sha256(gzip.open(new/'events.csv.gz','rb').read()).hexdigest(),before_zeros=sa['zero_gates'],after_zeros=sb['zero_gates'],ledger_errors=sb['ledger_errors'],before_ledger_errors=sa['ledger_errors'],causal=causal)
 return r
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:
 for i,r in enumerate(pool.map(compare_case,cases)):
  result.append(r)
  if i%48==0:
   print(i+1,'/',len(cases),'exact',sum(x['equal']for x in result),'harmony_changes',sum(not x['harmony_equal']for x in result),round(time.time()-start,1),'s',flush=True)
   (OUT/os.environ.get('STROMSCORE_PRESERVATION_PROGRESS','PROGRESS.json')).write_text(json.dumps({'processed':len(result),'total':len(cases),'last':r['id'],'unexpected_pre_refinement_cases':[x['id']for x in result if x['causal']and not x['causal']['pre_refinement_equals_4x']]},indent=2)+'\n')
(OUT/os.environ.get('STROMSCORE_PRESERVATION_RESULTS','RESULTS.json')).write_text(json.dumps(result,indent=2)+'\n');print('DONE exact',sum(x['equal']for x in result),'/',len(result),'harmony_changes',sum(not x['harmony_equal']for x in result),flush=True)
