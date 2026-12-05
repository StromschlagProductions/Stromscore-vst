"""Compile the current real production engine, without experimental catalogue/retention overrides."""
from pathlib import Path
import sys,subprocess,json
here=Path(__file__).resolve().parent;repo=here.parents[3];work=Path(sys.argv[1]);work.mkdir(parents=True,exist_ok=True)
subprocess.run([sys.executable,str(repo/'Tests/ExecutionFixtures.py'),str(work/'headers')],check=True)
s=(here.parent/'barry-lower-field/probe.cpp').read_text();a=s.index('static void configure');b=s.index('static void applyRetention');s=s[:a]+'static void configure(int){}\n'+s[b:]
needle='s.ccHi[k][ch]=127;}'
assert s.count(needle)==1
s=s.replace(needle,needle+'''
 const int protect=argc>15?std::atoi(argv[15]):0;
 if(protect==1)s.harmonyLock=true;
 if(protect==2){s.custom=true;for(auto& chord:s.customChords)chord.bars=0;s.customChords[0]={0,Min,4};s.customChords[1]={5,Min,4};}
''')
(work/'probe.cpp').write_text(s)
(work/'source.json').write_text(json.dumps({'commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=repo,text=True).strip(),'source':subprocess.check_output(['git','rev-parse','HEAD:Source'],cwd=repo,text=True).strip(),'data':subprocess.check_output(['git','rev-parse','HEAD:data'],cwd=repo,text=True).strip()}))
subprocess.run(['/usr/bin/c++','-std=c++17','-O2','-I'+str(work/'headers'),str(work/'probe.cpp'),'-o',str(work/'probe')],check=True)
print(work/'probe')
