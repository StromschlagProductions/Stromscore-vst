#include "ScoreEngine.h"
#include <iostream>
#include <cstdlib>
#include <string>
#ifdef STROMSCORE_TRANSITION_OBSERVER
namespace stromscore {struct ExecutionTestAccess {
 static void plan(const Generator& g,int64_t sample){const auto& p=g.bassHandover.plan;
  if(p.previous.source||p.desired.source)std::cout<<"T,"<<sample<<','<<p.requested.value<<','<<p.at.value<<','<<(p.previous.source?p.previous.source->id:0)<<','<<(p.desired.source?p.desired.source->id:0)<<','<<p.desired.origin.value<<','<<p.desired.base<<','<<int(p.reason)<<','<<int(p.urgency)<<','<<p.pending<<'\n';}
};}
#endif
using namespace stromscore;
int main(int argc,char** argv){
 if(argc!=8)return 2;
 Settings s;selectStyle(s,static_cast<composition::ProfileId>(std::atoi(argv[1])));s.key=std::atoi(argv[2]);s.variation=std::atoi(argv[3]);s.variety=std::atof(argv[4]);
 const int path=std::atoi(argv[5]),bars=std::atoi(argv[6]);const bool trace=std::atoi(argv[7]);
 s.x=.45f;s.y=.65f;s.z=.45f;s.melody=true;s.motif=s.melodyMotif=true;
 Generator g;Transport t;t.playing=true;t.bpm=100;t.sampleRate=48000;EventList out;const int block=1920;const int64_t total=int64_t(bars)*115200;
 auto emit=[&](int64_t sample){if(out.overflow)std::abort();for(int i=0;i<out.size;++i){const auto& e=out.events[i];std::cout<<"N,"<<sample+e.offset<<','<<int(e.out)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.type)<<'\n';}};
 for(int64_t at=0;at<total;at+=block){const double bar=at/115200.;
  if(path==1){s.x=.3f;s.y=.12f+.78f*(.5f-.5f*std::cos(bar*.15));s.z=.1f+.8f*(.5f-.5f*std::cos(bar*.15));}
  if(path==2){const bool high=int(bar/4)%2;s.x=.3f;s.y=high?.9f:.18f;s.z=high?.85f:.1f;}
  if(path==3){s.x=.5+.45*std::sin(bar*.13);s.y=.65+.25*std::sin(bar*.11);s.z=.5+.45*std::cos(bar*.17);}
  t.ppq=at/28800.;out.clear();g.process(t,s,block,out);emit(at);
  if(trace){const auto& use=g.inspectSequences()[0];const auto* w=g.wendung()>=0?&wendungAt(s.genre,g.wendung(),s.profile):nullptr;
   std::cout<<"U,"<<at<<','<<(w?static_cast<unsigned>(w->id):0)<<','<<(use.source?use.source->id:0)<<','<<use.origin.value<<','<<(use.source?use.source->cycle().value:0)<<','<<use.base<<'\n';
#ifdef STROMSCORE_TRANSITION_OBSERVER
   ExecutionTestAccess::plan(g,at);
#endif
  }
 }
 t.playing=false;out.clear();g.process(t,s,block,out);emit(total);
}
