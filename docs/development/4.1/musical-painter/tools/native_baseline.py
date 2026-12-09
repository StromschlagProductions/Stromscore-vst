"""Reproduce an unchanged native GUI test on the accepted product objects."""
from pathlib import Path
import json,subprocess,hashlib,tarfile,io
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());W=Path('/workspace/work/painter-native-baseline');W.mkdir(exist_ok=True)
a=subprocess.check_output(['git','archive','600748d','Tests'],cwd=R)
with tarfile.open(fileobj=io.BytesIO(a))as t:t.extractall(W,filter='data')
m=json.loads(Path('/workspace/work/base-preservation/600748d/BUILD.json').read_text());c=m['commands'][-2].copy();c.insert(1,'-DSTROMSCORE_TEST_SOURCE_DIR="'+str(R)+'"');c[c.index('-c')+1]=str(W/'Tests/ProcessorTests.cpp')
for flag in ['-o','-MT','-MF']:c[c.index(flag)+1]=str(W/'native.o')+('.d' if flag=='-MF' else '')
l=m['commands'][-1].copy();l[l.index('/workspace/work/base-preservation/600748d/ProcessorProbe.cpp.o')]=str(W/'native.o');l[l.index('-o')+1]=str(W/'probe');l=[s.replace('/workspace/work/base-preservation/600748d/link.map',str(W/'link.map'))for s in l]
with(W/'build.log').open('w')as f:
 for cmd in [c,l]:subprocess.run(cmd,cwd='/workspace/work/build-oc',stdout=f,stderr=f,check=True)
(W/'BUILD.json').write_text(json.dumps(dict(ref='600748d',commands=[c,l],test_sha256=hashlib.sha256((W/'Tests/Revision11GuiTests.h').read_bytes()).hexdigest(),binary_sha256=hashlib.sha256((W/'probe').read_bytes()).hexdigest()),indent=2)+'\n')
