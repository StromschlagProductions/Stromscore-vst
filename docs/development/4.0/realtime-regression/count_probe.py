"""Instrument only a disposable processor copy. Never modify production headers."""
from pathlib import Path
import sys,subprocess,shlex,shutil
root=Path.cwd();build=Path('/workspace/work/stromscore-4-build');here=Path(__file__).parent.resolve();which=sys.argv[1];old=which=='before';target='RealtimeRegressionBaseline'if old else'RealtimeRegressionProbe';dest=Path('/tmp/stromscore-rt/count-'+which);dest.mkdir(exist_ok=True)
src=Path('/tmp/stromscore-rt/ebc9dac/Source')if old else root/'Source';shutil.copytree(src,dest/'Source',dirs_exist_ok=True);p=dest/'Source/ScoreEngine.h';s=p.read_text();changes=[]
for i,signature in enumerate(['    musicaltime::Tick nextOnset(','    AuthoredMotif authoredMotif(','    AuthoredMotif authoredMotifUncached(','    bool allowsPassingHarmony(','    bool allowsPassingHarmonyUncached(','    Pos locate (']):
 if signature not in s:continue
 start=s.index(signature);pos=s.index('\n    {',start)+len('\n    {');changes.append((pos,'rtcount::Hit counter('+str(i)+');'))
for pos,text in sorted(changes,reverse=True):s=s[:pos]+text+s[pos:]
p.write_text(s)
p=dest/'Source/LayerAdapter.h';s=p.read_text();start=s.index('bool layerFits(');pos=s.index('\n{',start)+2;s=s[:pos]+'rtcount::Hit counter(6);'+s[pos:];p.write_text(s)
f={l.split(' = ',1)[0]:shlex.split(l.split(' = ',1)[1])for l in (build/f'CMakeFiles/{target}.dir/flags.make').read_text().splitlines()if' = 'in l}
args=['/usr/bin/c++',*f['CXX_DEFINES'],'-include',str(here/'Counter.h'),'-I'+str(dest/'Source'),*f['CXX_INCLUDES'],*[x for x in f['CXX_FLAGS']if x.startswith('-I')],'-std=c++17','-O3','-DNDEBUG','-flto']
obj=dest/'processor.o';subprocess.run([*args,'-c',str(dest/'Source/PluginProcessor.cpp'),'-o',str(obj)],check=True)
driver=dest/'probe.cpp';driver.write_text((here/'ProcessorProbe.cpp').read_text().replace('p->processBlock(audio,midi);','rtcount::enabled=true;p->processBlock(audio,midi);rtcount::enabled=false;'))
subprocess.run([*args,'-c',str(driver),'-o',str(dest/'probe.o')],check=True)
link=shlex.split((build/f'CMakeFiles/{target}.dir/link.txt').read_text());link[link.index('-o')+1]=str(dest/'probe');link=[x for x in link if not x.startswith('-Wl,--dependency-file=')]
for i,x in enumerate(link):
 if x.endswith('ProcessorProbe.cpp.o'):link[i]=str(dest/'probe.o')
 if x.endswith('/PluginProcessor.cpp.o'):link[i]=str(obj)
if not old:
 # The shared archive keeps all other own/common objects; replacing this one
 # object changes no Generator layout, only inserts diagnostic statements.
 library=dest/'diagnostic.a';shutil.copyfile(build/'Stromscore_artefacts/Release/libStromscore_SharedCode.a',library);subprocess.run(['ar','r',str(library),str(obj)],check=True)
 # ar member basename must replace the original member, not append a second one.
 subprocess.run(['ar','d',str(library),'PluginProcessor.cpp.o'],check=True)
 link[link.index('Stromscore_artefacts/Release/libStromscore_SharedCode.a')]=str(library)
subprocess.run(link,cwd=build,check=True)
