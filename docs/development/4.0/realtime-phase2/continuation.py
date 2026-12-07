"""Quiet long paired renders, then separate Linux accounting diagnostics/traces."""
from pathlib import Path
import json,os,subprocess,sys,zipfile,hashlib
old,new=sys.argv[1:3];root=Path(__file__).resolve().parent;out=root/'results'
env=dict(os.environ,DISPLAY=':99');cases=[[s,p,64,48000,128,seed,z]for s in [2,3]for p in [0,2]for seed in [23,71]for z in [0,.5,1]]
with(out/'LONG_PAIRED.jsonl').open('w')as f:
 for i,args in enumerate(cases):
  row={'input':args}
  for name,exe in ([('before',old),('after',new)]if i%2 else [('after',new),('before',old)]):
   row[name]=json.loads(subprocess.check_output([exe,*map(str,args)],env=env,text=True))
  row['midi_cc_equal']=row['before']['digest']==row['after']['digest'];assert row['midi_cc_equal'];f.write(json.dumps(row,separators=(',',':'))+'\n');f.flush();print('long',i+1,len(cases),args,flush=True)
diag=out/'rusage';diag.mkdir(exist_ok=True);cpu=min(os.sched_getaffinity(0));digests=set()
with(out/'RUSAGE_RECHECK.jsonl').open('w')as f:
 for pin in [False,True]:
  for repeat in range(6):
   args=[2,1,128,48000,16,23,0];row={'input':args,'pinned_cpu':cpu if pin else None,'repeat':repeat,'diagnostic_only':True}
   for name,exe in [('before',old),('after',new)]:
    report=diag/f'{name}-{int(pin)}-{repeat}.json';e=dict(env,LD_PRELOAD='/tmp/rtp2-rusage.so',STROMSCORE_RUSAGE_FILE=str(report))
    result=json.loads(subprocess.check_output([exe,*map(str,args)],env=e,text=True,preexec_fn=(lambda:os.sched_setaffinity(0,{cpu}))if pin else None))
    row[name]=result;row[name+'_accounting']=json.loads(report.read_text());digests.add(result['digest'])
   assert row['before']['digest']==row['after']['digest'];f.write(json.dumps(row,separators=(',',':'))+'\n');f.flush()
assert len(digests)==1
with zipfile.ZipFile(out/'EXACT_PROCESSOR_TRACES.zip','w',zipfile.ZIP_DEFLATED)as archive:
 receipt=[]
 for style in [2,3]:
  for path in [0,2]:
   args=[style,path,64,48000,64,71,.5];data=[]
   for name,exe in [('before',old),('after',new)]:
    trace=Path(f'/tmp/rtp2-{name}-trace.csv');subprocess.run([exe,*map(str,args),str(trace)],env=env,stdout=subprocess.DEVNULL,check=True);data.append(trace.read_bytes())
   assert data[0]==data[1];archive.writestr(f'{style}-{path}.csv',data[0]);receipt.append({'input':args,'exact_bytes_equal':True,'sha256':hashlib.sha256(data[0]).hexdigest(),'bytes':len(data[0])})
 archive.writestr('VERIFICATION.json',json.dumps(receipt,indent=2)+'\n')
print('Long pairs, accounting diagnostics and exact actual processor traces passed.')
