"""Matched -O2 -DNDEBUG binaries; sequential repeated main-thread CPU samples.
No throughput claim for external VSTi/DAW/OS scheduling. Paths5/6 use identical
10ms control slices, so their real callback sizes may be below the nominal one.
"""
import argparse,json,subprocess,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--before',required=True);p.add_argument('--after',required=True);p.add_argument('--output',required=True);a=p.parse_args()
out=Path(a.output);out.mkdir(parents=True,exist_ok=True);records=[];equal=[]
def run(binary,style,path,bars,auto,block,restriction=0,perf=True,variety='.1'):
 args=[binary,str(style),str(path),str(bars),str(auto),str(block),'1',variety,'0',str(restriction),'1'if perf else'0']
 r=subprocess.run(args,capture_output=True,check=True);rows=[json.loads(l)for l in r.stderr.splitlines()];return r.stdout,rows[-1]
for style in range(8):
 for repeat in range(2):
  for block in [64,128,256,512,1024]:
   for path in [1,6]:
    # Alternate order to avoid a constant thermal/cache advantage to either side.
    for mode in ([0,1]if repeat==0 else[1,0]):
     _,data=run(a.after if mode else a.before,style,path,16,mode,block)
     records.append({'style':style,'repeat':repeat,'path':path,'mode':'auto06'if mode else'reference05',**data})
  for mode in [0,1]:
   _,data=run(a.after if mode else a.before,style,1,128,mode,128)
   records.append({'style':style,'repeat':repeat,'path':1,'bars':128,'mode':'auto06'if mode else'reference05',**data})
 old,before=run(a.before,style,1,16,0,128,9,False,'0');new,after=run(a.after,style,1,16,1,128,9,False,'0')
 equal.append({'style':style,'same_music_manual':old==new,'before_performance':before,'after_performance':after,'before_sha256':hashlib.sha256(old).hexdigest(),'after_sha256':hashlib.sha256(new).hexdigest()})
 # Branch/infrastructure comparison with musical equality proven independently.
 for mode,binary,label in [(0,a.before,'reference05'),(0,a.after,'diagnostic06')]:
  _,data=run(binary,style,1,32,mode,128)
  records.append({'style':style,'path':1,'bars':32,'mode':label,**data})
 print('performance style',style,'complete',flush=True)
(out/'PERFORMANCE_CPU.json').write_text(json.dumps({'compiler_options':'Both binaries: -std=c++17 -O2 -DNDEBUG -pthread','clock':'CLOCK_THREAD_CPUTIME_ID on Linux','sample_rate':48000,'nominal_buffers':[64,128,256,512,1024],'reference':'aa93e9c /359f73c','reference_variety':.1,'worker':'Only explicit commands, none in this matrix','records':records,'manual_midi_controls':equal},indent=2)+'\n')
print('complete',len(records),'measurements')
