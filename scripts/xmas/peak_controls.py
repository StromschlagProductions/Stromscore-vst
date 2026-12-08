#!/usr/bin/env python3
"""Bounded repeat of the actual largest Shore control and X-MAS automation peaks."""
from pathlib import Path
import subprocess,os,json
out=Path('docs/development/4.0/xmas-p1/performance');env=dict(os.environ,DISPLAY=':96',XDG_CACHE_HOME='/tmp/shore-font-cache');before='/tmp/xmas-reference-shore-ec88b9c';after='/workspace/work/stromscore-4-build/RealtimeRegressionProbe_artefacts/Release/RealtimeRegressionProbe';rows=[]
def call(exe,style,bars):
 c=[exe,str(style),'5','64','48000',str(bars),'23','1'];r=json.loads(subprocess.run(c,env=env,capture_output=True,text=True,check=True).stdout);r['command']=c;return r
for rep in range(2):
 if rep==0:a=call(before,8,64);b=call(after,8,64)
 else:b=call(after,8,64);a=call(before,8,64)
 assert a['digest']==b['digest'];rows.append(dict(kind='shore_peak_control',before=a,after=b,exact_midi_cc=True));(out/'PEAK_CONTROLS.json').write_text(json.dumps(rows,indent=2)+'\n');print('shore',rep,a['cpu']['max'],b['cpu']['max'],flush=True)
for rep in range(2):
 r=call(after,9,128);rows.append(dict(kind='xmas_extreme_automation',run=r));(out/'PEAK_CONTROLS.json').write_text(json.dumps(rows,indent=2)+'\n');print('xmas',rep,r['cpu']['max'],r['peaks'][0]['q'],flush=True)
