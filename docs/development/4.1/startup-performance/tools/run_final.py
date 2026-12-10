from pathlib import Path
import subprocess,time,json
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/development/4.1/startup-performance';p=D/'validation/startup-rank/SUMMARY.json'
while not p.exists():time.sleep(2)
summary=json.loads(p.read_text());assert summary['cases']==1869 and not summary['failures'],summary
print('full ranked candidate neutrality complete',flush=True)
subprocess.run(['python3',str(D/'tools/verify_rank_startup.py')],cwd=R,check=True)
(D/'evidence/PROCESSES_final_before.txt').write_text(subprocess.check_output(['ps','-eo','pid,ppid,stat,pcpu,comm'],text=True))
for script,args in(('measure_final.py',['5']),('confirm_final.py',[])):
 print('starting',script,flush=True);subprocess.run(['python3',str(D/'tools'/script),*args],cwd=R,check=True)
(D/'evidence/PROCESSES_final_after.txt').write_text(subprocess.check_output(['ps','-eo','pid,ppid,stat,pcpu,comm'],text=True))
subprocess.run(['python3',str(D/'tools/analyze_final.py')],cwd=R,check=True)
print('final direct startup measurements complete',flush=True)
