from pathlib import Path
import subprocess,json,gzip,csv,collections
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/development/4.1/musical-painter';W=Path('/workspace/work/painter-seek-destination');W.mkdir(exist_ok=True);O=D/'validation/local-experiment'
for p in (R/'Source').glob('*.h'):(W/p.name).write_bytes(subprocess.check_output(['git','show',f'600748d:Source/{p.name}'],cwd=R))
p=W/'ScoreEngine.h';s=p.read_text();needle='        prepareSequences(actual,s,0,out);prepareFigureEvent(actual,s,0,out);prepareLeadEvent(actual,s,0,out);';assert needle in s;s=s.replace(needle,needle+'\n        if(layerStrategy(s)&&layerHarmony)prepareLayers(actual,s,0,out);',1);p.write_text(s)
subprocess.run(['g++','-std=c++17','-O1','-I'+str(W),str(D/'tools/CoreTrace.cpp'),'-o',str(W/'probe')],check=True)
result=[]
for case,args in [('herrmann-seek',['2','8','32','0','23','1','24,0,1,-1;16,48,1,1;16,8,1,-1;16,8,1,-1;16,24,1,0','64']),('goldsmith',['6','9','32','0','23','1'])]:
 p=O/f'seek-destination-{case}.csv'
 with p.open('w')as f:subprocess.run([str(W/'probe'),*args],stdout=f,check=True)
 def rows(file,compressed):
  op=gzip.open if compressed else open
  return [tuple(int(r[k])for k in ['sample','status','note','value'])for r in csv.DictReader(op(file,'rt'))]
 a=rows(O/f'baseline-{case}.csv.gz',True);b=rows(p,False);r=dict(case=case,equal=a==b,removed=list((collections.Counter(a)-collections.Counter(b)).elements()),added=list((collections.Counter(b)-collections.Counter(a)).elements()));result.append(r)
 with gzip.open(str(p)+'.gz','wb')as f:f.write(p.read_bytes())
 p.unlink()
(O/'SEEK_DESTINATION_RESULTS.json').write_text(json.dumps(result,indent=2)+'\n');print(result,flush=True)
