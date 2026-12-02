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
 ExpressionGesture longTone;longTone.attack({},4*quarter,85,false);
 auto first=longTone.target({},.8f,true,false,false),middle=longTone.target(2*quarter,.8f,true,false,false),last=longTone.target(4*quarter,.8f,true,false,false);
 CHECK(middle[0]>first[0]&&middle[0]>last[0]);CHECK(middle[0]!=middle[1]);
 auto drone=longTone.target(2*quarter,.8f,true,false,true);CHECK(drone[0]<middle[0]);
 auto shortA=longTone.target({},.8f,false,false,false),shortB=longTone.target(2*quarter,.8f,false,false,false);CHECK(shortA==shortB);
 longTone.attack(quarter,5*quarter,75,true);CHECK(longTone.begin==Tick{}&&longTone.end==5*quarter);
 longTone.attack(quarter,2*quarter,70,false);CHECK(longTone.begin==quarter&&longTone.end==2*quarter);
 ExpressionChannel channel;auto a=channel.approach({.6f,.9f},{});auto b=channel.approach({1.f,.4f},expressionPulse);CHECK(b[0]-a[0]<=ExpressionChannel::maxRate[0]*float(expressionPulse.value)/960+.00001f&&a[1]-b[1]<=ExpressionChannel::maxRate[1]*float(expressionPulse.value)/960+.00001f);
 // Six musically grounded shapes, strong/quiet separation, no per-hit short swell.
 std::set<ExpressionShape> kinds;
 for(int kind=0;kind<6;++kind){ExpressionGesture g;const auto duration=(kind==5?12:4)*quarter;g.attack({},duration,kind==4?110:80,false);g.intention(kind==1?1:kind==2?-1:0);
  auto initial=g.target({},.5f,kind!=4,kind==4,kind==0);kinds.insert(g.shape);
  for(Tick t{};t<=duration;t+=Tick{30}){const auto v=g.target(t,.5f,kind!=4,kind==4,kind==0);for(float x:v)CHECK(std::isfinite(x)&&x>=0&&x<=1);if(kind==0)CHECK(v==initial);}
 }
 CHECK(kinds.size()==6);
 {ExpressionGesture g;g.attack({},4*quarter,80,false);const auto quiet=g.target(quarter,.1f,true,false,false),strong=g.target(quarter,.95f,true,false,false);CHECK(strong[0]-quiet[0]>.5f);}
 {ExpressionGesture g;g.attack({},4*quarter,80,false);const auto before=g.target(2*quarter,.7f,true,false,false);g.attack(2*quarter,8*quarter,80,true);const auto after=g.target(2*quarter,.7f,true,false,false);CHECK(before==after);}
 {ExpressionGesture g;g.attack({},quarter,80,false);g.phrase({},4*quarter,1);const auto before=g.target(2*quarter,.7f,true,false,false);g.attack(2*quarter,3*quarter,80,false);g.phrase({},4*quarter,1);CHECK(g.target(2*quarter,.7f,true,false,false)==before);}
 {ExpressionGesture g;g.attack({},4*quarter,80,false);const auto before=g.target(4*quarter,.7f,true,false,false);g.attack(4*quarter,8*quarter,80,true);g.phrase(4*quarter,8*quarter,1);CHECK(g.target(4*quarter,.7f,true,false,false)==before);}
 for(int style=0;style<8;++style){
  for(bool drive:{false,true}){auto off=render(style,false,128,false,drive),on=render(style,true,128,false,drive);CHECK(off.cc.empty()&&!on.cc.empty());if(off.notes!=on.notes){std::cerr<<"note mismatch style="<<style<<" drive="<<drive<<" off="<<off.notes.size()<<" on="<<on.notes.size()<<"\n";auto pair=std::mismatch(off.notes.begin(),off.notes.end(),on.notes.begin(),on.notes.end());auto print=[](Row r){std::cerr<<std::get<0>(r)<<","<<std::get<1>(r)<<","<<std::get<2>(r)<<","<<std::get<3>(r)<<"\n";};if(pair.first!=off.notes.end())print(*pair.first);if(pair.second!=on.notes.end())print(*pair.second);}CHECK(off.notes==on.notes);auto other=render(style,true,1024,false,drive);CHECK(on.notes==other.notes&&on.cc==other.cc);}
  auto shared=render(style,true,256,true);CHECK(!shared.cc.empty());
  render(style,true,256,false,false,0.f);
 }
 for(int num:{3,5,7}){auto a=render(3,true,128,false,true,1,num,8),b=render(3,true,1024,false,true,1,num,8);CHECK(a.notes==b.notes&&a.cc==b.cc);}
 for(int transport:{1,2}){auto a=render(3,true,128,false,true,1,4,4,transport),b=render(3,true,1024,false,true,1,4,4,transport);CHECK(a.notes==b.notes&&a.cc==b.cc);}
 const auto scene=render(0,true,128,false,false,1,4,4,0,true);bool faded=false;for(auto e:scene.cc)if(std::get<2>(e)==11&&std::get<3>(e)<30)faded=true;CHECK(faded);
 auto varied=render(0,true,128);std::set<int> dynamics,expression;for(auto row:varied.cc){if(std::get<2>(row)==1)dynamics.insert(std::get<3>(row));else expression.insert(std::get<3>(row));}CHECK(dynamics.size()>3&&expression.size()>3);
 std::cout<<"Expression: gestures, articulations, eight styles, shared channels, ranges, density, drive, eighth meters, note identity and allocation/block determinism passed\n";
}
