#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
using namespace stromscore;
namespace stromscore{struct ExecutionTestAccess{
 template<class B>static const B* linear(const B* b,int count,int id){for(int i=0;i<count;++i)if(composition::bindingLookup::key(b[i])==id)return b+i;return nullptr;}
 static void bindings(){
  for(auto p:{composition::herrmannPolicy,composition::goldsmithPolicy,composition::carpenterPolicy,composition::neutralFreePolicy}){
   for(const auto& harmony:harmonyTemplates){const int id=static_cast<int>(harmony.id);
    const auto a=composition::indexedLayerBinding(p.layers,id);if(a.indexed)CHECK(a.value==linear(p.layers.harmonies,p.layers.harmonyCount,id));
    const auto b=composition::indexedSequenceBinding(p.sequences,id);if(b.indexed)CHECK(b.value==linear(p.sequences.harmonies,p.sequences.harmonyCount,id));
   }
   CHECK(!composition::indexedLayerBinding(p.layers,-1).value);CHECK(!composition::indexedSequenceBinding(p.sequences,-1).value);
  }
  auto p=composition::herrmannPolicy;--p.layers.harmonyCount;CHECK(!composition::indexedLayerBinding(p.layers,70046).indexed);
  auto q=composition::carpenterPolicy;--q.sequences.harmonyCount;CHECK(!composition::indexedSequenceBinding(q.sequences,60001).indexed);
  composition::HarmonicLayerBinding live[2]{};live[0].harmonyId=live[1].harmonyId=123;live[1].pedal=0;
  p.layers.harmonies=live;p.layers.harmonyCount=2;CHECK(!composition::indexedLayerBinding(p.layers,123).indexed);
  Settings s;s.policy=p;Wendung w{};w.id=static_cast<WendungId>(123);auto g=std::make_unique<Generator>();
  CHECK(!g->contextualEntrance(w,s));live[1].pedal=-1;CHECK(g->contextualEntrance(w,s));
  composition::FigureHarmonyBinding sequence[2]{{123,false},{123,true}};s.policy.sequences.harmonies=sequence;s.policy.sequences.harmonyCount=2;
  CHECK(!composition::indexedSequenceBinding(s.policy.sequences,123).indexed);CHECK(!g->contextualEntrance(w,s));
  sequence[1].independentPedal=false;CHECK(g->contextualEntrance(w,s));
 }
 static void check(Generator& g){const auto& s=*g.previousSettings;CHECK(!g.planningQueryMemo);
  const auto* saved=g.cur;g.cur=&s;
  for(int i=0;i<5;++i){const auto at=g.nowTime+musicaltime::Tick{i*120};const auto first=g.nextOnset(at,s);
   auto bytes=std::make_unique<unsigned char[]>(sizeof(g));std::memcpy(bytes.get(),&g,sizeof(g));const auto second=g.nextOnset(at,s);
   CHECK(first==second);CHECK(std::memcmp(bytes.get(),&g,sizeof(g))==0);
  }g.cur=saved;
  {Generator::PlanningQueryScope scope(g,s);const auto* pointer=g.planningQueryMemo;
   for(int i=0;i<5;++i){const auto p=g.locate(g.nowTime+musicaltime::Tick{i*120});for(int out:{OutCounter,OutMelody}){const auto expected=g.authoredMotifUncached(p,s,out);for(int repeat=0;repeat<3;++repeat){const auto actual=g.authoredMotif(p,s,out);CHECK(actual.source==expected.source&&actual.base==expected.base);}}
    for(int chord=-1;chord<g.W().n;++chord)CHECK(g.allowsPassingHarmony(s,chord)==g.allowsPassingHarmonyUncached(s,chord));
    const auto copySettings=s;const auto expected=g.authoredMotifUncached(p,copySettings,OutCounter),actual=g.authoredMotif(p,copySettings,OutCounter);CHECK(expected.source==actual.source&&expected.base==actual.base);
    auto clone=std::make_unique<Generator>(g);CHECK(clone->planningQueryMemo==pointer&&pointer->owner!=clone.get());const auto a=clone->authoredMotif(p,s,OutCounter),b=clone->authoredMotifUncached(p,s,OutCounter);CHECK(a.source==b.source&&a.base==b.base);
   }
  }CHECK(!g.planningQueryMemo);
 }
};}
int main(){NoDenormals denormals;ExecutionTestAccess::bindings();int cases=0;for(int style=0;style<8;++style)for(int key=0;key<12;++key){Settings s;selectStyle(s,composition::ProfileId(style));s.seed=23;s.key=key;s.x=.17f;s.y=.335f;s.z=(key%3)*.5f;s.melody=true;s.automaticDevelopment=true;
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();for(int block=0;block<16;++block){s.y+=.001f;out->clear();{NoAllocations guard;g->process({true,block*128/28800.,100,48000},s,128,*out);}CHECK(!out->overflow);ExecutionTestAccess::check(*g);}++cases;}
 int warm=0;for(int style=0;style<8;++style)for(float z:{0.f,.5f,1.f}){Settings s;selectStyle(s,composition::ProfileId(style));s.seed=71;s.x=.17f;s.y=.335f;s.z=z;s.melody=true;s.automaticDevelopment=true;
  auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();for(int at=0;at<128*28800;at+=1024){out->clear();{NoAllocations guard;g->process({true,at/28800.,100,48000},s,1024,*out);}if((at/1024)%64==0)ExecutionTestAccess::check(*g);}++warm;}
 std::cout<<cases<<" style/key contexts and "<<warm<<" warm 32-bar contexts: immutable binding indices, dynamic policy fallback, identical repeated onset/result/full-state checks, read-only scratch, settings isolation, copied-generator ownership, per-query retirement and guarded generator process passed\n";
}
