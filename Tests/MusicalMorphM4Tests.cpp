#include <string>
#define main priorMorphTests
#include "BarryMorphTests.cpp"
#undef main
static std::ostream* m4Trace=nullptr;
static Result m4Render(int app,int key=2,float z=0,int block=512,int mode=0,bool transport=false,int manual=0){
 const auto& link=composition::morphing::applications[app];auto s=setting();selectStyle(s,link.profile);s.key=key;s.z=z;s.inertia=true;
 const auto& a=wendungAt(GenreScore,wendungIndex(GenreScore,link.from,link.profile),link.profile);const auto& b=wendungAt(GenreScore,wendungIndex(GenreScore,link.to,link.profile),link.profile);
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
  if(manual&&control>=8){const auto seq=ExecutionTestAccess::sequences(*g);CHECK(!seq[0].source&&!seq[1].source);}
  if((at+size)%28800==0){auto [id,ch,type,region,cell]=ExecutionTestAccess::state(*g);result.states.emplace_back((at+size)/28800,id,ch,type,region,ExecutionTestAccess::familyState(*g));
   if(m4Trace){int slot=0;for(auto u:ExecutionTestAccess::sequences(*g)){if(u.source)*m4Trace<<(at+size)/28800<<','<<slot<<','<<u.source->id<<','<<u.origin.value<<','<<u.source->period.value<<','<<u.source->cycle().value<<','<<u.base<<'\n';++slot;}}}
  if(transport&&at==64*28800){output->clear();g->process({false,q+size/28800.,100,48000},s,64,*output);collect(at+size);}
  at+=size;
 }
 output->clear();g->process({false,128,100,48000},s,64,*output);collect(128*28800);for(auto& channel:ledger)for(int n:channel)CHECK(!n);return result;
}
static void heldRoots(){
 for(int key=0;key<12;++key){auto r=m4Render(14,key,0,3600,2);bool start=false;
  for(auto e:r.events){auto [at,kind,ch,n,v,o]=e;if(kind||o!=OutPadLong||n!=72+key)continue;if(at==0&&v)start=true;if(at<32*28800)CHECK(v>0);}
  CHECK(start);
 }std::cout<<"M4 actual held tonic over source changes and reversed ninth path: twelve keys passed\n";
}
int main(int argc,char** argv){NoDenormals denormals;
 if(argc==2&&std::string(argv[1])=="holds"){heldRoots();return 0;}

 if(argc==3&&std::string(argv[1])=="dump"){for(int i=14;i<int(std::size(composition::morphing::applications));++i){std::ofstream trace(std::string(argv[2])+std::to_string(i)+"-sources.csv");m4Trace=&trace;auto r=m4Render(i);m4Trace=nullptr;dump(r,(std::string(argv[2])+std::to_string(i)+".csv").c_str());}return 0;}
 if(argc==3&&std::string(argv[1])=="map"){auto s=setting();selectStyle(s,ProfileId(std::atoi(argv[2])));auto g=std::make_unique<Generator>();std::cout<<"x,y,z,application,t\n";for(float z:{0.f,.5f,1.f})for(int y=0;y<=100;++y)for(int x=0;x<=100;++x){s.x=x/100.f;s.y=y/100.f;s.z=z;float t=0;std::cout<<s.x<<','<<s.y<<','<<z<<','<<ExecutionTestAccess::region(*g,s,t)<<','<<t<<'\n';}return 0;}
 heldRoots();
 const int first=argc==2?std::atoi(argv[1]):14,last=argc==2?first+1:int(std::size(composition::morphing::applications));
 for(int app=first;app<last;++app){
  bool reached=false,played=false;auto r=m4Render(app);
  for(auto row:r.states)reached|=std::get<4>(row)==app+1;
  for(auto e:r.events)played|=!std::get<1>(e)&&std::get<4>(e)>0;
  std::cout<<"application "<<app+1<<" reached="<<reached<<" played="<<played<<'\n';CHECK(reached&&played);
  for(int key=0;key<12;++key){auto varied=m4Render(app,key,0,3600);CHECK(!varied.events.empty());}
  for(float z:{0.f,.5f,1.f})for(int mode:{0,1,2}){
   auto a=m4Render(app,2,z,3600,mode);for(int block:{64,128,1024}){auto b=m4Render(app,2,z,block,mode);if(a.events!=b.events||a.states!=b.states){std::cerr<<"partition app="<<app<<" z="<<z<<" mode="<<mode<<" block="<<block<<"\n";
    for(size_t n=0;n<std::min(a.events.size(),b.events.size());++n)if(a.events[n]!=b.events[n]){auto show=[](auto e){auto [t,k,c,p,v,o]=e;std::cerr<<t<<","<<k<<","<<c<<","<<p<<","<<v<<","<<o<<"\n";};show(a.events[n]);show(b.events[n]);break;}}
    CHECK(a.events==b.events&&a.states==b.states);}
  }
  for(int manual:{1,2}){auto controlled=m4Render(app,2,0,512,1,false,manual);CHECK(!controlled.events.empty());}
  auto repeated=m4Render(app,2,0,512,1,true);auto same=m4Render(app,2,0,512,1,true);CHECK(repeated.events==same.events);
 }
 std::cout<<"M4 actual natural field routes, twelve keys, reverse/jump, Z0/50/100, blocks, stop/seek/loop-shaped jumps, deterministic physical ledger and no allocation passed\n";return 0;
}
