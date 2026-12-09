"""Purposeful natural production cases, not a catalog-index audition or acceptance quota."""
from pathlib import Path
import subprocess,json,gzip,shutil,hashlib,os,argparse,time
ROOT=Path(__file__).resolve().parents[4];OUT=ROOT/'docs/research/orchestral-intelligence/measurements';p=argparse.ArgumentParser(description=__doc__);p.add_argument('probe',type=Path);p.add_argument('--smoke',action='store_true');a=p.parse_args();field=OUT.parent/'inputs/CUSTOM-Referenz.stromscore-field'
cases=[]
for style in range(12):
 for z in [0,.5,1]:
  for path in range(9):cases.append(dict(style=style,path=path,z=z,seed=23,bars=32 if path<5 else 64,jam=0))
 cases.append(dict(style=style,path=2,z=.5,seed=23,bars=256,jam=0))
 cases.append(dict(style=style,path=2,z=.5,seed=7,bars=64,jam=0))
for path in [5,7,8]:
 for z in [0,.5,1]:cases.append(dict(style=10,path=path,z=z,seed=23,bars=64,jam=1))
if a.smoke:cases=cases[:1]
results=[];start=time.time();OUT.mkdir(exist_ok=True)
for i,c in enumerate(cases):
 name=f"s{c['style']}-p{c['path']}-z{c['z']}-seed{c['seed']}-b{c['bars']}-j{c['jam']}";dest=OUT/name
 if not(dest/'meta.json').exists():
  dest.mkdir(exist_ok=True);cmd=[str(a.probe.resolve()),str(c['style']),str(c['path']),str(c['z']),str(c['seed']),str(c['bars']),str(dest),str(field),str(c['jam'])]
  process=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,check=True)
  for file in ['events.csv','states.jsonl']:
   data=(dest/file).read_bytes()
   with gzip.open(str(dest/file)+'.gz','wb')as f:f.write(data)
   (dest/file).unlink()
  (dest/'meta.json').write_text(json.dumps({**c,'case':name,'unforced':True,'command':cmd,'stdout':process.stdout,'sr':48000,'block':256,'bpm':100,'key':2,'auto_articulations':True,'density':1,'build_and_drive':False},indent=2)+'\n')
 results.append(name)
 if i%24==0:print(i+1,'/',len(cases),round(time.time()-start,1),'s',flush=True)
(OUT/'cases.json').write_text(json.dumps(results,indent=2)+'\n');print(len(results),'natural cases; no product modification',flush=True)
