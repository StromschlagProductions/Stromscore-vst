from pathlib import Path
import time,json,sys,subprocess
D=Path(__file__).resolve().parents[1];p=D/'validation/a2-only/SUMMARY.json'
while not p.exists():time.sleep(2)
assert not json.loads(p.read_text())['failures']
time.sleep(3)
for suite in ['confirm-pinned','confirm-start']:
 print('starting',suite,flush=True);subprocess.run([sys.executable,str(D/'tools/measure.py'),suite],check=True)
print('completed confirmation',flush=True)
