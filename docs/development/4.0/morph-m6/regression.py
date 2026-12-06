"""Identical input, exact MIDI; frozen actually captured M5 field for CUSTOM."""
from pathlib import Path
import sys,subprocess,concurrent.futures,hashlib,json,os
old,new,field=sys.argv[1:4];cc='--cc' in sys.argv;env=dict(os.environ);env.update({'STROMSCORE_AUDIT_CC':'1'}if cc else {});out=Path(__file__).parent/'regression';out.mkdir(exist_ok=True)
def compare(args):
 more=[field]if args[0]==8 else []
 a=subprocess.check_output([old,*map(str,args),*more],env=env);b=subprocess.check_output([new,*map(str,args),*more],env=env)
 # Snapshot instruments have richer fields; the actual MIDI contract stays E.
 a=b'\n'.join(l for l in a.splitlines()if l.startswith((b'E,',b'C,')));b=b'\n'.join(l for l in b.splitlines()if l.startswith((b'E,',b'C,')));assert a==b,('MIDI regression',args)
 return dict(args=args,sha256=hashlib.sha256(a).hexdigest(),events=a.count(b'\n')+bool(a))
jobs=[(p,path,grid,z)for p in range(9)for path in range(15)for grid in [0,1,3]for z in [0,.5,1]]
with concurrent.futures.ThreadPoolExecutor(2)as pool:results=list(pool.map(compare,jobs))
(out/('EXACT_MIDI_CC.json'if cc else'EXACT_MIDI.json')).write_text(json.dumps({'reference':'c716dd9','cases':len(results),'cc_enabled':cc,'custom_input':'same actually captured M5 material in both executables; test-only POD fixture, not a product import format','results':results},indent=2)+'\n');print(len(results),'exact physical MIDI streams across eight profiles and the frozen M5 CUSTOM field')
