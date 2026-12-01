#include "ScoreEngine.h"
#include <memory>
#include <vector>
#include <tuple>
#include <iostream>
using namespace stromscore;
using R=std::tuple<int,int,int,int,int,int>;
std::vector<R> run(int style,int v,float variety,int block,bool passing=false){Settings s;selectStyle(s,static_cast<composition::ProfileId>(style));s.automaticDevelopment=true;s.passing=passing;s.variation=v;s.variety=variety;s.scene=false;s.melody=true;s.motif=true;s.key=2;s.x=.45f;s.y=.75f;s.z=.65f;auto g=std::make_unique<Generator>();g->reset();Transport t;t.playing=true;t.sampleRate=48000;t.bpm=100;EventList out;std::vector<R> result;for(int at=0;at<16*115200;){int n=std::min(block,16*115200-at);t.ppq=at/28800.;out.clear();g->process(t,s,n,out);for(int i=0;i<out.size;++i){auto&e=out.events[i];result.emplace_back(at+e.offset,e.out,e.channel,e.note,e.velocity,e.type);}at+=n;}return result;}
int main(){for(int style=0;style<8;++style){Settings s;selectStyle(s,static_cast<composition::ProfileId>(style));s.automaticDevelopment=true;const int n=wendungCount(s.genre,s.profile);for(int i=0;i<n;++i){auto&w=wendungAt(s.genre,i,s.profile);s.x=w.x;s.y=w.y;s.z=w.z;int indices[kMaxWendungen];int count=Generator::candidates(s,indices,kMaxWendungen);if(std::find(indices,indices+count,i)==indices+count)return 2;}auto a=run(style,1,0,128),b=run(style,16,1,1024,true);if(a!=b){std::cerr<<"legacy dependence "<<style<<"\n";return 3;}std::cout<<style<<": all "<<n<<" anchors accessible; all three obsolete controls irrelevant; block invariant\n";}}
