from pathlib import Path
import subprocess,json,concurrent.futures,hashlib
ROOT=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());W=Path('/workspace/work/base-preservation');B=Path('/workspace/work/build-oc')
def one(ref):
 d=W/ref;old=json.loads((d/'BUILD.json').read_text());c=old['commands'][-2].copy();c[c.index('-c')+1]=str(Path(__file__).with_name('ProductionDynamic.cpp').resolve())
 for flag in ['-o','-MF','-MT']:c[c.index(flag)+1]=str(d/'Dynamic.o')+('.d'if flag=='-MF'else'')
 link=[x.replace(str(d/'ProcessorProbe.cpp.o'),str(d/'Dynamic.o')).replace(str(d/'ProductionComparison'),str(d/'ProductionDynamic')).replace('link.map','dynamic.map')for x in old['commands'][-1]]
 with(d/'dynamic-build.log').open('w')as f:
  subprocess.run(c,cwd=B,stdout=f,stderr=f,check=True);subprocess.run(link,cwd=B,stdout=f,stderr=f,check=True)
 (d/'DYNAMIC_BUILD.json').write_text(json.dumps({'compile':c,'link':link,'sha256':hashlib.sha256((d/'ProductionDynamic').read_bytes()).hexdigest()},indent=2)+'\n');print('dynamic built',ref,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:
 for f in [pool.submit(one,r)for r in ['600748d','97f5f0f','056b185']]:f.result()
