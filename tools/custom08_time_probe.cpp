#include "ScoreEngine.h"
#include <memory>
#include <cstdio>
#include <cstdlib>
int main(int argc,char** argv){using namespace stromscore;const int block=argc>1?std::atoi(argv[1]):128;Settings s;s.automaticDevelopment=true;s.x=.4f;s.y=.78f;s.z=.65f;s.melody=true;auto g=std::make_unique<Generator>();auto e=std::make_unique<EventList>();const double spq=48000.*60/97;const int64_t total=static_cast<int64_t>(128*spq);
for(int64_t at=0;at<total;){int n=static_cast<int>(std::min<int64_t>({block,total-at,137-at%137}));e->clear();g->process({true,at/spq,97,48000},s,n,*e);for(int i=0;i<e->size;++i){const auto& m=e->events[i];printf("%lld,%d,%d,%d,%d,%d\n",(long long)(at+m.offset),m.out,m.channel,m.note,m.velocity,m.type);}at+=n;}}
