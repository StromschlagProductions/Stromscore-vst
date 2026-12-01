// Actual continuous production stream; no forced catalog/source indices.
#include "AlternativeSession.h"
#include <iostream>
#include <memory>
#include <cstdlib>
using namespace stromscore;
int main(int argc,char** argv){
 if(argc!=4&&argc!=5)return 2;const int style=std::atoi(argv[1]),position=std::atoi(argv[2]),actions=std::atoi(argv[3]);
 const float positions[3][3]={{.2f,.4f,.3f},{.45f,.75f,.65f},{.8f,.9f,.9f}};
 Settings s;selectStyle(s,static_cast<composition::ProfileId>(style));s.key=2;s.variation=argc==5?std::atoi(argv[4]):3;s.variety=.6f;s.melody=true;s.dynamics=true;
 s.x=positions[position][0];s.y=positions[position][1];s.z=positions[position][2];
 auto g=std::make_unique<Generator>();g->reset();auto session=std::make_unique<AlternativeSession>();
 Transport t;t.playing=true;t.sampleRate=48000;t.bpm=100;EventList out;const int block=480,total=64*115200;int last=-1;int64_t waitMicros=0;
 auto collect=[&](int at){if(out.overflow)std::abort();for(int i=0;i<out.size;++i){const auto& e=out.events[i];std::cout<<at+e.offset<<','<<int(e.out)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.type)<<'\n';}};
 for(int at=0;at<total;at+=block){t.ppq=at/28800.;auto command=composition::AlternativeCommand::none;
  if(actions&&(at==8*115200||at==16*115200||at==40*115200))command=composition::AlternativeCommand::alternative;
  if(actions&&(at==24*115200||at==48*115200))command=composition::AlternativeCommand::back;
  const auto requestedAt=std::chrono::steady_clock::now();
  session->before(*g,t,s,block,command);out.clear();g->process(t,s,block,out);session->after(*g,t,block);collect(at);
  if(command!=composition::AlternativeCommand::none&&session->status==composition::AlternativeStatus::searching){
   for(int wait=0;wait<10000&&!session->searchFinished();++wait)std::this_thread::sleep_for(std::chrono::milliseconds(1));
   if(!session->searchFinished())return 3;
   waitMicros=std::chrono::duration_cast<std::chrono::microseconds>(std::chrono::steady_clock::now()-requestedAt).count();
  }
  if(at%115200==0||last!=static_cast<int>(session->status)){
   const auto state=g->musicalState();std::cerr<<"{\"sample\":"<<at<<",\"bar\":"<<at/115200.<<",\"command\":"<<int(command)<<",\"status\":"<<int(session->status)<<",\"search_wait_us\":"<<waitMicros<<",\"history\":"<<session->historySize<<",\"attempts\":"<<session->attempts<<",\"rejections\":["<<session->rejections[0]<<','<<session->rejections[1]<<','<<session->rejections[2]<<','<<session->rejections[3]<<"],\"harmony\":"<<int(state.identity.harmony)<<",\"content\":\""<<state.identity.harmonicContent<<"\",\"sources\":[";
   for(int o=0;o<9;++o){const auto& r=state.realized[o];const auto& material=state.identity.roles[o].foundation;const auto& heard=r.lastAttack.use.material;
    uint64_t heardContent=heard.content;
    if(!heardContent&&heard.kind==material.kind&&heard.id==material.id)heardContent=material.content;
    const auto& event=state.development.roles[o].event.material;
    if(!heardContent&&heard.kind==event.kind&&heard.id==event.id)heardContent=event.content;
    if(!heardContent&&heard.kind==composition::MaterialKind::sequence)for(int i=0;i<s.policy.sequences.count;++i)if(s.policy.sequences.sources[i].id==static_cast<int>(heard.id))heardContent=composition::musicalContent(s.policy.sequences.sources[i]);
    if(!heardContent&&heard.kind==composition::MaterialKind::harmonicAnchor&&heard.id==static_cast<uint32_t>(state.identity.harmony))heardContent=state.identity.harmonicContent;

    if(o)std::cerr<<',';std::cerr<<"["<<int(material.kind)<<','<<material.id<<",\""<<material.content<<"\","<<r.physicalAttacks<<','<<int(heard.kind)<<','<<heard.id<<",\""<<heardContent<<"\"]";}std::cerr<<"]}\n";
   last=static_cast<int>(session->status);
  }
 }
 t.playing=false;out.clear();g->process(t,s,block,out);collect(total);
}
