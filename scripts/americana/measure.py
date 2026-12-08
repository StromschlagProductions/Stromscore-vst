#!/usr/bin/env python3
"""Paired actual processBlock measurements and exact note/CC digests, no synthesis."""
from pathlib import Path
import subprocess,os,json,hashlib,argparse,time
p=argparse.ArgumentParser();p.add_argument('--before',required=True);p.add_argument('--after',required=True);p.add_argument('--out',required=True);a=p.parse_args();out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
env=dict(os.environ,DISPLAY=':96',XDG_CACHE_HOME='/tmp/shore-font-cache');Path(env['XDG_CACHE_HOME']).mkdir(exist_ok=True)
def call(exe,style,path,sr,bars=64):
 c=[exe,str(style),str(path),'64',str(sr),str(bars),'23','0'if path==0 else'1'];r=subprocess.run(c,env=env,capture_output=True,text=True,check=True);v=json.loads(r.stdout);v['command']=c;return v
records=[]
for style in range(10):
 for path in (0,5):
  for sr in (44100,48000):
   before=call(a.before,style,path,sr);after=call(a.after,style,path,sr);assert before['digest']==after['digest'],(style,path,sr,'MIDI/CC mismatch')
   records.append(dict(kind='existing_profile_control',before=before,after=after,exact_midi_cc=True));(out/'RESULTS.json').write_text(json.dumps(records,indent=2)+'\n');print(style,path,sr,'exact',flush=True)
for path in (0,2,5):
 for sr in (44100,48000):
  first=call(a.after,11,path,sr,128);repeat=call(a.after,11,path,sr,128);assert first['digest']==repeat['digest']
  records.append(dict(kind='new_americana_profile',first=first,repeat=repeat,exact_midi_cc=True));(out/'RESULTS.json').write_text(json.dumps(records,indent=2)+'\n');print('americana',path,sr,'deterministic',flush=True)
print('Complete: 40 exact old-profile pairs + six repeated 128-bar Americana scenarios; 64-sample real processor')
