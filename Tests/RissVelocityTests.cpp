#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <map>
using namespace stromscore;
int main(){NoDenormals denormals;
 for(float z:{.75f,.8f,.82f,.9f,.95f,1.f}){
  Settings s;s.x=.3f;s.y=.2f;s.z=z;s.padPattern=PadHeld;s.solo[kFlaeche]=true;s.dynamics=true;s.ccExpression=11;
  auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();std::map<int,std::map<int,int>> hits;
  for(int at=0;at<40*24000;at+=512){out->clear();{NoAllocations guard;g->process({true,at/24000.,120,48000},s,512,*out);}for(int i=0;i<out->size;++i){const auto& e=out->events[i];if(!e.type&&e.velocity&&e.out==OutPadShort)hits[at+e.offset][e.note]=e.velocity;}}
  const int base=static_cast<int>(67+38*std::clamp((z-kRissStart)/(1.f-kRissStart),0.f,1.f));
  for(const auto& hit:hits){const auto& v=hit.second;const int n=v.begin()->first;CHECK(v.size()==2||v.size()==3);CHECK(v.at(n)==base||v.at(n)==base-10);CHECK(v.at(n+1)==v.at(n));if(v.size()==3)CHECK(v.at(n+13)==v.at(n)-8);}
  CHECK(z>=kRissStart||hits.empty());CHECK(z<=kRissStart||!hits.empty());std::cout<<z<<" base="<<base<<" hits="<<hits.size()<<'\n';
 }
}
