#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
using namespace stromscore;
using namespace stromscore::composition;
namespace stromscore {struct ExecutionTestAccess {
 static void timeline(int num,int den){
  Settings s;s.meterNum=num;s.meterDen=den;s.x=s.y=s.z=0;s.harmonyLock=true;
  auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();g->process({true,0,100,48000},s,64,*out);
  const auto original=g->W();g->locked.valid=true;g->locked.profile=s.profile;g->locked.source=original.id;g->locked.count=5;
  g->locked.chords[0]={0,Maj,1,-1,2};g->locked.chords[1]={5,Maj,1,-1,2};g->locked.chords[2]={9,Min,1};g->locked.chords[3]={7,Maj,2};g->locked.chords[4]={0,Maj,4};
  CHECK(validLockedHarmony(g->locked));g->projectLockedHarmony(original,s.key);g->wendungTime={};g->sceneTime={};g->chordBase=0;g->cur=&s;
  const auto bar=musicaltime::barLength(num,den);musicaltime::Tick at{};
  for(int i=0;i<5;++i){const auto end=at+chordDuration(g->locked.chords[i],bar);const auto a=g->locate(at),b=g->locate(end-musicaltime::Tick{1});CHECK(a.chordIdx==i&&b.chordIdx==i);CHECK(a.chordStartTime==at&&a.chordEndTime==end);at=end;}
  CHECK(at==bar*8);g->cur=nullptr;
 }
 static bool sourceFigure(const AuthoredMotifSource& s,const MotifFigure& f){return Generator::originalAuthoredFigure(s,f);}
};}
int main(){using namespace musicaltime;
 for(auto meter:{std::pair{4,4},std::pair{3,8},std::pair{5,8},std::pair{7,8},std::pair{3,4},std::pair{6,8}}){ExecutionTestAccess::timeline(meter.first,meter.second);const auto bar=barLength(meter.first,meter.second);CHECK(chordDuration({0,Maj,1,-1,2},bar)*2==bar);}
 LockedHarmony h;h.valid=true;h.count=2;h.chords[0]={0,Maj,1,-1,2};h.chords[1]={5,Maj,1,-1,2};CHECK(validLockedHarmony(h));h.chords[0].barDivisor=0;CHECK(!validLockedHarmony(h));h.chords[0].barDivisor=3;CHECK(!validLockedHarmony(h));h.chords[0]={0,Maj,2,-1,2};CHECK(!validLockedHarmony(h));h.chords[0]={0,Maj,1,-1,2};h.custom=true;CHECK(!validLockedHarmony(h));
 AuthoredMotifSource s{};s.count=4;s.steps=12;s.unit=quarter/3;MotifFigure f;f.count=4;f.variation=MotifVariation::original;
 for(int i=0;i<4;++i){s.pitches[i]=60+i*2;s.at[i]=i;s.lengths[i]=1;f.notes[i].at=s.unit*i;f.notes[i].length=s.unit;f.notes[i].interval=i*2;}
 CHECK(ExecutionTestAccess::sourceFigure(s,f));CHECK(f.notes[3].at==quarter);f.notes[2].at+=Tick{1};CHECK(!ExecutionTestAccess::sourceFigure(s,f));
 CHECK(AuthoredMotifSource{}.unit==sixteenth);
 std::cout<<"Exact half-bar timeline/slot boundaries in 4/4,3/8,5/8,7/8,3/4,6/8; invalid spans rejected; ternary authored units preserved\n";
}
