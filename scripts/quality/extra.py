#!/usr/bin/env python3
"""Read-only higher-unrest and orthogonal movement/control cases; no forced IDs."""
from pathlib import Path
import subprocess,sys,json,csv
before,after,target=sys.argv[1:];out=Path(target);records=[]
for label,exe in [('before',before),('final',after)]:
 d=out/label;d.mkdir(parents=True,exist_ok=True)
 for p in [8,9,11]:
  for path,mode in [(6,0),(7,0),(8,0),(9,0),(1,3)]:
   prefix=d/f'p{p}-w{path}-s23-m{mode}';args=[exe,str(p),str(path),'23',str(mode),'128',str(prefix)];subprocess.run(args,check=True,stdout=subprocess.DEVNULL)
   states=list(csv.DictReader(Path(str(prefix)+'-state.csv').open()));events=list(csv.DictReader(Path(str(prefix)+'-events.csv').open()));thoughts={(v['harmony'],v['origin'])for v in states};record=dict(stage=label,profile=p,path=path,mode=mode,bars=128,entries=len(thoughts),actual_harmonies=sorted({int(v['harmony'])for v in states}),note_ons=sum(v['type']=='0'and int(v['velocity'])>0 for v in events),command=args);records.append(record);print(label,p,path,mode,'balanced',flush=True)
(out/'SUMMARY.json').write_text(json.dumps(records,indent=2)+'\n')
