#include "ScoreEngine.h"
#include <memory>
#include <iostream>
#include <cstdlib>
using namespace stromscore;
int main(int argc,char** argv){
 int block=argc>1?std::atoi(argv[1]):512;bool cc=argc>2?std::atoi(argv[2])!=0:false;
 const int style=argc>3?std::atoi(argv[3]):5;
 Settings s;selectStyle(s,static_cast<composition::ProfileId>(style));s.automaticDevelopment=true;
 s.key=0;s.x=.3f;s.y=.18f;s.z=.4f;s.swing=.6f;s.scene=false;s.motif=true;s.inertia=true;s.stichFixed=true;
 if(style!=5){s.x=.45f;s.y=.8f;s.z=.65f;}
 s.drive=argc>4?std::atoi(argv[4])!=0:true;s.driveX=.3f;s.driveY=.9f;s.driveBars=32;s.driveFrom=0;s.dynamics=cc;
 if(argc>5)s.swing=std::atof(argv[5]);
 if(argc>6)s.key=std::atoi(argv[6]);
 if(argc>7)s.density=std::atof(argv[7]);
 s.ccRange=true;for(int kind=0;kind<2;++kind)for(int ch=0;ch<16;++ch){s.ccLo[kind][ch]=0;s.ccHi[kind][ch]=127;}
 if(argc>8&&std::atoi(argv[8])){s.padPattern=PadHeld;s.bassPattern=BassHeld;s.drive=false;s.y=.75f;s.z=.2f;s.melody=true;s.melodyMotif=true;}
 auto g=std::make_unique<Generator>();g->reset();Transport t;t.playing=true;t.bpm=100;EventList out;
 for(int at=0;at<40*115200;at+=block){const int n=std::min(block,40*115200-at);t.ppq=at/28800.;out.clear();g->process(t,s,n,out);
  for(int i=0;i<out.size;++i){auto e=out.events[i];std::cout<<std::llround((at+e.offset)/30.)<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<'\n';}}
 t.playing=false;out.clear();g->process(t,s,block,out);for(int i=0;i<out.size;++i){auto e=out.events[i];std::cout<<153600<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<'\n';}
}
