#include "ScoreEngine.h"
#include <iostream>
using namespace stromscore;
int main(){for(int style=0;style<8;++style)for(float variety:{.1f,.5f,1.f})for(int v=1;v<=16;++v)for(int x=0;x<=4;++x)for(int y=0;y<=4;++y)for(int z=0;z<=4;++z){Settings s;selectStyle(s,static_cast<composition::ProfileId>(style));s.variation=v;s.variety=variety;s.x=x*.25f;s.y=y*.25f;s.z=z*.25f;int candidates[kMaxWendungen];int n=Generator::candidates(s,candidates,kMaxWendungen);std::cout<<style<<','<<variety<<','<<v<<','<<x<<','<<y<<','<<z<<','<<n;for(int p=0;p<16;++p){auto i=Generator::pick(s,p);std::cout<<','<<static_cast<unsigned>(wendungAt(s.genre,i,s.profile).id);}std::cout<<'\n';}}
