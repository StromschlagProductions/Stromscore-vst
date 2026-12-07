#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <vector>
#include <tuple>
#include <fstream>
using namespace stromscore;
using namespace stromscore::composition;
namespace stromscore {struct ExecutionTestAccess {
 static bool harmonic(const Generator& g){return g.musicalMorph.customHarmonicActive;}
 static Wendung harmony(const Generator& g){return g.W();}
 static auto origin(const Generator& g){return g.wendungTime;}
};}
struct Point {float x=0,y=0;CustomIdentity material;};
static CustomIdentity capture(bool right,bool custom=false,int profile=1,float address=-1){
 Settings s;selectStyle(s,ProfileId(profile));s.x=address>=0?address:right?.24f:.08f;s.y=right?.10f:.03f;s.z=0;s.key=2;s.seed=23;s.automaticDevelopment=true;
 if(custom){s.x=.3f;s.y=.1f;s.custom=true;for(auto& c:s.customChords)c.bars=0;s.customChords[0]={2,right?Min6:MinMaj7,4};s.customChords[1]={7,right?Maj:Min,4};}
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();CustomIdentity f;
 for(int at=0;at<16*28800;at+=512){out->clear();{NoAllocations guard;g->process({true,at/28800.,100,48000},s,512,*out);}auto value=g->captureCustomIdentity(s);if(value.valid())f=value;}
 CHECK(f.valid());return f;
}
using Row=std::tuple<int,int,int,int,int,int>;
static std::vector<Row> render(const std::vector<Point>& points,int key=2,int block=512,int mode=0,bool prepared=true,int grid=0,float swing=0){
 auto plan=prepareCustomMorph(points);CHECK(plan.edges.size()==1&&plan.edges[0].harmony.count==points[0].material.harmony.count);
 Settings s;s.customField=true;s.key=key;s.seed=23;s.automaticDevelopment=true;s.change=grid;s.swing=swing;s.z=0;s.dynamics=true;
 if(mode==1)s.padPattern=PadStabs;if(mode==2)s.follow[kFlaeche]=false;
 if(mode==6){s.octave[kFlaeche]=-2;s.rangeOn[0]=true;s.rangeLo[0]=36;s.rangeHi[0]=72;}
 if(mode==7)s.channel[OutBassLong]=s.channel[OutPadLong];
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();std::vector<Row> rows;int ledger[16][128]{};bool middle=false,destination=false,returned=false;uint64_t initial=customIdentityHash(points[0].material);int heldType=-1;
 auto collect=[&](int at){CHECK(!out->overflow);for(int i=0;i<out->size;++i){const auto& e=out->events[i];rows.emplace_back(at+e.offset,e.type,e.channel,e.note,e.velocity,e.out);if(e.type)continue;int& n=ledger[e.channel-1][e.note];if(e.velocity){CHECK(!n);n=1;}else{CHECK(n);n=0;}}};
 for(int at=0;at<64*28800;){int n=std::min({block,64*28800-at,3600-at%3600});const double q=at/28800.;float t=q<8?0:q<24?float((q-8)/16):q<32?1:q<48?float((48-q)/16):0;
  if(mode==3)t=q<8.375?0:q<32.375?1:0;
  s.x=.1f+.8f*t;s.y=.1f;s.favorite=points[t>=.5f?1:0].material;
  s.harmonyLock=mode==4&&q>=17&&q<26;
  s.customMorph=prepared&&!s.harmonyLock?queryCustomMorph(points,plan,t>=.5f?1:0,s.x,s.y):CustomMorphRequest{};
  out->clear();{NoAllocations guard;g->process({true,mode==5&&q>=32?q-20:q,100,48000},s,n,*out);}collect(at);
  if(prepared&&mode==4&&q>=17&&q<26){const int type=ExecutionTestAccess::harmony(*g).ch[0].type;if(heldType<0)heldType=type;CHECK(type==heldType);CHECK(g->harmonyLockMaterial().chords[0].type==heldType);}
  if(prepared&&mode==0){CHECK(ExecutionTestAccess::harmonic(*g));const auto w=ExecutionTestAccess::harmony(*g);
   for(int i=0;i<w.n;++i){CHECK(w.ch[i].root==points[0].material.harmony.chords[i].root);CHECK(w.ch[i].bars==points[0].material.harmony.chords[i].bars);CHECK(w.ch[i].bass==points[0].material.harmony.chords[i].bass);}
   CHECK(ExecutionTestAccess::origin(*g)==musicaltime::Tick{});
   middle|=w.ch[0].type==Min7;destination|=w.ch[0].type==Min6;returned|=q>48&&w.ch[0].type==MinMaj7;
  }
  CHECK(customIdentityHash(points[0].material)==initial);at+=n;
 }
 out->clear();g->process({false,64,100,48000},s,128,*out);collect(64*28800);for(auto& channel:ledger)for(int n:channel)CHECK(!n);
 if(prepared&&mode==0)CHECK(middle&&destination&&returned);return rows;
}
int main(){NoDenormals denormals;
 const auto a=capture(false),b=capture(true);std::cout<<"heard "<<int(a.harmony.source)<<":"<<a.harmony.chords[0].type<<" -> "<<int(b.harmony.source)<<":"<<b.harmony.chords[0].type<<'\n';
 CHECK(a.harmony.chords[0].type==MinMaj7&&b.harmony.chords[0].type==Min6);
 std::vector<Point> field{{.1f,.1f,a},{.9f,.1f,b}};CHECK(prepareCustomHarmony(a,b).count==1);
 auto altered=b;altered.harmony.chords[0].bars++;CHECK(!prepareCustomHarmony(a,altered).count);
 altered=b;altered.harmony.chords[0].bass=7;CHECK(!prepareCustomHarmony(a,altered).count);
 altered=b;altered.harmony.chords[0].root=1;CHECK(!prepareCustomHarmony(a,altered).count);
 altered=b;altered.harmony.chords[0].type=Dim7;CHECK(!prepareCustomHarmony(a,altered).count);
 altered=b;altered.explicitStyles|=1;CHECK(!prepareCustomHarmony(a,altered).count);
 altered=b;altered.idea.sequences[1]=123;CHECK(!prepareCustomHarmony(a,altered).count);
 auto changed=field;changed[0].material.harmony.chords[0].type=Min7;CHECK(customMorphFingerprint(changed)!=customMorphFingerprint(field)); // even with unchanged ID
 for(int key=0;key<12;++key)render(field,key);
 for(int mode=0;mode<8;++mode)for(int grid:{0,1,2,3})for(float swing:{0.f,.6f})CHECK(render(field,2,128,mode,true,grid,swing)==render(field,2,1024,mode,true,grid,swing));
 // The phase proof uses the FULL actual remembered two-chord progressions,
 // with different source profiles, equal durations and harmonic anchors.
 const auto c=capture(false,true,0),d=capture(true,true,1);CHECK(c.idea.profile!=d.idea.profile);CHECK(c.harmony.count==2&&d.harmony.count==2);
 CHECK(prepareCustomHarmony(c,d).count==2);render({{.1f,.1f,c},{.9f,.1f,d}});
 // No plan: byte-identical ordinary execution, irrespective of relation discovery.
 for(int mode:{1,2})CHECK(render(field,2,512,mode,true)==render(field,2,512,mode,false));
 std::cout<<"actual remembered colour families, full saved phases/bass, mixed profiles, reverse, keys, grids, Swing, Hold, manual/Follow, blocks, physical ledger, zero RT allocations passed\n";
}
