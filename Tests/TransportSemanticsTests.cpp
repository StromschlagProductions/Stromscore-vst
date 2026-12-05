#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <map>
#include <tuple>
#include <vector>
using namespace stromscore;using namespace stromscore::composition;using namespace stromscore::musicaltime;
namespace stromscore {struct ExecutionTestAccess{
 static Tick scene(const Generator& g){return g.sceneTime;}
 static Tick entry(const Generator& g){return g.wendungTime;}
 static auto id(const Generator& g){return g.W().id;}
 static uint64_t experience(const Generator& g){return g.materialExperience.clock;}
 static bool fits(Generator& g,const Settings& s){return Generator::weight(g.W(),s)>=g.movementRetention(s)*Generator::bestWeight(s);}
 static auto memories(const Generator& g){return std::tuple{g.rememberedMotif(OutMelody).identity,g.rememberedMotif(OutCounter).identity,g.rememberedMotif(OutTupfer).identity};}
 static Tick firstLength(const Generator& g){return musicaltime::sixteenth*g.meter.len*g.W().ch[0].bars;}
 static int opening(const Generator& g){return g.W().ch[0].root;}
};}
using Row=std::tuple<int64_t,int,int,int,int,int>;
struct Run{
 std::unique_ptr<Generator> g=std::make_unique<Generator>();Settings s;int block=480;int64_t sample=0;std::vector<Row> events;std::map<std::pair<int,int>,int> live;
 Run(int style=0){selectStyle(s,static_cast<ProfileId>(style));s.automaticDevelopment=true;s.inertia=true;s.seed=7;s.key=2;s.x=.45f;s.y=.85f;s.z=.5f;s.melody=true;s.motif=s.melodyMotif=true;s.dynamics=true;s.scene=false;s.sceneBars=0;s.density=1;}
 void process(bool playing,double ppq,int n){EventList e;{NoAllocations guard;g->process({playing,ppq,100,48000},s,n,e);}CHECK(!e.overflow);for(int i=0;i<e.size;++i){auto& a=e.events[i];events.emplace_back(sample+a.offset,a.type,a.channel,a.note,a.velocity,a.out);if(!a.type){auto& x=live[{a.channel,a.note}];if(a.velocity)CHECK(++x==1);else CHECK(--x==0);}}if(playing)sample+=n;}
 void play(double a,double b){const int64_t total=std::llround((b-a)*28800.);for(int64_t at=0;at<total;){int n=static_cast<int>(std::min<int64_t>(block,total-at));process(true,a+at/28800.,n);at+=n;}}
 void stop(double q){process(false,q,block);for(auto x:live)CHECK(!x.second);}
};
static void resume(){
 int motifs=0;
 for(int style=0;style<8;++style){Run r(style);r.play(0,29.375);auto memory=ExecutionTestAccess::memories(*r.g);motifs+=memory!=std::tuple<uint64_t,uint64_t,uint64_t>{};const auto id=ExecutionTestAccess::id(*r.g);const auto entry=ExecutionTestAccess::entry(*r.g),scene=ExecutionTestAccess::scene(*r.g);const auto heard=ExecutionTestAccess::experience(*r.g);
  r.stop(29.375);r.process(false,29.375,480);CHECK(ExecutionTestAccess::memories(*r.g)==memory);CHECK(ExecutionTestAccess::experience(*r.g)==heard);
  r.process(true,29.375,1);CHECK(ExecutionTestAccess::scene(*r.g)==scene);CHECK(ExecutionTestAccess::entry(*r.g)==entry);CHECK(ExecutionTestAccess::id(*r.g)==id);CHECK(ExecutionTestAccess::memories(*r.g)==memory);CHECK(ExecutionTestAccess::experience(*r.g)==heard);CHECK(r.g->sceneBar()>=7);
  r.play(29.375+1./28800.,32.);r.stop(32.);
 }
 CHECK(motifs>=4);
 {Run r;r.s.scene=true;r.s.entry=EntryPad;r.s.buildBars=8;r.play(0,10.375);r.stop(10.375);r.process(true,10.375,1);CHECK(r.g->sceneBar()==2);CHECK(ExecutionTestAccess::scene(*r.g)==Tick{});r.stop(10.4);}
 std::cout<<"Transport pause: eight styles preserve scene, material, motifs and learned experience; build continues\n";
}
static void starts(){
 for(int style=0;style<8;++style)for(int num:{3,4,5,7})for(float swing:{0.f,.6f}){
  Run r(style);r.s.meterNum=num;r.s.meterDen=num==4?4:8;r.s.swing=swing;
  const double start=13.375;r.process(true,start,1);CHECK(ExecutionTestAccess::scene(*r.g)==fromQuarters(start));CHECK(r.g->chordInWendung()==0);CHECK(r.g->chordRoot()==ExecutionTestAccess::opening(*r.g));
  const auto id=ExecutionTestAccess::id(*r.g);const auto span=ExecutionTestAccess::firstLength(*r.g);r.s.harmonyLock=true;r.play(start+1./28800.,start+toQuarters(span)+1./28800.);if(r.g->harmonyLockMaterial().count>1)CHECK(r.g->chordInWendung()==1);
  const double end=start+toQuarters(span)+1./28800.;r.stop(end);r.process(false,0,480);r.process(true,0,1);CHECK(ExecutionTestAccess::scene(*r.g)==Tick{});CHECK(ExecutionTestAccess::id(*r.g)==id);CHECK(r.g->chordInWendung()==0);CHECK(r.s.seed==7);r.stop(0);
 }
 for(int style=0;style<8;++style){Run r(style);r.play(0,13.375);r.stop(13.375);selectStyle(r.s,static_cast<ProfileId>((style+1)%8));r.process(false,13.375,480);r.process(true,13.375,1);CHECK(r.g->chordInWendung()==0);CHECK(ExecutionTestAccess::scene(*r.g)==fromQuarters(13.375));r.stop(13.4);
  r.s.key=9;r.process(false,13.4,480);r.process(true,13.4,1);CHECK(r.g->chordInWendung()==0);CHECK(ExecutionTestAccess::scene(*r.g)==fromQuarters(13.4));r.stop(13.5);
 }
 {Run r;r.play(0,13.375);r.stop(13.375);r.s.seed=23;r.process(true,13.375,1);CHECK(r.g->activeSeed()==23);CHECK(r.g->chordInWendung()==0);CHECK(ExecutionTestAccess::scene(*r.g)==fromQuarters(13.375));r.stop(13.4);}
 std::cout<<"Transport starts: arbitrary host position, full first chord, Home identity without new seed, style and key changes, eighth meters and swing passed\n";
}
static void intentions(){
 for(int style=0;style<8;++style){Run r(style);r.play(0,13.375);r.stop(13.375);const auto old=ExecutionTestAccess::id(*r.g);r.s.z+=.001f;
  if(ExecutionTestAccess::fits(*r.g,r.s)){r.process(true,13.375,1);CHECK(ExecutionTestAccess::scene(*r.g)==Tick{});CHECK(ExecutionTestAccess::id(*r.g)==old);r.stop(13.4);}
  bool changed=false;for(float x:{0.f,1.f})for(float y:{.2f,.95f})for(float z:{0.f,1.f})if(!changed){r.s.x=x;r.s.y=y;r.s.z=z;if(!ExecutionTestAccess::fits(*r.g,r.s)){changed=true;r.process(false,20.375,480);r.process(true,20.375,1);CHECK(ExecutionTestAccess::scene(*r.g)==fromQuarters(20.375));CHECK(r.g->chordInWendung()==0);r.stop(20.4);}}
  CHECK(changed);
 }
 // Seek inside a known, held performance keeps its origin and interprets the
 // actual target, whereas returning Home from stopped transport is a new take.
 {Run r;r.s.custom=true;for(auto& c:r.s.customChords)c.bars=0;r.s.customChords[0]={2,Min,1};r.s.customChords[1]={5,Maj,1};r.s.customChords[2]={9,Min,2};r.s.harmonyLock=true;r.play(5.375,14.375);r.stop(14.375);r.process(true,10.375,1);CHECK(ExecutionTestAccess::scene(*r.g)==fromQuarters(5.375));CHECK(r.g->chordInWendung()==1);r.stop(10.4);}
 std::cout<<"Transport intent: valid XYZ material retained; unsuitable old context re-enters at opening; known seek uses scene-relative harmony\n";
}
static std::vector<Row> partition(int block){Run r(3);r.block=block;r.play(5.375,18.375);r.stop(18.375);r.process(false,18.375,480);r.play(18.375,29.375);r.stop(29.375);r.play(0,12.);r.stop(12.);return r.events;}
int main(){NoDenormals denormals;resume();starts();intentions();auto a=partition(480),b=partition(127);CHECK(a.size()==b.size());for(size_t i=0;i<a.size();++i){auto x=a[i],y=b[i];CHECK(std::abs(std::get<0>(x)-std::get<0>(y))<=1);std::get<0>(x)=std::get<0>(y)=0;CHECK(x==y);}CHECK(a==partition(480));std::cout<<"Transport determinism, block partitions and complete note ownership passed\n";}
