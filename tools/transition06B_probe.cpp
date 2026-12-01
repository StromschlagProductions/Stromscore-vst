// Actual production generator: compare the previous user switch with contextual
// transitions. No forced catalog indices, no diagnostic selector changes.
#include "ScoreEngine.h"
#include <iostream>
#include <cstdlib>
#include <memory>
using namespace stromscore;
int main(int argc,char** argv){
 if(argc!=4)return 2;const int style=std::atoi(argv[1]),context=std::atoi(argv[2]),passing=std::atoi(argv[3]);
 Settings s;selectStyle(s,static_cast<composition::ProfileId>(style));s.automaticDevelopment=true;s.scene=false;s.key=2;s.x=.45f;s.y=.75f;s.z=.65f;s.passing=passing;s.variety=.1f;
 if(context){s.custom=true;
  if(context==1){s.customChords[0]={2,Maj,2};s.customChords[1]={7,Maj,2};s.customChords[2]={9,Maj,2};s.customChords[3]={2,Maj,2};}
  if(context==2){s.customChords[0]={2,Maj,2};s.customChords[1]={0,Maj,2};s.customChords[2]={7,Maj,2};s.customChords[3]={2,Maj,2};}
  if(context==3){s.customChords[0]={2,MinorAdd9,4};s.customChords[1]={5,Add9,4};}
 }
 auto g=std::make_unique<Generator>();g->reset();Transport t;t.playing=true;t.sampleRate=48000;t.bpm=100;EventList out;int held[16][128]{};
 auto collect=[&](int at){if(out.overflow)std::abort();for(int i=0;i<out.size;++i){const auto& e=out.events[i];if(e.type)continue;int& note=held[e.channel-1][e.note];if(e.velocity){if(note)std::abort();note=1;}else{if(!note)std::abort();note=0;}std::cout<<at+e.offset<<','<<int(e.out)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<",0\n";}};
 int root=-999,type=-999,index=-999;
 for(int at=0;at<16*115200;at+=512){t.ppq=at/28800.;out.clear();g->process(t,s,512,out);collect(at);
  if(g->chordRoot()!=root||g->chordType()!=type||g->chordInWendung()!=index){root=g->chordRoot();type=g->chordType();index=g->chordInWendung();std::cerr<<at<<','<<index<<','<<root<<','<<type<<'\n';}
 }
 t.playing=false;out.clear();g->process(t,s,512,out);collect(16*115200);for(auto& channel:held)for(int note:channel)if(note)return 3;
}
