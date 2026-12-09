"""Private 4.x factorial experiment; no product modification, no OC code imported."""
from pathlib import Path
import subprocess,json,collections,csv,concurrent.futures,gzip
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/development/4.1/musical-painter';W=Path('/workspace/work/painter-a03-experiment');W.mkdir(exist_ok=True);O=D/'validation/a03-experiment';O.mkdir(exist_ok=True,parents=True)
headers={p.name:subprocess.check_output(['git','show',f'600748d:Source/{p.name}'],cwd=R).decode()for p in (R/'Source').glob('*.h')}
def build(mode):
 p=W/mode;p.mkdir(exist_ok=True)
 for n,s in headers.items():(p/n).write_text(s)
 if mode in ['source','foreground','both']:
  f=p/'MusicalMorphAdapter.h';s=f.read_text().replace('const bool sourceOwned=s.policy.layers.enabled&&(','const bool sourceOwned=(');f.write_text(s)
 if mode in ['foreground','both']:
  f=p/'MusicalMorphAdapter.h';s=f.read_text();needle='        const auto chord=chordFor(p,kOutputLayer[a.out],s);unsigned mask=0;';s=s.replace(needle,'        if(!on[kOutputLayer[a.out]]||(a.out==OutCounter&&!dialogueMayLead(p,s))){++i;continue;}\n'+needle,1)
  s=s.replace('bool chase=false)\n{','bool chase=false,bool* deferredForeground=nullptr)\n{');s=s.replace('reconcileMorphForeground(p,s,offset,out);','if(deferredForeground)*deferredForeground=true;else reconcileMorphForeground(p,s,offset,out);');f.write_text(s)
  f=p/'ScoreEngine.h';s=f.read_text().replace('const bool morphRestart=updateMusicalMorph(time,s,offset,out);','bool foregroundChanged=false;\n        const bool morphRestart=updateMusicalMorph(time,s,offset,out,false,&foregroundChanged);');needle='        prepareStockHandover(time,p,s,offset,out);';assert needle in s;s=s.replace(needle,'        if(foregroundChanged)reconcileMorphForeground(p,s,offset,out);\n'+needle);f.write_text(s)
 if mode in ['layer','both']:
  f=p/'LayerAdapter.h';s=f.read_text().replace('morphShortLayerBass(s)?entered&(1u<<OutBassShort):0u','morphShortLayerBass(s)?(1u<<OutBassShort):0u').replace('renderLayerFigures(time,p,s,offset,out,true,earlyBass);','renderLayerFigures(time,p,s,offset,out,true,earlyBass&entered);');f.write_text(s)
 cmd=['g++','-std=c++17','-O1','-I'+str(p),str(D/'tools/CoreTrace.cpp'),'-o',str(p/'probe')]
 with(p/'build.log').open('w')as f:subprocess.run(cmd,stdout=f,stderr=f,check=True)
 for case,args in [('goldsmith',['6','9','32','0','23','1']),('neutral-no-lead',['0','9','32','.85','23','0']),('barry',['1','7','32','.1','23','1'])]:
  with(O/f'{mode}-{case}.csv').open('w')as f:subprocess.run([str(p/'probe'),*args],stdout=f,check=True)
 print('experimental built',mode,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:list(pool.map(build,['baseline','source','foreground','layer','both']))
def rows(f):return [tuple(int(r[k])for k in ['sample','status','note','value'])for r in csv.DictReader(open(f))]
result=[]
for mode in ['source','foreground','layer','both']:
 for case in ['goldsmith','neutral-no-lead','barry']:
  a=rows(O/f'baseline-{case}.csv');b=rows(O/f'{mode}-{case}.csv');removed=list((collections.Counter(a)-collections.Counter(b)).elements());added=list((collections.Counter(b)-collections.Counter(a)).elements());r=dict(mode=mode,case=case,equal=a==b,removed=removed,added=added);result.append(r)
(O/'RESULTS.json').write_text(json.dumps(result,indent=2)+'\n')
for p in O.glob('*.csv'):
 with gzip.open(str(p)+'.gz','wb')as f:f.write(p.read_bytes())
 p.unlink()
print([(r['mode'],r['case'],len(r['removed']),len(r['added']))for r in result],flush=True)
