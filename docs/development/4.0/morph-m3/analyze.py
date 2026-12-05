"""M3: actual normal field paths, independent M2 comparison, causal controls, SMF."""
from pathlib import Path
import sys,subprocess,json,hashlib,zipfile,collections,importlib.util,csv,io
here=Path(__file__).parent;out=here/'results';out.mkdir(exist_ok=True)
old,new,mapexe=map(Path,sys.argv[1:4])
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
# Legacy central colour/bass and the explicitly regular H10/H26 remain exact.
for key in range(12):
 for route in [0,1,2,10,11,12,20,21,22]:
  args=[1,route,-1,key,512,key%4,.6 if key%2 else 0,23,1];a,b=run(old,args),run(new,args);assert a==b,('reference',args)
  records.append(dict(kind='reference_exact',args=args,sha256=hashlib.sha256(b).hexdigest()))
for profile in [0,2,3,4,5,6,7]:
 for route in [1,11,90,120,180]:
  args=[profile,route,0,2,512,0,.4,7,1];a,b=run(old,args),run(new,args);assert a==b,('other style',args)
  records.append(dict(kind='other_style_exact',args=args,sha256=hashlib.sha256(b).hexdigest()))
# M3: whole-path musical events and no-input causal controls under same clock/seed.
paths=[('01_Schlussterz',90),('02_Helle_Farbstimme',100),('03_Lydische_Farbe',110),('04_Heller_Quintweg',120),('05_Helles_Pedal',130),('06_Terzkette',200),('07_Offener_Klang_zur_Zelle',140),('08_Halbton_zum_Tritonus',150),('09_Phrygisches_Pendel',160),('10_Schweres_Pedal',170),('11_Helle_Steigerung',180)]
# The shared driver encodes these exact public Barry anchor IDs, never a forced source.
for title,route in paths:
 for z in [0,.5,1]:
  args=[1,route,z,2,512,0,0,23,0];a,b=run(old,args),run(new,args);still=run(new,[1,route+3,z,2,512,0,0,23,0])
  first={}
  for o,name in enumerate(m.roles):
   x=[e for e in m.events(b) if e[5]==o];y=[e for e in m.events(still) if e[5]==o];i=0
   while i<min(len(x),len(y)) and x[i]==y[i]:i+=1
   values=[v[i][0] for v in [x,y] if i<len(v)];first[name]=None if not values else min(values)/28800
  records.append(dict(kind='new_gesture',name=title,z=z,args=args,equal_m2=a==b,m2=stats(a),m3=stats(b),no_input=stats(still),first_input_difference_quarter=first))
# Fine full-field reachability, including UNRUHE independent geometry. Geometry != music.
raw=run(mapexe,['map']);rows=list(csv.DictReader(io.StringIO(raw.decode())));byz={z:[] for z in ['0','0.5','1']}
for r in rows:byz[r['z']].append((r['x'],r['y'],r['application'],r['t']))
assert byz['0']==byz['0.5']==byz['1']
counts=collections.Counter(int(r['application']) for r in rows if r['z']=='0')
with zipfile.ZipFile(out/'FIELD_MAP.zip','w',zipfile.ZIP_DEFLATED) as z:z.writestr('FIELD_MAP.csv',raw)
readme=(here/'HOERANLEITUNG.txt').read_text()
(out/'HOERANLEITUNG.txt').write_text(readme)
provenance=[]
with zipfile.ZipFile(out/'MIDI_AB.zip','w',zipfile.ZIP_DEFLATED) as dest,zipfile.ZipFile(out/'RAW.zip','w',zipfile.ZIP_DEFLATED) as rawzip:
 dest.writestr('BITTE_LESEN.txt',readme)
 examples=[(name,route,0) for name,route in paths]+[('12_Dunkle_Umkehr',151,0),('13_Heller_Sprung',122,0),('14_Extreme_Unruhe',150,1)]
 for title,route,z in examples:
  args=[1,route,z,2,512,0,0,23,0]
  for side,exe in [('A_M2',old),('B_M3',new)]:
   data=run(exe,args);encoded=m.midi(data);decoded,ons=m.readback(encoded);assert sorted(decoded)==sorted((round(t/30),k,c,n,v,o) for t,k,c,n,v,o in m.events(data))
   name=title+'_'+side;dest.writestr(name+'.mid',encoded);rawzip.writestr(name+'.csv',data)
   provenance.append(dict(file=name+'.mid',args=args,raw_sha256=hashlib.sha256(data).hexdigest(),midi_sha256=hashlib.sha256(encoded).hexdigest(),note_ons=ons,readback_matches=True,balanced=True))
 dest.writestr('PROVENANCE.json',json.dumps(provenance,indent=2)+'\n')
(out/'RESULTS.json').write_text(json.dumps(dict(baseline='1930d5d',legacy_reference_streams_exact=108,other_profile_streams_exact=35,field_points_per_z=len(byz['0']),field_independent_of_z=True,geometry_counts_z0=dict(counts),records=records,midi=provenance),indent=2)+'\n')
print('M3: 108 legacy + 35 other-profile streams exact; 33 new gestures with same-clock no-input controls; full 101x101 XY maps at Z0/50/100 identical; 28 actual-output MIDI files read back with balanced physical ownership.')
print('Geometry counts (not activity/quality):',dict(counts))
for r in records:
 if r['kind']=='new_gesture' and r['z']==0:print(r['name'],r['first_input_difference_quarter'],{k:r['m3'][k]['note_ons'] for k in ['LF','KF','LB','KB','AR']})
