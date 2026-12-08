#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <vector>
#include <tuple>
#include <set>
#include <fstream>
using namespace stromscore;
using namespace stromscore::composition;
namespace stromscore {struct ExecutionTestAccess {
 static void observe(const Generator& g,std::set<int>& figures,std::set<unsigned>& motifs){
  (void)figures; // Figure evidence comes from actual emitted MIDI below.
  for(int o:{OutMelody,OutCounter}){auto id=g.voice(o).motif.material(g.motifCatalog).vocabularyId;if(id)motifs.insert(id);}
 }
 static void rootBassContract(){
  Settings s;selectStyle(s,ProfileId::xmas);s.key=0;s.x=.6f;s.y=.2f;s.z=0;s.variety=0;s.automaticDevelopment=true;
  auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();g->process({true,0,100,48000},s,64,*out);g->musicalMorph={};g->current=wendungIndex(GenreScore,static_cast<WendungId>(110046),ProfileId::xmas);g->style=g->current;g->cur=&s;
  CHECK(g->W().n==9);{LayerAttack q;q.reference=PitchReference::nearestBassFifth;CHECK(g->layerPitch(q,{0,Colour0_4_6,1,0},s,OutBassShort,Tick{})==42);CHECK(g->layerPitch(q,{0,Maj,1,0},s,OutBassShort,Tick{})==43);q.reference=PitchReference::bassFifth;CHECK(g->layerPitch(q,{0,Colour0_4_6,1,0},s,OutBassShort,Tick{})==48);}const auto* binding=g->layerBinding(s);CHECK(binding);const auto* source=findHarmonyTemplate(g->W().id);CHECK(source);for(int slot=0;slot<9;++slot)CHECK(g->layerBass(*binding,slot)==60+sourceVoicing(*source,slot,g->W().ch[slot].type).bass);CHECK(g->W().ch[3].barDivisor==2);
  for(const auto& h:harmonyTemplates)if(h.colours>=0){auto w=playbackTemplate(int(&h-harmonyTemplates.data()));
   for(float z:{0.f,.2f,.6f}){const auto& c=preparedColour(w,z);CHECK(c.id==w.id&&c.n==w.n);
    for(int i=0;i<c.n;++i){CHECK(c.ch[i].root==w.ch[i].root&&c.ch[i].bass==w.ch[i].bass&&sameChordSpan(c.ch[i],w.ch[i]));const auto& v=sourceVoicing(h,i,c.ch[i].type);unsigned heard=0;for(int n=0;n<v.count;++n)heard|=pitchBit(v.notes[n]);unsigned expected=0;const auto& shape=kShapes[c.ch[i].type];for(int n=0;n<shape.n;++n)expected|=pitchBit(c.ch[i].root+shape.iv[n]);CHECK(heard==expected);}
   }
  }
  for(const auto& h:harmonyTemplates)if(h.colours>=0&&wendungIndex(GenreScore,h.id,ProfileId::xmas)>=0){g->current=wendungIndex(GenreScore,h.id,ProfileId::xmas);break;}s.z=1;CHECK(g->W().colours>=0);CHECK(g->rissAvailable(s));CHECK(!g->rissRestricted());g->cur=nullptr;
 }
 static bool original(const AuthoredMotifSource& source,const MotifFigure& figure){return Generator::originalAuthoredFigure(source,figure);}
 static bool preferred(const Generator& g,const Settings& s,int output,int id){const auto* p=g.morphLayerStyle(s);return g.musicalMorph.active&&p&&p->sources[output]==id;}
 static int ordinal(const Generator& g){return g.musicalMorph.corridor;}
};}
using Row=std::tuple<int64_t,int,int,int,int,int>;
struct Result {std::vector<Row> events;std::set<int> figures;std::set<unsigned> motifs;std::set<int> harmonies;int ons[9]{};bool morph=false;int morphBass=0,morphArp=0;};
static Result render(Settings s,int block,int quarters=64,bool moving=false,const Wendung* from=nullptr,const Wendung* to=nullptr){
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();Result r;int ledger[16][128]{};
 auto add=[&](int64_t sample){for(int i=0;i<out->size;++i){const auto e=out->events[i];r.events.emplace_back(sample+e.offset,e.type,e.channel,e.note,e.velocity,e.out);if(e.type)continue;
  int& n=ledger[e.channel-1][e.note];if(e.velocity){CHECK(!n);n=1;++r.ons[e.out];if(e.diagnosticSource>=111000&&e.diagnosticSource<114000)r.figures.insert(e.diagnosticSource);if(e.diagnosticHarmony)r.harmonies.insert(e.diagnosticHarmony);if(ExecutionTestAccess::preferred(*g,s,e.out,e.diagnosticSource)){if(e.out==OutBassShort)++r.morphBass;if(e.out==OutArp)++r.morphArp;}}else{CHECK(n);n=0;}}};
 const int64_t total=int64_t(quarters)*28800;
 for(int64_t at=0;at<total;){int n=int(std::min<int64_t>({block,total-at,28800-at%28800}));const auto q=at/28800;
  if(moving){const auto phase=q%48;const float t=phase<24?phase/23.f:(47-phase)/23.f;s.x=t;s.y=.02f+.92f*t;if(from&&to){const auto phase=q%32;const float u=phase<16?phase/15.f:(31-phase)/15.f;s.x=from->x+u*(to->x-from->x);s.y=from->y+u*(to->y-from->y);}}
  out->clear();{NoAllocations guard;g->process({true,double(at)/28800.,100,48000},s,n,*out);}CHECK(!out->overflow);add(at);
  ExecutionTestAccess::observe(*g,r.figures,r.motifs);r.morph|=ExecutionTestAccess::ordinal(*g)>0;at+=n;
 }
 out->clear();g->process({false,double(quarters),100,48000},s,64,*out);add(total);for(auto& channel:ledger)for(int n:channel)CHECK(!n);return r;
}
static Settings setting(float x,float y,float z){Settings s;selectStyle(s,ProfileId::xmas);s.x=x;s.y=y;s.z=z;s.seed=23;s.key=0;s.melody=true;s.melodyMotif=true;s.motif=true;s.automaticDevelopment=true;s.change=ChangeBeat;return s;}
int main(int argc,char** argv){NoDenormals denormals;
 ExecutionTestAccess::rootBassContract();
 {auto m=xmas::motifs[0];const auto old=musicalContent(m);m.unit=m.unit==musicaltime::sixteenth?musicaltime::Tick{320}:musicaltime::sixteenth;CHECK(musicalContent(m)!=old);}
 for(const auto& f:xmas::figures)for(int i=0;i<f.count;++i)if(f.attacks[i].intent.targetEvent>=0){auto changed=f;changed.attacks[i].intent.targetEvent=(f.attacks[i].intent.targetEvent+1)%f.count;CHECK(musicalContent(f)!=musicalContent(changed));}
 // The new semantics do not invalidate old source identity hashes.
 for(const auto& profile:compositionProfiles)if(static_cast<int>(profile.id)<9)for(int i=0;i<profile.policy->layers.count;++i){const auto& f=profile.policy->layers.figures[i];MaterialHash h;h.add(f.period.value);h.add(f.count);for(int n=0;n<f.count;++n){const auto& a=f.attacks[n];h.add(a.at.value);h.add(a.duration.value);h.add(a.pitch-f.attacks[0].pitch);h.add(int(a.reference));h.add(a.intent.function);h.add(a.intent.resolution);}CHECK(h.value==musicalContent(f));}
 for(const auto& source:xmas::motifs){MotifFigure figure;figure.count=source.count;for(int i=0;i<figure.count;++i)figure.notes[i]={source.unit*source.at[i],source.unit*source.lengths[i],source.pitches[i]-source.pitches[0],64};
  CHECK(ExecutionTestAccess::original(source,figure));figure.notes[0].at+=musicaltime::sixteenth;CHECK(!ExecutionTestAccess::original(source,figure));}
 CHECK(compositionProfiles.size()==11&&customStyleIndex==10);CHECK(wendungCount(GenreScore,ProfileId::xmas)==50);{auto s=setting(.44f,.05f,0);CHECK(Generator::layerActive(s,kArp));s.y=.04f;CHECK(Generator::layerActive(s,kAkzent));selectStyle(s,ProfileId::howardShore);CHECK(!Generator::layerActive(s,kArp));}{auto s=setting(.6f,.08f,0);CHECK(outputDescription(s,OutTupfer).track.instrument.maxDuration==2*musicaltime::quarter);selectStyle(s,ProfileId::howardShore);CHECK(outputDescription(s,OutTupfer).track.instrument.maxDuration==3*musicaltime::sixteenth);}
 for(const auto& f:xmas::figures)CHECK(valid(f));for(const auto& m:xmas::motifs){CHECK(m.count>0&&m.count<=8&&m.contextCount>0);for(int i=0;i<m.contextCount;++i)CHECK(m.contexts[i].harmony);}
 // Source functions address the exact authored voicing; additional melody permissions are local.
 for(const auto& m:xmas::motifs)for(int key=0;key<12;++key){
  for(int i=0;i<m.count;++i)for(int j=0;j<m.contextCount;++j){const auto& c=m.contexts[j];if(!(c.notes&(1u<<i)))continue;
   const auto at=std::max(c.begin,m.unit*m.at[i]);const auto chord=transposePitchMask(c.harmony,key);
   CHECK(authoredPitchMask(m,chord,c.bass+key,key,{},i,at)&pitchBit(m.pitches[i]+key));
   CHECK(authoredPitchMask(m,chord,c.bass+key,key,{})==chord); // Unidentified variants get no aggregate extra-tone licence.
  }
 }

 // Every source is reachable through ordinary XY selection at its own anchor.
 // No forced catalog index: the shared selector still chooses the material.
 std::set<int> anchorFigures;std::set<unsigned> anchorMotifs;int anchorCases=0;for(int i=0;i<wendungCount(GenreScore,ProfileId::xmas);++i){const auto& h=wendungTable(GenreScore,ProfileId::xmas)[i];
  for(float z:{0.f,.2f,.6f}){auto s=setting(h.x,h.y,z);s.automaticDevelopment=false;s.variety=0;const auto r=render(s,512,32);CHECK(r.harmonies.count(static_cast<int>(h.id))>0);anchorFigures.insert(r.figures.begin(),r.figures.end());anchorMotifs.insert(r.motifs.begin(),r.motifs.end());++anchorCases;}}
 std::cout<<"Natural exact-anchor source cases="<<anchorCases<<" (50 harmonies, original/mild/strong Z), source cells=";for(int id:anchorFigures)std::cout<<id<<',';std::cout<<" motif sources=";for(unsigned id:anchorMotifs)std::cout<<id<<',';std::cout<<'\n';
 std::set<int> encountered;std::set<unsigned> motifs;int hits[9]{};int extremeArp=0,extremeBass=0;int quiet=0;
 std::ofstream report;if(argc>1){report.open(argv[1]);report<<"x,y,z,LF,KF,LB,KB,AR,TU,ST,GS,HM,figures,motifs,harmonies\n";}
 // Natural selection, no forced catalog index: whole field including quiet edges.
 for(float x:{0.f,.25f,.5f,.75f,1.f})for(float y:{0.f,.02f,.05f,.08f,.1f,.12f,.15f,.2f,.4f,.65f,.85f,1.f})for(float z:{0.f,.5f,1.f}){
  auto s=setting(x,y,z);auto r=render(s,512,32);int total=0;for(int o=0;o<9;++o){hits[o]+=r.ons[o];total+=r.ons[o];}if(y==0&&total)++quiet;if(z==1){extremeArp+=r.ons[OutArp];extremeBass+=r.ons[OutBassShort];}CHECK(total>0);encountered.insert(r.figures.begin(),r.figures.end());motifs.insert(r.motifs.begin(),r.motifs.end());
  if(report){report<<x<<','<<y<<','<<z;for(int n:r.ons)report<<','<<n;report<<','<<r.figures.size()<<','<<r.motifs.size()<<','<<r.harmonies.size()<<'\n';}
 }
 for(int key=0;key<12;++key){auto s=setting(.3f,.6f,0);s.key=key;CHECK(render(s,64,32,true).events==render(s,1024,32,true).events);}
 // The normal C3–D5 string range must not lose the harmonic carrier solely
 // because an optional preferred octave/source spacing cannot fit.
 for(int key=0;key<12;++key)for(int octave:{0,1})for(float x:{.08f,.14f,.9f}){
  auto s=setting(x,.04f,0);s.key=key;s.rangeOn[0]=true;s.rangeLo[0]=48;s.rangeHi[0]=74;s.octave[kFlaeche]=octave;
  auto r=render(s,512,32);CHECK(r.ons[OutPadLong]>0);for(auto row:r.events)if(std::get<1>(row)==0&&std::get<4>(row)>0&&(std::get<5>(row)==OutPadLong||std::get<5>(row)==OutPadShort))CHECK(std::get<3>(row)>=48&&std::get<3>(row)<=74);
 }
 for(int meter:{3,5,7})for(float swing:{0.f,.6f}){auto s=setting(.7f,.5f,.5f);s.meterNum=meter;s.meterDen=8;s.swing=swing;CHECK(render(s,128,24).events==render(s,1024,24).events);}
 for(bool follow:{false,true})for(bool manual:{false,true}){auto s=setting(.24f,.6f,.5f);s.follow[kBass]=follow;s.follow[kArp]=follow;if(manual){s.bassPattern=BassQuarter;s.arpFigure=ArpDown;s.padPattern=PadStabs;}CHECK(render(s,128,48,true).events==render(s,1024,48,true).events);}
 for(float z:{0.f,.5f,1.f}){auto s=setting(.5f,.7f,z);s.swing=.6f;auto a=render(s,64,64,true),b=render(s,512,64,true);CHECK(a.events.size()==b.events.size());
  // The host sample grid can round a swung edge by one sample; the musical
  // 960-PPQ timestamp and every MIDI datum must still be identical.
  for(size_t i=0;i<a.events.size();++i){auto& x=a.events[i];auto& y=b.events[i];CHECK(std::abs(std::get<0>(x)-std::get<0>(y))<=1);std::get<0>(x)=std::llround(std::get<0>(x)/30.);std::get<0>(y)=std::llround(std::get<0>(y)/30.);}CHECK(a.events==b.events);
 }
 int morphBass=0,morphArp=0,morphPaths=0;for(const auto& app:composition::morphing::applications)if(app.profile==ProfileId::xmas){
  const auto& a=wendungAt(GenreScore,wendungIndex(GenreScore,app.from,ProfileId::xmas),ProfileId::xmas);const auto& b=wendungAt(GenreScore,wendungIndex(GenreScore,app.to,ProfileId::xmas),ProfileId::xmas);auto s=setting(a.x,a.y,0);s.melody=false;const auto r=render(s,512,64,true,&a,&b);morphBass+=r.morphBass;morphArp+=r.morphArp;morphPaths+=r.morph;}
 std::cout<<"Natural UNRUHE0 morph paths="<<morphPaths<<" preferred actual bass attacks="<<morphBass<<" preferred actual AR attacks="<<morphArp<<'\n';CHECK(morphPaths>0&&morphBass>0&&morphArp>0);
 CHECK(quiet==15);CHECK(extremeArp>0&&extremeBass>0);CHECK(encountered.size()>5);CHECK(!motifs.empty());CHECK(hits[OutArp]>0&&hits[OutBassLong]>0&&hits[OutBassShort]>0&&hits[OutPadLong]>0&&hits[OutMelody]>0);
 std::cout<<"actual figure IDs=";for(int id:encountered)std::cout<<id<<',';std::cout<<" actual motif IDs=";for(unsigned id:motifs)std::cout<<id<<',';std::cout<<'\n';
 // Actual source ownership survives stop, warm jumps, profile changes and
 // narrow user ranges; every physical note is finally released.
 {auto s=setting(.3f,.6f,.5f);auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();int open[16][128]{};
  for(int section=0;section<12;++section){const bool playing=section!=2&&section!=6;const double q=section==3?0:section==7?45.375:section==9?8:section*2.;
   if(section==6)selectStyle(s,ProfileId::johnBarry);if(section==7)selectStyle(s,ProfileId::xmas);
   s.rangeOn[kArp]=true;s.rangeLo[kArp]=48;s.rangeHi[kArp]=74;
   out->clear();{NoAllocations guard;g->process({playing,q,100,48000},s,512,*out);}for(int i=0;i<out->size;++i){auto e=out->events[i];if(e.type)continue;int& balance=open[e.channel-1][e.note];if(e.velocity){CHECK(!balance);balance=1;}else{CHECK(balance);balance=0;}}
  }
  out->clear();g->process({false,0,100,48000},s,64,*out);for(int i=0;i<out->size;++i){auto e=out->events[i];if(!e.type){CHECK(!e.velocity);CHECK(open[e.channel-1][e.note]);open[e.channel-1][e.note]=0;}}for(auto& channel:open)for(int n:channel)CHECK(!n);
 }
 std::cout<<"X-MAS natural production grid: 180 positions, all audible; quiet="<<quiet<<" actual rhythm figures="<<encountered.size()<<" actual motif sources="<<motifs.size()<<" roles=";for(int n:hits)std::cout<<n<<',';std::cout<<"\nkeys, odd meters, swing, auto/manual, Follow, block equivalence, balanced physical ownership and allocation-free process passed\n";
}
