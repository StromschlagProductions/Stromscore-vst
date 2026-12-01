#include "TestSupport.h"
#include "ScoreEngine.h"
#include <map>
#include <tuple>
#include <vector>
using namespace stromscore;
using namespace stromscore::composition;
using namespace stromscore::musicaltime;

namespace stromscore {struct ExecutionTestAccess {
 static void prime(Generator& g,const Settings& s,const SequenceSource* source=nullptr){
  g.cur=&s;g.genre=s.genre;g.lastProfile=s.profile;g.current=wendungIndex(s.genre,static_cast<WendungId>(61034),s.profile);
  CHECK(g.current>=0);g.meter=Meter::from(4,4);g.phraseBars=8;g.phraseIndex=0;
  std::fill(std::begin(g.on),std::end(g.on),true);g.sequences[0]={source,{},36,s.key,s.variation};
 }
 static bool prepare(Generator& g,Tick time,const Settings& s,EventList& events){g.cur=&s;g.nowTime=time;NoAllocations guard;return g.prepareBassTransition(time,s,0,events);}
 static auto plan(const Generator& g){return g.bassHandover.plan;}
 static auto use(const Generator& g){return g.sequences[0];}
 static bool bound(const Generator& g){return g.bassHandover.boundLong;}
 static void markBound(Generator& g){g.bassHandover.boundLong=true;}
 static void reenter(Generator& g){g.bassHandover.reenter=true;}
 static void claim(Generator& g,const Settings& s,EventList& e){g.cur=&s;g.nowTime={};g.noteOn(OutBassShort,36,80,4*quarter,0,e);}
 static void pedal(Generator& g,const Settings& s,EventList& e){g.cur=&s;g.nowTime={};g.noteOn(OutBassLong,24,65,64*quarter,0,e,true);}
 static void stockLong(Generator& g,const Settings& s,EventList& e){g.cur=&s;g.nowTime={};g.noteOn(OutBassLong,36,65,4*quarter,0,e);g.bassHandover.retireBoundLong=true;}
 static void conflict(Generator& g){g.current=kCustomWendung;g.custom={};g.custom.n=1;g.custom.ch[0]={1,Min,8};g.custom.coloration=ChordColoration::protectedColor;g.resetVoicing();}
 static void heldHarmony(Generator& g){conflict(g);g.custom.ch[0].root=0;}
 static void play(Generator& g,Tick time,const Settings& s,EventList& e){g.cur=&s;g.nowTime=time;g.renderSequences(time,s,0,e);}
};}

static SequenceSource source(int id,float lo,float hi,int attacks=4){
 SequenceSource s;s.id=id;s.reference="test cell";s.bass=true;s.chordBound=true;s.tones=1;s.pitches[0]=0;s.functions[0]='A';s.count=attacks;s.period=4*quarter;
 for(int i=0;i<attacks;++i)s.attacks[i]={s.period*i/attacks,Tick{84},80};
 s.domains={{{0,1},{lo,hi},{0,1}}};s.rhythmDomains={{{0,1},{0,1},{0,1}}};CHECK(valid(s));return s;
}
static Settings settings(){Settings s;selectStyle(s,ProfileId::johnCarpenter);s.key=0;s.x=.3f;s.y=.4f;s.z=.2f;s.melody=false;return s;}

using Row=std::tuple<int64_t,int,int,int,int,int>;
static std::vector<Row> render(int block,int scenario=0,float swing=0.f,int key=2){
 Generator g;auto s=settings();s.key=key;s.variety=.1f;s.variation=3;s.swing=swing;
 Transport t;t.playing=true;t.bpm=100;t.sampleRate=48000;EventList events;std::vector<Row> rows;std::map<std::pair<int,int>,int> open;
 const int64_t total=32LL*115200;
 auto collect=[&](int64_t sample){CHECK(!events.overflow);for(int i=0;i<events.size;++i){const auto& e=events.events[i];
  if(!e.type){auto& count=open[{e.channel,e.note}];if(e.velocity){CHECK(count==0);++count;}else{CHECK(count==1);--count;}}
  rows.emplace_back(sample+e.offset,e.out,e.channel,e.note,e.velocity,e.type);
 }};
 for(int64_t at=0;at<total;){
  // Identical automation timestamps, irrespective of the host block partition.
  const int n=static_cast<int>(std::min<int64_t>({block,total-at,1920-at%1920}));const auto bar=(at/1920*1920)/115200.;
  if(scenario==0){s.y=.12f+.78f*(.5f-.5f*std::cos(bar*.15));s.z=.1f+.8f*(.5f-.5f*std::cos(bar*.15));}
  if(scenario==1){s.y=int(bar/4)%2?.9f:.18f;s.z=int(bar/4)%2?.85f:.1f;}
  if(scenario==2||(scenario>=8&&scenario<=11)){s.x=.5+.45*std::sin(bar*.13);s.y=.65+.25*std::sin(bar*.11);s.z=.5+.45*std::cos(bar*.17);}
  if(scenario==12){s.x=.45f;s.y=.65f;s.z=.45f;s.mute[kBass]=bar<15.25;}
  if(scenario==10&&bar>=3.125)s.bassPattern=BassQuarter;
  if(scenario==11&&bar>=3.125)s.follow[kBass]=false;
  if(scenario>=3&&scenario<=7){s.y=.4f;s.z=.2f;if(scenario==3)s.bassPattern=BassQuarter;if(scenario==4)s.follow[kBass]=false;
   if(scenario==5){s.rangeOn[1]=true;s.rangeLo[1]=36;s.rangeHi[1]=48;s.octave[kBass]=-2;}
   if(scenario==6){s.mute[kBass]=bar>=8&&bar<12;s.solo[kArp]=bar>=16&&bar<20;}
   if(scenario==7){s.channel[OutBassLong]=bar<12?3:12;s.channel[OutBassShort]=bar<12?4:13;}
  }
  t.ppq=at/28800.;if(scenario==8&&bar>=16)t.ppq-=32;if(scenario==9&&bar>=16)t.ppq+=17.125;
  events.clear();{NoAllocations guard;g.process(t,s,n,events);}collect(at);at+=n;
  if((scenario==10||scenario==11)&&bar>=3.125)CHECK(!ExecutionTestAccess::bound(g));
  if(scenario==10&&bar>=3.125)for(auto [note,count]:open)if(note.first==3)CHECK(count==0);
  const auto& use=g.inspectSequences()[0];CHECK(!use.source||use.origin<=execution::floorTime(t.ppq+n/28800.));
 }
 t.playing=false;events.clear();{NoAllocations guard;g.process(t,s,block,events);}collect(total);
 for(auto [key,count]:open)CHECK(count==0);return rows;
}

int main(){
 CHECK(transitionBoundary(quarter+Tick{120},{},4*quarter,4*quarter,false)==4*quarter);
 CHECK(transitionBoundary(quarter+Tick{120},{},4*quarter,4*quarter,true)==2*quarter);
 CHECK(transitionBoundary(4*quarter,{},4*quarter,4*quarter,false)==4*quarter);
 auto old=source(99001,0,.6f),next=source(99002,.5f,1,8);SequenceSource sources[]={old,next};
 {auto s=settings();s.policy.sequences.sources=sources;s.policy.sequences.count=2;Generator g;ExecutionTestAccess::prime(g,s,&sources[0]);EventList e;
  ExecutionTestAccess::pedal(g,s,e);e.clear();CHECK(!ExecutionTestAccess::prepare(g,quarter,s,e));s.y=.65f;
  CHECK(ExecutionTestAccess::prepare(g,quarter+Tick{120},s,e));auto p=ExecutionTestAccess::plan(g);
  CHECK(p.pending&&p.at==4*quarter&&p.previous.source==&sources[0]&&p.desired.source==&sources[1]);CHECK(e.size==0);
  s.y=.55f;ExecutionTestAccess::prepare(g,quarter+Tick{240},s,e);CHECK(!ExecutionTestAccess::plan(g).pending);CHECK(ExecutionTestAccess::use(g).source==&sources[0]);
  s.y=.95f;ExecutionTestAccess::prepare(g,quarter+Tick{360},s,e);CHECK(ExecutionTestAccess::plan(g).at==2*quarter);
  ExecutionTestAccess::prepare(g,2*quarter,s,e);CHECK(!ExecutionTestAccess::plan(g).pending);CHECK(ExecutionTestAccess::use(g).source==&sources[1]);
  ExecutionTestAccess::play(g,2*quarter,s,e);
  for(int i=0;i<e.size;++i)CHECK(e.events[i].out!=OutBassLong);
 }
 // A present conflict retires the physical claim immediately; no unauthorized
 // pitch is prolonged until the upcoming metric entry.
 {auto s=settings();s.policy.sequences.sources=sources;s.policy.sequences.count=2;Generator g;ExecutionTestAccess::prime(g,s,&sources[0]);EventList e;
  ExecutionTestAccess::claim(g,s,e);e.clear();ExecutionTestAccess::prepare(g,quarter,s,e);ExecutionTestAccess::conflict(g);s.y=.65f;
  ExecutionTestAccess::prepare(g,quarter+Tick{120},s,e);CHECK(ExecutionTestAccess::plan(g).urgency==TransitionUrgency::conflict);
  CHECK(e.size==1&&e.events[0].velocity==0&&e.events[0].note==36);CHECK(!ExecutionTestAccess::use(g).source);
 }
 // The late tail of JC-B048 is silent. Its newly planned entry is complete and
 // audible, not a phase reset of any already running performer.
 {auto longCell=source(99003,0,1);longCell.count=56;longCell.period=32*quarter;
  for(int i=0;i<56;++i)longCell.attacks[i]={i*quarter/2,Tick{84},80};CHECK(valid(longCell));const auto identity=sequenceIdentity(longCell);
  CHECK(transitionOrigin(longCell,{},60*quarter,4*quarter)==60*quarter);CHECK(transitionOrigin(longCell,{},Tick{},4*quarter)==Tick{});
  auto s=settings();s.policy.sequences.sources=&longCell;s.policy.sequences.count=1;Generator g;ExecutionTestAccess::prime(g,s);ExecutionTestAccess::heldHarmony(g);EventList e;
  ExecutionTestAccess::prepare(g,56*quarter,s,e);s.y=.5f;ExecutionTestAccess::prepare(g,60*quarter,s,e);
  CHECK(ExecutionTestAccess::use(g).source==&longCell);CHECK(ExecutionTestAccess::use(g).origin==60*quarter);
  ExecutionTestAccess::play(g,60*quarter,s,e);CHECK(e.size>0);CHECK(sequenceIdentity(longCell)==identity);
  // Explicit re-entry after a manual/muted period works without an XYZ change.
  Generator fresh;ExecutionTestAccess::prime(fresh,s);ExecutionTestAccess::heldHarmony(fresh);ExecutionTestAccess::reenter(fresh);e.clear();
  ExecutionTestAccess::prepare(fresh,60*quarter,s,e);CHECK(ExecutionTestAccess::use(fresh).source==&longCell);CHECK(ExecutionTestAccess::use(fresh).origin==60*quarter);
 }
 for(int scenario=0;scenario<13;++scenario)for(float swing:{0.f,.6f})CHECK(render(127,scenario,swing)==render(1024,scenario,swing));
 for(bool retain:{false,true}){
  auto s=settings();FigureHarmonyBinding binding{61034,false,false,retain};s.policy.sequences.harmonies=&binding;s.policy.sequences.harmonyCount=1;
  Generator g;ExecutionTestAccess::prime(g,s,&sources[0]);EventList e;ExecutionTestAccess::stockLong(g,s,e);e.clear();ExecutionTestAccess::play(g,quarter,s,e);
  int retired=0,attacks=0;for(int i=0;i<e.size;++i){const auto& n=e.events[i];retired+=n.out==OutBassLong&&n.velocity==0;attacks+=n.out==OutBassShort&&n.velocity>0;}
  CHECK(attacks==1);CHECK(retired==(retain?0:1));
 }
 for(bool registerChange:{false,true}){
  auto s=settings();Generator g;ExecutionTestAccess::prime(g,s,&sources[0]);EventList e;
  ExecutionTestAccess::prepare(g,quarter,s,e);ExecutionTestAccess::stockLong(g,s,e);ExecutionTestAccess::markBound(g);e.clear();
  if(registerChange){s.rangeOn[1]=true;s.rangeLo[1]=48;s.rangeHi[1]=60;}else s.key=1;
  CHECK(!ExecutionTestAccess::prepare(g,quarter+Tick{120},s,e));CHECK(!ExecutionTestAccess::bound(g));
  CHECK(std::any_of(e.events.begin(),e.events.begin()+e.size,[](const auto& n){return n.out==OutBassLong&&n.velocity==0;}));
 }
 // DS-B13 is a real eight-bar bass source with a nearly bar-long first note.
 // A preference change must finish that actual gate, not cut it at beat two.
 {
  const SequenceSource* held=nullptr;for(const auto& item:darkSynth::sources)if(item.id==4113)held=&item;CHECK(held);
  SequenceSource pair[]={*held,source(99004,0,1,8)};auto s=settings();s.policy.sequences.sources=pair;s.policy.sequences.count=2;
  Generator g;ExecutionTestAccess::prime(g,s,&pair[0]);ExecutionTestAccess::heldHarmony(g);EventList e;
  ExecutionTestAccess::prepare(g,Tick{},s,e);ExecutionTestAccess::play(g,Tick{},s,e);e.clear();s.z=.35f;
  ExecutionTestAccess::prepare(g,quarter+Tick{120},s,e);CHECK(ExecutionTestAccess::plan(g).at==4*quarter);CHECK(e.size==0);
 }
 for(int key=0;key<12;++key)render(512,2,.3f,key);
 std::cout<<"Bass handovers: phase, whole-cell completion, urgency, reversal, conflict, routing, range, transport, ownership and block partitions passed\n";
}
