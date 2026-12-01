// Exact ordered engine events; builds against frozen 3.0 and current headers.
#include "ScoreEngine.h"
#include <iostream>
#include <cstdlib>
using namespace stromscore;
int main(int argc,char** argv){
 if(argc!=9)return 2;
 const int profile=std::atoi(argv[1]),genre=std::atoi(argv[2]),scenario=std::atoi(argv[3]),key=std::atoi(argv[4]),num=std::atoi(argv[5]),den=std::atoi(argv[6]),variation=std::atoi(argv[7]),block=std::atoi(argv[8]);
 Settings s;
#ifdef STROMSCORE_UNIFIED_STYLES
 selectStyle(s,genre==1?composition::ProfileId::popRock80s:static_cast<composition::ProfileId>(profile));
#else
 s.profile=static_cast<composition::ProfileId>(profile);s.genre=genre;s.policy=composition::policyForContext(s.profile,genre==0);
#endif
 s.key=key;s.meterNum=num;s.meterDen=den;s.variation=variation;s.variety=scenario%2?.1f:.7f;s.melody=true;s.motif=true;s.melodyMotif=true;s.dynamics=true;s.swing=scenario%3==0?.4f:0;s.x=.2f;s.y=.8f;s.z=.8f;
 if(scenario==4){s.custom=true;for(int i=0;i<kMaxChords;++i)s.customChords[i]={};s.customChords[0]={key,Min,3};s.customChords[1]={(key+5)%12,Maj,1};s.customChords[2]={(key+7)%12,Sus4,4};}
 Generator g;Transport t;t.playing=true;t.sampleRate=48000;t.bpm=100;EventList out;const double spq=28800.;const int64_t total=static_cast<int64_t>(16*num*4./den*spq);
 auto emit=[&](int64_t at){if(out.overflow)std::abort();for(int i=0;i<out.size;++i){const auto&e=out.events[i];std::cout<<at+e.offset<<','<<int(e.out)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.type)<<'\n';}};
 for(int64_t at=0;at<total;at+=block){const int n=static_cast<int>(std::min<int64_t>(block,total-at));double u=at/spq;
 if(scenario==1||scenario==2){const double speed=scenario==1?.09:.7;s.x=.5+.48*std::sin(u*speed);s.y=.6+.39*std::cos(u*speed*.8);s.z=.5+.48*std::sin(u*speed*.7);}else if(scenario==3){s.x=0;s.y=.05;s.z=0;}else if(scenario==5){s.x=.95;s.y=.95;s.z=.95;}
 t.ppq=u;if(scenario==6)t.ppq=std::fmod(u,16.);out.clear();g.process(t,s,n,out);emit(at);}
 t.playing=false;out.clear();g.process(t,s,block,out);emit(total);
}
