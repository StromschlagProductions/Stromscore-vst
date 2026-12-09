"""Build identical offline recorder against exact git-exported product sources. No product edits."""
from pathlib import Path
import subprocess,shlex,json,concurrent.futures,hashlib
ROOT=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());WORK=Path('/workspace/work/base-preservation');BUILD=Path('/workspace/work/build-oc')
cmds=(WORK/'ninja-commands.txt').read_text().splitlines();recipes={}
for name in ['PluginProcessor.cpp','PluginEditor.cpp','LiveBridge.cpp','DrumEditor.cpp','ProcessorProbe.cpp']:
 matches=[x for x in cmds if ' -c 'in x and x.endswith('/'+name)]
 assert matches,name
 recipes[name]=shlex.split(matches[-1])
link=shlex.split(cmds[-1].removeprefix(': && ').removesuffix(' && :'))

def compile_cmd(ref,name,source):
 c=list(recipes[name]);dst=WORK/ref/(name+'.o');
 for flag in ['-o','-MF','-MT']:
  if flag in c:c[c.index(flag)+1]=str(dst)+('.d'if flag=='-MF'else'')
 c[c.index('-c')+1]=str(source)
 c=[x.replace('/workspace/work/baseline600',str(WORK/ref))for x in c]
 return c

def build(ref):
 d=WORK/ref;obj=[];commands=[]
 with(d/'build.log').open('w')as log:
  if ref!='056b185':
   for name in ['PluginProcessor.cpp','PluginEditor.cpp','LiveBridge.cpp','DrumEditor.cpp']:
    c=compile_cmd(ref,name,d/name);commands.append(c);
    if not (d/(name+'.o')).exists():subprocess.run(c,cwd=BUILD,stdout=log,stderr=log,check=True)
    obj.append(str(d/(name+'.o')))
  c=compile_cmd(ref,'ProcessorProbe.cpp',Path(__file__).with_name('ProductionComparison.cpp').resolve());commands.append(c);subprocess.run(c,cwd=BUILD,stdout=log,stderr=log,check=True)
  command=list(link);a=command.index('-Wl,--dependency-file=CMakeFiles/RealtimeRegressionBaseline.dir/link.d');command.pop(a)
  command=[x for x in command if not (x.endswith('.o')and x.startswith('CMakeFiles/RealtimeRegressionBaseline.dir/'))]
  command[command.index('-o')+1]=str(d/'ProductionComparison');command.insert(command.index('-o'),str(d/'ProcessorProbe.cpp.o'));command[command.index('-o'):command.index('-o')]=obj
  command.append('-Wl,-Map='+str(d/'link.map'));commands.append(command);subprocess.run(command,cwd=BUILD,stdout=log,stderr=log,check=True)
 (d/'BUILD.json').write_text(json.dumps({'ref':ref,'commands':commands,'binary_sha256':hashlib.sha256((d/'ProductionComparison').read_bytes()).hexdigest()},indent=2)+'\n')
 print('built',ref,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:
 for f in [pool.submit(build,r)for r in ['600748d','97f5f0f','056b185']]:f.result()
