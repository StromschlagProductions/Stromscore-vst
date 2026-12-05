"""Actual normal-field Generator output; no source-index overrides or MIDI edits."""
from pathlib import Path
import sys,subprocess,json,csv,io,zipfile,hashlib,collections
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'field-distribution'))
from listening import events,midi,readback
exe=Path(sys.argv[1]);out=here/'results';out.mkdir(exist_ok=True)
def run(enabled,route):return subprocess.check_output([str(exe),'dump',str(enabled),str(route),'96','/dev/stdout'])
def metrics(raw):
 es=events(raw);active={};notes=[];pad=[];counts=[0]*9
 for sample,kind,ch,key,v,o in es:
  if kind:continue
  if v:assert (ch,key) not in active;active[ch,key]=(sample,o,v);counts[o]+=1
  else:
   begin,role,velocity=active.pop((ch,key));notes.append((begin,sample,key,role,velocity))
  if o==0 and (not pad or pad[-1]['notes']!=sorted(k for (c,k),(a,role,v) in active.items() if role==0)):
   # Collapse intermediate releases/reconciliations at the same sample later.
   snapshot={'quarter':sample/28800,'notes':sorted(k for (c,k),(a,role,v) in active.items() if role==0)}
   if pad and pad[-1]['quarter']==snapshot['quarter']:pad[-1]=snapshot
   else:pad.append(snapshot)
 assert not active
 def gap(outputs):
  intervals=sorted((a,b) for a,b,n,o,v in notes if o in outputs);last=0;worst=0
  for a,b in intervals:worst=max(worst,a-last);last=max(last,b)
  return max(worst,96*28800-last)/28800
 ss=[list(map(int,r[1:])) for r in csv.reader(io.StringIO(raw.decode())) if r[0]=='S']
 changed=[]
 for row in ss:
  if not changed or row[1:]!=changed[-1][1:]:changed.append(row)
 return dict(note_ons=counts,pad_max_silence_q=gap({0,1}),bass_max_silence_q=gap({2,3}),pad_changes=pad,
             bass_notes=[{'quarter':a/28800,'duration_q':(b-a)/28800,'note':n,'role':o,'velocity':v} for a,b,n,o,v in notes if o in (2,3)],
             states=changed,balanced=True)
records=[];provenance=[]
routes={0:'01_Farbstimme_langsam',1:'02_Farbstimme_Umkehr',2:'03_Farbstimme_Spruenge',10:'04_Bass_langsam',11:'05_Bass_Umkehr',12:'06_Bass_Spruenge',20:'07_H10_H26_regulaer',30:'08_Eckdiagonale_Z0',40:'09_Korridor_verlassen',3:'10_Farbe_ohne_Eingriff',13:'11_Bass_ohne_Eingriff'}
with zipfile.ZipFile(out/'RAW.zip','w',zipfile.ZIP_DEFLATED) as rawzip,zipfile.ZipFile(out/'MIDI_AB.zip','w',zipfile.ZIP_DEFLATED) as midzip:
 for route,name in routes.items():
  pair=[]
  for enabled,label in ((0,'A_V9_Cachefix'),(1,'B_Prototyp')):
   raw=run(enabled,route);pair.append(raw);record=metrics(raw);record.update(route=route,enabled=bool(enabled),name=name);records.append(record)
   encoded=midi(raw);decoded,ons=readback(encoded);assert sorted(decoded)==sorted((round(t/30),k,c,n,v,o) for t,k,c,n,v,o in events(raw))
   rawzip.writestr(name+'_'+label+'.csv',raw);filename=name+'_'+label+'.mid';midzip.writestr(filename,encoded)
   provenance.append(dict(file=filename,raw_sha256=hashlib.sha256(raw).hexdigest(),midi_sha256=hashlib.sha256(encoded).hexdigest(),ppq=960,note_ons=ons,readback_equal=True))
  if route==20:assert events(pair[0])==events(pair[1])
 # Full notes and CC data, not a reconstruction from chosen source counts.
 midzip.writestr('PROVENANCE.json',json.dumps(provenance,indent=2))
 midzip.writestr('BITTE_LESEN.txt',(here/'LISTENING.txt').read_text())
(out/'RESULTS.json').write_text(json.dumps(records,indent=2)+'\n')
(out/'MIDI_PROVENANCE.json').write_text(json.dumps(provenance,indent=2)+'\n')
for r in records:
 if r['enabled']:print(r['name'],r['note_ons'],'pad_gap',r['pad_max_silence_q'],'bass_gap',r['bass_max_silence_q'])
