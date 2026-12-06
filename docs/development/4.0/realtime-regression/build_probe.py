"""Optimized real plugin, historical own C++ objects + identical JUCE/asset objects."""
from pathlib import Path
import subprocess,shlex,sys,tarfile,io
root=Path.cwd();base=Path('/workspace/work/stromscore-4-build');out=Path('/tmp/stromscore-rt');out.mkdir(exist_ok=True);here=root/'docs/development/4.0/realtime-regression';ref=sys.argv[1];dest=out/ref;dest.mkdir(exist_ok=True)
def flags(target):
 return {l.split(' = ',1)[0]:shlex.split(l.split(' = ',1)[1])for l in (base/f'CMakeFiles/{target}.dir/flags.make').read_text().splitlines()if' = 'in l}
f=flags('RealtimeProcessorProbe');own=['PluginProcessor.cpp','LiveBridge.cpp','PluginEditor.cpp','DrumEditor.cpp']
if ref=='current':src=root/'Source';library=base/'Stromscore_artefacts/Release/libStromscore_SharedCode.a'
else:
 tarfile.open(fileobj=io.BytesIO(subprocess.check_output(['git','archive',ref,'Source']))).extractall(dest);src=dest/'Source';library=dest/'plugin.a'
 # Reuse only common JUCE objects, never a current plugin object with an old ABI.
 subprocess.run(['cp',str(base/'Stromscore_artefacts/Release/libStromscore_SharedCode.a'),str(library)],check=True);subprocess.run(['ar','d',str(library),*[p+'.o'for p in own]],check=True)
includes=['-I'+str(src),*f['CXX_INCLUDES']];args=['/usr/bin/c++',*f['CXX_DEFINES'],*includes,*[a for a in f['CXX_FLAGS']if a.startswith('-I')],'-std=c++17','-O3','-DNDEBUG','-flto']
ownArgs=[*args];shared=flags('Stromscore');ownArgs=['/usr/bin/c++',*shared['CXX_DEFINES'],*includes,*[a for a in shared['CXX_FLAGS']if a.startswith('-I')],'-std=c++17','-O3','-DNDEBUG','-flto']
if ref!='current':
 for name in own:
  obj=dest/(name+'.o');print(ref,name,flush=True);subprocess.run([*ownArgs,'-c',str(src/name),'-o',str(obj)],check=True);subprocess.run(['ar','r',str(library),str(obj)],check=True);obj.unlink()
probe=dest/'probe.o';subprocess.run([*args,'-I'+str(root/'tools'),'-c',str(here/'ProcessorProbe.cpp'),'-o',str(probe)],check=True)
link=shlex.split((base/'CMakeFiles/RealtimeProcessorProbe.dir/link.txt').read_text());link[link.index('-o')+1]=str(dest/'probe');link[link.index('CMakeFiles/RealtimeProcessorProbe.dir/tools/realtime_processor.cpp.o')]=str(probe);link[link.index('Stromscore_artefacts/Release/libStromscore_SharedCode.a')]=str(library);link=[a for a in link if not a.startswith('-Wl,--dependency-file=')];subprocess.run(link,cwd=base,check=True)
