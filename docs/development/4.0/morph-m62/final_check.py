"""Focused final-source qualification after stable colour-provenance naming.
The earlier 84 unchanged-control pairs remain preserved with their source pin.
"""
from pathlib import Path
import os,json,subprocess,sys,hashlib
old,new=sys.argv[1:3];runtime=sys.argv[3] if len(sys.argv)>3 else 'f8bb321';root=Path(__file__).resolve().parent;out=root/'results';env=dict(os.environ,DISPLAY=':99',STROMSCORE_RT_CUSTOM_FILE=str(root.parent/'morph-m6/listening/M6-vorbereitet.stromscore-field'))
rows=[]
with(out/'FINAL_SOURCE_PAIRED.jsonl').open('w')as f:
 for i,args in enumerate([[s,5,64,rate,32,23,.5]for s in range(9)for rate in [44100,48000]]):
  row={'input':args,'reference':'121671b','runtime':runtime,'context':'unchanged-control'}
  for name,exe in ([('before',old),('after',new)]if i%2 else [('after',new),('before',old)]):row[name]=json.loads(subprocess.check_output([exe,*map(str,args)],env=env,text=True,stderr=subprocess.DEVNULL))
  assert row['before']['digest']==row['after']['digest'];row['midi_cc_equal']=True;f.write(json.dumps(row,separators=(',',':'))+'\n');f.flush();print('final control',i+1,18,flush=True)
prepared=dict(env,STROMSCORE_RT_CUSTOM_FILE=str(root/'listening/M62-vorbereitet.stromscore-field'))
with(out/'FINAL_HARMONIC_PAIRED.jsonl').open('w')as f:
 for rate in [44100,48000]:
  for path in [0,2,5]:
   args=[8,path,64,rate,128,23,0];row={'input':args,'reference':'121671b','runtime':runtime,'context':'new-prepared-harmonic-output-intentionally-different'}
   for name,exe in [('before',old),('after',new)]:row[name]=json.loads(subprocess.check_output([exe,*map(str,args)],env=prepared,text=True,stderr=subprocess.DEVNULL))
   f.write(json.dumps(row,separators=(',',':'))+'\n');f.flush();print('final harmonic',rate,path,flush=True)
(out/'FINAL_EXECUTABLES.json').write_text(json.dumps({'reference':'121671b','runtime':runtime,'reference_sha256':hashlib.sha256(Path(old).read_bytes()).hexdigest(),'runtime_sha256':hashlib.sha256(Path(new).read_bytes()).hexdigest(),'source_tree':subprocess.check_output(['git','rev-parse',runtime+':Source'],text=True).strip()},indent=2)+'\n')
