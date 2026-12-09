#include "ScoreEngine.h"
#include <memory>
#include <iostream>
using namespace stromscore;
namespace stromscore {struct ExecutionTestAccess{
 static bool nearEnd(const Generator& g,double q){int all=0;for(int n=0;n<g.numActive;++n){const auto& a=g.active[n];if(a.out!=OutHorns)continue;++all;if(!a.longExpression||g.performed(a.endTime,a.timing)-q>.24)return false;}return all>0;}
 static int longs(const Generator& g){int all=0;for(int n=0;n<g.numActive;++n)if(g.active[n].out==OutHorns&&g.active[n].longExpression)++all;return all;}
};}
int main(){Settings s;s.key=2;s.seed=23;s.x=s.y=s.z=.5;s.automaticDevelopment=true;s.inertia=true;s.dynamics=true;s.colours=true;for(auto& x:s.colourEnabled)x=true;auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();for(int at=0;at<128*28800;at+=256){out->clear();g->process({true,at/28800.,100,48000},s,256,*out);const double q=(at+256)/28800.;if(ExecutionTestAccess::nearEnd(*g,q)){int before=ExecutionTestAccess::longs(*g);out->clear();g->process({false,q,100,48000},s,256,*out);out->clear();g->process({true,q,100,48000},s,64,*out);int after=ExecutionTestAccess::longs(*g);std::cout<<"q="<<q<<" long before="<<before<<" after="<<after<<'\n';return after==0?1:0;}}std::cout<<"no test position\n";return 2;}
