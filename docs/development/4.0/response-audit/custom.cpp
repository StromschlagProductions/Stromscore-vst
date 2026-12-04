// Reuse the same observation and settings helpers, not a second performer.
#define main unusedNormalProbe
#include "probe.cpp"
#undef main
static Settings setup(int profile,int seed){Settings s;style(s,profile);s.key=2;s.seed=seed;s.automaticDevelopment=true;s.scene=false;s.sceneBars=0;s.melody=true;s.motif=s.melodyMotif=true;s.inertia=true;return s;}
int main(int argc,char** argv){
 if(argc!=5)return 2;const int bank=std::atoi(argv[1]),seed=std::atoi(argv[2]),scenario=std::atoi(argv[3]),grid=std::atoi(argv[4]);
 const Point corners[]={{.1f,.25f,.2f},{.1f,.9f,.8f},{.9f,.9f,.8f},{.9f,.25f,.2f}};
 std::array<composition::CustomIdentity,4> favorites;
 for(int i=0;i<4;++i){auto s=setup(bank==8?(i<2?1:3):bank,seed);s.x=corners[i].x;s.y=corners[i].y;s.z=corners[i].z;
  auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();g->reset();
  for(int at=0;at<16*115200;at+=480){out->clear();g->process({true,at/28800.,100,48000},s,480,*out);if(out->overflow)return 3;}
  favorites[i]=g->captureCustomIdentity(s);if(!favorites[i].valid())return 4;
  std::cout<<"F,"<<i<<','<<favorites[i].id<<','<<int(favorites[i].idea.profile)<<','<<int(favorites[i].harmony.source)<<','<<favorites[i].heard<<'\n';
 }
 auto s=setup(bank==8?1:bank,seed);s.customField=true;s.favorite=favorites[0];s.change=grid;
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();g->reset();int previous=-1;
 for(int at=0;at<64*115200;at+=480){const double q=at/28800.;int index=0;
  if(q>=17.5&&scenario){const double period=scenario==1?1:scenario==2?4:scenario==3?16:10000;index=(int((q-17.5)/period)+1)%4;}
  s.favorite=favorites[index];s.x=corners[index].x;s.y=corners[index].y;s.z=.3f;
  if(index!=previous){std::cout<<"R,"<<at<<','<<index<<','<<s.favorite.id<<'\n';previous=index;}
  out->clear();g->process({true,q,100,48000},s,480,*out);if(out->overflow)return 3;
  for(int i=0;i<out->size;++i){const auto& e=out->events[i];std::cout<<"E,"<<at+e.offset<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}
  if(at%7200==0){const auto effective=g->customPlanningSettings(s);ExecutionTestAccess::state(*g,effective,at);
   std::cout<<"C,"<<at<<','<<s.favorite.id<<','<<g->customIdentityInUse()<<','<<(g->customTransitionAt()?g->customTransitionAt()->value:-1)<<'\n';}
 }
 out->clear();g->process({false,256,100,48000},s,480,*out);
 for(int i=0;i<out->size;++i){const auto& e=out->events[i];std::cout<<"E,"<<64*115200+e.offset<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}
 std::cout.flush();return std::cout?0:5;
}
