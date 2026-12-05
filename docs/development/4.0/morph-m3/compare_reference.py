"""Direct actual-event regression against the retained heard-reference renderer."""
from pathlib import Path
import sys,subprocess,hashlib,json
old,new=map(Path,sys.argv[1:3]);rows=[];different=[]
for key in range(12):
 for route in [0,1,2,10,11,12,20,21,22]:
  args=[1,route,-1,key,512,key%4,.6 if key%2 else 0,23,1]
  def run(exe):return subprocess.check_output([str(exe),*map(str,args)])
  a,b=run(old),run(new);row=dict(args=args,reference_sha256=hashlib.sha256(a).hexdigest(),m3_sha256=hashlib.sha256(b).hexdigest(),equal=a==b);rows.append(row)
  if a!=b:different.append(args)
out=dict(reference='3c1ced0',m3_implementation='303f158',reference_probe_sha256=hashlib.sha256(old.read_bytes()).hexdigest(),m3_probe_sha256=hashlib.sha256(new.read_bytes()).hexdigest(),exact=len(rows)-len(different),different=different,records=rows)
(Path(__file__).parent/'local/reference_3c1ced0.json').write_text(json.dumps(out,indent=2)+'\n')
print('Direct heard reference comparison:',out['exact'],'/ 108 exact; differences',different)
assert not different
