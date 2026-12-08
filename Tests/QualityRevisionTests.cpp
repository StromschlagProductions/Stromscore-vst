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
 CHECK(!g->contextualEntrance(wendungAt(GenreScore,g->current,s.profile),s));
 s.policy=composition::xmasPolicy;CHECK(!g->contextualEntrance(wendungAt(GenreScore,g->current,s.profile),s));CHECK(g->contextualEntrance(wendungAt(GenreScore,g->current,s.profile),s,true)); // Entry preferences never grant a new passing-harmony licence.
 g->cur=nullptr;
 } static Settings setting(composition::ProfileId profile){Settings s;selectStyle(s,profile);s.automaticDevelopment=true;s.seed=23;s.x=.2f;s.y=.1f;s.z=0;s.melody=true;s.melodyMotif=s.motif=true;s.change=ChangeBeat;return s;}
 static void contracts(){
  for(auto id:{composition::ProfileId::howardShore,composition::ProfileId::xmas,composition::ProfileId::americana}){auto s=setting(id);CHECK(s.policy.layers.coherentSources);
   for(int i=0;i<s.policy.layers.count;++i){const auto& f=s.policy.layers.figures[i];CHECK(f.bundle>0&&std::isfinite(f.x)&&f.x>=0&&f.x<=1);CHECK(composition::valid(f));}
   auto g=std::make_unique<Generator>();
   composition::Interpretation idea;idea.valid=true;idea.profile=id;idea.genre=GenreScore;idea.harmony=idea.borrowed=wendungAt(GenreScore,0,id).id;idea.pad=PadHeld;idea.bass=BassHeld;idea.arp=ArpUp;idea.group=s.policy.layers.figures[0].bundle;s.harmonyLock=true;CHECK(g->interpretationAllowed(idea,s,true));idea.group=999999;CHECK(!g->interpretationAllowed(idea,s,true));
   s.customField=true;s.favorite.idea.group=0;
   for(int i=0;i<s.policy.layers.count;++i){const auto& f=s.policy.layers.figures[i];CHECK(g->layerFigureGroup(f,s)==f.group);CHECK(g->layerColourDistance(f,s)==0);}
  }
  for(auto id:{composition::ProfileId::neutral,composition::ProfileId::johnBarry,composition::ProfileId::bernardHerrmann,composition::ProfileId::johnWilliams,composition::ProfileId::ennioMorricone,composition::ProfileId::johnCarpenter,composition::ProfileId::jerryGoldsmith,composition::ProfileId::popRock80s})CHECK(!setting(id).policy.layers.coherentSources);
 }
 static void period(){
  auto s=setting(composition::ProfileId::howardShore);auto g=std::make_unique<Generator>();g->meter=Meter::from(4,4);g->genre=GenreScore;g->lastProfile=s.profile;g->cur=&s;
  g->current=wendungIndex(GenreScore,static_cast<WendungId>(100056),s.profile);CHECK(g->current>=0);s.x=g->W().x;s.y=g->W().y;const auto initial=g->current;g->sceneTime={};g->wendungTime={};g->phraseIndex=0;g->nowTime=musicaltime::fromQuarters(32);
  g->ensurePhrase(1,s);CHECK(g->current==initial&&g->wendungTime==musicaltime::Tick{});CHECK(!g->maybeSwitch(g->nowTime,g->locate(g->nowTime),s));
  g->nowTime=musicaltime::fromQuarters(36);CHECK(g->maybeSwitch(g->nowTime,g->locate(g->nowTime),s));CHECK(g->wendungTime==g->nowTime);
  g->current=initial;g->wendungTime={};g->nowTime=musicaltime::fromQuarters(5);s.x=1;s.y=1;g->sourceHarmonicMove=true;CHECK(g->maybeSwitch(g->nowTime,g->locate(g->nowTime),s));CHECK(g->current!=initial);g->cur=nullptr;
 }
 static void phrase(){auto s=setting(composition::ProfileId::xmas);auto g=std::make_unique<Generator>();g->meter=Meter::from(4,4);g->genre=GenreScore;g->lastProfile=s.profile;g->cur=&s;g->current=wendungIndex(GenreScore,static_cast<WendungId>(110014),s.profile);CHECK(g->current>=0);g->sceneTime={};g->wendungTime={};
  const auto* source=&s.policy.layers.figures[0];for(int i=0;i<s.policy.layers.count;++i)if(s.policy.layers.figures[i].id==111094)source=&s.policy.layers.figures[i];CHECK(source->part==composition::FigurePart::movement);composition::LayerUse u;u.source=source;
  for(int cycle=0;cycle<64;++cycle){const auto at=source->period*cycle;bool first=g->layerPhraseAllows(u,at,s);for(int step=1;step<source->period.value;step+=240){const int gesture=step/240;s.y=(gesture%2)?1.f:0.f;s.z=(gesture%3)?1.f:0.f;CHECK(g->layerPhraseAllows(u,at+musicaltime::Tick{step},s)==first);}}
  g->cur=nullptr;
 }
 static void handover(){auto s=setting(composition::ProfileId::xmas);s.rangeOn[0]=true;s.rangeLo[0]=0;s.rangeHi[0]=127;
  auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();g->meter=Meter::from(4,4);g->genre=GenreScore;g->lastProfile=s.profile;g->cur=&s;g->current=wendungIndex(GenreScore,static_cast<WendungId>(110048),s.profile);g->sceneTime={};g->wendungTime={};g->nowTime={};g->on[kFlaeche]=true;g->forceOn=true;
  const auto pos=g->locate({});const auto v=g->layerBoundVoicing(pos,s,OutPadLong);CHECK(v&&v->n);
  const int common=v->notes[0];int foreign=common+1;while(g->layerChordMask(g->W().ch[0],s)&composition::pitchBit(foreign))++foreign;
  g->cur=nullptr;g->noteOn(OutPadLong,common,60,musicaltime::fromQuarters(8),0,*out);g->noteOn(OutPadLong,foreign,60,musicaltime::fromQuarters(8),0,*out);CHECK(g->numActive==2);g->cur=&s;out->clear();g->renderLayerHarmony({},pos,s,0,*out);
  bool held=false,obsolete=false;for(int i=0;i<g->numActive;++i){held|=g->active[i].note==common;obsolete|=g->active[i].note==foreign;}CHECK(held&&!obsolete);CHECK(g->heardHarmony.pad.n>0&&voiceleading::contains(g->heardHarmony.pad,common));
  for(int i=0;i<out->size;++i)CHECK(!(out->events[i].note==common&&out->events[i].velocity));
  g->numActive=0;g->harmonicEntries[0]={{},g->current,{},0};g->harmonicEntries[0].heard.pad=*v;for(int n=0;n<v->n;++n)g->harmonicEntries[0].heard.pad.notes[n]-=12;
  const auto shifted=g->layerBoundVoicing(pos,s,OutPadLong);CHECK(shifted&&shifted->n==v->n);for(int n=0;n<v->n;++n)CHECK(shifted->notes[n]==v->notes[n]-12);g->cur=nullptr;
 }
 static void authoredReplacement(){auto s=setting(composition::ProfileId::howardShore);auto g=std::make_unique<Generator>();g->meter=Meter::from(4,4);g->genre=GenreScore;g->lastProfile=s.profile;g->cur=&s;g->sceneTime={};g->wendungTime={};g->nowTime=musicaltime::fromQuarters(32);g->on[kMelodie]=true;
  auto& state=g->voice(OutMelody);state.motif.observe(72,{},musicaltime::quarter,0,64,{});state.motif.observe(74,musicaltime::quarter,musicaltime::quarter,0,64,{});state.motif.finish(g->motifCatalog);CHECK(state.motif.material(g->motifCatalog).complete);
  bool found=false;for(int i=0;i<wendungCount(GenreScore,s.profile);++i){g->current=i;s.x=g->W().x;s.y=g->W().y;const auto p=g->locate(g->nowTime);if(!g->authoredMotifUncached(p,s,OutMelody,true).source)continue;
   g->beginAuthoredThought(p,s);CHECK(state.motif.material(g->motifCatalog).count==2); // Original first gets its established reprise.
   state.reprise.establishedAt=musicaltime::fromQuarters(8);state.reprise.end=musicaltime::fromQuarters(12);g->beginAuthoredThought(p,s);CHECK(state.motif.material(g->motifCatalog).count==0);CHECK(g->authoredMotifUncached(p,s,OutMelody).source);found=true;break;}
  CHECK(found);g->cur=nullptr;
 }

};}
int main(){ExecutionTestAccess::targetContext();ExecutionTestAccess::contracts();ExecutionTestAccess::period();ExecutionTestAccess::phrase();ExecutionTestAccess::handover();ExecutionTestAccess::authoredReplacement();std::cout<<"Target-context colour frame uses target types, not the current W(): passed\n";}
