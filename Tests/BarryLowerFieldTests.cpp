#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <map>
#include <tuple>
#include <vector>
using namespace stromscore;using namespace stromscore::composition;using namespace stromscore::musicaltime;
namespace stromscore {struct ExecutionTestAccess{
 static void prime(Generator& g,const Settings& s,int index){g.current=index;g.genre=s.genre;g.lastProfile=s.profile;g.meter=Meter::from(4,4);g.phraseBars=8;}
 #if defined(STROMSCORE_BARRY_LOCAL_TEST_B)
 static void phraseConsumesGesture(Generator& g,const Settings& s){g.cur=&s;g.sourceXYMove=true;CHECK(!g.maybeSwitch(Tick{},g.locate(Tick{}),s));CHECK(!g.sourceXYMove);g.cur=nullptr;}
 #endif
 static float retention(const Generator& g,const Settings& s,bool xy){
 #if defined(STROMSCORE_BARRY_LOCAL_TEST_B)
  return g.movementRetention(s,xy);
 #else
  (void)xy;return g.movementRetention(s);
 #endif
 }
};}
static void data(){
 struct Entry{int id;float x,y,z,preference;};
 for(auto expected:{Entry{30001,.08f,.03f,.20f,1.f},Entry{30002,.24f,.10f,.18f,1.f},Entry{30010,.10f,.25f,.20f,1.6f},Entry{30026,.24f,.28f,.12f,1.3f},Entry{30036,.35f,.30f,.20f,1.3f},Entry{30022,.32f,.12f,.15f,1.3f}}){
  int index=wendungIndex(GenreScore,static_cast<WendungId>(expected.id),ProfileId::johnBarry);CHECK(index>=0);const auto& w=wendungAt(GenreScore,index,ProfileId::johnBarry);
  CHECK(w.x==expected.x&&w.y==expected.y&&w.z==expected.z);CHECK(harmonicPreference(ProfileId::johnBarry,w.id)==expected.preference);
 }
 CHECK(wendungCount(GenreScore,ProfileId::johnBarry)==46);
 for(int i=0;i<46;++i){const auto& w=wendungAt(GenreScore,i,ProfileId::johnBarry);auto original=std::find_if(harmonyTemplates.begin(),harmonyTemplates.end(),[&](const auto& t){return t.id==w.id;});CHECK(original!=harmonyTemplates.end());CHECK(w.n==original->count&&w.coloration==original->coloration);
  for(int k=0;k<w.n;++k)CHECK(w.ch[k].root==original->chords[k].root&&w.ch[k].type==original->chords[k].type&&w.ch[k].bass==original->chords[k].bass&&w.ch[k].bars==original->chords[k].bars);
 }
 std::cout<<"Barry V9: six profile anchors, four preference changes; 46 original IDs/chords/bass/durations/colours retained\n";
}
static void scope(){
 auto g=std::make_unique<Generator>();Settings s;selectStyle(s,ProfileId::johnBarry);s.automaticDevelopment=true;s.x=s.y=.2f;
 for(int profile=0;profile<8;++profile){selectStyle(s,static_cast<ProfileId>(profile));for(int i=0;i<wendungCount(s.genre,s.profile);++i){ExecutionTestAccess::prime(*g,s,i);CHECK(ExecutionTestAccess::retention(*g,s,false)==.5f);
 #if defined(STROMSCORE_BARRY_LOCAL_TEST_B)
  if(profile==1&&wendungAt(s.genre,i,s.profile).n==1){CHECK(std::abs(ExecutionTestAccess::retention(*g,s,true)-.8f)<1e-6f);continue;}
 #endif
  CHECK(ExecutionTestAccess::retention(*g,s,true)==.5f);
 }}
 selectStyle(s,ProfileId::johnBarry);ExecutionTestAccess::prime(*g,s,wendungIndex(s.genre,static_cast<WendungId>(30001),s.profile));
 #if defined(STROMSCORE_BARRY_LOCAL_TEST_B)
 ExecutionTestAccess::phraseConsumesGesture(*g,s);
 s.x=.425f;CHECK(std::abs(ExecutionTestAccess::retention(*g,s,true)-.65f)<1e-6f);
 s.x=.5f;CHECK(ExecutionTestAccess::retention(*g,s,true)==.5f);s.x=.2f;
 #endif
 s.custom=true;CHECK(ExecutionTestAccess::retention(*g,s,true)==.5f);s.custom=false;s.customField=true;CHECK(ExecutionTestAccess::retention(*g,s,true)==.5f);s.customField=false;
 s.harmonyLock=true;CHECK(ExecutionTestAccess::retention(*g,s,true)==.5f);s.harmonyLock=false;s.automaticDevelopment=false;CHECK(ExecutionTestAccess::retention(*g,s,true)==ExecutionTestAccess::retention(*g,s,false));
 std::cout<<"Barry release scope: stationary versus all multi-chord catalogue entries, all eight styles, no XY gesture, Hold, Custom, automatic mode and local fade checked\n";
}
using Row=std::tuple<int64_t,int,int,int,int,int>;
static std::vector<Row> render(int block,int key,bool hold){auto g=std::make_unique<Generator>();Settings s;selectStyle(s,ProfileId::johnBarry);s.automaticDevelopment=true;s.inertia=true;s.seed=23;s.key=key;s.density=1;s.scene=false;s.sceneBars=0;s.melody=true;s.motif=s.melodyMotif=true;s.dynamics=true;s.harmonyLock=hold;
 std::vector<Row> result;std::map<std::pair<int,int>,int> live;int64_t sample=0;const int64_t total=32LL*115200;
 for(int64_t at=0;at<total;){int n=static_cast<int>(std::min<int64_t>({block,total-at,3600-at%3600}));const auto step=at/3600*3600;float phase=static_cast<float>(std::min<int64_t>(step,16LL*115200))/(16.f*115200);s.x=s.y=.35f*phase;s.z=0;
  if(step>=20LL*115200&&step<24LL*115200)s.mute[kBass]=true;else s.mute[kBass]=false;
  double q=at/28800.;if(at>=16LL*115200&&at<24LL*115200)q-=16;EventList e;{NoAllocations guard;g->process({true,q,100,48000},s,n,e);}CHECK(!e.overflow);
  for(int i=0;i<e.size;++i){const auto& v=e.events[i];result.emplace_back(sample+v.offset,v.type,v.channel,v.note,v.velocity,v.out);if(!v.type){auto& count=live[{v.channel,v.note}];if(v.velocity)CHECK(++count==1);else CHECK(--count==0);}}
  sample+=n;at+=n;
 }
 EventList e;g->process({false,128,100,48000},s,480,e);for(int i=0;i<e.size;++i){const auto& v=e.events[i];result.emplace_back(sample+v.offset,v.type,v.channel,v.note,v.velocity,v.out);if(!v.type&&!v.velocity)CHECK((--live[{v.channel,v.note}]==0));}for(auto p:live)CHECK(p.second==0);CHECK(!result.empty());return result;
}
int main(){NoDenormals noDenormals;data();scope();for(int key=0;key<12;++key)for(bool hold:{false,true}){auto a=render(480,key,hold),b=render(127,key,hold);CHECK(a.size()==b.size());for(size_t i=0;i<a.size();++i){auto x=a[i],y=b[i];CHECK(std::abs(std::get<0>(x)-std::get<0>(y))<=1);std::get<0>(x)=std::get<0>(y)=0;CHECK(x==y);}CHECK(a==render(480,key,hold));}std::cout<<"Barry actual MIDI: twelve keys, field gestures, stopped release, warm loop/seek, bass Mute, Hold, deterministic partitions and no allocations/hanging claims passed\n";}
