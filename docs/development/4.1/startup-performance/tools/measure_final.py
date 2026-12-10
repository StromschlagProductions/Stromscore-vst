"""Sequential, alternating real processBlock measurements. No profiler in measured code."""
from pathlib import Path
import subprocess,os,json,csv,statistics,sys,time,platform
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/development/4.1/startup-performance';W=Path('/workspace/work/startup-lab');O=D/'measurements-final';O.mkdir(exist_ok=True,parents=True)
env=os.environ|{'LD_LIBRARY_PATH':'/workspace/work/sysroot/usr/lib/x86_64-linux-gnu','XDG_CONFIG_HOME':'/workspace/work/config','XDG_CACHE_HOME':'/workspace/work/cache','DISPLAY':':99'}
field='/workspace/work/stromscore-4.1/docs/development/4.1/musical-painter/comparison-inputs/CUSTOM-Mix8.stromscore-field'
variants=['current','startup-chase','startup-rank'];count=int(sys.argv[1])if len(sys.argv)>1 else 5
# Existing musical styles retain their IDs; 10 is CUSTOM.
names=['Neutral','Barry','Herrmann','Williams','Morricone','DarkSynth','Goldsmith','PopRock','Shore','XMAS','CUSTOM','Americana']
playing=[0,2,4,6,8,10,12]
def config(style,block,sr):
 other=(style+1)%12
 if other==10:other=11
 normal=dict(faerbung=.17,intensitaet=.335,unruhe=.5,customUnruhe=.5);changed=dict(faerbung=.72,intensitaet=.88,unruhe=1,customUnruhe=1)
 specs=[('loaded-first-play',0,4,True,style,normal),('stop',4,.05,False,style,normal),('same-position-resume',4,2,True,style,normal),('stop',6,.05,False,style,normal),('project-home',0,2,True,style,normal),('stopped-xyz',2,.05,False,style,changed),('changed-xyz-play',2,2,True,style,changed),('stopped-style',4,.05,False,other,changed),('changed-style-play',4,2,True,other,changed),('stopped-original',6,.05,False,style,normal),('style-and-position-play',17.25,2,True,style,normal),('stopped-target',19.25,.05,False,style,normal),('backward-seek-play',3.375,2,True,style,normal)]
 return dict(style=style,block=block,sr=sr,bpm=100,seed=23,z=.5,capture=False,inspect=False,reload=True,field=field,sections=[dict(name=n,hostQ=q,duration=d,playing=p,style=s,point=point)for n,q,d,p,s,point in specs])
# CPU affinity is identical for every binary; allocations/hash/snapshots occur outside timed processBlock.
affinity=os.sched_getaffinity(0);cpu=min(affinity);os.sched_setaffinity(0,{cpu})
(O/'ENVIRONMENT.json').write_text(json.dumps(dict(platform=platform.platform(),cpu_model=next((x for x in Path('/proc/cpuinfo').read_text().splitlines()if x.startswith('model name')),''),affinity_before=sorted(affinity),measurement_cpu=cpu,cgroup_cpu_max=Path('/sys/fs/cgroup/cpu.max').read_text().strip(),runner='StartupRunner.cpp',repetitions=count,measured='CLOCK_THREAD_CPUTIME_ID and monotonic wall time around real processBlock; no instrumented Source'),indent=2)+'\n')
plan=[(s,b,r)for s in range(12)for b in (64,128)for r in(44100,48000)];results=[]
for rep in range(count):
 for ci,(s,b,r)in enumerate(plan):
  # Rotate order each repeat/config; historical comparisons are repeated at least three times.
  order=variants[(ci+rep)%len(variants):]+variants[:(ci+rep)%len(variants)]
  for phase in order:
   if phase in ('history600','preA2')and rep>=3:continue
   case=f's{s}-b{b}-sr{r}-r{rep}';out=O/phase/case;out.mkdir(parents=True,exist_ok=True);cfg=config(s,b,r);inp=out/'input.json';inp.write_text(json.dumps(cfg,indent=2)+'\n')
   if not(out/'timing.json').exists():
    p=subprocess.run([str(W/phase/'AuditRunner'),str(inp),str(out)],env=env,capture_output=True,text=True)
    if p.returncode:raise RuntimeError((phase,case,p.returncode,p.stderr[-500:]))
   timing=json.loads((out/'timing.json').read_text());starts=list(csv.DictReader((out/'startup.csv').open()));section=[]
   # All stopped sections fit entirely inside their captured windows. Remaining
   # callbacks are playing callbacks outside the startup windows.
   remaining=timing['blocks']-len(starts)
   timing['outside_startup_mean_cpu_us']=(timing['cpu']['mean']*timing['blocks']-sum(float(v['cpu_us'])for v in starts))/remaining
   startup_samples={int(float(v['sample']))for v in starts}
   for peak in timing['peaks']:peak['startup_window']=peak['sample']in startup_samples
   timing['captured_startup_cpu_over_budget']=sum(float(v['cpu_us'])>timing['budget_us']for v in starts)
   timing['captured_startup_wall_over_budget']=sum(float(v['wall_us'])>timing['budget_us']for v in starts)
   for i in playing:
    rows=[v for v in starts if int(float(v['section']))==i];assert rows,(phase,case,i)
    section.append(dict(index=i,name=cfg['sections'][i]['name'],first_cpu_us=float(rows[0]['cpu_us']),first_wall_us=float(rows[0]['wall_us']),cpu_sum32_us=sum(float(v['cpu_us'])for v in rows),cpu_max_next31_us=max([float(v['cpu_us'])for v in rows[1:]]or[0]),wall_max32_us=max(float(v['wall_us'])for v in rows),cpu_sum4_us=sum(float(v['cpu_us'])for v in rows[:4]),blocks=len(rows)))
   results.append(dict(phase=phase,case=case,style=s,style_name=names[s],block=b,sr=r,rep=rep,timing=timing,starts=section))
  if ci%12==11:print('rep',rep,'configs',ci+1,'runs',len(results),flush=True)
 (O/'RESULTS.json').write_text(json.dumps(results,indent=2)+'\n')
# Hash compares ordered MIDI bytes, sample positions and instance IDs. Full CSV proof is additional.
by={(v['phase'],v['case']):v for v in results};mismatch=[]
for v in results:
 if v['phase']in('startup-chase','startup-rank')and v['timing']['hash']!=by['current',v['case']]['timing']['hash']:mismatch.append((v['phase'],v['case']))
(O/'HASH_COMPARISON.json').write_text(json.dumps(dict(pairs=sum(v['phase']in('startup-chase','startup-rank')for v in results),mismatches=mismatch),indent=2)+'\n');assert not mismatch,mismatch
print('complete',len(results),flush=True)
