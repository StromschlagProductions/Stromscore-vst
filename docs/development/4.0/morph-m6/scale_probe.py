"""Reuse a configured Linux ProcessorTests link, without changing its sources."""
from pathlib import Path
import subprocess,sys,shlex
build=Path(sys.argv[1]).resolve();here=Path(__file__).resolve().parent
flags=(build/'CMakeFiles/ProcessorTests.dir/flags.make').read_text();values={l.split(' = ',1)[0]:shlex.split(l.split(' = ',1)[1])for l in flags.splitlines()if' = 'in l}
subprocess.run(['/usr/bin/c++',*values['CXX_DEFINES'],*values['CXX_INCLUDES'],'-I'+str(Path.cwd()/'Tests'),*[a for a in values['CXX_FLAGS']if a.startswith('-I')],'-std=c++17','-O1','-c',str(here/'ScalingProbe.cpp'),'-o','/tmp/m6-scale.o'],check=True)
args=shlex.split((build/'CMakeFiles/ProcessorTests.dir/link.txt').read_text());args[args.index('-o')+1]='/tmp/m6-scale';args[args.index('CMakeFiles/ProcessorTests.dir/Tests/ProcessorTests.cpp.o')]='/tmp/m6-scale.o';args=[a for a in args if not a.startswith('-Wl,--dependency-file=')];subprocess.run(args,cwd=build,check=True)
with (here/'local/scaling.csv').open('w')as log:log.write('points,edges,project_bytes,prepare_publish_restore_microseconds\n');log.flush();subprocess.run(['/tmp/m6-scale',str(here/'listening/M6-vorbereitet.stromscore-field')],check=True,stdout=log)
