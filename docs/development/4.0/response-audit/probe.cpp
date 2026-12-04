// Offline actual Generator output; only friend visibility is added to snapshots.
#include "AuditFeatures.h"
#include "ScoreEngine.h"
#include <iostream>
#include <sstream>
#include <iomanip>
#include <memory>
#include <cstdlib>
using namespace stromscore;
namespace stromscore {struct ExecutionTestAccess {
 static void state(const Generator& g,const Settings& s,int at){
  if(!g.hasWendung())return;
  int candidates[kMaxWendungen];const int n=Generator::candidates(s,candidates,kMaxWendungen);
  const auto& w=g.W();
  std::cout<<"S,"<<at<<','<<int(s.profile)<<','<<s.x<<','<<s.y<<','<<s.z<<','<<int(w.id)<<','<<g.curChord<<','<<g.curRoot<<','<<g.curType<<','<<g.chordMask<<','<<n<<','<<Generator::weight(w,s)/std::max(1.e-30f,Generator::bestWeight(s))<<','<<Generator::keepRatio(s)<<','<<g.still;
  for(int o:{OutCounter,OutMelody}){const auto& v=g.voice(o);const auto& m=v.motif.material(g.motifCatalog);
   std::cout<<','<<m.identity<<','<<m.count<<','<<v.recurrence.plan.active<<','<<v.recurrence.plan.begin.value<<','<<v.recurrence.plan.end.value;}
  std::cout<<",\"";for(int i=0;i<w.n;++i){const auto& c=w.ch[i];std::cout<<c.root<<':'<<c.type<<':'<<c.bass<<':'<<c.bars<<';';}std::cout<<"\"\n";
#ifdef AUDIT_CLOCK_DETAIL
  std::cout<<"H,"<<at<<','<<g.wendungTime.value<<','<<g.chordBase<<'\n';
#endif
#ifdef AUDIT_MOTIF_DETAIL
  static uint64_t last[2]{};int slot=0;
  for(int o:{OutCounter,OutMelody}){const auto& v=g.voice(o);const auto& m=v.motif.material(g.motifCatalog);
   if(m.complete&&last[slot]!=m.identity){last[slot]=m.identity;
    std::cout<<"M,"<<at<<','<<o<<','<<m.identity<<','<<m.vocabularyId<<','<<m.origin<<','<<m.count<<','<<m.cycleLength.value<<",\"";
    for(int i=0;i<m.count;++i)std::cout<<m.notes[i].interval<<':'<<m.notes[i].at.value<<':'<<m.notes[i].length.value<<';';std::cout<<"\"\n";
   }++slot;
  }
#endif
 }
};}
static void style(Settings& s,int value){
#if AUDIT_STYLE
 selectStyle(s,static_cast<composition::ProfileId>(value));
#else
 s.profile=static_cast<composition::ProfileId>(value==7?0:value);s.genre=value==7?GenrePopRock:GenreScore;s.policy=*composition::policyForProfile(s.profile);
#endif
}
struct Point{float x,y,z;};
static Point point(int scenario,double q){
 const bool changed=q>=17.5;
 switch(scenario){
 case 1:return changed?Point{.39f,.75f,.37f}:Point{.35f,.72f,.35f};
 case 2:return changed?Point{.55f,.75f,.55f}:Point{.25f,.45f,.25f};
 case 3:return changed?Point{.88f,.92f,.9f}:Point{.12f,.3f,.15f};
 case 4:return changed?Point{.12f,.92f,.9f}:Point{.85f,.3f,.15f};
 case 5:case 6:{
  const double step=scenario==5?16:4,phase=std::fmod(std::max(0.,q-16.)/step,4.);const int i=int(phase);const float f=float(phase-i);
  const Point corners[]={{.1f,.25f,.2f},{.1f,.9f,.8f},{.9f,.9f,.8f},{.9f,.25f,.2f},{.1f,.25f,.2f}};
  return {corners[i].x+(corners[i+1].x-corners[i].x)*f,corners[i].y+(corners[i+1].y-corners[i].y)*f,corners[i].z+(corners[i+1].z-corners[i].z)*f};}
 case 7:return q<17.5||int((q-17.5)/2)%2==0?Point{.12f,.92f,.85f}:Point{.88f,.92f,.2f};
 case 9:return {.4f,.95f,.95f};
 case 10:return {.5f,.15f,.15f};
 case 11:{const double phase=std::fmod(std::max(0.,q-17.5)/4.,2.);return {float(.1+.8*(phase<=1?phase:2-phase)),.8f,.5f};}
 default:return {.35f,.72f,.35f};
 }
}
int main(int argc,char** argv){
 if(argc<7)return 2;const int initial=std::atoi(argv[1]),seed=std::atoi(argv[2]),rawScenario=std::atoi(argv[3]),scenario=rawScenario%100,grid=std::atoi(argv[4]),mode=std::atoi(argv[5]),bars=std::atoi(argv[6]);const bool control=rawScenario>=100;
 Settings s;style(s,initial);s.key=2;s.seed=seed;s.variation=1;s.variety=.5f;s.change=grid;s.scene=false;s.sceneBars=0;s.drive=false;s.melody=mode!=5;s.motif=s.melodyMotif=true;s.dynamics=false;s.inertia=true;
 if(argc>7)s.dynamics=std::atoi(argv[7])!=0;
#if AUDIT_AUTO
 s.automaticDevelopment=mode!=1;
#endif
#if AUDIT_DEVELOPMENT
 if(mode==2)s.policy.material.movementRetention=1.f;
 if(mode==3)s.policy.material.continuityWeight=1.f;
 if(mode==4)s.policy.material.leastReuseWeight=1.f;
#endif
 auto g=std::make_unique<Generator>();g->reset();auto out=std::make_unique<EventList>();std::string previous;int lastStyle=initial;
 const int block=480;
 for(int at=0;at<bars*115200;at+=block){
  const double q=at/28800.;const auto p=point(scenario,control?0:q);s.x=p.x;s.y=p.y;s.z=p.z;
  const int selected=!control&&scenario==8&&q>=17.5?((int((q-17.5)/32)%2==0)?(initial==1?3:1):initial):initial;
  if(selected!=lastStyle){style(s,selected);lastStyle=selected;}
  out->clear();g->process({true,q,100,48000},s,block,*out);if(out->overflow)return 3;
  for(int i=0;i<out->size;++i){const auto& e=out->events[i];std::cout<<"E,"<<at+e.offset<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}
  // Quarter resolution plus exact request at q17.5; emitted events remain sample-exact.
  if(at%7200==0)ExecutionTestAccess::state(*g,s,at);
 }
 out->clear();g->process({false,bars*4.,100,48000},s,block,*out);
 for(int i=0;i<out->size;++i){const auto& e=out->events[i];std::cout<<"E,"<<bars*115200+e.offset<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}
 std::cout.flush();return std::cout?0:4;
}
