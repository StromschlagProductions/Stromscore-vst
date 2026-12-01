#include "AlternativeSession.h"
#include "TestSupport.h"
#include <memory>
#include <vector>
#include <tuple>
#include <iostream>
#include <thread>
using namespace stromscore;
using namespace stromscore::composition;
using namespace stromscore::musicaltime;
namespace stromscore {struct ExecutionTestAccess {
 static void proof(){
  MusicalIdentity first,alias;first.harmonicContent=alias.harmonicContent=123;
  first.roles[0].foundation={MaterialKind::harmonicAnchor,1001,0};alias.roles[0].foundation={MaterialKind::harmonicAnchor,9999,0};
  CHECK(!compareIdentity(AlternativeSearch::comparable(first),AlternativeSearch::comparable(alias)).musicalChange());
  AlternativeSearch::Proof a,b,c;EventList original,equivalent,changed;Transport t;t.playing=true;t.bpm=100;
  original.add(0,1,60,80,OutArp);original.add(1200,1,60,0,OutArp);
  equivalent.addCc(0,1,1,127);equivalent.add(0,16,72,115,OutCounter);equivalent.add(1200,16,72,0,OutCounter);
  changed.add(0,1,60,80,OutArp);changed.add(2400,1,60,0,OutArp);
  a.observe(original,t,Tick{},4*quarter);b.observe(equivalent,t,Tick{},4*quarter);c.observe(changed,t,Tick{},4*quarter);
  CHECK(a.signature()==b.signature());CHECK(a.signature()!=c.signature());
  AlternativeSearch::Proof held,retrigger;MusicalExecutionState owners;owners.count=1;owners.claims[0].channel=1;owners.claims[0].note=60;
  held.prime(owners);retrigger.prime(owners);EventList empty,attack;attack.add(0,1,60,0,OutArp);attack.add(0,1,60,100,OutArp);
  held.observe(empty,t,Tick{},4*quarter);retrigger.observe(attack,t,Tick{},4*quarter);CHECK(held.signature()==retrigger.signature());
  AlternativeSearch back;back.returning=true;back.entryKnown=true;back.candidate.valid=true;
  back.admitted=back.candidate;back.finishCandidate();CHECK(back.status==AlternativeStatus::waiting);
  back.status=AlternativeStatus::searching;back.candidate.layers[OutArp]=12345;
  back.finishCandidate();CHECK(back.status==AlternativeStatus::backUnavailable);
  back.returning=false;back.candidate.layers[OutArp]=0;back.status=AlternativeStatus::searching;
  back.finishCandidate();CHECK(back.status!=AlternativeStatus::waiting); // ALT still needs a real difference.
 }
 static void unspecifiedSourcesContinue(){
  for(auto profile:{ProfileId::johnCarpenter,ProfileId::bernardHerrmann}){
   Settings s;selectStyle(s,profile);s.key=2;s.x=.45f;s.y=.75f;s.z=.65f;s.variety=.6f;
   auto g=std::make_unique<Generator>();g->reset();Transport t;t.playing=true;t.bpm=100;EventList out;
   bool found=false;for(int at=0;at<460800&&!found;at+=480){t.ppq=at/28800.;out.clear();g->process(t,s,480,out);
    for(const auto& use:g->sequences)found|=use.source!=nullptr;for(const auto& use:g->layerUses)found|=use.source!=nullptr;}
   CHECK(found);auto idea=g->captureInterpretation(s);idea.sequences={};idea.layers={};idea.group=0;
   const auto sequences=g->sequences;const auto layers=g->layerUses;const auto group=g->layerGroup;const int active=g->numActive;
   g->cur=&s;out.clear();g->scheduleInterpretation(idea,88,g->nowTime);g->applyInterpretation(g->nowTime,s,0,out);
   CHECK(g->interpretationCommit()==88&&g->numActive==active&&out.size==0&&g->layerGroup==group);
   for(int i=0;i<3;++i)CHECK(g->sequences[i].source==sequences[i].source&&g->sequences[i].origin==sequences[i].origin);
   for(int i=0;i<9;++i)CHECK(g->layerUses[i].source==layers[i].source&&g->layerUses[i].origin==layers[i].origin);
   g->allNotesOff(out,0);g->cur=nullptr;
  }
 }
 static void admittedCellMayDevelop(){
  Settings s;selectStyle(s,ProfileId::jerryGoldsmith);s.key=2;s.x=.8f;s.y=.9f;s.z=.9f;s.variety=.6f;s.variation=3;s.melody=true;s.dynamics=true;
  auto g=std::make_unique<Generator>();g->reset();Transport t;t.playing=true;t.bpm=100;EventList out;
  for(int at=0;at<921600;at+=480){t.ppq=at/28800.;out.clear();g->process(t,s,480,out);}t.ppq=32.;
  auto search=std::make_unique<AlternativeSearch>();search->begin(*g,s,t,nullptr,{},0,1);
  for(int work=0;work<2048&&search->status==AlternativeStatus::searching;++work)search->advance();
  CHECK(search->status!=AlternativeStatus::searching&&search->entryKnown&&search->rejectedFit==0);
  CHECK(search->candidate.sequences[1]>0&&search->candidate.sequences[1]==search->admitted.sequences[1]);
  CHECK(search->probe.captureInterpretation(s).sequences[1]==0); // Correct retirement at the next harmony, not failed admission.
  // Musical equivalence/recent-choice rejection remains valid; no success quota is forced.
 }
 static void heldForeground(){for(int output:{OutMelody,OutArp}){
  Settings s;selectStyle(s,ProfileId::neutral);s.key=0;s.x=.45f;s.y=.75f;s.z=.65f;s.variety=1;s.melody=true;
  auto g=std::make_unique<Generator>();g->reset();Transport t;t.playing=true;EventList out;g->process(t,s,128,out);
  g->cur=&s;g->allNotesOff(out,0);g->on[kOutputLayer[output]]=true;g->nowTime=4*quarter;g->currentPerformanceQuarter=4.;++g->dispatchIdentity;
  const int pc=(s.key+g->W().ch[0].root+kShapes[g->W().ch[0].type].iv[0])%12;
  g->noteOn(output,72+pc,80,8*quarter,0,out);CHECK(g->numActive==1);
  int candidates[kMaxWendungen];const int n=Generator::candidates(s,candidates,kMaxWendungen);bool tested=false;
  for(int i=0;i<n;++i){const auto& w=wendungAt(s.genre,candidates[i],s.profile);if(w.id==g->W().id)continue;unsigned mask=0;
   for(int j=0;j<kShapes[w.ch[0].type].n;++j)mask|=pitchBit(s.key+w.ch[0].root+kShapes[w.ch[0].type].iv[j]);if(mask&pitchBit(pc))continue;
   auto idea=g->captureInterpretation(s);idea.harmony=idea.borrowed=w.id;CHECK(g->interpretationAllowed(idea,s));const auto before=g->current;
   out.clear();g->scheduleInterpretation(idea,99,4*quarter);g->applyInterpretation(4*quarter,s,0,out);
   CHECK(g->current==before&&g->interpretationCommit()==0&&!g->interpretationPending());CHECK(g->numActive==1&&out.size==0);tested=true;break;
  }CHECK(tested);out.clear();g->allNotesOff(out,0);CHECK(out.size==1&&!out.events[0].velocity&&g->numActive==0);g->cur=nullptr;
 }}
};}
using Row=std::tuple<int64_t,int,int,int,int,int>;
struct Result {std::vector<Row> midi;std::vector<std::pair<int64_t,int>> commits;int success=0,history=0,unavailable=0;uint64_t lastHarmony=0;};
static Result render(int profile,int block,float x=.45f,float y=.75f,float z=.65f,bool commands=true,bool back=true,int key=0,int numerator=4,int denominator=4,int restriction=0,double bpm=100.,float swing=0.f,int transportMode=0,bool automatic=false){
 auto g=std::make_unique<Generator>();g->reset();auto session=std::make_unique<AlternativeSession>();
 Settings s;selectStyle(s,static_cast<ProfileId>(profile));s.automaticDevelopment=automatic;s.x=x;s.y=y;s.z=z;s.key=key;s.variety=.6f;s.scene=false;s.melody=true;
 s.meterNum=numerator;s.meterDen=denominator;s.swing=swing;
 if(restriction==1){s.custom=true;s.customChords[0]={key,Min,4};s.customChords[1]={(key+5)%12,Min,4};}
 if(restriction==2){s.padPattern=PadStabs;s.bassPattern=BassQuarter;s.arpFigure=ArpDown;s.arpRate=RateEighth;}
 if(restriction==3){for(int i=0;i<kNumRanges;++i){s.rangeOn[i]=true;s.rangeLo[i]=60;s.rangeHi[i]=60;}for(auto& o:s.octave)o=-2;}
 if(restriction==4)for(auto& mute:s.mute)mute=true;
 if(restriction==5)for(auto& follow:s.follow)follow=false;
 if(restriction==7)for(auto& channel:s.channel)channel=1;
 if(restriction==6){for(int i=0;i<kNumRanges;++i){s.rangeOn[i]=true;s.rangeLo[i]=60;s.rangeHi[i]=72;}for(auto& octave:s.octave)octave=2;}
 Transport t;t.playing=true;t.sampleRate=48000;t.bpm=bpm;const auto samplesPerQuarter=48000.*60./bpm;EventList out;Result result;
 const int64_t total=115200*16,requests[]={230400,691200,1152000};
 int ledger[16][128]{};uint64_t committed=0;
 for(int64_t at=0;at<total;){int n=static_cast<int>(std::min<int64_t>(block,total-at));
  // Control changes have identical sample positions, independent of host blocks.
  for(auto q:requests)if(q>at)n=static_cast<int>(std::min<int64_t>(n,q-at));
  if(transportMode)for(int64_t event:{28*28800LL,32*28800LL})if(event>at)n=static_cast<int>(std::min<int64_t>(n,event-at));
  const double physical=at/samplesPerQuarter;t.playing=!(transportMode==3&&physical>=28.&&physical<32.);
  t.ppq=transportMode==1&&physical>=28.?physical-8.:transportMode==2&&physical>=28.?physical+16.:transportMode==3&&physical>=32.?physical-32.:transportMode==3&&physical>=28.?28.:physical;
  AlternativeCommand command=AlternativeCommand::none;
  if(commands&&(at==requests[0]||at==requests[1]))command=AlternativeCommand::alternative;
  if(commands&&back&&at==requests[2])command=AlternativeCommand::back;
  out.clear();
  {NoAllocations guard;session->before(*g,t,s,n,command);g->process(t,s,n,out);session->after(*g,t,n);}
  // The completed search is a defined control input, not a CPU race in this
  // offline host. No waiting is performed inside process()/NoAllocations.
  if(command!=AlternativeCommand::none&&session->status==AlternativeStatus::searching){for(int wait=0;wait<10000&&!session->searchFinished();++wait)std::this_thread::sleep_for(std::chrono::milliseconds(1));CHECK(session->searchFinished());}
  CHECK(!out.overflow);
  for(int i=0;i<out.size;++i){const auto& e=out.events[i];result.midi.emplace_back(fromQuarters((at+e.offset)/samplesPerQuarter).value,int(e.out),int(e.channel),int(e.note),int(e.velocity),int(e.type));
   if(!e.type){int& held=ledger[e.channel-1][e.note];if(e.velocity){CHECK(held==0);held=1;}else{CHECK(held==1);held=0;}}}
  if(g->interpretationCommit()!=committed){committed=g->interpretationCommit();const auto idea=g->activeInterpretation();
   CHECK(idea.valid);CHECK(idea.profile==s.profile&&idea.custom==s.custom);CHECK(g->interpretationAllowed(idea,s));
   if(restriction==2)CHECK(idea.pad==PadStabs&&idea.bass==BassQuarter&&idea.arp==ArpDown);
   result.commits.emplace_back(g->interpretationPosition().value,static_cast<int>(idea.harmony));++result.success;
   if(restriction==1)CHECK(g->musicalState().identity.customHarmony);
  }
  at+=n;
 }
 result.history=session->historySize;result.lastHarmony=static_cast<uint64_t>(g->musicalState().identity.harmony);
 t.playing=false;out.clear();{NoAllocations guard;session->before(*g,t,s,block);g->process(t,s,block,out);}
 for(int i=0;i<out.size;++i){const auto& e=out.events[i];if(!e.type){CHECK(!e.velocity);CHECK(ledger[e.channel-1][e.note]==1);ledger[e.channel-1][e.note]=0;}}
 for(const auto& ch:ledger)for(int note:ch)CHECK(!note);
 return result;
}
static void baseline(){for(int profile=0;profile<8;++profile){auto a=render(profile,128,.45,.75,.65,false);auto b=render(profile,512,.45,.75,.65,false);CHECK(a.midi==b.midi);CHECK(a.success==0);}}
static void decisions(){
 int successes[8]{};
 for(int profile=0;profile<8;++profile)for(auto xyz:{std::array<float,3>{.08f,.02f,0.f},std::array<float,3>{.95f,.02f,.95f},std::array<float,3>{.2f,.4f,.3f},std::array<float,3>{.45f,.75f,.65f},std::array<float,3>{.8f,.9f,.9f}}){
  const auto a=render(profile,128,xyz[0],xyz[1],xyz[2]);const auto b=render(profile,512,xyz[0],xyz[1],xyz[2]);
  CHECK(a.midi==b.midi);CHECK(a.commits==b.commits);CHECK(a.history<=2&&a.history>=0);successes[profile]+=a.success;
  std::cout<<"style="<<profile<<" xyz="<<xyz[0]<<","<<xyz[1]<<","<<xyz[2]<<" decisions="<<a.success<<" history="<<a.history<<'\n';
 }
 for(int profile=0;profile<8;++profile){CHECK(successes[profile]>0);}
}
static void constraints(){for(int profile=0;profile<8;++profile)for(int kind=1;kind<=7;++kind){const auto r=render(profile,256,.45,.75,.65,true,true,2,4,4,kind);if(kind==4)CHECK(r.success==0);}
 for(int key=0;key<12;++key)for(int num:{3,5,7}){const auto a=render(key%8,128,.45,.75,.65,true,true,key,num,8);const auto b=render(key%8,1024,.45,.75,.65,true,true,key,num,8);CHECK(a.midi==b.midi&&a.commits==b.commits);}
 for(auto meter:{std::pair<int,int>{3,4},{5,4},{6,8},{9,8},{12,8}}){const auto a=render(5,128,.45,.75,.65,true,true,2,meter.first,meter.second);const auto b=render(5,1024,.45,.75,.65,true,true,2,meter.first,meter.second);CHECK(a.midi==b.midi&&a.commits==b.commits);}
 for(int profile=0;profile<8;++profile)for(double bpm:{60.,137.})for(float swing:{0.f,.65f,.95f}){const auto a=render(profile,128,.45,.75,.65,true,true,2,4,4,0,bpm,swing);const auto b=render(profile,1024,.45,.75,.65,true,true,2,4,4,0,bpm,swing);CHECK(a.midi==b.midi&&a.commits==b.commits);}
}
static void lifecycle(){
 for(int style=0;style<8;++style){
  auto a=render(style,128,.45,.75,.65,true,true,2,4,4,0,100.,.65f,0,true);
  auto b=render(style,1024,.45,.75,.65,true,true,2,4,4,0,100.,.65f,0,true);
  CHECK(a.midi==b.midi&&a.commits==b.commits);
 }
 ExecutionTestAccess::proof();ExecutionTestAccess::heldForeground();ExecutionTestAccess::admittedCellMayDevelop();ExecutionTestAccess::unspecifiedSourcesContinue();
 for(int profile=0;profile<8;++profile)for(int mode=1;mode<=3;++mode){
  const auto a=render(profile,128,.45,.75,.65,true,true,2,4,4,0,100.,.65f,mode);
  const auto b=render(profile,1024,.45,.75,.65,true,true,2,4,4,0,100.,.65f,mode);
  CHECK(a.midi==b.midi&&a.commits==b.commits);
 }
 struct Message {uint64_t value=0,inverse=~uint64_t{};};ValueMailbox<Message> mailbox;CHECK(mailbox.publish({0,~uint64_t{}}));
 std::atomic<bool> done{false};
 auto read=[&]{while(!done.load()){Message m;if(mailbox.read(m))CHECK(m.inverse==~m.value);}};
 std::thread a(read),b(read);for(uint64_t i=1;i<20000;++i)mailbox.publish({i,~i});done=true;a.join();b.join();
 auto g=std::make_unique<Generator>();g->reset();auto session=std::make_unique<AlternativeSession>();
 Settings s;selectStyle(s,ProfileId::neutral);s.key=0;s.x=.45f;s.y=.75f;s.z=.65f;s.variety=.6f;
 Transport t;t.playing=true;t.sampleRate=48000;t.bpm=100;EventList out;int64_t sample=0;int ledger[16][128]{};
 auto tick=[&](AlternativeCommand command=AlternativeCommand::none,bool poll=true){t.ppq=sample/28800.;out.clear();
  {NoAllocations guard;if(poll)session->before(*g,t,s,128,command);g->process(t,s,128,out);session->after(*g,t,128);}
  for(int i=0;i<out.size;++i){const auto& e=out.events[i];if(!e.type){int& held=ledger[e.channel-1][e.note];if(e.velocity){CHECK(!held);held=1;}else{CHECK(held);held=0;}}}
  sample+=128;
 };
 auto wait=[&]{if(session->status==AlternativeStatus::searching){for(int n=0;n<10000&&!session->searchFinished();++n)std::this_thread::sleep_for(std::chrono::milliseconds(1));CHECK(session->searchFinished());}};
 while(sample<230400)tick();
 for(int i=0;i<6;++i)tick(AlternativeCommand::alternative);wait();
 while(sample<691200)tick();CHECK(session->historySize==1);const auto committed=g->interpretationCommit();CHECK(committed>0);
 s.padPattern=PadGated;s.bassPattern=BassEighth;s.arpFigure=ArpDown;
 tick(AlternativeCommand::back);wait();tick();CHECK(session->status==AlternativeStatus::backUnavailable&&session->historySize==1);CHECK(g->interpretationCommit()==committed);
 // No late adoption after target changes, stop, seek, loop or style switch.
 s.padPattern=PadAuto;s.bassPattern=BassAuto;s.arpFigure=ArpAuto;
 tick(AlternativeCommand::alternative);s.x=.1f;tick();CHECK(session->status==AlternativeStatus::cancelled);CHECK(g->interpretationCommit()==committed);
 tick(AlternativeCommand::alternative);sample+=115200;tick();CHECK(session->status==AlternativeStatus::cancelled);
 tick(AlternativeCommand::alternative);sample-=57600;tick();CHECK(session->status==AlternativeStatus::cancelled);
 tick(AlternativeCommand::alternative);t.playing=false;tick();CHECK(session->status==AlternativeStatus::stopped);
 for(const auto& ch:ledger)for(int note:ch)CHECK(!note);
 t.playing=true;selectStyle(s,ProfileId::johnCarpenter);tick();CHECK(!session->historySize);
 auto idea=g->captureInterpretation(s);auto bad=idea;bad.layers[0]=987654321;CHECK(!g->interpretationAllowed(bad,s));bad=idea;bad.sequences[1]=987654321;CHECK(!g->interpretationAllowed(bad,s));
 t.playing=false;tick();for(const auto& ch:ledger)for(int note:ch)CHECK(!note);
 // Own chord sequences cannot silently be replaced by an old history entry.
 g->reset();s.custom=true;s.customChords[0]={0,Min,8};t.playing=true;sample=0;tick();idea=g->captureInterpretation(s);CHECK(g->interpretationAllowed(idea,s));s.customChords[0].type=Maj;CHECK(!g->interpretationAllowed(idea,s));t.playing=false;tick();
 s.custom=false;selectStyle(s,ProfileId::neutral);s.x=.45f;s.y=.75f;s.z=.65f;t.playing=true;sample=0;tick();
 tick(AlternativeCommand::alternative);wait();const auto ticket=g->interpretationCommit();const auto end=sample+16*28800;
 while(sample<end)tick(AlternativeCommand::none,false);
 tick();CHECK(session->status==AlternativeStatus::expired&&g->interpretationCommit()==ticket);t.playing=false;tick();
 for(const auto& ch:ledger)for(int note:ch)CHECK(!note);

}
int main(int argc,char** argv){NoDenormals denormals;const std::string mode=argc>1?argv[1]:"all";
 if(mode=="baseline"||mode=="all")baseline();if(mode=="decisions"||mode=="all")decisions();if(mode=="constraints"||mode=="all")constraints();if(mode=="lifecycle"||mode=="all")lifecycle();
 std::cout<<"Alternative "<<mode<<" passed; no audio allocations, balanced ownership\n";
}
