"""Serial, quiescent actual-processor matrix. Do not run alongside builds/tests.
Usage: python scripts/measure_production_realtime.py PROBE OUTPUT.jsonl
Rates/block sizes/scenarios/instances are explicit in every raw record.
"""
from pathlib import Path
import itertools,json,subprocess,sys,time,os
exe=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]);out.parent.mkdir(parents=True,exist_ok=True)
contexts=[(p,0)for p in range(7)]+[(0,1)]
cases=[(p,g,b,s,32,1,0,0,sr,int(s==6),int(s==6))for(p,g),sr,b,s in itertools.product(contexts,(44100,48000),(64,128,256,512,1024),range(7))]
# Full twelve-lane drums + CC supplement; no averaging of quantiles across cases.
cases +=[(p,g,b,3,32,1,0,0,sr,1,1)for(p,g),sr,b in itertools.product(contexts,(44100,48000),(64,128,256,512,1024))]
cases +=[(p,g,128,3,128,4,parallel,0,48000,1,1)for(p,g),parallel in itertools.product(contexts,(0,1))]
cases +=[(p,g,128,3,8,1,1,1,48000,1,1)for p,g in contexts]
with out.open('w')as f:
 for repetition in range(2):
  sequence=cases if repetition==0 else list(reversed(cases))
  for i,a in enumerate(sequence):
   started=time.monotonic();r=subprocess.run([str(exe),*map(str,a)],capture_output=True,text=True,check=True)
   rows=[json.loads(line)for line in r.stdout.splitlines()];assert len(rows)==a[5]
   assert len({v['digest']for v in rows})==1,('instance dependence',a)
   for row in rows:row.update(repetition=repetition,measurement='actual_processor',process_wall_seconds=time.monotonic()-started);f.write(json.dumps(row,separators=(',',':'))+'\n')
   f.flush()
   if i%40==0:print(repetition,i,len(sequence),flush=True)
print('Isolated matrix completed',len(cases)*2,'runs',flush=True)
