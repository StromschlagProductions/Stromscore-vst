#define main earlierMorphRegressionMain
#include "BarryMorphTests.cpp"
#undef main
static Result m3Render(int from,int to,int mode=0,int block=512,int key=2,float z=0,int grid=0,bool moving=true,bool manualArp=false){
 auto s=setting();s.inertia=true;s.key=key;s.z=z;s.change=grid;
 const auto profile=ProfileId::johnBarry;
 const auto& a=wendungAt(GenreScore,wendungIndex(GenreScore,static_cast<WendungId>(from),profile),profile);
 const auto& b=wendungAt(GenreScore,wendungIndex(GenreScore,static_cast<WendungId>(to),profile),profile);
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();Result r;int ledger[16][128]{};
 auto collect=[&](int at){CHECK(!out->overflow);for(int i=0;i<out->size;++i){auto e=out->events[i];r.events.emplace_back(at+e.offset,e.type,e.channel,e.note,e.velocity,e.out);if(e.type)continue;int& n=ledger[e.channel-1][e.note];if(e.velocity){CHECK(!n);n=1;}else{CHECK(n);n=0;}}};
 for(int at=0;at<128*28800;){int size=std::min({block,128*28800-at,3600-at%3600});double q=at/28800.;float t=std::clamp(float((q-8)/56),0.f,1.f);
  if(mode==1){float u=float(std::fmod(std::max(0.,q-8),64.)/32.);t=u<=1?u:2-u;}
  if(mode==2)t=q<8.375?0.f:q<20.375?1.f:q<32.375?0.f:1.f;
  if(!moving)t=0;
  if(manualArp&&q>=8){s.arpFigure=ArpUp;s.arpRate=RateQuarter;}
  s.x=a.x+(b.x-a.x)*t;s.y=a.y+(b.y-a.y)*t;out->clear();{NoAllocations guard;g->process({true,q,100,48000},s,size,*out);}collect(at);
  if((at+size)%28800==0){auto [id,ch,type,region,cell]=ExecutionTestAccess::state(*g);r.states.emplace_back((at+size)/28800,id,ch,type,region,ExecutionTestAccess::stockState(*g)>=0?ExecutionTestAccess::stockState(*g):cell);}
  at+=size;
 }
 out->clear();g->process({false,128,100,48000},s,64,*out);collect(128*28800);for(auto& channel:ledger)for(int n:channel)CHECK(!n);return r;
}
int main(int argc,char** argv){NoDenormals noDenormals;
 if(argc==2&&std::string(argv[1])=="map"){auto s=setting();auto g=std::make_unique<Generator>();std::cout<<"x,y,z,application,t\n";
  for(float z:{0.f,.5f,1.f})for(int y=0;y<=100;++y)for(int x=0;x<=100;++x){s.x=x/100.f;s.y=y/100.f;s.z=z;float t=0;std::cout<<s.x<<','<<s.y<<','<<s.z<<','<<ExecutionTestAccess::region(*g,s,t)<<','<<t<<'\n';}return 0;}

 // A closing colour is applied to its actual final field, never to the opening.
 for(int key=0;key<12;++key)for(float t:{.1f,.9f}){auto s=setting();s.key=key;s.x=.1f+.25f*t;s.y=.25f+.05f*t;s.z=0;
  auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();bool closing=false;
  for(int at=0;at<32*28800;at+=3600){out->clear();g->process({true,at/28800.,100,48000},s,3600,*out);const auto w=ExecutionTestAccess::projection(*g);
   CHECK(w.n==3&&w.ch[0].type==Min&&w.ch[1].type==Min&&w.ch[2].type==(t<.5f?Min:Maj));auto [id,ch,type,reg,bass]=ExecutionTestAccess::state(*g);
   if(ch==2){CHECK(type==(t<.5f?Min:Maj));closing=true;}}
  CHECK(closing);
 }
 for(auto pair:{std::pair{30010,30036},{30003,30004},{30004,30042}})for(int mode:{0,1,2})for(float z:{0.f,.5f,1.f}){
  auto a=m3Render(pair.first,pair.second,mode,3600,2,z);
  for(int block:{64,128,512,1024}){auto b=m3Render(pair.first,pair.second,mode,block,2,z);CHECK(a.events==b.events&&a.states==b.states);}
 }
 // New stock interpretations are genuinely reached by normal field gestures,
 // with complete existing rhythms and no instrument loss across the handover.
 for(auto pair:{std::pair{30004,30006},{30003,30011},{30007,30034},{30019,30020},{30018,30013},{30013,30014},{30041,1003},{30027,30045}}){
  for(int key=0;key<12;++key){auto r=m3Render(pair.first,pair.second,0,3600,key,0);bool mid=false,end=false;int bass=0,pad=0;
   for(auto row:r.states){auto [q,id,ch,type,region,st]=row;mid|=region>=7&&st==1;end|=region>=7&&st==2;}
   for(auto e:r.events)if(!std::get<1>(e)&&std::get<4>(e)){bass+=std::get<5>(e)==OutBassShort;pad+=std::get<5>(e)==OutPadShort;}
   CHECK(mid&&end&&bass>0&&pad>0);
  }
  for(float z:{0.f,.5f,1.f})for(int mode:{0,1,2}){auto a=m3Render(pair.first,pair.second,mode,3600,2,z);
   for(int block:{64,128,512,1024}){auto b=m3Render(pair.first,pair.second,mode,block,2,z);CHECK(a.events==b.events&&a.states==b.states);}
  }
 }
 // A manual edit during an active new AUTO texture owns its part, too.
 // Stop the old long carrier only when its requested short destination exists.
 for(bool follow:{false,true}){auto s=setting();s.x=.745f;s.y=.17f;s.z=0;s.inertia=true;
  auto player=std::make_unique<Generator>();auto output=std::make_unique<EventList>();bool bass=false,pad=false;
  for(int at=0;at<16*28800;at+=3600){if(at>=8*28800){s.bassPattern=BassEighth;s.padPattern=PadPulse;s.follow[kBass]=follow;}
   output->clear();player->process({true,at/28800.,100,48000},s,3600,*output);
   for(int i=0;i<output->size;++i){auto e=output->events[i];if(at>=8*28800&&e.velocity&&!e.type){bass|=e.out==OutBassShort;pad|=e.out==OutPadShort;}}
  }CHECK(bass&&pad);
 }
 // A manual ARP edit must not change the already coordinated bass source.
 {auto a=m3Render(30019,30020,0,512,2,0,0,false,false),b=m3Render(30019,30020,0,512,2,0,0,false,true);std::vector<Row> left,right;
  for(auto e:a.events)if(!std::get<1>(e)&&(std::get<5>(e)==OutBassLong||std::get<5>(e)==OutBassShort))left.push_back(e);
  for(auto e:b.events)if(!std::get<1>(e)&&(std::get<5>(e)==OutBassLong||std::get<5>(e)==OutBassShort))right.push_back(e);CHECK(left==right&&!left.empty());
 }
 // The newly declared nearest colour exchange must actually move a third,
 // not merely preserve PCs while octave-displacing the colour by a sixth.
 for(int key=0;key<12;++key){auto r=m3Render(30003,30004,0,3600,key,0);int before=-1,after=-1;long long change=0;
  for(auto e:r.events){auto [at,kind,ch,n,v,o]=e;if(kind||!v||o!=OutPadLong)continue;const int pc=(n-key+120)%12;
   if(at==0&&pc==2)before=n;if(at>0&&pc==11&&after<0){after=n;change=at;}}
  CHECK(before>=0&&after>=0&&std::abs(after-before)<=3);
  for(auto e:r.events){auto [at,kind,ch,n,v,o]=e;if(!kind&&!v&&o==OutPadLong&&at<=change){const int pc=(n-key+120)%12;CHECK(pc!=0&&pc!=4&&pc!=7);}}
 }
 // Manual Bass remains its own part on new colour-only routes (no forced held bass).
 auto s=setting();s.x=.82f;s.y=.185f;s.z=0;s.bassPattern=BassEighth;auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();int shortBass=0;
 for(int at=0;at<8*28800;at+=3600){out->clear();g->process({true,at/28800.,100,48000},s,3600,*out);for(int i=0;i<out->size;++i)shortBass+=out->events[i].out==OutBassShort&&out->events[i].velocity>0&&!out->events[i].type;}
 CHECK(shortBass>=8);
 std::cout<<"M3 colour and AUTO texture fields: twelve keys, suffix-only third, bright ninth/seventh and added #11, reverse/jump, Z0/50/100, blocks, physical ownership and manual Bass passed\n";
 return 0;
}
