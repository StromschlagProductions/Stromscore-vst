// Offline trace only. Product sources are never instrumented.
#include <cstdio>
#include <execinfo.h>
#include <memory>
#include <cmath>
#include <sstream>
#include <vector>
#include <iostream>
#include "ScoreEngine.h"
int main(int argc,char**argv){using namespace stromscore;if(argc<7)return 2;
 const int style=std::atoi(argv[1]),path=std::atoi(argv[2]),bars=std::atoi(argv[3]),seed=std::atoi(argv[5]);const float z=std::atof(argv[4]);
 Settings s;selectStyle(s,static_cast<composition::ProfileId>(style));s.seed=seed;s.key=2;s.scene=false;s.automaticDevelopment=true;s.inertia=true;s.dynamics=true;s.ccRange=true;s.stichFixed=true;s.melody=std::atoi(argv[6]);s.melodyMotif=true;s.motif=s.melody;
 for(int k=0;k<2;++k)for(int c=0;c<16;++c){s.ccLo[k][c]=60;s.ccHi[k][c]=127;}
 struct Section{double duration,start;bool playing;int hold;};std::vector<Section> sections;
 if(argc>7){std::stringstream all(argv[7]);std::string word;while(std::getline(all,word,';')){Section p;int play;sscanf(word.c_str(),"%lf,%lf,%d,%d",&p.duration,&p.start,&play,&p.hold);p.playing=play;sections.push_back(p);}}else sections.push_back({double(bars)*4,0,true,-1});
 const int block=argc>8?std::atoi(argv[8]):256;auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();int64_t elapsed=0;double global=0,lastHost=0;
 std::cout<<"sample,status,note,value\n";
 auto emit=[&](int64_t sample){for(int i=0;i<out->size;++i){const auto&e=out->events[i];const int st=(e.type?176:e.velocity?144:128)+e.channel-1;std::cout<<sample+e.offset<<','<<st<<','<<int(e.note)<<','<<int(e.velocity)<<'\n';}};
 for(const auto& part:sections){if(part.hold>=0)s.harmonyLock=part.hold;const int64_t total=std::llround(part.duration*28800);
  for(int64_t at=0;at<total;){int n=std::min<int64_t>({block,total-at,28800-at%28800});const double q=global+at/28800.;s.x=s.y=0;s.z=z;
   if(path==1)s.x=s.y=.2f;if(path==2)s.x=s.y=.5f;if(path==3){s.x=.8f;s.y=.6f;}if(path==4){s.x=.75f;s.y=.95f;}
   const float u=float(q/(bars*4.)),triangle=1-std::abs(2*u-1);if(path==5){s.x=.02f+.96f*triangle;s.y=.35f;}if(path==6){s.x=.35f;s.y=.02f+.96f*triangle;}if(path==7)s.x=s.y=.02f+.96f*triangle;
   if(path==8){const float pts[][2]={{0,0},{.9f,.9f},{.1f,.8f},{.8f,.1f},{.2f,.2f},{.95f,.95f},{.5f,.5f},{0,0}};const int k=int(q/4)%8;s.x=pts[k][0];s.y=pts[k][1];}
   if(path==9){s.x=.5f+.49f*std::sin(q*.73);s.y=.5f+.49f*std::sin(q*.51);}
   if(path==11){s.x=.5f;s.y=.7f;s.z=float(std::fmod(q/32.,2.));if(s.z>1)s.z=2-s.z;}
   out->clear();g->process({part.playing,part.start+(part.playing?at/28800.:0),100,48000},s,n,*out);emit(elapsed+at);at+=n;
  }elapsed+=total;global+=part.duration;lastHost=part.start+(part.playing?part.duration:0);
 }out->clear();g->process({false,lastHost,100,48000},s,64,*out);emit(elapsed);
}
