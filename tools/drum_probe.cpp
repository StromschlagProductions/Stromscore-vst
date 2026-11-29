// Offline-only microbenchmark. No clocks or statistics enter the plugin.
// c++ -O3 -DNDEBUG -std=c++17 -ISource tools/drum_probe.cpp -o drum-probe
#include "DrumSequencer.h"
#include "realtime_probe.h"
int main(){
 for(int block:{64,128,256,512,1024})for(int dense:{0,1}){
  stromscore::drums::Settings settings;settings.enabled=true;settings.length=32;
  if(dense)for(auto& lane:settings.lanes)for(int i=0;i<32;++i)lane.setStep(i,2);
  stromscore::drums::Sequencer sequencer;stromscore::EventList events;stromscore::Transport host;host.playing=true;host.bpm=100;host.sampleRate=48000;
  rtprobe::Series cpu,wall;cpu.values.reserve(100000);wall.values.reserve(100000);rtprobe::Hash hash;
  for(int i=0;i<100000;++i){host.ppq=static_cast<double>(static_cast<int64_t>(i)*block)/28800.;events.clear();
   const double w=rtprobe::wallUs(),c=rtprobe::cpuUs();sequencer.process(host,settings,block,events);cpu.values.push_back(rtprobe::cpuUs()-c);wall.values.push_back(rtprobe::wallUs()-w);
   for(int j=0;j<events.size;++j){const auto& e=events.events[j];hash.add(e.offset);hash.add(e.note);hash.add(e.velocity);}
   if(events.overflow)return 1;
  }
  const double budget=block*1e6/48000.;std::cout<<"{\"block\":"<<block<<",\"dense\":"<<dense<<",\"blocks\":100000,\"budget_us\":"<<budget<<",\"cpu_us\":";cpu.print(budget);std::cout<<",\"wall_us\":";wall.print(budget);std::cout<<",\"digest\":"<<hash.value<<"}\n";
 }
}
