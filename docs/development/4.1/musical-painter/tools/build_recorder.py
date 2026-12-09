"""Compile the unchanged audit recorder against this worktree's actual shared code."""
from pathlib import Path
import subprocess,json,hashlib,sys
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());B=Path('/workspace/work/build-painter');W=Path('/workspace/work/painter-replay')/sys.argv[1];W.mkdir(exist_ok=True,parents=True)
old=json.loads(Path('/workspace/work/base-preservation/600748d/BUILD.json').read_text());c=old['commands'][-2].copy()
c=[x.replace('/workspace/work/base-preservation/600748d',str(R/'Source')).replace('/workspace/work/stromscore-final',str(R)).replace('5.0 DEV','4.1 DEV')for x in c]
for flag in ['-o','-MF','-MT']:c[c.index(flag)+1]=str(W/'recorder.o')+('.d'if flag=='-MF'else'')
c[c.index('-c')+1]=str(Path(__file__).with_name('ActualProcessor.cpp').resolve())
link=old['commands'][-1].copy();link=[x for x in link if not(x.endswith('.o')and '/base-preservation/600748d/'in x)]
link.insert(link.index('-o'),str(W/'recorder.o'));link[link.index('-o')+1]=str(W/'ActualProcessor');link=[x.replace('/workspace/work/base-preservation/600748d/link.map',str(W/'link.map'))for x in link]
with(W/'build.log').open('w')as f:
 subprocess.run(c,cwd=B,stdout=f,stderr=f,check=True);subprocess.run(link,cwd=B,stdout=f,stderr=f,check=True)
meta=dict(phase=sys.argv[1],source_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(),source_files={str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest()for p in (R/'Source').iterdir()if p.is_file()},commands=[c,link],binary_sha256=hashlib.sha256((W/'ActualProcessor').read_bytes()).hexdigest())
(W/'BUILD.json').write_text(json.dumps(meta,indent=2)+'\n');print('built',W,flush=True)
