#!/usr/bin/env python3
"""Validate shared musical transition descriptions OFF the audio thread."""
from pathlib import Path
import argparse,copy,json,math,sys,re
from functools import lru_cache
import build_barry_vocabulary as barry
import generate_harmony_catalog as harmony
ROOT=Path(__file__).resolve().parents[1]
class ValidationError(ValueError):pass
def require(ok,message):
 if not ok:raise ValidationError(message)
def exact(v,keys,label):require(isinstance(v,dict) and set(v)==set(keys),label+': missing or unknown properties')
def integer(v,lo,hi):return type(v)is int and lo<=v<=hi
def text(v):return isinstance(v,str) and bool(v.strip()) and '\0' not in v
def load(path=None):
 def pairs(xs):
  d={}
  for k,v in xs:require(k not in d,'duplicate key '+k);d[k]=v
  return d
 return json.loads((path or ROOT/'data/harmony/transitions.json').read_text(),object_pairs_hook=pairs)
def endpoints(a,hd):
 profiles={p['symbol']:p for p in hd['profiles.json']['profiles']};templates={t['id']:t for t in hd['catalog.json']['templates']};p=profiles[a['profile']];ends=[]
 for i in [a['from'],a['to']]:
  t=copy.deepcopy(templates[i])
  if a['genre']=='score':t.update({k:v for o in p.get('score_overrides',[]) if o['template_id']==i for k,v in o.items() if k!='template_id'})
  ends.append(t)
 return ends

def colour_slots(a,hd):
 x,y=endpoints(a,hd);return sum(1<<i for i,(c,d) in enumerate(zip(x['chords'],y['chords'])) if c['type']!=d['type'])

@lru_cache(None)
def rhythm_sources():return {int(r['id'][-2:]):r for r in barry.read()['rhythms'] if r['enabled']}
@lru_cache(None)
def sequence_sources():
 text=(ROOT/'Source/DarkSynthVocabulary.generated.h').read_text().split('SequenceSource sources[]={',1)[1].split('SequenceSource events[]',1)[0]
 return {int(i):b=='true' for i,b in re.findall(r'^\{(\d+),"[^"]+",(true|false),',text,re.M)}
@lru_cache(None)
def layer_sources(profile):
 name={'bernardHerrmann':'herrmann','jerryGoldsmith':'goldsmith','howardShore':'shore','xmas':'xmas','americana':'americana'}.get(profile)
 require(name is not None,'no declared layer consumer in this profile')
 return {f['id']:f for f in json.loads((ROOT/'data'/name/'vocabulary.json').read_text())['figures']}
LAYER_ROLES=('harmonyLong','harmonyShort','bassLong','bassShort','movement','impulse','effect','dialog','melody')
@lru_cache(None)
def stock_symbols():
 text=(ROOT/'Source/ArrangementTypes.h').read_text();return {kind:set(re.search(r'enum '+kind+r' \{([^}]+)',text)[1].replace('= 0','').replace('\n','').replace(' ','').split(',')[:-1]) for kind in ('PadPattern','BassPattern','ArpFigure')}

def _validate(d,hd=None):
 hd=hd or harmony.load(ROOT/'data/harmony');harmony.validate(hd)
 exact(d,['schema_version','geometry','families','applications'],'transitions');require(type(d['schema_version'])is int and d['schema_version']==1,'unsupported transition schema')
 g=d['geometry'];exact(g,['selection_space','weights_squared','radius_squared_ratio'],'geometry')
 require(g['selection_space'] in ('xyz','xy'),'unknown selection space')
 require(type(g['weights_squared'])is list and len(g['weights_squared'])==3 and all(type(x)in(int,float) and math.isfinite(x) and x>0 for x in g['weights_squared']),'positive finite axis weights required')
 require(g['weights_squared'][0]==1,'normalized X weight required')
 require(type(g['radius_squared_ratio'])in(int,float) and math.isfinite(g['radius_squared_ratio']) and 0<g['radius_squared_ratio']<=1,'invalid local radius')
 types={t['id']:t for t in hd['chord_types.json']['types']};families={};templates={t['id']:t for t in hd['catalog.json']['templates']};profiles={p['symbol']:p for p in hd['profiles.json']['profiles']}
 require(type(d['families'])is list and bool(d['families']),'families required')
 for f in d['families']:
  exact({k:v for k,v in f.items() if k not in ('guide_motion','stock_styles','sequence_states','layer_states')},['id','operation','meters','colours','guide','common','base_selection','target_at','coloration','bass_cells','phase','entry','reference'],'family')
  require(f.get('guide_motion','stepwise') in ('stepwise','nearest','add_remove'),'unsupported guide motion')
  require(text(f['id']) and f['id'] not in families,'duplicate/missing family ID');families[f['id']]=f
  require(f['operation'] in ('regular','colour_voice','articulation','texture','sequence_texture','layer_texture'),'unsupported operation')
  require(type(f['meters'])is list and bool(f['meters']),'meters required')
  for m in f['meters']:require(type(m)is list and len(m)==2 and integer(m[0],1,32) and type(m[1])is int and m[1] in (2,4,8,16),'invalid meter')
  require(len(set(map(tuple,f['meters'])))==len(f['meters']),'duplicate meter')
  require(f['base_selection'] in ('terminal_state','fraction'),'unknown harmonic base selection')
  require(type(f['target_at'])in(int,float) and math.isfinite(f['target_at']) and 0<f['target_at']<1,'invalid harmonic target fraction')
  require(f['coloration'] in ('explicit','explicit_with_unrest','source'),'invalid colour interpretation')
  require(f['phase']=='scene_phrase' and f['entry'] in ('join_metric_cell','harmonic_context'),'unsupported phase/entry contract')
  require(text(f['reference']),'source/reference required')
  require(type(f['colours'])is list and type(f['guide'])is list and type(f['common'])is list and type(f['bass_cells'])is list,'arrays required')
  if f['operation']=='colour_voice':
   require(len(f['colours'])>=2 and len(f['guide'])==len(f['colours']),'colour states and guide disagree')
   require(len(set(f['colours']))==len(f['colours']) and all(c in types for c in f['colours']),'unknown/duplicate chord definition; no aliases')
   require(len(f['common'])>=2 and len(set(f['common']))==len(f['common']) and all(integer(x,0,11) for x in f['common']),'invalid stable chord tones')
   require(all(integer(x,-1 if f.get('guide_motion')=='add_remove' else 0,11) for x in f['guide']),'invalid guide pitch class')
   for c,n in zip(f['colours'],f['guide']):require({v%12 for v in types[c]['intervals']}==set(f['common'])|({n} if n>=0 else set()) and n not in f['common'],'state does not implement its declared single colour voice')
   if f.get('guide_motion','stepwise')=='stepwise':require(all(0<min((a-b)%12,(b-a)%12)<=2 for a,b in zip(f['guide'],f['guide'][1:])),'guide is not stepwise')
   if f.get('guide_motion')=='add_remove':require(len(f['guide'])==2 and f['guide'].count(-1)==1,'one explicitly added/removed colour required')
   require(f['base_selection']=='terminal_state' and len(f['bass_cells'])<=1,'unsupported colour base/bass contract')
   require(math.isclose(f['target_at'],1-1/(2*(len(f['colours'])-1)),abs_tol=1e-12),'terminal harmonic target disagrees with colour-state positions')
  else:require(f['coloration']=='source','non-colour family must use source coloration');require(not(f['colours'] or f['guide'] or f['common']) and f['base_selection']=='fraction','non-colour family contains colour rules')
  stock=f.get('stock_styles',[]);require(type(stock)is list,'stock styles must be an array')
  if f['operation']=='texture':
   require(len(stock)>=2 and not f['bass_cells'] and f['entry']=='harmonic_context','texture requires complete stock states and contextual entry, no competing bass emitter')
   symbols=stock_symbols()
   for st in stock:
    exact(st,['bass','pad','arp','rhythm'],'stock style')
    require(st['bass'] in symbols['BassPattern'] and st['pad'] in symbols['PadPattern'] and st['arp'] in symbols['ArpFigure'],'unknown stock performer; no aliases')
    require(integer(st['rhythm'],0,9999),'invalid rhythm reference')
    if st['rhythm']:
     r=rhythm_sources().get(st['rhythm']);require(r is not None and r['roles']==['movement'] and r['meter'] in f['meters'],'rhythm must be an existing metre-compatible movement-only source')
  else:require(not stock,'stock styles require texture operation')
  seq=f.get('sequence_states',[]);require(type(seq)is list,'sequence states must be an array')
  if f['operation']=='sequence_texture':
   require(len(seq)>=2 and not f['bass_cells'] and f['entry']=='harmonic_context','sequence texture requires existing complete figures and contextual entry')
   require(len({tuple(st.values()) for st in seq if isinstance(st,dict)})>=2,'sequence states must describe a real development')
   sources=sequence_sources()
   for st in seq:
    exact(st,['bass','arp','counter'],'sequence state')
    for role,ref in st.items():require(integer(ref,0,2**31-1) and (ref==0 or ref in sources and sources[ref]==(role=='bass')),'unknown or role-incompatible sequence source')
  else:require(not seq,'sequence states require sequence texture operation')
  layers=f.get('layer_states',[]);require(type(layers)is list,'layer states must be an array')
  if f['operation']=='layer_texture':
   require(len(layers)>=2 and not f['bass_cells'] and f['entry']=='harmonic_context','layer texture requires complete source states and contextual entry')
   for st in layers:
    exact(st,['group','sources'],'layer state');require(integer(st['group'],0,2**31-1),'invalid layer group')
    require(type(st['sources'])is list and len(st['sources'])==len(LAYER_ROLES) and all(integer(i,0,2**31-1) for i in st['sources']),'nine typed layer references required')
   require(len({(st['group'],tuple(st['sources']))for st in layers})>=2,'layer states must develop')
  else:require(not layers,'layer states require layer texture operation')
  for c in f['bass_cells']:
   exact(c,['period_ticks','rest_ticks'],'bass cell');require(integer(c['period_ticks'],0,2**31-1) and integer(c['rest_ticks'],0,2**31-1),'invalid bass time')
   require((c['period_ticks']==0 and c['rest_ticks']==0) or 0<=c['rest_ticks']<c['period_ticks'],'invalid rest/gate')
  if f['operation']=='regular':require(not f['bass_cells'],'regular transition must not introduce events')
  elif f['bass_cells']:require(f['bass_cells'][0]['period_ticks']==0,'held beginning required for this consumer')
  if f['operation']=='articulation':require(len(f['bass_cells'])>=2 and all(c['period_ticks']>0 for c in f['bass_cells'][1:]),'metric articulation states required')
 require(type(d['applications'])is list and bool(d['applications']),'applications required');seen=set();pairs=set()
 for a in d['applications']:
  exact(a,['id','profile','genre','from','to','family'],'application');require(text(a['id']) and a['id'] not in seen,'duplicate/missing application ID');seen.add(a['id'])
  require(a['profile'] in profiles and a['genre'] in ('score','pop_rock') and a['family'] in families,'unknown profile/genre/family reference')
  p=profiles[a['profile']];pool=hd['catalog.json']['pools']['pop_rock'] if a['genre']=='pop_rock' else p.get('score_pool',hd['catalog.json']['pools']['score'])
  require(integer(a['from'],1,0xffffffff) and integer(a['to'],1,0xffffffff) and a['from']!=a['to'] and a['from'] in pool and a['to'] in pool,'invalid or profile-ineligible endpoint')
  pair=(a['profile'],a['genre'],*sorted((a['from'],a['to'])));require(pair not in pairs,'duplicate pair, including reverse');pairs.add(pair)
  ends=[]
  for i in [a['from'],a['to']]:
   t=copy.deepcopy(templates[i]);require(a['genre'] in t['genres'],'genre-ineligible endpoint')
   if a['genre']=='score':t.update({k:v for o in p.get('score_overrides',[]) if o['template_id']==i for k,v in o.items() if k!='template_id'})
   ends.append(t)
  require(ends[0]['xyz'][:2]!=ends[1]['xyz'][:2],'coincident XY endpoints need a different spatial contract')
  f=families[a['family']]
  if f['operation']=='colour_voice':
   x,y=[t['chords'] for t in ends];require(len(x)==len(y),'colour fields must share slot structure')
   require(len(f['colours'])==2 or not any(t.get('voicings') for t in ends),'authored source voicings require exact endpoint colour states')
   changed=0
   for c,e in zip(x,y):
    require((c['root'],c['bass'],c['bars'],c.get('bar_divisor',1))==(e['root'],e['bass'],e['bars'],e.get('bar_divisor',1)),'incompatible colour roots/basses/durations')
    if c['type']!=e['type']:
     changed+=1;require(c['type']==f['colours'][0] and e['type']==f['colours'][-1],'endpoints do not match colour states')
   require(changed>0,'colour application changes no harmonic field')
  if f['operation']=='sequence_texture':require(a['profile']=='johnCarpenter','no declared sequence consumer in this profile')
  if f['operation']=='layer_texture':
   sources=layer_sources(a['profile'])
   for st in f['layer_states']:
    require(st['group']==0 or any(v.get('bundle',v.get('group'))==st['group'] for v in sources.values()),'unknown coordinated layer group')
    for role,ref in zip(LAYER_ROLES,st['sources']):
     require(ref==0 or ref in sources and sources[ref]['part']==role,'unknown or role-incompatible layer source')
     if ref and st['group']:require(sources[ref].get('bundle',sources[ref].get('group',0)) in (0,st['group']),'conflicting layer groups')

  if f['operation'] in ('articulation','texture','sequence_texture','layer_texture'):
   x,y=[t['chords'][0] for t in ends];bass=lambda c:c['root'] if c['bass'] is None else c['bass']
   require(x['root']==y['root'] and bass(x)==bass(y),'articulation entry fields must share root and bass')
 return d

def validate(d,hd=None):
 try:return _validate(d,hd)
 except (ValidationError,harmony.ValidationError):raise
 except (TypeError,KeyError,AttributeError,OverflowError,IndexError) as e:raise ValidationError('malformed typed transition data: '+str(e)) from e

def generate(d):
 hd=harmony.load(ROOT/'data/harmony')
 smax=max(1,max(len(f.get('stock_styles',[])) for f in d['families']));qmax=max(1,max(len(f.get('sequence_states',[])) for f in d['families']))
 lmax=max(1,max(len(f.get('layer_states',[])) for f in d['families']))
 cmax=max(1,max(len(f['colours']) for f in d['families']));bmax=max(1,max(len(f['bass_cells']) for f in d['families']));mmax=max(len(f['meters']) for f in d['families'])
 lines=['// Generated offline by scripts/generate_musical_transitions.py. Do not edit.','#pragma once','#include "HarmonyTypes.h"','#include "ArrangementTypes.h"','#include "ProfileIdentity.generated.h"','#include "MusicalTime.h"','#include <array>','#include <algorithm>','#include <cmath>','namespace stromscore::composition::morphing {','enum class Operation { regular, colourVoice, articulation, texture, sequenceTexture, layerTexture };','struct StockStyle { int bass,pad,arp,rhythm; };','struct SequenceStyle { std::array<int,3> sources; };','struct LayerStyle { int group;std::array<int,9> sources; };','struct BassCell { musicaltime::Tick period{},rest{}; };',f'struct Family {{ const char* id;Operation operation;int colourCount;std::array<int,{cmax}> colours;bool terminalSource;float targetAt;bool explicitColour;bool sourceUnrest;bool contextual;bool nearestGuide;unsigned commonMask;std::array<int,{cmax}> guides;int bassCount;std::array<BassCell,{bmax}> bass;int meterCount;std::array<std::array<int,2>,{mmax}> meters;int stockCount;std::array<StockStyle,{smax}> stock;int sequenceCount;std::array<SequenceStyle,{qmax}> sequences;int layerCount;std::array<LayerStyle,{lmax}> layers; }};','struct Application { ProfileId profile;int genre;WendungId from,to;int family;unsigned colourSlots; };','inline constexpr Family families[]={']
 for f in d['families']:
  op={'regular':'regular','colour_voice':'colourVoice','articulation':'articulation','texture':'texture','sequence_texture':'sequenceTexture','layer_texture':'layerTexture'}[f['operation']]
  colours=','.join(f['colours']);cells=','.join('{musicaltime::Tick{'+str(c['period_ticks'])+'},musicaltime::Tick{'+str(c['rest_ticks'])+'}}' for c in f['bass_cells']);meters=','.join('{'+','.join(map(str,m))+'}' for m in f['meters'])
  stock=','.join('{'+','.join(str(st[k]) for k in ('bass','pad','arp','rhythm'))+'}' for st in f.get('stock_styles',[]))
  seq=','.join('{{'+','.join(str(st[k]) for k in ('bass','arp','counter'))+'}}' for st in f.get('sequence_states',[]))
  layers=','.join('{'+str(st['group'])+',{{'+','.join(map(str,st['sources']))+'}}}' for st in f.get('layer_states',[]))
  lines.append('{'+json.dumps(f['id'])+',Operation::'+op+','+str(len(f['colours']))+',{{'+colours+'}},'+str(f['base_selection']=='terminal_state').lower()+','+str(float(f['target_at']))+'f,'+str(f['coloration'] in ('explicit','explicit_with_unrest')).lower()+','+str(f['coloration']=='explicit_with_unrest').lower()+','+str(f['entry']=='harmonic_context').lower()+','+str(f.get('guide_motion')=='nearest').lower()+','+str(sum(1<<n for n in f['common']))+'u,{{'+','.join(map(str,f['guide']))+'}},'+str(len(f['bass_cells']))+',{{'+cells+'}},'+str(len(f['meters']))+',{{'+meters+'}},'+str(len(f.get('stock_styles',[])))+',{{'+stock+'}},'+str(len(f.get('sequence_states',[])))+',{{'+seq+'}},'+str(len(f.get('layer_states',[])))+',{{'+layers+'}}},')
 lines+=['};','inline constexpr Application applications[]={']
 for a in d['applications']:
  idx=next(i for i,f in enumerate(d['families']) if f['id']==a['family']);lines.append('{ProfileId::'+a['profile']+','+('GenreScore' if a['genre']=='score' else 'GenrePopRock')+',static_cast<WendungId>('+str(a['from'])+'),static_cast<WendungId>('+str(a['to'])+'),'+str(idx)+','+str(colour_slots(a,hd) if d['families'][idx]['operation']=='colour_voice' else 0)+'u},')
 g=d['geometry'];lines+=['};',f'inline constexpr bool xyOnly={str(g["selection_space"]=="xy").lower()};',f'inline constexpr double yWeight={g["weights_squared"][1]},zWeight={g["weights_squared"][2]},radiusRatio={g["radius_squared_ratio"]};',
 'inline bool applies(const Application& a,ProfileId p,int genre,int num,int den){if(a.profile!=p||a.genre!=genre)return false;const auto& f=families[a.family];for(int i=0;i<f.meterCount;++i)if(f.meters[i][0]==num&&f.meters[i][1]==den)return true;return false;}',
 'inline int state(const Family& f,float t){const int count=f.layerCount?f.layerCount:f.sequenceCount?f.sequenceCount:f.stockCount?f.stockCount:f.colourCount?f.colourCount:f.bassCount;return std::clamp(static_cast<int>(std::lround((count-1)*t)),0,std::max(0,count-1));}',
 'inline WendungId source(const Application& a,float t){const auto& f=families[a.family];return (f.terminalSource?state(f,t)==f.colourCount-1:t>=f.targetAt)?a.to:a.from;}',
 'inline bool snapshotType(ProfileId profile,int genre,WendungId id,int slot,int type){if(slot<0||slot>=kCatalogChordSlots)return false;for(const auto& a:applications){const auto& f=families[a.family];if(a.profile!=profile||a.genre!=genre||f.operation!=Operation::colourVoice||!(a.colourSlots&(1u<<slot)))continue;for(int n=0;n<f.colourCount;++n){const auto base=n==f.colourCount-1?a.to:a.from;if(base==id&&f.colours[n]==type)return true;}}return false;}',
 '}'];return '\n'.join(lines)+'\n'
def main():
 p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');a=p.parse_args()
 try:d=validate(load());out=generate(d)
 except (ValidationError,harmony.ValidationError,ValueError,OSError) as e:print(e,file=sys.stderr);return 1
 target=ROOT/'Source/MusicalTransitions.generated.h'
 if a.check:
  if not target.exists() or target.read_text()!=out:print('musical transition data/header drift',file=sys.stderr);return 1
 else:target.write_text(out)
 print('Musical transitions: '+str(len(d['families']))+' validated families, '+str(len(d['applications']))+' explicit applications; no runtime validation.')
 return 0
if __name__=='__main__':sys.exit(main())
