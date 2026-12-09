"""Link the unchanged timing probe to verified 600748d product objects."""
from pathlib import Path
import json,subprocess,hashlib
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir())
B=Path('/workspace/work/build-oc');W=Path('/workspace/work/painter-perf-baseline');W.mkdir(exist_ok=True)
meta=json.loads(Path('/workspace/work/base-preservation/600748d/BUILD.json').read_text());c=meta['commands'][-2].copy()
c[c.index('-c')+1]=str(R/'docs/development/4.0/realtime-regression/ProcessorProbe.cpp')
for flag in ['-o','-MT','-MF']:c[c.index(flag)+1]=str(W/'probe.o')+('.d' if flag=='-MF' else '')
l=meta['commands'][-1].copy();l[l.index('/workspace/work/base-preservation/600748d/ProcessorProbe.cpp.o')]=str(W/'probe.o');l[l.index('-o')+1]=str(W/'probe');l=[s.replace('/workspace/work/base-preservation/600748d/link.map',str(W/'link.map'))for s in l]
with(W/'build.log').open('w')as f:
 for cmd in [c,l]:subprocess.run(cmd,cwd=B,stdout=f,stderr=f,check=True)
objects={s:hashlib.sha256(Path(s).read_bytes()).hexdigest()for s in l if s.endswith('.o')}
(W/'BUILD.json').write_text(json.dumps(dict(ref='600748dc9e5523583a2e1b0a39c8902a7665eb14',commands=[c,l],objects=objects,binary_sha256=hashlib.sha256((W/'probe').read_bytes()).hexdigest()),indent=2)+'\n')
