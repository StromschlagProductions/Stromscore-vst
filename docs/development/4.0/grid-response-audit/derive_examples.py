"""Derive note examples and target map only from stored measured V9 output."""
from pathlib import Path
import csv,io,json,zipfile,math,collections
p=Path(__file__).resolve().parent/'results'
examples={}
with zipfile.ZipFile(p/'RAW.zip') as archive:
 for sc,bars in [(5,32),(3,32),(11,64),(12,64)]:
  rows=list(csv.reader(io.StringIO(archive.read(f'style1-seed23-sc{sc}-{bars}bars-grid0.csv').decode())))
  es=[tuple(map(int,r[1:])) for r in rows if r[0]=='E'];sample=[]
  for q in [0,8,16,31.9,32,63.9,64,80]:
   active={}
   for t,k,ch,n,v,o in es:
    if t>round(q*28800):break
    if k:continue
    if v:assert (ch,n) not in active;active[ch,n]=o
    else:active.pop((ch,n))
   sample.append({'quarter':q,'seconds':q*.6,**{name:sorted(n for (ch,n),o in active.items() if o==output) for output,name in enumerate(['LF','KF','LB','KB'])}})
  examples[f'seed23-sc{sc}']={'bars':bars,'actual_sounding_notes':sample}
(p/'NOTE_EXAMPLES.json').write_text(json.dumps(examples,indent=2)+'\n')
cat=list(csv.DictReader((p/'CATALOG_V9.csv').open()));barry=[x for x in cat if x['style']=='1'];origin=next(x for x in barry if x['id']=='30001')
stats=collections.Counter();bestids=collections.Counter();diag=[]
with zipfile.ZipFile(p/'GRIDS.zip') as archive:rows=list(csv.reader(io.StringIO(archive.read('style1.csv').decode())))
for row in rows:
 x,y=int(row[1])/100,int(row[2])/100
 def weight(w):return math.exp(-((float(w['x'])-x)**2+.49*(float(w['y'])-y)**2+.64*float(w['z'])**2)/.05)
 best=max(barry,key=weight);fit=weight(origin)/weight(best);ids=[int(v.split(':')[0]) for v in row[5:]]
 stats['points']+=1;stats['retained']+=fit>=.5;stats['retained_outside_new_pool']+=fit>=.5 and 30001 not in ids;bestids[best['id']]+=1
 if row[1]==row[2] and int(row[1]) in [0,2,5,8,10,12,15,18,20]:
  diag.append(dict(percent=int(row[1]),nearest_id=int(best['id']),origin_fit=fit,retained=fit>=.5,candidate_ids=ids,candidate_ratio=float(row[3]),seed23_cold_id=int(row[5].split(':')[-1])))
record={'method':'Double evaluation of the production weight formula using exported float anchors; seed23 cold choices/candidate pools from compiled V9 fixture, not statistical interpolation.','counts':dict(stats),'nearest_counts':dict(bestids),'diagonal':diag}
(p/'BARRY_TARGET_MAP.json').write_text(json.dumps(record,indent=2)+'\n')
print('Derived stored MIDI note examples and 441-point Barry target map')
