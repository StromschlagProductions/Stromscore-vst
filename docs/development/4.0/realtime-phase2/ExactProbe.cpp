// Actual automatic field controls; no injected source, material or note indices.
#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <iostream>
#include <map>
#include <fstream>
using namespace stromscore;
namespace stromscore {struct ExecutionTestAccess {
 static void snapshot(Generator& g,double q,std::ostream& out){
  if(!g.previousSettings)return;const auto& s=*g.previousSettings;const auto* saved=g.cur;g.cur=&s;
  int claims[9]{};for(int i=0;i<g.numActive;++i)++claims[g.active[i].out];
  const auto time=musicaltime::fromQuarters(q);const auto pos=g.locate(time);
  for(int o=0;o<9;++o){const auto& use=g.layerUses[o];int source=use.source?use.source->id:0;bool gate=false,fit=false;int64_t remaining=0;
   if(use.source&&time>=use.origin){const auto& f=*use.source;const auto rel=(time-use.origin)%f.period;const auto turn=(time-use.origin)/f.period;
    if(!(f.sparse&&g.hashInt(f.id,turn)%3==0))for(int i=0;i<f.count;++i)if(f.attacks[i].at<rel&&rel<f.attacks[i].at+f.attacks[i].duration){gate=true;remaining=std::max(remaining,(f.attacks[i].at+f.attacks[i].duration-rel).value);}
    fit=g.layerFits(f,use.origin+f.period*turn,s,o)&&g.on[kOutputLayer[o]]&&g.layerOwns(o,s)&&g.layerRoute(o,s);
    if(o==OutArp&&g.motifWindow(pos,s).contains(time))fit=false;
    if((o==OutBassLong||o==OutBassShort)&&g.bassRest)fit=false;
   }
   out<<"S,"<<q<<','<<o<<','<<claims[o]<<','<<source<<','<<(gate&&fit)<<','<<int(g.on[kOutputLayer[o]])<<','<<static_cast<int>(g.realization[o].lastAttack.result)<<','<<remaining<<','<<outputDescription(s,o).track.instrument.minDuration.value<<','<<(g.favoriteSwitchAt?g.favoriteSwitchAt->value:-1)<<','<<(g.favoriteHandover.roles[o].retireAt?g.favoriteHandover.roles[o].retireAt->value:-1)<<','<<g.favoriteHandover.roles[o].completeCell<<'\n';
  }g.cur=saved;
 }
};}
static void point(Settings& s,int path,double q){
 float t=std::clamp(float((q-8)/48),0.f,1.f);if(path>=9){path-=9;t=std::clamp(float((q-8)/4),0.f,1.f);}
 switch(path){case 0:s.x=t;s.y=.2f;break;case 1:s.x=1-t;s.y=.7f;break;case 2:s.x=.2f;s.y=t;break;case 3:s.x=.7f;s.y=1-t;break;case 4:s.x=t;s.y=t;break;case 5:s.x=1-t;s.y=t;break;case 6:s.x=std::fmod(q,8)<4?.1f:.9f;s.y=1-s.x;break;case 7:{float u=float(std::fmod(q,16)/8);s.x=s.y=u<1?u:2-u;break;}default:s.x=s.y=.5f;break;}
}
static composition::CustomIdentity capture(int profile,float x,float y){Settings s;selectStyle(s,composition::ProfileId(profile));s.x=x;s.y=y;s.z=.5f;s.y=.8f;s.melody=true;s.automaticDevelopment=true;
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();for(int at=0;at<16*28800;at+=512){out->clear();g->process({true,at/28800.,100,48000},s,512,*out);}auto f=g->captureCustomIdentity(s);CHECK(f.valid());return f;}
int main(int argc,char** argv){std::cout.precision(17);
 if(argc==3&&std::string(argv[1])=="capture"){std::array<composition::CustomIdentity,8> material{};for(int i=0;i<8;++i)material[i]=capture(i,.15f+.1f*i,.8f);std::ofstream f(argv[2],std::ios::binary);f.write(reinterpret_cast<const char*>(material.data()),sizeof(material));CHECK(f.good());std::cout<<sizeof(material)<<'\n';return 0;}
 if(argc<5)return 2;NoDenormals denormals;const int profile=std::atoi(argv[1]),path=std::atoi(argv[2]),grid=std::atoi(argv[3]);const float z=std::atof(argv[4]);
 Settings s;selectStyle(s,composition::ProfileId(profile%8));s.change=grid;s.swing=std::getenv("STROMSCORE_AUDIT_SWING")?std::atof(std::getenv("STROMSCORE_AUDIT_SWING")):0;s.z=z;s.seed=23;s.key=2;s.automaticDevelopment=true;s.melody=true;s.inertia=true;s.dynamics=std::getenv("STROMSCORE_AUDIT_CC")!=nullptr;
 std::array<composition::CustomIdentity,8> favorites{};if(profile==8){if(argc>5){std::ifstream f(argv[5],std::ios::binary);f.read(reinterpret_cast<char*>(favorites.data()),sizeof(favorites));CHECK(f.gcount()==sizeof(favorites));for(const auto& v:favorites)CHECK(v.valid()&&v.id==composition::customIdentityHash(v));}else for(int i=0;i<8;++i)favorites[i]=capture(i,.15f+.1f*i,.8f);}
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();int ledger[16][128]{};
 auto emit=[&](int at){CHECK(!out->overflow);for(int i=0;i<out->size;++i){const auto e=out->events[i];if(e.type){if(s.dynamics)std::cout<<"C,"<<(at+e.offset)/28800.<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<'\n';continue;}int& n=ledger[e.channel-1][e.note];if(e.velocity){CHECK(!n);n=1;}else{CHECK(n);n=0;}std::cout<<"E,"<<(at+e.offset)/28800.<<','<<int(e.out)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<'\n';}};
 for(int at=0;at<64*28800;){int n=std::min({512,64*28800-at,3600-at%3600});const double q=at/28800.;point(s,path,std::floor(q*8)/8.);s.z=z;if(const char* y=std::getenv("STROMSCORE_AUDIT_Y"))s.y=std::atof(y);
  if(profile==8){s.customField=true;s.favorite=favorites[std::clamp(int(s.x*4)+4*int(s.y>=.5f),0,7)];}
  out->clear();{NoAllocations guard;g->process({true,q,100,48000},s,n,*out);}emit(at);at+=n;
  if(at%3600==0)ExecutionTestAccess::snapshot(*g,at/28800.,std::cout);
 }
 out->clear();g->process({false,64,100,48000},s,128,*out);emit(64*28800);for(auto& channel:ledger)for(int n:channel)CHECK(!n);
}
