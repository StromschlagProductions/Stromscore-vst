#include "ScoreEngine.h"
#include "TestSupport.h"
#include "CustomSequenceFollowRegression.h"
#include <memory>
#include <vector>
#include <tuple>
#include <map>
using namespace stromscore;
using namespace stromscore::composition;
using namespace stromscore::musicaltime;
namespace stromscore {struct ExecutionTestAccess {
 static Tick deadline(Tick at,const Settings& s){return Generator::changeDeadline(at,s);}
 static bool earlierSequenceEntry(Generator& g,const Settings& s){
  auto& use=g.sequences[1];if(!use.source)return false;
  const auto* saved=g.cur;g.cur=&s;const auto cycle=use.source->cycle();
  // A pre-existing independent performer can have acquired its cell outside
  // the current scene. Test a validated nonzero phase/age, not a catalog index.
  for(auto delta:{cycle+Tick{120},cycle}){auto candidate=use;candidate.origin-=delta;
   const auto start=candidate.origin+cycle*((g.nowTime-candidate.origin)/cycle);
   if(g.sequenceFits(candidate,start,s,OutArp)){use=candidate;g.cur=saved;return true;}
  }g.cur=saved;return false;
 }
};}
using MidiRow=std::tuple<int64_t,int,int,int,int,int>;
static CustomIdentity capture(ProfileId profile,float x,float y,float z){
 auto g=std::make_unique<Generator>();Settings s;selectStyle(s,profile);s.x=x;s.y=y;s.z=z;s.seed=0;s.automaticDevelopment=true;s.scene=false;s.melody=false;s.dynamics=true;
 EventList events;
 for(int at=0;at<16*115200;at+=480){events.clear();{NoAllocations guard;g->process({true,at/28800.,100,48000},s,480,events);}CHECK(!events.overflow);}
 const auto result=g->captureCustomIdentity(s);CHECK(result.valid()&&result.id==customIdentityHash(result));return result;
}
struct Performance {std::vector<MidiRow> events;int heldPad=0;};
static void samePerformance(const Performance& a,const Performance& b){
 CHECK(a.events.size()==b.events.size());int64_t maximum=0;
 for(size_t i=0;i<a.events.size();++i){auto x=a.events[i],y=b.events[i];maximum=std::max(maximum,std::abs(std::get<0>(x)-std::get<0>(y)));
  std::get<0>(x)=std::get<0>(y)=0;CHECK(x==y);
 }CHECK(maximum<=1); // Existing fractional-swing/sample rounding, not musical tolerance.
}
static Performance perform(const CustomIdentity& a,const CustomIdentity& b,int grid,int block,int key=0,int numerator=4,int denominator=4,float swing=0,int controls=0){
 Settings s;s.customField=true;s.favorite=a;s.seed=0;s.scene=false;s.z=.25f;s.automaticDevelopment=true;s.melody=false;s.dynamics=true;s.key=key;s.change=grid;s.swing=swing;s.meterNum=numerator;s.meterDen=denominator;
 if(controls==1){s.padPattern=PadStabs;s.bassPattern=BassQuarter;s.follow[kBass]=false;s.rangeOn[0]=s.rangeOn[1]=true;s.rangeLo[0]=48;s.rangeHi[0]=84;s.rangeLo[1]=24;s.rangeHi[1]=60;s.octave[kBass]=-1;}
 if(controls==2){s.mute[kFlaeche]=true;s.solo[kBass]=true;}
 if(controls==3)s.harmonyLock=true;
 if(controls==4){s.channel[OutBassLong]=s.channel[OutBassShort]=1;s.channel[OutArp]=1;}
 if(controls==6)s.padPattern=PadHeld;
 if(controls==5){s.custom=true;for(int i=0;i<kMaxChords;++i)s.customChords[i]={i%2?7:0,i%2?Maj:Min,1};}
 const int64_t bar=Meter::from(numerator,denominator).len*7200LL;
 const int64_t request=4*bar+std::min<int64_t>(43200,bar/2);
 const auto due=ExecutionTestAccess::deadline(Tick{request/30},s);const int64_t deadline=due.value*30,total=16*bar;
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();Performance p;
 std::map<std::pair<int,int>,int64_t> open;bool adopted=false;bool asked=false;
 auto collect=[&](int64_t at){CHECK(!out->overflow);
  for(int i=0;i<out->size;++i){const auto& e=out->events[i];p.events.emplace_back(at+e.offset,e.channel,e.note,e.velocity,e.out,e.type);
   if(e.type)continue;const auto pair=std::make_pair(int(e.channel),int(e.note));
   if(e.velocity){CHECK(!open.count(pair));open[pair]=at+e.offset;}
   else{CHECK(open.count(pair));if(e.channel==1&&open[pair]<deadline&&at+e.offset>deadline)++p.heldPad;open.erase(pair);}
   if(controls==0||controls==6){int pad=0;for(auto [k,t]:open)pad+=k.first==1;CHECK(pad<=6);}
   if(e.velocity&&controls==2)CHECK(kOutputLayer[e.out]==kBass);
   if(e.velocity&&controls==1&&kOutputLayer[e.out]==kBass)CHECK(e.note>=24&&e.note<=60);
  }
 };
 for(int64_t at=0;at<total;){
  if(at==request){asked=true;s.favorite=b;}
  int n=int(std::min<int64_t>(block,total-at));if(at<request)n=int(std::min<int64_t>(n,request-at));
  out->clear();{NoAllocations guard;g->process({true,at/28800.,100,48000},s,n,*out);}collect(at);
  if(g->customIdentityInUse()==b.id){if(!adopted){CHECK(asked&&at<=deadline&&at+n>deadline);adopted=true;}}
  else CHECK(g->customIdentityInUse()==a.id);
  if(asked&&at+n<=deadline)CHECK(g->customIdentityInUse()==a.id);
  CHECK(customIdentityHash(a)==a.id&&customIdentityHash(b)==b.id);
  at+=n;
 }
 CHECK(adopted==(controls!=3));
 out->clear();g->process({false,total/28800.,100,48000},s,block,*out);collect(total);CHECK(open.empty());
 const auto performanceSize=p.events.size();const int held=p.heldPad;
 // Cold restart and backward seek adopt the requested identity, not an old deadline.
 s.harmonyLock=false;s.favorite=a;out->clear();{NoAllocations guard;g->process({true,12,100,48000},s,block,*out);}collect(total);
 s.favorite=b;out->clear();g->process({true,2,100,48000},s,block,*out);collect(total+block);CHECK(g->customIdentityInUse()==b.id&&!g->customTransitionAt());
 out->clear();g->process({false,2+block/28800.,100,48000},s,block,*out);collect(total+2*block);CHECK(open.empty());
 p.events.resize(performanceSize);p.heldPad=held;
 return p;
}
static void independentPhase(){
 const auto a=capture(ProfileId::johnCarpenter,.15f,.85f,.8f);auto b=a;b.x+=.001f;b.id=customIdentityHash(b);CHECK(b.id!=a.id);
 Settings s;selectStyle(s,a.idea.profile);s.customField=true;s.favorite=a;s.seed=0;s.scene=false;s.automaticDevelopment=true;s.z=a.z;s.change=ChangeBeat;s.melody=false;
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();bool checked=false;std::map<std::pair<int,int>,int> ledger;
 auto run=[&](int at){out->clear();{NoAllocations guard;g->process({true,at/28800.,100,48000},s,480,*out);}CHECK(!out->overflow);
  for(int i=0;i<out->size;++i){const auto& e=out->events[i];if(e.type)continue;auto& n=ledger[{e.channel,e.note}];if(e.velocity)CHECK(++n==1);else CHECK(--n==0);}};
 for(int at=0;at<8*115200&&!checked;at+=480){run(at);
  const auto settings=g->customPlanningSettings(s);
  if(a.idea.sequences[1]>0&&ExecutionTestAccess::earlierSequenceEntry(*g,settings)){
   const auto old=g->inspectSequences()[1];s.favorite=b;
   for(int next=at+480;next<at+2*28800;next+=480){run(next);if(g->customIdentityInUse()==b.id){
    CHECK(g->inspectSequences()[1].source==old.source&&g->inspectSequences()[1].origin==old.origin);checked=true;break;}}
   CHECK(checked);
  }
 }CHECK(checked);out->clear();g->process({false,0,100,48000},s,480,*out);
 for(int i=0;i<out->size;++i){const auto& e=out->events[i];if(!e.type&&!e.velocity){auto& balance=ledger[std::make_pair(int(e.channel),int(e.note))];CHECK(--balance==0);}}
 for(auto [key,n]:ledger)CHECK(n==0);
}
int main(){
 customSequenceFollowRegression();
 independentPhase();
 Settings metric;metric.change=ChangeBeat;CHECK(ExecutionTestAccess::deadline(Tick{16800},metric)==18*quarter);
 metric.change=Change4Bars;CHECK(ExecutionTestAccess::deadline(Tick{16800},metric)==32*quarter);
 metric.change=99;CHECK(ExecutionTestAccess::deadline(Tick{16800},metric)==32*quarter);
 metric.change=-1;CHECK(ExecutionTestAccess::deadline(Tick{16800},metric)==18*quarter);
 for(int n:{3,5,7}){metric.meterNum=n;metric.meterDen=8;
  for(int grid=0;grid<4;++grid){metric.change=grid;const auto bar=Meter::from(n,8).len*sixteenth;
   const auto at=4*bar+Tick{111};const auto due=ExecutionTestAccess::deadline(at,metric);CHECK(due>=at&&due<=at+4*bar);
   if(grid)CHECK(due%bar==Tick{});
  }
 }
 const auto a=capture(ProfileId::johnBarry,.3f,.4f,.25f),b=capture(ProfileId::bernardHerrmann,.15f,.82f,.82f);
 // Flexible coloration changes automatic source hashes, so unrelated captures
 // need not share a sounding key. Test actual ties with a deliberately shared
 // captured harmony and an explicit held-pad user choice instead.
 auto related=a;related.x+=.001f;related.id=customIdentityHash(related);CHECK(related.id!=a.id);
 for(int key=0;key<12;++key){
  CHECK(perform(a,related,ChangeBeat,480,key,4,4,0,6).heldPad>0);
  for(int grid=0;grid<4;++grid)perform(a,b,grid,480,key);
 }
 for(auto meter:std::array<std::pair<int,int>,4>{{{4,4},{3,8},{5,8},{7,8}}})for(int grid=0;grid<4;++grid)for(float swing:{0.f,.4f}){
  const auto left=perform(a,b,grid,127,0,meter.first,meter.second,swing);
  const auto right=perform(a,b,grid,1024,0,meter.first,meter.second,swing);
  samePerformance(left,right);
 }
 for(int control=1;control<=5;++control)samePerformance(perform(a,b,0,127,2,4,4,.4f,control),perform(a,b,0,1024,2,4,4,.4f,control));
 // All eight styles supply real source material; never a forced catalog index.
 for(int style=0;style<8;++style){const auto next=capture(static_cast<ProfileId>(style),.4f,.78f,.65f);
  if(next.id!=a.id)perform(a,next,ChangeBar,480);
 }
 CHECK(customUnrestDisplay(0)==80&&customUnrestDisplay(1)==100&&customUnrestDisplay(.5f)==90);
 CHECK(customUnrestValue(80)==0&&customUnrestValue(100)==1&&customUnrestValue(90)==.5f);
 puts("Material handover: metric deadlines, physical ties, finite polyphony, twelve keys, odd meters, swing, blocks, controls, stop/seek and eight styles passed");
}
