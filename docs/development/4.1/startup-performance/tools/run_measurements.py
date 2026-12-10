"""Wait for all correctness/build jobs; never measure alongside our own compiler or replays."""
from pathlib import Path
import subprocess,time,json,hashlib,shutil
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/development/4.1/startup-performance';W=Path('/workspace/work/startup-lab')
sha=hashlib.sha256((D/'tools/StartupRunner.cpp').read_bytes()).hexdigest()
while True:
 try:
  done=all(json.loads((W/v/'BUILD.json').read_text()).get('startup_runner_sha256')==sha for v in('current','preA2','history600','startup-short','startup-chase'))and all(json.loads((D/'validation'/v/'SUMMARY.json').read_text())['cases']==1869 for v in('startup-short','startup-chase'))
 except(FileNotFoundError,json.JSONDecodeError):done=False
 if done:break
 time.sleep(2)
for v in('startup-short','startup-chase'):
 summary=json.loads((D/'validation'/v/'SUMMARY.json').read_text());assert not summary['failures'],summary
print('builds and full reference comparisons complete',flush=True)
subprocess.run(['python3',str(D/'tools/verify_startup.py')],cwd=R,check=True)
# Capture process inventory without command-line credentials. Timed runs contain no active local builds/checkers.
for tag in('before','after'):
 if tag=='after':break
 (D/'evidence'/f'PROCESSES_{tag}.txt').write_text(subprocess.check_output(['ps','-eo','pid,ppid,stat,pcpu,comm'],text=True))
for script,args in(('measure_startup.py',['5']),('confirm_startup.py',[]),('summarize.py',[])):
 print('starting',script,flush=True);subprocess.run(['python3',str(D/'tools'/script),*args],cwd=R,check=True)
(D/'evidence/PROCESSES_after.txt').write_text(subprocess.check_output(['ps','-eo','pid,ppid,stat,pcpu,comm'],text=True))
for v in('current','preA2','history600','startup-short','startup-chase'):shutil.copyfile(W/v/'BUILD.json',D/'evidence'/f'BUILD_{v}.json')
print('all startup proofs and measurements complete',flush=True)
