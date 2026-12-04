// Pure existing eligibility/XYZ calculation, not a new selector.
#include "ScoreEngine.h"
#include <iostream>
#include <iomanip>
using namespace stromscore;
int main(){
 std::cout<<"style,x,y,z,candidates,distinct_first_chords,distinct_roots,ratio,nearest_distance\n";
 for(int style=0;style<8;++style)for(int ix=0;ix<=10;++ix)for(int iy=0;iy<=10;++iy)for(int iz=0;iz<=10;++iz){
  Settings s;selectStyle(s,static_cast<composition::ProfileId>(style));s.automaticDevelopment=true;s.x=ix/10.f;s.y=iy/10.f;s.z=iz/10.f;
  int options[kMaxWendungen];const int n=Generator::candidates(s,options,kMaxWendungen);bool first[12][kNumChordTypes]{};bool roots[12]{};int chords=0,rootCount=0;float best=1.e6;
  for(int j=0;j<n;++j){const auto& w=wendungAt(s.genre,options[j],s.profile);const auto c=w.ch[0];if(!first[c.root][c.type]){first[c.root][c.type]=true;++chords;}if(!roots[c.root]){roots[c.root]=true;++rootCount;}
   const float dx=w.x-s.x,dy=.7f*(w.y-s.y),dz=.8f*(w.z-s.z);best=std::min(best,std::sqrt(dx*dx+dy*dy+dz*dz));}
  std::cout<<style<<','<<s.x<<','<<s.y<<','<<s.z<<','<<n<<','<<chords<<','<<rootCount<<','<<Generator::keepRatio(s)<<','<<best<<'\n';
 }
}
