from pathlib import Path
import subprocess,os,json,csv,statistics
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/development/4.1/startup-performance';W=Path('/workspace/work/startup-lab');O=D/'control-confirmation';O.mkdir(exist_ok=True)
env=os.environ|{'LD_LIBRARY_PATH':'/workspace/work/sysroot/usr/lib/x86_64-linux-gnu','XDG_CONFIG_HOME':'/workspace/work/config','XDG_CACHE_HOME':'/workspace/work/cache','DISPLAY':':99'};os.sched_setaffinity(0,{min(os.sched_getaffinity(0))});results=[]
configs=[(0,0,0,0),(0,.17,.335,.5),(0,.8,.9,1),(5,.17,.335,.5),(6,.17,.335,.5),(10,.17,.335,.5)]
for rep in range(24):
 for ci,(s,x,y,z)in enumerate(configs):
  phases=['current','startup-chase','startup-rank'];phases=phases[(rep+ci)%3:]+phases[:(rep+ci)%3];hashes=[]
  for phase in phases:
   case=f'c{ci}-r{rep}';out=O/phase/case;out.mkdir(parents=True,exist_ok=True);cfg=dict(style=s,block=64,sr=48000,bpm=100,seed=23,x=x,y=y,z=z,capture=False,inspect=False,reload=True,bars=2,field='/workspace/work/stromscore-4.1/docs/development/4.1/musical-painter/comparison-inputs/CUSTOM-Mix8.stromscore-field');p=out/'input.json';p.write_text(json.dumps(cfg,indent=2)+'\n');run=subprocess.run([str(W/phase/'AuditRunner'),str(p),str(out)],env=env,capture_output=True,text=True);assert run.returncode==0,(phase,case,run.stderr[-500:]);t=json.loads((out/'timing.json').read_text());starts=list(csv.DictReader((out/'startup.csv').open()));hashes.append(t['hash']);results.append(dict(phase=phase,case=case,config=ci,style=s,x=x,y=y,z=z,rep=rep,timing=t,first_cpu_us=float(starts[0]['cpu_us']),sum32_cpu_us=sum(float(v['cpu_us'])for v in starts)))
  assert len(set(hashes))==1,(case,hashes)
 if rep%6==5:print('rep',rep,'complete',flush=True)
(O/'RESULTS.json').write_text(json.dumps(results,indent=2)+'\n')
for ci in range(len(configs)):
 print(configs[ci],[(p,round(statistics.median(r['first_cpu_us']for r in results if r['phase']==p and r['config']==ci),1),round(statistics.median(r['sum32_cpu_us']for r in results if r['phase']==p and r['config']==ci),1))for p in('current','startup-chase','startup-rank')],flush=True)
(O/'SUMMARY.json').write_text(json.dumps(dict(runs=len(results),ordered_hash_groups=len(results)//3,ordered_hash_mismatches=0),indent=2)+'\n')
