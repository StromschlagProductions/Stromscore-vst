"""Extend the frozen query-state test with whole-field and CUSTOM trajectories."""
from pathlib import Path
import subprocess,sys
base=Path(sys.argv[1]);field=Path(sys.argv[2]).resolve();root=Path.cwd()
source=(root/'docs/development/4.0/realtime-regression/PlanningQueryTests.cpp').read_text().split('int main(){')[0]
source='#include <fstream>\n'+source+'''
int main(int argc,char** argv){NoDenormals denormals;
 std::array<composition::CustomIdentity,8> favorites{};std::ifstream input(argv[1],std::ios::binary);input.read(reinterpret_cast<char*>(favorites.data()),sizeof(favorites));CHECK(input.gcount()==sizeof(favorites));
 int contexts=0;for(int style=0;style<9;++style)for(int key:{0,11})for(float z:{0.f,.5f,1.f}){
  Settings s;selectStyle(s,composition::ProfileId(style%8));s.seed=23;s.key=key;s.z=z;s.melody=true;s.automaticDevelopment=true;s.swing=z==.5f?.37f:0.f;
  auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();
  for(int at=0;at<256*28800;at+=512){const auto q=at/28800.;s.x=.5f+.49f*std::sin(q*.73);s.y=.5f+.49f*std::sin(q*.51);
   if(style==8){s.customField=true;s.favorite=favorites[std::clamp(int(s.x*4)+4*int(s.y>=.5f),0,7)];}
   out->clear();{NoAllocations guard;g->process({true,q,100,48000},s,512,*out);}CHECK(!out->overflow);
   if((at/512)%128==0)ExecutionTestAccess::check(*g);
  }++contexts;
 }
 std::cout<<contexts<<" whole-field 64-bar contexts: repeated onset result and complete generator bytes unchanged, including CUSTOM and swing\\n";
}
'''
cpp=Path('/tmp/rtp2-query-stress.cpp');cpp.write_text(source);exe=Path('/tmp/rtp2-query-stress')
subprocess.run(['/usr/bin/c++','-std=c++17','-O3','-DNDEBUG','-I'+str(base/'execution-fixture'),'-I'+str(root/'Tests'),str(cpp),'-o',str(exe)],check=True)
result=subprocess.check_output([str(exe),str(field)],text=True)
(Path(__file__).parent/'results/QUERY_STRESS.log').write_text(result);print(result)
