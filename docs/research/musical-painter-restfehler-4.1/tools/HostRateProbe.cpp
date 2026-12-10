// Analysis-only executable. No plugin is built or changed.
#include <cstdio>
#include <cstdlib>
#include <execinfo.h>
#include <memory>
#include <cmath>
#include <fstream>
#include <sstream>
#include <vector>
#include <iostream>
#include <algorithm>
static int64_t diagnosticBase=0;
static std::vector<int64_t> diagnosticTargets;
static bool diagnosticHit(int offset){return std::binary_search(diagnosticTargets.begin(),diagnosticTargets.end(),diagnosticBase+offset);}
static void diagnosticEvent(int offset,int channel,int note,int velocity,int output){
 if(!diagnosticHit(offset))return;
 fprintf(stderr,"EVENT sample=%lld out=%d channel=%d note=%d velocity=%d\n",(long long)(diagnosticBase+offset),output,channel,note,velocity);
 void* frames[22];int count=backtrace(frames,22);for(int i=1;i<count;++i)fprintf(stderr,"PC %p\n",frames[i]);
}
#include "ScoreEngine.h"
static void parameter(stromscore::Settings& s,const std::string& k,float v){
 using namespace stromscore;
 if(k=="key")s.key=int(v);else if(k=="melodie")s.melody=v>=.5f;else if(k=="motiv")s.motif=v>=.5f;
 else if(k=="melodieMotiv")s.melodyMotif=v>=.5f;else if(k=="dynamikCc")s.dynamics=v>=.5f;
 else if(k=="padPattern")s.padPattern=int(v);else if(k=="bassPattern")s.bassPattern=int(v);else if(k=="arpFigure")s.arpFigure=int(v);else if(k=="arpRate")s.arpRate=int(v);
 else if(k=="dichte")s.density=v;else if(k=="swing")s.swing=v;
 else if(k.rfind("follow",0)==0)s.follow[std::stoi(k.substr(6))-1]=v>=.5f;
 else if(k.rfind("kanal",0)==0)s.channel[std::stoi(k.substr(5))-1]=int(v)+1;
 else {std::cerr<<"Unsupported input parameter "<<k<<'\n';std::exit(2);}
}
int main(int argc,char**argv){using namespace stromscore;if(argc!=2)return 2;
 Settings s;s.key=2;s.scene=false;s.automaticDevelopment=true;s.inertia=true;s.dynamics=true;s.ccRange=true;s.stichFixed=true;s.melody=s.melodyMotif=s.motif=true;
 for(int k=0;k<2;++k)for(int c=0;c<16;++c){s.ccLo[k][c]=60;s.ccHi[k][c]=127;}
 struct Section{double duration,start;bool playing;int hold,dynamics;};std::vector<Section> sections;
 int path=0,bars=64,block=256;float z=0;double sr=48000,bpm=100;std::ifstream input(argv[1]);std::string line;
 while(std::getline(input,line)){std::istringstream in(line);std::string k;in>>k;float v;
  if(k=="style"){in>>v;selectStyle(s,static_cast<composition::ProfileId>(int(v)));}
  else if(k=="path")in>>path;else if(k=="bars")in>>bars;else if(k=="seed")in>>s.seed;else if(k=="z")in>>z;else if(k=="block")in>>block;else if(k=="sr")in>>sr;else if(k=="bpm")in>>bpm;
  else if(k=="target"){int64_t sample;in>>sample;diagnosticTargets.push_back(sample);}
  else if(k=="param"){std::string name;in>>name>>v;parameter(s,name,v);}
  else if(k=="section"){Section p;int play;in>>p.duration>>p.start>>play>>p.hold>>p.dynamics;p.playing=play;sections.push_back(p);}
 }
 const double spq=sr*60/bpm;const int64_t spqi=std::llround(spq);
 std::sort(diagnosticTargets.begin(),diagnosticTargets.end());
 if(sections.empty())sections.push_back({double(bars)*4,0,true,-1,-1});
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();int64_t elapsed=0;double global=0,lastHost=0;
 std::cout<<"sample,status,note,value,output\n";
 auto emit=[&](int64_t sample){for(int i=0;i<out->size;++i){const auto&e=out->events[i];const int st=(e.type?176:e.velocity?144:128)+e.channel-1;std::cout<<sample+e.offset<<','<<st<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}};
 for(const auto& part:sections){if(part.hold>=0)s.harmonyLock=part.hold;if(part.dynamics>=0)s.dynamics=part.dynamics;const int64_t total=std::llround(part.duration*spqi);
  for(int64_t at=0;at<total;){int n=std::min<int64_t>({block,total-at,spqi-at%spqi});const double q=global+at/spq;s.x=s.y=0;s.z=z;
   if(path==1)s.x=s.y=.2f;if(path==2)s.x=s.y=.5f;if(path==3){s.x=.8f;s.y=.6f;}if(path==4){s.x=.75f;s.y=.95f;}
   const float u=float(q/(bars*4.)),triangle=1-std::abs(2*u-1);if(path==5){s.x=.02f+.96f*triangle;s.y=.35f;}if(path==6){s.x=.35f;s.y=.02f+.96f*triangle;}if(path==7)s.x=s.y=.02f+.96f*triangle;
   if(path==8){const float pts[][2]={{0,0},{.9f,.9f},{.1f,.8f},{.8f,.1f},{.2f,.2f},{.95f,.95f},{.5f,.5f},{0,0}};const int k=int(q/4)%8;s.x=pts[k][0];s.y=pts[k][1];}
   if(path==9){s.x=.5f+.49f*std::sin(q*.73);s.y=.5f+.49f*std::sin(q*.51);}
   if(path==11){s.x=.5f;s.y=.7f;s.z=float(std::fmod(q/32.,2.));if(s.z>1)s.z=2-s.z;}
   diagnosticBase=elapsed+at;out->clear();g->process({part.playing,part.start+(part.playing?at/spq:0),bpm,sr},s,n,*out);emit(elapsed+at);at+=n;
  }elapsed+=total;global+=part.duration;lastHost=part.start+(part.playing?part.duration:0);
 }diagnosticBase=elapsed;out->clear();g->process({false,lastHost,bpm,sr},s,64,*out);emit(elapsed);
}
