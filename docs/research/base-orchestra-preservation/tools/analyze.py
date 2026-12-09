"""Compare complete musical event streams, sources, role gates and controller curves."""
from pathlib import Path
import json,gzip,csv,collections,statistics,hashlib,sys
ROOT=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());OUT=ROOT/'docs/research/base-orchestra-preservation';NAMES=['Neutral','Barry','Herrmann','Williams','Morricone','Dark Synth','Goldsmith','Pop/Rock','Shore','X-MAS','CUSTOM','Americana']
def rows(ref,id):
 return [tuple(map(int,[r['sample'],r['status'],r['note'],r['value']]))for r in csv.DictReader(gzip.open(OUT/'measurements'/ref/id/'events.csv.gz','rt'))]
def source_states(ref,id):
 data=[json.loads(line)for line in gzip.open(OUT/'measurements'/ref/id/'states.jsonl.gz','rt')]
 return [(r['sample'],[(x.get('planned'),x.get('heard'))for x in r['roles'][:9]])for r in data]
def role_metrics(data):
 held={};metrics={ch:{'attacks':0,'note_samples':0,'pitches':set(),'velocities':[],'gates':[]}for ch in range(1,17)}
 for at,s,n,v in data:
  ch=s%16+1;k=ch,n;d=metrics[ch]
  if s&240==144 and v:held[k]=at;d['attacks']+=1;d['pitches'].add(n);d['velocities'].append(v)
  elif s&240 in[128,144]and k in held:gate=at-held.pop(k);d['gates'].append(gate);d['note_samples']+=gate
 return {ch:{'attacks':d['attacks'],'note_samples':d['note_samples'],'pitches':sorted(d['pitches']),'velocity_min':min(d['velocities'],default=0),'velocity_max':max(d['velocities'],default=0),'gate_min_samples':min(d['gates'],default=0),'gate_max_samples':max(d['gates'],default=0)}for ch,d in metrics.items()if d['attacks']}
results=json.loads((OUT/'RESULTS.json').read_text())+json.loads((OUT/'SUPPLEMENTAL_RESULTS.json').read_text())+json.loads((OUT/'SPECIAL_RESULTS.json').read_text());analysis=[];roles=[]
for i,r in enumerate(results):
 id=r['id'];a=rows('600748d',id);b=rows('056b185',id);sources_equal=source_states('600748d',id)==source_states('056b185',id)
 # Equal physical-key event sequences distinguish harmless simultaneous order
 # from a changed note, gate, attack or velocity.
 def bykey(data):
  d=collections.defaultdict(list)
  for x in data:
   if x[1]&240 in[128,144]:d[x[1]%16,x[2]].append(x)
  return dict(d)
 key_equal=bykey(a)==bykey(b)
 category=0 if r['equal']and r['harmony_equal']and sources_equal else 4
 if r['causal']and not r['causal']['pre_refinement_equals_4x']:category=2 # Provisional until its concrete cause is reviewed.
 elif r['causal']and r['causal']['pre_refinement_equals_4x']:category=1 # Each change family must still be musically checked.
 analysis.append({**r,'base_sources_equal':sources_equal,'physical_key_sequences_equal':key_equal,'provisional_category':category})
 roles.append({'id':id,'style':r['style'],'before':role_metrics(a),'after':role_metrics(b)})
 if i%240==0:print('analyze',i,'/',len(results),flush=True)
(OUT/'ANALYSIS.json').write_text(json.dumps(analysis,indent=2)+'\n')
with gzip.open(OUT/'ROLE_METRICS.json.gz','wt')as f:json.dump(roles,f)
counts=collections.Counter(r['provisional_category']for r in analysis);print('provisional categories',counts)
print('pre_refinement differences',[r['id']for r in analysis if r['causal']and not r['causal']['pre_refinement_equals_4x']])
print('harmony differences',[r['id']for r in analysis if not r['harmony_equal']])
print('source differences',[r['id']for r in analysis if not r['base_sources_equal']][:30])
