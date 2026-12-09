#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <vector>
#include <tuple>
#include <set>
#include <iostream>
using namespace stromscore;
using namespace stromscore::composition;
namespace stromscore {struct ExecutionTestAccess {
 static int piano(const Generator& g){return g.pianoColour.cell?g.pianoColour.cell->id:0;}
 static int brass(const Generator& g){return g.brassColour.score?g.brassColour.score->id:0;}
 static void ownership(){
  Settings s;s.colours=true;s.colourEnabled[0]=true;s.key=0;
  auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();g->process({true,0,120,48000},s,64,*out);
  g->cur=&s;g->on[kPiano]=true;g->gain[kPiano]=1;g->nowTime={};g->beginDispatch(0);out->clear();
  g->noteOn(OutPiano,60,60,musicaltime::Tick{1920},0,*out);g->noteOn(OutPiano,60,50,musicaltime::Tick{240},0,*out);
  int ons=0;for(int n=0;n<out->size;++n)ons+=!out->events[n].type&&out->events[n].velocity>0;CHECK(ons==1);
  g->nowTime=musicaltime::Tick{240};g->beginDispatch(.25);out->clear();g->noteOn(OutPiano,60,55,musicaltime::Tick{480},0,*out);
  CHECK(out->size==2&&out->events[0].velocity==0&&out->events[1].velocity>0);
  bool held=false;for(int n=0;n<g->numActive;++n)if(g->active[n].out==OutPiano){CHECK(g->active[n].endTime==musicaltime::Tick{1920});held=true;}CHECK(held);g->cur=nullptr;
 }
};}
using Row=std::tuple<int64_t,int,int,int,int,int>;
struct Result {std::vector<Row> events;std::array<int,kNumOutputs> ons{};std::set<int> piano,brass;};
static Result render(Settings s,int block=128,int quarters=64,bool moving=false){
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();Result result;int ledger[16][128]{};
 auto add=[&](int64_t sample){for(int i=0;i<out->size;++i){const auto& e=out->events[i];result.events.emplace_back(sample+e.offset,e.type,e.channel,e.note,e.velocity,e.out);if(e.type)continue;
  CHECK(e.channel>=1&&e.channel<=16&&e.note<128);int& owned=ledger[e.channel-1][e.note];if(e.velocity){CHECK(!owned);owned=1;++result.ons[e.out];
   if(e.out>=OutPiano){const int r=kOutputRange[e.out];CHECK(!s.rangeOn[r]||(e.note>=s.rangeLo[r]&&e.note<=s.rangeHi[r]));}}
  else{CHECK(owned);owned=0;}}
 };
 const int64_t total=int64_t(quarters)*24000;
 for(int64_t at=0;at<total;){const int n=int(std::min<int64_t>({block,total-at,24000-at%24000}));const auto q=at/24000;
  if(moving){const auto phase=q%48;const float t=phase<24?phase/23.f:(47-phase)/23.f;s.x=t;s.y=.03f+.92f*t;}
  out->clear();{NoAllocations guard;g->process({true,double(at)/24000.,120,48000},s,n,*out);}CHECK(!out->overflow);add(at);
  if(auto id=ExecutionTestAccess::piano(*g))result.piano.insert(id);if(auto id=ExecutionTestAccess::brass(*g))result.brass.insert(id);at+=n;
 }
 out->clear();g->process({false,double(quarters),120,48000},s,64,*out);add(total);for(auto& channel:ledger)for(int held:channel)CHECK(!held);return result;
}
int main(){NoDenormals denormals;ExecutionTestAccess::ownership();
 for(const auto& cell:colours::pianoCells){CHECK(cell.period>musicaltime::Tick{}&&cell.count>0&&cell.count<=64);for(int i=0;i<cell.count;++i)CHECK(cell.attacks[i].at>=musicaltime::Tick{}&&cell.attacks[i].duration>musicaltime::Tick{});}
 std::set<int> heardPiano,heardBrass;
 for(int profile:{0,1,2,3,4,5,6,7,8,9,11}){
  Settings s;selectStyle(s,static_cast<ProfileId>(profile));s.key=0;s.seed=23;s.x=.3f;s.y=.5f;s.z=0;s.automaticDevelopment=true;
  const auto original=render(s,128,32,true);for(int i=0;i<4;++i){s.solo[kPiano+i]=true;s.octave[kPiano+i]=2;s.rangeOn[7+i]=true;s.rangeLo[7+i]=72;s.rangeHi[7+i]=73;}
  CHECK(render(s,128,32,true).events==original.events);
  for(int i=0;i<4;++i){s.solo[kPiano+i]=false;s.octave[kPiano+i]=0;s.rangeOn[7+i]=false;s.colourEnabled[i]=true;}s.colours=true;
  auto actual=render(s,64,96,true);CHECK(actual.events==render(s,511,96,true).events);
  for(int id:actual.piano)heardPiano.insert(id);for(int id:actual.brass)heardBrass.insert(id);
  int colours=0;for(int o=OutPiano;o<kNumOutputs;++o)colours+=actual.ons[o];std::cout<<"profile "<<profile<<" colour attacks "<<colours<<" piano "<<actual.ons[OutPiano]<<" horns "<<actual.ons[OutHorns]<<" trumpets "<<actual.ons[OutTrumpets]<<" low "<<actual.ons[OutLowBrass]<<'\n';
 }
 CHECK(!heardPiano.empty());CHECK(!heardBrass.empty());
 for(int key=0;key<12;++key){Settings s;selectStyle(s,ProfileId::americana);s.key=key;s.colours=true;for(bool& e:s.colourEnabled)e=true;s.x=.4f;s.y=.5f;s.seed=23;s.automaticDevelopment=true;render(s,128,32,true);}
 std::cout<<"OC ownership, original solo isolation, 11 natural style paths, no allocations, full note balance, blocks, 12 keys passed; piano cells "<<heardPiano.size()<<", brass contexts "<<heardBrass.size()<<'\n';
}
