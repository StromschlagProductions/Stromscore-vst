// Offline trace only; include private copied header, never product header instrumentation.
#include <cstdio>
#include <execinfo.h>
#include <vector>
#include <sstream>
#include <cmath>
std::vector<double> traceQuarters;
bool traceNow(double q){for(double t:traceQuarters)if(std::abs(q-t)<1e-8)return true;return false;}
#include "ScoreEngine.h"
#include <iostream>
#include <memory>
int main(int argc,char** argv){using namespace stromscore;if(argc<6)return 2;const int style=std::atoi(argv[1]),path=std::atoi(argv[2]),bars=std::atoi(argv[4]);const float z=std::atof(argv[3]);Settings s;selectStyle(s,static_cast<composition::ProfileId>(style));s.automaticDevelopment=true;s.inertia=true;s.dynamics=true;s.ccRange=true;for(int k=0;k<2;++k)for(int c=0;c<16;++c){s.ccLo[k][c]=60;s.ccHi[k][c]=127;}s.key=2;s.seed=argc>6?std::atoi(argv[6]):23;{std::stringstream qs(argv[5]);std::string q;while(std::getline(qs,q,','))traceQuarters.push_back(std::atof(q.c_str()));}s.melody=s.melodyMotif=s.motif=true;s.scene=false;s.stichFixed=true;s.colours=true;for(auto& x:s.colourEnabled)x=true;for(auto& c:s.articulations){c.automatic=true;for(int i=0;i<7;++i)c.keys[i]=i;}
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();std::cout<<"sample,output,channel,note,velocity\n";const int64_t total=int64_t(bars)*4*28800;
 auto collect=[&](int64_t sample){for(int i=0;i<out->size;++i){const auto& e=out->events[i];if(!e.type)std::cout<<sample+e.offset<<','<<int(e.out)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<'\n';}};
 for(int64_t at=0;at<total;){int n=std::min<int64_t>({256,total-at,28800-at%28800});const double q=at/28800.;s.x=s.y=0;s.z=z;
  if(path==1)s.x=s.y=.2f;if(path==2)s.x=s.y=.5f;if(path==3){s.x=.8f;s.y=.6f;}if(path==4){s.x=.75f;s.y=.95f;}const float u=float(q/(bars*4.));const float triangle=1-std::abs(2*u-1);
  if(path==5){s.x=.02f+.96f*triangle;s.y=.35f;}if(path==6){s.x=.35f;s.y=.02f+.96f*triangle;}if(path==7)s.x=s.y=.02f+.96f*triangle;
  if(path==8){const float pts[][2]={{0,0},{.9f,.9f},{.1f,.8f},{.8f,.1f},{.2f,.2f},{.95f,.95f},{.5f,.5f},{0,0}};const int k=int(q/4)%8;s.x=pts[k][0];s.y=pts[k][1];}
  out->clear();g->process({true,q,100,48000},s,n,*out);collect(at);at+=n;
 }
 out->clear();g->process({false,double(bars)*4,100,48000},s,64,*out);collect(total);
}
