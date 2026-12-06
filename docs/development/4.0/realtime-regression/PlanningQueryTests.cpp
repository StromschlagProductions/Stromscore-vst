#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
using namespace stromscore;
namespace stromscore{struct ExecutionTestAccess{
 static void check(Generator& g){const auto& s=*g.previousSettings;CHECK(!g.planningQueryMemo);
  {Generator::PlanningQueryScope scope(g,s);const auto* pointer=g.planningQueryMemo;
   for(int i=0;i<5;++i){const auto p=g.locate(g.nowTime+musicaltime::Tick{i*120});for(int out:{OutCounter,OutMelody}){const auto expected=g.authoredMotifUncached(p,s,out);for(int repeat=0;repeat<3;++repeat){const auto actual=g.authoredMotif(p,s,out);CHECK(actual.source==expected.source&&actual.base==expected.base);}}
    for(int chord=-1;chord<g.W().n;++chord)CHECK(g.allowsPassingHarmony(s,chord)==g.allowsPassingHarmonyUncached(s,chord));
    const auto copySettings=s;const auto expected=g.authoredMotifUncached(p,copySettings,OutCounter),actual=g.authoredMotif(p,copySettings,OutCounter);CHECK(expected.source==actual.source&&expected.base==actual.base);
    auto clone=std::make_unique<Generator>(g);CHECK(clone->planningQueryMemo==pointer&&pointer->owner!=clone.get());const auto a=clone->authoredMotif(p,s,OutCounter),b=clone->authoredMotifUncached(p,s,OutCounter);CHECK(a.source==b.source&&a.base==b.base);
   }
  }CHECK(!g.planningQueryMemo);
 }
};}
int main(){NoDenormals denormals;int cases=0;for(int style=0;style<8;++style)for(int key=0;key<12;++key){Settings s;selectStyle(s,composition::ProfileId(style));s.seed=23;s.key=key;s.x=.17f;s.y=.335f;s.z=(key%3)*.5f;s.melody=true;s.automaticDevelopment=true;
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();for(int block=0;block<16;++block){s.y+=.001f;out->clear();{NoAllocations guard;g->process({true,block*128/28800.,100,48000},s,128,*out);}CHECK(!out->overflow);ExecutionTestAccess::check(*g);}++cases;}
 std::cout<<cases<<" style/key contexts: read-only scratch matches uncached planning, settings isolation, copied-generator ownership, per-query retirement and guarded processBlock passed\n";
}
