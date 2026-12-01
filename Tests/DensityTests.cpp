#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <vector>
#include <tuple>
#include <iostream>
using namespace stromscore;
using Row=std::tuple<int,int,int,int,int,int>;
struct Result {std::vector<Row> midi;std::vector<uint64_t> harmony;int ons=0;};
static Result render(int style,float density,int block,int scenario=0,int numerator=4,int denominator=4){
 Settings s;selectStyle(s,static_cast<composition::ProfileId>(style));s.automaticDevelopment=true;s.scene=false;s.key=2;s.density=density;s.x=.45f;s.y=.9f;s.z=.85f;s.melody=true;s.motif=true;s.dynamics=true;s.meterNum=numerator;s.meterDen=denominator;
 if(scenario==2){for(auto& solo:s.solo)solo=true;}
 if(scenario==3){s.padPattern=PadStabs;s.bassPattern=BassEighth;s.arpFigure=ArpDown;s.arpRate=RateSixteenth;s.mute[kAkzent]=true;s.mute[kGegenstimme]=true;s.mute[kMelodie]=true;}
 if(scenario==4){s.custom=true;s.customChords[0]={2,MinorAdd9,4};s.customChords[1]={7,Add9,4};s.harmonyLock=true;}
 if(scenario==6)s.harmonyLock=true;
 if(scenario==5)for(auto& mute:s.mute)mute=true;
 auto g=std::make_unique<Generator>();g->reset();Transport t;t.playing=true;t.sampleRate=48000;t.bpm=100;EventList out;Result result;int held[16][128]{};
 const int bar=28800*4*numerator/denominator,total=bar*16;int segment=-1;
 auto collect=[&](int at){CHECK(!out.overflow);for(int i=0;i<out.size;++i){const auto& e=out.events[i];result.midi.emplace_back(at+e.offset,e.out,e.channel,e.note,e.velocity,e.type);if(e.type)continue;auto& note=held[e.channel-1][e.note];if(e.velocity){CHECK(!note);note=1;++result.ons;}else{CHECK(note);note=0;}}};
 for(int at=0;at<total;){int n=std::min({block,480-at%480,total-at});const double position=(at-at%480)/static_cast<double>(bar);
  if(scenario==1){s.density=static_cast<float>(.5+.5*std::sin(position*3.14159265358979/4-3.14159265358979/2));s.swing=.65f;}
  if(scenario==1||scenario==4){s.x=static_cast<float>(.5+.42*std::sin(position));s.y=static_cast<float>(.7+.25*std::sin(position*.5));s.z=static_cast<float>(.5+.45*std::sin(position*.5+1));}
  const int part=at/(bar*4);if(scenario==1&&part!=segment){segment=part;}
  t.ppq=(scenario==1&&at>=8*bar?at-8*bar:at)/28800.;out.clear();{NoAllocations guard;g->process(t,s,n,out);}collect(at);
  if(at%bar==0)result.harmony.push_back(g->musicalState().identity.harmonicContent);
  at+=n;
 }
 t.playing=false;out.clear();{NoAllocations guard;g->process(t,s,block,out);}collect(total);for(auto& lane:held)for(int note:lane)CHECK(!note);return result;
}
int main(){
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
  CHECK(render(style,.35f,128,4).midi==render(style,.35f,1024,4).midi);
  CHECK(render(style,1.f,128,1).midi==render(style,1.f,1024,1).midi);
  // CC curves are independent of extent, not a density-dependent volume mask.
  auto cc=[](const Result& r){std::vector<Row> rows;for(auto e:r.midi)if(std::get<5>(e))rows.push_back(e);return rows;};const auto lockedFull=render(style,1.f,512,6),lockedSparse=render(style,0.f,512,6);CHECK(lockedFull.harmony==lockedSparse.harmony);CHECK(cc(lockedFull)==cc(lockedSparse));
  std::cout<<"Style "<<style<<": full="<<full.ons<<", zero="<<sparse.ons<<"; block/loop/stop, explicit choices, custom lock, unchanged CC passed\n";
 }
 for(int meter:{3,5,7})CHECK(render(0,.3f,128,1,meter,8).midi==render(0,.3f,1024,1,meter,8).midi);
 std::cout<<"Unit latching, explicit priority, eight styles and odd meters passed\n";
}
