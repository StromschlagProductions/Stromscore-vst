#!/usr/bin/env python3
"""Independent, read-only audit of all original Shore phase-2 data (no supplied code execution)."""
from pathlib import Path
import json, struct, hashlib, collections, csv
ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'docs/research/howard-shore'
DATA=DIR/'canonical-phase2/daten'
def read(name):return json.loads((DATA/(name+'.json')).read_text(encoding='utf-8'))
IV={'M':[0,4,7],'m':[0,3,7],'5':[0,7],'sus2':[0,2,7],'sus4':[0,5,7],'add9':[0,2,4,7],'madd9':[0,2,3,7],'maj7':[0,4,7,11],'m7':[0,3,7,10],'7':[0,4,7,10],'7sus4':[0,5,7,10],'m6':[0,3,7,9],'M6':[0,4,7,9],'mMaj7':[0,3,7,11],'o':[0,3,6],'o7':[0,3,6,9],'ø7':[0,3,6,10],'aug':[0,4,8],'tt':[0,6]}
def chord(code):
 main,*bass=code.split('/');r,q=main.split(':');r=int(r);return {(r+n)%12 for n in IV[q]},int(bass[0])if bass else r

def smf(path):
 raw=path.read_bytes();assert raw[:4]==b'MThd';headlen=int.from_bytes(raw[4:8],'big');fmt,tracks,ppq=struct.unpack('>HHH',raw[8:14]);assert ppq>0 and ppq<32768
 p=8+headlen;ons=offs=0;last=0;notes=[]
 for track in range(tracks):
  assert raw[p:p+4]==b'MTrk';size=int.from_bytes(raw[p+4:p+8],'big');b=raw[p+8:p+8+size];p+=8+size;i=0;t=0;run=0;open_=collections.defaultdict(list)
  def var():
   nonlocal i
   v=0
   while True:
    c=b[i];i+=1;v=(v<<7)|(c&127)
    if c<128:return v
  while i<len(b):
   t+=var();status=b[i]
   if status>=128:i+=1
   else:status=run
   if status==255:
    i+=1;n=var();i+=n;continue
   if status in (240,247):
    n=var();i+=n;continue
   run=status;kind=status>>4;ch=status&15;n=1 if kind in (12,13)else 2;d=b[i:i+n];i+=n
   if kind==9 and d[1]:ons+=1;open_[ch,d[0]].append((t,d[1]))
   elif kind==8 or(kind==9 and not d[1]):offs+=1;assert open_[ch,d[0]],(path,t,ch,d[0]);a,v=open_[ch,d[0]].pop(0);notes.append([a,t,ch,d[0],v])
  assert not any(open_.values()),path;last=max(last,t)
 assert p==len(raw)and ons==offs
 return dict(file=path.relative_to(DIR).as_posix(),ppq=ppq,note_ons=ons,last_tick=last,sha256=hashlib.sha256(raw).hexdigest(),notes=notes)

def audit():
 H=read('harmonische_modelle')['modelle'];R=read('rhythmische_modelle')['modelle'];M=read('motive')['motive'];MF=read('morphing');records=[];errors=[]
 types=json.loads((ROOT/'data/harmony/chord_types.json').read_text(encoding='utf-8'))['types'];sets={tuple(sorted({i%12 for i in t['intervals']})):t['id']for t in types}
 def row(id,category,status,reason,**kw):records.append(dict(id='HS-'+id,category=category,status=status,reason=reason,**kw))
 for h in H:
  why=[];t=0;ct=[]
  for c in h['akkorde']:
   assert c['start_viertel']==t,(h['id'],t);t+=c['dauer_viertel'];assert c['dauer_viertel']>0
   pcs=set(c['tonklassen']);assert pcs=={n%12 for n in c['voicing_ober']};assert c['voicing_bass']%12==c['bass_tonklasse'];assert c['voicing_bass']<min(c['voicing_ober'])
   if c['qualitaet']not in ('CL','POLY'):assert pcs=={(c['grundton']+n)%12 for n in IV[c['qualitaet']]},c
   rel=tuple(sorted({(n-c['grundton'])%12 for n in pcs}));ct.append(sets.get(rel))
   if rel not in sets:why.append('No exact engine chord definition '+str(rel))
   if c['dauer_viertel']%4:why.append('Sub-bar harmony duration requires a separate harmonic-time extension; not rounded')
   if len(c['voicing_ober'])>6:why.append('Voicing exceeds six voices')
  assert t==h['periode_takte']*4
  if h['additive_toene']:why.append('Exact additive-entry object requires source-time polyphonic construction')
  if any(c['qualitaet']=='POLY'for c in h['akkorde']):why.append('Two independently voiced harmonic components must remain separate')
  status='bounded_projection'if not why else 'extension_required'
  row(h['id'],'harmony',status,'; '.join(dict.fromkeys(why))or'Exact whole-bar period, PC sets, explicit bass and authored voicing fit existing catalog/layer performer. Multiple pedal tones remain an explicit additional requirement.',xy=[h['x'],h['y']],period_quarters=t,chord_types=ct,slots=len(ct),pedals=h['pedal_tonklassen'])
 for r in R:
  funcs=set();periods={};lanes={};why=[]
  for role,notes in r['spuren'].items():
   per=r['spur_perioden'].get(role,r['periode_schritte']);periods[role]=per*3840//r['raster_pro_takt'];last=0
   for n in notes:
    assert 0<=n['einsatz']<per and 0<n['dauer']<=per-n['einsatz']and 1<=n['velocity']<=127
    if role!='Drums':assert n['einsatz']>=last;last=n['einsatz']+n['dauer']
    funcs.add(n['tonfunktion'])
   lanes[role]=len(notes)
  if 'NX'in funcs:why.append('NX diatonic/chromatic target semantics need explicit source decision; no arbitrary replacement')
  if 'V-'in funcs:why.append('Voicing subset consumer needed; not replaced by full chord')
  if any(k.startswith('DR:')for k in funcs):why.append('Drum event orchestration must use existing drum contract; no automatic role-to-note assignment')
  if 'P'in funcs:why.append('Independent multi-pedal source must be verified before binding')
  row(r['id'],'rhythm','bounded_projection'if not why else 'partially_usable','; '.join(why)or'Complete finite event period fits layer/sequence contract; authored upper-voice and bass-relative pitch semantics need bounded shared mapping.',period_ticks=periods,lanes=lanes,functions=sorted(funcs))
 for m in M:
  why=[];nonchord=[];last=0
  for i,n in enumerate(m['noten']):
   a=n['einsatz'];end=a+n['dauer'];assert last<=a<end<=m['laenge_schritte'];last=end
   for c in m['stuetzakkorde']:
    if a<c['einsatz']+c['dauer']and end>c['einsatz']:
     pcs,_=chord(c['akkord'])
     if n['offset']%12 not in pcs:nonchord.append(dict(note=i+1,chord=c['akkord'],pitch=n['offset'],from_step=max(a,c['einsatz']),to_step=min(end,c['einsatz']+c['dauer'])))
  if len(m['noten'])>8:why.append('Complete motif exceeds immutable eight-note memory; no truncation')
  if m['raster_pro_takt']!=16:why.append('Current authored motif entry uses sixteenths; triplet identity needs shared entry extension')
  if m['rolle']not in ('Hauptmelodie','Gegenstimme'):why.append('Source asks for '+m['rolle']+'; do not silently reassign to main melody')
  contexts={c['akkord']for c in m['stuetzakkorde']}
  if len(contexts)>2:why.append('More than two distinct authored harmony contexts need bounded source-context extension')
  row(m['id'],'motif','bounded_projection'if not why else 'partially_usable','; '.join(why)or'Complete short motif fits common authored memory; source-scoped non-chord pitches must be checked against the actual performed harmonic timeline.',notes=len(m['noten']),span_ticks=m['laenge_schritte']*3840//m['raster_pro_takt'],time_resolved_nonchord_segments=nonchord,xy=m['xy'])
 ids={h['id']for h in H}
 for f in MF['familien']:
  assert f['von']in ids and f['nach']in ids
  for state in f['zustaende']:
   pcs,b=chord(state['code'])if not any(x in state['code']for x in ('CL','POLY'))else(set(n%12 for n in state['ober']),state['bass']%12)
   assert pcs==set(n%12 for n in state['ober'])and b==state['bass']%12,f['id']
  eligible={r['id'][3:]for r in records if r['category']=='harmony'and r['status']=='bounded_projection'}
  held=[]
  for i,step in enumerate(f['schritte']):
   a,b=f['zustaende'][i:i+2];common=sorted(set(a['ober'])&set(b['ober']));assert set(step['gehaltene_toene'])<=set(common)
   for u,v,delta in step['bewegte_stimmen']:assert u in a['ober']and v in b['ober']and delta==v-u
   held.append(common)
  missing=[x for x in (f['von'],f['nach'])if x not in eligible]
  row(f['id'],'morph','regular_transition_available'if not missing else'deferred_endpoint',
      ('Both complete endpoints fit the existing harmonic/layer performer. Their different slot/root/bass timelines are not replaced with the illustrative multi-bar chain; existing actual common-tone ownership and regular entrance apply.'if not missing else 'Complete endpoint(s) not currently representable: '+','.join(missing)+'. Do not force intermediate partial models.'),source=f['von'],target=f['nach'],states=len(f['zustaende']),physical_common_notes_by_step=held)
 for category,key in [('intensity_chain','intensitaetsleitern'),('rhythm_chain','rhythmus_morphs')]:
  for x in MF[key]:row(x['id'],category,'data_reference','Musical relationship only; never compulsory timed progression. Existing XY selection and performer remain authoritative.')
 operator_status={
 'O01':('partially_available','Common memory supports characteristic fragments, but not every authored two/three-note re-entry rule.'),
 'O02':('extension_required','No source-defined diatonic interval-expansion operator.'),
 'O03':('data_extension_required','Complete endings are archived; require separate validated endpoint material and selection, not arbitrary substitution.'),
 'O04':('partially_available','Common harmonic realisation adapts and checks motifs against actual current/planned harmony. No compulsory authored reharmonisation timeline.'),
 'O05':('extension_required','Shared modal context has four diatonic modes and octatonic; no five-mode chained remapping through Phrygian.'),
 'O06':('partially_available','Existing augmentation and rhythm variations; exact paired augmentation/diminution is not universally guaranteed.'),
 'O07':('partially_available','Shared response windows and derivation exist; exact delayed canon/contrary-motion whole-line contract is not supplied.'),
 'O08':('extension_required','General layer development does not equal specified doubling/third/sixth parallel development of one actual motif.'),
 'O09':('partially_available','Existing sequence transformation is harmony-checked, but is not the exact next-scale-degree/two-repeat source rule.'),
 'O10':('extension_required','Exact pinched ambitus and duration/velocity transform is not imported.'),
 'O11':('extension_required','No validated head/tail hybridisation of the two authored motifs.'),
 'O12':('extension_required','No source-scoped one-note-per-bar chromatic distortion rule; global chromatic permission is forbidden.')}
 for x in read('motive')['operatoren']:
  status,reason=operator_status[x['id']];row(x['id'],'motif_operator',status,reason,description=x)
 for x in read('unruhe')['operatoren']:row(x['id'],'unrest_operator','existing_exact'if x['id']=='U14'else'data_or_operator_extension_required','Existing shared RISS is retained, including the accepted 67–105 base velocity.'if x['id']=='U14'else'Exact source band, role, direction and timing rules are not equated with generic engine effects. Existing flexible chord colour, dissonant accents, passing harmony and RISS remain independently active; this additional authored operator is deferred.',description=x)
 for id,x in read('texturprofile').items():row(id,'texture','data_reference','Interpretation preference, not per-event quota or blanket role ban.',description=x)
 midi=[smf(p)for p in sorted((DIR/'canonical-phase2/midi').rglob('*.mid'))];assert len(midi)==178
 # Independent CSV/JSON comparison: all fields, preserving numbers and exact arrays.
 for name,expected in [('harmonische_akkorde',[dict(modell=h['id'],**c) for h in H for c in h['akkorde']])]:
  csvrows=list(csv.DictReader((DATA/(name+'.csv')).open(encoding='utf-8-sig'),delimiter=';'));assert len(csvrows)==len(expected)
  for actual,source in zip(csvrows,expected):
   for key,value in actual.items():
    wanted=source[key];assert value==(','.join(map(str,wanted)) if isinstance(wanted,list) else str(wanted)),(name,key,value,wanted)
 # Decode and compare the actual source notes, not just file counts.
 midi_index={Path(m['file']).name.split('_')[0]:m for m in midi}
 for h in H:
  m=midi_index[h['id']];q=m['ppq'];expected=[];period=int(h['periode_takte']*4*q)
  for rep in range(2):
   for c in h['akkorde']:
    at=rep*period+c['start_viertel']*q;end=at+c['dauer_viertel']*q-10
    if not h['additive_toene']:expected += [[at,end,1,48+n,62]for n in c['voicing_ober']]
    if not h['pedal_tonklassen']:expected.append([at,end,0,48+c['voicing_bass'],70])
   for n in h['pedal_offsets']:expected.append([rep*period,(rep+1)*period-10,0,48+n,66])
   for n in h['additive_toene']:
    # Additive source entries are preserved separately from the PC-state table.
    offset=n.get('offset',n.get('ton'));at=n.get('einsatz_viertel',n.get('start_viertel'));duration=n.get('dauer_viertel')
    expected.append([rep*period+at*q,rep*period+(at+duration)*q-10,1,48+offset,62])
  assert sorted(m['notes'])==sorted(expected),(h['id'],'source harmonic MIDI differs from JSON')
 for m in M:
  file=midi_index[m['id']];unit=file['ppq']*4//m['raster_pro_takt']
  expected=[[n['einsatz']*unit,(n['einsatz']+n['dauer'])*unit-5,0,72+n['offset'],84]for n in m['noten']]
  assert sorted(n for n in file['notes']if n[2]==0)==sorted(expected),(m['id'],'source motif MIDI differs from JSON')
 # Rhythm examples are explicitly illustrated over C minor, not universal
 # authorisations for other harmonic contexts (notably the illustrative NX).
 demo={'B':[36],'B+12':[48],'B-12':[24],'Q':[43],'T':[51],'P':[36],'NX':[38],
       'A1':[48],'A2':[51],'A3':[55],'A4':[60],'A5':[63],'A6':[67],'A*':[60],
       'V':[48,51,55,60],'V-':[48,51,55],
       'DR:tief':[41],'DR:fell':[45],'DR:mittel':[47],'DR:hoch':[50],'DR:metall':[56]}
 for r in R:
  file=midi_index[r['id']];unit=file['ppq']*4//r['raster_pro_takt']
  for lane,(role,events) in enumerate(r['spuren'].items()):
   channel=9 if role=='Drums'else lane;actual=[n for n in file['notes']if n[2]==channel];count=sum(len(demo[e['tonfunktion']])for e in events)
   assert len(actual)%count==0;repeats=len(actual)//count;assert repeats>0;period=r['spur_perioden'].get(role,r['periode_schritte']);expected=[]
   for rep in range(repeats):
    for e in events:
     at=(rep*period+e['einsatz'])*unit;duration=e['dauer']*unit-10
     if role=='Drums':duration=max(30,duration)
     expected += [[at,at+duration,channel,pitch,e['velocity']]for pitch in demo[e['tonfunktion']]]
   assert sorted(actual)==sorted(expected),(r['id'],role,'source rhythm MIDI differs from complete source events')
 for f in MF['familien']:
  file=midi_index[f['id']];q=file['ppq'];at=0;expected=[]
  for c in f['zustaende']:
   end=at+c['dauer_viertel']*q-10;expected.append([at,end,0,48+c['bass'],66]);expected += [[at,end,1,48+n,62]for n in c['ober']];at+=c['dauer_viertel']*q
  assert sorted(file['notes'])==sorted(expected),(f['id'],'source morph MIDI differs from JSON')
 for m in midi:m.pop('notes')

 assert len({r['id']for r in records})==len(records)
 out=dict(reference='558b1426a07081bac629f61941f4909fbc90e5cc',registry_chord_count=len(types),registry_sha256=hashlib.sha256((ROOT/'data/harmony/chord_types.json').read_bytes()).hexdigest(),method='Independent explicit interval theory, complete duration/pitch/role inspection and SMF decoding; no original package scripts imported or executed.',counts=dict(collections.Counter(r['category']for r in records)),records=records,midi=midi,limitations=['No original-score similarity check possible without comparison corpus.','Musical character remains provisional until hearing.','Package Gaussian coverage is not engine selection coverage.'])
 (DIR/'TECHNICAL_INVENTORY.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print(out['counts']);print(collections.Counter((r['category'],r['status'])for r in records));print('SMF',len(midi),'notes',sum(m['note_ons']for m in midi))
if __name__=='__main__':audit()
