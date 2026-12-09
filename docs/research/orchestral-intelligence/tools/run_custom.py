"""Additional evidence using existing actually captured mixed-source fields, without constructing materials."""
from pathlib import Path
import subprocess,json,gzip
ROOT=Path(__file__).resolve().parents[4];OUT=ROOT/'docs/research/orchestral-intelligence';M=OUT/'measurements';exe='/workspace/work/oi-diagnostics/ProductionProbe';cases=json.loads((M/'cases.json').read_text())
for fieldname in ['CUSTOM-Mix5','CUSTOM-Mix8']:
 for path in [2,7,8]:
  for z in [0,.5,1]:
   for jam in [0,1]:
    name=f'{fieldname}-p{path}-z{z}-j{jam}';dest=M/name;field=OUT/'inputs'/(fieldname+'.stromscore-field')
    if not(dest/'meta.json').exists():
     dest.mkdir(exist_ok=True);cmd=[exe,'10',str(path),str(z),'23','64',str(dest),str(field),str(jam)]
     r=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,check=True)
     for file in ['events.csv','states.jsonl']:
      with gzip.open(str(dest/file)+'.gz','wb')as f:f.write((dest/file).read_bytes())
      (dest/file).unlink()
     (dest/'meta.json').write_text(json.dumps({'case':name,'style':10,'path':path,'z':z,'seed':23,'bars':64,'jam':jam,'field':fieldname,'command':cmd,'stdout':r.stdout,'sr':48000,'block':256,'bpm':100,'key':2,'auto_articulations':True,'density':1,'unforced':True},indent=2)+'\n')
    if name not in cases:cases.append(name)
(M/'cases.json').write_text(json.dumps(cases,indent=2)+'\n');print(len(cases),'total natural cases')
