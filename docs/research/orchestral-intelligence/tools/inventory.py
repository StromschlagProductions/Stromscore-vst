"""Read-only inventory of runtime authoring data, compiled eligibility and archived sources."""
from pathlib import Path
import json,csv,hashlib,collections,fractions,re
ROOT=Path(__file__).resolve().parents[4];OUT=ROOT/'docs/research/orchestral-intelligence';rows=[]
load=lambda p:json.loads((ROOT/p).read_text())
runtime=load('docs/research/orchestral-intelligence/measurements/runtime-tables.json');catalog=load('data/harmony/catalog.json')['templates'];types=load('data/harmony/chord_types.json')['types'];typ={t['id']:t for t in types}
profiles={p['id']:p for p in runtime['profiles']};membership=collections.defaultdict(list)
for p in profiles.values():
 for h in p['harmonies']:
  if h['weight']>0:membership[h['id']].append(p['id'])
for h in catalog:
 durations=[fractions.Fraction(c['bars'],c.get('bar_divisor',1))for c in h['chords']]
 pcs=[]
 for c in h['chords']:pcs.append(sorted({(c['root']+v)%12 for v in typ[c['type']]['intervals']}))
 rows.append(dict(kind='harmony',id=str(h['id']),canonical=h['name'].split(' ')[0],name=h['name'],profiles=membership[h['id']],compiled=True,source='data/harmony/catalog.json',period_bars=str(sum(durations)),events=len(h['chords']),xyz=h['xyz'],details={'chords':h['chords'],'pitch_classes_relative_C':pcs,'coloration':h['coloration'],'voicings':h.get('voicings',[]),'source_ref':h['source_ref'],'tonality':h['tonality']}))
for p in sorted((ROOT/'data').rglob('*.json')):
 if p.name not in ['vocabulary.json','motifs.json']:continue
 d=json.loads(p.read_text());namespace=p.parent.name
 for category in ['figures','rhythms','motifs','sequences','leads','events','drums','deferred_rhythm_lanes','deferred_motifs','native_motif_cells','rhythmic_twins']:
  for n,e in enumerate(d.get(category,[])):
   if not isinstance(e,dict):continue
   enabled=e.get('enabled',True)and not category.startswith('deferred')
   notes=e.get('events',e.get('notes',[]));period=e.get('period','')
   if not period and 'steps'in e:period=e['steps']*e.get('unit',240)
   if isinstance(period,(int,float)):period=str(fractions.Fraction(period)/3840)
   identifier=e.get('runtime_id',e.get('id',e.get('source',str(n))))
   rows.append(dict(kind=category,id=str(identifier),canonical=str(e.get('source',e.get('id',''))),name=e.get('name',''),profiles=[namespace],compiled=enabled,source=str(p.relative_to(ROOT)),period_bars=str(period),events=len(notes),xyz=e.get('xyz',e.get('xy',[])),details=e))
# The compiled consumer registry is authoritative, particularly Dark Synth's merged sources.
for profile in runtime['profiles']:
 for e in profile.get('compiled_sources',[]):
  rows.append(dict(kind='compiled_'+e['kind'],id=str(e['id']),canonical=e.get('reference',''),name=e.get('reference',''),profiles=[profile['id']],compiled=True,source='Source/CompositionPolicy.h + generated source tables',period_bars=str(fractions.Fraction(e['period'],3840)),events=e['events'],xyz=[],details=e))
for category,key in [('piano','piano'),('brass','brass')]:
 for e in runtime[key]:rows.append(dict(kind=category,id=str(e['id']),canonical=e['name'],name=e['name'],profiles=[e['profile']]if category=='brass'else[],compiled=True,source='Source/OrchestralColours.generated.h',period_bars=str(fractions.Fraction(e['period'],3840)),events=e['events'],xyz=[],details=e))
# Preserve canonical status as a separate layer; old inventories are not current compatibility verdicts.
archives=[]
for p in sorted((ROOT/'docs/research').rglob('TECHNICAL_INVENTORY.json')):
 d=json.loads(p.read_text());records=d.get('templates',d.get('records',[]))
 if isinstance(records,dict):records=[{'id':k,'record':v}for k,v in records.items()]
 for r in records:
  if isinstance(r,dict):archives.append({'file':str(p.relative_to(ROOT)),'record':r,'historical':True})
(OUT/'INVENTORY.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
fields=['kind','id','canonical','name','profiles','compiled','source','period_bars','events','xyz']
with(OUT/'INVENTORY.csv').open('w',newline='',encoding='utf-8')as f:
 w=csv.DictWriter(f,fields);w.writeheader()
 for r in rows:w.writerow({k:json.dumps(r[k],ensure_ascii=False)if isinstance(r[k],(list,dict))else r[k]for k in fields})
(OUT/'ARCHIVED_INVENTORIES.json').write_text(json.dumps(archives,ensure_ascii=False,indent=2)+'\n')
summary={'runtime':'97f5f0f','catalogue_templates':len(catalog),'chord_types':len(types),'effective_profile_pools':{p['name']:len(p['harmonies'])for p in profiles.values()},'counts_by_kind':dict(collections.Counter(r['kind']for r in rows)),'compiled_brass':len(runtime['brass']),'concrete_brass':sum(not b['relative']for b in runtime['brass']),'piano_variants':len(runtime['piano']),'note':'Counts mix distinct source granularities; compiled is not natural reachability. Shared template IDs counted once. Archived inventories remain historical.'}
(OUT/'INVENTORY_SUMMARY.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False))
