#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <vector>
#include <tuple>
#include <fstream>
using namespace stromscore;using namespace stromscore::composition;using namespace stromscore::musicaltime;
namespace stromscore {struct ExecutionTestAccess {
 static auto state(const Generator& g){return std::make_tuple(g.hasWendung()?static_cast<int>(g.W().id):-1,g.curChord,g.curType,g.musicalMorph.corridor,g.musicalMorph.bass);}
 static int region(Generator& g,const Settings& s,float& t){return g.morphCorridor(s,t);}
 static auto context(Generator& g,const Settings& s){return std::make_tuple(g.padType(g.W().ch[0].type,s.z),g.protectedColoration(),g.rissAvailable(s));}
 static int stockState(const Generator& g){return g.morphStock()?g.musicalMorph.stock:-1;}
 static auto sequences(const Generator& g){return g.sequences;}
 static int familyState(const Generator& g){return g.musicalMorph.stock;}
 static Wendung projection(const Generator& g){return g.W();}
 static bool active(const Generator& g){return g.musicalMorph.active;}
 static Tick entry(const Generator& g){return g.wendungTime;}
 static void inspect(Generator& g,const Settings& s){
  const auto* old=g.cur;g.cur=&s;
  CHECK(g.hasWendung());const auto p=g.locate(g.nowTime);
  for(int i=0;i<g.numActive;++i){const auto& a=g.active[i];CHECK(a.note<=127&&a.channel>=1&&a.channel<=16);
   if(a.out==OutBassLong&&g.morphBassOwns(s))CHECK(a.note%12==(s.key+g.bassRoot(g.chordFor(p,kBass,s)))%12);
  }
  g.cur=old;
 }
};}
using Row=std::tuple<long long,int,int,int,int,int>;
struct Result {std::vector<Row> events;std::vector<std::tuple<int,int,int,int,int,int>> states;};
static Settings setting(){Settings s;selectStyle(s,ProfileId::johnBarry);s.automaticDevelopment=true;s.seed=23;s.key=2;s.dynamics=true;s.ccRange=true;
 for(int k=0;k<2;++k)for(int c=0;c<16;++c){s.ccLo[k][c]=60;s.ccHi[k][c]=127;}return s;}
static void point(Settings& s,int route,double q){
 const auto triangle=[](double q){const auto f=std::fmod(std::max(0.,q-8),64.)/32.;return float(f<=1?f:2-f);};
 float t=route%10==0?std::clamp(float((q-8)/56),0.f,1.f):route%10==1?triangle(q):route%10==2?(q<8.375?0.f:q<20.375?1.f:q<32.375?0.f:1.f):0.f;
 int pair=route/10;
 if(pair==0){s.x=.08f+.16f*t;s.y=.03f+.07f*t;s.z=.20f-.02f*t;}
 if(pair==1){s.x=.24f+.11f*t;s.y=.10f+.35f*t;s.z=.18f+.12f*t;}
 if(pair==2){s.x=.10f+.14f*t;s.y=.25f+.03f*t;s.z=.20f-.08f*t;}
 if(pair==3){s.x=.20f*t;s.y=.20f*t;s.z=0;}
 if(pair==4){s.x=t<.5f?.16f:.9f;s.y=t<.5f?.065f:.85f;s.z=t<.5f?.19f:.9f;}
}
static Result render(Settings s,int route=0,int block=512,int quarters=96,bool transport=false,float fixedZ=-1){
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();Result r;int ledger[16][128]{};
 const int total=quarters*28800;
 auto collect=[&](int at){CHECK(!out->overflow);for(int i=0;i<out->size;++i){const auto e=out->events[i];r.events.emplace_back(at+e.offset,e.type,e.channel,e.note,e.velocity,e.out);
  if(e.type)continue;int& n=ledger[e.channel-1][e.note];if(e.velocity){CHECK(n==0);n=1;}else{CHECK(n==1);n=0;}}};
 for(int at=0;at<total;){int size=std::min({block,total-at,3600-at%3600});double q=at/28800.;point(s,route,std::floor(q*8)/8.);if(fixedZ>=0)s.z=fixedZ;
  if(transport){if(q>=40&&q<48)q-=24;if(q>=64&&q<72)q-=48;}
  if(transport&&at==total/2){out->clear();g->process({false,q,100,48000},s,64,*out);collect(at);}
  out->clear();{NoAllocations guard;g->process({true,q,100,48000},s,size,*out);}collect(at);ExecutionTestAccess::inspect(*g,s);
  if((at+size)%28800==0){auto [id,ch,type,corridor,bass]=ExecutionTestAccess::state(*g);r.states.emplace_back((at+size)/28800,id,ch,type,corridor,bass);}
  at+=size;
 }
 out->clear();g->process({false,double(quarters),100,48000},s,64,*out);collect(total);
 for(auto& c:ledger)for(int n:c)CHECK(n==0);return r;
}
static void dump(const Result& r,const char* path){std::ofstream f(path);for(const auto& row:r.events){auto [sample,type,channel,note,velocity,output]=row;f<<"E,"<<sample<<','<<type<<','<<channel<<','<<note<<','<<velocity<<','<<output<<'\n';}
 for(const auto& row:r.states){auto [q,id,ch,type,corridor,bass]=row;f<<"S,"<<q<<','<<id<<','<<ch<<','<<type<<','<<corridor<<','<<bass<<'\n';}}
int main(int argc,char** argv){NoDenormals noDenormals;auto s=setting();
 if(argc==2&&std::string(argv[1])=="map"){auto g=std::make_unique<Generator>();std::cout<<"x,y,z,corridor,t\n";
  for(float z:{0.f,.2f,.3f,.6f,1.f})for(int y=0;y<=50;++y)for(int x=0;x<=50;++x){s.x=x/100.f;s.y=y/100.f;s.z=z;float t=0;int region=ExecutionTestAccess::region(*g,s,t);std::cout<<s.x<<','<<s.y<<','<<s.z<<','<<region<<','<<t<<'\n';}return 0;}
 if(argc==6&&std::string(argv[1])=="dump"){s.musicalMorphing=std::atoi(argv[2])!=0;s.mute[kGegenstimme]=true;dump(render(s,std::atoi(argv[3]),512,std::atoi(argv[4])),argv[5]);return 0;}
 auto g=std::make_unique<Generator>();float t=0;
 for(int route:{0,10,20})for(int step=0;step<=20;++step){point(s,route,8+56*step/20.);int region=ExecutionTestAccess::region(*g,s,t);CHECK(region==(route==20?0:route==10?2:1)||((route==0&&step==20||route==10&&step==0)&&region>0));}
 // The normal lower corner is reachable without an ID override, even at Z=0.
 s.x=s.y=s.z=0;CHECK(ExecutionTestAccess::region(*g,s,t)==1&&t==0);
 s.x=.32f;s.y=.12f;s.z=.15f;CHECK(ExecutionTestAccess::region(*g,s,t)==0); // H22 is not swallowed.
 for(int key=0;key<12;++key)for(int route:{0,1,2,10,11,12,30,40}){
  s=setting();s.key=key;s.melody=true;s.motif=true;
  if(key%2){s.rangeOn[0]=s.rangeOn[1]=s.rangeOn[2]=true;s.rangeLo[0]=48;s.rangeHi[0]=84;s.rangeLo[1]=24;s.rangeHi[1]=55;s.rangeLo[2]=48;s.rangeHi[2]=74;s.octave[kBass]=-1;}
  auto reference=render(s,route,3600);
  if(key==2)for(int block:{64,128,512,1024,4096}){auto partition=render(s,route,block);CHECK(reference.events==partition.events&&reference.states==partition.states);}
  auto repeated=render(s,route,1024,96,true);(void)repeated;
 }
 // Resume in a newly entered partial bass cell; the prefix must be chased,
 // without replacing the retained idea or waiting for the next regular pulse.
 {s=setting();point(s,13,0);auto player=std::make_unique<Generator>();auto out=std::make_unique<EventList>();
  int sample=0;auto advance=[&](int end){while(sample<end){int size=std::min(512,end-sample);out->clear();player->process({true,sample/28800.,100,48000},s,size,*out);sample+=size;}};
  advance(241200);point(s,12,9);advance(270000); // 8.375 input, 9.375 stop
  const auto idea=ExecutionTestAccess::state(*player);CHECK(std::get<3>(idea)==2&&std::get<4>(idea)==2);
  out->clear();player->process({false,9.375,100,48000},s,64,*out);
  out->clear();player->process({true,9.375,100,48000},s,1,*out);bool bass=false;
  for(int i=0;i<out->size;++i)bass|=out->events[i].out==OutBassLong&&!out->events[i].type&&out->events[i].velocity>0;
  CHECK(bass&&ExecutionTestAccess::state(*player)==idea);
 }
 // Exiting into the same ordinary catalog idea is not a new performance.
 {int matched=0;for(int seed=0;seed<32&&matched<4;++seed){s=setting();s.seed=seed;s.x=.35f;s.y=.45f;s.z=.3f;
   auto base=std::make_unique<Generator>();auto out=std::make_unique<EventList>();for(int sample=0;sample<10*28800;sample+=512){out->clear();base->process({true,sample/28800.,100,48000},s,std::min(512,10*28800-sample),*out);}
   for(float x:{.3f,.35f,.4f,.45f,.5f})for(float y:{.4f,.45f,.5f,.6f}){auto target=s;target.x=x;target.y=y;float t=0;if(ExecutionTestAccess::region(*base,target,t))continue;
    auto player=std::make_unique<Generator>(*base);const auto entry=ExecutionTestAccess::entry(*player);const auto old=ExecutionTestAccess::state(*player);
    out->clear();player->process({true,10,100,48000},target,1,*out);const auto now=ExecutionTestAccess::state(*player);
    if(!ExecutionTestAccess::active(*player)&&std::get<0>(now)==std::get<0>(old)){CHECK(ExecutionTestAccess::entry(*player)==entry);CHECK(std::get<1>(now)==std::get<1>(old));++matched;}
   }
  }CHECK(matched>=4);
 }
 // Returning to zero replays the bridge, not just its catalog source colour.
 // A deliberately different restored interpretation retains its own first chord.
 {s=setting();s.x=.16f;s.y=.065f;s.z=.19f;auto player=std::make_unique<Generator>();auto out=std::make_unique<EventList>();
  player->process({true,0,100,48000},s,512,*out);CHECK(std::get<2>(ExecutionTestAccess::state(*player))==Min7);
  for(int at=512;at<288000;at+=512){out->clear();player->process({true,at/28800.,100,48000},s,std::min(512,288000-at),*out);}
  out->clear();player->process({false,10,100,48000},s,64,*out);out->clear();player->process({true,0,100,48000},s,1,*out);
  CHECK(std::get<2>(ExecutionTestAccess::state(*player))==Min7);
  auto idea=player->captureInterpretation(s);idea.harmony=idea.borrowed=static_cast<WendungId>(30002);
  auto restored=std::make_unique<Generator>();restored->useInterpretationAtStart(idea);out->clear();restored->process({true,0,100,48000},s,1,*out);
  CHECK(std::get<0>(ExecutionTestAccess::state(*restored))==30002&&std::get<2>(ExecutionTestAccess::state(*restored))==Min6);
 }
 // One existing deadline, not a delayed/debounced second transition stage.
 for(int grid=0;grid<4;++grid)for(int route:{2,12}){s=setting();s.change=grid;s.mute[kGegenstimme]=true;const auto moving=render(s,route,3600,32),still=render(s,route==2?3:13,3600,32);
  const int deadline=(grid==0?9:grid==1?12:16)*28800;
  std::vector<Row> a,b;for(auto e:moving.events)if(std::get<0>(e)<deadline&&!std::get<1>(e)&&std::get<5>(e)<=OutBassLong)a.push_back(e);for(auto e:still.events)if(std::get<0>(e)<deadline&&!std::get<1>(e)&&std::get<5>(e)<=OutBassLong)b.push_back(e);CHECK(a==b);
  bool attack=false;for(auto e:moving.events)if(std::get<0>(e)==deadline&&!std::get<1>(e)&&std::get<4>(e)>0&&std::get<5>(e)==(route==2?OutPadLong:OutBassLong))attack=true;CHECK(attack);
 }
 // Reach actual colour/rhythm states independently of the catalog lottery.
 for(int seed=0;seed<32;++seed)for(int route:{0,10}){s=setting();s.seed=seed;const auto r=render(s,route,3600,72);bool middle=false,end=false;
  for(auto row:r.states){auto [q,id,ch,type,corridor,bass]=row;if(route==0){middle|=type==Min7;end|=type==Min6;}else{middle|=bass==1;end|=bass==2;}}
  CHECK(middle&&end);
 }
 // No change to profiles outside the explicitly activated M3/M4 scopes, or to the regular third route.
 for(int profile=0;profile<8;++profile){s=setting();selectStyle(s,static_cast<ProfileId>(profile));if(s.profile==ProfileId::johnBarry||s.profile==ProfileId::ennioMorricone||s.profile==ProfileId::johnCarpenter)continue;
  for(int route:{1,11,21}){auto a=render(s,route,3600,48);s.musicalMorphing=false;auto b=render(s,route,3600,48);CHECK(a.events==b.events);s.musicalMorphing=true;}}
 for(int route:{20,21,22}){s=setting();auto a=render(s,route,3600);s.musicalMorphing=false;auto b=render(s,route,3600);CHECK(a.events==b.events);}
 // Other meters and explicit/custom material remain ordinary performers.
 for(int meter:{3,5,7}){s=setting();s.meterNum=meter;s.meterDen=8;auto a=render(s,11,3600,48);s.musicalMorphing=false;CHECK(a.events==render(s,11,3600,48).events);}
 for(bool follow:{false,true})for(int pattern:{BassHeld,BassPedal,BassEighth}){s=setting();s.bassPattern=pattern;s.follow[kBass]=follow;render(s,11,1024,64);}
 std::cout<<"Barry morph: natural field access, all keys, 32 seeds, reverse/fast/exits, foreground/ranges, no allocations, partition invariance, stop/seek/loop, unchanged other styles/H10-H26/meters passed\n";return 0;
}
