#pragma once
#include <juce_audio_basics/juce_audio_basics.h>
#include <limits>
namespace stromscore {
inline void mergeTechnicalMidi(const juce::MidiBuffer& music,const juce::MidiBuffer& technical,juce::MidiBuffer& result){
 result.clear();
 auto m=music.begin(),me=music.end(),k=technical.begin(),ke=technical.end();
 while(m!=me||k!=ke){const int at=std::min(m!=me?(*m).samplePosition:std::numeric_limits<int>::max(),k!=ke?(*k).samplePosition:std::numeric_limits<int>::max());auto end=m;while(end!=me&&(*end).samplePosition==at)++end;
  for(auto p=m;p!=end;++p){auto e=*p;if(e.getMessage().isNoteOff())result.addEvent(e.data,e.numBytes,at);}
  while(k!=ke&&(*k).samplePosition==at){auto e=*k;result.addEvent(e.data,e.numBytes,at);++k;}
  for(auto p=m;p!=end;++p){auto e=*p;if(!e.getMessage().isNoteOff())result.addEvent(e.data,e.numBytes,at);}m=end;
 }
}

}
