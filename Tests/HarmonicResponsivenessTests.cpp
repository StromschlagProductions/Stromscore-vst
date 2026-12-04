#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <map>
#include <tuple>
#include <vector>
using namespace stromscore;
using namespace stromscore::composition;
using namespace stromscore::musicaltime;

namespace stromscore {struct ExecutionTestAccess {
 inline static int sameCases=0;
 static Tick origin(const Generator& g){return g.wendungTime;}
 static bool sameSelection(Generator& g,const Settings& s,Tick time){
  if(!g.hasWendung())return false;
  const auto* saved=g.cur;g.cur=&s;const auto p=g.locate(time);
  const bool eligible=!g.still&&time!=p.phraseStartTime&&g.isChangePoint(p,s)
   &&Generator::weight(g.W(),s)<g.movementRetention(s)*Generator::bestWeight(s)
   &&g.interpretationPick(s,p.k*7+3)==g.current;
  if(eligible){auto copy=std::make_unique<Generator>(g);copy->cur=&s;const auto before=g.wendungTime;const int old=g.current;
   {NoAllocations guard;CHECK(!copy->maybeSwitch(time,p,s));}
   CHECK(copy->current==old&&copy->wendungTime==before);++sameCases;
  }g.cur=saved;return eligible;
 }
 static HarmonicEntrance entry(const Wendung& previous,const Wendung& next,Tick at,const Settings& s){
  auto g=std::make_unique<Generator>();g->cur=&s;g->current=kCustomWendung;g->custom=previous;
  g->meter=Meter::from(s.meterNum,s.meterDen);g->phraseBars=8;g->chordBase=0;
  return g->harmonicEntranceOffset(at,g->locate(at-Tick{1}),next,s);
 }
};}

static void musicalEntries(){
 Settings s;s.y=.4f;s.z=.2f;Wendung a{},b{};a.n=b.n=3;
 a.ch[0]={0,Min,2};a.ch[1]={8,Maj,2};a.ch[2]={5,Min,4};
 b.ch[0]={0,Maj,1};b.ch[1]={10,Maj,3};b.ch[2]={5,Maj,4};
 // A spent tonic field can lead to the target's own contrasting successor.
 // Neither the old slot number nor an arbitrary target index is copied.
 CHECK(ExecutionTestAccess::entry(a,b,4*quarter,s).elapsed==4*quarter);
 b.ch[0].root=7;CHECK(ExecutionTestAccess::entry(a,b,4*quarter,s).elapsed==Tick{});
 b.ch[0].root=0;b.ch[0].bass=7;CHECK(ExecutionTestAccess::entry(a,b,4*quarter,s).elapsed==Tick{});
 b.ch[0].bass=-1;
 // The shared field can be an interior pivot of the new sequence. The new
 // source's matching index is selected from harmony, never the old index.
 a.ch[1]={8,Maj,2};b.ch[1]={5,Min,1};b.ch[2]={8,Maj,6};
 const auto pivot=ExecutionTestAccess::entry(a,b,10*quarter,s);
 CHECK(pivot.first==2&&pivot.elapsed==2*quarter);
 b.ch[1]={10,Maj,3};b.ch[2]={5,Maj,4};

 for(int n:{3,5,7}){s.meterNum=n;s.meterDen=8;const auto bar=barLength(n,8);
  CHECK(ExecutionTestAccess::entry(a,b,bar,s).elapsed==bar);
 }
}
using Row=std::tuple<int64_t,int,int,int,int,int>;
static std::vector<Row> perform(int style,int block,int numerator=4,int denominator=4,float swing=0,int key=2,bool jumps=false){
 Settings s;selectStyle(s,static_cast<ProfileId>(style));s.seed=7;s.key=key;s.scene=false;s.sceneBars=0;
 s.melody=true;s.motif=s.melodyMotif=true;s.dynamics=true;s.automaticDevelopment=true;
 s.meterNum=numerator;s.meterDen=denominator;s.swing=swing;
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();std::vector<Row> rows;
 std::map<std::pair<int,int>,int> ledger;int same=0;
 const int64_t total=32*barLength(numerator,denominator).value*30;
 auto collect=[&](int64_t sample){CHECK(!out->overflow);
  for(int i=0;i<out->size;++i){const auto& e=out->events[i];rows.emplace_back(sample+e.offset,e.out,e.channel,e.note,e.velocity,e.type);
   if(!e.type){auto& balance=ledger[{e.channel,e.note}];if(e.velocity)CHECK(++balance==1);else CHECK(--balance==0);}
  }
 };
 for(int64_t at=0;at<total;){
  // Automation samples are identical for different host block partitions.
  const int64_t control=at/480*480;const double q=control/28800.;
  const auto phase=std::fmod(std::max(0.,q-17.5)/4.,2.);
  s.x=float(.1+.8*(phase<=1?phase:2-phase));s.y=.8f;s.z=.5f;
  const int n=int(std::min<int64_t>({block,total-at,480-at%480}));
  double destination=at/28800.;
  if(jumps){if(at>=total/2)destination-=total/4/28800.;if(at>=3*total/4)destination-=total/4/28800.;}
  out->clear();{NoAllocations cpp;NoCHeap heap;g->process({true,destination,100,48000},s,n,*out);}collect(at);
  // Inspect the next real metric deadline, without forcing a catalog entry.
  if(!jumps&&at%28800==0)same+=ExecutionTestAccess::sameSelection(*g,s,fromQuarters(destination));
  at+=n;
 }
 out->clear();g->process({false,total/28800.,100,48000},s,block,*out);collect(total);
 for(auto [note,count]:ledger)CHECK(count==0);
 CHECK(!rows.empty());return rows;
}
static void equal(const std::vector<Row>& a,const std::vector<Row>& b){
 CHECK(a.size()==b.size());
 for(size_t i=0;i<a.size();++i){auto x=a[i],y=b[i];CHECK(std::abs(std::get<0>(x)-std::get<0>(y))<=1);
  std::get<0>(x)=std::get<0>(y)=0;CHECK(x==y);
 }
}
static void autonomousAndRestart(){
 Settings s;selectStyle(s,ProfileId::johnBarry);s.x=.3f;s.y=.8f;s.z=.5f;s.scene=false;s.automaticDevelopment=true;
 auto g=std::make_unique<Generator>();EventList e;
 for(int at=0;at<16*115200;at+=480){e.clear();g->process({true,at/28800.,100,48000},s,480,e);}
 CHECK(ExecutionTestAccess::origin(*g)>=32*quarter);
 g->reset();e.clear();g->process({true,0,100,48000},s,480,e);CHECK(ExecutionTestAccess::origin(*g)==Tick{});
}
int main(){
 NoDenormals denormals;musicalEntries();autonomousAndRestart();
 for(int style=0;style<8;++style){const auto baseline=perform(style,480);equal(baseline,perform(style,127));equal(baseline,perform(style,1024));}
 for(int style:{1,3}){
  for(int key=0;key<12;++key)equal(perform(style,127,4,4,.4f,key),perform(style,1024,4,4,.4f,key));
  for(int n:{3,5,7})equal(perform(style,127,n,8,.4f),perform(style,1024,n,8,.4f));
  equal(perform(style,127,4,4,0,2,true),perform(style,1024,4,4,0,2,true));
 }
 CHECK(ExecutionTestAccess::sameCases>0);
 puts("Harmonic responsiveness: musical entries, autonomous/restart, eight styles, twelve keys, odd meters, swing, seek/loop, balanced ownership, allocation-free blocks and partition invariance passed");
}
