"""Use exactly the frozen A2 product objects, with C and C++ realtime heap guards."""
from pathlib import Path
import json,subprocess
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/development/4.1/performance-refinement';V=Path('/workspace/work/performance-refinement-lab/a2');b=json.loads((V/'BUILD.json').read_text());cmd=b['commands'][4].copy();cmd[cmd.index('-c')+1]=str(R/'Tests/ProcessorTests.cpp');cmd[cmd.index('-o')+1]=str(V/'ProcessorTests.o');cmd[1:1]=['-I'+str(R/'Tests'),'-DSTROMSCORE_TRACK_C_HEAP=1','-DSTROMSCORE_TEST_SOURCE_DIR="/workspace/work/stromscore-4.1"'];
for flag in ['-MF','-MT']:cmd[cmd.index(flag)+1]=str(V/'ProcessorTests.o')+('.d'if flag=='-MF'else'')
link=next(c.copy()for c in b['commands']if any(x.endswith('/ActualProcessor')for x in c)and'-c'not in c);link=[str(V/'ProcessorTests.o')if x==str(V/'ActualProcessor.o')else x for x in link];link[link.index('-o')+1]=str(V/'ProcessorTests');link=[x.replace('ActualProcessor.map','ProcessorTests.map')for x in link];link.append('-Wl,--wrap=malloc,--wrap=realloc,--wrap=calloc')
for name,c in [('compile',cmd),('link',link)]:
 with(V/('ProcessorTests-'+name+'.log')).open('w')as f:subprocess.run(c,cwd='/workspace/work/build-painter',stdout=f,stderr=f,check=True)
 print(name,'ProcessorTests',flush=True)
(D/'evidence/BUILD_ProcessorTests.json').write_text(json.dumps(dict(source_commit=b['source_commit'],commands=[cmd,link],product_objects='Frozen A2, SHA256 recorded in BUILD_a2.json; no Source recompilation'),indent=2)+'\n')
