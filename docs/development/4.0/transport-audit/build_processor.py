from pathlib import Path
import shlex,subprocess
root=Path('/workspace/work/stromscore-4-build');lines=(root/'CMakeFiles/ProcessorTests.dir/flags.make').read_text().splitlines();opts=[]
for name in ['CXX_DEFINES','CXX_INCLUDES']:opts+=shlex.split(next(x.split(' = ',1)[1] for x in lines if x.startswith(name+' = ')))
a=['/usr/bin/c++']+opts+['-I/workspace/work/juce-sysroot/usr/include','-I/workspace/work/juce-sysroot/usr/include/freetype2','-O1','-std=gnu++17','-c','/tmp/stromscore-transport-audit/processor.cpp','-o','/tmp/stromscore-transport-audit/processor.o']
subprocess.run(a,check=True)
link=shlex.split((root/'CMakeFiles/ProcessorTests.dir/link.txt').read_text());link=[a for a in link if not a.startswith('-Wl,--wrap=') and not a.startswith('-Wl,--dependency-file=')];link[link.index('CMakeFiles/ProcessorTests.dir/Tests/ProcessorTests.cpp.o')]='/tmp/stromscore-transport-audit/processor.o';link[link.index('-o')+1]='/tmp/stromscore-transport-audit/processor';subprocess.run(link,cwd=root,check=True)
