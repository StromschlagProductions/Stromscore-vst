#include "TestSupport.h"
#include "ScoreEngine.h"
#include <iostream>
using namespace stromscore;
using namespace stromscore::composition;
using namespace stromscore::musicaltime;

namespace stromscore {struct ExecutionTestAccess {
 static void provenance(){
  Settings s;selectStyle(s,static_cast<ProfileId>(5));Generator g;g.reset();Transport t;t.playing=true;EventList out;g.process(t,s,512,out);
  g.cur=&s;g.on[kBass]=true;g.nowTime=Tick{3840};g.dispatchIdentity++;
  g.independentPedal={Tick{},Tick{15360},s.key,BassRelation::independentPedal};out.clear();g.allNotesOff(out,0);
  g.independentPedal={Tick{},Tick{15360},s.key,BassRelation::independentPedal};
  const auto before=g.realization[OutBassLong].physicalAttacks;
  g.noteOn(OutBassLong,36+s.key,70,Tick{7680},0,out,true);
  g.noteOn(OutBassLong,36+s.key,88,Tick{11520},0,out,true);
  auto state=g.musicalState();CHECK(state.realized[OutBassLong].physicalAttacks==before+1);
  CHECK(state.realized[OutBassLong].lastAttempt.result==AttemptResult::claimContinued);
  CHECK(state.execution.roles[OutBassLong].pedalClaims==1);
  g.on[kArp]=false;const auto attacks=state.realized[OutArp].physicalAttacks;
  g.noteOn(OutArp,60,90,Tick{7680},0,out);state=g.musicalState();
  CHECK(state.realized[OutArp].lastAttempt.result==AttemptResult::notAdmitted);
  CHECK(state.realized[OutArp].physicalAttacks==attacks);
  SequenceSource source;source.id=900001;source.reference="synthetic unplayed proposal";
  source.tones=1;source.count=1;source.period=4*quarter;source.functions[0]='A';source.attacks[0]={Tick{},quarter,64};
  g.sequences[1]={&source,100*quarter,60};g.observePlans();state=g.musicalState();
  CHECK(state.realized[OutArp].plan.selected.material.id==900001);
  CHECK(!state.realized[OutArp].plan.contributed);
  g.sequences[1]={};g.observePlans();state=g.musicalState();
  CHECK(state.realized[OutArp].plan.lastRetired.material.id==900001);
  CHECK(!state.realized[OutArp].plan.retiredContributed);
  RememberedMotif m;m.observe(60,Tick{},quarter);m.observe(64,quarter,quarter);m.finish();
  const auto ref=g.motifCatalog.publish(m);g.voices[0].motif.reference=ref;g.voices[1].motif.reference=ref;
  g.voices[0].motif.originTime=quarter;g.voices[1].motif.originTime=8*quarter;
  g.voices[0].recurrence.plan.ordinal=2;g.voices[1].recurrence.plan.ordinal=9;
  state=g.musicalState();CHECK(state.development.voices[0].material.identity==state.development.voices[1].material.identity);
  CHECK(state.development.voices[0].origin!=state.development.voices[1].origin);
  CHECK(state.development.voices[0].ordinal==2&&state.development.voices[1].ordinal==9);
  auto old=state.identity;g.voices[1].recurrence.plan.figure.variation=MotifVariation::fragment;
  CHECK(!compareIdentity(old,g.musicalState().identity).musicalChange());
  g.cur=nullptr;g.reset();CHECK(g.musicalState().realized[OutBassLong].attempts==0);
 }
};}

static void content(){
 SequenceSource a;a.tones=3;a.count=2;a.period=4*quarter;a.pitches={{0,3,7}};a.functions={{'A','T','A'}};
 a.attacks[0]={Tick{},quarter,60};a.attacks[1]={2*quarter,quarter,80};auto b=a;
 b.id=42;b.attacks[0].velocity=120;for(int i=0;i<3;++i)b.pitches[i]+=12;
 CHECK(musicalContent(a)==musicalContent(b));b.pitches[1]++;CHECK(musicalContent(a)!=musicalContent(b));
 MusicalIdentity x,y;x.harmonicContent=y.harmonicContent=20;x.roles[4].foundation={MaterialKind::sequence,1,musicalContent(a)};
 y=x;y.key=11;y.roles[4].foundation.id=42;CHECK(!compareIdentity(x,y).musicalChange());CHECK(compareIdentity(x,y).context);
 y.roles[4].foundation.content=musicalContent(b);CHECK(compareIdentity(x,y).material);
 y=x;y.roles[8].establishedMotif={MaterialKind::motif,0,123};CHECK(!compareIdentity(x,y).musicalChange());CHECK(compareIdentity(x,y).enrichment);
}
static void actual(){
 bool sawMotif=false,sawSequence=false,sawLayer=false,sawSameIdeaDevelopment=false;
 for(int style=0;style<8;++style)for(int path=0;path<3;++path){
  Settings s;selectStyle(s,static_cast<ProfileId>(style));s.melody=true;s.motif=s.melodyMotif=true;s.dynamics=true;
  s.x=.3f;s.y=.8f;s.z=.8f;s.variety=.5f;s.key=2;s.variation=3;
  Generator inspected,plain;inspected.reset();plain.reset();Transport t;t.playing=true;t.sampleRate=48000;t.bpm=100;
  EventList a,b;uint64_t ons[9]{};MusicalState previous;bool havePrevious=false;
  for(int64_t at=0;at<32*115200;at+=1920){
   const double q=at/28800.;t.ppq=q;
   if(path){const auto speed=path==1?.09:.7;s.x=.5+.48*std::sin(q*speed);s.y=.6+.39*std::cos(q*speed*.8);s.z=.5+.48*std::sin(q*speed*.7);}
   a.clear();b.clear();{NoAllocations guard;inspected.process(t,s,1920,a);plain.process(t,s,1920,b);}
   CHECK(!a.overflow&&!b.overflow&&a.size==b.size);
   for(int i=0;i<a.size;++i){const auto& x=a.events[i];const auto& y=b.events[i];CHECK(x.offset==y.offset&&x.out==y.out&&x.channel==y.channel&&x.note==y.note&&x.velocity==y.velocity&&x.type==y.type);if(x.type==0&&x.velocity)++ons[x.out];}
   MusicalState state;{NoAllocations guard;state=inspected.musicalState();}
   for(int o=0;o<9;++o){CHECK(state.realized[o].physicalAttacks==ons[o]);CHECK(state.execution.roles[o].channels<=65535u);
    sawSequence|=state.identity.roles[o].foundation.kind==MaterialKind::sequence;sawLayer|=state.identity.roles[o].foundation.kind==MaterialKind::layer;}
   for(const auto& v:state.development.voices)if(v.material.complete){CHECK(v.material.count>=2&&v.material.identity);sawMotif=true;}
   if(havePrevious&&!compareIdentity(previous.identity,state.identity).musicalChange()&&state.development.observedAt!=previous.development.observedAt)sawSameIdeaDevelopment=true;
   previous=state;havePrevious=true;
  }
  t.playing=false;a.clear();inspected.process(t,s,512,a);const auto stopped=inspected.musicalState();CHECK(!stopped.execution.playing);
  for(const auto& role:stopped.execution.roles)CHECK(role.claims==0);
  t.playing=true;t.ppq=0;a.clear();inspected.process(t,s,512,a);const auto restarted=inspected.musicalState();
  CHECK(restarted.execution.epoch>stopped.execution.epoch);
  for(int i=0;i<restarted.execution.count;++i)CHECK(restarted.execution.claims[i].material.executionEpoch==restarted.execution.epoch);
  t.ppq=16;a.clear();inspected.process(t,s,512,a);const auto sought=inspected.musicalState();CHECK(sought.execution.epoch>restarted.execution.epoch);
  t.ppq=0;a.clear();inspected.process(t,s,512,a);CHECK(inspected.musicalState().execution.epoch>sought.execution.epoch);
 }
 CHECK(sawMotif&&sawSequence&&sawLayer&&sawSameIdeaDevelopment);
}
int main(){NoDenormals denormals;content();ExecutionTestAccess::provenance();actual();std::cout<<"Musical identity: content, independent voices, proposals vs actual MIDI, held claims, restart/seek/loop epochs, all eight styles and observation neutrality passed; snapshot bytes="<<sizeof(MusicalState)<<"\n";}
