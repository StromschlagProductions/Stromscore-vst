from pathlib import Path
import gzip,json,statistics,csv
here=Path(__file__).resolve().parent;out=here/'results'
def load(name):return json.load(gzip.open(out/(name+'.json.gz'),'rt'))
summary=[];custom=[];sweeps=[];diagnostic=[]
cols=('riss_calls','riss_available','riss_slot_pass','riss_pitch_pass','riss_notes','foreign_notes','minor_second_pair_share','tritone_pair_share','dissonant_pair_share','carrier_adjacent_fraction','harmony_changes','defined_masks','distinct_carrier_masks')
for s in range(8):
 rows=load(f'unrest-s{s}')
 for z in (0,.2,.4,.6,.75,.8,.85,.9,.95,1):
  for x,y in ((0,0),(.2,.08),(.2,.2),(.5,.5),(.8,.8),(.1,.8),(.8,.1)):
   data=[r for r in rows if r['z']==z and r['x']==x and r['y']==y];assert len(data)==3
   summary.append(dict(style=s,z=z,x=x,y=y,**{k:statistics.median(r[k] for r in data) for k in cols}))
 for step in (0,25,50,75,100):
  for x,y in ((.2,.3),(.7,.7)):
   rows=[r for r in load(f'unrest-custom-s{s}') if r['custom']==step and r['x']==x and r['y']==y];assert len(rows)==3
   custom.append(dict(style=s,display=80+.2*step,x=x,y=y,**{k:statistics.median(r[k] for r in rows) for k in cols}))
 for x,y in ((0,0),(.2,.08),(.2,.2),(.5,.5),(.8,.8),(.1,.8),(.8,.1)):
  rows=[r for r in load(f'unrest-sweep-s{s}') if r['x']==x and r['y']==y];assert len(rows)==3
  sweeps.append(dict(style=s,x=x,y=y,**{k:statistics.median(r[k] for r in rows) for k in cols},still_fraction=statistics.median(r['still_fraction'] for r in rows)))
 for label in ('guard-only','neutral-cell','templates-open','open-release'):
  path=out/(label+f'-s{s}.json.gz')
  if not path.exists():continue
  rows=load(label+f'-s{s}')
  for z in (.8,1):
   for x,y in ((.2,.2),(.5,.5),(.8,.8)):
    data=[r for r in rows if r['z']==z and r['x']==x and r['y']==y];assert len(data)==3
    diagnostic.append(dict(style=s,label=label,z=z,x=x,y=y,**{k:statistics.median(r[k] for r in data) for k in cols}))
result=dict(static=summary,custom=custom,sweeps=sweeps,diagnostic=diagnostic)
(out/'UNREST_SUMMARY.json').write_text(json.dumps(result,indent=2)+'\n')
for key,data in result.items():
 with (out/('UNREST_'+key.upper()+'.csv')).open('w') as f:
  w=csv.DictWriter(f,fieldnames=data[0].keys(),lineterminator='\n');w.writeheader();w.writerows(data)
print('Static extreme, x=.5/y=.5/z=1:')
for r in summary:
 if r['z']==1 and r['x']==.5 and r['y']==.5:print(r)
