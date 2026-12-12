#pragma once
#include "MidiEvents.h"
#include <bitset>
namespace stromscore::drums {
// Two physical claim domains: existing musical/keyboard MIDI and drum MIDI.
// Duplicate drum lanes are already reconciled by Sequencer before this boundary.
class MidiMerge {
 std::bitset<128> music[16],drum[16];
 uint8_t physical[16][128]{};
public:
 template<class Initial>void prime(Initial initial){for(int ch=0;ch<16;++ch){music[ch]=initial(ch);drum[ch].reset();for(auto& n:physical[ch])n=0;}}
 template<class Emit>void note(bool isDrum,int channel,int pitch,int velocity,int offset,Emit emit){
  auto external=emit;auto tracked=[&](int at,int c,int n,int v){physical[c-1][n]=uint8_t(v);external(at,c,n,v);};
  const int ch=channel-1;auto& owner=isDrum?drum[ch]:music[ch];const auto& other=isDrum?music[ch]:drum[ch];
  if(velocity>0){if(owner.test(pitch)||other.test(pitch))tracked(offset,channel,pitch,0);tracked(offset,channel,pitch,velocity);owner.set(pitch);}
  else{owner.reset(pitch);if(!other.test(pitch))tracked(offset,channel,pitch,0);}
 }
 std::bitset<128> held(int ch)const{return music[ch]|drum[ch];}
 int velocity(int ch,int note)const{return physical[ch][note];}
 template<class Emit>bool panic(int channel,int offset,Emit emit){
  const int ch=channel-1;const bool protectedDrum=drum[ch].any();
  if(protectedDrum)for(int n=0;n<128;++n)if(music[ch].test(n)&&!drum[ch].test(n))emit(offset,channel,n,0);
  music[ch].reset();return !protectedDrum;
 }
};
}
