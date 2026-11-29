#pragma once
#include "MidiEvents.h"
#include <bitset>
namespace stromscore::drums {
// Two physical claim domains: existing musical/keyboard MIDI and drum MIDI.
// Duplicate drum lanes are already reconciled by Sequencer before this boundary.
class MidiMerge {
 std::bitset<128> music[16],drum[16];
public:
 template<class Initial>void prime(Initial initial){for(int ch=0;ch<16;++ch){music[ch]=initial(ch);drum[ch].reset();}}
 template<class Emit>void note(bool isDrum,int channel,int pitch,int velocity,int offset,Emit emit){
  const int ch=channel-1;auto& owner=isDrum?drum[ch]:music[ch];const auto& other=isDrum?music[ch]:drum[ch];
  if(velocity>0){if(owner.test(pitch)||other.test(pitch))emit(offset,channel,pitch,0);emit(offset,channel,pitch,velocity);owner.set(pitch);}
  else{owner.reset(pitch);if(!other.test(pitch))emit(offset,channel,pitch,0);}
 }
 template<class Emit>bool panic(int channel,int offset,Emit emit){
  const int ch=channel-1;const bool protectedDrum=drum[ch].any();
  if(protectedDrum)for(int n=0;n<128;++n)if(music[ch].test(n)&&!drum[ch].test(n))emit(offset,channel,n,0);
  music[ch].reset();return !protectedDrum;
 }
};
}
