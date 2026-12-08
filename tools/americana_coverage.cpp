#include "ScoreEngine.h"
#include <iostream>
#include <set>
using namespace stromscore;
int main(){std::cout<<"x,y,z,variety,automatic,candidates,best_weight,nearest_weighted_xyz,selected_id\n";
 for(int x=0;x<=20;++x)for(int y=0;y<=20;++y)for(float z:{0.f,.5f,1.f})for(float variety:{0.f,.5f,1.f})for(bool automatic:{false,true}){Settings s;selectStyle(s,composition::ProfileId::americana);s.x=x/20.f;s.y=y/20.f;s.z=z;s.variety=variety;s.seed=23;s.automaticDevelopment=automatic;
  int candidates[kMaxWendungen];const int n=Generator::candidates(s,candidates,kMaxWendungen);if(n<1)return 1;const float weight=Generator::bestWeight(s);const auto chosen=Generator::pick(s,0);std::cout<<s.x<<','<<s.y<<','<<z<<','<<variety<<','<<automatic<<','<<n<<','<<weight<<','<<std::sqrt(-.05f*std::log(weight))<<','<<static_cast<int>(wendungAt(s.genre,chosen,s.profile).id)<<'\n';}
}
