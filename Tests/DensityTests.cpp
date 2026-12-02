#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <vector>
#include <tuple>
#include <iostream>
#include <map>
using namespace stromscore;
using Row=std::tuple<int,int,int,int,int,int>;
struct Result {std::vector<Row> midi;std::vector<uint64_t> harmony;int ons=0,densityBoundary=0;};
static Result render(int style,float density,int block,int scenario=0,int numerator=4,int denominator=4){
 Settings s;selectStyle(s,static_cast<composition::ProfileId>(style));s.automaticDevelopment=true;s.scene=false;s.key=2;s.density=density;s.x=.45f;s.y=.9f;s.z=.85f;s.melody=true;s.motif=true;s.dynamics=true;s.meterNum=numerator;s.meterDen=denominator;
 if(scenario==2){for(auto& solo:s.solo)solo=true;}
 if(scenario==3){s.padPattern=PadStabs;s.bassPattern=BassEighth;s.arpFigure=ArpDown;s.arpRate=RateSixteenth;s.mute[kAkzent]=true;s.mute[kGegenstimme]=true;s.mute[kMelodie]=true;}
 if(scenario==4){s.custom=true;s.customChords[0]={2,MinorAdd9,4};s.customChords[1]={7,Add9,4};s.harmonyLock=true;}
 if(scenario==10||scenario==11){s.custom=true;s.customChords[0]={0,Maj,8};for(auto& mute:s.mute)mute=true;s.mute[kArp]=false;}
 if(scenario==8){s.x=.9f;s.y=1.f;s.z=1.f;}
 if(scenario==6)s.harmonyLock=true;
 if(scenario==7){for(int i=0;i<kNumRanges;++i){s.rangeOn[i]=true;s.rangeLo[i]=60;s.rangeHi[i]=84;}s.rangeLo[1]=24;s.rangeHi[1]=48;s.octave[kBass]=-2;}
 if(scenario==5)for(auto& mute:s.mute)mute=true;
 auto g=std::make_unique<Generator>();g->reset();Transport t;t.playing=true;t.sampleRate=48000;t.bpm=100;EventList out;Result result;int held[16][128]{};
 const int bar=28800*4*numerator/denominator,total=bar*16;int segment=-1;
 auto collect=[&](int at){CHECK(!out.overflow);for(int i=0;i<out.size;++i){const auto& e=out.events[i];result.midi.emplace_back(at+e.offset,e.out,e.channel,e.note,e.velocity,e.type);if(e.type)continue;auto& note=held[e.channel-1][e.note];if(e.velocity){if(scenario==7&&e.out!=OutStich){CHECK(e.note>=s.rangeLo[kOutputRange[e.out]]&&e.note<=s.rangeHi[kOutputRange[e.out]]);}CHECK(!note);note=1;++result.ons;}else{CHECK(note);note=0;}}};
 for(int at=0;at<total;){int n=std::min({block,480-at%480,total-at});const double position=(at-at%480)/static_cast<double>(bar);
  if(scenario==11&&at>=2*bar+480)s.density=0.f;
  if(scenario==1){s.density=static_cast<float>(.5+.5*std::sin(position*3.14159265358979/4-3.14159265358979/2));s.swing=.65f;}
  if(scenario==1||scenario==4){s.x=static_cast<float>(.5+.42*std::sin(position));s.y=static_cast<float>(.7+.25*std::sin(position*.5));s.z=static_cast<float>(.5+.45*std::sin(position*.5+1));}
  const int part=at/(bar*4);if(scenario==1&&part!=segment){segment=part;}
  t.ppq=(scenario==1&&at>=8*bar?at-8*bar:at)/28800.;
  if(scenario==11&&s.density==0.f&&!result.densityBoundary)result.densityBoundary=static_cast<int>(g->inspectDensityUnit(musicaltime::fromQuarters(t.ppq),s,OutArp).end.value*30);
  out.clear();{NoAllocations guard;g->process(t,s,n,out);}collect(at);
  if(at%bar==0)result.harmony.push_back(g->musicalState().identity.harmonicContent);
  at+=n;
 }
 t.playing=false;out.clear();{NoAllocations guard;g->process(t,s,block,out);}collect(total);for(auto& lane:held)for(int note:lane)CHECK(!note);return result;
}
static void seekDensity(){
 Settings s;s.automaticDevelopment=true;s.scene=false;s.custom=true;s.customChords[0]={0,Maj,8};s.y=.85f;s.key=0;
 for(auto& muted:s.mute)muted=true;s.mute[kFlaeche]=s.mute[kArp]=false;
 composition::MaterialHash key;key.add(static_cast<int>(WendungId::custom));key.add(kArp);
 while(composition::MaterialExperience::unit(s.seed,key.value,0,7907u)<.1)++s.seed;
 auto g=std::make_unique<Generator>();g->reset();Transport t;t.playing=true;t.sampleRate=48000;t.bpm=100;EventList out;int before=0;
 for(int at=0;at<12*115200;at+=512){s.density=at<8*115200?1.f:0.f;t.ppq=at/28800.;out.clear();g->process(t,s,512,out);for(int i=0;i<out.size;++i)if(at<8*115200&&out.events[i].out==OutArp&&!out.events[i].type&&out.events[i].velocity)++before;}
 CHECK(before>0);
 // Rewind into a region previously heard at 100%, with D still zero. The
 // previous full-density continuation grace must not leak across the seek.
 int attacks=0;for(int at=0;at<7200;at+=512){t.ppq=16.+at/28800.;out.clear();{NoAllocations guard;g->process(t,s,512,out);}for(int i=0;i<out.size;++i)if(out.events[i].out==OutArp&&!out.events[i].type&&out.events[i].velocity)++attacks;}
 CHECK(attacks==0);std::cout<<"Seek uses current density; no stale full-density continuation window\n";
}
static void harmonicComponents(){
 Settings s;selectStyle(s,composition::ProfileId::bernardHerrmann);s.automaticDevelopment=true;s.scene=false;s.harmonyLock=true;
 auto g=std::make_unique<Generator>();Transport t;t.playing=true;t.sampleRate=48000;t.bpm=100;EventList out;bool found=false;
 for(int i=0;i<wendungCount(s.genre,s.profile)&&!found;++i){const auto& w=wendungAt(s.genre,i,s.profile);bool component=false;
  for(int j=0;j<s.policy.layers.harmonyCount;++j)if(s.policy.layers.harmonies[j].harmonyId==static_cast<int>(w.id)&&s.policy.layers.harmonies[j].upperRoot>=0)component=true;
  if(!component)continue;s.x=w.x;s.y=std::max(.4f,w.y);s.z=w.z;
  for(int seed=1;seed<=8&&!found;++seed){s.seed=seed;g->reset();out.clear();g->process(t,s,512,out);const auto id=g->musicalState().identity.harmony;
   for(int j=0;j<s.policy.layers.harmonyCount;++j)if(s.policy.layers.harmonies[j].harmonyId==static_cast<int>(id)&&s.policy.layers.harmonies[j].upperRoot>=0&&!s.policy.layers.harmonies[j].fused)found=true;
  }
 }
 CHECK(found);auto run=[&](float density){s.density=density;g->reset();std::vector<Row> rows;t.playing=true;
  for(int at=0;at<8*115200;at+=512){t.ppq=at/28800.;out.clear();{NoAllocations guard;g->process(t,s,512,out);}
   for(int i=0;i<out.size;++i){const auto& e=out.events[i];if(!e.type&&(e.out==OutPadLong||e.out==OutArp))rows.emplace_back(at+e.offset,e.out,e.channel,e.note,e.velocity,e.type);}}
  t.playing=false;out.clear();g->process(t,s,512,out);for(int i=0;i<out.size;++i){const auto& e=out.events[i];if(!e.type&&(e.out==OutPadLong||e.out==OutArp))rows.emplace_back(8*115200+e.offset,e.out,e.channel,e.note,e.velocity,e.type);}return rows;};
 auto full=run(1.f),sparse=run(0.f);
 // Other roles change the internal claim array order. Simultaneous releases
 // of different physical notes at Stop have no musical ordering dependency.
 std::sort(full.begin(),full.end());std::sort(sparse.begin(),sparse.end());
 CHECK(full==sparse);CHECK(std::any_of(full.begin(),full.end(),[](auto row){return std::get<1>(row)==OutArp&&std::get<4>(row)>0;}));
 std::cout<<"Actual automatically selected polychord: complete LF/AR harmonic components unchanged at zero density\n";
}
static void completeMotifs(){
 Settings s;s.automaticDevelopment=true;s.scene=false;s.density=0.f;s.y=.85f;s.key=0;s.custom=true;s.customChords[0]={0,Maj,8};s.melody=true;s.melodyMotif=true;
 for(auto& muted:s.mute)muted=true;s.mute[kMelodie]=false;
 auto g=std::make_unique<Generator>();g->reset();Transport t;t.playing=true;t.sampleRate=48000;t.bpm=100;EventList out;
 struct Count {int expected=0,played=0;musicaltime::Tick end{};};std::map<int64_t,Count> uses;uint64_t original=0;
 for(int at=0;at<32*115200;at+=512){t.ppq=at/28800.;out.clear();{NoAllocations guard;g->process(t,s,512,out);}
  const auto& memory=g->inspectMotif(OutMelody);if(!memory.complete)continue;
  if(!original)original=memory.identity;CHECK(memory.identity==original);
  for(int i=0;i<out.size;++i){const auto& event=out.events[i];if(event.type||!event.velocity||event.out!=OutMelody)continue;
   const auto plan=g->inspectMotifOccurrence((at+event.offset)/7200,s,OutMelody);CHECK(plan.active);
   auto& use=uses[plan.begin.value];use.expected=plan.figure.count?plan.figure.count:memory.count;use.end=plan.end;++use.played;
  }
 }
 int complete=0;for(const auto& item:uses){const auto& use=item.second;if(use.end<=musicaltime::fromQuarters(128.)){CHECK(use.played==use.expected);++complete;}}
 CHECK(original&&complete>0);std::cout<<complete<<" actual complete zero-density motif returns; immutable original "<<original<<"\n";
}
int main(int argc,char** argv){
 if(argc==2&&std::string(argv[1])=="--maximum"){for(int style=0;style<8;++style){const auto r=render(style,0.f,512,8);CHECK(r.ons>0);std::cout<<"Style "<<style<<": Y=100%, Z=100%, D=0%, "<<r.ons<<" note-ons, balanced release/no allocation passed\n";}return 0;}
 auto arpFull=render(0,1.f,128,10),arpDown=render(0,1.f,1024,11);
 CHECK(arpDown.densityBoundary>2*115200+480&&arpDown.densityBoundary<=8*115200);
 auto prefix=[&](const Result& r){std::vector<Row> rows;for(auto e:r.midi)if(std::get<0>(e)<arpDown.densityBoundary&&std::get<1>(e)==OutArp)rows.push_back(e);return rows;};CHECK(prefix(arpFull)==prefix(arpDown));
 seekDensity();
 harmonicComponents();
 completeMotifs();
 using namespace composition;DensityMemory memory;DensityUnit first{{0},{3840},7,0};
 CHECK(memory.decide(4,first,1.f,.1f,.9,false,false));CHECK(memory.decide(4,first,0.f,.1f,.9,false,false));
 DensityUnit next{{3840},{7680},7,0};CHECK(!memory.decide(4,next,0.f,.1f,.9,false,false));CHECK(!memory.decide(4,next,1.f,.1f,.9,false,false));
 CHECK(memory.decide(4,next,0.f,.1f,.9,true,false));CHECK(memory.decide(4,next,0.f,.1f,.9,false,true));
 for(int style=0;style<8;++style){
  auto full=render(style,1.f,128),repeat=render(style,1.f,1024);CHECK(full.midi==repeat.midi);
  auto sparse=render(style,0.f,128),sparseOther=render(style,0.f,1024);CHECK(sparse.midi==sparseOther.midi);CHECK(sparse.ons>0);
  CHECK(render(style,1.f,128,2).midi==render(style,0.f,1024,2).midi);
  CHECK(render(style,1.f,128,3).midi==render(style,0.f,1024,3).midi);
  CHECK(render(style,0.f,128,5).ons==0);
  CHECK(render(style,.25f,128,7).midi==render(style,.25f,1024,7).midi);
  CHECK(render(style,.35f,128,4).midi==render(style,.35f,1024,4).midi);
  CHECK(render(style,1.f,128,1).midi==render(style,1.f,1024,1).midi);
  // Expression follows actual performed thoughts, not a global density volume.
  // If a channel's complete performance is unchanged, its CCs must also stay
  // unchanged. Omitted thoughts legitimately omit their own expression frames.
  const auto lockedFull=render(style,1.f,512,6),lockedSparse=render(style,0.f,512,6);CHECK(lockedFull.harmony==lockedSparse.harmony);
  auto channelRows=[](const Result& r,int ch,bool cc){std::vector<Row> rows;for(auto e:r.midi)if(std::get<2>(e)==ch&&bool(std::get<5>(e))==cc)rows.push_back(e);return rows;};
  for(int ch=1;ch<=16;++ch){auto notes=channelRows(lockedFull,ch,false);if(!notes.empty()&&notes==channelRows(lockedSparse,ch,false))CHECK(channelRows(lockedFull,ch,true)==channelRows(lockedSparse,ch,true));}
  std::cout<<"Style "<<style<<": full="<<full.ons<<", zero="<<sparse.ons<<"; block/loop/stop, explicit choices, custom lock, unchanged-performer expression passed\n";
 }
 for(int meter:{3,5,7})CHECK(render(0,.3f,128,1,meter,8).midi==render(0,.3f,1024,1,meter,8).midi);
 std::cout<<"Unit latching, explicit priority, eight styles and odd meters passed\n";
}
