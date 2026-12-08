#!/usr/bin/env python3
"""Independent bounded Cinematic Americana projection; never executes supplied research scripts."""
from pathlib import Path
import sys,json,collections,copy,importlib.util
from audit import IV,chord
ROOT=Path(__file__).resolve().parents[2];DIR=ROOT/'docs/research/americana';DATA=DIR/'canonical/daten'
def read(n):return json.loads((DATA/(n+'.json')).read_text(encoding='utf-8'))
def load(n):return json.loads((ROOT/'data/harmony'/(n+'.json')).read_text(encoding='utf-8'))
def enc(d):return json.dumps(d,ensure_ascii=False,indent=2)+'\n'

sys.path.insert(0,str(ROOT/'scripts/quality'));from coherence import decorate,cpp as coherent_cpp,relations as coherent_relations

def outputs():
 H=read('harmonische_modelle')['modelle'];R=read('rhythmische_modelle')['modelle'];M=read('motive')['motive'];MF=read('morphing')['familien']
 cat,prof,arr,notes,tr,ct=[load(n)for n in ('catalog','profiles','arrangements','notes','transitions','chord_types')]
 orders=[(obj,key,{row[idkey]:i for i,row in enumerate(obj[key])},idkey)for obj,key,idkey in [(cat,'sources','id'),(cat,'templates','id'),(prof,'profiles','id'),(arr,'recipes','id'),(arr,'bindings','template_id'),(notes,'entries','template_id'),(tr,'families','id'),(tr,'applications','id')]]
 cat['templates']=[t for t in cat['templates']if not t['symbol'].startswith('americanaH')];cat['sources']=[s for s in cat['sources']if s['id']!='americana_canonical'];prof['profiles']=[p for p in prof['profiles']if p['symbol']!='americana'];arr['recipes']=[s for s in arr['recipes']if not s['id'].startswith('americana_')];arr['bindings']=[s for s in arr['bindings']if not 120000<s['template_id']<120072];notes['entries']=[s for s in notes['entries']if not 120000<s['template_id']<120072];tr['families']=[s for s in tr['families']if not s['id'].startswith('americana_')];tr['applications']=[s for s in tr['applications']if s['profile']!='americana']
 shapes=collections.defaultdict(list)
 for t in ct['types']:shapes[tuple(sorted(n%12 for n in t['intervals']))].append(t['id'])
 suffixes={(0,2,4,7,9):'6/9',(0,4,6):'(3,#11,no5)',(0,4,6,10):'7(b5)',(0,4,8,9):'6(#5)',(0,2,4,8):'add9(#5)',(0,3,8,10):'m7(#5)',(0,3,8):'m(#5)',(0,1,7):'sus(b2)',(0,1,4,6):'addb9(b5)',(0,4,6,9):'6(b5)',(0,1,4,7,11):'maj7(addb9)',(0,4,6,11):'maj7(b5)',(0,5,8,10):'7sus4(#5)',(0,2,4,8,9):'6/9(#5)',(0,1,4,8,9):'6(addb9,#5)',(0,2,4,6):'add9(b5)',(0,1,6):'sus(b2,b5)',(0,1,4,7,9):'6(addb9)',(0,1,4,6,9):'6(addb9,b5)'}
 wanted=sorted({tuple(sorted((p-c['grundton'])%12 for p in v['tonklassen']))for h in H for vs in (h['zwillinge']or{}).values()for c,v in zip(h['akkorde'],vs)}|{tuple(sorted((p-c['grundton'])%12 for p in c['tonklassen']))for h in H for c in h['akkorde']})
 for pcs in wanted:
  if pcs in shapes:continue
  sym='Colour'+'_'.join(map(str,pcs));ct['types'].append(dict(id=sym,value=len(ct['types']),suffix=suffixes.get(pcs,'('+','.join(map(str,pcs))+')'),minor=3 in pcs and 4 not in pcs,intervals=list(pcs)));shapes[pcs].append(sym)
 preferred={'M':'Maj','m':'Min','5':'Power5','sus2':'Sus2','sus4':'Sus4','add9':'Add9','madd9':'MinorAdd9','maj7':'Maj7','m7':'Min7','7sus4':'Sus4Dom7','o':'Dim','o7':'Dim7','ø7':'HalfDim7','m6':'Min6','M6':'Six','mMaj7':'MinMaj7','aug':'Aug'}
 def exact(c,pcs=None):
  choices=shapes[tuple(sorted((p-c['grundton'])%12 for p in (c['tonklassen']if pcs is None else pcs)))];assert choices;return preferred.get(c['qualitaet'])if preferred.get(c['qualitaet'])in choices else choices[0]
 def voices(cs):
  return [dict(notes=[p-12 for p in c['voicing_ober']],held=sorted({p-12 for p in c['voicing_ober']}&{p-12 for p in cs[i-1]['voicing_ober']}),bass=c['voicing_bass']-12)for i,c in enumerate(cs)]
 cat['sources'].append(dict(id='americana_canonical',text='docs/research/americana/canonical; independent constructed Americana vocabulary, not known themes or transcriptions.',verification='independently_checked_constructions'))
 harmonies=[];bindings=[]
 for h in H:
  n=int(h['id'][1:]);rid=120000+n;cs=h['akkorde'];chs=[]
  for c in cs:
   span=c['dauer_viertel'];d=dict(root=c['grundton'],type=exact(c),bars=span//4 if span%4==0 else span//2,bass=c['bass_tonklasse'])
   if span%4:d['bar_divisor']=2
   chs.append(d)
  t=dict(id=rid,symbol=f'americanaH{n:02}',name=f'AM-{h["id"]} – {h["name"]}',xyz=[h['x'],h['y'],.1],genres=['score'],tonality=dict(center_pc=0,mode='automatic'),source_ref='americana_canonical',chords=chs,period_bars=int(h['periode_takte']),coloration='flexible',voicings=voices(cs),melodic_collection=sorted({p for c in cs for p in c['tonklassen']}))
  if h['zwillinge']:
   t['unrest_colours']=dict(mild_at=.125,strong_at=.425,frames=[dict(types=[exact(c,v['tonklassen'])for c,v in zip(cs,h['zwillinge'][name])],voicings=voices(h['zwillinge'][name]))for name in ('leicht','stark')])
  cat['templates'].append(t);recipe=f'americana_{n:02}';arr['recipes'].append(dict(id=recipe,arp=['ArpUp','ArpCircle']if h['x']>.5 else['ArpCell','ArpCircle'],bass=['BassHeld','BassHalf']if h['y']<.35 else['BassHalf','BassPulse'],pad='PadHeld',hook=None));arr['bindings'].append(dict(template_id=rid,recipe=recipe));notes['entries'].append(dict(template_id=rid,idea=h['ausdruck']+' '+h['begruendung']+' Source '+h['quellenbezug']+'; constructed; hearing pending.',instruments='External instrumentation; optional piano/strings/solo wind, no mandated patch.'))
  if True:
   pedals=h['pedal_tonklassen'];bindings.append(dict(harmony=rid,source=n,pedal=pedals[0]if pedals else -1,high=48+h['pedal_offsets'][1]if len(pedals)>1 else -1,bass_register=48+h['pedal_offsets'][0]-pedals[0]if pedals else 36,bass=[48+c['voicing_bass']for c in cs[:8]]))
  harmonies.append(dict(source='AM-'+h['id'],runtime_id=rid,template=t,texture=h['texturprofil'],suggested_rhythms=h['rhythmen'],pedals=h['pedal_tonklassen']))
 prof['profiles'].append(dict(id=11,symbol='americana',name='Cinematic Americana',harmony_selection_only=False,weights=[],score_pool=[h['runtime_id']for h in harmonies]))
 roles={'Lange Fläche':'harmonyLong','Kurze Fläche':'harmonyShort','Langer Bass':'bassLong','Kurzer Bass':'bassShort','Arpeggio':'movement','Tupfer':'impulse'}
 byR=collections.defaultdict(list)
 for h in H:
  for r in h['rhythmen']:byR[r].append((h['x'],h['y']))
 figures=[];deferred=[];drums=[]
 for r in R:
  unit=3840//r['raster_pro_takt']
  for lane,ev in r['spuren'].items():
   per=r['spur_perioden'].get(lane,r['periode_schritte']);period=per*unit;fs={n['tonfunktion']for n in ev}
   if lane=='Drums':
    for fn in sorted(fs):
     hits=[n for n in ev if n['tonfunktion']==fn]
     if unit==240 and per in (16,32):drums.append(dict(source='AM-'+r['id'],name=r['name']+' / '+fn[3:],period=per,events=hits))
     else:deferred.append(dict(id='AM-'+r['id'],lane=lane+' '+fn,reason='Complete drum cycle needs non-16/32 or ternary step contract; not truncated.'))
    continue
   why=[]
   if lane not in roles:why.append('No source-faithful native role consumer in the shared layer contract; no role reassignment.')
   if len(ev)>64:why.append('Complete lane exceeds existing 64-attack figure contract; never truncated.')
   if fs&{'NX','B+1','B-1'}:why.append('Explicit future-bass/chromatic resolution contract not yet available; whole lane deferred.')
   if why:deferred.append(dict(id='AM-'+r['id'],lane=lane,reason=' '.join(why)));continue
   attacks=[]
   for e in ev:
    fn=e['tonfunktion'];ref='root';pitch=0;function='A';target=-1
    if fn.startswith('B'):ref='bass';pitch=int(fn[1:]or'0')
    elif fn=='Q':ref='nearestBassFifth'
    elif fn.startswith('T'):ref='bassThird';pitch=12+int(fn[1:]or'0')
    elif fn=='V':ref='chord'
    elif fn=='V-':ref='chordWithoutTop'
    elif fn in ('A*+1','A*-1'):ref='voicingNeighbor';pitch=1 if fn[-2:] =='+1'else -1;function='V'
    elif fn=='A*':ref='voicingTone';pitch=-1
    elif fn.startswith('A'):ref='voicingTone';pitch=int(fn[1:])-1
    else:raise ValueError(fn)
    attacks.append(dict(at=e['einsatz']*unit,duration=e['dauer']*unit,velocity=e['velocity'],reference=ref,pitch=pitch,function=function,target=target))
   valid=True
   for i,a in enumerate(attacks):
    if a['function']!='V':continue
    for step in range(1,len(attacks)):
     j=(i+step)%len(attacks);b=attacks[j];at=b['at']+(period if j<=i else 0)
     if at>a['at']+a['duration']+960:break
     if b['reference']=='voicingTone'and b['pitch']==-1:a['target']=j;break
    if a['target']<0:valid=False
   if not valid:deferred.append(dict(id='AM-'+r['id'],lane=lane,reason='Diatonic neighbor has no close explicit top-voice resolution in the complete source lane.'));continue
   centre=byR.get(r['id'],[]);y=sum(p[1]for p in centre)/len(centre)if centre else .4
   figures.append(dict(id=121000+int(r['id'][1:])*10+list(roles).index(lane),source='AM-'+r['id'],part=roles[lane],period=period,events=attacks,y=y,z=.1,xLow=0.,xHigh=1.,group=0,bass_degrees=roles[lane]in('bassLong','bassShort')and any(a['reference']!='bass'for a in attacks)))
 # Exact whole-lane rhythmic twins share one source-cycle origin; no time interpolation.
 twin_records=[]
 for twin in read('unruhe')['rhythmische_zwillinge']:
  for lane,ev in twin['spuren'].items():
   original=next((f for f in figures if f['source']=='AM-'+twin['rhythmus'] and f['part']==roles.get(lane)),None)
   if not original:continue
   source=next(r for r in R if r['id']==twin['rhythmus']);unit=3840//source['raster_pro_takt']
   if len(ev)!=len(original['events']):raise ValueError('incomplete twin')
   variant=copy.deepcopy(original);variant['id']+=500;threshold=.125 if twin['stufe']=='leicht' else .425
   original['unrest_high']=threshold;variant['unrest_low']=threshold;variant['unrest_base']=original['id']
   for e,n in zip(variant['events'],ev):e.update(at=n['einsatz']*unit,duration=n['dauer']*unit,velocity=n['velocity'])
   assert [e['tonfunktion']for e in ev]==[e['tonfunktion']for e in source['spuren'][lane]]
   figures.append(variant);twin_records.append(dict(source=twin['rhythmus'],lane=lane,base=original['id'],variant=variant['id'],threshold=threshold))
 cells=[]
 for m in M:
  if m['rolle']not in ('Tupfer','Arpeggio')or len(m['noten'])>8:continue
  # Native-role cells use strict actual chord-tone validation. No aggregate NCT permission.
  legal=all(n['offset']%12 in c['tonklassen']for n in m['noten']for c in m['stuetzakkorde']if n['einsatz']<c['einsatz']+c['dauer']and n['einsatz']+n['dauer']>c['einsatz'])
  if not legal:continue
  unit=3840//m['raster_pro_takt'];f=dict(id=123000+int(m['id'][1:]),source='AM-'+m['id'],part='impulse'if m['rolle']=='Tupfer'else'movement',period=m['laenge_schritte']*unit,events=[dict(at=n['einsatz']*unit,duration=n['dauer']*unit,velocity=72,reference='fixed',pitch=48+n['offset'],function='A',target=-1)for n in m['noten']],y=m['xy'][1],z=.1,xLow=0.,xHigh=1.,group=0,bass_degrees=False)
  figures.append(f);cells.append(m['id'])
 motifs=[];motif_deferred=[]
 for m in M:
  if m['id']in cells:continue
  why=[]
  if len(m['noten'])>8:why.append('Complete source exceeds eight-note immutable memory; never truncated.')
  if m['rolle']not in ('Hauptmelodie','Gegenstimme'):why.append('Native '+m['rolle']+' source remains deferred until exact per-event context is supported for that layer role; not reassigned.')
  if why:motif_deferred.append(dict(id='AM-'+m['id'],reason=' '.join(why)));continue
  unit=3840//m['raster_pro_takt'];contexts=[]
  for c in m['stuetzakkorde']:
   pcs,b=chord(c['akkord']);indices=[i for i,n in enumerate(m['noten'])if n['einsatz']<c['einsatz']+c['dauer']and n['einsatz']+n['dauer']>c['einsatz']]
   contexts.append(dict(harmony=sum(1<<p for p in pcs),melodic=sum(1<<p for p in {m['noten'][i]['offset']%12 for i in indices}),bass=b,begin=c['einsatz']*unit,end=(c['einsatz']+c['dauer'])*unit,notes=sum(1<<i for i in indices)))
  motifs.append(dict(id=122000+int(m['id'][1:]),source='AM-'+m['id'],notes=m['noten'],steps=m['laenge_schritte'],unit=unit,xy=m['xy'],dialog=m['rolle']=='Gegenstimme',contexts=contexts,collection=sum(1<<p for p in m['skala_tonklassen'])))
 decorate(figures,H,M)
 header='// Generated offline by scripts/americana/build.py; original research remains immutable.\n#pragma once\n#include "LayerPlan.h"\n#include "AuthoredMotifSource.h"\nnamespace stromscore::composition::americana {\ninline constexpr HarmonicLayerBinding harmonies[]={\n'
 for b in bindings:header+='{'+str(b['harmony'])+','+str(b['source'])+','+str(b['pedal'])+','+str(b['high'])+',-1,0,{},false,0,{},'+str(b['bass_register'])+',{'+','.join(map(str,b['bass']))+'}},\n'
 header+='};\ninline constexpr LayerFigure figures[]={\n'
 for f in figures:
  header+='[]{LayerFigure s;s.id='+str(f['id'])+';s.reference='+json.dumps(f['source'])+';s.part=FigurePart::'+f['part']+';s.period=Tick{'+str(f['period'])+'};s.count='+str(len(f['events']))+';s.y='+str(float(f['y']))+'f;s.z=.1f;'
  for i,e in enumerate(f['events']):header+='s.attacks['+str(i)+']={Tick{'+str(e['at'])+'},Tick{'+str(e['duration'])+'},'+str(e['pitch'])+','+str(e['velocity'])+',PitchReference::'+e['reference']+",{'"+e['function']+"',-1,"+str(e['target'])+'}};'
  header+='s.unrestLow='+str(float(f.get('unrest_low',0)))+'f;s.unrestHigh='+str(float(f.get('unrest_high',1)))+'f;s.unrestBase='+str(f.get('unrest_base',0))+';';header+=coherent_cpp(f);header+='s.bassDegrees='+str(f['bass_degrees']).lower()+';return s;}(),\n'
 header+='};\n'
 for m in motifs:header+='inline constexpr AuthoredHarmonyContext context'+str(m['id'])+'[]={'+','.join('{'+str(c['harmony'])+','+str(c['melodic'])+','+str(c['bass'])+',Tick{'+str(c['begin'])+'},Tick{'+str(c['end'])+'},'+str(c['notes'])+'u}'for c in m['contexts'])+'};\n'
 header+='inline constexpr AuthoredMotifSource motifs[]={\n'
 for m in motifs:
  header+='[]{AuthoredMotifSource s{};s.id='+str(m['id'])+';s.num=s.den=4;s.steps='+str(m['steps'])+';s.count='+str(len(m['notes']))+';s.unit=Tick{'+str(m['unit'])+'};s.x='+str(m['xy'][0])+'f;s.y='+str(m['xy'][1])+'f;s.z=.1f;s.dialogOnly='+str(m['dialog']).lower()+';s.contexts=context'+str(m['id'])+';s.contextCount='+str(len(m['contexts']))+';s.collectionMask='+str(m['collection'])+'u;'
  for i,n in enumerate(m['notes']):header+='s.pitches['+str(i)+']='+str(48+n['offset'])+';s.at['+str(i)+']='+str(n['einsatz'])+';s.lengths['+str(i)+']='+str(n['dauer'])+';'
  header+='return s;}(),\n'
 header+='};\n}\n'
 # Reuse actual shared morph families; incompatible complete timelines retain regular harmonic entry/voice leading.
 base=copy.deepcopy(next(f for f in tr['families']if f['operation']=='layer_texture'));base.update(id='americana_lyrical_motion',reference='AM R02/R05: held -> complete pastoral bass, shared spatial performer, no mandatory chain.',layer_states=[dict(group=0,sources=[0]*9),dict(group=0,sources=[0,0,next(f['id']for f in figures if f['source']=='AM-R05'and f['part']=='bassLong'),0,0,0,0,0,0])]);tr['families'].append(base)
 second=copy.deepcopy(base);second.update(id='americana_celesta_motion',reference='AM R08/R11: sparse individual piano tones -> complete piano texture.',layer_states=[dict(group=0,sources=[0,0,0,0,next(f['id']for f in figures if f['source']=='AM-R08'),0,0,0,0]),dict(group=0,sources=[0,0,0,0,next(f['id']for f in figures if f['source']=='AM-R11'),0,0,0,0])]);tr['families'].append(second)
 pairs=[];byH={h['source'][3:]:h for h in harmonies}
 for f in MF:
  a,b=byH[f['von']],byH[f['nach']];c,d=a['template']['chords'][0],b['template']['chords'][0]
  if(c['root'],c['bass'])!=(d['root'],d['bass']):pairs.append(dict(source=f['id'],from_id=f['von'],to_id=f['nach'],mode='regular',reason='Different first root/bass; preserve regular contextual entry.'));continue
  family=base['id']if b['template']['xyz'][1]>=.25 else second['id']
  tr['applications'].append(dict(id='americana_'+f['id'],profile='americana',genre='score',**{'from':a['runtime_id'],'to':b['runtime_id']},family=family));pairs.append(dict(source=f['id'],from_id=f['von'],to_id=f['nach'],mode=family,reason='Whole source timelines retain actual harmonic entry; spatial texture adds complete figure without two compositions.'))
 pairs=coherent_relations('americana',harmonies,figures,MF,tr)
 for obj,key,order,idkey in orders:obj[key].sort(key=lambda row:order.get(row[idkey],len(order)))
 result={'Source/AmericanaVocabulary.generated.h':header,'data/americana/vocabulary.json':enc(dict(schema_version=1,harmonies=harmonies,figures=figures,motifs=motifs,drums=drums,deferred_rhythm_lanes=deferred,deferred_motifs=motif_deferred,native_motif_cells=cells,rhythmic_twins=twin_records,morphing=pairs))}
 drumHeader='// Generated offline source presets: apply only to an explicitly selected user lane.\n#pragma once\n #include "XmasDrums.generated.h"\nnamespace stromscore::drums {\ninline constexpr AuthoredDrumPreset americanaPresets[]={\n'
 for d in drums:
  velocities=[0]*32
  for e in d['events']:velocities[e['einsatz']]=e['velocity']
  drumHeader+='{'+json.dumps(d['source']+' '+d['name'],ensure_ascii=False)+','+str(d['period'])+',{'+','.join(map(str,velocities))+'}},\n'
 drumHeader+='};\ninline bool applyAmericanaPreset(Settings& s,int preset,int row){if(preset<0||preset>=int(std::size(americanaPresets))||row<0||row>=tracks)return false;const auto& source=americanaPresets[preset];auto& lane=s.lanes[row];lane.steps=0;lane.stepVelocity={};for(int i=0;i<source.length;++i){lane.setStep(i,source.velocity[i]?1:0);lane.stepVelocity[i]=source.velocity[i];}return true;}\n}\n'
 result['Source/AmericanaDrums.generated.h']=drumHeader
 for name,d in [('catalog',cat),('profiles',prof),('arrangements',arr),('notes',notes),('transitions',tr),('chord_types',ct)]:result['data/harmony/'+name+'.json']=enc(d)
 print('Cinematic Americana:',len(H),'H,',len(figures)-len(cells),'whole R lanes +',len(cells),'native-role cells,',len(motifs),'whole motifs,',len(drums),'manual drum lanes,',sum(p['mode']!='regular'for p in pairs),'spatial morph relations')
 return result
if __name__=='__main__':
 for name,text in outputs().items():
  p=ROOT/name
  if '--check'in sys.argv:assert p.read_text(encoding='utf-8')==text,'stale '+name
  else:p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8')
