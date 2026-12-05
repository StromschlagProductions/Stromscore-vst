#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <map>
#include <set>
#include <tuple>
#include <vector>
using namespace stromscore;
using namespace stromscore::composition;
using namespace stromscore::musicaltime;
namespace stromscore {struct ExecutionTestAccess {
 static void signatures(){
  for(int style=0;style<8;++style){Settings s;selectStyle(s,static_cast<ProfileId>(style));auto w=wendungAt(s.genre,0,s.profile);
   for(auto color:{ChordColoration::flexible,ChordColoration::protectedColor}){w.coloration=color;CHECK(Generator::customHarmonyReferenceMatches(s.profile,w.id,Generator::developmentHarmonyContent(w,s)));}
   w.ch[0].root=(w.ch[0].root+1)%12;CHECK(!Generator::customHarmonyReferenceMatches(s.profile,w.id,Generator::developmentHarmonyContent(w,s)));
  }
 }
 static void reservations(Generator& g,Settings& s){
  g.cur=&s;g.on[kFlaeche]=true;CHECK(g.layerBinding(s));
  EventList release;g.allNotesOff(release,0);
  LayerFigure source;source.id=81001;source.reference="short-pad reservation test";source.period=4*quarter;source.count=1;
  source.attacks[0]={2*quarter,quarter,60,80,PitchReference::fixed,{}};
  auto& use=g.layerUses[OutPadShort];use.source=&source;use.origin={};
  CHECK(!g.layerReservesShortPad({},quarter,s));
  CHECK(g.layerReservesShortPad(quarter,2*quarter+Tick{1},s));
  CHECK(g.layerReservesShortPad(2*quarter,3*quarter,s));
  CHECK(!g.layerReservesShortPad(3*quarter,4*quarter,s));
  CHECK(g.layerReservesShortPad(6*quarter,7*quarter,s));
  // One gate longer than a period also reserves its actual overlapping tail.
  source.attacks[0].duration=6*quarter;CHECK(g.layerReservesShortPad(7*quarter,8*quarter,s));
  use={};CHECK(!g.layerReservesShortPad({},quarter,s));
 }
 static auto position(const Generator& g){return std::tuple{g.W().id,g.curChord,g.curRoot,g.curType};}
};}
using Row=std::tuple<int64_t,int,int,int,int,int>;
struct Result {std::vector<Row> events;std::set<std::tuple<WendungId,int,int,int>> harmonies;};
static Result render(int style,int block,float y,float z,bool moving=false,bool jumps=false,bool custom=false,bool hold=false,int key=2){
 Settings s;selectStyle(s,static_cast<ProfileId>(style));s.automaticDevelopment=true;s.scene=false;s.sceneBars=0;s.melody=true;s.motif=s.melodyMotif=true;s.density=1;s.x=.2f;s.y=y;s.z=z;s.key=key;
 s.harmonyLock=hold;
 if(custom){s.custom=true;for(auto& c:s.customChords)c.bars=0;s.customChords[0]={0,Min,2};s.customChords[1]={5,Min,2};s.customChords[2]={8,Maj,4};}
 auto g=std::make_unique<Generator>();auto es=std::make_unique<EventList>();Result result;std::map<std::pair<int,int>,int> ledger;
 constexpr int total=16*115200;
 auto collect=[&](int at){CHECK(!es->overflow);for(int i=0;i<es->size;++i){const auto& e=es->events[i];result.events.emplace_back(at+e.offset,e.type,e.channel,e.note,e.velocity,e.out);
  if(!e.type){auto& balance=ledger[{e.channel,e.note}];if(e.velocity)CHECK(++balance==1);else CHECK(--balance==0);}}};
 for(int at=0;at<total;){const int control=at/7200*7200;const float phase=std::fmod(control/28800.f/8.f,2.f);
  if(moving)s.x=phase<1?phase:2-phase;
  const int count=std::min({block,total-at,7200-at%7200});double ppq=at/28800.;if(jumps&&at>=total/2)ppq-=8;
  es->clear();{NoAllocations cpp;NoCHeap heap;g->process({true,ppq,100,48000},s,count,*es);}collect(at);result.harmonies.insert(ExecutionTestAccess::position(*g));at+=count;
 }
 es->clear();g->process({false,64,100,48000},s,block,*es);collect(total);for(auto p:ledger)CHECK(!p.second);
 CHECK(!result.events.empty());return result;
}
static void equal(const Result& a,const Result& b){CHECK(a.harmonies==b.harmonies);CHECK(a.events.size()==b.events.size());for(size_t i=0;i<a.events.size();++i){auto x=a.events[i],y=b.events[i];CHECK(std::abs(std::get<0>(x)-std::get<0>(y))<=1);std::get<0>(x)=std::get<0>(y)=0;CHECK(x==y);}}
int main(){
 NoDenormals denormals;ExecutionTestAccess::signatures();
 for(const auto& h:harmonyTemplates)CHECK(h.coloration==ChordColoration::flexible);
 for(int style=0;style<8;++style){
  CHECK(policyForProfile(static_cast<ProfileId>(style))->material.movementRetention==.5f);
  // Existing custom progression must move even at Y=0, without an exit threshold.
  for(float y:{0.f,.02f,.08f,.12f,.2f}){auto result=render(style,512,y,0,false,false,true);CHECK(result.harmonies.size()>=3);}
  for(float y:{0.f,.12f,.8f})for(float z:{0.f,.85f,1.f}){auto a=render(style,512,y,z,true);equal(a,render(style,127,y,z,true));}
  equal(render(style,127,.12f,1.f,true,true),render(style,1024,.12f,1.f,true,true));
  CHECK(render(style,512,0,0,true,false,true,true).harmonies==render(style,512,0,0,false,false,true,true).harmonies);
 }
 // Local held/voicing obligations are independent of global coloration.
 for(const auto& h:harmonyTemplates)for(int slot=0;slot<h.count;++slot){const auto& v=h.voicings[slot];for(int i=0;i<v.heldCount;++i){bool present=false;for(int j=0;j<v.count;++j)present|=v.notes[j]==v.held[i];CHECK(present);}}
 for(int key=0;key<12;++key)equal(render(2,127,.8f,1.f,false,false,false,false,key),render(2,1024,.8f,1.f,false,false,false,false,key));
 {Settings s;selectStyle(s,ProfileId::bernardHerrmann);s.x=.5f;s.y=.5f;s.z=1;Generator g;EventList e;g.process({true,0,100,48000},s,1,e);ExecutionTestAccess::reservations(g,s);}
 std::cout<<"Musical opening: eight styles, Y0-20, extreme unrest, exact gates, Hold, keys, jumps, allocations and block partitions passed\n";
}
