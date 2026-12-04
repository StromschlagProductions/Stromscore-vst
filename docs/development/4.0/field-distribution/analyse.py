"""Summaries with spatial area weights (the low-field grid is deliberately denser)."""
from pathlib import Path
import pandas as pd,numpy as np,json,gzip,collections,statistics,hashlib
here=Path(__file__).resolve().parent;out=here/'results'
names=['Neutral','John Barry','Bernard Herrmann','John Williams','Ennio Morricone','Carpenter / Dark Synth','Jerry Goldsmith','Pop/Rock']
def load(stem):return json.load(gzip.open(out/(stem+'.json.gz'),'rt'))
cat=pd.read_csv(out/'CATALOG.csv',dtype={'harmony_content':str,'recipe_content':str});g=pd.read_csv(out/'SELECTION_GRID.csv.gz')
xs=np.array(sorted(g.x.unique()));ys=np.array(sorted(g.y.unique()))
def widths(coords,low,high):
 edges=np.r_[0,(coords[:-1]+coords[1:])/2,1];return {round(float(v),6):max(0,min(high,edges[i+1])-max(low,edges[i])) for i,v in enumerate(coords)}
def area(df,box):
 xw=widths(xs,*box[0]);yw=widths(ys,*box[1]);return df.x.round(6).map(xw).to_numpy()*df.y.round(6).map(yw).to_numpy()
summary={'catalog':[],'regions':[],'trajectories':[],'diagnostics':[],'static':[],'coverage':[]}
for style in range(8):
 c=cat[cat['style']==style];low=c[c.y<=.350001];ll=low[low.x<=.350001]
 summary['catalog'].append(dict(style=style,name=names[style],count=len(c),low_y=len(low),low_xy=len(ll),low_stationary=int(low.stationary.sum()),protected=int(c.coloration.sum()),high_z=int((c.z>=.79999).sum()),max_z=float(c.z.max())))
 for z in (0,.25,.5,.75,1):
  d=g[(g['style']==style)&(g.z==z)]
  for region,box in [('lower20',((0,.2),(0,.2))),('lower35',((0,.35),(0,.35))),('whole',((0,1),(0,1)))]:
   w=area(d,box);den=w.sum();sel=lambda col:float(np.sum(d[col].to_numpy()*w)/den)
   summary['regions'].append(dict(style=style,z=z,region=region,mean_candidates=sel('candidates'),one_candidate_area=float(w[d.candidates.to_numpy()==1].sum()/den),dominant_fraction=sel('dominant_fraction'),stationary_draw_fraction=sel('stationary_probability'),origin_retained=sel('origin_retained'),origin_retained_outside_pool=sel('origin_retained_outside_pool'),same_origin_draw=sel('origin_same_initial')))
 d=g[g['style']==style];eligible=set();drawn=set()
 for v in d.candidate_weights:
  eligible.update(int(t.split(':')[0]) for t in v.split(';') if t)
 for v in d.draws:drawn.update(int(t.split(':')[0]) for t in v.split(';') if t)
 actual=set()
 for z in (0,.5,1):
  for r in load(f'map-s{style}-z{z:g}'):actual.update(map(int,r['selected_seconds']))
 summary['coverage'].append(dict(style=style,catalog=len(c),ever_eligible=len(eligible),initial_drawn=len(drawn),actual_map_selected=len(actual),never_eligible=sorted(set(c.id)-eligible),not_initial_drawn=sorted(set(c.id)-drawn),not_actual_map_selected=sorted(set(c.id)-actual)))
 for sc in (1,2,3,4,5,6,7,8,9,10,11):
  rows=[r for r in load(f'trajectories-s{style}') if r['scenario']==sc and r['grid']==0 and r['z']==0]
  summary['trajectories'].append(dict(style=style,scenario=sc,**{k:statistics.median(r[k] for r in rows) for k in ('ids','harmony_changes','chord_changes','still_fraction','slot0_fraction','distinct_carrier_masks')},responding_seeds=sum(r['first_id_change_seconds'] is not None for r in rows),first_id_change=statistics.median(r['first_id_change_seconds'] for r in rows if r['first_id_change_seconds'] is not None) if any(r['first_id_change_seconds'] is not None for r in rows) else None))
 rows=load(f'static-s{style}')
 for x,y in ((0,0),(.1,.1),(.15,.15),(.3,.2),(.8,.8)):
  sub=[r for r in rows if r['x']==x and r['y']==y and r['z']==0]
  summary['static'].append(dict(style=style,x=x,y=y,**{k:statistics.median(r[k] for r in sub) for k in ('ids','chord_changes','still_fraction','slot0_fraction','distinct_carrier_masks')}))
for style in (1,3,6):
 base=load(f'trajectories-s{style}');diag=load(f'diagnostic-s{style}')
 for sc in (1,2,3,4,6):
  for variant in (0,1,2,3,4):
   rows=[r for r in (base if variant==0 else diag) if r['scenario']==sc and r['grid']==0 and r['z']==0 and r['variant']==variant]
   summary['diagnostics'].append(dict(style=style,scenario=sc,variant=variant,**{k:statistics.median(r[k] for r in rows) for k in ('ids','harmony_changes','chord_changes','still_fraction','slot0_fraction','distinct_carrier_masks')}))
(out/'SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n')
for k in ('catalog','regions','coverage','trajectories','static','diagnostics'):pd.DataFrame(summary[k]).to_csv(out/(k.upper()+'_SUMMARY.csv'),index=False)
print('Catalog',summary['catalog']);print('Coverage',summary['coverage'])
print('LOW DIAGONAL:',[r for r in summary['trajectories'] if r['style'] in (1,3,6) and r['scenario']==3]);print('DIAGNOSTIC:',[r for r in summary['diagnostics'] if r['scenario']==3])
