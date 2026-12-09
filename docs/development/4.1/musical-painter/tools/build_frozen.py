"""Build actual product objects from a frozen 4.1 commit, reusing only JUCE/assets."""
from pathlib import Path
import subprocess,json,sys,hashlib
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());phase,ref=sys.argv[1:3];W=Path('/workspace/work/painter-replay')/phase;W.mkdir(exist_ok=True,parents=True);S=W/'Source';S.mkdir(exist_ok=True);B=Path('/workspace/work/build-painter')
for n in subprocess.check_output(['git','ls-tree','--name-only',ref+':Source'],cwd=R,text=True).splitlines():(S/n).write_bytes(subprocess.check_output(['git','show',ref+':Source/'+n],cwd=R))
old=json.loads(Path('/workspace/work/base-preservation/600748d/BUILD.json').read_text());commands=[];objects=[]
def adapt(c,name,src):
 c=[x.replace('/workspace/work/base-preservation/600748d',str(S)).replace('/workspace/work/stromscore-final',str(R)).replace('5.0 DEV','4.1 DEV')for x in c]
 for flag in ['-o','-MF','-MT']:c[c.index(flag)+1]=str(W/(name+'.o'))+('.d'if flag=='-MF'else'')
 c[c.index('-c')+1]=str(src);return c
with(W/'build.log').open('w')as log:
 for recipe,name in zip(old['commands'][:4],['PluginProcessor.cpp','PluginEditor.cpp','LiveBridge.cpp','DrumEditor.cpp']):
  c=adapt(recipe,name,S/name);commands.append(c);subprocess.run(c,cwd=B,stdout=log,stderr=log,check=True);objects.append(str(W/(name+'.o')));print('compiled',phase,name,flush=True)
 c=adapt(old['commands'][-2],'recorder',Path(__file__).with_name('ActualProcessor.cpp').resolve());commands.append(c);subprocess.run(c,cwd=B,stdout=log,stderr=log,check=True)
 link=[x for x in old['commands'][-1]if not(x.endswith('.o')and'/base-preservation/600748d/'in x)];i=link.index('-o');link[i:i]=objects+[str(W/'recorder.o')];link[link.index('-o')+1]=str(W/'ActualProcessor');link=[x.replace('/workspace/work/base-preservation/600748d/link.map',str(W/'link.map'))for x in link];commands.append(link);subprocess.run(link,cwd=B,stdout=log,stderr=log,check=True)
meta=dict(phase=phase,source_commit=subprocess.check_output(['git','rev-parse',ref],cwd=R,text=True).strip(),source_files={str(Path('Source')/p.name):hashlib.sha256(p.read_bytes()).hexdigest()for p in S.iterdir()if p.is_file()},commands=commands,binary_sha256=hashlib.sha256((W/'ActualProcessor').read_bytes()).hexdigest())
(W/'BUILD.json').write_text(json.dumps(meta,indent=2)+'\n');print('built frozen',phase,flush=True)
