# Private Diagnosekopien; konkrete aufgezeichnete Cloud-Pfade, keine Produktmutation.
from pathlib import Path
import subprocess,shutil
root=Path('/workspace/work/stromscore-final');base=Path('/workspace/work/refinement-diagnostics/piano-trace');out=root/'docs/development/5.0/refinement-i/validation/a03'
for variant in ['destination']:
 d=base/('without-'+variant);shutil.copytree(base/'58791c6',d,dirs_exist_ok=True)
 if variant=='stock':
  f=d/'MusicalMorphAdapter.h';s=f.read_text();start=s.index('unsigned prepareStockHandover(');end=s.index('\nint morphCorridor',start)
  old=subprocess.check_output(['git','show','97f5f0f:Source/MusicalMorphAdapter.h'],cwd=root,text=True);a=old.index('void prepareStockHandover(');b=old.index('\nint morphCorridor',a);body=old[a:b].replace('void prepareStockHandover(','unsigned prepareStockHandover(',1);i=body.rindex('}');body=body[:i]+'return 0u;\n'+body[i:];s=s[:start]+body+s[end:];f.write_text(s)
 elif variant=='foreground':
  f=d/'ScoreEngine.h';s=f.read_text();old='updateMusicalMorph(time,s,offset,out,false,&foregroundChanged)';assert s.count(old)==1;s=s.replace(old,'updateMusicalMorph(time,s,offset,out,false,nullptr)');f.write_text(s)
 else:
  (d/'LayerAdapter.h').write_bytes(subprocess.check_output(['git','show','97f5f0f:Source/LayerAdapter.h'],cwd=root))
  f=d/'ScoreEngine.h';s=f.read_text();s=s.replace('const bool coloursFirst=!structural&&s.colours&&layerStrategy(s)&&colourEntryBeforeLayers(time);','const bool coloursFirst=false;');f.write_text(s)
 exe=d/'probe';subprocess.run(['g++','-std=c++17','-O1','-I'+str(d),str(root/'docs/development/5.0/refinement-i/TraceProbe.cpp'),'-o',str(exe)],check=True)
 for z in ['0.5','1']:
  with (out/f'PIANO_without_{variant}_z{z}.log').open('w')as log:subprocess.run([str(exe),'11','6',z,'64','28,234,236'],stdout=subprocess.DEVNULL,stderr=log,check=True)
print('private-only piano ablations complete')
