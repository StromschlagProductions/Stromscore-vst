// Analysis only: disabled extra controls changing during an otherwise identical performance.
#include "ScoreEngine.h"
#include <memory>
#include <iostream>
#include <cmath>
int main(int argc,char** argv){using namespace stromscore;const bool noisy=argc>1&&std::atoi(argv[1]);
 for(int style:{0,1,2,3,4,5,6,7,8,9,11})for(int path:{0,1}){
  Settings s;selectStyle(s,static_cast<composition::ProfileId>(style));s.seed=23;s.key=2;s.scene=false;s.automaticDevelopment=true;s.inertia=true;s.dynamics=true;s.ccRange=true;s.melody=s.melodyMotif=s.motif=true;
  for(int k=0;k<2;++k)for(int c=0;c<16;++c){s.ccLo[k][c]=60;s.ccHi[k][c]=127;}
  auto g=std::make_unique<Generator>();auto events=std::make_unique<EventList>();const int64_t total=128*28800;
  auto emit=[&](int64_t sample){for(int i=0;i<events->size;++i){const auto& e=events->events[i];std::cout<<style<<','<<path<<','<<sample+e.offset<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}};
  for(int64_t at=0;at<total;at+=64){const double q=at/28800.;s.x=path?.5f+.49f*std::sin(q*.73):.5f;s.y=path?.5f+.49f*std::sin(q*.51):.7f;s.z=.85f;
#if __has_include("OutputLayout.h")
   s.colours=false;if(noisy){const int phase=int(at/32000)%2;for(int i=0;i<4;++i){s.colourEnabled[i]=phase;s.solo[6+i]=phase;s.channel[9+i]=1+i;s.octave[6+i]=phase?2:-2;}for(auto& c:s.articulations){c.automatic=bool(phase);c.leadMs=phase?500:0;c.preservesHeld=!phase;c.holdSwitch=bool(phase);for(int i=0;i<7;++i)c.keys[i]=i;}}
#endif
   events->clear();g->process({true,q,100,48000},s,64,*events);emit(at);
  }events->clear();g->process({false,128,100,48000},s,64,*events);emit(total);
 }
}
