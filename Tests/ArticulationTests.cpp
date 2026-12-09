#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <tuple>
#include <vector>
#include <iostream>
using namespace stromscore;
using Row=std::tuple<int64_t,int,int,int,int,int>;
static std::vector<Row> run(Settings s,int block,int quarters=32,bool changes=false,bool toggle=false,int rate=48000){
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();std::vector<Row> rows;int held[2][16][128]{};
 auto collect=[&](int64_t sample){for(int i=0;i<out->size;++i){const auto& e=out->events[i];rows.emplace_back(sample+e.offset,e.type,e.channel,e.note,e.velocity,e.out);if(e.type==1)continue;
  auto& v=held[e.type==2][e.channel-1][e.note];if(e.velocity){CHECK(v==0);v=1;}else{CHECK(v==1);v=0;}
  if(e.type==2){CHECK(e.note<=3);CHECK(e.out>=OutHorns&&e.out<=OutLowBrass);}}
 };
 const int spq=rate/2;int64_t total=int64_t(quarters)*spq;
 for(int64_t at=0;at<total;){int n=std::min<int64_t>({block,total-at,spq-at%spq});const int q=int(at/spq);
  if(toggle)for(auto& c:s.articulations){c.automatic=at>=132000&&at<468000;for(int i=0;i<articulation::count;++i)c.keys[i]=i;}
  if(changes){s.x=float(q%8)/7;s.y=1-s.x;s.mute[kHorns]=q>=8&&q<10;s.channel[OutHorns]=q>=16?15:12;s.octave[kHorns]=q>=12&&q<18?1:0;s.rangeOn[8]=q>=20&&q<22;s.rangeLo[8]=70;s.rangeHi[8]=75;}
  const double pos=double(at)/spq-(changes&&q>=24?16:0);
  out->clear();{NoAllocations guard;g->process({true,pos,120,double(rate)},s,n,*out);}CHECK(!out->overflow);collect(at);at+=n;
 }
 out->clear();g->process({false,double(quarters),120,double(rate)},s,64,*out);collect(total);
 for(auto& d:held)for(auto& ch:d)for(int n:ch)CHECK(n==0);return rows;
}
int main(){using namespace articulation;Config c;CHECK(c.keys[Long]==-1);for(int i=0;i<count;++i)c.keys[i]=i;CHECK(c.keys[Long]==0&&c.valid());EventList events;State state;state.configure(c,12,true,ready,0,OutHorns,events);
 state.select(Long,Long,0,0,120,false,0,OutHorns,events);CHECK(events.size==1&&events.events[0].note==0&&events.events[0].type==2);
 state.select(Long,Long,0,0,120,true,0,OutHorns,events);CHECK(events.size==1);
 state.select(Marcato,Long,.5,.5,120,true,0,OutHorns,events);CHECK(events.size==3&&events.events[1].velocity==0&&events.events[2].note==2);
 state.clear(0,OutHorns,events);CHECK(events.events[3].velocity==0);
 c.leadMs=20;state.configure(c,12,true,ready,0,OutHorns,events);state.select(Tenuto,Long,1,1,120,false,0,OutHorns,events);CHECK(state.sent==Long&&state.status==late);
 state.select(Tenuto,Long,1.96,2,120,true,0,OutHorns,events);CHECK(state.sent==Tenuto);
 c.preservesHeld=false;state.configure(c,12,true,ready,0,OutHorns,events);state.select(Long,Long,2,2,120,false,0,OutHorns,events);state.select(Staccatissimo,Long,2.96,3,120,true,0,OutHorns,events);CHECK(state.sent==Long&&state.status==heldConflict);
 int keys=0;for(const auto& score:colours::brassScores){if(score.harmonicRelative||score.leadCondition>0)continue;const auto* h=findHarmonyTemplate(static_cast<WendungId>(score.harmony));CHECK(h);
  Settings s;selectStyle(s,static_cast<composition::ProfileId>(score.profile));s.scene=false;s.key=0;s.seed=23;s.x=h->x;s.y=h->y;s.z=h->z;s.colours=true;for(bool& e:s.colourEnabled)e=true;for(int l=kHorns;l<=kLowBrass;++l)s.solo[l]=true;
  for(int r=8;r<=10;++r){s.rangeOn[r]=true;s.rangeLo[r]=12;s.rangeHi[r]=115;}
  s.harmonyLock=true;s.lockedHarmony.valid=true;s.lockedHarmony.profile=s.profile;s.lockedHarmony.source=h->id;s.lockedHarmony.count=h->count;for(int i=0;i<h->count;++i)s.lockedHarmony.chords[i]=h->chords[i];
  const auto off=run(s,128,16);auto edited=s;for(auto& a:edited.articulations){a.leadMs=23;a.keys={{80,81,82,83,84,85,86}};}CHECK(run(edited,64,16)==off);
  for(auto& a:s.articulations){a.automatic=true;for(int i=0;i<count;++i)a.keys[i]=i;}
  for(int lead:{0,10,50})for(float swing:{0.f,.27f}){for(auto& a:s.articulations)a.leadMs=lead;s.swing=swing;
   auto a=run(s,64,16);CHECK(a==run(s,511,16));if(swing==0){auto music=a;music.erase(std::remove_if(music.begin(),music.end(),[](auto& r){return std::get<1>(r)==2;}),music.end());CHECK(music==off);}for(auto& r:a)keys+=std::get<1>(r)==2&&std::get<4>(r)>0;}
  for(auto& c:s.articulations){c.preservesHeld=false;c.leadMs=50;}run(s,64,8);for(auto& c:s.articulations)c.preservesHeld=true;CHECK(run(s,64,8,false,false,44100)==run(s,511,8,false,false,44100));
  for(int key=1;key<12;++key){s.key=key;run(s,128,8);}s.key=0;run(s,64,32,true);
 }
 for(int profile:{0,1,2,3,4,5,6,7,8,9,11}){Settings s;selectStyle(s,static_cast<composition::ProfileId>(profile));s.scene=false;s.key=2;s.seed=23;s.x=.17f;s.y=.335f;s.colours=true;s.automaticDevelopment=true;for(bool& e:s.colourEnabled)e=true;
  const auto baseline=run(s,64,32);auto changed=run(s,64,32,false,true);changed.erase(std::remove_if(changed.begin(),changed.end(),[](auto& r){return std::get<1>(r)==2;}),changed.end());CHECK(changed==baseline);}
 CHECK(keys>100);std::cout<<"Articulation: actual prepared contexts, 12 keys, lead 0/10/50, swing, blocks, transport, coherent claims; "<<keys<<" technical attacks\n";
}
