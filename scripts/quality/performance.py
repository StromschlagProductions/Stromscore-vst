#!/usr/bin/env python3
"""Bounded paired actual-processor checks; preserve maxima and complete CUSTOM streams."""
from pathlib import Path
import subprocess,os,json,gzip,hashlib,sys
before,after,target=sys.argv[1:];out=Path(target);out.mkdir(parents=True,exist_ok=True)
env=dict(os.environ,DISPLAY=':96',XDG_CONFIG_HOME='/tmp/quality-ui-config',XDG_CACHE_HOME='/tmp/shore-font-cache')
field=Path(__file__).resolve().parents[2]/'docs/development/4.0/morph-m62/listening/M62-vorbereitet.stromscore-field'
records=[]
def call(exe,style,path,sr,bars=64,dump=None):
 c=[exe,str(style),str(path),'64',str(sr),str(bars),'23','0'if path==0 else'1'];e=env.copy()
 if style==10:e['STROMSCORE_RT_CUSTOM_FILE']=str(field)
 if dump:c.append(str(dump))
 r=subprocess.run(c,env=e,capture_output=True,text=True,check=True);v=json.loads(r.stdout);v['command']=c;return v
for style in range(8):
 for path in [0,5]:
  for sr in [44100,48000]:
   a,b=call(before,style,path,sr),call(after,style,path,sr);assert a['digest']==b['digest'],(style,path,sr);records.append(dict(kind='old_eight',before=a,after=b,exact=True));(out/'RESULTS.json').write_text(json.dumps(records,indent=2));print('old',style,path,sr,'exact',flush=True)
for path in [0,5]:
 for sr in [44100,48000]:
  da=out/'custom-before.csv';db=out/'custom-after.csv';a,b=call(before,10,path,sr,dump=da),call(after,10,path,sr,dump=db);raw=da.read_bytes();assert raw==db.read_bytes()
  prefix=f'custom-{path}-{sr}';gzip.open(out/(prefix+'.csv.gz'),'wb').write(raw);da.unlink();db.unlink();records.append(dict(kind='custom',before=a,after=b,exact=True,event_bytes=len(raw),event_sha256=hashlib.sha256(raw).hexdigest()));(out/'RESULTS.json').write_text(json.dumps(records,indent=2));print('custom',path,sr,'exact complete events',flush=True)
for style in [8,9,11]:
 for path in [0,2,5]:
  for sr in [44100,48000]:
   a,b=call(before,style,path,sr,128),call(after,style,path,sr,128);repeat=call(after,style,path,sr,128);assert b['digest']==repeat['digest'];records.append(dict(kind='revised_profiles',before=a,after=b,repeat=repeat,deterministic=True));(out/'RESULTS.json').write_text(json.dumps(records,indent=2));print('revised',style,path,sr,'deterministic',flush=True)
print('Complete:32 exact old-profile pairs,4 complete CUSTOM pairs,18 revised profile scenarios with after repeats')
