from pathlib import Path
import subprocess,json,hashlib
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/performance-deep-audit-4.1';W=Path('/workspace/work/deep-audit-lab');(W/'focused').mkdir(exist_ok=True)
j=json.loads((D/'evidence/BUILD_diagnostic.json').read_text());commands=[list(c)for c in j['commands'][-2:]]
for flag in ['-o','-MF','-MT']:commands[0][commands[0].index(flag)+1]=str(W/'focused/runner.o')+('.d'if flag=='-MF'else'')
commands[1]=[x.replace(str(W/'diagnostic/runner.o'),str(W/'focused/runner.o')).replace(str(W/'diagnostic/runner'),str(W/'focused/runner')).replace(str(W/'diagnostic/link.map'),str(W/'focused/link.map'))for x in commands[1]]
with(W/'focused/build.log').open('w')as f:
 for c in commands:subprocess.run(c,cwd='/workspace/work/build-painter',stdout=f,stderr=f,check=True)
j.update(binary_sha256=hashlib.sha256((W/'focused/runner').read_bytes()).hexdigest(),commands=commands,variant='focused',uses_frozen_objects_from='BUILD_diagnostic.json');(D/'evidence/BUILD_focused.json').write_text(json.dumps(j,indent=2)+'\n')
