"""Real before/after MIDI, with archived baseline cases and no forced catalog choices."""
from pathlib import Path
import sys,gzip,json,zipfile,csv,io,subprocess,concurrent.futures,collections,time,statistics
here=Path(__file__).resolve().parent;base=here.parent/'field-distribution'/'results';out=here/'results';out.mkdir(exist_ok=True)
sys.path.insert(0,str(base.parent));from metrics import metrics
binary=sys.argv[1]
def summary(raw):
 m=metrics(raw);a=next(list(map(int,r[1:])) for r in csv.reader(io.StringIO(raw.decode())) if r[0]=='A')
 return dict(riss_calls=a[0],riss_pitch_pass=a[3],riss_notes=a[4],foreign_notes=a[7],**m)
def render(c):
 args=['render',c['style'],c['seed'],c['scenario'],c.get('grid',0),c['z'],64,0,c['x'],c['y'],7200,16,0,c.get('custom',-1)]
 raw=subprocess.check_output([binary,*map(str,args)]);return c,raw,summary(raw)
for style in range(8):
 cases=[]
 for cohort in ('unrest','unrest-custom','trajectories'):
  rows=json.load(gzip.open(base/f'{cohort}-s{style}.json.gz','rt'))
  for r in rows:
   if cohort=='unrest':keep=r['z'] in (0,.8,.9,1)
   elif cohort=='unrest-custom':keep=r['custom'] in (0,100)
   else:keep=r['grid']==0 and r['z']==0 and r['scenario'] in (1,2,3,4,5,6,7,8,9,10,11)
   if keep:cases.append(dict(style=style,seed=r['seed'],scenario=r['scenario'],grid=r.get('grid',0),z=r['z'],x=r['x'],y=r['y'],custom=r.get('custom',-1),cohort=cohort,case=r['case'],before={k:r[k] for k in ('ids','harmony_changes','chord_changes','still_fraction','slot0_fraction','distinct_carrier_masks','roles')},before_riss=r.get('riss_notes')))
 archive=out/f'opened-s{style}_RAW.zip';dest=out/f'opened-s{style}.json.gz'
 refresh='--refresh-custom' in sys.argv and archive.exists() and dest.exists()
 if archive.exists() and dest.exists() and not refresh:print('reuse',style,flush=True);continue
 values=[];saved={};begin=time.monotonic()
 if refresh:
  values=[r for r in json.load(gzip.open(dest,'rt')) if r['cohort']!='unrest-custom']
  with zipfile.ZipFile(archive) as old:
   saved={n:old.read(n) for n in old.namelist() if not n.startswith('unrest-custom/')}
  cases=[c for c in cases if c['cohort']=='unrest-custom']
 with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z,concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
  for n,data in saved.items():z.writestr(n,data)
  for c,raw,m in pool.map(render,cases):z.writestr(c['cohort']+'/'+c['case'],raw);values.append(dict(**c,after=m))
 with gzip.open(dest,'wt') as f:json.dump(values,f)
 print(style,len(values),'balanced renders',round(time.monotonic()-begin,1),'s',flush=True)
# The small matrix supplements fine lower-Y points at fixed X without another full grid.
rows=[]
for style in range(8):
 values=json.load(gzip.open(out/f'opened-s{style}.json.gz','rt'))
 for cohort in ('unrest','unrest-custom','trajectories'):
  grouped=collections.defaultdict(list)
  for r in values:
   if r['cohort']==cohort:grouped[(r['scenario'],r['x'],r['y'],r['z'],r['custom'])].append(r)
  for key,rs in grouped.items():
   row=dict(style=style,cohort=cohort,scenario=key[0],x=key[1],y=key[2],z=key[3],custom=key[4])
   for field in ('ids','harmony_changes','chord_changes','slot0_fraction','distinct_carrier_masks'):
    row['before_'+field]=statistics.median(r['before'][field] for r in rs);row['after_'+field]=statistics.median(r['after'][field] for r in rs)
   row['before_riss']=statistics.median(r['before_riss'] for r in rs) if rs[0]['before_riss'] is not None else ''
   row['after_riss']=statistics.median(r['after']['riss_notes'] for r in rs)
   rows.append(row)
with (out/'COMPARISONS.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
print('Extreme mid-field:')
for r in rows:
 if r['cohort']=='unrest' and r['z']==1 and r['x']==r['y']==.5:print(r)
