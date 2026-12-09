"""Fresh current5 controls: only unavailable extra configuration changes."""
from pathlib import Path
import json,subprocess,gzip,hashlib,copy,concurrent.futures
ROOT=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());OUT=ROOT/'docs/research/base-orchestra-preservation';WORK=Path('/workspace/work/base-preservation')
cases=json.loads((OUT/'CASES.json').read_text())+json.loads((OUT/'SPECIAL_CASES.json').read_text());cases=[c for c in cases if c.get('extraNoise')]
def one(c):
 noisy=OUT/'measurements/056b185'/c['id'];clean=OUT/'isolation'/c['id'];clean.mkdir(parents=True,exist_ok=True);config=copy.deepcopy(c);config['extraNoise']=0;file=clean/'input.json';file.write_text(json.dumps(config,indent=2)+'\n')
 if not(clean/'events.csv.gz').exists():
  subprocess.run([str(WORK/'056b185/ProductionComparison'),str(file),str(clean)],capture_output=True,check=True)
  for n in ['events.csv','states.jsonl']:
   p=clean/n
   with gzip.open(str(p)+'.gz','wb')as f:f.write(p.read_bytes())
   p.unlink()
 a=gzip.open(noisy/'events.csv.gz','rb').read();b=gzip.open(clean/'events.csv.gz','rb').read()
 return {'id':c['id'],'only_extra_configuration_differs':True,'exact_midi_cc_equal':a==b,'noisy_sha256':hashlib.sha256(a).hexdigest(),'clean_sha256':hashlib.sha256(b).hexdigest()}
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:results=list(pool.map(one,cases))
(OUT/'ISOLATION_RESULTS.json').write_text(json.dumps(results,indent=2)+'\n');print('Unavailable extras exact:',sum(x['exact_midi_cc_equal']for x in results),'/',len(results))
