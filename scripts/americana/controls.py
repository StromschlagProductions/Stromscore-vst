#!/usr/bin/env python3
"""Repeat observed peaks and verify actual CUSTOM note/CC event bytes."""
from pathlib import Path
import os,json,subprocess,argparse
parser=argparse.ArgumentParser();parser.add_argument('--before',required=True);parser.add_argument('--after',required=True);parser.add_argument('--out',required=True);parser.add_argument('--field',required=True);args=parser.parse_args();out=Path(args.out);out.mkdir(parents=True,exist_ok=True);env=dict(os.environ,DISPLAY=':96',XDG_CACHE_HOME='/tmp/shore-font-cache')
a=args.before;b=args.after
rows=[]
def call(exe,style,path,sr,z=1,dump=None):
 cmd=[exe,str(style),str(path),'64',str(sr),'64','23',str(z)]+([str(dump)]if dump else[])
 p=subprocess.run(cmd,env=env,text=True,capture_output=True,check=True);r=json.loads(p.stdout);r['command']=cmd;return r
for style,path,sr in [(2,0,48000),(6,5,44100),(7,5,44100)]:
 for repeat in range(2):
  # alternate order to reduce systematic warm-up/load bias
  if repeat==0:after=call(b,style,path,sr,0 if path==0 else 1);before=call(a,style,path,sr,0 if path==0 else 1)
  else:before=call(a,style,path,sr,0 if path==0 else 1);after=call(b,style,path,sr,0 if path==0 else 1)
  assert before['digest']==after['digest'];rows.append(dict(kind='peak_repeat',before=before,after=after,repeat=repeat,exact_midi_cc=True));(out/'EXTRA_CONTROLS.json').write_text(json.dumps(rows,indent=2)+'\n');print(style,path,sr,repeat,'exact',flush=True)
env['STROMSCORE_RT_CUSTOM_FILE']=str(Path(args.field).resolve())
for path in (0,5):
 for sr in (44100,48000):
  old=Path('/tmp/americana-custom-before.csv');new=Path('/tmp/americana-custom-after.csv');before=call(a,10,path,sr,0 if path==0 else 1,old);after=call(b,10,path,sr,0 if path==0 else 1,new)
  assert old.read_bytes()==new.read_bytes();assert before['digest']==after['digest'];rows.append(dict(kind='custom_control',before=before,after=after,exact_event_bytes=True));(out/'EXTRA_CONTROLS.json').write_text(json.dumps(rows,indent=2)+'\n');print('CUSTOM',path,sr,'byte-identical event stream',flush=True)
