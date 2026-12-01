"""Targeted unchanged-normal-style proof for task 08; no platform/CI suite."""
import argparse, hashlib, json, subprocess
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--before',required=True);p.add_argument('--after',required=True);p.add_argument('--output',required=True);a=p.parse_args()
rows=[]
for style in range(8):
    for path in (0,1,2,5):
        for density in (0.25,1):
            args=[str(style),str(path),'16','1','480','1','.1','0','0','0',str(density)]
            old=subprocess.run([a.before,*args],capture_output=True,check=True)
            new=subprocess.run([a.after,*args],capture_output=True,check=True)
            assert old.stdout==new.stdout,(style,path,density)
            rows.append(dict(style=style,path=path,density=density,bars=16,events=len(new.stdout.splitlines()),sha256=hashlib.sha256(new.stdout).hexdigest()))
    print('Unchanged normal style',style,flush=True)
Path(a.output).write_text(json.dumps(dict(base='d6d4e29',sample_rate=48000,bpm=100,key='D',byte_exact_cases=len(rows),cases=rows),indent=2)+'\n')
