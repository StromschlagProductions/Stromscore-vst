"""Reproduce the rejected N02A only in private header copies, never in the worktree."""
from pathlib import Path
import subprocess,json,csv,gzip,collections,hashlib
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/musical-painter-restfehler-4.1';W=Path('/workspace/work/n02-screen');W.mkdir(exist_ok=True);O=D/'followup/screen';O.mkdir(exist_ok=True)
findings=json.loads((D/'FINDINGS.json').read_text());ids=sorted({x['case']for x in findings if x['type']=='N02_ACTIVITY_RETIREMENT'});configs={r['id']:r['configuration']for r in json.loads((D/'evidence/REPRODUCTION.json').read_text())};results=[];commands=[]
for variant in ['baseline','candidate']:
 H=W/variant;H.mkdir(exist_ok=True)
 for p in(R/'Source').glob('*.h'):
  b=subprocess.check_output(['git','show','a235868:Source/'+p.name],cwd=R);(H/p.name).write_bytes(b)
 if variant=='candidate':subprocess.run(['git','apply','-p2',str((D/'followup/REJECTED_N02A.patch').resolve())],cwd=H,check=True)
 cmd=['g++','-std=c++17','-O2','-I'+str(H),str(D/'tools/HostRateProbe.cpp'),'-o',str(H/'probe')];commands.append(cmd)
 with(H/'build.log').open('w')as f:subprocess.run(cmd,stdout=f,stderr=f,check=True)
 for id in ids:
  cfg=W/(id+'.txt');cfg.write_text('\n'.join(configs[id])+'\n');run=subprocess.run([str(H/'probe'),str(cfg)],capture_output=True,check=True)
  with gzip.open(O/(id+'-'+variant+'.csv.gz'),'wb')as f:f.write(run.stdout)
  print(variant,id,flush=True)
def rows(p):return[tuple(int(r[k])for k in['sample','status','note','value'])for r in csv.DictReader(gzip.open(p,'rt'))]
for id in ids:
 a=rows(O/(id+'-baseline.csv.gz'));b=rows(O/(id+'-candidate.csv.gz'));old=collections.Counter(a);new=collections.Counter(b)
 target=[x for x in findings if x['case']==id and x['type']=='N02_ACTIVITY_RETIREMENT'];expected=[]
 for x in target:expected +=[(x['sample'],143+x['channel'],x['note'],x['velocity']),(x['sample'],127+x['channel'],x['note'],0)]
 allowed=collections.Counter(expected);removed=old-new;added=new-old;drop=set()
 for x in target:
  on=(x['sample'],143+x['channel'],x['note'],x['velocity']);off=(x['sample'],127+x['channel'],x['note'],0)
  index=next(i for i,v in enumerate(a)if v==on);end=next(i for i,v in enumerate(a[index+1:],index+1)if v==off);drop|={index,end}
 cleaned=[v for i,v in enumerate(a)if i not in drop]
 r=dict(case=id,n02_targets=len(target),equal_except_expected_pairs=removed==allowed and not added,ordered_equal_except_n02_pairs=cleaned==b,removed=list(removed.elements()),added=list(added.elements()));results.append(r)
(O/'RESULTS.json').write_text(json.dumps(results,indent=2)+'\n');(O/'BUILD.json').write_text(json.dumps(dict(commands=commands,binaries={k:hashlib.sha256((W/k/'probe').read_bytes()).hexdigest()for k in['baseline','candidate']}),indent=2)+'\n');print([(r['case'],r['equal_except_expected_pairs'],len(r['removed']),len(r['added']))for r in results])
