// Targeted long-run neutrality evidence, production Generator only.
#include "ScoreEngine.h"
#include <memory>
#include <iostream>
#include <cstdlib>
using namespace stromscore;
int main(int argc,char** argv){
 if(argc!=2)return 2;Settings s;selectStyle(s,static_cast<composition::ProfileId>(std::atoi(argv[1])));
 s.x=.4f;s.y=.78f;s.z=.65f;s.seed=0;s.automaticDevelopment=true;s.scene=false;s.sceneBars=0;s.melody=false;s.dynamics=true;
 auto g=std::make_unique<Generator>();g->reset();auto out=std::make_unique<EventList>();
 constexpr int total=128*115200;
 auto collect=[&](int at){if(out->overflow)std::exit(3);for(int i=0;i<out->size;++i){const auto& e=out->events[i];
  std::cout<<at+e.offset<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<','<<int(e.type)<<'\n';}};
 for(int at=0;at<total;at+=480){out->clear();g->process({true,at/28800.,100,48000},s,480,*out);collect(at);}
 out->clear();g->process({false,total/28800.,100,48000},s,480,*out);collect(total);
}
