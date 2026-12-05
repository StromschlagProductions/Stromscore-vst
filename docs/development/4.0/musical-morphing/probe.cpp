#include <array>
#include <iostream>
#include <iomanip>
#include <memory>
#include <cstdlib>
namespace stromscore {inline int studyMode=0,studyContract=1;}
#include "ScoreEngine.h"
using namespace stromscore;using namespace stromscore::composition;using namespace stromscore::musicaltime;
namespace stromscore {struct ExecutionTestAccess {
 static Tick deadline(Tick at,const Settings& s){return Generator::changeDeadline(at,s);}
 static const Wendung& source(Generator& g,int id){return g.studySource(id);}
 static void state(Generator& g,const Settings& s,int sample){if(!g.hasWendung())return;const auto* saved=g.cur;g.cur=&s;
  const auto p=g.locate(fromQuarters(sample/28800.)-Tick{1});std::cout<<"S,"<<sample<<','<<s.x<<','<<s.y<<','<<s.z<<','<<g.studyT<<','<<p.chordIdx<<','<<g.curRoot<<','<<g.curType<<','<<g.chordMask<<','<<g.wendungTime.value<<','<<g.sceneTime.value<<','<<g.studyBassOrigin.value<<','<<g.studyBass;
  for(bool on:g.on)std::cout<<','<<on;std::cout<<'\n';g.cur=saved;}
};}
static float amount(int route,double q){
 if(route==0)return 0;
 if(route==1)return std::clamp(float((q-8)/56),0.f,1.f);
 if(route==2){float f=float(std::fmod(std::max(0.,q-8),64.)/32.);return f<=1?f:2-f;}
 if(route==3){if(q<8.375)return 0;if(q<20.375)return 1;if(q<32.375)return 0;return 1;}
 if(route==4){if(q<8.375)return 0;if(q<9.375)return .75f;if(q<10.375)return .1f;if(q<11.375)return .9f;return .25f;}
 if(route==5)return q<8.375?0:.5f;
 return 0;
}
int main(int argc,char** argv){if(argc<5)return 2;std::cout<<std::setprecision(9);studyMode=std::atoi(argv[1]);studyContract=std::atoi(argv[2]);int route=std::atoi(argv[3]),bars=std::atoi(argv[4]);int block=argc>5?std::atoi(argv[5]):3600,key=argc>6?std::atoi(argv[6]):2,grid=argc>7?std::atoi(argv[7]):0;
 Settings s;selectStyle(s,ProfileId::johnBarry);s.automaticDevelopment=true;s.key=key;s.seed=23;s.density=1;s.change=grid;s.scene=false;s.sceneBars=0;s.drive=false;s.harmonyLock=false;s.inertia=false;
 s.melody=false;s.mute[kGegenstimme]=true;s.dynamics=true;s.ccRange=true;
 for(int k=0;k<2;++k)for(int ch=0;ch<16;++ch){s.ccLo[k][ch]=60;s.ccHi[k][ch]=127;}
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();const auto a=ExecutionTestAccess::source(*g,studyContract==1?30001:studyContract==2?30002:30010),b=ExecutionTestAccess::source(*g,studyContract==1?30002:studyContract==2?30007:30026);
 std::array<float,3> committed{{a.x,a.y,a.z}},pending=committed;Tick deadline{INT64_MAX};int total=bars*115200;
 for(int at=0;at<total;){int n=std::min({block,total-at,3600-at%3600});const auto tick=fromQuarters(at/28800.);float t=amount(route,(at/3600*3600)/28800.);std::array<float,3> p{{a.x+(b.x-a.x)*t,a.y+(b.y-a.y)*t,a.z+(b.z-a.z)*t}};
  if(p!=pending){pending=p;if(deadline.value==INT64_MAX)deadline=ExecutionTestAccess::deadline(tick,s);std::cout<<"I,"<<at<<','<<t<<','<<deadline.value<<'\n';}
  // Existing change grid, no debounce and no accumulating smoothing delay.
  if(tick>=deadline){committed=pending;deadline=Tick{INT64_MAX};}
  s.x=committed[0];s.y=committed[1];s.z=committed[2];out->clear();g->process({true,at/28800.,100,48000},s,n,*out);if(out->overflow)return 4;
  for(int i=0;i<out->size;++i){const auto& e=out->events[i];std::cout<<"E,"<<at+e.offset<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}
  if((at+n)%7200==0)ExecutionTestAccess::state(*g,s,at+n);at+=n;
 }
 out->clear();g->process({false,bars*4.,100,48000},s,480,*out);for(int i=0;i<out->size;++i){const auto& e=out->events[i];std::cout<<"E,"<<total+e.offset<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}
}
