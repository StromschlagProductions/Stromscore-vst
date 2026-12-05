// Reuse the normal input/physical ownership/NoAllocations fixture, not a
// forced material assignment or a second model of the product planner.
#define main acceptedMorphRegressionMain
#include "BarryMorphTests.cpp"
#undef main
int main(){NoDenormals noDenormals;auto s=setting();auto g=std::make_unique<Generator>();
 // The entire local XY map and approach coordinate are independent of Z,
 // including competition with ordinary material and the regular control pair.
 int colour=0,bass=0,ordinary=0;
 for(int y=0;y<=50;++y)for(int x=0;x<=50;++x){s.x=x/100.f;s.y=y/100.f;s.z=0;float expected=0;
  int relation=ExecutionTestAccess::region(*g,s,expected);colour+=relation==1;bass+=relation==2;ordinary+=relation==0;
  for(float z:{.2f,.3f,.6f,.75f,.8f,1.f}){s.z=z;float actual=0;CHECK(ExecutionTestAccess::region(*g,s,actual)==relation);CHECK(actual==expected);}
 }CHECK(colour&&bass&&ordinary);
 // Raw colour states and bass articulations are actually performed through
 // normal AUTO input at zero, moderate and extreme unrest, in all keys.
 for(int key=0;key<12;++key)for(float z:{0.f,.3f,.6f,.8f,1.f})for(int route:{0,10}){
  s=setting();s.key=key;auto r=render(s,route,3600,72,false,z);bool middle=false,target=false;
  for(auto row:r.states){auto [q,id,ch,type,region,cell]=row;
   if(route==0){middle|=region==1&&type==Min7;target|=region==1&&type==Min6;}
   else{middle|=region==2&&cell==1;target|=region==2&&cell==2;}}
  CHECK(middle&&target);
 }
 // Direction reversal, jumps, lower corner, Follow and explicit bass choices:
 // deterministic physical events under different execution partitions.
 for(float z:{0.f,.6f,1.f})for(int route:{1,2,11,12,30,40}){
  s=setting();s.melody=true;s.motif=true;auto a=render(s,route,3600,96,true,z);
  for(int block:{64,128,512,1024}){auto b=render(s,route,block,96,true,z);if(a.events!=b.events||a.states!=b.states)std::cerr<<"partition z="<<z<<" route="<<route<<" block="<<block<<"\n";CHECK(a.events==b.events&&a.states==b.states);}
 }
 // No extra deadline/latency at Z=0, in either active family.
 for(int grid=0;grid<4;++grid)for(int route:{2,12}){s=setting();s.change=grid;s.mute[kGegenstimme]=true;
  auto moving=render(s,route,3600,32,false,0),still=render(s,route==2?3:13,3600,32,false,0);
  const int deadline=(grid==0?9:grid==1?12:16)*28800;
  std::vector<Row>a,b;for(auto e:moving.events)if(std::get<0>(e)<deadline&&!std::get<1>(e)&&std::get<5>(e)<=OutBassLong)a.push_back(e);for(auto e:still.events)if(std::get<0>(e)<deadline&&!std::get<1>(e)&&std::get<5>(e)<=OutBassLong)b.push_back(e);CHECK(a==b);
  bool attack=false;for(auto e:moving.events)if(std::get<0>(e)==deadline&&!std::get<1>(e)&&std::get<4>(e)>0&&std::get<5>(e)==(route==2?OutPadLong:OutBassLong))attack=true;CHECK(attack);
 }
 // Native dissonant colour extensions/extreme accents are not accidentally
 // blocked by the explicit intermediate guide chord. No new dissonance rule.
 s=setting();s.x=.08f;s.y=.03f;auto out=std::make_unique<EventList>();
 for(float z:{0.f,.6f,.75f,.8f,1.f}){s.z=z;g=std::make_unique<Generator>();out->clear();g->process({true,0,100,48000},s,512,*out);
  auto [type,protectedColour,riss]=ExecutionTestAccess::context(*g,s);CHECK(ExecutionTestAccess::active(*g));
  CHECK(type==(z>=.75f?MinMaj9:MinMaj7));CHECK(protectedColour==(z<.75f));CHECK(riss==(z>=kRissStart));
 }
 // Physical shared D/F/A keys survive both colour steps without off/on.
 // The guide really descends C# -> C -> B at the existing change deadlines.
 {s=setting();s.mute[kGegenstimme]=true;const auto r=render(s,0,3600,72,false,0);
  bool first=false,middle=false,last=false;int common=0;
  for(auto e:r.events){auto [at,kind,ch,key,v,o]=e;if(kind||o!=OutPadLong)continue;
   const int pc=(key-s.key+12)%12;
   if(v&&(pc==0||pc==3||pc==7)&&at==0)++common;
   if(!v&&(pc==0||pc==3||pc==7))CHECK(at>=64*28800);
   first|=v&&pc==11&&at==0;middle|=v&&pc==10&&at>=22*28800&&at<=23*28800;last|=v&&pc==9&&at>=50*28800&&at<=51*28800;
  }CHECK(common>=3&&first&&middle&&last);
 }
 // Actual high-register short accent note-ons prove execution, not just eligibility.
 s=setting();s.mute[kGegenstimme]=true;auto extreme=render(s,1,3600,96,false,1);int accents=0;
 for(auto e:extreme.events)if(!std::get<1>(e)&&std::get<4>(e)>0&&std::get<5>(e)==OutPadShort)++accents;
 bool semitonePair=false;
 for(size_t i=0;i<extreme.events.size();++i){const auto& a=extreme.events[i];if(std::get<1>(a)||!std::get<4>(a)||std::get<5>(a)!=OutPadShort||std::get<3>(a)<84)continue;
  for(size_t j=i+1;j<extreme.events.size()&&std::get<0>(extreme.events[j])==std::get<0>(a);++j){const auto& b=extreme.events[j];
   semitonePair|=!std::get<1>(b)&&std::get<4>(b)>0&&std::get<5>(b)==OutPadShort&&std::abs(std::get<3>(a)-std::get<3>(b))==1;}
 }CHECK(accents>0&&semitonePair);
 for(bool follow:{false,true})for(int pattern:{BassHeld,BassPedal,BassEighth}){s=setting();s.bassPattern=pattern;s.follow[kBass]=follow;
  auto a=render(s,11,3600,64,false,0),b=render(s,11,128,64,false,0);CHECK(a.events==b.events);}
 std::cout<<"Musical morph unrest: complete XY-map independent of Z; both AUTO families in all twelve keys at Z 0/30/60/80/100; reverse/jump/corner/transport/blocks; exact existing deadline, native colour/extreme execution, manual/Follow, physical ownership and allocation guards passed\n";
 return 0;
}
