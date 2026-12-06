#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <vector>
#include <tuple>
#include <string>
#include <fstream>
using namespace stromscore;
using Row=std::tuple<int,int,int,int,int>;
static std::vector<Row> run(int profile,int block,int key=2,float swing=0,bool manual=false,bool follow=true){
 Settings s;selectStyle(s,composition::ProfileId(profile));s.seed=23;s.key=key;s.automaticDevelopment=true;s.inertia=true;s.change=ChangeBeat;s.z=0;s.x=.5f;s.y=.85f;s.mute[kGegenstimme]=true;s.swing=swing;
 s.follow[kBass]=s.follow[kFlaeche]=follow;
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();std::vector<Row> rows;int ledger[16][128]{};
 auto collect=[&](int at){CHECK(!out->overflow);for(int i=0;i<out->size;++i){auto e=out->events[i];if(e.type)continue;int& n=ledger[e.channel-1][e.note];if(e.velocity){CHECK(!n);n=1;}else{CHECK(n);n=0;}rows.emplace_back(at+e.offset,e.out,e.channel,e.note,e.velocity);}};
 for(int at=0;at<48*28800;){int n=std::min({block,48*28800-at,3600-at%3600});const double q=at/28800.,control=std::floor(q*8)/8.;s.y=q<8?.85f:q<24?.85f-.75f*float((control-8)/16):.1f;
  if(manual){const bool shortPart=q<9.375||q>=25.375;s.bassPattern=shortPart?BassEighth:BassHeld;s.padPattern=shortPart?PadPulse:PadHeld;}
  out->clear();{NoAllocations guard;g->process({true,q,100,48000},s,n,*out);}collect(at);at+=n;
 }
 out->clear();g->process({false,48,100,48000},s,64,*out);collect(48*28800);for(auto& channel:ledger)for(int n:channel)CHECK(!n);return rows;
}
int main(int argc,char** argv){NoDenormals denormals;
 if(argc==3&&std::string(argv[1])=="dump"){auto rows=run(4,128);std::ofstream f(argv[2]);for(auto r:rows){auto [t,o,c,n,v]=r;f<<t<<','<<o<<','<<c<<','<<n<<','<<v<<'\n';}return 0;}
 // Actual automatic Morricone field path, no forced ID. The former last short
 // bass off at q9.5 was followed by silence through q14. Held return is due q10.
 for(int key=0;key<12;++key){auto rows=run(4,128,key);bool entry=false;
  for(auto [t,o,c,n,v]:rows)if(t==10*28800&&o==OutBassLong&&v){CHECK(n%12==(key+8)%12);entry=true;}CHECK(entry);
 }
 for(int style=0;style<8;++style)for(bool manual:{false,true})for(bool follow:{false,true})for(float swing:{0.f,.6f}){
  auto a=run(style,128,2,swing,manual,follow),b=run(style,1024,2,swing,manual,follow);CHECK(a==b);
  if(manual){for(int output:{OutPadLong,OutBassLong}){bool entered=false;for(auto [t,o,c,n,v]:a)entered|=o==output&&v&&t>=int(9.375*28800)&&t<=10*28800;CHECK(entered);}}
 }
 std::cout<<"Carrier handover: actual automatic Morricone return q10, twelve keys; eight profiles, both directions, pad/bass, manual/Auto, follow, swing, blocks, physical ledger and no allocation passed\n";
}
