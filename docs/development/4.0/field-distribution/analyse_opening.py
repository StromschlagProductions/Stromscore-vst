"""Summarise broad removal experiments separately from each isolated cause."""
from pathlib import Path
import gzip,json,csv,statistics,zipfile,io
p=Path(__file__).resolve().parent/'results'
def load(stem):return json.load(gzip.open(p/(stem+'.json.gz'),'rt'))
rows=[]
keys=('ids','harmony_changes','chord_changes','still_fraction','slot0_fraction','distinct_carrier_masks')
for s in range(8):
 active=load(f'active-open-s{s}');base=load(f'trajectories-s{s}')
 for sc in (3,4,5,6,10,16):
  positions=((.2,.08),(.5,.5),(.8,.8)) if sc==16 else ((0,0),)
  for x,y in positions:
   for label,source in [('baseline',load(f'unrest-sweep-s{s}') if sc==16 else base),('active-open',active)]:
    ds=[r for r in source if r['scenario']==sc and r['x']==x and r['y']==y and r['z']==0 and (sc==16 or r.get('grid',0)==0)]
    assert len(ds)==3,(s,sc,label,len(ds))
    rows.append(dict(style=s,scenario=sc,x=x,y=y,label=label,**{k:statistics.median(r[k] for r in ds) for k in keys},**{role+'_gate':statistics.median(next(t['gate'] for t in r['roles'] if t['role']==role) for r in ds) for role in ('Harmonie','Bass','AR','GS','HM')}))
with (p/'OPENING_COMPARISON.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n');w.writeheader();w.writerows(rows)
custom=[]
for s in range(8):
 data=load(f'templates-custom-open-s{s}')
 for x,y in ((.2,.3),(.7,.7)):
  ds=[r for r in data if r['x']==x and r['y']==y];assert len(ds)==9
  for value in (0,50,100):
   rs=[r for r in ds if r['custom']==value]
   custom.append(dict(style=s,x=x,y=y,display=80+.2*value,riss_notes=statistics.median(r['riss_notes'] for r in rs),foreign_notes=statistics.median(r['foreign_notes'] for r in rs)))
with (p/'CUSTOM_OPENING.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=custom[0].keys(),lineterminator='\n');w.writeheader();w.writerows(custom)
print('Slow diagonal:')
for r in rows:
 if r['style'] in (1,3,6) and r['scenario']==3:print(r)
