"""Independent focused confirmation: repeated new processors and full first-32-block windows."""
from pathlib import Path
import subprocess,os,json,csv,statistics
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/development/4.1/startup-performance';W=Path('/workspace/work/startup-lab');O=D/'confirmation-final';O.mkdir(exist_ok=True)
env=os.environ|{'LD_LIBRARY_PATH':'/workspace/work/sysroot/usr/lib/x86_64-linux-gnu','XDG_CONFIG_HOME':'/workspace/work/config','XDG_CACHE_HOME':'/workspace/work/cache','DISPLAY':':99'};os.sched_setaffinity(0,{min(os.sched_getaffinity(0))});results=[]
configs=[(s,b,sr,x,y,z,5)for s in range(12)for b in(64,128)for sr in(48000,)for x,y,z in((0,0,0),(.8,.9,1))]+[(s,64,48000,.17,.335,0,20)for s in(2,3,8,10)]
for ci,(s,b,sr,x,y,z,reps)in enumerate(configs):
 for rep in range(reps):
  case=f'c{ci}-r{rep}';data={}
  for phase in(('current','startup-rank')if rep%2==0 else('startup-rank','current')):
   out=O/phase/case;out.mkdir(parents=True,exist_ok=True);cfg=dict(style=s,block=b,sr=sr,bpm=100,seed=23,x=x,y=y,z=z,capture=False,inspect=False,reload=True,bars=2,field='/workspace/work/stromscore-4.1/docs/development/4.1/musical-painter/comparison-inputs/CUSTOM-Mix8.stromscore-field');p=out/'input.json';p.write_text(json.dumps(cfg,indent=2)+'\n')
   if not(out/'timing.json').exists():
    run=subprocess.run([str(W/phase/'AuditRunner'),str(p),str(out)],env=env,capture_output=True,text=True);assert run.returncode==0,(phase,case,run.stderr[-500:])
   t=json.loads((out/'timing.json').read_text());starts=list(csv.DictReader((out/'startup.csv').open()));data[phase]=t['hash'];results.append(dict(phase=phase,case=case,style=s,block=b,sr=sr,x=x,y=y,z=z,rep=rep,timing=t,first_cpu_us=float(starts[0]['cpu_us']),first_wall_us=float(starts[0]['wall_us']),cpu_sum32_us=sum(float(v['cpu_us'])for v in starts),max_next31_cpu_us=max(float(v['cpu_us'])for v in starts[1:])))
  assert data['current']==data['startup-rank'],case
 (O/'RESULTS.json').write_text(json.dumps(results,indent=2)+'\n');print('config',ci+1,len(configs),'runs',len(results),flush=True)
(O/'SUMMARY.json').write_text(json.dumps(dict(runs=len(results),ordered_hash_pairs=len(results)//2,ordered_hash_mismatches=0),indent=2)+'\n')
