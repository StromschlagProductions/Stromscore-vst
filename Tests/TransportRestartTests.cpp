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
 static Tick origin(const Generator& g){return g.wendungTime;}
 static int first(const Generator& g){return g.chordBase;}
 static WendungId id(const Generator& g){return g.W().id;}
 static int slots(const Generator& g){return g.W().n;}
 static int openingRoot(const Generator& g){return g.W().ch[0].root;}
 static Tick firstLength(const Generator& g){return musicaltime::sixteenth*g.meter.len*g.W().ch[0].bars;}
 static auto position(Generator& g,const Settings& input,Tick at){auto s=g.customPlanningSettings(input);auto old=g.cur;g.cur=&s;const auto p=g.locate(at);g.cur=old;return std::tuple{p.chordIdx,p.chordStartTime,p.chordEndTime};}
 static void dirtyNext(Generator& g,int type){g.curNextType=type;g.curNextRoot=11;}
 static void interiorEntrance(Generator& g){CHECK(g.W().n>1);g.chordBase=1;}
};}
using Row=std::tuple<int64_t,int,int,int,int,int>;
struct Performance {
 Settings s;std::unique_ptr<Generator> g=std::make_unique<Generator>();std::unique_ptr<EventList> e=std::make_unique<EventList>();
 std::map<std::pair<int,int>,int> ledger;std::vector<Row> events;int64_t sample=0;int block=480;
 Performance(int style,int key=2,int num=4,int den=4,float swing=0){selectStyle(s,static_cast<ProfileId>(style));s.automaticDevelopment=true;s.inertia=true;s.seed=7;s.key=key;s.meterNum=num;s.meterDen=den;s.swing=swing;
  s.scene=false;s.sceneBars=0;s.melody=true;s.motif=s.melodyMotif=true;s.x=.5f;s.y=.8f;s.z=.3f;s.density=1;s.change=ChangeBeat;s.dynamics=true;
  s.ccRange=true;for(int a=0;a<2;++a)for(int c=0;c<16;++c){s.ccLo[a][c]=60;s.ccHi[a][c]=127;}}
 void process(bool playing,double ppq,int n){e->clear();{NoAllocations cpp;NoCHeap heap;g->process({playing,ppq,100,48000},s,n,*e);}CHECK(!e->overflow);
  for(int i=0;i<e->size;++i){const auto& a=e->events[i];events.emplace_back(sample+a.offset,a.type,a.channel,a.note,a.velocity,a.out);if(!a.type){auto& balance=ledger[{a.channel,a.note}];if(a.velocity)CHECK(++balance==1);else CHECK(--balance==0);}}if(playing)sample+=n;}
 void play(double begin,double end){const auto total=std::llround((end-begin)*28800.);for(int64_t at=0;at<total;){const int n=static_cast<int>(std::min<int64_t>(block,total-at));process(true,begin+at/28800.,n);at+=n;}}
 void stop(double q){process(false,q,block);for(auto p:ledger)CHECK(!p.second);}
 void move(){const double bar=toQuarters(barLength(s.meterNum,s.meterDen));for(int i=0;i<7;++i){s.x=i%2?.9f:.1f;s.z=(i%3)*.4f;play(i*bar,(i+1)*bar);}play(7*bar,7.375*bar);}
};
static int futureCases=0,retainedCases=0;
static void anchors(){
 for(int style=0;style<8;++style)for(int key=0;key<12;++key)for(auto meter:{std::pair{4,4},std::pair{3,8},std::pair{5,8},std::pair{7,8}}){
  Performance original(style,key,meter.first,meter.second);original.move();const double at=7.375*toQuarters(barLength(meter.first,meter.second));
  // Use the actually selected material; no forced catalog index.
  for(bool hold:{false,true})for(bool stopped:{false,true}){
   Performance r(style,key,meter.first,meter.second);*r.g=*original.g;r.s=original.s;r.sample=original.sample;r.ledger=original.ledger;
   r.s.harmonyLock=hold;r.play(at,at+1./28800.);const auto id=ExecutionTestAccess::id(*r.g);const auto old=ExecutionTestAccess::origin(*r.g);
   if(stopped)r.stop(at+1./28800.);
   r.process(true,0,1);
   const auto [slot,begin,end]=ExecutionTestAccess::position(*r.g,r.s,Tick{});
   CHECK(begin<=Tick{}&&end>Tick{});CHECK(slot==0);CHECK(r.g->chordRoot()==ExecutionTestAccess::openingRoot(*r.g));CHECK(ExecutionTestAccess::first(*r.g)==0);CHECK(ExecutionTestAccess::origin(*r.g)<=Tick{});
   if(hold)CHECK(ExecutionTestAccess::id(*r.g)==id);
   if(old>Tick{})++futureCases;
   // It must reach the next notated slot, not stretch the opening by the old entry date.
   if(hold&&ExecutionTestAccess::slots(*r.g)>1){const auto length=ExecutionTestAccess::firstLength(*r.g);r.play(1./28800.,toQuarters(length)+1./28800.);
    CHECK(r.g->chordInWendung()==1);}
   r.stop(40);
  }
  original.stop(at);
 }
 CHECK(futureCases>0);
 // The target may be mid-phrase. Match a fresh chase of the SAME held material,
 // including 3/8,5/8,7/8 and swing, rather than inventing a slot-1 rule there.
 for(int style=0;style<8;++style)for(int num:{3,5,7})for(float swing:{0.f,.6f}){
  Performance a(style,2,num,8,swing);a.move();const double bar=toQuarters(barLength(num,8)),at=7.375*bar;
  a.s.harmonyLock=true;a.play(at,at+1./28800.);auto material=a.g->harmonyLockMaterial();CHECK(material.valid);
  a.stop(at+1./28800.);Performance fresh(style,2,num,8,swing);fresh.s=a.s;fresh.s.lockedHarmony=material;
  const double target=bar*1.375;fresh.process(true,0,1);fresh.process(true,target,1);a.process(true,target,1);
  CHECK(ExecutionTestAccess::position(*a.g,a.s,fromQuarters(target))==ExecutionTestAccess::position(*fresh.g,fresh.s,fromQuarters(target)));
  CHECK(ExecutionTestAccess::id(*a.g)==ExecutionTestAccess::id(*fresh.g));a.stop(target);fresh.stop(target);
 }
 // A valid source phase after its entry is deliberately not rebased. This is
 // still the old stop/seek semantic, not the future resume redesign.
 for(int style:{0,3,5,6})for(bool stopped:{false,true}){
  Performance r(style);r.move();const double at=29.5;r.s.harmonyLock=true;r.play(at,at+1./28800.);const auto old=ExecutionTestAccess::origin(*r.g);
  if(stopped)r.stop(at+1./28800.);r.process(true,at+1./28800.,1);CHECK(ExecutionTestAccess::origin(*r.g)==old);++retainedCases;r.stop(at+.1);
 }
 // A future interior entry must not skip the opening after relocation either.
 {Performance r(0);r.move();r.s.harmonyLock=true;r.play(29.5,29.5+1./28800.);CHECK(ExecutionTestAccess::origin(*r.g)>Tick{});ExecutionTestAccess::interiorEntrance(*r.g);r.stop(29.6);r.process(true,0,1);CHECK(ExecutionTestAccess::first(*r.g)==0);CHECK(r.g->chordInWendung()==0);r.stop(0);}
 // Negative pre-roll must not install a new negative independent cycle.
 {Performance r(5);r.move();r.stop(29.5);r.process(true,-1,1);r.process(true,0,1);CHECK(ExecutionTestAccess::origin(*r.g)==Tick{});CHECK(r.g->chordInWendung()==0);r.stop(0);}
 std::cout<<"Transport anchors: "<<futureCases<<" future entries repaired; "<<retainedCases<<" valid entries retained; keys, eighth meters, warm jumps, Stop/Play, Hold, prefix and pre-roll passed\n";
}
static std::vector<Row> contextWindow(int style,int key,int num,int den,float swing,int dirty,bool reset){
 Performance r(style,key,num,den,swing);r.s.custom=true;for(auto& c:r.s.customChords)c.bars=0;
 r.s.customChords[0]={key,Maj7,2};r.s.customChords[1]={(key+5)%12,MinorAdd9,2};r.s.customChords[2]={(key+7)%12,Min,4};
 r.s.padPattern=PadHeld;for(int i=1;i<kNumLayers;++i)r.s.mute[i]=true;r.s.melody=false;r.s.z=0;
 const double target=toQuarters(barLength(num,den))*.625;
 if(dirty>=0){r.play(target,target+2*toQuarters(barLength(num,den)));r.stop(target+2*toQuarters(barLength(num,den)));ExecutionTestAccess::dirtyNext(*r.g,dirty);if(reset)r.g->reset();}
 r.events.clear();r.sample=0;r.process(true,target,1);
 CHECK(r.g->nextType()==MinorAdd9);CHECK(r.g->nextRoot()==5); // Actual next chord, not default Moll or the old cache.
 r.stop(target+1./28800.);return r.events;
}
static void contexts(){
 int cases=0;
 for(int style=0;style<8;++style)for(int key=0;key<12;++key)for(auto m:{std::pair{4,4},std::pair{3,8},std::pair{5,8},std::pair{7,8}})for(float swing:{0.f,.6f}){
  const auto cold=contextWindow(style,key,m.first,m.second,swing,-1,false);
  CHECK(cold==contextWindow(style,key,m.first,m.second,swing,Min,false));
  CHECK(cold==contextWindow(style,key,m.first,m.second,swing,Maj7,false));
  CHECK(cold==contextWindow(style,key,m.first,m.second,swing,Maj7,true));
  bool notes=false,cc=false;for(auto x:cold){notes|=std::get<1>(x)==0&&std::get<4>(x)>0;cc|=std::get<1>(x)==1&&std::get<3>(x)==1;}CHECK(notes&&cc);++cases;
 }
 std::cout<<"Transport chase context: "<<cases<<" contexts, actual next chord and byte-identical cold/dirty/reset note+CC windows passed\n";
}
int main(int argc,char** argv){NoDenormals denormals;const std::string mode=argc>1?argv[1]:"all";if(mode!="context")anchors();if(mode!="anchor")contexts();}
