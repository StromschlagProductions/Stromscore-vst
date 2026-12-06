#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <iostream>
using namespace stromscore;
int main(){NoDenormals denormals;Settings s;s.custom=true;s.seed=23;s.key=2;s.automaticDevelopment=true;s.inertia=false;s.x=.3f;s.y=.2f;s.z=0;for(auto& chord:s.customChords)chord.bars=0;s.customChords[0]={2,Min,8};s.padPattern=PadHeld;
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();int last[9];std::fill(std::begin(last),std::end(last),-1);
 for(int at=0;at<20*28800;){int n=std::min({512,20*28800-at,3600-at%3600});const double q=at/28800.;s.y=q>=8.375&&q<16.375?.95f:.2f;s.padPattern=q>=8.375&&q<16.375?PadPulse:PadHeld;out->clear();{NoAllocations guard;g->process({true,q,100,48000},s,n,*out);}for(int i=0;i<out->size;++i){auto e=out->events[i];if(!e.type&&e.velocity)last[e.out]=at+e.offset;}at+=n;}
 const auto f=g->captureCustomIdentity(s);CHECK(f.valid());CHECK(last[OutBassLong]>last[OutBassShort]&&last[OutBassShort]>=0);CHECK(last[OutPadLong]>last[OutPadShort]&&last[OutPadShort]>=0);
 std::cout<<"actual latest LF="<<last[0]/28800.<<" KF="<<last[1]/28800.<<" LB="<<last[2]/28800.<<" KB="<<last[3]/28800.<<" remembered pad="<<f.idea.pad<<" bass="<<f.idea.bass<<std::endl;
 CHECK(f.idea.pad==PadHeld);CHECK(f.idea.bass==BassHeld);CHECK(f.id==composition::customIdentityHash(f));
}
