"""M5 normal engine output, actual source receipts, same-clock controls and MIDI AB."""
from pathlib import Path
import subprocess,sys,json,zipfile,collections,importlib.util,hashlib,io
root=Path(__file__).resolve().parents[4];out=Path(__file__).parent/'results';out.mkdir(exist_ok=True)
old,carrier,new,mapper=map(Path,sys.argv[1:5]);
spec=importlib.util.spec_from_file_location('listening',root/'docs/development/4.0/field-distribution/listening.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
d=json.loads((root/'data/harmony/transitions.json').read_text());catalog=json.loads((root/'data/harmony/catalog.json').read_text());profiles=json.loads((root/'data/harmony/profiles.json').read_text());ps={p['symbol']:p for p in profiles['profiles']};ts={t['id']:t for t in catalog['templates']}
def run(exe,args):return subprocess.check_output([str(exe),*map(str,args)])
def stats(raw):
 events=m.events(raw);result={};total=128*28800
 for output,name in enumerate(m.roles):
  rows=[r for r in events if r[5]==output and not r[1]];open={};active=set();gates=[];segments=[];start=0
  for at,k,ch,n,v,o in rows:
   key=(ch,n)
   if v:
    assert key not in active
    if not active:start=at
    active.add(key);open[key]=(at,v)
   else:
    assert key in active;active.remove(key);begin,velocity=open.pop(key);gates.append(dict(begin=begin/28800,end=at/28800,pitch=n,velocity=velocity))
    if not active:segments.append((start,at))
  assert not active and not open
  end=0;gaps=[]
  for a,b in segments:
   if a>end:gaps.append((a-end)/28800)
   end=b
  if end<total:gaps.append((total-end)/28800)
  result[name]=dict(note_ons=len(gates),zero_duration_gates=sum(g['begin']==g['end']for g in gates),sounding_quarters=sum(b-a for a,b in segments)/28800,longest_gap_quarters=max(gaps,default=0),first_gates=gates[:16])
 source=collections.Counter(tuple(map(int,line.split(',')[2:])) for line in raw.decode().splitlines()if line.startswith('D,'))
 result['actual_sources']=[dict(output=o,harmony=h,source=s,attacks=n)for (o,h,s),n in sorted(source.items())];result['cc_events']=sum(r[1] for r in events);return result
facts=[]
for i,a in enumerate(d['applications'][30:],30):
 endpoints=[]
 for id in (a['from'],a['to']):
  t=dict(ts[id])
  for override in ps[a['profile']].get('score_overrides',[]):
   if override['template_id']==id:t.update(override)
  endpoints.append(t)
 facts.append(dict(application=i+1,route=(38+i-30)*10,profile=ps[a['profile']]['id'],description=a,endpoints=endpoints))
(out/'APPLICATIONS.json').write_text(json.dumps(facts,indent=2,ensure_ascii=False)+'\n')
reference=[]
for key in range(12):
 for route in [0,1,2,10,11,12,20,21,22]:
  args=[1,route,-1,key,512,key%4,.6 if key%2 else 0,23,1];a,b=run(carrier,args),run(new,args);assert m.events(a)==m.events(b),('Barry regression',args)
  reference.append(dict(args=args,scope='Barry',exact_after_isolated_carrier_fix=True))
for profile,route in [(4,r)for r in range(220,290,10)]+[(5,r)for r in range(290,380,10)]:
 for z in [0,.5,1]:
  args=[profile,route,z,2,512,0,0,23,0];a,b=run(carrier,args),run(new,args);assert m.events(a)==m.events(b),('M4 regression',args);reference.append(dict(args=args,scope='M4',exact_after_isolated_carrier_fix=True))
records=[]
with zipfile.ZipFile(out/'RAW.zip','w',zipfile.ZIP_DEFLATED)as rawzip:
 for fact in facts:
  for z in [0,.5,1]:
   args=[fact['profile'],fact['route'],z,2,512,0,0,23,0];a,b=run(old,args),run(new,args);control=run(new,[fact['profile'],fact['route']+3,z,2,512,0,0,23,0]);first={}
   for output,name in enumerate(m.roles):
    x=[r for r in m.events(b) if r[5]==output];y=[r for r in m.events(control)if r[5]==output];i=next((i for i,(l,r)in enumerate(zip(x,y))if l!=r),min(len(x),len(y)));at=[v[i][0]for v in [x,y]if i<len(v)];first[name]=None if not at else min(at)/28800
   records.append(dict(application=fact['application'],args=args,old=stats(a),new=stats(b),no_input=stats(control),first_input_difference_quarter=first))
   if z==0:rawzip.writestr(str(fact['application'])+'.csv',b)
assert all(r['new']['LB']['zero_duration_gates']==0 for r in records),'New held-bass impulse on handover'
gold_sources={s['source']for r in records if r['args'][0]==6 and r['args'][2]==0 for s in r['new']['actual_sources']if s['attacks']>0}
assert {91321,91023,92011}<=gold_sources,('Declared Goldsmith sources did not actually play at Z0',gold_sources)
geometry={}
with zipfile.ZipFile(out/'FIELD_MAP.zip','w',zipfile.ZIP_DEFLATED)as dest:
 import csv
 for profile in [0,1,2,3,4,5,6,7]:
  raw=run(mapper,['map',profile]);rows=list(csv.DictReader(io.StringIO(raw.decode())));byz={z:[(r['x'],r['y'],r['application'])for r in rows if r['z']==z]for z in ['0','0.5','1']};assert byz['0']==byz['0.5']==byz['1'];geometry[profile]=dict(points=len(byz['0']),z_independent=True,applications=dict(collections.Counter(int(r['application'])for r in rows if r['z']=='0')));dest.writestr(str(profile)+'.csv',raw)
examples=[facts[i]for i in [0,5,6,9,12,16,18,21,24,28]]
hearing=(Path(__file__).parent/'HOERANLEITUNG.txt').read_text();receipts=[]
with zipfile.ZipFile(out/'MIDI_AB.zip','w',zipfile.ZIP_DEFLATED)as dest:
 dest.writestr('BITTE_LESEN.txt',hearing)
 requests=[('Weg_'+str(f['application']),f['profile'],f['route'],0)for f in examples]+[('Morricone_Bassrueckgabe',4,690,0),('Williams_Umkehr',3,facts[9]['route']+1,0),('Pop_Umkehr',7,facts[16]['route']+1,0),('Neutral_Unruhe100',0,facts[5]['route'],1),('Herrmann_Unruhe100',2,facts[28]['route'],1)]
 for name,profile,route,z in requests:
  args=[profile,route,z,2,512,0,0,23,0]
  for label,exe in [('A_M4',old),('B_M5',new)]:
   raw=run(exe,args);data=m.midi(raw);decoded,ons=m.readback(data);assert sorted(decoded)==sorted((round(t/30),k,c,n,v,o)for t,k,c,n,v,o in m.events(raw));fn=name+'_'+label+'.mid';dest.writestr(fn,data);receipts.append(dict(file=fn,args=args,sha256=hashlib.sha256(data).hexdigest(),notes=ons,readback_matches=True))
 dest.writestr('PROVENANCE.json',json.dumps(receipts,indent=2)+'\n')
(out/'RESULTS.json').write_text(json.dumps(dict(baseline='03d62ff',reference=reference,new_gestures=records,geometry=geometry,midi=receipts),indent=2)+'\n')
print('108 Barry +48 M4 streams exact against isolated carrier repair; 93 new gestures versus same-clock controls; 30 actual-output MIDI files; full maps Z independent.')
print('Actual M5 layer sources:',sorted({(s['output'],s['source'])for r in records for s in r['new']['actual_sources']if s['source']}))
