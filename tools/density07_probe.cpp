// Continuous production render, identical time-stamped control input for every
// host block size. Snapshots/CSV/worker waits are outside callback CPU timing.
#include "AlternativeSession.h"
#include <iostream>
#include <memory>
#include <cstdlib>
#include <vector>
#include <time.h>
using namespace stromscore;
static double cpuMicros(){
#if defined(__linux__)
 timespec t{};clock_gettime(CLOCK_THREAD_CPUTIME_ID,&t);return t.tv_sec*1.e6+t.tv_nsec/1000.;
#else
 return std::chrono::duration<double,std::micro>(std::chrono::steady_clock::now().time_since_epoch()).count();
#endif
}
static std::array<float,3> point(int path,double bar){
 const std::array<float,3> fixed[]={{.2f,.4f,.3f},{.45f,.75f,.65f},{.8f,.9f,.9f},{.02f,.02f,0.f},{.95f,.1f,.95f}};
 if(path<5)return fixed[path];
 if(path==7){const int part=static_cast<int>(bar/8)%4;return part==1?fixed[2]:fixed[1];}
 const double phase=2*3.14159265358979*bar/(path==5?64.:8.);
 return {{float(.5+.43*std::sin(phase)),float(.5+.43*std::sin(phase+.8)),float(.5+.43*std::sin(phase+2.))}};
}
int main(int argc,char** argv){
 if(argc<6||argc>12)return 2;
 const int style=std::atoi(argv[1]),path=std::atoi(argv[2]),bars=std::atoi(argv[3]),automatic=std::atoi(argv[4]),block=std::atoi(argv[5]);
 if(style<0||style>=8||path<0||path>7||bars<1||bars>512||block<1||block>4096)return 2;
 Settings s;selectStyle(s,static_cast<composition::ProfileId>(style));s.key=2;s.variation=argc>6?std::atoi(argv[6]):1;s.variety=argc>7?std::atof(argv[7]):.1f;
 s.melody=true;s.dynamics=true;s.density=argc>11?std::atof(argv[11]):1.f;const bool commands=argc>8&&std::atoi(argv[8]);const int restrict=argc>9?std::atoi(argv[9]):0;const bool performanceOnly=argc>10&&std::atoi(argv[10]);
#if defined(STROMSCORE_HAS_MATERIAL_DEVELOPMENT)
 s.automaticDevelopment=automatic!=0;
#else
 if(automatic)return 3;
#endif
 if(restrict==1||restrict==9){s.padPattern=PadStabs;s.bassPattern=BassQuarter;s.arpFigure=ArpDown;s.arpRate=RateEighth;}
 if(restrict==7||restrict==9){s.melody=false;s.mute[kGegenstimme]=true;}
 if(restrict==8){s.motif=false;s.melodyMotif=false;}
 if(restrict==10)s.melody=false;
 if(restrict==9)s.mute[kAkzent]=true;
 auto g=std::make_unique<Generator>();g->reset();auto ctl=std::make_unique<AlternativeSession>();
 Transport t;t.playing=true;t.sampleRate=48000;t.bpm=100;EventList out;std::array<uint64_t,9> attacks{};int lastStatus=-1;uint64_t lastHarmony=0;
 std::vector<double> timings;timings.reserve(bars*1800);int ledger[16][128]{};int overBudget=0;double maximum=0;int64_t maximumAt=0;
 auto collect=[&](int64_t sample){if(out.overflow)std::abort();for(int i=0;i<out.size;++i){const auto& e=out.events[i];
  if(!e.type){auto& held=ledger[e.channel-1][e.note];if(e.velocity){if(held)std::abort();held=1;}else{if(!held)std::abort();held=0;}}
  if(!performanceOnly)std::cout<<sample+e.offset<<','<<int(e.out)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.type)<<'\n';}};
 for(int64_t at=0;at<bars*115200LL;){
  const int count=static_cast<int>(std::min<int64_t>({block,path<5&&!commands?block:480-at%480,bars*115200LL-at}));
  const auto xyz=point(path,(at-at%480)/115200.);s.x=xyz[0];s.y=xyz[1];s.z=xyz[2];t.ppq=at/28800.;
  auto command=composition::AlternativeCommand::none;
  if(commands&&(at==8*115200||at==16*115200||at==40*115200))command=composition::AlternativeCommand::alternative;
  if(commands&&(at==24*115200||at==48*115200))command=composition::AlternativeCommand::back;
  out.clear();const auto begin=cpuMicros();ctl->before(*g,t,s,count,command);g->process(t,s,count,out);ctl->after(*g,t,count);const auto elapsed=cpuMicros()-begin;if(elapsed>maximum){maximum=elapsed;maximumAt=at;}timings.push_back(elapsed);overBudget+=elapsed>count/48000.*1.e6;collect(at);
  if(command!=composition::AlternativeCommand::none&&ctl->status==composition::AlternativeStatus::searching){
   for(int n=0;n<10000&&!ctl->searchFinished();++n)std::this_thread::sleep_for(std::chrono::milliseconds(1));if(!ctl->searchFinished())return 4;}
  if(performanceOnly){at+=count;continue;}
  bool attack=false;for(int i=0;i<out.size;++i)attack|=!out.events[i].type&&out.events[i].velocity>0;
  if(!attack&&at%115200&&lastStatus==static_cast<int>(ctl->status)){at+=count;continue;}
  const auto state=g->musicalState();bool changed=false;
  for(int o=0;o<9;++o)if(attacks[o]!=state.realized[o].physicalAttacks){attacks[o]=state.realized[o].physicalAttacks;changed=true;}
  if(changed||at%115200==0||state.identity.harmonicContent!=lastHarmony||lastStatus!=static_cast<int>(ctl->status)){
   std::cerr<<"{\"sample\":"<<at<<",\"bar\":"<<at/115200.<<",\"xyz\":["<<s.x<<','<<s.y<<','<<s.z<<"],\"harmony\":"<<static_cast<int>(state.identity.harmony)<<",\"content\":\""<<state.identity.harmonicContent<<"\",\"command\":"<<int(command)<<",\"status\":"<<int(ctl->status)<<",\"history\":"<<ctl->historySize<<",\"sources\":[";
   for(int o=0;o<9;++o){const auto& material=state.identity.roles[o].foundation;const auto& last=state.realized[o].lastAttack.use.material;auto content=last.content;
    if(!content&&last.kind==material.kind&&last.id==material.id)content=material.content;
    const auto& event=state.development.roles[o].event.material;if(!content&&last.kind==event.kind&&last.id==event.id)content=event.content;
    if(o)std::cerr<<',';std::cerr<<'['<<int(material.kind)<<','<<material.id<<",\""<<material.content<<"\","<<attacks[o]<<','<<int(last.kind)<<','<<last.id<<",\""<<content<<"\"]";}
   std::cerr<<"],\"motifs\":[";for(int v=0;v<2;++v){const auto& m=state.development.voices[v].material;if(v)std::cerr<<',';std::cerr<<'['<<m.vocabularyId<<",\""<<m.identity<<"\","<<m.count<<']';}std::cerr<<"]}\n";
   lastHarmony=state.identity.harmonicContent;lastStatus=static_cast<int>(ctl->status);
  }
  at+=count;
 }
 t.playing=false;out.clear();g->process(t,s,block,out);collect(bars*115200LL);
 for(const auto& lane:ledger)for(int note:lane)if(note)return 5;
 std::sort(timings.begin(),timings.end());const auto quantile=[&](double p){return timings[static_cast<size_t>(p*(timings.size()-1))];};
 std::cerr<<"{\"performance\":true,\"block\":"<<block<<",\"callbacks\":"<<timings.size()<<",\"mean_cpu_us\":"<<std::accumulate(timings.begin(),timings.end(),0.)/timings.size()<<",\"median\":"<<quantile(.5)<<",\"p95\":"<<quantile(.95)<<",\"p99\":"<<quantile(.99)<<",\"p999\":"<<quantile(.999)<<",\"max\":"<<timings.back()<<",\"over_budget\":"<<overBudget<<",\"max_sample\":"<<maximumAt<<"}\n";
}
