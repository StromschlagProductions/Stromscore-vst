"""Focused ordered event/state proof for the bounded Chase change, including sub-tick starts."""
from pathlib import Path
import subprocess,os,json,hashlib,gzip,shutil,csv
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/development/4.1/startup-performance';W=Path('/workspace/work/startup-lab');O=D/'focused-rank';O.mkdir(exist_ok=True)
env=os.environ|{'LD_LIBRARY_PATH':'/workspace/work/sysroot/usr/lib/x86_64-linux-gnu','XDG_CONFIG_HOME':'/workspace/work/config','XDG_CACHE_HOME':'/workspace/work/cache','DISPLAY':':99'}
field='/workspace/work/stromscore-4.1/docs/development/4.1/musical-painter/comparison-inputs/CUSTOM-Mix8.stromscore-field';results=[]
for s in range(12):
 for swing in(0,.5,1):
  for start in(0,.0001,.125,17.2501):
   id=f's{s}-swing{swing}-start{start}';cfg=dict(style=s,block=64,sr=48000,bpm=100,seed=23,z=.9,capture=True,inspect=True,reload=True,field=field,params={'swing':swing},sections=[dict(hostQ=start,duration=2),dict(hostQ=start+2,duration=.05,playing=False),dict(hostQ=start+2,duration=2),dict(hostQ=0,duration=2),dict(hostQ=17.2501,duration=2),dict(hostQ=3.375,duration=2),dict(hostQ=1.0,duration=2),dict(hostQ=1.0,duration=2)])
   data={}
   for phase in('current','startup-rank'):
    out=W/phase/'focused'/id;out.mkdir(parents=True,exist_ok=True);p=out/'input.json';p.write_text(json.dumps(cfg,indent=2)+'\n');run=subprocess.run([str(W/phase/'AuditRunner'),str(p),str(out)],env=env,capture_output=True,text=True);assert run.returncode==0,(id,phase,run.stderr[-500:]);data[phase]=[(out/f).read_bytes()for f in('events.csv','states.jsonl')]
   same=data['current']==data['startup-rank'];events=data['current'][0];rows=list(csv.DictReader(events.decode().splitlines()));first=next((int(v['sample'])for v in rows if int(v['status'])&240==144 and int(v['value'])>0),None)
   results.append(dict(id=id,events_equal=data['current'][0]==data['startup-rank'][0],states_equal=data['current'][1]==data['startup-rank'][1],first_note_on_sample=first,event_sha256=hashlib.sha256(events).hexdigest(),events=len(rows)))
   # Keep complete ordered evidence for representative starts and any difference.
   keep=(s in(1,2,3,8,10)and swing in(0,1)and start in(0,.0001))or not same
   for phase in data:
    if keep:
     dst=O/id/phase;dst.mkdir(parents=True,exist_ok=True)
     for f,b in zip(('events.csv','states.jsonl'),data[phase]):
      with gzip.open(dst/(f+'.gz'),'wb')as g:g.write(b)
    shutil.rmtree(W/phase/'focused'/id)
   (O/'RESULTS.json').write_text(json.dumps(results,indent=2)+'\n')
   if len(results)%24==0:print(len(results),sum(v['events_equal']and v['states_equal']for v in results),flush=True)
summary=dict(cases=len(results),events_equal=sum(v['events_equal']for v in results),states_equal=sum(v['states_equal']for v in results),failures=[v for v in results if not(v['events_equal']and v['states_equal'])]);(O/'SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n');assert not summary['failures'],summary
