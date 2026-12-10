"""Check whether historical cold/linear mismatches persist with an equal known origin."""
from pathlib import Path
import subprocess,hashlib,json
R=next(p for p in Path(__file__).resolve().parents if(p/'Source').is_dir());D=R/'docs/research/musical-painter-restfehler-4.1';W=Path('/workspace/work/null-gates-oracles');s=(D/'tools/OracleProbe.cpp').read_text()
a='int mismatch=0;for(auto attack:attacks)mismatch+=restored[attack.first]!=attack.second;'
b='''Generator warm;t.ppq=0;events.clear();warm.process(t,s,1,events);t.ppq=.5;events.clear();warm.process(t,s,1,events);std::map<int,int> warmAttacks;
  for(int i=0;i<events.size;++i){auto e=events.events[i];if(e.out==OutCounter&&!e.type&&e.velocity)warmAttacks[e.note]=e.velocity;}
  int warmMismatch=0;for(auto attack:attacks)warmMismatch+=warmAttacks[attack.first]!=attack.second;
  std::cout<<"POP_ACCENT_WARM "<<variation<<" "<<warmMismatch<<" "<<ExecutionTestAccess::scene(warm)<<"\\n";
  '''+a
assert a in s;s=s.replace(a,b)
a='  for(int channel=1;channel<=16;++channel)for(int note=0;note<128;++note)\n   if(held[{channel,note}]!=restored[{channel,note}])'
b='''  Generator warm;t.ppq=0;events.clear();warm.process(t,s,1,events);t.ppq=destination/24000.;events.clear();warm.process(t,s,1,events);std::map<std::pair<int,int>,bool> warmHeld;
  for(int i=0;i<events.size;++i){auto e=events.events[i];if(!e.type)warmHeld[{e.channel,e.note}]=e.velocity>0;}
  int warmMismatch=0,coldMismatch=0;
  for(int channel=1;channel<=16;++channel)for(int note=0;note<128;++note){warmMismatch+=held[{channel,note}]!=warmHeld[{channel,note}];coldMismatch+=held[{channel,note}]!=restored[{channel,note}];}
  std::cout<<"STOCK_CONTEXT "<<numerator<<" "<<swing<<" "<<family<<" "<<pattern<<" "<<coldMismatch<<" "<<warmMismatch<<" "<<ExecutionTestAccess::scene(linear)<<" "<<ExecutionTestAccess::scene(cold)<<" "<<ExecutionTestAccess::scene(warm)<<"\\n";
'''+a
assert a in s;s=s.replace(a,b);(D/'tools/ContextProbe.cpp').write_text(s);meta=[]
for ref in ['600748d','a235868']:
 H=W/ref;cmd=['g++','-std=c++17','-O1','-I'+str(H),'-I'+str(R/'Tests'),str(D/'tools/ContextProbe.cpp'),'-o',str(H/'context-probe')]
 with(H/'context-build.log').open('w')as f:subprocess.run(cmd,stdout=f,stderr=f,check=True)
 with(D/f'evidence/contexts-{ref}.log').open('w')as f:subprocess.run([str(H/'context-probe')],stdout=f,check=True)
 meta.append(dict(ref=ref,command=cmd,binary_sha256=hashlib.sha256((H/'context-probe').read_bytes()).hexdigest()));print('context control',ref,flush=True)
(D/'evidence/CONTEXT_BUILD.json').write_text(json.dumps(meta,indent=2)+'\n')
