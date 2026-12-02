#include "AlternativeSession.h"
#include "TestSupport.h"
#include <memory>
#include <vector>
#include <tuple>
#include <iostream>
using namespace stromscore;
using namespace stromscore::composition;
using Row=std::tuple<int64_t,int,int,int,int,int>;
struct RenderResult {std::vector<Row> events;uint64_t heard=0;};
static RenderResult render(int style,int block,int path=0,int key=2,int num=4,int den=4,float swing=0.f,int restriction=0,int jump=0)
{
 auto g=std::make_unique<Generator>();g->reset();Settings s;selectStyle(s,static_cast<ProfileId>(style));s.automaticDevelopment=true;
 s.key=key;s.meterNum=num;s.meterDen=den;s.swing=swing;s.variety=.1f;s.scene=false;s.melody=true;
 if(restriction==1){s.padPattern=PadStabs;s.bassPattern=BassQuarter;s.arpFigure=ArpDown;s.arpRate=RateEighth;}
 if(restriction==2){for(int i=0;i<kNumRanges;++i){s.rangeOn[i]=true;s.rangeLo[i]=48;s.rangeHi[i]=72;}for(auto& octave:s.octave)octave=-2;}
 if(restriction==3){for(auto& mute:s.mute)mute=true;}
 if(restriction==4){s.custom=true;s.customChords[0]={key,Min,4};s.customChords[1]={(key+5)%12,Min,4};}
 if(restriction==5)for(auto& follow:s.follow)follow=false;
 if(restriction==6)for(auto& channel:s.channel)channel=1;
 const int64_t total=16*115200;EventList out;Transport t;t.playing=true;t.sampleRate=48000;t.bpm=100;
 RenderResult result;int ledger[16][128]{};
 auto collect=[&](int64_t sample){CHECK(!out.overflow);for(int i=0;i<out.size;++i){const auto& e=out.events[i];result.events.emplace_back(sample+e.offset,int(e.out),int(e.channel),int(e.note),int(e.velocity),int(e.type));
  if(!e.type){int& held=ledger[e.channel-1][e.note];if(e.velocity){CHECK(!held);held=1;}else{CHECK(held);held=0;}}}};
 for(int64_t at=0;at<total;){int count=static_cast<int>(std::min<int64_t>({block,480-at%480,total-at}));
  for(int64_t boundary:{28*28800LL,32*28800LL})if(boundary>at)count=static_cast<int>(std::min<int64_t>(count,boundary-at));
  const double bar=(at-at%480)/115200.;
  const double phase=2*3.14159265358979*bar/(path==2?8.:64.);
  s.x=path?float(.5+.4*std::sin(phase)):.45f;s.y=path?float(.5+.4*std::sin(phase+.8)):.75f;s.z=path?float(.5+.4*std::sin(phase+2)):.65f;
  const double physical=at/28800.;t.playing=!(jump==3&&physical>=28&&physical<32);
  t.ppq=jump==1&&physical>=28?physical-8:jump==2&&physical>=28?physical+16:jump==3&&physical>=32?physical-32:jump==3&&physical>=28?28:physical;
  out.clear();{NoAllocations guard;g->process(t,s,count,out);}collect(at);at+=count;
 }
 result.heard=g->materialDevelopment().clock;
 if(restriction==3)CHECK(result.heard==0);
 if(restriction==1){const auto idea=g->captureInterpretation(s);CHECK(idea.pad==PadStabs&&idea.bass==BassQuarter&&idea.arp==ArpDown);}
 t.playing=false;out.clear();{NoAllocations guard;g->process(t,s,block,out);}collect(total);
 for(const auto& lane:ledger)for(int note:lane)CHECK(!note);
 return result;
}
static void memory()
{
 MaterialExperience m;MaterialDevelopmentPolicy p;
 MaterialReference first{MaterialKind::sequence,101,999},alias{MaterialKind::sequence,202,999},other{MaterialKind::sequence,203,1000};
 CHECK(m.preference(first,2,p)==1);m.observe(first,2,{},1);CHECK(m.clock==1&&m.preference(alias,2,p)<1&&m.preference(other,2,p)==1);
 m.observe(alias,2,{},1);CHECK(m.clock==1);m.observe(alias,2,musicaltime::quarter,1);CHECK(m.clock==2);
 CHECK(m.preference(alias,2,p)>=p.leastReuseWeight);CHECK(m.preference(alias,4,p)==1);
 AuthoredMotifSource source{};source.count=2;source.steps=16;source.num=source.den=4;source.pitches[1]=4;source.at[1]=8;source.lengths[0]=source.lengths[1]=4;
 auto transposed=source;transposed.id=999;for(int i=0;i<2;++i)transposed.pitches[i]+=12;
 CHECK(musicalContent(source)==musicalContent(transposed)); // Unused target=0 is not a pitch/register fact.
 for(int i=0;i<1000;++i)m.observe({MaterialKind::sequence,static_cast<uint32_t>(i),static_cast<uint64_t>(i+2000)},2,musicaltime::quarter*i,1);
 CHECK(m.preference(first,2,p)==1); // Eviction is not a permanent catalog exclusion.
 for(int style=0;style<8;++style){CHECK(render(style,512,0,2,4,4,0,3).heard==0);CHECK(render(style,512).heard>0);}
 // Same real starting state and future controls; forgetting only actual-use
 // history must affect at least one later eligible material decision.
 Settings settings;settings.automaticDevelopment=true;settings.x=.45f;settings.y=.75f;settings.z=.65f;settings.variety=.5f;
 auto played=std::make_unique<Generator>();played->reset();Transport t;t.playing=true;t.bpm=100;EventList events;
 for(int sample=0;sample<115200;sample+=128){t.ppq=sample/28800.;events.clear();played->process(t,settings,128,events);}
 CHECK(played->materialDevelopment().clock>0);bool affected=false;
 for(int phrase=1;phrase<=128&&!affected;++phrase){auto used=std::make_unique<Generator>(*played),fresh=std::make_unique<Generator>(*played);
  const_cast<MaterialExperience&>(fresh->materialDevelopment()).heard={};
  t.ppq=phrase*32.;events.clear();used->process(t,settings,128,events);events.clear();fresh->process(t,settings,128,events);
  affected=used->wendung()!=fresh->wendung();}
 CHECK(affected);
}
static void determinism(){for(int style=0;style<8;++style)for(int path=0;path<3;++path){auto a=render(style,128,path),b=render(style,1024,path);CHECK(a.events==b.events&&a.heard==b.heard);}}
static void constraints(){for(int style=0;style<8;++style)for(int key=0;key<12;++key){const auto a=render(style,512,0,key);CHECK(a.heard>0);}
 for(int style=0;style<8;++style)for(int kind=1;kind<=6;++kind)render(style,256,1,2,4,4,.65f,kind);
 for(auto meter:{std::pair<int,int>{3,8},{5,8},{7,8},{3,4},{6,8},{5,4},{12,8}}){auto a=render(5,128,1,2,meter.first,meter.second,.65f),b=render(5,1024,1,2,meter.first,meter.second,.65f);CHECK(a.events==b.events);}}
static void lifecycle(){for(int style=0;style<8;++style)for(int jump=1;jump<=3;++jump){auto a=render(style,128,0,2,4,4,.65f,0,jump),b=render(style,1024,0,2,4,4,.65f,0,jump);CHECK(a.events==b.events&&a.heard==b.heard);}
 // The current explicit decision may survive a small mood move; admission of
 // an unrelated new decision still uses the stricter candidate pool.
 bool retained=false,rejected=false;
 for(int seed=0;seed<32;++seed){
  Settings s;s.automaticDevelopment=true;s.seed=seed;s.x=.45f;s.y=.75f;s.z=.65f;
  auto g=std::make_unique<Generator>();g->reset();Transport t;t.playing=true;EventList out;
  g->process(t,s,128,out);const auto idea=g->captureInterpretation(s);CHECK(idea.valid);
  g->useInterpretationAtStart(idea);s.x+=.001f;
  // Automatic admission can be wider than movement retention. A capture is
  // not automatically eligible for pinning; exercise both real outcomes.
  const bool eligible=g->interpretationAllowed(idea,s,true);
  t.ppq=128/24000.;out.clear();g->process(t,s,128,out);
  CHECK(g->activeInterpretation().valid==eligible);
  retained|=eligible;rejected|=!eligible;
 }
 CHECK(retained&&rejected);
}
int main(int argc,char** argv){const std::string mode=argc>1?argv[1]:"all";
 if(mode=="memory"||mode=="all")memory();if(mode=="determinism"||mode=="all")determinism();if(mode=="constraints"||mode=="all")constraints();if(mode=="lifecycle"||mode=="all")lifecycle();
 std::cout<<"Material development "<<mode<<" passed; no callback allocation, balanced MIDI\n";
}
