"""Final A2 only: measure first while idle, then complete byte/state regression."""
from pathlib import Path
import time,subprocess,sys,json
D=Path(__file__).resolve().parents[1];b=Path('/workspace/work/performance-refinement-lab/a2-only/BUILD.json')
while not b.exists():time.sleep(2)
time.sleep(5)
active=[]
for p in Path('/proc').iterdir():
 if not p.name.isdigit():continue
 try:
  status=(p/'stat').read_text().split(') ')[1][0];comm=(p/'comm').read_text().strip()
  if status!='Z'and(comm in ['cc1plus','g++','AuditRunner','ActualProcessor','ProcessorTests','LayerTests']or comm.startswith('lto1')):active.append((p.name,comm))
 except(FileNotFoundError,PermissionError,ProcessLookupError):pass
assert not active,active
(D/'evidence/FINAL_TIMING_IDLE_CHECK.json').write_text(json.dumps(dict(utc=time.time(),build=json.loads(b.read_text())['source_commit'],other_active_build_test_processes=active),indent=2)+'\n')
for script,arg in [('measure.py','final-a2'),('verify_variant.py','a2-only')]:
 print('starting',script,arg,flush=True);subprocess.run([sys.executable,str(D/'tools'/script),arg],check=True);print('finished',script,arg,flush=True)
