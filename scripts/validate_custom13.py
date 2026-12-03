"""Ordered full MIDI regression against Auftrag 12; no selected-catalog shortcuts."""
import argparse,subprocess,hashlib,json
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('before');p.add_argument('after');p.add_argument('directory',type=Path);a=p.parse_args();a.directory.mkdir(parents=True,exist_ok=True);results=[]
for style in range(8):
 for custom in (0,1):
  for key in (0,5):
   args=[str(style),'0',str(custom),'512',str(key)]
   old=subprocess.check_output([a.before,*args]);new=subprocess.check_output([a.after,*args]);assert old==new,(style,custom,key)
   row=dict(style=style,custom=bool(custom),key=key,all_events_identical=True,events=len(new.splitlines()),sha256=hashlib.sha256(new).hexdigest());results.append(row)
   if not custom:assert subprocess.check_output([a.after,str(style),'1','0','512',str(key)])==old
for style in range(8):
 before=subprocess.check_output([a.after,str(style),'0','1','512','0']);after=subprocess.check_output([a.after,str(style),'1','1','512','0'])
 (a.directory/f'style{style}-custom-off.csv').write_bytes(before);(a.directory/f'style{style}-custom-max.csv').write_bytes(after)
(a.directory/'REGRESSION.json').write_text(json.dumps(dict(reference='f7ab04f',passed=True,cases=results,normal_extra_inert_cases=16),indent=2)+'\n')
print('32/32 ordered all-event comparisons to f7ab04f passed; 16 positive extra-knob normal-style regressions passed; eight CUSTOM OFF/MAX pairs saved.')
