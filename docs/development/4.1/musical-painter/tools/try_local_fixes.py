"""One-change-at-a-time causal tests for the 15 existing 4.x null gates."""
from pathlib import Path
import subprocess,json,csv,gzip,collections,concurrent.futures
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/development/4.1/musical-painter';W=Path('/workspace/work/painter-local-experiment');O=D/'validation/local-experiment';O.mkdir(exist_ok=True,parents=True)
headers={p.name:subprocess.check_output(['git','show',f'600748d:Source/{p.name}'],cwd=R).decode()for p in (R/'Source').glob('*.h')}
cases=[('goldsmith',['6','9','32','0','23','1']),('neutral-no-lead',['0','9','32','.85','23','0']),('barry',['1','7','32','.1','23','1']),('herrmann-seek',['2','8','32','0','23','1','24,0,1,-1;16,48,1,1;16,8,1,-1;16,8,1,-1;16,24,1,0','64'])]
def build(mode):
 p=W/mode;p.mkdir(exist_ok=True,parents=True)
 for n,s in headers.items():(p/n).write_text(s)
 if mode in ['local','all']:
  f=p/'MusicalMorphAdapter.h';s=f.read_text().replace('const bool sourceOwned=s.policy.layers.enabled&&(','const bool sourceOwned=(');needle='        const auto chord=chordFor(p,kOutputLayer[a.out],s);unsigned mask=0;';assert needle in s;s=s.replace(needle,'        if(a.out==OutCounter&&!s.motif){const auto line=freeLinePhrase(p,s);if(line.valid&&p.time>=line.breath){++i;continue;}}\n'+needle,1);f.write_text(s)
 if mode in ['pedal','all']:
  f=p/'ScoreEngine.h';s=f.read_text().replace('bool pedalOwner=false,bool layerAnchor=false)\n    {\n        if(favoriteSwitchAt','bool pedalOwner=false,bool layerAnchor=false,bool independentGesture=false)\n    {\n        if(favoriteSwitchAt',1).replace('if(cur&&fieldAccompaniment(*cur)&&((o==OutPadShort','if(!independentGesture&&cur&&fieldAccompaniment(*cur)&&((o==OutPadShort',1)
  needle='if (yBass > 0.6f && beat && time != p.chordStartTime) noteOn (OutBassShort, root, vel - 12, time + musicaltime::sixteenth, offset, out);';assert needle in s;s=s.replace(needle,needle.replace('offset, out);','offset, out,false,false,true);'),1);f.write_text(s)
 if mode in ['chase','all']:
  f=p/'LayerAdapter.h';s=f.read_text();needle='   if(hit.reference==composition::PitchReference::chord||';assert needle in s;s=s.replace(needle,'   if(harmonicChase&&!execution::sounding(time,end,currentTiming,s.swing,currentPerformanceQuarter))continue;\n'+needle,1);f.write_text(s)
 with(p/'build.log').open('w')as f:subprocess.run(['g++','-std=c++17','-O1','-I'+str(p),str(D/'tools/CoreTrace.cpp'),'-o',str(p/'probe')],stdout=f,stderr=f,check=True)
 for case,args in cases:
  with(O/f'{mode}-{case}.csv').open('w')as f:subprocess.run([str(p/'probe'),*args],stdout=f,check=True)
 print('local experiment',mode,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:list(pool.map(build,['baseline','local','pedal','chase','all']))
def rows(f):return [tuple(int(r[k])for k in ['sample','status','note','value'])for r in csv.DictReader(open(f))]
result=[]
for mode in ['local','pedal','chase','all']:
 for case,_ in cases:
  a=rows(O/f'baseline-{case}.csv');b=rows(O/f'{mode}-{case}.csv');removed=list((collections.Counter(a)-collections.Counter(b)).elements());added=list((collections.Counter(b)-collections.Counter(a)).elements());result.append(dict(mode=mode,case=case,equal=a==b,removed=removed,added=added))
(O/'RESULTS.json').write_text(json.dumps(result,indent=2)+'\n')
for p in O.glob('*.csv'):
 with gzip.open(str(p)+'.gz','wb')as f:f.write(p.read_bytes())
 p.unlink()
print([(r['mode'],r['case'],len(r['removed']),len(r['added']))for r in result],flush=True)
