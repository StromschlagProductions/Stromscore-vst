"""Observe the documented legacy oracles without modifying repository tests or Runtime."""
from pathlib import Path
import subprocess,json,hashlib
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/musical-painter-restfehler-4.1';W=Path('/workspace/work/null-gates-oracles');W.mkdir(exist_ok=True)
s=(R/'Tests/ExecutionTests.cpp').read_text();pre=s[:s.index('int main(')]
start=s.index(' for(int output:{OutCounter,OutMelody})for(double start:')
end=s.index(' // A 0.01-quarter jump',start);body=s[start:end]
a='if(!swing){if(first!=static_cast<int64_t>(start==16.5?36000:0))std::cerr<<"fallback output="<<output<<" start="<<start<<" block="<<block<<" actual="<<first<<"\\n";CHECK(first==static_cast<int64_t>(start==16.5?36000:0));}'
b='std::cout<<"FALLBACK "<<output<<" "<<start<<" "<<block<<" "<<swing<<" "<<first<<" "<<ExecutionTestAccess::scene(g)<<"\\n";';assert a in body;body=body.replace(a,b)
a='CHECK(first==sample);if(pass==0)reference=first;else CHECK(first==reference);';assert a in body;body=body.replace(a,'std::cout<<"EIGHTH "<<num<<" "<<output<<" "<<swing<<" "<<block<<" "<<pass<<" "<<first<<" "<<sample<<" "<<ExecutionTestAccess::scene(g)<<"\\n";if(pass==0)reference=first;else CHECK(first==reference);')
start=s.index(' for(int numerator:{3,5,7,4})for(float swing:{0.f,.5f})for(bool legato:')
end=s.index(' // Real held harmony',start);cold=s[start:end]
a='  for(int note=0;note<128;++note)CHECK(sounding[note]==restored[note]);';assert a in cold
b='''  Generator warm;t.ppq=0;events.clear();warm.process(t,s,1,events);t.ppq=destination/24000.;events.clear();warm.process(t,s,1,events);std::map<int,bool> warmRestored;
  for(int i=0;i<events.size;++i){auto e=events.events[i];if(e.out==OutCounter&&!e.type)warmRestored[e.note]=e.velocity>0;}
  int mismatch=0,warmMismatch=0;for(int note=0;note<128;++note){mismatch+=sounding[note]!=restored[note];warmMismatch+=sounding[note]!=warmRestored[note];}
  std::cout<<"POP_COLD "<<numerator<<" "<<swing<<" "<<legato<<" "<<mismatch<<" "<<warmMismatch<<" "<<ExecutionTestAccess::scene(linear)<<" "<<ExecutionTestAccess::scene(cold)<<" "<<ExecutionTestAccess::scene(warm)<<"\\n";''';cold=cold.replace(a,b)
a='  for(auto attack:attacks)CHECK(restored[attack.first]==attack.second);';assert a in cold;cold=cold.replace(a,'int mismatch=0;for(auto attack:attacks)mismatch+=restored[attack.first]!=attack.second;std::cout<<"POP_ACCENT "<<variation<<" "<<mismatch<<" "<<ExecutionTestAccess::scene(live)<<" "<<ExecutionTestAccess::scene(cold)<<"\\n";')
a='{std::cerr<<"chase "<<numerator<<" "<<swing<<" "<<family<<" "<<pattern<<" "<<channel<<" "<<note<<"\\n";CHECK(false);}';assert a in cold;cold=cold.replace(a,'{std::cout<<"STOCK_COLD "<<numerator<<" "<<swing<<" "<<family<<" "<<pattern<<" "<<channel<<" "<<note<<" "<<ExecutionTestAccess::scene(linear)<<" "<<ExecutionTestAccess::scene(cold)<<"\\n";}')
pre=pre.replace(' static void claim(',' static long long scene(const Generator& g){return g.sceneTime.value;}\n static void claim(',1)
probe=pre+'int main(){\n'+body+cold+'std::cout<<"ORACLE_OBSERVATIONS_COMPLETED\\n";}\n';(D/'tools/OracleProbe.cpp').write_text(probe)
metadata=[]
for ref in ['600748d','a235868']:
 H=W/ref;H.mkdir(exist_ok=True)
 for n in subprocess.check_output(['git','ls-tree','--name-only',ref+':Source'],cwd=R,text=True).splitlines():
  if n.endswith('.h'):(H/n).write_bytes(subprocess.check_output(['git','show',ref+':Source/'+n],cwd=R))
 p=H/'ScoreEngine.h';h=p.read_text();i=h.index('private:');h=h[:i]+h[i:].replace('private:','private:\n friend struct ExecutionTestAccess;',1);p.write_text(h)
 cmd=['g++','-std=c++17','-O1','-I'+str(H),'-I'+str(R/'Tests'),str(D/'tools/OracleProbe.cpp'),'-o',str(H/'probe')]
 with(H/'build.log').open('w')as f:subprocess.run(cmd,stdout=f,stderr=f,check=True)
 with(D/f'evidence/oracles-{ref}.log').open('w')as f:subprocess.run([str(H/'probe')],stdout=f,check=True)
 metadata.append(dict(ref=ref,command=cmd,source_change='Private test friend only; no statement changed.',binary_sha256=hashlib.sha256((H/'probe').read_bytes()).hexdigest()));print('oracle observations',ref,flush=True)
(D/'evidence/ORACLE_BUILD.json').write_text(json.dumps(metadata,indent=2)+'\n')
