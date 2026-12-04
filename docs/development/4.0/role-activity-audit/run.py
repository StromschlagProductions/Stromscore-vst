"""Rebuild the working-copy probes and reproduce the focused final matrix."""
import argparse,subprocess,zipfile,json,hashlib,gzip,importlib.util
from pathlib import Path
here=Path(__file__).resolve().parent;repo=here.parents[3]
p=argparse.ArgumentParser();p.add_argument('scratch',type=Path);a=p.parse_args();a.scratch.mkdir(parents=True,exist_ok=True)
spec=importlib.util.spec_from_file_location('activity',here/'activity.py');activity=importlib.util.module_from_spec(spec);spec.loader.exec_module(activity)
subprocess.run(['python3',str(repo/'Tests/ExecutionFixtures.py'),str(a.scratch)],check=True)
(a.scratch/'AuditFeatures.h').write_text(''.join(f'#define AUDIT_{k} 1\n' for k in ('STYLE','AUTO','DENSITY','CUSTOM','DEVELOPMENT','UNREST')))
manifest={'base':'e407a07','compiler':subprocess.check_output(['c++','--version'],text=True).splitlines()[0],
 'headers':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (repo/'Source').glob('*.h')},'cases':[]}
for kind,source in [('normal',here.parent/'response-audit/probe.cpp'),('pair',here/'user_pair.cpp')]:
 binary=a.scratch/('final-'+kind)
 subprocess.run(['c++','-std=c++17','-O2','-I'+str(a.scratch),str(source),'-o',str(binary)],check=True)
 if kind=='normal':
  cases=[(f's{s}-r{r}-c{c}-g0-m0.csv',[s,r,c,0,0,64]) for s in range(8) for r,c in [(r,c) for r in (0,7,23) for c in (6,11)]+[(0,0)]]
  name='FIXED_NORMAL'
 else:
  old=json.loads((here/'results/USER_PAIR_MANIFEST.json').read_text());cases=[(c['case']+'.csv',c['args']) for c in old if c['version']=='current'];name='USER_PAIR_fixed'
 rows=[]
 with zipfile.ZipFile(here/'results'/f'{name}_RAW.zip','w',zipfile.ZIP_DEFLATED) as z:
  for filename,args in cases:
   data=subprocess.check_output([str(binary),*map(str,args)]);z.writestr(filename,data);rows.append(dict(case=filename,**activity.metrics(data)))
   manifest['cases'].append(dict(kind=kind,case=filename,args=args,sha256=hashlib.sha256(data).hexdigest()))
 with gzip.open(here/'results'/f'{name}_ACTIVITY.json.gz','wt') as f:json.dump(rows,f)
 print(kind,len(rows),flush=True)
(here/'results/FINAL_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
