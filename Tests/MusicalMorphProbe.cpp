// Same input driver for the frozen reference and current real Generator.
// No forced material, patched planner or source-index assignment.
#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <iomanip>
using namespace stromscore;
static void point(Settings& s,int route,double q){
 const auto triangle=[](double q){const auto f=std::fmod(std::max(0.,q-8),64.)/32.;return float(f<=1?f:2-f);};
 float t=route%10==0?std::clamp(float((q-8)/56),0.f,1.f):route%10==1?triangle(q):route%10==2?(q<8.375?0.f:q<20.375?1.f:q<32.375?0.f:1.f):0.f;
 if(route/10==69){s.x=.5f;s.y=.85f-.75f*std::clamp(float((q-8)/16),0.f,1.f);s.z=0;return;}
 if(route/10>=22){
  static constexpr int pairs[][3]={{4,50056,50004},{4,50009,50051},{4,50004,50005},{4,50009,50010},{4,50016,50019},{4,50016,50022},{4,50023,50057},{5,60001,60003},{5,60017,60018},{5,60018,60023},{5,60006,60033},{5,60023,60026},{5,61034,61028},{5,60027,60040},{5,61032,61036},{5,60017,61001},{0,1003,1001},{0,1004,1009},{0,1009,1017},{0,1034,1033},{0,1033,1047},{0,1039,1048},{3,40041,40012},{3,40034,40042},{3,40010,40002},{3,40001,40033},{3,40003,40004},{3,40011,40014},{7,2024,2025},{7,2002,2003},{7,2003,2010},{7,2014,2015},{7,2016,2026},{7,2018,2020},{6,90001,90006},{6,90067,90065},{6,90040,90042},{6,90021,90018},{6,90051,90068},{6,90023,90008},{2,70051,70053},{2,70064,70009},{2,70010,70038},{2,70053,70060},{2,70076,70057},{2,70046,70035},{2,70013,70016}};
  const int pair=route/10-22;if(pair>=int(std::size(pairs)))return;const auto profile=composition::ProfileId(pairs[pair][0]);
  const auto genre=profile==composition::ProfileId::popRock80s?GenrePopRock:GenreScore;
  const auto& a=wendungAt(genre,wendungIndex(genre,static_cast<WendungId>(pairs[pair][1]),profile),profile);
  const auto& b=wendungAt(genre,wendungIndex(genre,static_cast<WendungId>(pairs[pair][2]),profile),profile);
  s.x=a.x+(b.x-a.x)*t;s.y=a.y+(b.y-a.y)*t;s.z=a.z+(b.z-a.z)*t;return;
 }
 if(route/10>=9){
  static constexpr int pairs[][2]={{30010,30036},{30003,30004},{30004,30042},{30004,30006},{30003,30011},{30018,30013},{30013,30014},{30019,30020},{1003,30041},{30027,30046},{30044,30045},{30007,30034},{30029,30030}};
  const int pair=route/10-9;if(pair>=int(std::size(pairs)))return;const auto profile=composition::ProfileId::johnBarry;
  const auto& a=wendungAt(GenreScore,wendungIndex(GenreScore,static_cast<WendungId>(pairs[pair][0]),profile),profile);
  const auto& b=wendungAt(GenreScore,wendungIndex(GenreScore,static_cast<WendungId>(pairs[pair][1]),profile),profile);
  s.x=a.x+(b.x-a.x)*t;s.y=a.y+(b.y-a.y)*t;s.z=a.z+(b.z-a.z)*t;return;
 }
 switch(route/10){
 case 0:s.x=.08f+.16f*t;s.y=.03f+.07f*t;s.z=.20f-.02f*t;break;
 case 1:s.x=.24f+.11f*t;s.y=.10f+.35f*t;s.z=.18f+.12f*t;break;
 case 2:s.x=.10f+.14f*t;s.y=.25f+.03f*t;s.z=.20f-.08f*t;break;
 case 3:s.x=.20f*t;s.y=.20f*t;s.z=0;break;
 case 4:s.x=t<.5f?.16f:.9f;s.y=t<.5f?.065f:.85f;s.z=t<.5f?.19f:.9f;break;
 case 5:s.x=.35f*t;s.y=0;s.z=0;break;
 case 6:s.x=0;s.y=.35f*t;s.z=0;break;
 case 7:s.x=s.y=.35f*t;s.z=0;break;
 case 8:s.x=.8f+.2f*t;s.y=.7f+.3f*t;s.z=1;break;
 }
}
int main(int argc,char** argv){if(argc<10)return 2;NoDenormals noDenormals;
 int profile=std::atoi(argv[1]),route=std::atoi(argv[2]),key=std::atoi(argv[4]),block=std::atoi(argv[5]),grid=std::atoi(argv[6]),seed=std::atoi(argv[8]),fg=std::atoi(argv[9]);float z=std::atof(argv[3]),swing=std::atof(argv[7]);
 int pattern=argc>10?std::atoi(argv[10]):BassAuto,follow=argc>11?std::atoi(argv[11]):1,transport=argc>12?std::atoi(argv[12]):0;
 Settings s;selectStyle(s,composition::ProfileId(profile));s.automaticDevelopment=true;s.seed=seed;s.key=key;s.density=1;s.change=grid;s.swing=swing;
 s.melody=fg!=0;s.motif=s.melodyMotif=true;s.mute[kGegenstimme]=!fg;s.dynamics=true;s.ccRange=true;s.bassPattern=pattern;s.follow[kBass]=follow!=0;
 for(int k=0;k<2;++k)for(int c=0;c<16;++c){s.ccLo[k][c]=60;s.ccHi[k][c]=127;}
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();int ledger[16][128]{};
 auto emit=[&](int at){CHECK(!out->overflow);for(int i=0;i<out->size;++i){const auto e=out->events[i];std::cout<<"E,"<<at+e.offset<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';
#ifdef STROMSCORE_DIAGNOSTIC_EVENTS
  if(!e.type&&e.velocity)std::cout<<"D,"<<at+e.offset<<','<<int(e.out)<<','<<e.diagnosticHarmony<<','<<e.diagnosticSource<<'\n';
#endif
  if(e.type)continue;int& n=ledger[e.channel-1][e.note];if(e.velocity){CHECK(!n);n=1;}else{CHECK(n);n=0;}}};
 const int total=128*28800;
 for(int at=0;at<total;){int size=std::min({block,total-at,3600-at%3600});double q=at/28800.;point(s,route,std::floor(q*8)/8.);if(z>=0)s.z=z;
  if(transport){if(q>=40&&q<48)q-=24;if(q>=64&&q<72)q-=48;}
  out->clear();{NoAllocations guard;g->process({true,q,100,48000},s,size,*out);}emit(at);
  if(transport&&at==total/2){out->clear();g->process({false,q+size/28800.,100,48000},s,64,*out);emit(at+size);}
  at+=size;
 }
 out->clear();g->process({false,128,100,48000},s,64,*out);emit(total);for(auto& channel:ledger)for(int n:channel)CHECK(!n);
}
