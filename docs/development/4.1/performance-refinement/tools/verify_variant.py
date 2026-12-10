"""Full ordered real-processor comparisons, plus existing musical state observations."""
from pathlib import Path
import subprocess,sys,json,gzip,hashlib,copy,concurrent.futures,shutil,bisect
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/development/4.1/performance-refinement';phase=sys.argv[1];V=Path('/workspace/work/performance-refinement-lab')/phase;O=D/'validation'/phase;O.mkdir(exist_ok=True,parents=True)
BASE=Path('/workspace/work/stromscore-4.1/docs/development/4.1/musical-painter');AUD=Path('/workspace/work/stromscore-morphing-deep/docs/research/musical-morphing-deep-audit-4.1');env=__import__('os').environ|{'DISPLAY':':99','XDG_CONFIG_HOME':'/workspace/work/config','XDG_CACHE_HOME':'/workspace/work/cache','LD_LIBRARY_PATH':'/workspace/work/sysroot/usr/lib/x86_64-linux-gnu'}
plan=[]
for c in json.loads((BASE/'CASES.json').read_text()):plan.append(('reference',c,BASE/'validation/final/recordings'/c['id']))
for c in json.loads((AUD/'CASES.json').read_text()):plan.append(('audit',c['config']|{'id':c['id']},AUD/'recordings'/c['id']))
results={}
if(O/'RESULTS.json').exists():results={r['suite']+':'+r['id']:r for r in json.loads((O/'RESULTS.json').read_text())}
def read(path):return gzip.open(path,'rb').read()if str(path).endswith('.gz')else path.read_bytes()
def hash(b):return hashlib.sha256(b).hexdigest()
def normalize_fields(value):
 if isinstance(value,dict):
  for k,v in value.items():
   if k=='field'and not Path(v).is_absolute():value[k]=str(BASE/'comparison-inputs'/v)
   else:normalize_fields(v)
 elif isinstance(value,list):
  for v in value:normalize_fields(v)
def one(item):
 suite,c,ref=item;id=c['id'];key=suite+':'+id
 if key in results:return results[key]
 work=V/'verify'/suite/id;work.mkdir(parents=True,exist_ok=True);cfg=copy.deepcopy(c);normalize_fields(cfg);cfg['capture']=True;cfg['inspect']=True;p=work/'input.json';p.write_text(json.dumps(cfg,indent=2)+'\n');exe=V/('ActualProcessor'if suite=='reference'else'AuditRunner')
 r=subprocess.run([str(exe),str(p),str(work)],env=env,capture_output=True,text=True)
 if r.returncode:raise RuntimeError((key,r.returncode,r.stderr[-600:]))
 old=read(ref/('events.csv.gz'if suite=='reference'else'timing/events.csv.gz'));new=(work/'events.csv').read_bytes();same=old==new
 state_old=read(ref/('states.jsonl.gz'if suite=='reference'else('focused/states.jsonl.gz'if(ref/'focused/states.jsonl.gz').exists()else'diagnostic/states.jsonl.gz')));state_new=(work/'states.jsonl').read_bytes()
 if suite=='reference':state_equal=state_old==state_new
 else:
  a=[json.loads(line)for line in state_old.splitlines()];b=[json.loads(line)for line in state_new.splitlines()];bySample={v['sample']:v for v in b};state_equal=all(v['sample']in bySample and all(bySample[v['sample']].get(k)==x for k,x in v.items())for v in a)
  # Newer read-only snapshots also contain root/type/full slots. Extra observation
  # points must agree with the baseline's unchanged musical projection as well.
  ignored={'tick','sample','q','x','y','z'};keys=set(a[0])-ignored;samples=[v['sample']for v in a]
  for v in b:
   i=bisect.bisect_right(samples,v['sample'])-1
   if i>=0 and any(v.get(k)!=a[i].get(k)for k in keys):state_equal=False;break
 export_equal=True
 if(ref/'export.mid').exists():export_equal=(work/'export.mid').exists()and(work/'export.mid').read_bytes()==(ref/'export.mid').read_bytes()
 result=dict(suite=suite,id=id,source_commit=json.loads((V/'BUILD.json').read_text())['source_commit'],events_equal=same,states_equal=state_equal,export_equal=export_equal,export_compared=(ref/'export.mid').exists(),reference_event_sha256=hash(old),candidate_event_sha256=hash(new),reference_state_sha256=hash(state_old),candidate_state_sha256=hash(state_new),event_lines=new.count(b'\n')-1)
 if same and state_equal and export_equal:shutil.rmtree(work)
 else:
  target=O/'differences'/suite/id;target.mkdir(parents=True,exist_ok=True)
  for f in work.iterdir():
   if f.is_file():
    with f.open('rb')as a,gzip.open(target/(f.name+'.gz'),'wb')as b:shutil.copyfileobj(a,b)
 return result
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:
 for i,r in enumerate(pool.map(one,plan),1):
  results[r['suite']+':'+r['id']]=r
  if i%50==0 or i==len(plan):
   ordered=list(results.values());(O/'RESULTS.json').write_text(json.dumps(ordered,indent=2)+'\n');print(phase,i,len(plan),'events',sum(x['events_equal']for x in ordered),'states',sum(x['states_equal']for x in ordered),'export',sum(x['export_equal']for x in ordered),flush=True)
ordered=list(results.values());summary=dict(phase=phase,cases=len(ordered),events_equal=sum(r['events_equal']for r in ordered),states_equal=sum(r['states_equal']for r in ordered),export_equal=sum(r['export_equal']for r in ordered),export_file_comparisons=sum(r.get('export_compared',False)for r in ordered),export_files_equal=sum(r.get('export_compared',False)and r['export_equal']for r in ordered),failures=[r for r in ordered if not(r['events_equal']and r['states_equal']and r['export_equal'])]);(O/'SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n');assert not summary['failures'],summary
