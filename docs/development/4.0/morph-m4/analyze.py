"""M4 actual public field trajectories, same-clock controls and frozen M3 comparison."""
from pathlib import Path
import sys,subprocess,json,hashlib,zipfile,collections,importlib.util,csv,io
here=Path(__file__).parent;out=here/'results';out.mkdir(exist_ok=True)
old,new,mapexe=map(Path,sys.argv[1:4])
corrected=Path(sys.argv[4]) if len(sys.argv)>4 else None
raw_other_exact=0;release_corrections=[]
spec=importlib.util.spec_from_file_location('listening',here.parent/'field-distribution/listening.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def run(exe,args):return subprocess.check_output([str(exe),*map(str,args)])
def stats(raw):
 es=m.events(raw);r={};end=128*28800
 for output,name in enumerate(m.roles):
  rows=[e for e in es if e[5]==output and not e[1]];ons=[e for e in rows if e[4]];active=set();start=0;segments=[];notes={};gates=[]
  for at,k,ch,n,v,o in rows:
   key=(ch,n)
   if v:
    assert key not in active
    if not active:start=at
    active.add(key);notes[key]=(at,v)
   else:
    assert key in active;active.remove(key);begin,velocity=notes.pop(key);gates.append(dict(q=begin/28800,end=at/28800,note=n,velocity=velocity))
    if not active:segments.append((start,at))
  assert not active
  prev=0;gaps=[]
  for a,b in segments:
   if a>prev:gaps.append((a-prev)/28800)
   prev=b
  if prev<end:gaps.append((end-prev)/28800)
  r[name]=dict(note_ons=len(ons),sounding_quarters=sum(b-a for a,b in segments)/28800,longest_gap_quarters=max(gaps,default=0),first_gates=gates[:12])
 r['cc_events']=sum(e[1] for e in es);return r

records=[]
# Complete previous heard Barry routes, plus other profiles on new coordinates.
for key in range(12):
 for route in [0,1,2,10,11,12,20,21,22]:
  args=[1,route,-1,key,512,key%4,.6 if key%2 else 0,23,1];a,b=run(old,args),run(new,args);assert a==b,('Barry reference',args)
  records.append(dict(kind='reference_exact',args=args,sha256=hashlib.sha256(b).hexdigest()))
for profile in [0,1,2,3,6,7]:
 for route in [220,260,290,310,350]:
  for z in [0,.5,1]:
   args=[profile,route,z,2,512,0,.4,7,1];a,b=run(old,args),run(new,args)
   if corrected is not None:assert run(corrected,args)==b,('isolated correction reference',args)
   if a==b:raw_other_exact+=1
   else:
    assert corrected is not None and run(corrected,args)==b,('unexplained other-style change',args)
    x,y=m.events(a),m.events(b);assert len(x)==len(y)
    differences=[]
    for before,after in zip(x,y):
     if before!=after:
      assert before[1:]==after[1:] and before[1]==0 and before[4]==0 and after[0]==before[0]+1
      differences.append(dict(before=before,after=after))
    assert differences;release_corrections.append(dict(args=args,differences=differences))
   records.append(dict(kind='other_style_control',raw_m3_exact=a==b,isolated_release_fix_reference_exact=True,args=args,sha256=hashlib.sha256(b).hexdigest()))
paths=[('01_EM_Schlussnone',4,220),('02_EM_Gemeinsamton',4,230),('03_EM_Fallende_Kette',4,240),('04_EM_Harmonieweg',4,250),('05_EM_Plagale_Entwicklung',4,260),('06_EM_Dur_Moll_Farbe',4,270),('07_EM_Subdominante_Mediante',4,280),('08_DS_Quintturm',5,290),('09_DS_Offene_Lage',5,300),('10_DS_Mollkreis',5,310),('11_DS_Quintkreis',5,320),('12_DS_Aeolische_Entwicklung',5,330),('13_DS_Drone',5,340),('14_DS_Funktionale_Farbe',5,350),('15_DS_Helle_Energie',5,360),('16_DS_Unabhaengige_Zyklen',5,370)]
for title,profile,route in paths:
 for z in [0,.5,1]:
  args=[profile,route,z,2,512,0,0,23,0];a,b=run(old,args),run(new,args);still=run(new,[profile,route+3,z,2,512,0,0,23,0]);first={}
  for o,name in enumerate(m.roles):
   x=[e for e in m.events(b) if e[5]==o];y=[e for e in m.events(still) if e[5]==o];i=0
   while i<min(len(x),len(y)) and x[i]==y[i]:i+=1
   values=[v[i][0] for v in [x,y] if i<len(v)];first[name]=None if not values else min(values)/28800
  records.append(dict(kind='new_gesture',name=title,profile=profile,z=z,args=args,equal_m3=a==b,m3=stats(a),m4=stats(b),no_input=stats(still),first_input_difference_quarter=first))
geometry={}
with zipfile.ZipFile(out/'FIELD_MAP.zip','w',zipfile.ZIP_DEFLATED) as dest:
 for profile in [4,5]:
  raw=run(mapexe,['map',profile]);rows=list(csv.DictReader(io.StringIO(raw.decode())));byz={z:[] for z in ['0','0.5','1']}
  for r in rows:byz[r['z']].append((r['x'],r['y'],r['application'],r['t']))
  assert byz['0']==byz['0.5']==byz['1'];counts=collections.Counter(int(r['application'])for r in rows if r['z']=='0');geometry[profile]=dict(points=len(byz['0']),counts=dict(counts),z_independent=True);dest.writestr(str(profile)+'.csv',raw)
readme=(here/'HOERANLEITUNG.txt').read_text();provenance=[]
with zipfile.ZipFile(out/'MIDI_AB.zip','w',zipfile.ZIP_DEFLATED) as dest,zipfile.ZipFile(out/'RAW.zip','w',zipfile.ZIP_DEFLATED) as rawzip:
 dest.writestr('BITTE_LESEN.txt',readme)
 examples=[(*paths[i],0)for i in [0,1,4,6,7,8,12,15]]+[('17_EM_Umkehr',4,261,0),('18_DS_Umkehr',5,371,0),('19_EM_Sprung',4,242,0),('20_DS_Sprung',5,292,0),('21_EM_Unruhe100',4,260,1),('22_DS_Unruhe100',5,370,1)]
 for title,profile,route,z in examples:
  args=[profile,route,z,2,512,0,0,23,0]
  for side,exe in [('A_M3',old),('B_M4',new)]:
   data=run(exe,args);encoded=m.midi(data);decoded,ons=m.readback(encoded);assert sorted(decoded)==sorted((round(t/30),k,c,n,v,o)for t,k,c,n,v,o in m.events(data));name=title+'_'+side;dest.writestr(name+'.mid',encoded);rawzip.writestr(name+'.csv',data);provenance.append(dict(file=name+'.mid',args=args,raw_sha256=hashlib.sha256(data).hexdigest(),midi_sha256=hashlib.sha256(encoded).hexdigest(),note_ons=ons,readback_matches=True,balanced=True))
 dest.writestr('PROVENANCE.json',json.dumps(provenance,indent=2)+'\n')
(out/'RESULTS.json').write_text(json.dumps(dict(baseline='67fa5c1',legacy_reference_streams_exact=108,other_profile_streams_exact=raw_other_exact,other_profile_streams_exact_after_isolated_release_fix=90,documented_release_rounding_corrections=release_corrections,geometry=geometry,records=records,midi=provenance),indent=2)+'\n')
print('M4: 108 Barry references exact;',raw_other_exact,'/90 other profiles raw-exact; all 90 exact against isolated release-fix reference; exceptions:',len(release_corrections),'streams. 48 new gestures; 28 actual-output MIDI files.')
print('Geometry (not quality):',geometry)
for r in records:
 if r['kind']=='new_gesture'and r['z']==0:print(r['name'],r['first_input_difference_quarter'],{k:r['m4'][k]['note_ons']for k in ['LF','KF','LB','KB','AR']})
