#include "TestSupport.h"
#include "ScoreEngine.h"
#include <vector>
#include <tuple>
#include <map>
#include <string>
using namespace stromscore;
using namespace stromscore::musicaltime;
namespace stromscore
{
// Only the copied offline test header grants access; not part of the plugin API.
struct ExecutionTestAccess
{
 static long long scene(const Generator& g){return g.sceneTime.value;}
 static void claim(Generator& g,const Settings& s,EventList& out,int output,Tick end,execution::Timing domain,bool first)
 {
  g.cur=&s;g.forceOn=true;g.currentTiming=domain;g.nowTime={};g.currentPerformanceQuarter=0;
  if(first)++g.dispatchIdentity;
  g.noteOn(output,1,91,end,0,out);g.forceOn=false;g.cur=nullptr;
 }
 static void endScene(Generator& g,Tick end){g.manualEndTime=end;g.sceneEndTime=end;}
 static void material(Generator& g)
 {
  auto& use=g.voice(OutMelody).motif;use.clear();
  use.observe(64,Tick{37},Tick{240},0,87,Tick{});
  use.observe(67,Tick{517},Tick{240},0,89,Tick{});use.finish(g.motifCatalog);
 }
 static int64_t recurrenceEpoch(const Generator& g,int output){return g.voice(output).recurrence.epoch;}
 static void section(Generator& g,Tick begin){g.wendungTime=begin;g.preparedTime.reset();}
 static bool changeAt(Generator& g,Tick at,const Settings& s){return g.isChangePoint(g.locate(at),s);}
 static Tick onset(Generator& g,Tick at,const Settings& s){g.cur=&s;auto result=g.nextOnset(at,s);g.cur=nullptr;return result;}

};
}
using Row=std::tuple<int64_t,int,int,int,int,int>;
std::vector<Row> deadline(int block,float swing,bool shared,bool scene)
{
 Settings s;s.y=.7f;s.swing=swing;s.melody=false;s.scene=false;s.ending=EndFade;
 s.channel[OutCounter]=s.channel[OutPadLong];
 Generator g;EventList events;Transport t;t.playing=true;
 std::vector<Row> result;
 auto emit=[&](int64_t at){for(int i=0;i<events.size;++i){auto e=events.events[i];if(e.type==0&&e.note==1)result.emplace_back(at+e.offset,e.out,e.channel,e.note,e.velocity,e.type);}};
 g.process(t,s,1,events);events.clear();
 ExecutionTestAccess::claim(g,s,events,OutCounter,Tick{53},execution::Timing::groove,true);
 if(shared)ExecutionTestAccess::claim(g,s,events,OutPadLong,Tick{37},execution::Timing::nominal,false);
 if(scene)ExecutionTestAccess::endScene(g,Tick{37});emit(0);
 for(int at=1;at<12000;)
 {
  const int size=std::min(block,12000-at);t.ppq=at/24000.;events.clear();
  {NoAllocations guard;g.process(t,s,size,events);}CHECK(!events.overflow);emit(at);at+=size;
 }
 CHECK(result.size()==2&&std::get<4>(result[0])>0&&std::get<4>(result[1])==0);
 const auto expected=scene?925:std::llround(execution::quarters(Tick{53},execution::Timing::groove,swing)*24000);
 CHECK(std::get<0>(result[1])==expected);
 return result;
}
// Actual note starts, not just note ends, must be dispatched between stock cells.
std::vector<Row> fineStarts(int block,int numerator,float swing)
{
 Settings s;s.custom=true;s.customChords[0]={0,Maj7,8};s.key=0;s.y=.7f;
 s.melody=true;s.melodyMotif=true;s.melodyLegato=false;s.solo[kMelodie]=true;
 s.meterNum=numerator;s.meterDen=8;s.swing=swing;
 Generator g;EventList events;Transport t;t.playing=true;
 g.process(t,s,1,events);events.clear();g.allNotesOff(events,0);events.clear();ExecutionTestAccess::material(g);
 std::vector<Row> result;
 for(int at=1;at<30000;)
 {
  int count=std::min(block,30000-at);t.ppq=at/24000.;events.clear();
  {NoAllocations guard;g.process(t,s,count,events);}CHECK(!events.overflow);
  for(int i=0;i<events.size;++i){auto e=events.events[i];if(e.out==OutMelody&&!e.type)result.emplace_back(at+e.offset,e.out,e.channel,e.note,e.velocity,e.type);}
  at+=count;
 }
 CHECK(result.size()==4);
 CHECK(std::get<0>(result[0])==std::llround(execution::quarters(Tick{37},execution::Timing::groove,swing)*24000));
 CHECK(std::get<0>(result[2])==std::llround(execution::quarters(Tick{517},execution::Timing::groove,swing)*24000));
 CHECK(std::get<4>(result[0])>0&&std::get<4>(result[1])==0&&std::get<4>(result[2])>0&&std::get<4>(result[3])==0);
 return result;
}

std::vector<Row> anchoredArpeggio(int block,int numerator,float swing)
{
 Settings s;s.custom=true;s.customChords[0]={0,Maj7,8};s.key=0;s.y=.7f;
 s.solo[kArp]=true;s.arpFigure=ArpUp;s.arpRate=RateEighth;s.swing=swing;s.meterNum=numerator;s.meterDen=8;
 Generator g;EventList events;Transport t;t.playing=true;g.process(t,s,1,events);events.clear();g.allNotesOff(events,0);events.clear();
 ExecutionTestAccess::section(g,Tick{37});std::vector<Row> result;
 for(int at=1;at<30000;){int count=std::min(block,30000-at);t.ppq=at/24000.;events.clear();
  {NoAllocations guard;g.process(t,s,count,events);}CHECK(!events.overflow);
  for(int i=0;i<events.size;++i){auto e=events.events[i];if(e.out==OutArp&&!e.type)result.emplace_back(at+e.offset,e.out,e.channel,e.note,e.velocity,e.type);}at+=count;}
 int index=0;for(auto row:result)if(std::get<4>(row)>0)
 {CHECK(std::get<0>(row)==std::llround(execution::quarters(Tick{37}+2*sixteenth*index,execution::Timing::groove,swing)*24000));++index;}
 CHECK(index==3);return result;
}

int main(){
 for(int output:{OutCounter,OutMelody})for(double start:{12.,16.,16.5,20.,24.,28.})
 for(int block:{64,512,1024})for(float swing:{0.f,.5f})
 {
  Settings s;s.x=.5f;s.y=.7f;s.inertia=true;s.motif=true;s.melody=output==OutMelody;s.swing=swing;
  s.solo[kOutputLayer[output]]=true;
  Generator g;EventList events;Transport t;t.playing=true;t.ppq=start;
  int64_t first=-1;std::map<std::pair<int,int>,int> held;
  for(int at=0;at<48000;at+=block)
  {
   t.ppq=start+at/24000.;events.clear();{NoAllocations guard;g.process(t,s,std::min(block,48000-at),events);}CHECK(!events.overflow);
   for(int j=0;j<events.size;++j){const auto e=events.events[j];if(!e.type){auto& n=held[{e.channel,e.note}];if(e.velocity){CHECK(n==0);n=1;if(first<0)first=at+e.offset;}else{CHECK(n==1);n=0;}}}
  }
  CHECK(first>=0);
  std::cout<<"FALLBACK "<<output<<" "<<start<<" "<<block<<" "<<swing<<" "<<first<<" "<<ExecutionTestAccess::scene(g)<<"\n";
  Transport stop;events.clear();g.process(stop,s,512,events);
  for(int j=0;j<events.size;++j){const auto e=events.events[j];if(!e.type&&!e.velocity)--held[{e.channel,e.note}];}
  for(const auto& pair:held)CHECK(pair.second==0);
  CHECK(!g.rememberedMotif(output).complete); // A local fallback must not invent stored motif material.
 }
 // The same fallback period belongs to its chord anchor in eighth-note meters;
 // it is not forced to the next bar/phrase or to an absolute sixteenth callback.
 for(int num:{3,5,7})for(int output:{OutCounter,OutMelody})for(float swing:{0.f,.5f})
 {
  Settings s;s.custom=true;s.customChords[0]={0,Maj7,8};s.key=0;s.x=.5f;s.y=.7f;s.inertia=true;
  s.motif=true;s.melody=output==OutMelody;s.solo[kOutputLayer[output]]=true;s.meterNum=num;s.meterDen=8;s.swing=swing;
  const double start=3*num*.5+.125;const auto period=sixteenth*std::max(4,num);
  const auto expected=execution::atOrAfter(musicaltime::fromQuarters(start),period);
  const auto sample=std::llround((execution::quarters(expected,execution::Timing::groove,swing)-start)*24000);
  for(int block:{64,512,1024})
  {
   Generator g;EventList events;Transport t;t.playing=true;int64_t reference=-1;
   for(int pass=0;pass<3;++pass) // cold, backwards seek/loop, then explicit scene restart
   {
    if(pass==2){events.clear();g.allNotesOff(events,0);g.reset();}int64_t first=-1;
    for(int at=0;at<48000;at+=block){t.ppq=start+at/24000.;events.clear();{NoAllocations guard;g.process(t,s,std::min(block,48000-at),events);}
     for(int j=0;j<events.size;++j){const auto e=events.events[j];if(!e.type&&e.velocity&&first<0)first=at+e.offset;}}
    std::cout<<"EIGHTH "<<num<<" "<<output<<" "<<swing<<" "<<block<<" "<<pass<<" "<<first<<" "<<sample<<" "<<ExecutionTestAccess::scene(g)<<"\n";if(pass==0)reference=first;else CHECK(first==reference);
   }
  }
 }
 for(int numerator:{3,5,7,4})for(float swing:{0.f,.5f})for(bool legato:{false,true})
 {
  Settings s;s.genre=GenrePopRock;s.custom=true;s.customChords[0]={0,Maj,8};s.key=0;s.y=.7f;s.swing=swing;s.legato=legato;
  s.meterNum=numerator;s.meterDen=numerator==4?4:8;s.solo[kGegenstimme]=true;
  Generator linear;EventList events;Transport t;t.playing=true;std::map<int,bool> sounding;
  const int destination=10250; // inside the first offbeat hook's gate or articulation gap
  for(int at=0;at<destination;){int count=std::min(127,destination-at);t.ppq=at/24000.;events.clear();linear.process(t,s,count,events);
   for(int i=0;i<events.size;++i){auto e=events.events[i];if(e.out==OutCounter&&!e.type)sounding[e.note]=e.velocity>0;}at+=count;}
  Generator cold;t.ppq=destination/24000.;events.clear();cold.process(t,s,1,events);std::map<int,bool> restored;
  for(int i=0;i<events.size;++i){auto e=events.events[i];if(e.out==OutCounter&&!e.type)restored[e.note]=e.velocity>0;}
  Generator warm;t.ppq=0;events.clear();warm.process(t,s,1,events);t.ppq=destination/24000.;events.clear();warm.process(t,s,1,events);std::map<int,bool> warmRestored;
  for(int i=0;i<events.size;++i){auto e=events.events[i];if(e.out==OutCounter&&!e.type)warmRestored[e.note]=e.velocity>0;}
  int mismatch=0,warmMismatch=0;for(int note=0;note<128;++note){mismatch+=sounding[note]!=restored[note];warmMismatch+=sounding[note]!=warmRestored[note];}
  std::cout<<"POP_COLD "<<numerator<<" "<<swing<<" "<<legato<<" "<<mismatch<<" "<<warmMismatch<<" "<<ExecutionTestAccess::scene(linear)<<" "<<ExecutionTestAccess::scene(cold)<<" "<<ExecutionTestAccess::scene(warm)<<"\n";
 }
 // At an exact hook onset, a chased legato tail of the same physical key must
 // not steal the real attack's accent/velocity through same-time claim coalescing.
 for(int variation=1;variation<=16;++variation)
 {
  Settings s;s.genre=GenrePopRock;s.custom=true;s.customChords[0]={0,Maj,8};s.key=0;s.y=.7f;
  s.legato=true;s.variation=variation;s.solo[kGegenstimme]=true;
  Generator live;EventList events;Transport t;t.playing=true;live.process(t,s,12000,events);
  t.ppq=.5;events.clear();live.process(t,s,1,events);std::map<int,int> attacks;
  for(int i=0;i<events.size;++i){auto e=events.events[i];if(e.out==OutCounter&&!e.type&&e.velocity)attacks[e.note]=e.velocity;}
  CHECK(!attacks.empty());Generator cold;events.clear();cold.process(t,s,1,events);std::map<int,int> restored;
  for(int i=0;i<events.size;++i){auto e=events.events[i];if(e.out==OutCounter&&!e.type&&e.velocity)restored[e.note]=e.velocity;}
Generator warm;t.ppq=0;events.clear();warm.process(t,s,1,events);t.ppq=.5;events.clear();warm.process(t,s,1,events);std::map<int,int> warmAttacks;
  for(int i=0;i<events.size;++i){auto e=events.events[i];if(e.out==OutCounter&&!e.type&&e.velocity)warmAttacks[e.note]=e.velocity;}
  int warmMismatch=0;for(auto attack:attacks)warmMismatch+=warmAttacks[attack.first]!=attack.second;
  std::cout<<"POP_ACCENT_WARM "<<variation<<" "<<warmMismatch<<" "<<ExecutionTestAccess::scene(warm)<<"\n";
  int mismatch=0;for(auto attack:attacks)mismatch+=restored[attack.first]!=attack.second;std::cout<<"POP_ACCENT "<<variation<<" "<<mismatch<<" "<<ExecutionTestAccess::scene(live)<<" "<<ExecutionTestAccess::scene(cold)<<"\n";
 }
 // The same stock producers reconstruct their actual gates across harmonic/bar
 // boundaries; no separate bass/arp/pad chase vocabulary is allowed.
 for(int numerator:{3,5,7,4})for(float swing:{0.f,.5f})for(int family=0;family<3;++family)
 for(int pattern=1;pattern<(family==0?static_cast<int>(kNumBassPatterns):family==1?static_cast<int>(kNumArpFigures):static_cast<int>(kNumPadPatterns));++pattern)
 {
  Settings s;s.custom=true;s.customChords[0]={0,Maj,1};s.customChords[1]={5,Min,1};s.key=0;s.y=.7f;s.z=.4f;s.swing=swing;
  s.meterNum=numerator;s.meterDen=numerator==4?4:8;s.mute[kGegenstimme]=true;
  const int layer=family==0?kBass:family==1?kArp:kFlaeche;s.solo[layer]=true;
  if(family==0)s.bassPattern=pattern;else if(family==1){s.arpFigure=pattern;s.arpRate=RateEighth;}else s.padPattern=pattern;
  const int destination=static_cast<int>(barLength(s.meterNum,s.meterDen).value*25+3101);
  Generator linear;EventList events;Transport t;t.playing=true;std::map<std::pair<int,int>,bool> held;
  for(int at=0;at<destination;){int count=std::min(127,destination-at);t.ppq=at/24000.;events.clear();linear.process(t,s,count,events);
   for(int i=0;i<events.size;++i){auto e=events.events[i];if(!e.type)held[{e.channel,e.note}]=e.velocity>0;}at+=count;}
  Generator cold;t.ppq=destination/24000.;events.clear();cold.process(t,s,1,events);std::map<std::pair<int,int>,bool> restored;
  for(int i=0;i<events.size;++i){auto e=events.events[i];if(!e.type)restored[{e.channel,e.note}]=e.velocity>0;}
  Generator warm;t.ppq=0;events.clear();warm.process(t,s,1,events);t.ppq=destination/24000.;events.clear();warm.process(t,s,1,events);std::map<std::pair<int,int>,bool> warmHeld;
  for(int i=0;i<events.size;++i){auto e=events.events[i];if(!e.type)warmHeld[{e.channel,e.note}]=e.velocity>0;}
  int warmMismatch=0,coldMismatch=0;
  for(int channel=1;channel<=16;++channel)for(int note=0;note<128;++note){warmMismatch+=held[{channel,note}]!=warmHeld[{channel,note}];coldMismatch+=held[{channel,note}]!=restored[{channel,note}];}
  std::cout<<"STOCK_CONTEXT "<<numerator<<" "<<swing<<" "<<family<<" "<<pattern<<" "<<coldMismatch<<" "<<warmMismatch<<" "<<ExecutionTestAccess::scene(linear)<<" "<<ExecutionTestAccess::scene(cold)<<" "<<ExecutionTestAccess::scene(warm)<<"\n";
  for(int channel=1;channel<=16;++channel)for(int note=0;note<128;++note)
   if(held[{channel,note}]!=restored[{channel,note}])
   {std::cout<<"STOCK_COLD "<<numerator<<" "<<swing<<" "<<family<<" "<<pattern<<" "<<channel<<" "<<note<<" "<<ExecutionTestAccess::scene(linear)<<" "<<ExecutionTestAccess::scene(cold)<<"\n";}
 }
std::cout<<"ORACLE_OBSERVATIONS_COMPLETED\n";}
