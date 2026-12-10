from pathlib import Path
import subprocess,os,json,statistics
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/development/4.1/startup-performance';W=Path('/workspace/work/startup-lab');O=D/'peak-replay';O.mkdir(exist_ok=True)
cfg=json.loads((D/'measurements-final/current/s0-b64-sr48000-r2/input.json').read_text());target=344064;env=os.environ|{'LD_LIBRARY_PATH':'/workspace/work/sysroot/usr/lib/x86_64-linux-gnu','XDG_CONFIG_HOME':'/workspace/work/config','XDG_CACHE_HOME':'/workspace/work/cache','DISPLAY':':99'};os.sched_setaffinity(0,{min(os.sched_getaffinity(0))});results=[]
for rep in range(10):
 hashes=[]
 for phase in(('current','startup-rank')if rep%2==0 else('startup-rank','current')):
  out=O/phase/str(rep);out.mkdir(parents=True,exist_ok=True);p=out/'input.json';p.write_text(json.dumps(cfg,indent=2)+'\n');run=subprocess.run([str(W/phase/'AuditRunner'),str(p),str(out)],env=env,capture_output=True,text=True);assert run.returncode==0,(phase,rep,run.stderr[-500:]);t=json.loads((out/'timing.json').read_text());hashes.append(t['hash']);hit=next((v for v in t['peaks']if v['sample']==target),None);results.append(dict(phase=phase,rep=rep,timing=t,target_sample=target,target_peak=hit,target_cpu_upper_bound_us=hit['cpu_us']if hit else min(v['cpu_us']for v in t['peaks'])))
 assert len(set(hashes))==1,(rep,hashes)
(O/'RESULTS.json').write_text(json.dumps(results,indent=2)+'\n')
for phase in('current','startup-rank'):
 rr=[r for r in results if r['phase']==phase];print(phase,'target bound range',min(r['target_cpu_upper_bound_us']for r in rr),max(r['target_cpu_upper_bound_us']for r in rr),'all maximum range',min(r['timing']['cpu']['max']for r in rr),max(r['timing']['cpu']['max']for r in rr),flush=True)
(O/'SUMMARY.json').write_text(json.dumps(dict(runs=len(results),ordered_hash_mismatches=0,target_sample=target),indent=2)+'\n')
