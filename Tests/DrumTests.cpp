#include "AmericanaDrums.generated.h"
#include "TestSupport.h"
#include "DrumSequencer.h"
#include "DrumMidiMerge.h"
#include "XmasDrums.generated.h"
#include <map>
#include <tuple>
#include <vector>
using namespace stromscore;
using Hit=std::tuple<int64_t,int,int,int>;
static std::vector<Hit> render(drums::Settings s,int block,double bpm=120,double rate=48000,double start=0){
 drums::Sequencer seq;Transport t;t.playing=true;t.bpm=bpm;t.sampleRate=rate;EventList out;std::vector<Hit> result;std::map<std::pair<int,int>,int> ledger;
 auto collect=[&](int64_t at){CHECK(!out.overflow);for(int i=0;i<out.size;++i){const auto& e=out.events[i];CHECK(e.type==0&&e.out==drums::outputTag);const auto key=std::make_pair(e.channel,e.note);
  if(e.velocity)CHECK(++ledger[key]==1);else CHECK(--ledger[key]==0);result.emplace_back(at+e.offset,e.channel,e.note,e.velocity);}};
 const double spq=rate*60/bpm;const int64_t total=std::llround(32*spq);
 for(int64_t at=0;at<total;at+=block){t.ppq=start+at/spq;out.clear();{NoAllocations guard;seq.process(t,s,static_cast<int>(std::min<int64_t>(block,total-at)),out);}collect(at);}
 t.playing=false;out.clear();seq.process(t,s,block,out);collect(total);for(auto p:ledger)CHECK(p.second==0);return result;
}
int main(){
 drums::Settings s;CHECK(!s.enabled&&s.channel==10&&s.length==16);for(int i=0;i<12;++i)CHECK(s.lanes[i].note==drums::defaultNotes[i]);
 s.enabled=true;drums::startingPattern(s,5);s.lanes[0].velocity=120;
 for(double rate:{44100.,48000.})for(double bpm:{40.,73.,100.,120.,173.,240.})for(int length:{16,32}){
  s.length=length;const auto expected=render(s,64,bpm,rate);CHECK(!expected.empty());for(int block:{127,128,256,512,1024})CHECK(render(s,block,bpm,rate)==expected);
 }
 // A silent first bar retains, but does not play, second-bar data at length 16.
 s={};s.enabled=true;s.lanes[0].setStep(16,2);CHECK(render(s,128).empty());s.length=32;const auto second=render(s,128);CHECK(std::get<0>(second.front())==96000);s.length=16;CHECK(s.lanes[0].step(16)==2);
 // Duplicate addresses produce one physical attack with the strongest velocity.
 s={};s.enabled=true;s.lanes[0].setStep(0,1);s.lanes[0].velocity=90;s.lanes[1]=s.lanes[0];s.lanes[1].velocity=120;s.lanes[1].setStep(0,2);
 auto duplicate=render(s,128);CHECK(duplicate.size()==16&&std::get<3>(duplicate[0])==127);CHECK(std::get<0>(duplicate[1])==3000);
 auto mid=render(s,128,120,48000,.125);CHECK(std::get<0>(mid.front())==93000); // next programmed step 0, never chase a past hit
 // Live edits, discontinuities, stop and exact boundary restart.
 drums::Sequencer seq;Transport t;t.playing=true;EventList out;s.lanes[1].mute=true;
 seq.process(t,s,64,out);CHECK(out.size==1);s.channel=13;out.clear();t.ppq=64./24000;seq.process(t,s,64,out);CHECK(out.size==1&&out.events[0].velocity==0&&out.events[0].channel==10);
 t.ppq=4;out.clear();seq.process(t,s,64,out);CHECK(out.size==1&&out.events[0].channel==13&&out.events[0].velocity==90);
 s.lanes[0].note=0;out.clear();t.ppq+=64./24000;seq.process(t,s,64,out);CHECK(out.size==1&&out.events[0].note==36&&!out.events[0].velocity);
 t.ppq=8;out.clear();seq.process(t,s,64,out);CHECK(out.size==1&&out.events[0].note==0);s.enabled=false;out.clear();seq.process(t,s,64,out);CHECK(out.size==1&&!out.events[0].velocity);out.clear();seq.process(t,s,64,out);CHECK(out.size==0);
 // One hour at an awkward tempo: every onset remains on its exact absolute sample, no accumulated drift.
 {drums::Sequencer longRun;drums::Settings program;program.enabled=true;program.lanes[0].setStep(0,1);Transport clock;clock.playing=true;clock.bpm=73;clock.sampleRate=48000;
  const double spq=48000.*60/73;int hits=0;constexpr int64_t duration=3600LL*48000;
  for(int64_t at=0;at<duration;at+=1024){clock.ppq=at/spq;out.clear();{NoAllocations guard;longRun.process(clock,program,static_cast<int>(std::min<int64_t>(1024,duration-at)),out);}
   CHECK(!out.overflow);for(int i=0;i<out.size;++i)if(out.events[i].velocity){CHECK(at+out.events[i].offset==std::llround(hits*4*spq));++hits;}}
  CHECK(hits==1095);out.clear();longRun.stop(out);
 }
 // A live tempo change preserves phase; no elapsed old-tempo samples are reused.
 {drums::Sequencer changing;drums::Settings program;program.enabled=true;for(int i=0;i<16;++i)program.lanes[0].setStep(i,1);Transport clock;clock.playing=true;
  clock.ppq=0;out.clear();changing.process(clock,program,1000,out);CHECK(out.size==1&&out.events[0].offset==0);
  clock.ppq=1000./24000;clock.bpm=60;out.clear();changing.process(clock,program,12000,out);
  bool onset=false,off=false;for(int i=0;i<out.size;++i){if(out.events[i].velocity){CHECK(out.events[i].offset==10000);onset=true;}else{CHECK(out.events[i].offset==4000);off=true;}}CHECK(onset&&off);out.clear();changing.stop(out);
 }
 // Monitoring changes audibility without stopping the clock or changing the pattern.
 {drums::Sequencer clock;drums::Settings program;program.enabled=true;for(int i=0;i<16;++i)program.lanes[0].setStep(i,1);
  Transport host;host.playing=true;std::vector<int> attacks;int balance=0;
  for(int at=0;at<24000;at+=128){host.ppq=at/24000.;out.clear();clock.process(host,program,std::min(128,24000-at),out,at==0||at>=5120);
   CHECK(clock.active());for(int i=0;i<out.size;++i){const auto& e=out.events[i];if(e.velocity){++balance;attacks.push_back(at+e.offset);}else --balance;CHECK(balance>=0&&balance<=1);}}
  CHECK(attacks==std::vector<int>({0,6000,12000,18000}));out.clear();clock.stop(out);for(int i=0;i<out.size;++i)if(!out.events[i].velocity)--balance;CHECK(balance==0);
 }
 // Shared-channel ownership: retrigger, hold the other owner, then final release.
 drums::MidiMerge merge;merge.prime([](int){return std::bitset<128>{};});out.clear();auto emit=[&](int at,int ch,int n,int v){out.add(at,ch,n,v);};
 {NoAllocations guard;merge.note(false,1,36,90,0,emit);merge.note(true,1,36,110,1,emit);merge.note(false,1,36,0,2,emit);CHECK(out.size==3);merge.note(true,1,36,0,3,emit);}
 CHECK(out.size==4&&out.events[1].velocity==0&&out.events[3].velocity==0);
 merge.prime([](int){return std::bitset<128>{};});out.clear();merge.note(true,1,36,90,0,emit);merge.note(false,1,37,100,1,emit);CHECK(!merge.panic(1,2,emit));CHECK(out.events[out.size-1].note==37&&!out.events[out.size-1].velocity);merge.note(true,1,36,0,3,emit);
 // Full source cycles, user routing and exact optional step dynamics.
 for(int preset=0;preset<int(std::size(drums::xmasPresets));++preset){const auto& source=drums::xmasPresets[preset];drums::Settings program;program.enabled=true;program.channel=13;program.length=source.length;program.lanes[4].note=91;program.lanes[4].velocity=127;program.lanes[0].setStep(3,2);program.lanes[0].mute=true;const auto other=program.lanes[0].steps;CHECK(drums::applyAuthoredPreset(program,preset,4));CHECK(program.lanes[4].note==91&&program.channel==13&&program.lanes[0].steps==other&&program.lanes[0].mute);
  for(int velocity:{127,63}){program.lanes[4].velocity=velocity;const auto rows=render(program,64);CHECK(rows==render(program,512));for(const auto& row:rows)if(std::get<3>(row)){const int step=int(std::get<0>(row)/6000)%source.length;CHECK(std::get<1>(row)==13&&std::get<2>(row)==91);CHECK(std::get<3>(row)==std::clamp((int(source.velocity[step])*velocity+63)/127,1,127));}}
  program.lanes[4].setStep(0,1);CHECK(program.lanes[4].stepVelocity[0]==0);CHECK(!drums::applyAuthoredPreset(program,-1,4));CHECK(!drums::applyAuthoredPreset(program,0,12));
 } for(int preset=0;preset<int(std::size(drums::americanaPresets));++preset){const auto& source=drums::americanaPresets[preset];drums::Settings program;program.enabled=true;program.channel=13;program.length=source.length;program.lanes[4].note=91;program.lanes[4].velocity=127;program.lanes[0].setStep(3,2);program.lanes[0].mute=true;const auto other=program.lanes[0].steps;CHECK(drums::applyAmericanaPreset(program,preset,4));CHECK(program.lanes[4].note==91&&program.channel==13&&program.lanes[0].steps==other&&program.lanes[0].mute);
  for(int velocity:{127,63}){program.lanes[4].velocity=velocity;const auto rows=render(program,64);CHECK(rows==render(program,512));for(const auto& row:rows)if(std::get<3>(row)){const int step=int(std::get<0>(row)/6000)%source.length;CHECK(std::get<1>(row)==13&&std::get<2>(row)==91);CHECK(std::get<3>(row)==std::clamp((int(source.velocity[step])*velocity+63)/127,1,127));}}
  program.lanes[4].setStep(0,1);CHECK(program.lanes[4].stepVelocity[0]==0);CHECK(!drums::applyAmericanaPreset(program,-1,4));CHECK(!drums::applyAmericanaPreset(program,0,12));
 }
 std::cout<<"Drums: exact timing, block independence, presets, duplicates, edits, ownership and transport passed\n";
}
