#!/usr/bin/env python3
"""Deterministic offline Shore projection. Original archive remains byte-identical."""
from pathlib import Path
import sys,json,collections,copy
sys.path.insert(0,str(Path(__file__).parent));from audit import IV,ROOT,DIR,DATA,read,chord

def encoded(v):return json.dumps(v,ensure_ascii=False,indent=2)+'\n'
def load(name):return json.loads((ROOT/'data/harmony'/f'{name}.json').read_text(encoding='utf-8'))
def write(path,text):
 p=ROOT/path
 if '--check'in sys.argv:assert p.read_text(encoding='utf-8')==text,'stale '+path
 else:p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8')

sys.path.insert(0,str(ROOT/'scripts/quality'));from coherence import decorate,cpp as coherent_cpp,relations as coherent_relations
from shore_colours import frames as colour_frames

def outputs():
 inventory=json.loads((DIR/'TECHNICAL_INVENTORY.json').read_text(encoding='utf-8'));available={r['id'][3:]for r in inventory['records']if r['category']=='harmony'and r['status']=='bounded_projection'}
 D=read('harmonische_modelle');H=[h for h in D['modelle']if h['id']not in ('H64','H66')];R=read('rhythmische_modelle')['modelle'];M=read('motive')['motive']
 cat=load('catalog');prof=load('profiles');arr=load('arrangements');notes=load('notes');tr=load('transitions');ct=load('chord_types');types=ct['types']
 orders=[(obj,key,{row[idkey]:i for i,row in enumerate(obj[key])},idkey)for obj,key,idkey in [(cat,'sources','id'),(cat,'templates','id'),(prof,'profiles','id'),(arr,'recipes','id'),(arr,'bindings','template_id'),(notes,'entries','template_id'),(tr,'families','id'),(tr,'applications','id')]]
 # Remove only this generator's own projection before rebuilding.
 cat['templates']=[h for h in cat['templates']if not h['symbol'].startswith('shoreH')];cat['sources']=[s for s in cat['sources']if s['id']!='shore_phase2']
 arr['recipes']=[s for s in arr['recipes']if not s['id'].startswith('shore_')];arr['bindings']=[s for s in arr['bindings']if not 100000<s['template_id']<100081];notes['entries']=[s for s in notes['entries']if not 100000<s['template_id']<100081];prof['profiles']=[p for p in prof['profiles']if p['symbol']!='howardShore'];tr['applications']=[a for a in tr['applications']if a['profile']!='howardShore'];tr['families']=[f for f in tr['families']if not f['id'].startswith('shore_')]
 shapes=collections.defaultdict(list)
 for t in types:shapes[tuple(sorted(n%12 for n in t['intervals']))].append(t['id'])
 # Existing finite chord renderer; append only exact missing <=5-tone definitions.
 for h in H:
  for cs in [h['akkorde']]+colour_frames(h):
   for c in cs:
    pcs=tuple(sorted((p-c['grundton'])%12 for p in c['tonklassen']))
    if pcs in shapes:continue
    assert 1<=len(pcs)<=5
    sym='ShoreSet'+'_'.join(map(str,pcs));ct['types'].append(dict(id=sym,value=len(ct['types']),suffix='['+','.join(map(str,pcs))+']',minor=3 in pcs and 4 not in pcs,intervals=list(pcs)));shapes[pcs].append(sym)
 preferred={'M':'Maj','m':'Min','5':'Power5','sus2':'Sus2','sus4':'Sus4','add9':'Add9','madd9':'MinorAdd9','maj7':'Maj7','m7':'Min7','7sus4':'Sus4Dom7','o':'Dim','o7':'Dim7','ø7':'HalfDim7','m6':'Min6','M6':'Six','mMaj7':'MinMaj7','aug':'Aug'}
 def exact(c):
  candidates=shapes[tuple(sorted((p-c['grundton'])%12 for p in c['tonklassen']))];wanted=preferred.get(c['qualitaet']);return wanted if wanted in candidates else candidates[0]
 cat['sources'].append(dict(id='shore_phase2',text='docs/research/howard-shore/canonical-phase2; constructed compositional models, not transcriptions. Full source IDs retained.',verification='independently_checked_constructions'))
 bindings=[];runtime=[]
 for h in H:
  n=int(h['id'][1:]);rid=100000+n;cs=h['akkorde'];voicings=[]
  # MIDI-example tonic48 -> common template tonic60, same physical notes after placement.
  for i,c in enumerate(cs):
   pitches=[p-12 for p in c['voicing_ober']];previous={p-12 for p in cs[i-1]['voicing_ober']}
   # Hold only physical common notes; this is a preference/ownership contract, not harmonic vocabulary protection.
   voicings.append(dict(notes=pitches,held=sorted(set(pitches)&previous),bass=c['voicing_bass']-12))
  t=dict(id=rid,symbol=f'shoreH{n:02}',name=f'HS-{h["id"]} – {h["name"]}',xyz=[h['x'],h['y'],.1],genres=['score'],tonality=dict(center_pc=0,mode='automatic'),source_ref='shore_phase2',chords=[dict(root=c['grundton'],type=exact(c),bars=c['dauer_viertel']//4 if c['dauer_viertel']%4==0 else c['dauer_viertel']//2,bass=c['bass_tonklasse'],**({'bar_divisor':2}if c['dauer_viertel']%4 else{}))for c in cs],period_bars=int(h['periode_takte']),coloration='flexible',voicings=voicings)
  fs=colour_frames(h)
  if fs:
   t['unrest_colours']=dict(mild_at=.3,strong_at=.45,frames=[dict(types=[exact(c)for c in cs2],voicings=[dict(notes=[p-12 for p in c['voicing_ober']],held=sorted({p-12 for p in c['voicing_ober']}&{p-12 for p in cs2[i-1]['voicing_ober']}),bass=c['voicing_bass']-12)for i,c in enumerate(cs2)])for cs2 in fs])
  cat['templates'].append(t);recipe=f'shore_{n:02}';bright=h['x']>.65;active=h['y']>.4
  arr['recipes'].append(dict(id=recipe,arp=['ArpUp','ArpCircle']if bright else['ArpCell','ArpCircle'],bass=['BassHeld','BassHalf']if not active else['BassHalf','BassPulse'],pad='PadHeld',hook=None));arr['bindings'].append(dict(template_id=rid,recipe=recipe));notes['entries'].append(dict(template_id=rid,idea=h['ausdruck']+' '+h['begruendung']+' Source '+h['quellenbezug']+'; constructed, hearing pending.',instruments='External instrumentation; source voicing fits by whole octave displacement.'))
  pedals=h['pedal_tonklassen'];bindings.append(dict(harmony=rid,source=n,pedal=pedals[0]if pedals else -1,high=48+h['pedal_offsets'][1]if len(pedals)>1 else -1,bass_register=48+h['pedal_offsets'][0]-pedals[0]if pedals else 36,bass=[48+c['voicing_bass']for c in cs]))
  runtime.append(dict(source='HS-'+h['id'],runtime_id=rid,template=t,texture=h['texturprofil'],suggested_rhythms=h['rhythmen'],pedals=pedals))
 prof['profiles'].append(dict(id=8,symbol='howardShore',name='Howard Shore',harmony_selection_only=False,weights=[],score_pool=[h['id']for h in cat['templates']if h['symbol'].startswith('shoreH')]))
 # Whole source lanes, never dropped individual attacks. Unsupported lanes are listed.
 roles={'Lange Fläche':'harmonyLong','Kurze Fläche':'harmonyShort','Langer Bass':'bassLong','Kurzer Bass':'bassShort','Arpeggio':'movement','Tupfer':'impulse'}
 # Musical centres are taken from the actual source recommendations, not new exclusion thresholds.
 byR=collections.defaultdict(list)
 for h in H:
  for ref in h['rhythmen']:byR[ref].append((h['x'],h['y']))
 figures=[];deferred=[]
 for r in R:
  for lane,ev in r['spuren'].items():
   why=[];fs={n['tonfunktion']for n in ev}
   if lane not in roles:why.append('No source-faithful consumer for this role in the layer contract; existing ST/drums/melodic roles remain independent.')
   if fs&{'NX','V-','P'}:why.append('Unresolved exact source semantics: '+','.join(sorted(fs&{'NX','V-','P'})))
   if why:deferred.append(dict(id='HS-'+r['id'],lane=lane,reason=' '.join(why)));continue
   atunit=3840//r['raster_pro_takt'];period=r['spur_perioden'].get(lane,r['periode_schritte'])*atunit;assert period>0
   attacks=[]
   for e in ev:
    fn=e['tonfunktion'];ref='root';pitch=0
    if fn.startswith('B'):ref='bass';pitch=int(fn[1:]or'0')
    elif fn=='Q':ref='bassFifth'
    elif fn=='T':ref='chordThird'
    elif fn=='V':ref='chord'
    elif fn=='A*':ref='voicingTone';pitch=-1
    elif fn.startswith('A'):ref='voicingTone';pitch=int(fn[1:])-1
    else:raise ValueError(fn)
    attacks.append(dict(at=e['einsatz']*atunit,duration=e['dauer']*atunit,velocity=e['velocity'],reference=ref,pitch=pitch))
   # Full figure validation is still performed by shared layerFits at the performed harmonic context.
   centres=byR.get(r['id'],[]);y=sum(p[1]for p in centres)/len(centres)if centres else .35
   figures.append(dict(id=101000+int(r['id'][1:])*10+list(roles).index(lane),source='HS-'+r['id'],part=roles[lane],period=period,events=attacks,y=y,z=.1,xLow=0.,xHigh=1.,group=0,bass_degrees=roles[lane]in('bassLong','bassShort')and any(a['reference']!='bass'for a in attacks)))
 # Original complete motifs only; source-specific harmonic masks, no global modal guess.
 motifs=[];motif_deferred=[]
 for m in M:
  why=[]
  if len(m['noten'])>8:why.append('Exceeds eight-note immutable motif memory; complete form deferred.')

  if m['rolle']not in ('Hauptmelodie','Gegenstimme'):why.append('Explicit '+m['rolle']+' role is not converted into HM/GS.')
  contexts=[];unit=3840//m['raster_pro_takt']
  try:
   for c in m['stuetzakkorde']:
    pcs,b=chord(c['akkord']);melodic={n['offset']%12 for n in m['noten']if n['einsatz']<c['einsatz']+c['dauer']and n['einsatz']+n['dauer']>c['einsatz']}
    contexts.append(dict(harmony=sum(1<<p for p in pcs),melodic=sum(1<<p for p in melodic),bass=b,begin=c['einsatz']*unit,end=(c['einsatz']+c['dauer'])*unit,notes=sum(1<<i for i,n in enumerate(m['noten'])if n['einsatz']<c['einsatz']+c['dauer']and n['einsatz']+n['dauer']>c['einsatz'])))
  except KeyError:why.append('Unsupported exact source chord')

  if why:motif_deferred.append(dict(id='HS-'+m['id'],reason=' '.join(why)));continue
  motifs.append(dict(id=102000+int(m['id'][1:]),source='HS-'+m['id'],notes=m['noten'],steps=m['laenge_schritte'],unit=unit,xy=m['xy'],dialog=m['rolle']=='Gegenstimme',contexts=contexts,collection=sum(1<<p for p in m['skala_tonklassen'])))
 # Existing finite layer performer, no separate Shore clock or composition engine.
 decorate(figures,H,M)
 header='// Generated offline by scripts/shore/build.py; original research remains immutable.\n#pragma once\n#include "LayerPlan.h"\n#include "AuthoredMotifSource.h"\nnamespace stromscore::composition::shore {\ninline constexpr HarmonicLayerBinding harmonies[]={\n'
 for b in bindings:header+='{'+str(b['harmony'])+','+str(b['source'])+','+str(b['pedal'])+','+str(b['high'])+',-1,0,{},false,0,{},'+str(b['bass_register'])+',{'+','.join(map(str,b['bass']))+'}},\n'
 header+='};\ninline constexpr LayerFigure figures[]={\n'
 for f in figures:
  header+='[]{LayerFigure s;s.id='+str(f['id'])+';s.reference='+json.dumps(f['source'])+';s.part=FigurePart::'+f['part']+';s.period=Tick{'+str(f['period'])+'};s.count='+str(len(f['events']))+';s.y='+str(float(f['y']))+'f;s.z=.1f;'
  for i,e in enumerate(f['events']):header+='s.attacks['+str(i)+']={Tick{'+str(e['at'])+'},Tick{'+str(e['duration'])+'},'+str(e['pitch'])+','+str(e['velocity'])+',PitchReference::'+e['reference']+",{'A',-1}};"
  header+=coherent_cpp(f);header+='s.bassDegrees='+str(f['bass_degrees']).lower()+';return s;}(),\n'
 header+='};\n'
 for m in motifs:
  header+='inline constexpr AuthoredHarmonyContext context'+str(m['id'])+'[]={'+','.join('{'+str(c['harmony'])+','+str(c['melodic'])+','+str(c['bass'])+',Tick{'+str(c['begin'])+'},Tick{'+str(c['end'])+'},'+str(c['notes'])+'u}'for c in m['contexts'])+'};\n'
 header+='inline constexpr AuthoredMotifSource motifs[]={\n'
 for m in motifs:
  header+='[]{AuthoredMotifSource s{};s.id='+str(m['id'])+';s.num=s.den=4;s.steps='+str(m['steps'])+';s.count='+str(len(m['notes']))+';s.unit=Tick{'+str(m['unit'])+'};s.x='+str(m['xy'][0])+'f;s.y='+str(m['xy'][1])+'f;s.z=.1f;s.dialogOnly='+str(m['dialog']).lower()+';s.contexts=context'+str(m['id'])+';s.contextCount='+str(len(m['contexts']))+';s.collectionMask='+str(m['collection'])+'u;'
  for i,n in enumerate(m['notes']):header+='s.pitches['+str(i)+']='+str(48+n['offset'])+';s.at['+str(i)+']='+str(n['einsatz'])+';s.lengths['+str(i)+']='+str(n['dauer'])+';'
  header+='return s;}(),\n'
 header+='};\n}\n'
 # Reuse actual transition families where full harmonic timelines match; other connections use regular voice-leading.
 oldfamilies={f['id']:f for f in tr['families']};pairs=[]
 for i,a in enumerate(runtime):
  for b in runtime[i+1:]:
   ca,cb=a['template']['chords'],b['template']['chords'];family=None
   if len(ca)==len(cb)and all((c['root'],c['bass'],c['bars'],c.get('bar_divisor',1))==(d['root'],d['bass'],d['bars'],d.get('bar_divisor',1))for c,d in zip(ca,cb)):
    for f in tr['families']:
     if f['operation']!='colour_voice' or len(f['colours'])!=2:continue
     for x,y in [(a,b),(b,a)]:
      changes=[(c['type'],d['type'])for c,d in zip(x['template']['chords'],y['template']['chords'])if c['type']!=d['type']]
      if changes and all(v==(f['colours'][0],f['colours'][-1])for v in changes):family=f['id'];aa,bb=x,y;break
     if family:break
   if family:
    tr['applications'].append(dict(id='shore_'+aa['source'][3:]+'_'+bb['source'][3:],profile='howardShore',genre='score',**{'from':aa['runtime_id'],'to':bb['runtime_id']},family=family));pairs.append((aa['source'],bb['source'],family))
 # A source-faithful texture family, held -> quarter pulse -> eighth pulse, no forced rest or harmony chain.
 # Only bridge real researched models sharing first root+bass; whole source figures are retained.
 texture=[f for f in figures if f['part']=='bassShort'and f['source']in ('HS-R08','HS-R22')]
 if texture:
  base=next(f for f in oldfamilies.values()if f['operation']=='layer_texture').copy();base.update(id='shore_pastoral_motion',reference='HS-R08/R22; complete authored bass figures, common performer. No obligatory timeline.',layer_states=[dict(group=0,sources=[0]*9),dict(group=0,sources=[0,0,0,texture[0]['id'],0,0,0,0,0])]);tr['families'].append(base)
  for x,y in [('H26','H42'),('H13','H40'),('H28','H48')]:
   a=next(v for v in runtime if v['source']=='HS-'+x);b=next(v for v in runtime if v['source']=='HS-'+y)
   ca,cb=a['template']['chords'][0],b['template']['chords'][0]
   if (ca['root'],ca['bass'])==(cb['root'],cb['bass']):tr['applications'].append(dict(id='shore_texture_'+x+'_'+y,profile='howardShore',genre='score',**{'from':a['runtime_id'],'to':b['runtime_id']},family=base['id']));pairs.append(('HS-'+x,'HS-'+y,base['id']))
 pairs=coherent_relations('howardShore',runtime,figures,read('morphing')['familien'],tr)
 for obj,key,order,idkey in orders:obj[key].sort(key=lambda row:order.get(row[idkey],len(order)))
 result={'Source/ShoreVocabulary.generated.h':header,'data/shore/vocabulary.json':encoded(dict(schema_version=1,harmonies=runtime,figures=figures,motifs=motifs,deferred_rhythm_lanes=deferred,deferred_motifs=motif_deferred,morphing=pairs))}
 for name,d in [('catalog',cat),('profiles',prof),('arrangements',arr),('notes',notes),('transitions',tr),('chord_types',ct)]:result['data/harmony/'+name+'.json']=encoded(d)
 print('Shore:',len(H),'harmonies,',len(figures),'complete rhythm lanes,',len(motifs),'complete motifs,',len(pairs),'morph relations')
 return result
if __name__=='__main__':
 for p,s in outputs().items():write(p,s)
