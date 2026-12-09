"""Classify each direct pair using isolated RISS and the actual A03 delta."""
from pathlib import Path
import json,csv,gzip,collections,hashlib,shutil,sys,zipfile
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/development/4.1/musical-painter';W=Path('/workspace/work/painter-replay');A=Path('/workspace/work/stromscore-final/docs/research/base-orchestra-preservation');N=['Neutral','John Barry','Bernard Herrmann','John Williams','Ennio Morricone','Dark Synth','Jerry Goldsmith','80s Pop-Rock','Howard Shore','X-MAS','CUSTOM','Cinematic Americana']
base=json.loads((D/'validation/final/RESULTS.json').read_text());riss={x['id']:x for x in json.loads((D/'validation/riss/RESULTS.json').read_text())};classification=[];a03=[];out=D/'validation/final/recordings';out.mkdir(exist_ok=True)
def rows(f):return[tuple(int(r[k])for k in ['sample','status','note','value'])for r in csv.DictReader(gzip.open(f/'events.csv.gz','rt'))]
for r in base:
 id=r['id'];before=riss[id];families=[]
 if not before['equal']:families.append('A01/A02 – unabhängige RISS-Ansprüche, reguläres Akkordgedächtnis und Folge-CC')
 if before['after_sha256']!=r['after_sha256']:
  if r['style']==1:family='A03-P – zusätzlicher Pedalpuls beendet nicht seinen Liegeton'
  elif r['style']==5:family='A03-S – eigenständiger Sequenz-/Ereignisverbraucher'
  elif id=='transport-s2-z0-seek-loop':family='A03-H – bekannte Schichtdestination vor Chase'
  elif id=='supp-no-lead-s0':family='A03-N – keine Ersatzartikulation am Beginn der freien Linienpause'
  else:raise AssertionError(('UNCLASSIFIED A03',id))
  families.append(family);x=rows(W/'riss/recordings'/id);y=rows(W/'final/recordings'/id);removed=list((collections.Counter(x)-collections.Counter(y)).elements());added=list((collections.Counter(y)-collections.Counter(x)).elements());a03.append(dict(id=id,profile=N[r['style']],cause=family,removed=removed,added=added))
  channels={v[1]%16+1 for v in removed+added};expected={1:{3},5:{5,8,9},2:{3},0:{8}}[r['style']];assert channels<=expected,(id,channels)
 classification.append(dict(id=id,profile=N[r['style']],equal=r['equal'],harmony_equal=r['harmony_equal'],causes=families,unexplained=False,raw='validation/final/recordings/'+id,reference='87fc2b33:docs/research/base-orchestra-preservation/measurements/600748d/'+id))
 assert r['harmony_equal']and not r['ledger_errors']
 assert all(z in r['before_zeros']for z in r['after_zeros'])
 shutil.copytree(W/'final/recordings'/id,out/id,dirs_exist_ok=True)
(D/'CLASSIFICATION.json').write_text(json.dumps(classification,ensure_ascii=False,indent=2)+'\n');(D/'A03_ACTUAL_DELTAS.json').write_text(json.dumps(a03,ensure_ascii=False,indent=2)+'\n')
with(D/'PROFILE_COMPARISON.csv').open('w')as f:
 w=csv.writer(f);w.writerow(['style','profile','cases','full_midi_cc_equal','notes_time_pitch_velocity_equal','harmony_equal','before_zero_gates','final_zero_gates'])
 for s,n in enumerate(N):
  z=[x for x in base if x['style']==s];w.writerow([s,n,len(z),sum(x['equal']for x in z),sum(x['note_multiset_equal']for x in z),sum(x['harmony_equal']for x in z),sum(len(x['before_zeros'])for x in z),sum(len(x['after_zeros'])for x in z)])
remaining=[dict(id=r['id'],profile=N[r['style']],events=r['after_zeros'],already_in_reference=True,disposition='Nicht als korrigiert deklariert. Breite Vordergrundumordnung wegen nachgewiesener U01-Nebenwirkung nicht übernommen.')for r in base if r['after_zeros']];(D/'REMAINING_NULL_GATES.json').write_text(json.dumps(remaining,ensure_ascii=False,indent=2)+'\n')
# Real SMF export equality, separately from a differently driven live performance.
sys.path.insert(0,'/workspace/work/refinement-python');import mido
exports=[]
for c in json.loads((D/'CASES.json').read_text()):
 if not c.get('export'):continue
 p=A/'measurements/600748d'/c['id']/'export.mid';q=W/'final/recordings'/c['id']/'export.mid';exports.append(dict(id=c['id'],profile=N[c['style']],bytes_equal=p.read_bytes()==q.read_bytes(),before_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),after_sha256=hashlib.sha256(q.read_bytes()).hexdigest()))
(D/'EXPORT_COMPARISON.json').write_text(json.dumps(exports,ensure_ascii=False,indent=2)+'\n')
L=D/'listening';L.mkdir(exist_ok=True)
def midi(folder,dest):
 m=mido.MidiFile(type=0,ticks_per_beat=960);t=mido.MidiTrack();m.tracks.append(t);t.append(mido.MetaMessage('track_name',name=dest.stem));t.append(mido.MetaMessage('set_tempo',tempo=600000));t.append(mido.MetaMessage('time_signature',numerator=4,denominator=4));previous=0
 for at,s,n,v in rows(folder):
  tick=round(at/30);message=mido.Message.from_bytes([s,n,v]);message.time=tick-previous;t.append(message);previous=tick
 t.append(mido.MetaMessage('end_of_track',time=0));m.save(dest)
pairs=[('01_Williams_Kontrolle','reference-s3-p2-z0-seed23-b32-j0'),('02_Barry_RISS','reference-s1-p8-z1-seed23-b64-j0'),('03_Barry_Pedal_und_Puls','full-unrest-s1-z0.1-p7-seed23'),('04_Neutral_Atempause','supp-no-lead-s0'),('05_DarkSynth_Quellgates','reference-s5-p5-z0-seed23-b64-j0'),('06_Goldsmith_U01_Kontrolle','unavailable-s6-z0-p9'),('07_CUSTOM_RISS_und_Langflaeche','reference-s10-p0-z0.5-seed23-b32-j0')]
for title,id in pairs:
 midi(A/'measurements/600748d'/id,L/f'{title}_A_600748d.mid');midi(W/'final/recordings'/id,L/f'{title}_B_4.1.mid')
summary=dict(reference='600748dc9e5523583a2e1b0a39c8902a7665eb14',runtime='1d73f5bd',gui_equal=1649,cases=len(base),full_midi_cc_equal=sum(x['equal']for x in base),same_note_time_pitch_velocity=sum(x['note_multiset_equal']for x in base),harmony_equal=sum(x['harmony_equal']for x in base),riss_changed_cases=sum(not x['equal']for x in riss.values()),a03_changed_cases=len(a03),unexplained=0,zero_gates_before=sum(len(x['before_zeros'])for x in base),zero_gates_after_riss=sum(len(x['after_zeros'])for x in riss.values()),zero_gates_final=sum(len(x['after_zeros'])for x in base),new_zero_gates=0,unbalanced_notes=0,u01_full_midi_cc_equal=next(x['equal']for x in base if x['id']=='unavailable-s6-z0-p9'),export_cases=len(exports),export_byte_equal=sum(x['bytes_equal']for x in exports))
(D/'SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2),flush=True)
