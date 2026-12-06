#include <string>
#define main priorMorphTests
#include "BarryMorphTests.cpp"
#undef main
static std::ostream* m5Trace=nullptr;
static Result m5Render(int app,int key=2,float z=0,int block=512,int mode=0,bool transport=false,int manual=0){
 const auto& link=composition::morphing::applications[app];auto s=setting();selectStyle(s,link.profile);s.key=key;s.z=z;s.inertia=true;
 const auto genre=static_cast<Genre>(link.genre);const int ai=wendungIndex(genre,link.from,link.profile),bi=wendungIndex(genre,link.to,link.profile);CHECK(ai>=0&&bi>=0);
 const auto& a=wendungAt(genre,ai,link.profile);const auto& b=wendungAt(genre,bi,link.profile);
 auto g=std::make_unique<Generator>();auto output=std::make_unique<EventList>();Result result;int ledger[16][128]{};
 auto collect=[&](int at){CHECK(!output->overflow);for(int i=0;i<output->size;++i){auto e=output->events[i];result.events.emplace_back(at+e.offset,e.type,e.channel,e.note,e.velocity,e.out);if(e.type)continue;int& n=ledger[e.channel-1][e.note];if(e.velocity){CHECK(!n);n=1;}else{CHECK(n);n=0;}}};
 for(int at=0;at<128*28800;){int size=std::min({block,128*28800-at,3600-at%3600});double q=at/28800.;const double control=std::floor(q*8)/8.;float t=std::clamp(float((control-8)/56),0.f,1.f);
  if(mode==1){float u=float(std::fmod(std::max(0.,control-8),64.)/32.);t=u<=1?u:2-u;}
  if(mode==2)t=control<8.375?0.f:control<20.375?1.f:control<32.375?0.f:1.f;
  if(mode==3)t=0;
  s.x=a.x+(b.x-a.x)*t;s.y=a.y+(b.y-a.y)*t;
  if(manual&&control>=8){s.bassPattern=BassQuarter;s.padPattern=PadStabs;s.arpFigure=ArpUp;s.arpRate=RateQuarter;s.follow[kBass]=manual==1;}

  if(transport){if(q>=40&&q<48)q-=24;if(q>=64&&q<72)q-=48;}
  output->clear();{NoAllocations guard;g->process({true,q,100,48000},s,size,*output);}collect(at);
  if(transport)for(const auto& use:ExecutionTestAccess::layers(*g))if(use.source)CHECK(use.origin<=musicaltime::fromQuarters(q+size/28800.));
  if(manual&&control>=8){const auto seq=ExecutionTestAccess::sequences(*g);CHECK(!seq[0].source&&!seq[1].source);}
  if((at+size)%28800==0){auto [id,ch,type,region,cell]=ExecutionTestAccess::state(*g);result.states.emplace_back((at+size)/28800,id,ch,type,region,ExecutionTestAccess::familyState(*g));
   if(m5Trace){for(int o=0;o<9;++o){const auto u=ExecutionTestAccess::layers(*g)[o];if(u.source)*m5Trace<<(at+size)/28800<<",L"<<o<<','<<u.source->id<<','<<u.origin.value<<','<<u.source->period.value<<','<<ExecutionTestAccess::group(*g)<<'\n';}}
   if(m5Trace){int slot=0;for(auto u:ExecutionTestAccess::sequences(*g)){if(u.source)*m5Trace<<(at+size)/28800<<','<<slot<<','<<u.source->id<<','<<u.origin.value<<','<<u.source->period.value<<','<<u.source->cycle().value<<','<<u.base<<'\n';++slot;}}}
  if(transport&&at==64*28800){output->clear();g->process({false,q+size/28800.,100,48000},s,64,*output);collect(at+size);}
  at+=size;
 }
 output->clear();g->process({false,128,100,48000},s,64,*output);collect(128*28800);for(auto& channel:ledger)for(int n:channel)CHECK(!n);return result;
}
int main(int argc,char** argv){NoDenormals denormals;
 if(argc==2&&std::string(argv[1])=="warm"){
  auto s=setting();selectStyle(s,ProfileId::jerryGoldsmith);s.x=.225f;s.y=.3f;s.z=0;auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();
  for(int at=0;at<20*28800;){int n=std::min({128,20*28800-at,3600-at%3600});if(at>=int(8.375*28800)){s.x=.2125f;s.y=.375f;}out->clear();{NoAllocations guard;g->process({true,at/28800.,100,48000},s,n,*out);}at+=n;}
  for(auto u:ExecutionTestAccess::layers(*g))if(u.source)std::cerr<<"before "<<u.source->id<<" origin="<<u.origin.value<<"\n";
  out->clear();{NoAllocations guard;g->process({true,4,100,48000},s,128,*out);}
  bool bassEntry=false;for(int i=0;i<out->size;++i){const auto& e=out->events[i];if(!e.type&&e.velocity&&e.out==OutBassShort&&e.offset==0)bassEntry=true;if(!e.type&&e.velocity)CHECK(e.out!=OutPadShort);}CHECK(bassEntry);
  for(auto u:ExecutionTestAccess::layers(*g))if(u.source){std::cerr<<"after "<<u.source->id<<" origin="<<u.origin.value<<"\n";CHECK(u.origin<=4*quarter);}
  return 0;
 }
 if(argc==3&&std::string(argv[1])=="dump"){for(int i=30;i<int(std::size(composition::morphing::applications));++i){std::ofstream trace(std::string(argv[2])+std::to_string(i)+"-sources.csv");m5Trace=&trace;auto r=m5Render(i);m5Trace=nullptr;dump(r,(std::string(argv[2])+std::to_string(i)+".csv").c_str());}return 0;}
 if(argc==3&&std::string(argv[1])=="map"){auto s=setting();selectStyle(s,ProfileId(std::atoi(argv[2])));auto g=std::make_unique<Generator>();std::cout<<"x,y,z,application,t\n";for(float z:{0.f,.5f,1.f})for(int y=0;y<=100;++y)for(int x=0;x<=100;++x){s.x=x/100.f;s.y=y/100.f;s.z=z;float t=0;std::cout<<s.x<<','<<s.y<<','<<z<<','<<ExecutionTestAccess::region(*g,s,t)<<','<<t<<'\n';}return 0;}
 // Native independent objects at an interior corridor anchor remain reachable.
 {auto s=setting();selectStyle(s,ProfileId::bernardHerrmann);s.x=.15f;s.y=.35f;s.z=.6f;auto g=std::make_unique<Generator>();float t=0;CHECK(ExecutionTestAccess::region(*g,s,t)==0);}
 for(int app=30;app<int(std::size(composition::morphing::applications));++app){const auto& a=composition::morphing::applications[app];if(argc==2&&int(a.profile)!=std::atoi(argv[1]))continue;
  auto r=m5Render(app);
  // A transfer must not manufacture a held-bass impulse that is stopped at
  // the exact same sample by the admitted short performer.
  {std::array<std::array<std::pair<int,int>,128>,16> gates{};
   for(const auto& e:r.events){const auto [at,kind,ch,note,velocity,output]=e;if(kind)continue;auto& gate=gates[ch-1][note];
    if(velocity)gate={at,output};else if(gate.second==OutBassLong)CHECK(at>gate.first);}}
  bool reached=false,played=false;for(auto row:r.states)reached|=std::get<4>(row)==app+1;for(auto row:r.events)played|=!std::get<1>(row)&&std::get<4>(row)>0;
  std::cout<<"M5 profile="<<int(a.profile)<<" application="<<app+1<<" reached="<<reached<<" played="<<played<<std::endl;CHECK(reached&&played);
  for(int key=0;key<12;++key)CHECK(!m5Render(app,key,0,3600).events.empty());
  for(float z:{0.f,.5f,1.f})for(int mode:{0,1,2}){auto x=m5Render(app,2,z,3600,mode);for(int block:{64,128,1024}){auto y=m5Render(app,2,z,block,mode);if(x.events!=y.events||x.states!=y.states)std::cerr<<"partition app="<<app<<" z="<<z<<" mode="<<mode<<" block="<<block<<"\n";CHECK(x.events==y.events&&x.states==y.states);}}
  for(int manual:{1,2})CHECK(!m5Render(app,2,0,512,1,false,manual).events.empty());
  auto x=m5Render(app,2,0,512,1,true),y=m5Render(app,2,0,512,1,true);CHECK(x.events==y.events);
 }
 std::cout<<"M5: actual natural routes, twelve keys, full-cycle sources, reverse/jump, Z0/50/100, blocks, manual/Follow, transport, balanced physical ledger, no audio allocation passed\n";
}
