from pathlib import Path
import json,subprocess,shutil
R=Path.cwd();D=R/'docs/development/4.1/gui-corrections';base=Path('/workspace/work/performance-refinement-lab/a2-only');V=Path('/workspace/work/gui-corrections-lab');V.mkdir(exist_ok=True);shutil.copytree(base/'Source',V/'Source',dirs_exist_ok=True);shutil.copy2(R/'Source/PluginEditor.cpp',V/'Source/PluginEditor.cpp');meta=json.loads((base/'BUILD.json').read_text());commands=[]
def adapt(c):return [x.replace(str(base),str(V))for x in c]
editor=adapt(meta['commands'][1]);main=adapt(meta['commands'][4]);main[main.index('-c')+1]=str(R/'Tests/ProcessorTests.cpp');main[1:1]=['-I'+str(R/'Tests'),'-DSTROMSCORE_TEST_SOURCE_DIR="/workspace/work/stromscore-4.1"'];link=next(c.copy()for c in meta['commands']if'-c'not in c and any(x.endswith('/ActualProcessor')for x in c));link=[x.replace(str(base/'PluginEditor.cpp.o'),str(V/'PluginEditor.cpp.o')).replace(str(base/'ActualProcessor.o'),str(V/'ActualProcessor.o'))for x in link];link[link.index('-o')+1]=str(V/'GuiTests');link=[x.replace('ActualProcessor.map','GuiTests.map')for x in link]
for name,c in [('editor',editor),('main',main),('link',link)]:
 with(V/(name+'.log')).open('w')as f:subprocess.run(c,cwd='/workspace/work/build-painter',stdout=f,stderr=f,check=True)
 commands.append(c);print(name,'built',flush=True)
(D/'BUILD.json').write_text(json.dumps(dict(commands=commands,unchanged_runtime='0f95979a',reused_product_objects=['PluginProcessor.cpp.o','LiveBridge.cpp.o','DrumEditor.cpp.o']),indent=2)+'\n')
