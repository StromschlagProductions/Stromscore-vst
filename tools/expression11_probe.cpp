#include "ScoreEngine.h"
#include <memory>
#include <iostream>
#include <cstdlib>
using namespace stromscore;
#ifdef EXPRESSION11_DIAGNOSTICS
namespace stromscore {
struct ExecutionTestAccess {
 static void trace(const Generator& g,int sample){for(int o=0;o<9;++o){const auto& e=g.expressionGestures[o];if(!e.valid)continue;std::cerr<<sample<<','<<o<<','<<e.begin.value<<','<<e.end.value<<','<<int(e.shape)<<','<<e.direction<<'\n';}}
};}
#endif
int main(int argc,char** argv){
 Settings s;const int style=argc>1?std::atoi(argv[1]):0;selectStyle(s,static_cast<composition::ProfileId>(style));s.automaticDevelopment=true;
 s.x=argc>4?float(std::atof(argv[4])):.45f;s.y=argc>2?float(std::atof(argv[2])):.8f;s.z=argc>3?float(std::atof(argv[3])):.65f;
 const int context=argc>5?std::atoi(argv[5]):0,block=argc>7?std::atoi(argv[7]):512,bars=argc>6?std::atoi(argv[6]):32;
 s.key=0;s.scene=false;s.swing=.6f;s.melody=true;s.motif=s.melodyMotif=true;s.dynamics=argc>8?std::atoi(argv[8])!=0:true;s.ccRange=true;
 const int low=argc>9?std::atoi(argv[9]):60;
 for(int kind=0;kind<2;++kind)for(int ch=0;ch<16;++ch){s.ccLo[kind][ch]=low;s.ccHi[kind][ch]=127;}
 if(context==1||context==4){s.padPattern=PadHeld;s.bassPattern=context==4?BassPedal:BassHeld;s.melody=false;s.mute[kArp]=s.mute[kAkzent]=s.mute[kGegenstimme]=true;}
 if(context==3){s.padPattern=PadStabs;s.bassPattern=BassQuarter;s.melody=false;}
 if(context==2){s.mute[kFlaeche]=s.mute[kBass]=s.mute[kArp]=s.mute[kAkzent]=true;s.melody=true;}
 if(context==5){s.drive=true;s.driveX=.85f;s.driveY=.15f;s.driveBars=bars;s.driveFrom=0;}
 auto g=std::make_unique<Generator>();g->reset();Transport t;t.playing=true;t.bpm=100;EventList out;const int total=bars*115200;
 for(int at=0;at<total;){const int n=std::min(block,total-at);t.ppq=at/28800.;out.clear();g->process(t,s,n,out);
  for(int i=0;i<out.size;++i){const auto& e=out.events[i];std::cout<<at+e.offset<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}
#ifdef EXPRESSION11_DIAGNOSTICS
  ExecutionTestAccess::trace(*g,at);
#endif
  at+=n;
 }
 t.playing=false;out.clear();g->process(t,s,block,out);for(int i=0;i<out.size;++i){const auto& e=out.events[i];std::cout<<total+e.offset<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}
}
