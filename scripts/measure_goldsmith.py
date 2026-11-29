"""Profile-specific real-time observation, not a general optimization project.
Usage: python scripts/measure_goldsmith.py ENGINE [PROCESSOR]
Wait for builds before drawing scheduling conclusions from wall-clock peaks.
"""
from pathlib import Path
import json,subprocess,sys
ROOT=Path(__file__).resolve().parents[1];F=ROOT/'docs/research/jerry-goldsmith';engine=Path(sys.argv[1]).resolve();processor=Path(sys.argv[2]).resolve()if len(sys.argv)>2 else None
with (F/'P1_PERFORMANCE.jsonl').open('w')as f:
 for kind,binary in [('engine',engine)]+([('processor',processor)]if processor else []):
  for repetition in range(2):
   for block in (64,128,256,512,1024):
    for scenario in (0,2,3,4,6):
     args=[6,0,block,scenario,32,1]+([0,0]if kind=='processor'else [])
     r=subprocess.run([str(binary),*map(str,args)],check=True,capture_output=True,text=True)
     for line in r.stdout.splitlines():
      row=json.loads(line);row.update(kind=kind,repetition=repetition);f.write(json.dumps(row,separators=(',',':'))+'\n');f.flush()
   for scenario in (2,3):
    args=[6,0,128,scenario,128,4]+([0,0]if kind=='processor'else [])
    r=subprocess.run([str(binary),*map(str,args)],check=True,capture_output=True,text=True)
    for line in r.stdout.splitlines():
     row=json.loads(line);row.update(kind=kind,repetition=repetition);f.write(json.dumps(row,separators=(',',':'))+'\n');f.flush()
   print(kind,repetition,'complete',flush=True)
