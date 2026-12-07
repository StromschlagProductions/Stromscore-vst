"""Targeted paired processBlock check; frozen accepted 121671b executable required.
No workload changes in the eight stock styles or the existing M6.1 control field.
Only explicit prepared M6.2 fields may differ musically; RISS velocity is separate.
"""
from pathlib import Path
import subprocess,os,json,sys,hashlib,csv,statistics,tempfile
old,new=sys.argv[1:3];root=Path(__file__).resolve().parent;out=Path(sys.argv[3]) if len(sys.argv)>3 else root/'results';out.mkdir(exist_ok=True,parents=True)
env=dict(os.environ,DISPLAY=':99',STROMSCORE_RT_CUSTOM_FILE=str(root.parent/'morph-m6/listening/M6-vorbereitet.stromscore-field'))
cases=[[s,p,64,rate,32,23,z] for s in range(9) for rate in [44100,48000] for p in [0,5] for z in [0,.5]]
# Repeat the heavier profiles and the control CUSTOM field, with 128-bar runs.
cases += [[s,p,64,rate,128,seed,.5] for s in [2,3,8] for rate in [44100,48000] for p,seed in [(0,71),(5,23)]]
rows=[]
with (out/'PERFORMANCE_PAIRED.jsonl').open('w') as f:
 for i,args in enumerate(cases):
  row={'input':args,'reference':'121671b','context':'unchanged-control'}
  for name,exe in ([('before',old),('after',new)] if i%2 else [('after',new),('before',old)]):
   row[name]=json.loads(subprocess.check_output([exe,*map(str,args)],env=env,text=True,stderr=subprocess.DEVNULL))
  row['midi_cc_equal']=row['before']['digest']==row['after']['digest'];assert row['midi_cc_equal'],args
  f.write(json.dumps(row,separators=(',',':'))+'\n');f.flush();rows.append(row);print(i+1,len(cases),args,flush=True)
# Preserve exact, complete byte traces, including CC and all stop releases.
proof=[]
for s in range(9):
 args=[s,5,64,48000,32,23,1];traces=[]
 for name,exe in [('before',old),('after',new)]:
  dest=Path(tempfile.gettempdir())/f'm62-{name}-trace.csv';subprocess.run([exe,*map(str,args),str(dest)],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True);traces.append(dest.read_text().splitlines())
 assert len(traces[0])==len(traces[1]);changed=0
 for a,b in zip(*traces):
  if a==b:continue
  left=list(map(int,a.split(',')));right=list(map(int,b.split(',')))
  # At Z=1 only the unchanged RISS base curve may move by exactly -15.
  assert left[:-1]==right[:-1] and left[1]==0x91 and right[-1]==left[-1]-15,(s,a,b)
  changed+=1
 proof.append({'style':s,'events':len(traces[0]),'exact_equal':not changed,'intentional_riss_velocity_changes':changed,'before_sha256':hashlib.sha256('\n'.join(traces[0]).encode()).hexdigest(),'after_sha256':hashlib.sha256('\n'.join(traces[1]).encode()).hexdigest()})
(out/'EXACT_RISS_ONLY.json').write_text(json.dumps(proof,indent=2)+'\n')
if len(sys.argv)>4 and Path(sys.argv[4]).exists():
 harmonic_env=dict(env,STROMSCORE_RT_CUSTOM_FILE=str(Path(sys.argv[4]).resolve()))
 with(out/'HARMONIC_PERFORMANCE.jsonl').open('w')as f:
  for repeat in range(3):
   for rate in [44100,48000]:
    for path in [0,2,5]:
     args=[8,path,64,rate,128,23,0];row={'input':args,'context':'new-prepared-harmonic-output-intentionally-different','repeat':repeat}
     for name,exe in [('before',old),('after',new)]:row[name]=json.loads(subprocess.check_output([exe,*map(str,args)],env=harmonic_env,text=True,stderr=subprocess.DEVNULL))
     f.write(json.dumps(row,separators=(',',':'))+'\n');f.flush()
summary=[]
clock='wall' if os.name=='nt' else 'cpu'

for s in range(9):
 group=[r for r in rows if r['input'][0]==s];entry={'style':s,'cases':len(group),'ratio_clock':clock,'median_mean_ratio':statistics.median(r['after'][clock]['mean']/r['before'][clock]['mean'] for r in group)}
 for metric in ['cpu','wall']:
  entry[metric]={k:[(max if k=='max' else sum if k=='over_budget' else statistics.median)(r[v][metric][k]for r in group) for v in ['before','after']] for k in ['mean','median','p95','p99','p999','max','over_budget']}
 summary.append(entry)
(out/'PERFORMANCE_SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n')
print('All unchanged-control MIDI/CC digests equal; full extreme traces differ only in authorised RISS velocities.')
