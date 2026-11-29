#include "TestSupport.h"
#include "ScoreEngine.h"
#include <map>
#include <vector>
#include <tuple>
using namespace stromscore;using namespace stromscore::composition;using namespace stromscore::musicaltime;
namespace stromscore {struct ExecutionTestAccess {
 static void noInventedArpPrefix(){
  Settings s;s.profile=ProfileId::jerryGoldsmith;s.policy=goldsmithPolicy;s.y=.9f;s.arpFigure=ArpCircle;
  Generator g;g.cur=&s;g.lastProfile=s.profile;g.current=wendungIndex(GenreScore,static_cast<WendungId>(90058),s.profile);g.meter=Meter::from(4,4);g.still=false;g.on[kArp]=true;g.wendungTime=17*quarter;g.chasingPatterns=true;
  for(int at=0;at<17;++at){const auto time=at*quarter;g.nowTime=time;EventList e;const auto p=g.locate(time);CHECK(p.chordStartTime>time);g.playArpeggio(time,0,p,p.phrase,s,e);CHECK(e.size==0&&g.numActive==0);}
 }
 static void eventBudget(){
  Settings s;s.profile=ProfileId::jerryGoldsmith;s.policy=goldsmithPolicy;s.x=.4f;s.y=.7f;s.z=.6f;s.variation=3;s.variety=.5f;s.key=2;
  Generator g;g.cur=&s;g.lastProfile=s.profile;g.current=Generator::pick(s,0);g.meter=Meter::from(4,4);g.still=false;g.on[kAkzent]=true;EventList e;
  Tick entry{};for(;entry<32*quarter&&!g.figureEvent.ready;entry+=quarter){g.nowTime=entry;g.prepareFigureEvent(entry,s,0,e);}
  CHECK(g.figureEvent.ready&&g.figureEventSlot==-1);entry=g.figureEvent.begin;
  g.on[kAkzent]=false;g.prepareFigureEvent(entry+Tick{1},s,0,e);CHECK(!g.figureEvent.ready&&g.figureEventSlot==-1);
  g.on[kAkzent]=true;g.prepareFigureEvent(entry,s,0,e);CHECK(g.figureEvent.ready&&g.figureEventSlot==-1);
  g.nowTime=g.figureEvent.begin+g.figureEvent.figure.attacks[0].at;g.sequenceEmission=true;g.renderFigureEvent(g.nowTime,s,0,e);CHECK(e.size>0&&g.figureEventSlot==0);
 }
 static void scoped(){
  Settings s;s.profile=ProfileId::jerryGoldsmith;s.policy=goldsmithPolicy;
  const auto& source=*std::find_if(std::begin(goldsmith::sources),std::end(goldsmith::sources),[](const auto& v){return v.id==93022;});
  for(int key=0;key<12;++key){s.key=key;Generator g;g.cur=&s;g.lastProfile=s.profile;g.current=wendungIndex(GenreScore,static_cast<WendungId>(90034),s.profile);g.meter=Meter::from(4,4);g.still=false;
   CHECK(g.current>=0);const auto c=g.chordFor(g.locate(Tick{}),kArp,s);
   for(int n=0;n<source.tones;++n)CHECK(g.sequencePitch(source,n,c,s,60+key,Tick{}));
   CHECK(!g.sequencePitch(source,0,c,s,61+key,Tick{}));
   g.current=wendungIndex(GenreScore,static_cast<WendungId>(90001),s.profile);CHECK(!g.sequencePitch(source,0,c,s,60+key,Tick{}));
   g.current=wendungIndex(GenreScore,static_cast<WendungId>(90034),s.profile);SequenceUse use{&source,Tick{},60+key};
   CHECK(!g.sequenceFits(use,Tick{},s,OutBassShort));CHECK(!g.sequenceFits(use,Tick{},s,OutCounter));
   g.on[kBass]=true;EventList e;g.prepareSequencePedal(Tick{},s,0,e);CHECK(!g.independentPedal.contains(Tick{}));
  }
 }
};}
using Row=std::tuple<int64_t,int,int,int,int,int>;
static Settings settings(float x,float y,float z){Settings s;s.profile=ProfileId::jerryGoldsmith;s.policy=goldsmithPolicy;s.x=x;s.y=y;s.z=z;s.scene=false;s.sceneBars=0;s.melody=true;s.motif=s.melodyMotif=true;return s;}
static std::vector<Row> render(Settings s,int block,int bars,bool travel=false,bool jumps=false,RememberedMotif* memory=nullptr){
 Generator g;Transport t;t.bpm=100;t.playing=true;EventList e;std::map<std::pair<int,int>,int> held;std::vector<Row> rows;
 const int64_t total=bars*115200LL;
 auto collect=[&](int64_t at){CHECK(!e.overflow);for(int i=0;i<e.size;++i){const auto& n=e.events[i];rows.emplace_back(at+n.offset,n.out,n.channel,n.note,n.velocity,n.type);if(n.type)continue;auto& state=held[{n.channel,n.note}];CHECK(n.velocity?state==0:state==1);state+=n.velocity?1:-1;}e.clear();};
 for(int64_t at=0;at<total;){const int n=static_cast<int>(std::min<int64_t>({block,total-at,7200-at%7200}));
  if(travel){s.x=static_cast<float>((at/7200)%101)/100.f;s.y=.2f+.8f*static_cast<float>((at/7200*3)%101)/100.f;s.z=static_cast<float>((at/7200*7)%101)/100.f;}
  t.ppq=at/28800.;if(jumps&&at>=total/2)t.ppq-=16.125;
  {NoAllocations guard;g.process(t,s,n,e);}collect(at);at+=n;
 }
 if(memory)*memory=g.rememberedMotif(OutTupfer);
 t.playing=false;g.process(t,s,block,e);collect(total);for(const auto& n:held)CHECK(n.second==0);return rows;
}
int main(){
 CHECK(findProfile(ProfileId::jerryGoldsmith));CHECK(valid(goldsmithPolicy.sequences));
 for(const auto& s:goldsmith::sources)CHECK(valid(s));for(const auto& s:goldsmith::events)CHECK(valid(s));for(const auto& s:goldsmith::leads)CHECK(valid(s));for(const auto& s:goldsmith::figures)CHECK(valid(s));
 ExecutionTestAccess::scoped();ExecutionTestAccess::noInventedArpPrefix();ExecutionTestAccess::eventBudget();
 // A sequencer profile can explicitly retain GS as a real melodic track.
 {auto s=settings(.2f,.45f,.45f);s.key=0;s.melody=false;s.solo[kGegenstimme]=true;s.variety=0;
  const auto track=outputDescription(s,OutCounter).track;RoleNeed need;need.range=track.instrument.range;CHECK(suitable(track,need));
  bool found=false;for(int v=1;v<=512;++v){s.variation=v;if(static_cast<int>(wendungAt(s.genre,Generator::pick(s,0),s.profile).id)==90006){found=true;break;}}CHECK(found);
  const auto rows=render(s,512,3);std::vector<int> pitches;for(auto r:rows)if(std::get<1>(r)==OutCounter&&std::get<4>(r)>0)pitches.push_back(std::get<3>(r));
  CHECK(pitches.size()>=6);CHECK(std::equal(pitches.begin(),pitches.begin()+6,std::vector<int>{74,72,69,77,76,74}.begin()));
 }

 // Exact additive voicing reached by the normal picker. Existing tones are
 // never reattacked when the next canonical voice enters.
 {auto s=settings(.5f,.2f,.3f);s.key=0;s.melody=false;s.mute[kGegenstimme]=true;s.variety=0;bool found=false;
  for(int v=1;v<=256;++v){s.variation=v;const auto id=wendungAt(s.genre,Generator::pick(s,0),s.profile).id;if(static_cast<int>(id)==90047){found=true;break;}}CHECK(found);
  const auto rows=render(s,512,5);std::vector<std::pair<int64_t,int>> notes;
  for(auto r:rows)if(std::get<1>(r)==OutPadLong&&std::get<4>(r)>0)notes.push_back({std::get<0>(r),std::get<3>(r)});
  CHECK((notes==std::vector<std::pair<int64_t,int>>{{0,64},{115200,65},{230400,67},{345600,69}}));
  for(auto r:rows)CHECK(std::get<1>(r)!=OutBassLong&&std::get<1>(r)!=OutBassShort);
  s.rangeOn[0]=true;s.rangeLo[0]=s.rangeHi[0]=64;const auto unavailable=render(s,512,5);for(auto r:unavailable)CHECK(!(std::get<1>(r)==OutPadLong&&std::get<4>(r)>0));
  s.solo[kArp]=true;s.layerIntensity[kArp]=.7f;s.arpFigure=ArpCell;s.arpRate=RateSixteenth;const auto cell=render(s,128,1);int attacks=0;for(auto r:cell)if(std::get<1>(r)==OutArp&&std::get<4>(r)>0){CHECK(std::get<3>(r)%12==4);++attacks;}CHECK(attacks>0);
 }
 {auto s=settings(.4f,.65f,.75f);s.key=0;s.melody=false;s.mute[kGegenstimme]=true;s.variety=0;bool found=false;
  for(int v=1;v<=256;++v){s.variation=v;if(static_cast<int>(wendungAt(s.genre,Generator::pick(s,0),s.profile).id)==90008){found=true;break;}}CHECK(found);
  const auto rows=render(s,512,2);int e=0,bb=0;
  for(auto r:rows)if(std::get<1>(r)==OutPadLong&&std::get<4>(r)>0){e+=std::get<3>(r)==64;bb+=std::get<3>(r)==58;}CHECK(e==1&&bb==1);
 }
 // An explicitly notated low pedal survives harmonic and eight-bar phrase
 // boundaries without being replaced by an automatic LB reattack figure.
 {const auto* h=findHarmonyTemplate(static_cast<WendungId>(90026));CHECK(h);auto s=settings(h->x,h->y,h->z);s.key=0;s.melody=false;s.mute[kGegenstimme]=true;s.variety=0;int steps=0;for(int i=0;i<h->count;++i)steps+=16*h->chords[i].bars;bool found=false;
  for(int v=1;v<=512;++v){s.variation=v;if(wendungAt(s.genre,Generator::pick(s,0),s.profile).id==h->id&&wendungAt(s.genre,Generator::pick(s,steps*7+3),s.profile).id==h->id){found=true;break;}}CHECK(found);
  for(int key=0;key<12;++key){s.key=key;const auto rows=render(s,512,16);int attacks=0;for(auto r:rows)if(std::get<1>(r)==OutBassLong&&std::get<4>(r)>0){CHECK(std::get<3>(r)==38+key);++attacks;}CHECK(attacks==1);}
 }
 // Quiet source-bound bass is a real sustained claim, not a rhythmic minimum.
 for(int key=0;key<12;++key){auto s=settings(0,0,0);s.key=key;s.melody=false;s.mute[kGegenstimme]=true;s.octave[kBass]=-2;s.rangeOn[1]=true;s.rangeLo[1]=24;s.rangeHi[1]=67;
  const auto rows=render(s,512,16);int attacks=0;for(auto r:rows)if(std::get<1>(r)==OutBassLong&&std::get<4>(r)>0){CHECK(std::get<0>(r)==0);CHECK(std::get<3>(r)>=24&&std::get<3>(r)<=67);++attacks;}CHECK(attacks==1);
  auto old=s;old.policy.layers.quietBoundBass=false;for(auto r:render(old,512,8))CHECK(!(std::get<1>(r)==OutBassLong&&std::get<4>(r)>0));
  s.mute[kBass]=true;for(auto r:render(s,512,8))CHECK(std::get<1>(r)!=OutBassLong&&std::get<1>(r)!=OutBassShort);
 }
 {auto s=settings(0,0,0);s.melody=false;s.mute[kGegenstimme]=true;s.bassPattern=BassQuarter;s.policy.sequences.contextualEvents=false;auto old=s;old.policy.layers.quietBoundBass=false;CHECK(render(s,512,8)==render(old,512,8));s.follow[kBass]=false;old.follow[kBass]=false;CHECK(render(s,512,8)==render(old,512,8));}
 // A genuine remembered seed does not lock out compatible independent TU cells.
 {auto s=settings(.4f,.7f,.6f);s.key=2;s.melody=false;s.mute[kGegenstimme]=true;s.variation=3;s.variety=.5f;s.octave[kBass]=-2;s.rangeOn[1]=true;s.rangeLo[1]=24;s.rangeHi[1]=67;s.rangeOn[3]=true;s.rangeLo[3]=60;s.rangeHi[3]=84;
  auto old=s;old.policy.sequences.contextualEvents=false;old.policy.layers.quietBoundBass=false;RememberedMotif before,after;
  auto a=render(old,512,64,false,false,&before),b=render(s,512,64,false,false,&after);CHECK(before.complete&&after.complete&&before.vocabularyId==after.vocabularyId&&before.identity==after.identity);
  auto tu=[](const auto& rows){int n=0;for(auto r:rows)n+=std::get<1>(r)==OutTupfer&&std::get<4>(r)>0;return n;};CHECK(tu(a)==2&&tu(b)>=4&&tu(b)<=20);
  auto others=[](auto rows){rows.erase(std::remove_if(rows.begin(),rows.end(),[](auto r){return std::get<1>(r)==OutTupfer;}),rows.end());std::sort(rows.begin(),rows.end());return rows;};CHECK(others(a)==others(b));
  CHECK(b==render(s,128,64));CHECK(b==render(s,1024,64));
  s.mute[kAkzent]=true;CHECK(tu(render(s,512,16))==0);s.mute[kAkzent]=false;s.solo[kArp]=true;CHECK(tu(render(s,512,16))==0);
 }
 // Real automatic picker, no source injection. Sparse corner must start immediately.
 auto quiet=settings(0,0,0);quiet.melody=false;quiet.mute[kGegenstimme]=true;const auto q=render(quiet,512,16);CHECK(!q.empty());CHECK(std::get<0>(q.front())==0);CHECK(std::get<4>(q.front())>0);
 {auto transported=quiet;transported.octave[kBass]=-2;transported.rangeOn[1]=true;transported.rangeLo[1]=24;transported.rangeHi[1]=67;CHECK(render(transported,128,32,false,true)==render(transported,512,32,false,true));}
 for(int key=0;key<12;++key){auto s=settings(.3f,.7f,.7f);s.key=key;s.variation=key+1;s.rangeOn[1]=true;s.rangeLo[1]=24;s.rangeHi[1]=67;s.octave[kBass]=-2;s.rangeOn[2]=true;s.rangeLo[2]=60;s.rangeHi[2]=86;
  const auto baseline=render(s,512,16,true);CHECK(baseline==render(s,128,16,true));CHECK(baseline==render(s,1024,16,true));
 }
 for(int num:{3,5,7}){auto s=settings(.3f,.8f,.8f);s.meterNum=num;s.meterDen=8;CHECK(render(s,128,8)==render(s,512,8));}
 auto s=settings(.3f,.8f,.8f);s.swing=.65f;CHECK(render(s,128,32,true,true)==render(s,512,32,true,true));
 s.padPattern=PadPulse;s.bassPattern=BassQuarter;s.arpFigure=ArpUp;s.arpRate=RateSixteenth;s.follow[0]=s.follow[1]=s.follow[2]=false;CHECK(render(s,128,16)==render(s,512,16));
 std::cout<<"Goldsmith: automatic production, 12 keys, exact scoped foreign component, ranges, blocks, jumps, odd meters, manual settings, note balance and no allocations passed\n";
}
