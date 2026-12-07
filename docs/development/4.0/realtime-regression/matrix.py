"""Paired actual processBlock measurements. No hard quota substitutes for MIDI identity."""
from pathlib import Path
import os,sys,subprocess,json,time
old,new,out=sys.argv[1:4];phase2='--phase2' in sys.argv[4:];output=Path(out);output.mkdir(exist_ok=True,parents=True);env=dict(os.environ);env.setdefault('DISPLAY',':99');env['STROMSCORE_RT_CUSTOM_FILE']=str((Path(__file__).parent/'../morph-m6/listening/M6-vorbereitet.stromscore-field').resolve())
cases=[]
for style in [2,3]:
 for rate in [44100,48000]:
  for block in [64,128,256,512,1024]:
   for z in [0,.5,1]:
    for path in [1,2]:cases.append([style,path,block,rate,16,23,z])
for style in [0,1,4,5,6,7,8]:
 for z in [0,.5,1]:
  for block in [64,512]:cases.append([style,5,block,48000,16,23,z])
for style in [2,3]:
 for seed in [0,71]:
  for path in [0,4]:cases.append([style,path,128,48000,32,seed,0])
if phase2:
 for style in [2,3]:
  for rate in [44100,48000]:
   for block in [64,128]:
    for z in [0,.5,1]:cases.append([style,0,block,rate,32,23,z])
fail=[];start=time.time()
with(output/'PAIRED.jsonl').open('w')as file:
 for i,args in enumerate(cases):
  row={'input':args};order=[('before',old),('after',new)]if i%2==0 else[('after',new),('before',old)]
  for name,exe in order:
   result=subprocess.run([exe,*map(str,args)],capture_output=True,text=True,env=env,check=True);row[name]=json.loads(result.stdout)
  same=row['before']['digest']==row['after']['digest'];row['midi_cc_equal']=same
  if not same:fail.append(args)
  file.write(json.dumps(row,separators=(',',':'))+'\n');file.flush()
  print(i+1,len(cases),args,'CPU max',row['before']['cpu']['max'],row['after']['cpu']['max'],'MIDI',same,flush=True)
summary={'cases':len(cases),'midi_cc_mismatches':fail,'elapsed_seconds':time.time()-start,'timing_scope':'actual processBlock only; public parameters changed outside timer; wall and thread CPU separate','windows_cpu_clock_warning':'GetThreadTimes is coarse for tiny blocks; use high-resolution wall time and do not classify its quantized CPU readings as reliable per-block budget failures'}
(output/'SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n');assert not fail,fail
