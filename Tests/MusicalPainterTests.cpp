#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <vector>
#include <map>
#include <iostream>
using namespace stromscore;
struct Row{int64_t sample;int output,note,velocity;};
static Settings fixture(int profile,float x,float y,float z){Settings s;selectStyle(s,static_cast<composition::ProfileId>(profile));s.key=2;s.seed=23;s.x=x;s.y=y;s.z=z;s.automaticDevelopment=true;s.inertia=true;s.scene=false;s.melody=s.melodyMotif=s.motif=true;s.dynamics=true;s.ccRange=true;s.stichFixed=true;for(int k=0;k<2;++k)for(int c=0;c<16;++c){s.ccLo[k][c]=60;s.ccHi[k][c]=127;}return s;}
struct Section{double duration,start;int hold=-1;};
static std::vector<Row> run(Settings s,int quarters=8,int block=256,int path=0,std::vector<Section> parts={}){auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();std::vector<Row> rows;int ledger[16][128]{};
 auto add=[&](int64_t at){CHECK(!out->overflow);for(int i=0;i<out->size;++i){const auto&e=out->events[i];if(e.type)continue;int& n=ledger[e.channel-1][e.note];if(e.velocity){CHECK(!n);n=1;}else{CHECK(n);n=0;}rows.push_back({at+e.offset,e.out,e.note,e.velocity});}};
 if(parts.empty())parts.push_back({double(quarters),0});int64_t elapsed=0;double global=0,last=0;
 for(const auto& section:parts){if(section.hold>=0)s.harmonyLock=section.hold;const int64_t total=int64_t(section.duration*28800);for(int64_t at=0;at<total;){const int n=int(std::min<int64_t>({block,total-at,28800-at%28800}));const double q=global+at/28800.;
  if(path==5){s.x=.02f+.96f*(1-std::abs(2*float(q/quarters)-1));s.y=.35f;}if(path==7)s.x=s.y=.02f+.96f*(1-std::abs(2*float(q/quarters)-1));
  if(path==9){s.x=.5f+.49f*std::sin(q*.73);s.y=.5f+.49f*std::sin(q*.51);}
  if(path==8){const float pts[][2]={{0,0},{.9f,.9f},{.1f,.8f},{.8f,.1f},{.2f,.2f},{.95f,.95f},{.5f,.5f},{0,0}};const int k=int(q/4)%8;s.x=pts[k][0];s.y=pts[k][1];}
  out->clear();{NoAllocations guard;g->process({true,section.start+at/28800.,100,48000},s,n,*out);}add(elapsed+at);at+=n;}
  elapsed+=total;global+=section.duration;last=section.start+section.duration;
 }out->clear();g->process({false,last,100,48000},s,64,*out);add(elapsed);for(auto&c:ledger)for(int n:c)CHECK(!n);return rows;
}
static void rissLong(){for(int block:{64,128,256}){auto rows=run(fixture(1,.2f,.2f,1),8,block);int lf=0,riss=0,ended=0;for(auto r:rows)if(r.sample==0){if(r.output==OutPadLong){lf+=r.velocity>0;ended+=r.velocity==0;}if(r.output==OutPadShort&&r.velocity>0)++riss;}CHECK(lf>=3&&riss==3&&ended==0);}std::cout<<"A01 independent RISS retains the valid long Barry chord; 64/128/256 samples\n";}
namespace stromscore {struct ExecutionTestAccess {
 static void sharedRissKey(){Settings s;s.key=2;auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();g->process({true,0,100,48000},s,64,*out);g->allNotesOff(*out,0);out->clear();g->cur=&s;g->forceOn=true;g->beginDispatch(0);g->nowTime={};
  g->noteOn(OutPadShort,86,105,musicaltime::Tick{240},0,*out,false,false,true);g->noteOn(OutPadShort,86,78,musicaltime::Tick{720},0,*out);CHECK(out->size==1&&out->events[0].velocity==105);int claims=0;for(int n=0;n<g->numActive;++n)claims+=g->active[n].out==OutPadShort;CHECK(claims==2);
  out->clear();g->releaseAt(.25,0,*out);CHECK(out->size==0);g->releaseAt(.75,0,*out);CHECK(out->size==1&&out->events[0].velocity==0);g->cur=nullptr;
 }
};}
static void rissGate(){for(int block:{64,128,256}){auto rows=run(fixture(0,.8f,.6f,1),8,block);int attacks=0;for(auto r:rows)if(r.sample==57600&&r.output==OutPadShort&&r.velocity>0&&(r.note==86||r.note==87||r.note==99)){CHECK(r.velocity==(r.note==99?97:105));++attacks;int64_t end=-1;for(auto off:rows)if(off.sample>=r.sample&&off.output==r.output&&off.note==r.note&&off.velocity==0){end=off.sample;break;}CHECK(end==64800);}CHECK(attacks==3);}ExecutionTestAccess::sharedRissKey();std::cout<<"A02 independent physical RISS claims, exact 86/87/99, velocities105/105/97 and 240-tick gates; shared normal claim retained\n";}
static void positiveGates(const std::vector<Row>& rows,int output){std::map<int,int64_t> held;for(auto r:rows)if(r.output==output){if(r.velocity)held[r.note]=r.sample;else{CHECK(held.count(r.note));CHECK(r.sample>held[r.note]);held.erase(r.note);}}CHECK(held.empty());}
static void localCorrections(){
 auto barry=run(fixture(1,0,0,.1f),128,256,7);positiveGates(barry,OutBassLong);
 auto counter=fixture(0,0,0,.85f);counter.melody=false;counter.motif=false;auto line=run(counter,128,256,9);positiveGates(line,OutCounter);
 auto hermann=run(fixture(2,0,0,0),128,64,8,{{24,0},{16,48,1},{16,8},{16,8},{16,24,0}});positiveGates(hermann,OutBassLong);
 auto goldsmith=run(fixture(6,0,0,0),128,256,9);uint64_t hash=14695981039346656037ull;for(auto r:goldsmith)if(r.output==OutPadLong)for(uint64_t n:{uint64_t(r.sample),uint64_t(r.velocity?144:128),uint64_t(r.note),uint64_t(r.velocity)})hash=(hash^n)*1099511628211ull;CHECK(hash==6898870309586024904ull);
 std::cout<<"A03: natural Barry pedal plus pulse, Neutral free-line breath and Herrmann known seek have positive gates; Goldsmith LF is exactly the 600748d golden stream\n";
}
int main(int argc,char**argv){static_assert(kNumLayers==6&&kNumOutputs==9);rissLong();rissGate();localCorrections();}
