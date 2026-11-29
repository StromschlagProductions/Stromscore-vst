"""Target the two historical comparison failures; do not qualify a release.
Reuses the exact CI-instrumented executables and compares compiler/optimization
controls against pinned historical headers. Product sources are never changed.
"""
from pathlib import Path
import subprocess,json,collections,hashlib,argparse,os
from reference_headers import header_snapshot
p=argparse.ArgumentParser();p.add_argument('--build',default='build');p.add_argument('--output',default='comparison-diagnosis');p.add_argument('--passing-only',action='store_true');a=p.parse_args();root=Path(__file__).resolve().parents[1];out=Path(a.output).resolve();out.mkdir(parents=True,exist_ok=True);build=Path(a.build).resolve();records=[]
sanitizers=['-fsanitize=address,undefined','-fno-sanitize-recover=undefined','-fno-omit-frame-pointer']
cases=[('harmony','1a58273','harmony_catalog_probe.cpp','HarmonyDataProbe',['0','47','0','512','0','0']),('disposition','2a7e55d','chord_disposition_probe.cpp','ChordDispositionProbe',['8','512','90','0','0'])]
if a.passing_only:cases=[('harmony-passing','1a58273','harmony_catalog_probe.cpp','HarmonyDataProbe',['0','47','0','512','0','1'])]
for name,revision,source,existing,args in cases:
 old=out/(name+'-headers');old.mkdir(exist_ok=True)
 for path,data in header_snapshot(root,revision).items():(old/path).write_bytes(data)
 variants=[('existing-current-O1-asan',build/existing,None,None),('reference-O2',out/(name+'-reference-O2'),old,['-O2']),('reference-O1-asan',out/(name+'-reference-O1-asan'),old,['-O1','-g1','-DNDEBUG',*sanitizers]),('current-O1',out/(name+'-current-O1'),build/'harmony-import-headers/historical',['-O1','-DNDEBUG']),('current-O2',out/(name+'-current-O2'),build/'harmony-import-headers/historical',['-O2','-DNDEBUG']),('current-O2-asan',out/(name+'-current-O2-asan'),build/'harmony-import-headers/historical',['-O2','-g1','-DNDEBUG',*sanitizers])]
 outputs={}
 for variant,exe,headers,flags in variants:
  if flags is not None:
   cmd=['c++','-std=c++17',*flags,'-I',str(headers),'-I',str(root/'Source')]
   if name=='disposition'and variant.startswith('current-'):cmd+=['-DDISPOSITION_DIAGNOSTICS=1']
   cmd +=[str(root/'tools'/source),'-o',str(exe)]
   subprocess.run(cmd,check=True)
  r=subprocess.run([str(exe),*args],capture_output=True);(out/f'{name}-{variant}.csv').write_bytes(r.stdout);(out/f'{name}-{variant}.stderr.txt').write_bytes(r.stderr)
  assert r.returncode==0,(name,variant,r.returncode,r.stderr[-1000:])
  outputs[variant]=r.stdout;print(name,variant,len(r.stdout.splitlines()),flush=True)
 reference=outputs['reference-O2'];oldlines=collections.Counter(reference.splitlines());olddata=collections.Counter(b','.join(l.split(b',')[1:])for l in reference.splitlines())
 for variant,data in outputs.items():
  current=collections.Counter(data.splitlines());newdata=collections.Counter(b','.join(l.split(b',')[1:])for l in data.splitlines());removed=list((oldlines-current).elements());added=list((current-oldlines).elements())
  records.append(dict(case=name,variant=variant,reference_revision=revision,sha256=hashlib.sha256(data).hexdigest(),equal_reference=data==reference,same_non_temporal_event_multiset=olddata==newdata,removed_count=len(removed),added_count=len(added),removed=[l.decode()for l in removed[:30]],added=[l.decode()for l in added[:30]]))
(out/'RESULTS.json').write_text(json.dumps(records,indent=2)+'\n')
(out/'ENVIRONMENT.txt').write_text(subprocess.check_output(['c++','--version'],text=True)+subprocess.check_output(['ldd','--version'],text=True))
print(json.dumps(records,indent=2))
