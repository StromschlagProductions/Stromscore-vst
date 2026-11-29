// Offline full-event trace: compile against f57c62a headers and current Source,
// compare stdout byte-for-byte. No monitor intervention, no plugin instrumentation.
#include "DrumSequencer.h"
#include <iostream>
int main(){int id=0;for(double rate:{44100.,48000.})for(double bpm:{73.,100.,173.})for(int block:{64,128,512,1024})for(int length:{16,32}){
 stromscore::drums::Settings s;s.enabled=true;s.channel=16;s.length=length;
 for(int row=0;row<12;++row){s.lanes[row].note=row==11?127:row*11;s.lanes[row].velocity=50+row*6;s.lanes[row].mute=row==9;
  for(int step=0;step<32;++step)if((row*7+step*3)%5==0)s.lanes[row].setStep(step,(row+step)%3==0?2:1);}
 stromscore::drums::Sequencer seq;stromscore::Transport t;t.playing=true;t.sampleRate=rate;t.bpm=bpm;stromscore::EventList events;
 const double spq=rate*60/bpm;const int64_t total=std::llround(32*spq);std::cout<<"CASE "<<id++<<'\n';
 auto print=[&](int64_t at){if(events.overflow)std::exit(1);for(int i=0;i<events.size;++i){auto e=events.events[i];std::cout<<at+e.offset<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}};
 for(int64_t at=0;at<total;at+=block){t.ppq=at/spq;events.clear();seq.process(t,s,static_cast<int>(std::min<int64_t>(block,total-at)),events);print(at);}
 t.playing=false;events.clear();seq.process(t,s,block,events);print(total);
}}
