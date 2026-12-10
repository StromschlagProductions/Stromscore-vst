"""Complete the two 44.1kHz traces with explicit original host rate/tempo."""
from pathlib import Path
import subprocess,json,hashlib,gzip,csv,collections
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/musical-painter-restfehler-4.1';A=R/'docs/development/4.1/musical-painter';W=Path('/workspace/work/null-gates-diagnostics');O=D/'evidence/traces'
cmd=['g++','-std=c++17','-O1','-g1','-fno-inline','-fno-omit-frame-pointer','-no-pie','-rdynamic','-I'+str(W/'Source'),str(D/'tools/HostRateProbe.cpp'),'-o',str(W/'probe-host')]
with(W/'host-build.log').open('w')as f:subprocess.run(cmd,stdout=f,stderr=f,check=True)
(D/'evidence/HOST_BUILD.json').write_text(json.dumps(dict(command=cmd,binary_sha256=hashlib.sha256((W/'probe-host').read_bytes()).hexdigest(),reason='Two archived cases are 44.1kHz, not 48kHz; the source decisions remain untouched.'),indent=2)+'\n')
cases={c['id']:c for c in json.loads((A/'CASES.json').read_text())};results=json.loads((D/'evidence/REPRODUCTION.json').read_text())
def notes(file):return collections.Counter(tuple(int(r[k])for k in ['sample','status','note','value'])for r in csv.DictReader(gzip.open(file,'rt'))if int(r['status'])&240 in[128,144]and(int(r['status'])&15)!=9)
for r in results:
 r['trace_binary']='probe'
 c=cases[r['id']]
 if c['sr']==48000:continue
 cfg=r['configuration']+[f'sr {c["sr"]}',f'bpm {c["bpm"]}'];f=W/(r['id']+'-host.txt');f.write_text('\n'.join(cfg)+'\n')
 run=subprocess.run([str(W/'probe-host'),str(f)],check=True,capture_output=True)
 for ext,data in [('csv',run.stdout),('log',run.stderr)]:
  with gzip.open(O/(r['id']+'.'+ext+'.gz'),'wb')as g:g.write(data)
 before=notes(A/'validation/final/recordings'/r['id']/'events.csv.gz');trace=notes(O/(r['id']+'.csv.gz'));r.update(notes_equal=before==trace,removed=sum((before-trace).values()),added=sum((trace-before).values()),trace_binary='probe-host',configuration=cfg)
 assert r['notes_equal'],r
 print(r['id'],'exact host notes',sum(trace.values()),flush=True)
for r in results:
 def ordered(file):return[tuple(int(x[k])for k in ['sample','status','note','value'])for x in csv.DictReader(gzip.open(file,'rt'))if int(x['status'])&240 in[128,144]and(int(x['status'])&15)!=9]
 r['ordered_note_stream_equal']=ordered(O/(r['id']+'.csv.gz'))==ordered(A/'validation/final/recordings'/r['id']/'events.csv.gz')
 assert r['ordered_note_stream_equal'],r['id']
(D/'evidence/REPRODUCTION.json').write_text(json.dumps(results,indent=2)+'\n');print('exact',sum(r['notes_equal']for r in results),'/',len(results))
