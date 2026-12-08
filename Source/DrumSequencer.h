#pragma once
#include "MidiEvents.h"
#include "MusicalExecution.h"
namespace stromscore::drums {
constexpr int tracks=12, maxSteps=32, accentBoost=20, outputTag=9;
constexpr musicaltime::Tick stepLength=musicaltime::sixteenth, gateLength{120};
inline constexpr int defaultNotes[tracks]={36,38,42,46,39,45,47,50,37,56,49,51};
inline constexpr const char* defaultNames[tracks]={"Kick","Snare","Closed Hi-Hat","Open Hi-Hat","Clap","Low Tom","Mid Tom","High Tom","Rimshot","Cowbell","Crash","Ride"};
struct Lane {int note=36,velocity=100;bool mute=false;uint64_t steps=0;std::array<uint8_t,maxSteps> stepVelocity{};
 int step(int i)const{return static_cast<int>((steps>>(2*i))&3u);}
 void setStep(int i,int value){stepVelocity[i]=0;steps=(steps&~(uint64_t{3}<<(2*i)))|(uint64_t(value&3)<<(2*i));}
};
struct Settings {bool enabled=false;int channel=10,length=16;std::array<Lane,tracks> lanes{};
 Settings(){for(int i=0;i<tracks;++i)lanes[i].note=defaultNotes[i];}
};
// Data editing only: never called from audio processing.
inline void startingPattern(Settings& s,int pattern){
 for(auto& lane:s.lanes){lane.steps=0;lane.stepVelocity={};}
 auto hit=[&](int row,int step,bool accent=false){for(int bar=0;bar<2;++bar)s.lanes[row].setStep(bar*16+step,accent?2:1);};
 if(pattern==1){for(int i:{0,8})hit(0,i,true);for(int i:{4,12})hit(1,i,true);for(int i=0;i<16;i+=2)hit(2,i);}
 if(pattern==2){for(int i=0;i<16;i+=4)hit(0,i,true);for(int i:{4,12})hit(4,i);for(int i=2;i<16;i+=4)hit(3,i);}
 if(pattern==3){hit(0,0,true);hit(0,10);hit(1,8,true);for(int i=0;i<16;i+=2)hit(2,i);}
 if(pattern==4){hit(0,0);hit(8,10);}
 if(pattern==5){for(int i:{0,6,8,14})hit(0,i,i==0||i==8);for(int i:{4,12})hit(1,i,true);for(int i=0;i<16;++i)hit(2,i,i%4==0);hit(3,15);}
}
class Sequencer {
 struct Claim {bool active=false;int channel=0,note=0;musicaltime::Tick end{};};
 std::array<Claim,tracks> claims{};bool running=false;double previousEnd=0,anchorPpq=0,anchorSpq=0;int64_t elapsedSamples=0;musicaltime::Tick next{};
 void release(int row,int offset,EventList& out){const auto old=claims[row];claims[row]={};if(!old.active)return;
  for(const auto& c:claims)if(c.active&&c.channel==old.channel&&c.note==old.note)return;
  out.add(offset,old.channel,old.note,0,outputTag);
 }
public:
 int playhead=-1;
 bool active()const{return running;}
 void stop(EventList& out,int offset=0){for(int i=0;i<tracks;++i)release(i,offset,out);running=false;playhead=-1;}
 void process(const Transport& t,const Settings& s,int samples,EventList& out,bool audible=true){
  if(!s.enabled||!t.playing||samples<=0||!std::isfinite(t.ppq)||!std::isfinite(t.bpm)||!std::isfinite(t.sampleRate)
     ||std::abs(t.ppq)>1e9||t.bpm<=0||t.sampleRate<=0){stop(out);return;}
  const double spq=t.sampleRate*60/t.bpm;
  const double end=t.ppq+samples/spq;
  if(!std::isfinite(spq)||spq<=0||!std::isfinite(end)||std::abs(end)>1e9){stop(out);return;}
  const auto previousClaims=claims;const int prefix=out.size;
  const double tolerance=std::max(1/spq,8*std::numeric_limits<double>::epsilon()*std::max(1.,std::abs(t.ppq)));
  const bool jumped=!running||std::abs(t.ppq-previousEnd)>tolerance;
  if(jumped){stop(out);next={static_cast<int64_t>(std::ceil(t.ppq*4-1e-9))*stepLength.value};running=true;}
  // Project Tick positions from a stable host/sample anchor. Rounding relative
  // to each block separately would move exact half-sample ties by one sample.
  if(jumped||spq!=anchorSpq){anchorPpq=t.ppq;anchorSpq=spq;elapsedSamples=0;}
  for(int i=0;i<tracks;++i)if(claims[i].active&&(!audible||s.lanes[i].mute||claims[i].note!=s.lanes[i].note||claims[i].channel!=s.channel))release(i,0,out);
  const int length=s.length==32?32:16;
  bool programmed=false;for(const auto& l:s.lanes)programmed|=audible&&!l.mute&&(l.steps&(length==32?~uint64_t{}:uint64_t{0xffffffff}))!=0;
  if(!programmed)next={static_cast<int64_t>(std::ceil((t.ppq+samples/spq)*4-1e-9))*stepLength.value};
  for(int iteration=0;iteration<2048;++iteration){
   auto at=next;for(const auto& c:claims)if(c.active&&c.end<at)at=c.end;
   const auto delta=std::llround((musicaltime::toQuarters(at)-anchorPpq)*anchorSpq)-elapsedSamples;
   if(delta>=samples)break;
   const int offset=static_cast<int>(std::clamp<int64_t>(delta,0,samples-1));
   for(int i=0;i<tracks;++i)if(claims[i].active&&claims[i].end<=at)release(i,offset,out);
   if(at==next){
    const int step=static_cast<int>((next.value/stepLength.value%length+length)%length);int velocities[128]{};
    for(int i=0;i<tracks;++i){const auto& lane=s.lanes[i];const int strength=lane.step(step);if(!audible||lane.mute||strength==0)continue;
     const int note=std::clamp(lane.note,0,127);velocities[note]=std::max(velocities[note],std::clamp(lane.stepVelocity[step]?(int(lane.stepVelocity[step])*lane.velocity+63)/127:lane.velocity+(strength==2?accentBoost:0),1,127));
     claims[i]={true,s.channel,note,next+gateLength};}
    bool sent[128]{};for(int i=0;i<tracks;++i){const auto& c=claims[i];if(c.active&&velocities[c.note]&&!sent[c.note]){out.add(offset,s.channel,c.note,velocities[c.note],outputTag);sent[c.note]=true;}}
    next+=stepLength;
   }
   if(out.overflow||iteration==2047){out.size=prefix;out.overflow=false;claims=previousClaims;stop(out);break;}
  }
  previousEnd=t.ppq+samples/spq;
  elapsedSamples+=samples;
  const auto index=static_cast<int64_t>(std::floor(previousEnd*4-1e-9));playhead=running?static_cast<int>((index%length+length)%length):-1;
 }
};
} // namespace stromscore::drums
