#include "ScoreEngine.h"
#include <iostream>
#include <cstdlib>
using namespace stromscore;
int main(int argc,char**argv){if(argc!=2)return 2;const int profile=std::atoi(argv[1]);Settings s;s.key=2;s.x=.4f;s.y=.8f;s.z=.65f;s.variation=3;s.variety=.1f;s.melody=s.motif=s.melodyMotif=true;s.dynamics=true;Generator g;Transport t;t.playing=true;t.sampleRate=48000;t.bpm=100;EventList out;const int64_t boundary=8*4*28800,total=4*boundary;
 auto emit=[&](int64_t at){if(out.overflow)std::abort();for(int i=0;i<out.size;++i){const auto&e=out.events[i];std::cout<<at+e.offset<<','<<int(e.out)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.type)<<'\n';}};
 for(int64_t at=0;at<total;at+=512){const bool pop=(at/boundary)%2;
#ifdef STROMSCORE_UNIFIED_STYLES
 selectStyle(s,pop?composition::ProfileId::popRock80s:static_cast<composition::ProfileId>(profile));
#else
 s.profile=static_cast<composition::ProfileId>(profile);s.genre=pop?GenrePopRock:GenreScore;s.policy=composition::policyForContext(s.profile,!pop);
#endif
 t.ppq=at/28800.;out.clear();g.process(t,s,512,out);emit(at);}
 t.playing=false;out.clear();g.process(t,s,512,out);emit(total);
}
