"""Sequential, alternating uninstrumented callback measurements. Do not run beside builds/tests."""
from pathlib import Path
import subprocess,os,json,sys,platform,statistics,time
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/development/4.1/performance-refinement';W=Path('/workspace/work/performance-refinement-lab');suite=sys.argv[1];O=D/'measurements'/suite;O.mkdir(parents=True,exist_ok=True)
env=os.environ|{'DISPLAY':':99','XDG_CONFIG_HOME':'/workspace/work/config','XDG_CACHE_HOME':'/workspace/work/cache','LD_LIBRARY_PATH':'/workspace/work/sysroot/usr/lib/x86_64-linux-gnu'}
common=dict(seed=23,bpm=100,sr=48000,block=64,bars=16,capture=False,inspect=False,field='/workspace/work/stromscore-4.1/docs/development/4.1/musical-painter/comparison-inputs/CUSTOM-Mix8.stromscore-field')
cases=[];phases=['baseline','a1','a2'];repeats=3
if suite in ['confirm-pinned','confirm-start']:
 phases=['baseline','a2-only'];repeats=5 if suite=='confirm-pinned'else 20
 if suite=='confirm-pinned':
  for style,z in [(0,0.),(2,0.),(2,1.),(3,0.),(6,0.),(6,1.),(8,0.),(10,0.)]:cases.append((f's{style}-z{z}',common|dict(style=style,path=5,z=z)))
 else:
  for style in [2,3,8]:cases.append((f's{style}-startup',common|dict(style=style,x=.17,y=.335,z=.5,sections=[dict(duration=64/(48000*.6),hostQ=0)])))
elif suite=='a3-pilot':
 phases=['a2','a3-note'];repeats=5
 for s in [0,1,2,3,6,7]:
  for path in [0,5]:cases.append((f's{s}-p{path}',common|dict(style=s,path=path,z=.5)))
else:
 if suite=='final-a2':phases=['baseline','a2-only']
 for s in range(12):
  for path in [0,5]:cases.append((f's{s}-64-p{path}',common|dict(style=s,path=path,z=0.)))
  cases.append((f's{s}-128-fast',common|dict(style=s,path=5,z=1.,block=128)))
  cases.append((f's{s}-startup',common|dict(style=s,x=.17,y=.335,z=.5,sections=[dict(duration=64/(48000*.6),hostQ=0)])))
 for s in [2,3,6,8]:cases.append((f's{s}-64-extreme',common|dict(style=s,path=5,z=1.)))
 for s in [2,3,6,8,10]:
  cases.append((f's{s}-44100-fast',common|dict(style=s,sr=44100,path=5,z=1.)))
 for s in [2,3,10]:cases.append((f's{s}-long-static',common|dict(style=s,path=0,z=.5,bars=128)))
 cases.append(('four-instances',common|dict(style=2,path=5,z=.5,instances=4)))
 cases.append(('transport',common|dict(style=2,path=5,z=.5,sections=[dict(duration=8,hostQ=0),dict(duration=2,hostQ=8,playing=False),dict(duration=8,hostQ=8),dict(duration=8,hostQ=0),dict(duration=8,hostQ=4)])))
 cases.append(('profiles',common|dict(style=0,path=5,z=.5,styleCycle=True)))
(O/'PLAN.json').write_text(json.dumps(dict(suite=suite,phases=phases,repeats=repeats,cases=[dict(id=id,config=c)for id,c in cases],platform=platform.platform(),cpu=Path('/proc/cpuinfo').read_text().split('model name')[1].split('\n')[0],affinity_cpu=min(os.sched_getaffinity(0))if suite.startswith('confirm-')else None,note='No profiling counters; no internal inspection or CSV/state I/O; same callback clocks and full ordered MIDI/CC hash after callback. Sequential jobs; alternating phase order.'),indent=2)+'\n')
results=[]
for rep in range(repeats):
 for ci,(id,cfg)in enumerate(cases):
  order=phases[(rep+ci)%len(phases):]+phases[:(rep+ci)%len(phases)]
  for phase in order:
   name=f'{id}-r{rep}-{phase}';p=O/(name+'.json')
   if p.exists():record=json.loads(p.read_text())
   else:
    work=W/'timing'/name;work.mkdir(parents=True,exist_ok=True);input=work/'input.json';input.write_text(json.dumps(cfg));started=time.time();subprocess.run([str(W/phase/'AuditRunner'),str(input),str(work)],env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True,preexec_fn=(lambda:os.sched_setaffinity(0,{min(os.sched_getaffinity(0))}))if suite.startswith('confirm-')else None)
    record=dict(id=id,repeat=rep,phase=phase,started_utc=started,**json.loads((work/'timing.json').read_text()));p.write_text(json.dumps(record,indent=2)+'\n')
    import shutil;shutil.rmtree(work)
   results.append(record)
  hashes={r['hash']for r in results if r['id']==id and r['repeat']==rep};assert len(hashes)==1,(id,rep,hashes)
  print(suite,rep+1,ci+1,len(cases),id,flush=True)
summary=[]
for id,cfg in cases:
 row=dict(id=id,config=cfg,phases={})
 for phase in phases:
  rows=[r for r in results if r['id']==id and r['phase']==phase];row['phases'][phase]=dict(cpu={k:statistics.median(r['cpu'][k]for r in rows)for k in rows[0]['cpu']},wall={k:statistics.median(r['wall'][k]for r in rows)for k in rows[0]['wall']},worst_cpu_us=max(r['cpu']['max']for r in rows),worst_wall_us=max(r['wall']['max']for r in rows),cpu_over=sum(r['cpu']['over_budget']for r in rows),wall_over=sum(r['wall']['over_budget']for r in rows),blocks=sum(r['blocks']for r in rows))
 summary.append(row)
(O/'SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n');print('completed',len(results),'runs',flush=True)
