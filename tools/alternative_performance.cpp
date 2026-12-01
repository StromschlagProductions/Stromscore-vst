// Reproducible intrinsic audio-callback cost. Worker waits are outside timing;
// this is not a real-time DAW scheduling benchmark or external VSTi measurement.
#include "AlternativeSession.h"
#include <vector>
#include <iostream>
#include <memory>
#include <chrono>
#if defined(__linux__)
#include <time.h>
static double cpu(){timespec t{};clock_gettime(CLOCK_THREAD_CPUTIME_ID,&t);return t.tv_sec*1.e6+t.tv_nsec/1000.;}
#else
static double cpu(){return std::chrono::duration<double,std::micro>(std::chrono::steady_clock::now().time_since_epoch()).count();}
#endif
using namespace stromscore;
int main(){for(int style=0;style<8;++style)for(int block:{64,128,256,512,1024}){
 auto g=std::make_unique<Generator>();g->reset();auto ctl=std::make_unique<AlternativeSession>();Settings s;selectStyle(s,static_cast<composition::ProfileId>(style));s.key=2;s.x=.45f;s.y=.75f;s.z=.65f;s.melody=true;s.variation=3;s.variety=.6f;
 Transport t;t.playing=true;t.sampleRate=48000;t.bpm=100;EventList out;std::vector<double> overhead,total;overhead.reserve(30000);total.reserve(30000);int over=0;
 for(int at=0;at<16*115200;at+=block){t.ppq=at/28800.;auto command=composition::AlternativeCommand::none;
  if(at==230400||at==691200)command=composition::AlternativeCommand::alternative;if(at==1152000)command=composition::AlternativeCommand::back;
  out.clear();const auto begin=cpu();ctl->before(*g,t,s,block,command);const auto prepared=cpu();g->process(t,s,block,out);const auto generated=cpu();ctl->after(*g,t,block);const auto end=cpu();
  overhead.push_back(prepared-begin+end-generated);total.push_back(end-begin);over+=end-begin>block/48000.*1.e6;
  if(command!=composition::AlternativeCommand::none&&ctl->status==composition::AlternativeStatus::searching){for(int n=0;n<10000&&!ctl->searchFinished();++n)std::this_thread::sleep_for(std::chrono::milliseconds(1));if(!ctl->searchFinished())return 2;}
 }
 std::sort(overhead.begin(),overhead.end());std::sort(total.begin(),total.end());double sum=std::accumulate(total.begin(),total.end(),0.);
 auto percentile=[&](double p){return total[static_cast<size_t>(p*(total.size()-1))];};
 std::cout<<"{\"style\":"<<style<<",\"block\":"<<block<<",\"callbacks\":"<<total.size()<<",\"mean_cpu_us\":"<<sum/total.size()<<",\"median\":"<<percentile(.5)<<",\"p95\":"<<percentile(.95)<<",\"p99\":"<<percentile(.99)<<",\"p999\":"<<percentile(.999)<<",\"max\":"<<total.back()<<",\"over_budget\":"<<over<<",\"handoff_p999\":"<<overhead[static_cast<size_t>(.999*(overhead.size()-1))]<<",\"handoff_max\":"<<overhead.back()<<"}\n";
 }}
