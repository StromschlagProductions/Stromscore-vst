"""Nine physical MIDI lanes AND actually scheduled gates, normal engine path."""
from pathlib import Path
import subprocess,sys,json,zipfile,collections,concurrent.futures
exe=sys.argv[1];out=Path(__file__).parent/'handover';out.mkdir(exist_ok=True)
def run(args):
 raw=subprocess.check_output([exe,*map(str,args)]);events=[];snap=[]
 for l in raw.decode().splitlines():
  p=l.split(',');(events if p[0]=='E'else snap).append(list(map(float,p[1:])))
 roles=[]
 for o in range(9):
  ev=[r for r in events if int(r[1])==o];opened={};gates=[]
  for t,_,c,n,v in ev:
   key=(int(c),int(n))
   if v:opened[key]=t
   elif key in opened:gates.append((opened.pop(key),t))
  # Physical owners can share a channel/key; claim continuity is separately measured.
  samples=[r for r in snap if int(r[1])==o];segments=[];start=None
  for r in samples:
   missing=r[3]>0 and r[4]>0 and r[2]==0 and r[5]>0
   if missing and start is None:start=r[0]
   if not missing and start is not None:segments.append((start,r[0]));start=None
  if start is not None:segments.append((start,64))
  ons=[r[0]for r in ev if r[-1]>0];articulation=[dict(begin=a,end=b,last=max((t for t in ons if t<=a),default=None),next=min((t for t in ons if t>=b),default=None))for a,b in segments]
  roles.append(dict(output=o,note_ons=len(ons),first=ons[0]if ons else None,last=ons[-1]if ons else None,physical_gates=gates,claim_active_samples=sum(r[2]>0 for r in samples),active_role_samples=sum(r[5]>0 for r in samples),scheduled_layer_gate_missing=articulation,zero_gates=sum(a==b for a,b in gates)))
 return dict(args=args,roles=roles),raw
jobs=[(p,path,grid,z)for p in range(9)for path in range(15)for grid in [0,1,3]for z in [0,.5,1]]
results=[]
with zipfile.ZipFile(out/'RAW.zip','w',zipfile.ZIP_DEFLATED)as archive,concurrent.futures.ThreadPoolExecutor(2)as pool:
 for i,(r,raw)in enumerate(pool.map(run,jobs)):
  results.append(r)
  if any(v['scheduled_layer_gate_missing']for v in r['roles'])or r['args'][1]in [6,8]:archive.writestr('-'.join(map(str,r['args']))+'.csv',raw)
  if i%135==134:print('profile complete',r['args'][0],flush=True)
with zipfile.ZipFile(out/'RESULTS.zip','w',zipfile.ZIP_DEFLATED)as archive:archive.writestr('RESULTS.json',json.dumps({'baseline':'c716dd9','quarters':64,'sampling_quarters':.125,'cases':results},indent=2)+'\n')
miss=[dict(args=r['args'],output=v['output'],windows=v['scheduled_layer_gate_missing'])for r in results for v in r['roles']if v['scheduled_layer_gate_missing']]
(out/'CANDIDATES.json').write_text(json.dumps(miss,indent=2)+'\n');print('Cases',len(results),'planned layer gate candidates',len(miss))
