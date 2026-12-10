from pathlib import Path
import subprocess,json,sys,concurrent.futures,hashlib,time
R=Path.cwd();D=R/'docs/development/4.1/startup-performance';W=Path('/workspace/work/startup-lab')
def one(phase):

 if phase in ('startup-short','startup-chase'):
  while not(D/'validation'/phase/'SUMMARY.json').exists():time.sleep(2)
 V=W/phase;b=json.loads((V/'BUILD.json').read_text());main=next(c.copy()for c in b['commands']if'-c'in c and c[-1].endswith('AuditRunner.cpp'));main[main.index('-c')+1]=str(D/'tools/StartupRunner.cpp');link=next(c.copy()for c in b['commands']if'-c'not in c and c[c.index('-o')+1].endswith('/AuditRunner'))
 for name,c in [('main-v2',main),('link-v2',link)]:
  with(V/(name+'.log')).open('w')as f:subprocess.run(c,cwd='/workspace/work/build-painter',stdout=f,stderr=f,check=True)
 b['startup_runner_sha256']=hashlib.sha256((D/'tools/StartupRunner.cpp').read_bytes()).hexdigest();b['updated_main_and_link']=[main,link];(V/'BUILD.json').write_text(json.dumps(b,indent=2)+'\n');print('ready',phase,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:list(pool.map(one,sys.argv[1:]))
