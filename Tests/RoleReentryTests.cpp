#include "ScoreEngine.h"
#include "TestSupport.h"
#include <map>
#include <memory>
#include <tuple>
#include <vector>
using namespace stromscore;
using namespace stromscore::composition;
using namespace stromscore::musicaltime;
namespace stromscore {struct ExecutionTestAccess {
 static int claims(const Generator& g,int output){int n=0;for(int i=0;i<g.numActive;++i)n+=g.active[i].out==output;return n;}
 static WendungId harmony(const Generator& g){return g.W().id;}
 static void entry(Generator& g,Tick at){g.restartAt=at;}
 static bool sameHarmony(const CustomIdentity& a,const CustomIdentity& b){return Generator::sameFavoriteHarmony(a,b);}
};}
using Row=std::tuple<int64_t,int,int,int,int,int>;
struct Run {
 std::unique_ptr<Generator> g=std::make_unique<Generator>();
 std::unique_ptr<EventList> events=std::make_unique<EventList>();
 std::map<std::pair<int,int>,int> physical;std::vector<Row> rows;
 void block(const Settings& s,int64_t sample,int count,double ppq,bool playing=true){
  events->clear();{NoAllocations guard;g->process({playing,ppq,100,48000},s,count,*events);}CHECK(!events->overflow);
  for(int i=0;i<events->size;++i){const auto& e=events->events[i];rows.emplace_back(sample+e.offset,e.type,e.channel,e.note,e.velocity,e.out);
   if(e.type)continue;auto& open=physical[{e.channel,e.note}];if(e.velocity)CHECK(++open==1);else CHECK(--open==0);
  }
 }
 void stop(const Settings& s,int64_t sample){block(s,sample,480,sample/28800.,false);for(auto p:physical)CHECK(p.second==0);}
};
static Settings heldSettings(int profile,int role,bool inertia){
 Settings s;selectStyle(s,static_cast<ProfileId>(profile));s.custom=true;
 for(auto& c:s.customChords)c.bars=0;s.customChords[0]={0,Min,4};s.customChords[1]={5,Min,4};
 s.scene=false;s.sceneBars=0;s.y=.8f;s.z=.2f;s.inertia=inertia;s.padPattern=PadHeld;s.bassPattern=BassHeld;
 s.automaticDevelopment=false;s.melody=false;for(int l=0;l<kNumLayers;++l)s.mute[l]=l!=role;return s;
}
static std::vector<Row> control(int profile,int role,int event,bool inertia,int block){
 auto s=heldSettings(profile,role,inertia);const int output=role==kFlaeche?OutPadLong:OutBassLong;
 if(event==1){s.mute[1-role]=false;s.solo[role]=true;}
 if(event==3){if(role==kFlaeche)s.padPattern=PadPulse;else s.bassPattern=BassQuarter;}
 Run r;constexpr int64_t first=36000,second=64800,end=86400;
 for(int64_t at=0;at<end;){
  if(at==first){if(event==0)s.mute[role]=true;if(event==1){s.solo[role]=false;s.solo[1-role]=true;}}
  if(at==second){if(event==0)s.mute[role]=false;if(event==1){s.solo[role]=true;s.solo[1-role]=false;}
   if(event==2)s.channel[output]=10;
   if(event==3){if(role==kFlaeche)s.padPattern=PadHeld;else s.bassPattern=BassHeld;}}
  int n=static_cast<int>(std::min<int64_t>(block,end-at));if(at<first)n=std::min<int64_t>(n,first-at);else if(at<second)n=std::min<int64_t>(n,second-at);
  r.block(s,at,n,at/28800.);
  if(at==second){CHECK(ExecutionTestAccess::claims(*r.g,output)>0);if(event==2){bool routed=false;for(auto e:r.rows)routed|=std::get<0>(e)==second&&std::get<2>(e)==10&&std::get<4>(e)>0;CHECK(routed);}}
  at+=n;
 }
 // The same held-role entry also survives warm forward/backward chase, loop
 // and a real stop/start. No extra attack is requested on ordinary blocks.
 r.block(s,end,block,9.125);CHECK(ExecutionTestAccess::claims(*r.g,output)>0);
 r.block(s,end+block,block,.125);CHECK(ExecutionTestAccess::claims(*r.g,output)>0);
 r.stop(s,end+2*block);r.block(s,end+3*block,block,.125);CHECK(ExecutionTestAccess::claims(*r.g,output)>0);r.stop(s,end+4*block);
 // Compare only the identical musical interval; chase offsets depend on block size.
 std::vector<Row> result;for(auto e:r.rows)if(std::get<0>(e)<end)result.push_back(e);return result;
}
static CustomIdentity capture(int id){
 const auto* h=findHarmonyTemplate(static_cast<WendungId>(id));CHECK(h);
 for(int seed=0;seed<256;++seed){Settings s;selectStyle(s,id==90065?ProfileId::jerryGoldsmith:ProfileId::johnWilliams);
  s.x=h->x;s.y=h->y;s.z=h->z;s.seed=seed;s.key=2;s.scene=false;s.automaticDevelopment=true;s.melody=true;
  Run r;r.block(s,0,480,0);if(ExecutionTestAccess::harmony(*r.g)!=static_cast<WendungId>(id))continue;
  for(int at=480;at<=8*28800;at+=480)r.block(s,at,480,at/28800.);
  auto f=r.g->captureCustomIdentity(s);if(f.valid()&&f.harmony.source==static_cast<WendungId>(id))return f;
 }CHECK(false);return {};
}
static void midChord(const CustomIdentity& a,const CustomIdentity& b,int block){
 Settings s;s.customField=true;s.favorite=a;s.key=2;s.scene=false;s.y=.8f;s.z=.6f;s.melody=true;s.automaticDevelopment=true;s.change=ChangeBeat;
 // This contract is specifically the incoming held performer. Authored short
 // figures retain their original rests and are tested by MaterialHandovers.
 s.padPattern=PadHeld;s.bassPattern=BassHeld;Run r;
 for(int64_t at=0;at<20*28800;){if(at>=504000)s.favorite=b;
  int n=static_cast<int>(std::min<int64_t>(block,20*28800-at));if(at<504000)n=std::min<int64_t>(n,504000-at);if(at<518400)n=std::min<int64_t>(n,518400-at);
  r.block(s,at,n,at/28800.);
  if(at==518400){CHECK(r.g->customIdentityInUse()==b.id);CHECK(ExecutionTestAccess::claims(*r.g,OutPadLong)>0);CHECK(ExecutionTestAccess::claims(*r.g,OutBassLong)>0);}
  at+=n;
 }r.stop(s,20*28800);
}
static void pendingAccompaniment(){
 auto s=heldSettings(0,kArp,false);s.arpFigure=ArpSid;s.arpRate=RateSixteenth;s.follow[kArp]=true;s.mute[kArp]=false;
 Run captureRun;for(int at=0;at<=8*28800;at+=480)captureRun.block(s,at,480,at/28800.);
 auto a=captureRun.g->captureCustomIdentity(s);CHECK(a.valid());auto b=a;b.x+=.001f;b.id=customIdentityHash(b);CHECK(a.id!=b.id);
 s.customField=true;s.favorite=a;s.change=Change4Bars;s.mute[kArp]=true;Run r;
 for(int at=0;at<4*28800;at+=480){if(at==36000){s.favorite=b;s.mute[kArp]=false;}
  r.block(s,at,480,at/28800.);CHECK(r.g->customIdentityInUse()==a.id);
 }
 bool attacked=false;for(auto e:r.rows)attacked|=std::get<0>(e)>36000&&std::get<5>(e)==OutArp&&std::get<4>(e)>0;CHECK(attacked);
 CHECK(r.g->customTransitionAt()&&*r.g->customTransitionAt()==16*quarter);r.stop(s,4*28800);
}
static void unchangedCarrier(){
 auto s=heldSettings(0,kBass,false);Run r;
 for(int at=0;at<28800;at+=480)r.block(s,at,480,at/28800.);const auto attacks=r.rows.size();
 ExecutionTestAccess::entry(*r.g,quarter);r.block(s,28800,480,1);
 CHECK(r.rows.size()==attacks);CHECK(ExecutionTestAccess::claims(*r.g,OutBassLong)==1);r.stop(s,29280);
}
static void sameHarmonyNewCarrier(){
 // Two actually performed automatic Barry textures on the same user harmony
 // and borrowed source. The style reference is pinned; the performer is Auto.
 auto s=heldSettings(1,kFlaeche,false);s.padPattern=PadAuto;s.solo[kFlaeche]=true;s.x=.4f;s.y=.2f;s.automaticDevelopment=true;
 Run seed;seed.block(s,0,480,0);auto idea=seed.g->captureInterpretation(s);idea.pad=0;
 CustomIdentity f[2];
 for(int i=0;i<2;++i){s.y=i?.2f:.9f;Run r;r.block(s,0,480,0);r.g->scheduleInterpretation(idea,1,Tick{16});
  for(int at=480;at<=8*28800;at+=480)r.block(s,at,480,at/28800.);
  f[i]=r.g->captureCustomIdentity(s);CHECK(f[i].valid());r.stop(s,9*28800);
 }
 CHECK(ExecutionTestAccess::sameHarmony(f[0],f[1]));CHECK(f[0].idea.pad!=f[1].idea.pad);CHECK(f[1].idea.pad==PadHeld);
 s.customField=true;s.favorite=f[0];s.padPattern=PadAuto;s.change=ChangeBeat;Run r;
 for(int at=0;at<4*28800;at+=480){if(at==36000)s.favorite=f[1];r.block(s,at,480,at/28800.);
  if(at==57600){CHECK(r.g->customIdentityInUse()==f[1].id);CHECK(ExecutionTestAccess::claims(*r.g,OutPadLong)>0);}
 }r.stop(s,4*28800);
}
static void profileEntry(){
 for(int from=0;from<8;++from)for(int to=0;to<8;++to)if(from!=to){
  Settings s;selectStyle(s,static_cast<ProfileId>(from));s.x=.4f;s.y=.4f;s.z=.2f;s.scene=false;s.padPattern=PadHeld;s.bassPattern=BassHeld;
  s.mute[kArp]=s.mute[kAkzent]=s.mute[kGegenstimme]=s.mute[kMelodie]=true;Run r;
  for(int at=0;at<3*28800;at+=480){if(at==64800)selectStyle(s,static_cast<ProfileId>(to));r.block(s,at,480,at/28800.);
   if(at==64800){CHECK(ExecutionTestAccess::claims(*r.g,OutPadLong)>0);CHECK(ExecutionTestAccess::claims(*r.g,OutBassLong)>0);}
  }r.stop(s,3*28800);
 }
}
int main(){NoDenormals denormals;
 for(int profile=0;profile<8;++profile)for(int role:{kFlaeche,kBass})for(int event=0;event<4;++event)for(bool inertia:{false,true})
  CHECK(control(profile,role,event,inertia,127)==control(profile,role,event,inertia,1024));
 const auto a=capture(90065),b=capture(40014);for(int block:{127,480,1024})midChord(a,b,block);
 pendingAccompaniment();
 unchangedCarrier();sameHarmonyNewCarrier();
 profileEntry();
 std::cout<<"Held reentry: all eight styles, Mute/Solo, routing, manual patterns, mid-chord CUSTOM, chase/loop/restart, no allocations and continued pending accompaniment passed\n";
}
