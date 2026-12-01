// Complete production MIDI and optional read-only identity trace, same inputs on both revisions.
#include "ScoreEngine.h"
#include <iostream>
#include <cstdlib>
using namespace stromscore;
int main(int argc,char** argv){
 if(argc!=4)return 2;const int style=std::atoi(argv[1]),path=std::atoi(argv[2]),key=std::atoi(argv[3]);
 Settings s;selectStyle(s,static_cast<composition::ProfileId>(style));s.key=key;s.variation=3;s.variety=.5f;
 s.melody=true;s.motif=s.melodyMotif=true;s.dynamics=true;s.x=.45f;s.y=.65f;s.z=.45f;
 Generator g;g.reset();Transport t;t.playing=true;t.sampleRate=48000;t.bpm=100;EventList out;
 const int block=1920;const int64_t total=128*115200;
 auto events=[&](int64_t at){if(out.overflow)std::abort();for(int i=0;i<out.size;++i){const auto& e=out.events[i];
  std::cout<<at+e.offset<<','<<int(e.out)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.type)<<'\n';}};
 for(int64_t at=0;at<total;at+=block){const auto q=at/28800.;t.ppq=q;
  if(path){const auto speed=path==1?.09:.7;s.x=.5+.48*std::sin(q*speed);s.y=.6+.39*std::cos(q*speed*.8);s.z=.5+.48*std::sin(q*speed*.7);}
  out.clear();g.process(t,s,block,out);events(at);
#ifdef STROMSCORE_IDENTITY_TRACE
  if(at%115200==0){const auto state=g.musicalState();const auto& d=state.development;
   std::cerr<<"{\"bar\":"<<at/115200<<",\"style\":"<<style<<",\"path\":"<<path<<",\"key\":"<<key
    <<",\"harmony\":"<<static_cast<int>(state.identity.harmony)<<",\"harmonicContent\":\""<<state.identity.harmonicContent
    <<"\",\"chord\":"<<d.chord<<",\"chordTones\":"<<d.chordTones<<",\"roles\":[";
   for(int o=0;o<9;++o){const auto& i=state.identity.roles[o];const auto& r=d.roles[o];const auto& e=state.realized[o];
    if(o)std::cerr<<',';std::cerr<<"{\"output\":"<<o<<",\"kind\":"<<int(i.foundation.kind)<<",\"source\":"<<i.foundation.id<<",\"content\":\""<<i.foundation.content
     <<"\",\"rhythm\":"<<i.rhythm.id<<",\"origin\":"<<r.selected.origin.value<<",\"period\":"<<r.period.value<<",\"cycle\":"<<r.cycle.value<<",\"phase\":"<<r.phase.value
     <<",\"authority\":"<<int(r.authority)<<",\"enabled\":"<<r.enabled<<",\"attempts\":"<<e.attempts<<",\"admissions\":"<<e.admissions<<",\"attacks\":"<<e.physicalAttacks
     <<",\"claims\":"<<state.execution.roles[o].claims<<",\"lastNote\":"<<e.lastAttack.note<<",\"heardKind\":"<<int(e.lastAttack.use.material.kind)<<",\"heardSource\":"<<e.lastAttack.use.material.id
     <<",\"heardHarmony\":"<<static_cast<int>(e.lastAttack.use.harmony)<<",\"contributed\":"<<e.plan.contributed<<",\"retiredSource\":"<<e.plan.lastRetired.material.id<<",\"retiredContributed\":"<<e.plan.retiredContributed<<'}';}
   std::cerr<<"],\"motifs\":[";
   for(int v=0;v<3;++v){const auto& m=d.voices[v];if(v)std::cerr<<',';
    std::cerr<<"{\"output\":"<<m.output<<",\"identity\":\""<<m.material.identity<<"\",\"source\":"<<m.material.vocabularyId<<",\"complete\":"<<m.material.complete
     <<",\"originPitch\":"<<m.material.origin<<",\"cycle\":"<<m.material.cycleLength.value<<",\"origin\":"<<m.origin.value<<",\"begin\":"<<m.begin.value<<",\"end\":"<<m.end.value<<",\"ordinal\":"<<m.ordinal<<",\"variation\":"<<int(m.variation)
     <<",\"completedRecalls\":"<<m.completedRecalls<<",\"answerIdentity\":\""<<m.answerMaterial<<"\",\"notes\":[";
    for(int n=0;n<m.material.count;++n){if(n)std::cerr<<',';const auto& note=m.material.notes[n];std::cerr<<'['<<note.at.value<<','<<note.length.value<<','<<note.interval<<']';}std::cerr<<"]}";}
   std::cerr<<"],\"pedal\":["<<int(d.independentPedal.relation)<<','<<d.independentPedal.pitchClass<<','<<d.independentPedal.begin.value<<','<<d.independentPedal.end.value
    <<"],\"layer\":["<<state.identity.hasLayerBinding<<','<<state.identity.layerBinding.sourceId<<','<<d.upperRoot<<','<<d.upperType<<','<<d.fused<<','<<d.highPedal
    <<"],\"handover\":["<<d.bassTransition.pending<<','<<d.bassTransition.previous.material.id<<','<<d.bassTransition.desired.material.id<<','<<d.bassTransition.at.value<<"]}\n";
  }
#endif
 }
 t.playing=false;out.clear();g.process(t,s,block,out);events(total);
}
