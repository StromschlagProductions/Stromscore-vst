#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
using namespace stromscore;
namespace stromscore {struct ExecutionTestAccess {
 static void targetContext(){Settings s;selectStyle(s,composition::ProfileId::xmas);s.policy=composition::neutralFreePolicy;s.z=0;
 auto g=std::make_unique<Generator>();g->meter=Meter::from(4,4);g->genre=GenreScore;g->lastProfile=s.profile;g->cur=&s;
 g->current=wendungIndex(GenreScore,static_cast<WendungId>(110047),s.profile);
 const auto& target=preparedColour(wendungAt(GenreScore,g->current,s.profile),.6f);
 CHECK(target.ch[0].type!=findHarmonyTemplate(target.id)->chords[0].type);
 CHECK(g->contextualEntrance(target,s)); // Strong XM-H47 has no held line, irrespective of the still-playing source types.
 CHECK(!g->contextualEntrance(wendungAt(GenreScore,g->current,s.profile),s));g->cur=nullptr;
 }
};}
int main(){ExecutionTestAccess::targetContext();std::cout<<"Target-context colour frame uses target types, not the current W(): passed\n";}
