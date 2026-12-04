"""Neutral-reference unrest audit. Count real Riss/foreign-tone emissions, not all short notes."""
from pathlib import Path
import subprocess,csv,io,collections,itertools,json,gzip,zipfile,concurrent.futures,time,argparse
from metrics import metrics
here=Path(__file__).resolve().parent;out=here/'results';p=argparse.ArgumentParser();p.add_argument('probe');p.add_argument('--label',default='unrest');p.add_argument('--diagnostic',action='store_true');p.add_argument('--policy-variant',type=int,default=0);p.add_argument('--custom-diagnostic',action='store_true');p.add_argument('--active-diagnostic',action='store_true');a=p.parse_args()
Z=(0,.2,.4,.6,.75,.8,.85,.9,.95,1.)
positions=((0,0),(.2,.08),(.2,.2),(.5,.5),(.8,.8),(.1,.8),(.8,.1))
def extra(raw):
 tags=collections.Counter();counts=[];events=collections.defaultdict(list)
 for r in csv.reader(io.StringIO(raw.decode())):
  if r[0]=='A':counts=list(map(int,r[1:]));assert len(counts)==8
  if r[0]=='D':tags[int(r[2])]+=1
  if r[0]=='E' and r[2]=='0':at,kind,ch,key,v,o=map(int,r[1:]);events[at].append((ch,key,v,o))
 active={};previous=0;duration=0;pair_den=0;ic=collections.Counter();carrier_adjacent=0;carrier_duration=0;pitched_time=0
 for at,es in sorted(events.items()):
  dt=(at-previous)/48000.;pcs=sorted({key%12 for (ch,key),o in active.items() if o!=6});carrier=sorted(key for (ch,key),o in active.items() if o in (0,1));cp=sorted({n%12 for n in carrier})
  if pcs:pitched_time+=dt
  for x,y in itertools.combinations(pcs,2):ic[min((y-x)%12,(x-y)%12)]+=dt;pair_den+=dt
  if carrier:carrier_duration+=dt;carrier_adjacent+=dt*any(y-x==1 for x,y in itertools.combinations(carrier,2))
  for ch,key,v,o in es:
   if v:active[ch,key]=o
   else:active.pop((ch,key))
  previous=at
 assert counts
 return dict(riss_calls=counts[0],riss_available=counts[1],riss_slot_pass=counts[2],riss_pitch_pass=counts[3],riss_notes=counts[4],foreign_calls=counts[5],foreign_guard_pass=counts[6],foreign_notes=counts[7],tagged_riss=tags[-1001],tagged_foreign=tags[-1002],minor_second_pair_share=ic[1]/pair_den if pair_den else 0,tritone_pair_share=ic[6]/pair_den if pair_den else 0,dissonant_pair_share=(ic[1]+ic[2]+ic[6])/pair_den if pair_den else 0,carrier_adjacent_fraction=carrier_adjacent/carrier_duration if carrier_duration else 0,pitched_seconds=pitched_time)
def run(c):
 style,seed,sc,z,x,y,custom=c
 args=['render',style,seed,sc,0,z,64,a.policy_variant,x,y,7200,16,0,custom]
 raw=subprocess.check_output([a.probe,*map(str,args)]);return c,raw,dict(**metrics(raw),**extra(raw))
def batch(label,cases):
 cases=list(cases);result=[];start=time.monotonic()
 with zipfile.ZipFile(out/(label+'_RAW.zip'),'w',zipfile.ZIP_DEFLATED) as z,concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
  for c,raw,data in pool.map(run,cases):
   style,seed,sc,unrest,x,y,custom=c
   name=f's{style}-seed{seed}-sc{sc}-x{x:g}-y{y:g}.csv' if a.active_diagnostic else f's{style}-seed{seed}-sc{sc}-z{unrest:g}-x{x:g}-y{y:g}-custom{custom}.csv'
   z.writestr(name,raw);result.append(dict(case=name,style=style,seed=seed,scenario=sc,z=unrest,x=x,y=y,custom=custom,**data))
 with gzip.open(out/(label+'.json.gz'),'wt') as f:json.dump(result,f)
 print(label,len(result),round(time.monotonic()-start,1),'seconds',flush=True)
if a.active_diagnostic:
 assert a.policy_variant==1,'Use existing movement priority plus noStill, not global retention removal'
 for s in range(8):batch(a.label+f'-s{s}',[(s,seed,sc,0,0,0,-1) for seed in (0,7,23) for sc in (3,4,5,6,10)]+[(s,seed,16,0,x,y,-1) for seed in (0,7,23) for x,y in ((.2,.08),(.5,.5),(.8,.8))])
elif a.custom_diagnostic:
 for s in range(8):batch(a.label+f'-s{s}',((s,seed,0,.5,x,y,c) for seed in (0,7,23) for x,y in ((.2,.3),(.7,.7)) for c in (0,50,100)))
elif a.diagnostic:
 for s in range(8):batch(a.label+f'-s{s}',((s,seed,0,z,x,y,-1) for seed in (0,7,23) for z in (.8,1) for x,y in ((.2,.2),(.5,.5),(.8,.8))))
else:
 for s in range(8):
  batch(a.label+f'-s{s}',((s,seed,0,z,x,y,-1) for seed in (0,7,23) for z in Z for x,y in positions))
  batch(a.label+f'-sweep-s{s}',((s,seed,16,0,x,y,-1) for seed in (0,7,23) for x,y in positions))
  batch(a.label+f'-custom-s{s}',((s,seed,0,.5,x,y,custom) for seed in (0,7,23) for x,y in ((.2,.3),(.7,.7)) for custom in (0,25,50,75,100)))
