"""Join every original null-gate to its actual private-fixture release stack."""
from pathlib import Path
import json,re,collections
P=Path(__file__).resolve().parents[1]/'validation/a03';data=json.loads((P/'NATIVE_EVENTS.json').read_text());result=[]
for case in data:
 text=(P/(case['case']+'.log')).read_text();blocks=re.split(r'(?=fresh q=)',text)
 for e in case['zeros']:
  matches=[]
  for block in blocks:
   m=re.match(r'fresh q=([0-9.]+) output=(\d+) note=(\d+)',block)
   if not m or abs(float(m[1])-e['q'])>1e-7 or int(m[3])!=e['note']or int(m[2])!={3:2,5:4,8:7,9:8}[e['channel']]:continue
   stack=block.split('attack q=')[0]
   if 'Generator3cut' in stack:kind='foreground replay before role coordination'
   elif 'Generator15releaseSequence' in stack:kind='source-owned sequence prematurely harmonically replayed'
   elif 'renderColours' in stack:kind='old carrier emitted before actual piano takeover'
   elif 'Generator9layerEmit' in stack:kind='held bass fallback before actually due short layer bass'
   else:raise AssertionError((case['case'],stack))
   matches.append(kind)
  assert matches and len(set(matches))==1,(case['case'],e,matches)
  result.append({'case':case['case'],**e,'cause':matches[0],'fixed_by':'destination/role preparation before fallback/replay; source ownership respected'})
(P/'CLASSIFICATION.json').write_text(json.dumps({'events':result,'counts':dict(collections.Counter(x['cause']for x in result)),'total':len(result)},indent=2)+'\n');print(collections.Counter(x['cause']for x in result))
