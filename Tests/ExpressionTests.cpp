#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <vector>
#include <tuple>
#include <set>
#include <iostream>
using namespace stromscore;
using Row=std::tuple<long long,int,int,int,int>;
struct Result {std::vector<Row> notes,cc;};
static Result render(int style,bool enabled,int block,bool shared=false,bool drive=false,float density=1.f,int numerator=4,int denominator=4,int transport=0,bool scene=false){
 Settings s;selectStyle(s,static_cast<composition::ProfileId>(style));s.automaticDevelopment=true;
 s.x=.45f;s.y=.8f;s.z=.65f;s.melody=true;s.motif=s.melodyMotif=true;s.dynamics=enabled;s.scene=scene;s.buildBars=4;s.sceneBars=scene?8:0;s.density=density;
 s.meterNum=numerator;s.meterDen=denominator;s.swing=.6f;s.drive=drive;s.driveX=.8f;s.driveY=.4f;s.driveBars=8;
 s.ccRange=true;for(int kind=0;kind<2;++kind)for(int ch=0;ch<16;++ch){s.ccLo[kind][ch]=kind?30:20;s.ccHi[kind][ch]=kind?110:100;}
 if(shared)for(auto& channel:s.channel)channel=1;
 auto g=std::make_unique<Generator>();g->reset();Transport t;t.playing=true;t.bpm=100;EventList out;Result r;int ledger[16][128]{};
 auto collect=[&](long long sample){CHECK(!out.overflow);std::set<std::tuple<int,int,int>> unique;
  for(int i=0;i<out.size;++i){const auto& e=out.events[i];Row row{sample+e.offset,e.channel,e.note,e.velocity,e.out};
   if(e.type){CHECK(e.note==1||e.note==11);CHECK(unique.insert({e.offset,e.channel,e.note}).second);CHECK(e.velocity>=(e.note==1?20:scene?0:30)&&e.velocity<=(e.note==1?100:110));if(shared)CHECK(e.channel==1);r.cc.push_back(row);}
   else{r.notes.push_back(row);int& held=ledger[e.channel-1][e.note];if(e.velocity){CHECK(!held);held=1;}else{CHECK(held);held=0;}}
  }};
 const int total=16*115200;
 for(int at=0;at<total;){int n=std::min({block,total-at,480-at%480});t.ppq=(transport==1&&at>=8*115200?at-4*115200:at)/28800.;t.playing=!(transport==2&&at>=4*115200&&at<5*115200);out.clear();{NoAllocations guard;g->process(t,s,n,out);}collect(at);at+=n;}
 t.playing=false;out.clear();{NoAllocations guard;g->process(t,s,block,out);}collect(total);
 for(auto& channel:ledger)for(int held:channel)CHECK(!held);
 return r;
}
int main(){using namespace composition;using namespace musicaltime;
 // Actual measured coordinates, not arbitrary minimum motion requirements.
 std::set<ExpressionShape> kinds;
 for(int kind=0;kind<6;++kind){ExpressionGesture g;const auto duration=(kind==5?32:kind==4?3:8)*quarter;
  g.role(0);g.attack({},duration,80,false,true,true);g.intention(kind==1?1:kind==2?-1:0);
  auto initial=g.target({},kind!=4,kind==4,kind==0);kinds.insert(g.shape);
  for(Tick t{};t<=duration;t+=Tick{30}){const auto v=g.target(t,kind!=4,kind==4,kind==0);for(float x:v)CHECK(std::isfinite(x)&&x>=0&&x<=1);if(kind==0)CHECK(v==initial);}
 }
 CHECK(kinds.size()==6);
 // Velocity/Y must not act as a disguised expression base. The public model
 // has no XYZ argument; the same performed phrase gets the same curve.
 {ExpressionGesture a,b;a.attack({},16*quarter,20,false,true,true);b.attack({},16*quarter,127,false,true,true);
  for(Tick t{};t<=16*quarter;t+=Tick{60})CHECK(a.target(t,true,false,false)==b.target(t,true,false,false));}
 // Without an actual phrase plan, successive detached short notes do not
 // accidentally accumulate a fictitious multi-bar duration.
 {ExpressionGesture g;for(int n=0;n<8;++n){const auto at=n*quarter;g.attack(at,at+quarter/2,80,false,true,true);g.target(at,false,true,false);CHECK(g.shape==ExpressionShape::steady&&g.begin==at);}}
 // A new bound long entry may have an onset, but NEVER a release dip at a
 // provisional chord deadline while its known musical phrase continues.
 {ExpressionGesture a,b;a.attack({},8*quarter,80,true,true,true);b.attack({},32*quarter,80,true,true,true);a.phrase({},32*quarter,1);b.phrase({},32*quarter,1);
  for(Tick t{};t<8*quarter;t+=Tick{60})CHECK(a.target(t,true,false,false)==b.target(t,true,false,false));}
 {ExpressionGesture g;g.attack({},32*quarter,80,true,true,true);g.phrase({},32*quarter,1);g.target({},true,false,false);auto end=g.target(32*quarter,true,false,false);
  g.attack(32*quarter,64*quarter,80,true,false,false);g.phrase(32*quarter,64*quarter,1);CHECK(g.target(32*quarter,true,false,false)==end&&g.referenceId()==12003);
  g.target(64*quarter,true,false,false);g.attack(64*quarter,96*quarter,80,true,false,false);g.phrase(64*quarter,96*quarter,1);g.target(64*quarter,true,false,false);CHECK(g.referenceId()==12002&&g.reason()==ExpressionReason::recordedLimit);}
 // The quoted slow CC1 rise contains a source CC11 rest/reattack. A new
 // continuously sounding note gets its own measured entry, never that rest.
 {ExpressionGesture g;g.attack({},8*quarter,80,true,true,true);g.phrase({},32*quarter,1);float previous=-1;
  for(Tick t{};t<=quarter;t+=Tick{30}){const auto v=g.target(t,true,false,false);CHECK(v[1]>=previous);previous=v[1];}CHECK(g.articulationReferenceId()==12007);}
 {ExpressionGesture g;g.attack({},8*quarter,80,true,true,true);g.phrase({},32*quarter,0);g.target({},true,false,false);const auto first=g.articulationBegin();
  g.attack(8*quarter,16*quarter,80,true,true,false);g.phrase({},32*quarter,0);g.target(8*quarter,true,false,false);CHECK(g.articulationBegin()==first);}
 {ExpressionGesture g;g.attack({},8*quarter,80,true,true,true);g.released(41);CHECK(g.releasedAt(41)&&!g.releasedAt(42));}
 // Bound extension leaves elapsed coordinates untouched and later follows a
 // fresh recorded movement, rather than repeatedly multiplying toward zero.
 {ExpressionGesture g;g.attack({},8*quarter,80,true,true,true);const auto before=g.target(4*quarter,true,false,false);
  const auto id=g.referenceId();g.attack(4*quarter,16*quarter,80,true,false,false);
  CHECK(g.target(4*quarter,true,false,false)==before&&g.referenceId()==id&&g.curveEnd()==8*quarter);
  const auto boundary=g.target(8*quarter,true,false,false);CHECK(g.generation()==2&&g.reason()==ExpressionReason::continuedThought);
  auto later=g.target(12*quarter,true,false,false);CHECK(later!=boundary);
 }
 {ExpressionGesture g;g.attack({},8*quarter,80,true,true,true);g.phrase({},32*quarter,0);
  auto first=g.target(4*quarter,true,false,false);auto id=g.referenceId();
  g.attack(8*quarter,16*quarter,80,true,false,false);g.phrase({},32*quarter,0);
  CHECK(g.target(8*quarter,true,false,false)!=first&&g.referenceId()==id&&g.curveEnd()==32*quarter);}
 {ExpressionChannel channel;auto a=channel.approach({.6f,.9f},{});auto b=channel.approach({1.f,.4f},expressionPulse);CHECK(b[0]-a[0]<=ExpressionChannel::maxRate[0]*float(expressionPulse.value)/960+.00001f);}
 for(int style=0;style<8;++style){
  for(bool drive:{false,true}){auto off=render(style,false,128,false,drive),on=render(style,true,128,false,drive);CHECK(off.cc.empty()&&!on.cc.empty());if(off.notes!=on.notes){std::cerr<<"note mismatch style="<<style<<" drive="<<drive<<" off="<<off.notes.size()<<" on="<<on.notes.size()<<"\n";auto pair=std::mismatch(off.notes.begin(),off.notes.end(),on.notes.begin(),on.notes.end());auto print=[](Row r){std::cerr<<std::get<0>(r)<<","<<std::get<1>(r)<<","<<std::get<2>(r)<<","<<std::get<3>(r)<<"\n";};if(pair.first!=off.notes.end())print(*pair.first);if(pair.second!=on.notes.end())print(*pair.second);}CHECK(off.notes==on.notes);auto other=render(style,true,1024,false,drive);if(on.notes!=other.notes||on.cc!=other.cc){
   std::cerr<<"block mismatch style="<<style<<" drive="<<drive<<" notes="<<on.notes.size()<<"/"<<other.notes.size()<<" cc="<<on.cc.size()<<"/"<<other.cc.size()<<"\n";
   auto first=[](const char* label,const std::vector<Row>& a,const std::vector<Row>& b){auto pair=std::mismatch(a.begin(),a.end(),b.begin(),b.end());std::cerr<<label<<" index="<<(pair.first-a.begin())<<"\n";auto show=[](const Row& r){std::cerr<<std::get<0>(r)<<","<<std::get<1>(r)<<","<<std::get<2>(r)<<","<<std::get<3>(r)<<","<<std::get<4>(r)<<"\n";};if(pair.first!=a.end())show(*pair.first);if(pair.second!=b.end())show(*pair.second);};
   first("notes",on.notes,other.notes);first("cc",on.cc,other.cc);
  }CHECK(on.notes==other.notes&&on.cc==other.cc);}
  auto shared=render(style,true,256,true);CHECK(!shared.cc.empty());
  render(style,true,256,false,false,0.f);
 }
 for(int num:{3,5,7}){auto a=render(3,true,128,false,true,1,num,8),b=render(3,true,1024,false,true,1,num,8);CHECK(a.notes==b.notes&&a.cc==b.cc);}
 for(int transport:{1,2}){auto a=render(3,true,128,false,true,1,4,4,transport),b=render(3,true,1024,false,true,1,4,4,transport);CHECK(a.notes==b.notes&&a.cc==b.cc);}
 const auto scene=render(0,true,128,false,false,1,4,4,0,true);bool faded=false;for(auto e:scene.cc)if(std::get<2>(e)==11&&std::get<3>(e)<30)faded=true;CHECK(faded);
 auto varied=render(0,true,128);std::set<int> dynamics,expression;for(auto row:varied.cc){if(std::get<2>(row)==1)dynamics.insert(std::get<3>(row));else expression.insert(std::get<3>(row));}CHECK(dynamics.size()>3&&expression.size()>3);
 std::cout<<"Expression: measured gestures, no energy input, non-decaying continuations, articulations, eight styles, shared channels, ranges, density, drive, eighth meters, note identity and allocation/block determinism passed\n";
}
