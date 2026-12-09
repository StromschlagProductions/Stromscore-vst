#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <vector>
#include <map>
#include <iostream>
using namespace stromscore;
struct Row{int64_t sample;int output,note,velocity;};
static Settings fixture(int profile,float x,float y,float z){Settings s;selectStyle(s,static_cast<composition::ProfileId>(profile));s.key=2;s.seed=23;s.x=x;s.y=y;s.z=z;s.automaticDevelopment=true;s.inertia=true;s.scene=false;s.melody=s.melodyMotif=s.motif=true;s.dynamics=true;s.ccRange=true;s.stichFixed=true;for(int k=0;k<2;++k)for(int c=0;c<16;++c){s.ccLo[k][c]=60;s.ccHi[k][c]=127;}return s;}
static std::vector<Row> run(Settings s,int quarters=8,int block=256){auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();std::vector<Row> rows;int ledger[16][128]{};
 auto add=[&](int64_t at){CHECK(!out->overflow);for(int i=0;i<out->size;++i){const auto&e=out->events[i];if(e.type)continue;int& n=ledger[e.channel-1][e.note];if(e.velocity){CHECK(!n);n=1;}else{CHECK(n);n=0;}rows.push_back({at+e.offset,e.out,e.note,e.velocity});}};
 const int64_t total=int64_t(quarters)*28800;for(int64_t at=0;at<total;){const int n=int(std::min<int64_t>({block,total-at,28800-at%28800}));out->clear();{NoAllocations guard;g->process({true,at/28800.,100,48000},s,n,*out);}add(at);at+=n;}
 out->clear();g->process({false,double(quarters),100,48000},s,64,*out);add(total);for(auto&c:ledger)for(int n:c)CHECK(!n);return rows;
}
static void rissLong(){for(int block:{64,128,256}){auto rows=run(fixture(1,.2f,.2f,1),8,block);int lf=0,riss=0,ended=0;for(auto r:rows)if(r.sample==0){if(r.output==OutPadLong){lf+=r.velocity>0;ended+=r.velocity==0;}if(r.output==OutPadShort&&r.velocity>0)++riss;}CHECK(lf>=3&&riss==3&&ended==0);}std::cout<<"A01 independent RISS retains the valid long Barry chord; 64/128/256 samples\n";}
namespace stromscore {struct ExecutionTestAccess {
 static void sharedRissKey(){Settings s;s.key=2;auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();g->process({true,0,100,48000},s,64,*out);g->allNotesOff(*out,0);out->clear();g->cur=&s;g->forceOn=true;g->beginDispatch(0);g->nowTime={};
  g->noteOn(OutPadShort,86,105,musicaltime::Tick{240},0,*out,false,false,true);g->noteOn(OutPadShort,86,78,musicaltime::Tick{720},0,*out);CHECK(out->size==1&&out->events[0].velocity==105);int claims=0;for(int n=0;n<g->numActive;++n)claims+=g->active[n].out==OutPadShort;CHECK(claims==2);
  out->clear();g->releaseAt(.25,0,*out);CHECK(out->size==0);g->releaseAt(.75,0,*out);CHECK(out->size==1&&out->events[0].velocity==0);g->cur=nullptr;
 }
};}
static void rissGate(){for(int block:{64,128,256}){auto rows=run(fixture(0,.8f,.6f,1),8,block);int attacks=0;for(auto r:rows)if(r.sample==57600&&r.output==OutPadShort&&r.velocity>0&&(r.note==86||r.note==87||r.note==99)){CHECK(r.velocity==(r.note==99?97:105));++attacks;int64_t end=-1;for(auto off:rows)if(off.sample>=r.sample&&off.output==r.output&&off.note==r.note&&off.velocity==0){end=off.sample;break;}CHECK(end==64800);}CHECK(attacks==3);}ExecutionTestAccess::sharedRissKey();std::cout<<"A02 independent physical RISS claims, exact 86/87/99, velocities105/105/97 and 240-tick gates; shared normal claim retained\n";}
int main(int argc,char**argv){static_assert(kNumLayers==6&&kNumOutputs==9);rissLong();rissGate();}
