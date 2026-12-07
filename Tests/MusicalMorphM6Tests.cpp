#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <vector>
#include <tuple>
#include <chrono>
using namespace stromscore;
namespace stromscore {struct ExecutionTestAccess{
 static int bass(Generator& g){const auto* saved=g.cur;g.cur=&*g.previousSettings;const int result=g.chooseBass(*g.previousSettings,g.locate(g.nowTime).phrase);g.cur=saved;return result;}
 static uint64_t relation(const Generator& g){return g.musicalMorph.customRequest.relation;}
};}
struct Point {float x=0,y=0;composition::CustomIdentity material;};
static composition::CustomIdentity capture(int profile,float y){Settings s;selectStyle(s,composition::ProfileId(profile));s.x=.3f;s.y=y;s.z=0;s.key=2;s.seed=23;s.automaticDevelopment=true;
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();composition::CustomIdentity last;
 for(int at=0;at<16*28800;at+=512){out->clear();{NoAllocations guard;g->process({true,at/28800.,100,48000},s,512,*out);}auto f=g->captureCustomIdentity(s);if(f.valid())last=f;}CHECK(last.valid());return last;}
using Row=std::tuple<int,int,int,int,int,int>;
static std::vector<Row> play(const std::vector<Point>& points,int block,int grid,int key=2,float swing=0,bool manual=false,bool follow=true){
 const auto plan=composition::prepareCustomMorph(points);CHECK(!plan.edges.empty());Settings s;s.customField=true;s.key=key;s.seed=23;s.automaticDevelopment=true;s.change=grid;s.swing=swing;s.z=0;s.melody=true;s.follow[kBass]=follow;
 if(manual){s.bassPattern=BassQuarter;s.padPattern=PadStabs;}
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();int ledger[16][128]{};std::vector<Row> result;bool observedHalf=false,capturedHalf=false;uint64_t beforeHeld=0;const auto first=points[0].material;
 for(int at=0;at<32*28800;){int n=std::min({block,32*28800-at,3600-at%3600});const double q=at/28800.;s.x=q<7.375?.1f:q<8.375?.38f:q<16.375?.1f:q<24.375?.9f:.1f;s.y=.1f;
  int owner=0;float best=1e20f;for(int i=0;i<int(points.size());++i){const float dx=points[i].x-s.x,dy=points[i].y-s.y;if(dx*dx+dy*dy<best){best=dx*dx+dy*dy;owner=i;}}
  s.favorite=points[owner].material;out->clear();{NoAllocations guard;s.customMorph=composition::queryCustomMorph(points,plan,owner,s.x,s.y);g->process({true,q,100,48000},s,n,*out);}CHECK(!out->overflow);
  for(int i=0;i<out->size;++i){auto e=out->events[i];result.emplace_back(at+e.offset,e.type,e.channel,e.note,e.velocity,e.out);if(e.type)continue;int& balance=ledger[e.channel-1][e.note];if(e.velocity){CHECK(!balance);balance=1;}else{CHECK(balance);balance=0;}}
  if(grid==0&&!manual&&follow&&q>=8&&q<8.375){CHECK(g->customIdentityInUse()==first.id);CHECK(ExecutionTestAccess::bass(*g)==BassHalf);observedHalf=true;auto f=g->captureCustomIdentity(s);if(f.valid()&&f.idea.bass==BassHalf){CHECK(f.id==composition::customIdentityHash(f));CHECK(f.x==first.x&&f.y==first.y);capturedHalf=true;}}
  if(grid==0&&!manual&&follow&&q>=8.75&&q<9)beforeHeld=g->customObservationSerial();
  if(grid==0&&!manual&&follow&&q>=9&&q<9.375){auto f=g->captureCustomIdentity(s);CHECK(f.valid()&&f.idea.bass==BassHeld);if(q==9)CHECK(beforeHeld!=g->customObservationSerial());}
  CHECK(composition::customIdentityHash(points[0].material)==first.id);at+=n;
 }
 if(grid==0&&!manual&&follow)CHECK(observedHalf&&capturedHalf);
 out->clear();g->process({false,32,100,48000},s,128,*out);for(int i=0;i<out->size;++i){auto e=out->events[i];result.emplace_back(32*28800+e.offset,e.type,e.channel,e.note,e.velocity,e.out);if(!e.type){CHECK(!e.velocity);CHECK(ledger[e.channel-1][e.note]);ledger[e.channel-1][e.note]=0;}}
 for(auto& c:ledger)for(int n:c)CHECK(!n);return result;
}
int main(){NoDenormals denormals;
 const auto a=capture(0,.2f),b=capture(3,.85f),c=capture(7,.2f),d=capture(6,.5f),e=capture(4,.85f);
 std::vector<Point> field{{.1f,.1f,a},{.9f,.1f,b},{.45f,.85f,c},{.9f,.9f,d},{.05f,.8f,e}};
 // The selected prepared edge is evaluated at the actual internal drive
 // position, not at a stale previous-block preview of that position.
 {const auto prepared=composition::prepareCustomMorph(field);Settings s;s.customField=true;s.favorite=a;s.customMorph=composition::queryCustomMorph(field,prepared,0,.11f,.1f);s.x=s.y=.1f;s.drive=true;s.driveFrom=0;s.driveBars=12;s.driveX=.9f;s.driveY=.1f;s.change=ChangeBeat;s.key=2;s.seed=23;s.automaticDevelopment=true;
  auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();bool checked=false;for(int at=0;at<17*28800;at+=512){out->clear();{NoAllocations guard;g->process({true,at/28800.,100,48000},s,512,*out);}if(at==16*28800){CHECK(ExecutionTestAccess::bass(*g)==BassHalf);checked=true;}}CHECK(checked);}
 const auto hash=composition::customMorphFingerprint(field);const auto plan=composition::prepareCustomMorph(field);CHECK(!plan.edges.empty());
 bool firstPair=false;for(auto edge:plan.edges)if(edge.from==0&&edge.to==1){CHECK(edge.states[0].bass==BassHeld&&edge.states[1].bass==BassHalf&&edge.states[2].bass==BassEighth);firstPair=true;}CHECK(firstPair);
 auto changed=field;changed[0].material.harmony.chords[0].root=(changed[0].material.harmony.chords[0].root+1)%12;changed[0].material.id=composition::customIdentityHash(changed[0].material);CHECK(composition::customMorphFingerprint(changed)!=hash); // same catalog ID, different actual saved harmony
 for(int key=0;key<12;++key)play(field,512,0,key);
 for(int grid:{0,1,2,3})for(float swing:{0.f,.6f})for(bool manual:{false,true})for(bool follow:{false,true}){auto left=play(field,128,grid,2,swing,manual,follow),right=play(field,1024,grid,2,swing,manual,follow);CHECK(left==right);}
 for(int size:{3,5,10,20,30,50,100}){std::vector<Point> large;const int side=int(std::ceil(std::sqrt(size)));for(int i=0;i<size;++i)large.push_back({float(i%side)/side,float(i/side)/side,field[i%field.size()].material});auto begin=std::chrono::steady_clock::now();auto prepared=composition::prepareCustomMorph(large);const auto micros=std::chrono::duration_cast<std::chrono::microseconds>(std::chrono::steady_clock::now()-begin).count();CHECK(prepared.edges.size()<=3*large.size());
  {NoAllocations guard;for(int i=0;i<size;++i)composition::queryCustomMorph(large,prepared,i,large[i].x,large[i].y);}std::cout<<"prepare points="<<size<<" edges="<<prepared.edges.size()<<" microseconds="<<micros<<'\n';}
 std::cout<<"M6 real remembered mixed field, immutable source/actual stored harmony fingerprints, actual remembered intermediate, keys, grids, Swing, manual/Follow, blocks, physical ledger and no RT allocation passed\n";
}
