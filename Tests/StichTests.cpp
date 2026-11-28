#include "TestSupport.h"
#include "ScoreEngine.h"
#include <map>
#include <memory>
using namespace stromscore;
static int run(Settings s,bool requirePitch=true)
{
 auto g=std::make_unique<Generator>();Transport t;t.playing=true;t.bpm=100;EventList out;
 std::map<std::pair<int,int>,int> open;int hits=0;
 auto collect=[&]{for(int i=0;i<out.size;++i){const auto& e=out.events[i];if(e.type||e.out!=OutStich)continue;
  const auto address=std::make_pair(e.channel,e.note);
  if(e.velocity){++hits;CHECK(++open[address]==1);
   if(s.stichFixed)CHECK(e.note==s.stichNote);
   else if(s.rangeOn[5])CHECK(e.note>=s.rangeLo[5]&&e.note<=s.rangeHi[5]);
   if(requirePitch&&!s.stichFixed&&s.custom){unsigned mask=0;const auto& shape=kShapes[g->chordType()];
    for(int n=0;n<shape.n;++n)mask|=composition::pitchBit(s.key+g->chordRoot()+shape.iv[n]);CHECK(mask&composition::pitchBit(e.note));}
  }else CHECK(--open[address]==0);
 }};
 for(int at=0;at<8*115200;at+=128){t.ppq=at/28800.;out.clear();{NoAllocations guard;g->process(t,s,128,out);}CHECK(!out.overflow);collect();}
 t.playing=false;out.clear();g->process(t,s,128,out);collect();for(auto entry:open)CHECK(entry.second==0);return hits;
}
int main()
{
 for(int profile=0;profile<6;++profile)for(int key=0;key<12;++key){Settings s;s.profile=static_cast<composition::ProfileId>(profile);s.policy=composition::policyForContext(s.profile,true);
  s.scene=false;s.sceneBars=0;s.x=.45f;s.y=.9f;s.z=.8f;s.key=key;s.stichFixed=false;s.octave[kAkzent]=key%3-1;
  CHECK(run(s)>0);s.stichFixed=true;s.stichNote=41;s.rangeOn[5]=true;s.rangeLo[5]=100;s.rangeHi[5]=100;CHECK(run(s)>0);
 }
 // A one-key patch with no playable harmonic tone must stay silent, never
 // receive a clamped foreign pitch. A playable one-key register remains valid.
 for(bool follow:{false,true}){Settings s;s.scene=false;s.sceneBars=0;s.custom=true;s.y=.8f;s.z=0;for(auto& follows:s.follow)follows=follow;
  s.customChords[0]={2,Maj,8};s.rangeOn[5]=true;s.rangeLo[5]=s.rangeHi[5]=63;CHECK(run(s)==0);
  s.rangeLo[5]=s.rangeHi[5]=62;CHECK(run(s)>0);
  s.stichFixed=true;s.stichNote=37;s.rangeLo[5]=s.rangeHi[5]=100;CHECK(run(s)>0);
 }
 std::cout<<"Stich core: tonal/fixed modes, twelve keys, register eligibility and note balance passed\n";
}
