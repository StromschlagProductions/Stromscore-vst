"""Read-only production-engine renders. Run from repository root after compiling probe.cpp.
python render.py /tmp/transition14-probe /tmp/transition14-raw
"""
import argparse,subprocess
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('probe');p.add_argument('directory',type=Path);a=p.parse_args();a.directory.mkdir(parents=True,exist_ok=True)
for case in range(18):
 for grid in range(4):subprocess.run([a.probe,str(case),str(grid),str(a.directory/f'c{case:02}-g{grid}'),'480'],check=True)
 print('rendered',case,flush=True)
for suffix,args in [('smallblock',['127']),('swing',['480','.4']),('melody',['480','0','1'])]:subprocess.run([a.probe,'6','0',str(a.directory/f'c06-g0-{suffix}'),*args],check=True)
print('75 controlled 24-bar renders complete')
