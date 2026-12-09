# Private Diagnosekopien; konkrete aufgezeichnete Cloud-Pfade, keine Produktmutation.
from pathlib import Path
import subprocess,shutil
root=Path('/workspace/work/stromscore-final');out=root/'docs/development/5.0/refinement-i/validation/a03';base=Path('/workspace/work/refinement-diagnostics/piano-trace');base.mkdir(exist_ok=True)
for version in ['97f5f0f','58791c6']:
 d=base/version;d.mkdir(exist_ok=True)
 files=subprocess.check_output(['git','ls-tree','--name-only',f'{version}:Source'],cwd=root,text=True).splitlines()
 for name in files:
  if name.endswith('.h'):(d/name).write_bytes(subprocess.check_output(['git','show',f'{version}:Source/{name}'],cwd=root))
 f=d/'OrchestralColoursAdapter.h';s=f.read_text();needle=' colourPreparedKey=key;const auto previous=pianoColour;'
 assert s.count(needle)==1
 s=s.replace(needle,''' if(traceNow(currentPerformanceQuarter)){fprintf(stderr,"COLOUR PREP q=%g group=%d oldcell=%d bassLB=%d KB=%d\\n",currentPerformanceQuarter,layerGroup,pianoColour.cell?pianoColour.cell->id:0,outputSounding(OutBassLong),outputSounding(OutBassShort));}
'''+needle)
 needle='  selected.key=pianoKey;';assert s.count(needle)==1
 s=s.replace(needle,'''  if(traceNow(currentPerformanceQuarter)){fprintf(stderr,"COLOUR SELECT q=%g cell=%d bass=%d count=%d\\n",currentPerformanceQuarter,selected.cell?selected.cell->id:0,selected.bass,selected.count);}
'''+needle);f.write_text(s)
 exe=d/'probe';subprocess.run(['g++','-std=c++17','-O1','-I'+str(d),str(root/'docs/development/5.0/refinement-i/TraceProbe.cpp'),'-o',str(exe)],check=True)
 for z in ['0.5','1']:
  with (out/f'PIANO_{version}_z{z}.log').open('w')as log:subprocess.run([str(exe),'11','6',z,'64','28,28.25,28.5,234,236,236.25,236.5'],stdout=subprocess.DEVNULL,stderr=log,check=True)
print('piano source trace complete')
