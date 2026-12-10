"""One final bounded candidate; measure before authorizing any full replay/build."""
from pathlib import Path
import subprocess,os,json,csv,statistics,time
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/development/4.1/startup-performance';W=Path('/workspace/work/startup-lab');O=D/'rank-pilot';O.mkdir(exist_ok=True)
while not(W/'startup-rank/BUILD.json').exists():time.sleep(2)
env=os.environ|{'LD_LIBRARY_PATH':'/workspace/work/sysroot/usr/lib/x86_64-linux-gnu','XDG_CONFIG_HOME':'/workspace/work/config','XDG_CACHE_HOME':'/workspace/work/cache','DISPLAY':':99'};os.sched_setaffinity(0,{min(os.sched_getaffinity(0))});results=[]
for rep in range(3):
 for s in range(12):
  for point,(x,y,z)in enumerate(((0,0,0),(.17,.335,.5),(.8,.9,1))):
   phases=['current','startup-chase','startup-rank'];phases=phases[(s+rep)%3:]+phases[:(s+rep)%3];hashes=[]
   for phase in phases:
    case=f's{s}-p{point}-r{rep}';out=O/phase/case;out.mkdir(parents=True,exist_ok=True);cfg=dict(style=s,block=64,sr=48000,bpm=100,seed=23,x=x,y=y,z=z,capture=False,inspect=False,reload=True,bars=1,field='/workspace/work/stromscore-4.1/docs/development/4.1/musical-painter/comparison-inputs/CUSTOM-Mix8.stromscore-field');p=out/'input.json';p.write_text(json.dumps(cfg,indent=2)+'\n')
    run=subprocess.run([str(W/phase/'AuditRunner'),str(p),str(out)],env=env,capture_output=True,text=True);assert run.returncode==0,(phase,case,run.stderr[-500:]);t=json.loads((out/'timing.json').read_text());starts=list(csv.DictReader((out/'startup.csv').open()));hashes.append(t['hash']);results.append(dict(phase=phase,case=case,style=s,point=point,rep=rep,timing=t,first_cpu_us=float(starts[0]['cpu_us']),sum32_cpu_us=sum(float(v['cpu_us'])for v in starts)))
   assert len(set(hashes))==1,(case,hashes)
 (O/'RESULTS.json').write_text(json.dumps(results,indent=2)+'\n');print('rep',rep,'complete',flush=True)
for s in range(12):
 print(s,[(phase,round(statistics.median(r['first_cpu_us']for r in results if r['phase']==phase and r['style']==s and r['point']==1),1))for phase in('current','startup-chase','startup-rank')],flush=True)
(O/'SUMMARY.json').write_text(json.dumps(dict(runs=len(results),ordered_hash_mismatches=0),indent=2)+'\n')
