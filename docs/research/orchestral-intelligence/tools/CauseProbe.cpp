// Generator ablation experiments only, on a private copied header fixture.
// Primary evidence remains the unmodified actual processor recordings.
#include <cstdio>
#include <execinfo.h>
#include "ScoreEngine.h"
#include <iostream>
#include <memory>
int main(int argc,char** argv){using namespace stromscore;const int style=std::atoi(argv[1]);Settings s;selectStyle(s,static_cast<composition::ProfileId>(style));s.scene=false;s.automaticDevelopment=true;s.variety=.5f;s.key=2;s.seed=23;s.x=style==1?.2f:.8f;s.y=style==1?.2f:.6f;s.z=1;s.melody=s.melodyMotif=s.motif=true;s.colours=argc>3?std::atoi(argv[3]):true;for(auto& b:s.colourEnabled)b=true;s.musicalMorphing=argc>2?std::atoi(argv[2]):true;
 auto g=std::make_unique<Generator>();auto list=std::make_unique<EventList>();std::cout<<"sample,type,output,channel,note,velocity\n";
 for(int at=0;at<32*28800;at+=256){const int n=std::min(256,32*28800-at);list->clear();g->process({true,at/28800.,100,48000},s,n,*list);for(int i=0;i<list->size;++i){const auto& e=list->events[i];if(e.type==0)std::cout<<at+e.offset<<','<<int(e.type)<<','<<int(e.out)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<'\n';}}
 list->clear();g->process({false,32,100,48000},s,64,*list);for(int i=0;i<list->size;++i){const auto& e=list->events[i];if(e.type==0)std::cout<<32*28800<<','<<int(e.type)<<','<<int(e.out)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<'\n';}
}
