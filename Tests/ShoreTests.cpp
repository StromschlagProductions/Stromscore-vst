#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <vector>
#include <tuple>
#include <set>
#include <fstream>
using namespace stromscore;
using namespace stromscore::composition;
namespace stromscore {struct ExecutionTestAccess {
 static void observe(const Generator& g,std::set<int>& figures,std::set<unsigned>& motifs){
  for(const auto& u:g.layerUses)if(u.source)figures.insert(u.source->id);
  for(int o:{OutMelody,OutCounter}){auto id=g.voice(o).motif.material(g.motifCatalog).vocabularyId;if(id)motifs.insert(id);}
 }
 static int ordinal(const Generator& g){return g.musicalMorph.corridor;}
};}
using Row=std::tuple<int64_t,int,int,int,int,int>;
struct Result {std::vector<Row> events;std::set<int> figures;std::set<unsigned> motifs;std::set<int> harmonies;int ons[9]{};bool morph=false;};
static Result render(Settings s,int block,int quarters=64,bool moving=false){
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();Result r;int ledger[16][128]{};
 auto add=[&](int64_t sample){for(int i=0;i<out->size;++i){const auto e=out->events[i];r.events.emplace_back(sample+e.offset,e.type,e.channel,e.note,e.velocity,e.out);if(e.type)continue;
  int& n=ledger[e.channel-1][e.note];if(e.velocity){CHECK(!n);n=1;++r.ons[e.out];}else{CHECK(n);n=0;}}};
 const int64_t total=int64_t(quarters)*28800;
 for(int64_t at=0;at<total;){int n=int(std::min<int64_t>({block,total-at,28800-at%28800}));const auto q=at/28800;
  if(moving){const auto phase=q%48;const float t=phase<24?phase/23.f:(47-phase)/23.f;s.x=t;s.y=.02f+.92f*t;}
  out->clear();{NoAllocations guard;g->process({true,double(at)/28800.,100,48000},s,n,*out);}CHECK(!out->overflow);add(at);
  ExecutionTestAccess::observe(*g,r.figures,r.motifs);r.harmonies.insert(g->wendung());r.morph|=ExecutionTestAccess::ordinal(*g)>0;at+=n;
 }
 out->clear();g->process({false,double(quarters),100,48000},s,64,*out);add(total);for(auto& channel:ledger)for(int n:channel)CHECK(!n);return r;
}
static Settings setting(float x,float y,float z){Settings s;selectStyle(s,ProfileId::howardShore);s.x=x;s.y=y;s.z=z;s.seed=23;s.key=0;s.melody=true;s.melodyMotif=true;s.motif=true;s.automaticDevelopment=true;s.change=ChangeBeat;return s;}
int main(int argc,char** argv){NoDenormals denormals;
 CHECK(compositionProfiles.size()==9&&customStyleIndex==9);CHECK(wendungCount(GenreScore,ProfileId::howardShore)==50);
 for(const auto& f:shore::figures)CHECK(valid(f));for(const auto& m:shore::motifs){CHECK(m.count>0&&m.count<=8&&m.contextCount>0);for(int i=0;i<m.contextCount;++i)CHECK(m.contexts[i].harmony);}
 // Source functions address the exact authored voicing; additional melody permissions are local.
 for(const auto& m:shore::motifs)for(int key=0;key<12;++key){const auto c=m.contexts[0];auto result=authoredPitchMask(m,transposePitchMask(c.harmony,key),c.bass+key,key,{});unsigned expected=c.harmony;for(int i=0;i<m.contextCount;++i)if(m.contexts[i].harmony==c.harmony&&m.contexts[i].bass==c.bass)expected|=m.contexts[i].melodic;CHECK(result==transposePitchMask(expected,key));CHECK(!authoredPitchMask(m,0xFFF,key,key,{}));}
 std::set<int> encountered;std::set<unsigned> motifs;int hits[9]{};int quiet=0;
 std::ofstream report;if(argc>1){report.open(argv[1]);report<<"x,y,z,LF,KF,LB,KB,AR,TU,ST,GS,HM,figures,motifs,harmonies\n";}
 // Natural selection, no forced catalog index: whole field including quiet edges.
 for(float x:{0.f,.2f,.4f,.6f,.8f,1.f})for(float y:{0.f,.05f,.15f,.35f,.6f,.85f,1.f})for(float z:{0.f,.5f,1.f}){
  auto s=setting(x,y,z);auto r=render(s,512,32);int total=0;for(int o=0;o<9;++o){hits[o]+=r.ons[o];total+=r.ons[o];}if(y==0&&total)++quiet;CHECK(total>0);encountered.insert(r.figures.begin(),r.figures.end());motifs.insert(r.motifs.begin(),r.motifs.end());
  if(report){report<<x<<','<<y<<','<<z;for(int n:r.ons)report<<','<<n;report<<','<<r.figures.size()<<','<<r.motifs.size()<<','<<r.harmonies.size()<<'\n';}
 }
 for(int key=0;key<12;++key){auto s=setting(.3f,.6f,0);s.key=key;CHECK(render(s,64,32,true).events==render(s,1024,32,true).events);}
 for(int meter:{3,5,7})for(float swing:{0.f,.6f}){auto s=setting(.7f,.5f,.5f);s.meterNum=meter;s.meterDen=8;s.swing=swing;CHECK(render(s,128,24).events==render(s,1024,24).events);}
 for(bool follow:{false,true})for(bool manual:{false,true}){auto s=setting(.24f,.6f,.5f);s.follow[kBass]=follow;s.follow[kArp]=follow;if(manual){s.bassPattern=BassQuarter;s.arpFigure=ArpDown;s.padPattern=PadStabs;}CHECK(render(s,128,48,true).events==render(s,1024,48,true).events);}
 for(float z:{0.f,.5f,1.f}){auto s=setting(.5f,.7f,z);s.swing=.6f;auto a=render(s,64,64,true),b=render(s,512,64,true);CHECK(a.events.size()==b.events.size());
  // The host sample grid can round a swung edge by one sample; the musical
  // 960-PPQ timestamp and every MIDI datum must still be identical.
  for(size_t i=0;i<a.events.size();++i){auto& x=a.events[i];auto& y=b.events[i];CHECK(std::abs(std::get<0>(x)-std::get<0>(y))<=1);std::get<0>(x)=std::llround(std::get<0>(x)/30.);std::get<0>(y)=std::llround(std::get<0>(y)/30.);}CHECK(a.events==b.events);
 }
 CHECK(quiet==18);CHECK(encountered.size()>5);CHECK(!motifs.empty());CHECK(hits[OutArp]>0&&hits[OutBassLong]>0&&hits[OutBassShort]>0&&hits[OutPadLong]>0&&hits[OutMelody]>0);
 std::cout<<"actual figure IDs=";for(int id:encountered)std::cout<<id<<',';std::cout<<" actual motif IDs=";for(unsigned id:motifs)std::cout<<id<<',';std::cout<<'\n';
 // Actual source ownership survives stop, warm jumps, profile changes and
 // narrow user ranges; every physical note is finally released.
 {auto s=setting(.3f,.6f,.5f);auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();int open[16][128]{};
  for(int section=0;section<12;++section){const bool playing=section!=2&&section!=6;const double q=section==3?0:section==7?45.375:section==9?8:section*2.;
   if(section==6)selectStyle(s,ProfileId::johnBarry);if(section==7)selectStyle(s,ProfileId::howardShore);
   s.rangeOn[kArp]=true;s.rangeLo[kArp]=48;s.rangeHi[kArp]=74;
   out->clear();{NoAllocations guard;g->process({playing,q,100,48000},s,512,*out);}for(int i=0;i<out->size;++i){auto e=out->events[i];if(e.type)continue;int& balance=open[e.channel-1][e.note];if(e.velocity){CHECK(!balance);balance=1;}else{CHECK(balance);balance=0;}}
  }
  out->clear();g->process({false,0,100,48000},s,64,*out);for(int i=0;i<out->size;++i){auto e=out->events[i];if(!e.type){CHECK(!e.velocity);CHECK(open[e.channel-1][e.note]);open[e.channel-1][e.note]=0;}}for(auto& channel:open)for(int n:channel)CHECK(!n);
 }
 std::cout<<"Shore natural production grid: 126 positions, all audible; quiet="<<quiet<<" actual rhythm figures="<<encountered.size()<<" actual motif sources="<<motifs.size()<<" roles=";for(int n:hits)std::cout<<n<<',';std::cout<<"\nkeys, odd meters, swing, auto/manual, Follow, block equivalence, balanced physical ownership and allocation-free process passed\n";
}
