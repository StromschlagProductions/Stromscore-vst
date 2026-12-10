"""Instrument only private frozen headers and reproduce all 202 existing recordings."""
from pathlib import Path
import subprocess,json,hashlib,gzip,csv,collections,difflib,sys
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/musical-painter-restfehler-4.1';A=R/'docs/development/4.1/musical-painter';W=Path('/workspace/work/null-gates-diagnostics');W.mkdir(exist_ok=True);H=W/'Source';H.mkdir(exist_ok=True);O=D/'evidence/traces';O.mkdir(exist_ok=True)
original={n:subprocess.check_output(['git','show','a235868:Source/'+n],cwd=R).decode()for n in subprocess.check_output(['git','ls-tree','--name-only','a235868:Source'],cwd=R,text=True).splitlines()if n.endswith('.h')}
for n,s in original.items():(H/n).write_text(s)
p=H/'MidiEvents.h';s=p.read_text();needle='        events[(size_t) size++] = { offset, (uint8_t) channel, (uint8_t) note, (uint8_t) velocity, 0, (uint8_t) out };';assert needle in s;s=s.replace(needle,'        diagnosticEvent(offset,channel,note,velocity,out);\n'+needle);p.write_text(s)
p=H/'ScoreEngine.h';s=p.read_text();needle='''    void removeActive (int i, int offset, EventList& out)
    {
        const auto a = active[(size_t) i];''';assert needle in s;s=s.replace(needle,needle+'''\n        if(diagnosticHit(offset))fprintf(stderr,"CLAIM sample=%lld out=%d channel=%d note=%d velocity=%d end=%lld now=%lld performance=%.12g dispatch=%llu attack=%llu\\n",(long long)(diagnosticBase+offset),a.out,a.channel,a.note,a.velocity,(long long)a.endTime.value,(long long)nowTime.value,currentPerformanceQuarter,(unsigned long long)dispatchIdentity,(unsigned long long)a.attack);''');needle='        AdmissionReceipt receipt(*this,o,note,endTime,pedalOwner,layerAnchor);';assert needle in s;s=s.replace(needle,'''        if(diagnosticHit(offset)&&o>=OutCounter)fprintf(stderr,"ATTEMPT sample=%lld out=%d pitch=%d end=%lld now=%lld onGS=%d onHM=%d force=%d planGS=%d planGSbegin=%lld planGSend=%lld planHM=%d planHMbegin=%lld planHMend=%lld\\n",(long long)(diagnosticBase+offset),o,note,(long long)endTime.value,(long long)nowTime.value,on[kGegenstimme],on[kMelodie],forceOn,voices[0].recurrence.plan.active,(long long)voices[0].recurrence.plan.begin.value,(long long)voices[0].recurrence.plan.end.value,voices[1].recurrence.plan.active,(long long)voices[1].recurrence.plan.begin.value,(long long)voices[1].recurrence.plan.end.value);
'''+needle);p.write_text(s)
diff=''
for n in original:
 now=(H/n).read_text()
 if now!=original[n]:diff+=''.join(difflib.unified_diff(original[n].splitlines(True),now.splitlines(True),fromfile='a/'+n,tofile='diagnostic-only/'+n))
(D/'tools/DIAGNOSTIC_ONLY.patch').write_text(diff)
cmd=['g++','-std=c++17','-O1','-g1','-fno-inline','-fno-omit-frame-pointer','-no-pie','-rdynamic','-I'+str(H),str(D/'tools/TraceProbe.cpp'),'-o',str(W/'probe')]
if '--reuse'not in sys.argv:
 with(W/'build.log').open('w')as f:subprocess.run(cmd,stdout=f,stderr=f,check=True)
(D/'evidence/BUILD.json').write_text(json.dumps(dict(source_ref='a2358685bc99749b87483fcc618a48ef18720bfb',command=cmd,source_headers_sha256={n:hashlib.sha256(s.encode()).hexdigest()for n,s in original.items()},instrumentation='Only logging statements added to private header copies. No decision or event changed.',binary_sha256=hashlib.sha256((W/'probe').read_bytes()).hexdigest()),indent=2)+'\n')
cases={c['id']:c for c in json.loads((A/'CASES.json').read_text())};rows=json.loads((A/'REMAINING_NULL_GATES.json').read_text());result=[]
def notes(file):
 return collections.Counter(tuple(int(r[k])for k in ['sample','status','note','value'])for r in csv.DictReader(gzip.open(file,'rt'))if int(r['status'])&240 in[128,144]and(int(r['status'])&15)!=9)
for i,r in enumerate(rows):
 c=cases[r['id']];cfg=[f'{k} {c[k]}'for k in ['style','path','bars','seed','z','block']];cfg += [f'param {k} {v}'for k,v in c.get('params',{}).items()];cfg += [f'target {sample}'for sample,ch,n,v in r['events']]
 for sec in c.get('sections',[]):
  pars=sec.get('params',{});assert not(set(pars)-{'dynamikCc'}),pars;cfg += ['section '+ ' '.join(map(str,[sec['duration'],sec['hostQ'],int(sec.get('playing',True)),int(sec.get('hold',-1)),int(pars.get('dynamikCc',-1))]))]
 config=W/(r['id']+'.txt');config.write_text('\n'.join(cfg)+'\n');out=O/(r['id']+'.csv.gz');log=O/(r['id']+'.log.gz')
 if not out.exists():
  run=subprocess.run([str(W/'probe'),str(config)],capture_output=True,check=True)
  for f,b in [(out,run.stdout),(log,run.stderr)]:
   with gzip.open(f,'wb')as g:g.write(b)
 before=notes(A/'validation/final/recordings'/r['id']/'events.csv.gz');trace=notes(out);v=dict(id=r['id'],profile=r['profile'],targets=len(r['events']),notes_equal=before==trace,removed=sum((before-trace).values()),added=sum((trace-before).values()),configuration=cfg)
 result.append(v)
 if not v['notes_equal']:print('MISMATCH',v,flush=True)
 if i%20==0:print(i+1,'/',len(rows),flush=True)
(D/'evidence/REPRODUCTION.json').write_text(json.dumps(result,indent=2)+'\n');print('exact',sum(r['notes_equal']for r in result),'/',len(result),flush=True)
