#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <vector>
#include <tuple>
#include <iostream>
using namespace stromscore;
using namespace stromscore::musicaltime;
struct NoteRow {int64_t sample;int output,note,velocity;};
static Settings auditSettings(int profile,float x,float y,float z){Settings s;selectStyle(s,static_cast<composition::ProfileId>(profile));s.key=2;s.seed=23;s.x=x;s.y=y;s.z=z;s.automaticDevelopment=true;s.inertia=true;s.scene=false;s.melody=s.melodyMotif=s.motif=true;s.dynamics=true;s.ccRange=true;s.stichFixed=true;s.colours=true;for(auto& b:s.colourEnabled)b=true;for(int k=0;k<2;++k)for(int c=0;c<16;++c){s.ccLo[k][c]=60;s.ccHi[k][c]=127;}for(auto& c:s.articulations){c.automatic=true;for(int n=0;n<7;++n)c.keys[n]=n;}return s;}
static std::vector<NoteRow> run(Settings s,int quarters=8,int block=256){auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();std::vector<NoteRow> rows;int ledger[16][128]{};
 auto add=[&](int64_t at){CHECK(!out->overflow);for(int i=0;i<out->size;++i){const auto& e=out->events[i];if(e.type)continue;int& n=ledger[e.channel-1][e.note];if(e.velocity){CHECK(!n);n=1;}else{CHECK(n);n=0;}rows.push_back({at+e.offset,e.out,e.note,e.velocity});}};
 int64_t total=int64_t(quarters)*28800;for(int64_t at=0;at<total;){int n=std::min<int64_t>({block,total-at,28800-at%28800});out->clear();{NoAllocations guard;g->process({true,at/28800.,100,48000},s,n,*out);}add(at);at+=n;}
 out->clear();g->process({false,double(quarters),100,48000},s,64,*out);add(total);for(auto& c:ledger)for(int n:c)CHECK(!n);return rows;
}
static void rissLong(){auto notes=run(auditSettings(1,.2f,.2f,1));int attacks=0,immediate=0,riss=0;for(auto r:notes){if(r.sample==0&&r.output==OutPadLong){attacks+=r.velocity>0;immediate+=r.velocity==0;}if(r.sample==0&&r.output==OutPadShort&&r.velocity>0)++riss;}CHECK(attacks>=3&&riss==3);CHECK(immediate==0);std::cout<<"A01 independent RISS preserves the already valid long Barry chord\n";}
static void rissGate(){auto notes=run(auditSettings(0,.8f,.6f,1));int attacks=0;for(auto r:notes)if(r.sample==57600&&r.output==OutPadShort&&r.velocity>0&&(r.note==86||r.note==87||r.note==99)){CHECK(r.velocity==(r.note==99?97:105));++attacks;int64_t end=-1;for(auto off:notes)if(off.sample>=r.sample&&off.output==r.output&&off.note==r.note&&off.velocity==0){end=off.sample;break;}CHECK(end==64800);}CHECK(attacks==3);std::cout<<"A02 complete RISS pitches/relative velocities/240-tick gates at simultaneous ordinary chord attack\n";}
int main(int argc,char** argv){const std::string mode=argc>1?argv[1]:"all";if(mode=="all"||mode=="riss-long")rissLong();if(mode=="all"||mode=="riss-gate")rissGate();}
