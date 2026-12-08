#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
using namespace stromscore;
namespace stromscore {struct ExecutionTestAccess {
 struct State {int id=0,family=0;musicaltime::Tick origin{};};
 static State state(const Generator& g,int output){const auto& u=g.layerUses[output];return u.source?State{u.source->id,composition::layerSourceFamily(*u.source),u.origin}:State{};}
};}
int main(){int transitions=0,twinnedAttacks=0;for(int seed:{1,7,23})for(auto xy:{std::pair<float,float>{.05f,.03f},{.82f,.10f},{.76f,.38f}}){
 Settings s;selectStyle(s,composition::ProfileId::americana);s.x=xy.first;s.y=xy.second;s.seed=seed;s.automaticDevelopment=true;s.change=ChangeBeat;s.z=0;
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();ExecutionTestAccess::State previous[6]{};int ledger[16][128]{};
 auto collect=[&](){for(int i=0;i<out->size;++i){const auto& e=out->events[i];if(e.type)continue;auto& n=ledger[e.channel-1][e.note];if(e.velocity){CHECK(!n);n=1;if(e.diagnosticSource>=121500&&e.diagnosticSource<122000)++twinnedAttacks;}else{CHECK(n);n=0;}}};
 for(int64_t at=0;at<20*28800;at+=64){const double q=at/28800.;s.z=q<5?0.f:q<10?.2f:q<15?.6f:0.f;out->clear();{NoAllocations guard;g->process({true,q,100,48000},s,64,*out);}CHECK(!out->overflow);collect();for(int o=0;o<6;++o){const auto now=ExecutionTestAccess::state(*g,o);const auto old=previous[o];if(old.id&&now.id&&old.id!=now.id&&old.family==now.family){CHECK(old.origin==now.origin);++transitions;}previous[o]=now;}}
 out->clear();g->process({false,20,100,48000},s,64,*out);collect();for(auto& channel:ledger)for(int note:channel)CHECK(!note);
 }CHECK(transitions>0&&twinnedAttacks>0);std::cout<<"Natural hot-UNRUHE original/twin/reversal: "<<transitions<<" same-family transitions preserve the exact cycle origin; "<<twinnedAttacks<<" actual prepared-twin MIDI attacks, allocation-free and balanced release\n";}
