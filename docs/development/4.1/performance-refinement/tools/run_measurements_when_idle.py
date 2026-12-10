"""Wait for the recorded correctness jobs; never overlap callback timing with local builds/tests."""
from pathlib import Path
import time,os,json,subprocess,sys
D=Path(__file__).resolve().parents[1]
def live(pid):
 p=Path('/proc')/str(pid)/'stat'
 try:return p.read_text().split(') ')[1][0]!='Z'
 except FileNotFoundError:return False
watched=[135871,136890]
while any(live(pid)for pid in watched):time.sleep(2)
active=[]
for p in Path('/proc').iterdir():
 if not p.name.isdigit():continue
 try:
  status=(p/'stat').read_text().split(') ')[1][0];comm=(p/'comm').read_text().strip()
  if status!='Z'and(comm in ['cc1plus','g++','AuditRunner','ActualProcessor','ProcessorTests','LayerTests']or comm.startswith('lto1')):active.append((p.name,comm))
 except(FileNotFoundError,PermissionError,ProcessLookupError):pass
assert not active,active
(D/'evidence/TIMING_IDLE_CHECK.json').write_text(json.dumps(dict(utc=time.time(),waited_for=watched,other_active_build_test_processes=active,cgroup_cpu_max=Path('/sys/fs/cgroup/cpu.max').read_text().strip()),indent=2)+'\n')
for suite in ['a3-pilot','main']:
 print('starting',suite,flush=True);r=subprocess.run([sys.executable,str(D/'tools/measure.py'),suite]);print('completed',suite,r.returncode,flush=True)
 if r.returncode and suite=='main':sys.exit(r.returncode)
