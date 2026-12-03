// Actual engine regression/qualification probe; no forced catalog indices.
#include "ScoreEngine.h"
#include <memory>
#include <iostream>
#include <cstdlib>
using namespace stromscore;
int main(int argc,char** argv){
 Settings s;selectStyle(s,static_cast<composition::ProfileId>(argc>1?std::atoi(argv[1]):0));s.automaticDevelopment=true;
 const float extra=argc>2?float(std::atof(argv[2])):0;const bool custom=argc>3&&std::atoi(argv[3]);const int block=argc>4?std::atoi(argv[4]):512;s.key=argc>5?std::atoi(argv[5]):0;
 s.x=.45f;s.y=.78f;s.z=argc>6?float(std::atof(argv[6])):.65f;s.scene=false;s.swing=.4f;s.melody=true;s.dynamics=true;
 auto g=std::make_unique<Generator>();g->reset();Transport t;t.playing=true;t.bpm=120;EventList out;
 if(custom){for(int at=0;at<16*96000;at+=512){t.ppq=at/24000.;out.clear();g->process(t,s,512,out);}s.favorite=g->captureCustomIdentity(s);if(!s.favorite.valid())return 2;s.customField=true;g->reset();}
#ifdef CUSTOM13
 s.customUnrest=extra;
#endif
 for(int at=0;at<32*96000;){const int n=std::min(block,32*96000-at);t.ppq=at/24000.;out.clear();g->process(t,s,n,out);if(custom&&g->customMaterialInUse().id!=s.favorite.id)return 3;
  for(int i=0;i<out.size;++i){const auto& e=out.events[i];std::cout<<at+e.offset<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}at+=n;
 }
 t.playing=false;out.clear();g->process(t,s,block,out);for(int i=0;i<out.size;++i){const auto& e=out.events[i];std::cout<<32*96000+e.offset<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}
}
