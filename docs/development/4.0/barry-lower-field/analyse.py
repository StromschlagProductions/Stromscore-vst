from pathlib import Path
import json,csv,gzip,statistics,zipfile,io,collections
here=Path(__file__).resolve().parent;out=here/'results'
rows=sum((json.loads(gzip.decompress(p.read_bytes())) for p in [out/'renders.json.gz',out/'renders-balanced.json.gz',out/'renders-weighted.json.gz',out/'renders-pool.json.gz',out/'renders-stationary.json.gz']),[])
fields=['ids','chord_changes','slot0_fraction','distinct_carrier_masks','carrier_mask_changes','longest_same_carrier_mask','notes']
summary=[]
for v in range(12):
 for sc in [0,1,2,3,4,14]:
  for z in [0,.2]:
   a=[x for x in rows if x['v']==v and x['sc']==sc and x['z']==z]
   if not a:continue
   d={'variant':v,'scenario':sc,'z':z,'renders':len(a)}
   for f in fields:d[f+'_median']=statistics.median(x[f] for x in a)
   d['first_chord_observed_seconds']=[x['first_chord_change_seconds'] for x in a]
   d['first_non_phrase_selection_xy']=[]
   for x in a:
    last=x['timeline'][0]['id'];first=None
    for s in x['timeline'][1:]:
     changed=s['id']!=last;last=s['id'];q=s['sample']/28800.-.25
     if changed and q>=8 and q<128 and abs(q/32-round(q/32))>1.e-6:first=[s['x'],s['y']];break
    d['first_non_phrase_selection_xy'].append(first)
   summary.append(d)
(out/'SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n')
with (out/'SUMMARY.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=list(summary[0]),lineterminator="\n");w.writeheader();w.writerows(summary)
grids=[]
for v in [0,1,2,3,6,9]:
 data=list(csv.DictReader(gzip.open(out/f'grid-v{v}.csv.gz','rt')))
 for maximum in [20,35]:
  for z in [0,.2,.5,.8,1]:
   a=[d for d in data if round(float(d['x'])*100)<=maximum and round(float(d['y'])*100)<=maximum and abs(float(d['z'])-z)<1.e-5]
   def weight(d):return (.5 if round(float(d['x'])*100) in [0,maximum] else 1)*(.5 if round(float(d['y'])*100) in [0,maximum] else 1)
   d={'variant':v,'square_max_percent':maximum,'z':z,'points':len(a)}
   for field in ['stationary_fraction','dominant_fraction','candidates','unique_draws','origin_retained']:
    d[field]=sum(float(x[field])*weight(x) for x in a)/sum(weight(x) for x in a)
   grids.append(d)
(out/'GRID_SUMMARY.json').write_text(json.dumps(grids,indent=2)+'\n')
# Actual physical LF/LB/K B passages, fixed MIDI note numbers and complete on/off data in RAW archives.
examples=[]
for v,archive in [(0,'RAW.zip'),(9,'RAW-weighted.zip'),(10,'RAW-pool.zip')]:
 name=f'v{v}-seed0-sc3-z0-x0-y0-bars64-grid0-style1-block7200.csv'
 with zipfile.ZipFile(out/archive) as a:r=list(csv.reader(io.StringIO(a.read(name).decode())))
 groups=collections.defaultdict(list)
 for row in r:
  if row[0]=='E' and row[2]=='0' and int(row[5])>0 and int(row[6]) in [0,2,3]:
   groups[(int(row[1]),int(row[6]))].append(int(row[4]))
 seq=[{'seconds':s/48000,'role':o,'midi':ns} for (s,o),ns in sorted(groups.items()) if s<60*48000]
 examples.append({'variant':v,'render':name,'LF_LB_KB_first_minute':seq})
(out/'NOTE_EXAMPLES.json').write_text(json.dumps(examples,indent=2)+'\n')
print('Renders',len(rows),'all ledger balanced',all(x['ledger_balanced'] for x in rows))
for g in grids:
 if g['square_max_percent']==20 and g['z']==0:print('GRID',g)
for v in [0,1,2,6,7,8,9,10]:
 for sc in [2,3,4]:
  x=next(d for d in summary if d['variant']==v and d['scenario']==sc and d['z']==0);print('RUN',v,sc,{k:x[k] for k in ['chord_changes_median','slot0_fraction_median','carrier_mask_changes_median','longest_same_carrier_mask_median','first_non_phrase_selection_xy']})
