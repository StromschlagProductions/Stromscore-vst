from pathlib import Path
import json,subprocess,sys,shutil
R=Path.cwd();D=R/'docs/development/4.1/startup-performance';phase,oldphase=sys.argv[1:];old=Path('/workspace/work/performance-refinement-lab')/oldphase;V=Path('/workspace/work/startup-lab')/phase;V.mkdir(parents=True,exist_ok=True);shutil.copytree(old/'Source',V/'Source',dirs_exist_ok=True);b=json.loads((old/'BUILD.json').read_text());main=next(c.copy()for c in b['commands']if'-c'in c and c[-1].endswith('AuditRunner.cpp'));main=[x.replace(str(old),str(V))for x in main];main[main.index('-c')+1]=str(D/'tools/AuditRunner.cpp')
link=next(c.copy()for c in b['commands']if'-c'not in c and any(x.endswith('/AuditRunner')for x in c));link=[x.replace(str(old/'AuditRunner.o'),str(V/'AuditRunner.o')).replace(str(old/'AuditRunner.map'),str(V/'AuditRunner.map'))for x in link];link[link.index('-o')+1]=str(V/'AuditRunner')
if phase=='current':link=[x.replace(str(old/'PluginEditor.cpp.o'),'/workspace/work/gui-corrections-lab/PluginEditor.cpp.o')for x in link]
for name,c in [('main',main),('link',link)]:
 with(V/(name+'.log')).open('w')as f:subprocess.run(c,cwd='/workspace/work/build-painter',stdout=f,stderr=f,check=True)
 print(phase,name,flush=True)
(V/'BUILD.json').write_text(json.dumps(dict(source_commit='11425be'if phase=='current'else b['source_commit'],reused=oldphase,commands=[main,link]),indent=2)+'\n')
