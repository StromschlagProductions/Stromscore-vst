"""Compile an isolated actual-engine fixture with two explicit arrangement trials.
Never writes Source/data or builds a plugin. Requires the isolated cache fix.
"""
from pathlib import Path
import subprocess,sys,json,hashlib
here=Path(__file__).resolve().parent;repo=here.parents[3];work=Path(sys.argv[1]);work.mkdir(exist_ok=True,parents=True)
subprocess.run([sys.executable,str(repo/'Tests/ExecutionFixtures.py'),str(work/'headers')],check=True)
p=work/'headers/ScoreEngine.h';s=p.read_text();assert 'c.point!=point' in s and 'sourceXYMove' not in s
needle='''    voiceleading::ChordVoicing padVoicing (const Pos& p, const Settings& s, int output)'''
assert s.count(needle)==1;s=s.replace(needle,(here/'experiment_members.inc').read_text()+'\n'+needle)
needle='''        lastDisposition={};lastDisposition.notes=original;''';assert s.count(needle)==1
s=s.replace(needle,'''        if(fieldProbeEligible(s))return fieldProbeVoicing(original,p,s,output);
'''+needle)
needle='''        if (s.bassPattern != BassAuto) return s.bassPattern;''';assert s.count(needle)==1
s=s.replace(needle,needle+'''
        if(fieldExperiment==2&&fieldProbeEligible(s)&&fieldProbeStage>0)return BassHalf;''')
needle='''        finishFavoriteHandover(offset,out);''';assert s.count(needle)==1
s=s.replace(needle,'''        fieldProbeCommit(time,p,s,offset,out);
'''+needle)
p.write_text(s)
source=(here.parent/'grid-response-audit/probe.cpp').read_text()
preamble='''#include <array>
namespace stromscore {inline int fieldExperiment=0,fieldProbeStage=0;inline bool fieldProbeObserved=false,fieldProbePending=false;inline std::array<float,3> fieldProbePoint{};}
'''
source=preamble+source
needle=''' Settings s;selectStyle(s,static_cast<ProfileId>(style));''';assert source.count(needle)==1
source=source.replace(needle,''' fieldExperiment=argc>8?std::atoi(argv[8]):0;
'''+needle)
# A deliberate offbeat input is needed to distinguish a deadline from a bar-aligned coincidence.
source=source.replace('if(q<8)return;','if(q<(sc==13?8.375:8))return;')
source=source.replace('x=y=sc==4?.1f:sc==5?.05f:.2f;','x=y=sc==4?.1f:(sc==5||sc==13)?.05f:.2f;')
source=source.replace('s.key=2;s.seed=seed;', 's.key=argc>9?std::atoi(argv[9]):2;s.seed=seed;')
source=source.replace('auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();int total=', '''const int protect=argc>10?std::atoi(argv[10]):0;
 if(protect==1)s.padPattern=PadHeld;if(protect==2)s.bassPattern=BassHeld;if(protect==3)s.harmonyLock=true;
 if(protect==4){s.rangeOn[0]=true;s.rangeLo[0]=60;s.rangeHi[0]=78;}
 if(protect==5)s.density=.5f;
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();int total=''')
source=source.replace("g.cur=saved;", '''std::cout<<"L,"<<sample<<','<<int(g.W().id)<<','<<g.layerGroup;for(auto& u:g.layerUses)std::cout<<','<<(u.source?u.source->id:0);for(auto& u:g.sequences)std::cout<<','<<(u.source?u.source->id:0);std::cout<<'\\n';g.cur=saved;''')
(work/'probe.cpp').write_text(source)
subprocess.run(['/usr/bin/c++','-std=c++17','-O2','-I'+str(work/'headers'),str(work/'probe.cpp'),'-o',str(work/'probe')],check=True)
record={'head':subprocess.check_output(['git','rev-parse','HEAD'],cwd=repo,text=True).strip(),'Source':subprocess.check_output(['git','rev-parse','HEAD:Source'],cwd=repo,text=True).strip(),'data':subprocess.check_output(['git','rev-parse','HEAD:data'],cwd=repo,text=True).strip(),'members_sha256':hashlib.sha256((here/'experiment_members.inc').read_bytes()).hexdigest(),'scope':'offline experimental copied headers only; no runtime morph parameter'}
(work/'provenance.json').write_text(json.dumps(record,indent=2)+'\n');print(work/'probe')
