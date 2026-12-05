#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
using namespace stromscore;using namespace stromscore::composition;using namespace stromscore::musicaltime;
namespace stromscore {struct ExecutionTestAccess {
 static void prime(Generator& g,const Settings& s){g.genre=s.genre;g.lastProfile=s.profile;g.current=wendungIndex(s.genre,static_cast<WendungId>(30001),s.profile);g.meter=Meter::from(4,4);g.phraseBars=8;g.sceneTime=quarter*8;g.wendungTime=quarter*16;g.nowTime=quarter*44;g.cur=&s;for(auto& b:g.on)b=true;}
 static void check(Generator& g,const Settings& s){const auto entry=g.wendungTime,scene=g.sceneTime,now=g.nowTime;const int current=g.current;
  const auto* expected=barry::chooseRhythm(s.x,s.y,s.z,4,4,8);const barry::RhythmSource* actual;
  {NoAllocations guard;actual=g.authoredRhythm(s);}CHECK(actual==expected);
  CHECK(g.wendungTime==entry&&g.sceneTime==scene&&g.nowTime==now&&g.current==current);
  if(actual){const auto p=g.locate(now);const auto plan=g.authoredRhythmBar(p,s,true);
   const auto reference=barry::planBar(*actual,true,p.bar-(actual->staticHarmony?entry:scene)/(quarter*4));
   // Same scene-relative phase: changing a selector must never restart at bar zero.
   if(reference.active&&reference.count&&plan.active){CHECK(plan.count==reference.count);for(int i=0;i<plan.count;++i)CHECK(plan.notes[i].at==reference.notes[i].at&&plan.notes[i].source==reference.notes[i].source&&plan.notes[i].length==reference.notes[i].length);}
  }
 }
};}
int main(){NoDenormals noDenormals;auto g=std::make_unique<Generator>();Settings s;selectStyle(s,ProfileId::johnBarry);s.automaticDevelopment=true;
 ExecutionTestAccess::prime(*g,s);
 for(int key=0;key<12;++key){s.key=key;
  for(const auto& r:barry::rhythms){if(r.num!=4||r.den!=4)continue;
   s.x=r.x;s.y=r.y;s.z=r.z;ExecutionTestAccess::check(*g,s);
   for(int axis=0;axis<3;++axis)for(float v:{0.f,.1f,.2f,.5f,1.f}){s.x=r.x;s.y=r.y;s.z=r.z;(axis==0?s.x:axis==1?s.y:s.z)=v;ExecutionTestAccess::check(*g,s);}
  }
 }
 s.x=s.y=s.z=0;ExecutionTestAccess::check(*g,s);
 std::cout<<"Barry cache: fresh XYZ choice including null, independent axes, twelve keys, unchanged phase/entry/identity and allocation-free selection passed\n";
}
