// Analysis-only: unmodified real Generator selection, fresh start per coordinate.
#include "ScoreEngine.h"
#include <memory>
#include <iostream>
int main(){using namespace stromscore;const float xy[]={0,.02f,.05f,.1f,.15f,.2f,.3f,.4f,.5f,.6f,.7f,.8f,.9f,.95f,1};const float z[]={0,.02f,.05f,.1f,.2f,.3f,.4f,.5f,.6f,.7f,.79f,.8f,.85f,.9f,.95f,.98f,1};
 std::cout<<"style,seed,xIndex,yIndex,zIndex,harmony,chord,root,type\n";
 for(int style:{0,1,2,3,4,5,6,7,8,9,11})for(int seed:{7,23})for(int ix=0;ix<15;++ix)for(int iy=0;iy<15;++iy)for(int iz=0;iz<17;++iz){
  Settings s;selectStyle(s,static_cast<composition::ProfileId>(style));s.seed=seed;s.key=2;s.scene=false;s.automaticDevelopment=true;s.inertia=true;s.dynamics=true;s.melody=s.melodyMotif=s.motif=true;s.x=xy[ix];s.y=xy[iy];s.z=z[iz];
  auto g=std::make_unique<Generator>();auto events=std::make_unique<EventList>();g->process({true,0,100,48000},s,64,*events);const auto r=g->liveObservation();
  std::cout<<style<<','<<seed<<','<<ix<<','<<iy<<','<<iz<<','<<r.harmony<<','<<r.chord<<','<<r.root<<','<<r.type<<'\n';
 }
}
