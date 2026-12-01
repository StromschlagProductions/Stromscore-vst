#include <iostream>
#include "ScoreEngine.h"
#include <cstdlib>
using namespace stromscore;
int main(int argc,char**argv){if(argc!=7)return 2;Settings s;selectStyle(s,static_cast<composition::ProfileId>(std::atoi(argv[1])));s.variation=std::atoi(argv[2]);s.variety=std::atof(argv[3]);const int path=std::atoi(argv[4]),bars=std::atoi(argv[5]);const bool trace=std::atoi(argv[6]);s.key=2;s.x=.45f;s.y=.65f;s.z=.45f;s.melody=true;s.motif=s.melodyMotif=true;Transport t;t.playing=true;t.bpm=100;t.sampleRate=48000;Generator g;EventList out;uint64_t hash=1469598103934665603ull;const int block=1920;const int64_t total=int64_t(bars)*115200;
 for(int64_t at=0;at<total;at+=block){const double bar=at/115200.;
 if(path==1){s.x=.3f;s.y=.12f+.78f*(.5f-.5f*std::cos(bar*.15));s.z=.1f+.8f*(.5f-.5f*std::cos(bar*.15));}
 if(path==2){const bool high=int(bar/4)%2;s.x=.3f;s.y=high?.9f:.18f;s.z=high?.85f:.1f;}
 if(path==4)s.variation=1+(int(bar/8)%2);
 if(path==3){s.x=.5+.45*std::sin(bar*.13);s.y=.65+.25*std::sin(bar*.11);s.z=.5+.45*std::cos(bar*.17);}
 t.ppq=at/28800.;out.clear();g.process(t,s,block,out);if(out.overflow)return 3;
 for(int i=0;i<out.size;++i){const auto&e=out.events[i];for(int64_t n:{at+e.offset,int64_t(e.out),int64_t(e.channel),int64_t(e.note),int64_t(e.velocity),int64_t(e.type)}){hash^=n;hash*=1099511628211ull;}if(trace)std::cout<<"N,"<<at+e.offset<<','<<int(e.out)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.type)<<'\n';}
#ifdef STROMSCORE_AUDIT_OBSERVER
 if(trace||at%115200==0){std::cout<<"D,"<<at<<','<<s.x<<','<<s.y<<','<<s.z<<',';g.audit(std::cout);}
#endif
 }t.playing=false;out.clear();g.process(t,s,block,out);if(trace)for(int i=0;i<out.size;++i){const auto&e=out.events[i];std::cout<<"N,"<<total+e.offset<<','<<int(e.out)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.type)<<'\n';}std::cout<<"H,"<<hash<<'\n';}
