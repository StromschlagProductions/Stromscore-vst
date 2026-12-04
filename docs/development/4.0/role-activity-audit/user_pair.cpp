// Actual automatically selected/captured material; no forced catalog indices.
#include "AuditFeatures.h"
#include "ScoreEngine.h"
#include <iostream>
#include <iomanip>
#include <memory>
#include <cstdlib>
using namespace stromscore;
using namespace stromscore::composition;
using namespace stromscore::musicaltime;
namespace stromscore {struct ExecutionTestAccess {
 static int harmony(const Generator& g){return g.hasWendung()?static_cast<int>(g.W().id):0;}
 static void details(Generator& g,const Settings& input,int sample){
  if(!g.hasWendung())return;auto effective=g.customPlanningSettings(input);const auto* saved=g.cur;g.cur=&effective;
  const auto p=g.locate(g.nowTime);
  std::cout<<"T,"<<sample<<','<<g.nowTime.value<<','<<static_cast<int>(g.W().id)<<','<<p.chordIdx<<','<<g.wendungTime.value<<','<<p.chordStartTime.value<<','<<p.chordEndTime.value<<','<<g.still<<','<<int(effective.profile)<<'\n';
  for(int o=0;o<9;++o){int claims=0,carried=0;Tick maxEnd{};
   for(int i=0;i<g.numActive;++i)if(g.active[i].out==o){++claims;maxEnd=std::max(maxEnd,g.active[i].endTime);}
   const auto& r=g.realization[o];const int slot=o==OutBassShort?0:o==OutArp?1:o==OutCounter?2:-1;
   const auto* sq=slot>=0?&g.sequences[slot]:nullptr;const auto& layer=g.layerUses[o];
   const int v=o==OutCounter?0:o==OutMelody?1:o==OutTupfer?2:-1;
   uint64_t motif=0;bool planned=false,started=false;Tick begin{},end{};
   if(v>=0){const auto& voice=g.voices[v];motif=voice.motif.material(g.motifCatalog).identity;planned=voice.recurrence.plan.active;started=voice.recurrence.started;begin=voice.recurrence.plan.begin;end=voice.recurrence.plan.end;}
   std::cout<<"P,"<<sample<<','<<o<<','<<g.on[kOutputLayer[o]]<<','<<claims<<','<<maxEnd.value
    <<','<<r.attempts<<','<<r.admissions<<','<<r.physicalAttacks<<','<<r.lastAttempt.at.value<<','<<int(r.lastAttempt.result)
    <<','<<r.lastAdmission.at.value<<','<<r.lastAdmission.end.value<<','<<int(g.observedStock[o].material.kind)<<','<<g.observedStock[o].material.id
    <<','<<(sq&&sq->source?sq->source->id:0)<<','<<(sq?sq->origin.value:0)<<','<<(sq&&sq->source?sq->next(g.nowTime).value:-1)
    <<','<<(layer.source?layer.source->id:0)<<','<<layer.origin.value<<','<<(layer.source?layer.next(g.nowTime).value:-1)
    <<','<<g.layerOwns(o,effective)<<','<<g.sequenceOwns(o,effective)<<','<<motif<<','<<planned<<','<<started<<','<<begin.value<<','<<end.value
    <<','<<int(g.observedRhythm[o].material.kind)<<','<<g.observedRhythm[o].material.id<<','<<int(r.lastAdmission.use.material.kind)<<','<<r.lastAdmission.use.material.id<<'\n';
  }g.cur=saved;
 }
};}
static Settings setup(int style,int seed,bool cc){
 Settings s;selectStyle(s,static_cast<ProfileId>(style));s.key=2;s.seed=seed;s.automaticDevelopment=true;
 s.scene=false;s.sceneBars=0;s.melody=true;s.motif=s.melodyMotif=true;s.legato=s.melodyLegato=true;s.inertia=true;
 s.stichFixed=true;
 s.dynamics=cc;s.ccRange=true;for(int k=0;k<2;++k)for(int ch=0;ch<16;++ch){s.ccLo[k][ch]=60;s.ccHi[k][ch]=127;}return s;
}
static CustomIdentity capture(int id,int seed,bool cc,int quarters=8){
 const auto* h=findHarmonyTemplate(static_cast<WendungId>(id));if(!h)std::exit(4);
 const int profile=id>=90000?6:3;
 for(int attempt=0;attempt<256;++attempt){
  auto s=setup(profile,seed+attempt,cc);s.x=h->x;s.y=h->y;s.z=h->z;
  auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();g->process({true,0,100,48000},s,480,*out);
  if(ExecutionTestAccess::harmony(*g)!=id)continue;
  for(int at=480;at<=quarters*28800;at+=480){out->clear();g->process({true,at/28800.,100,48000},s,480,*out);if(out->overflow)std::exit(5);}
  const auto f=g->captureCustomIdentity(s);if(!f.valid()||static_cast<int>(f.harmony.source)!=id)continue;
  std::cout<<"F,"<<id<<','<<f.id<<','<<int(f.idea.profile)<<','<<f.heard<<','<<f.x<<','<<f.y<<','<<f.z<<','<<f.seed
   <<','<<f.idea.pad<<','<<f.idea.bass<<','<<f.idea.arp<<','<<f.idea.sequences[0]<<','<<f.idea.sequences[1]<<','<<f.idea.sequences[2];
  for(auto id:f.rhythms)std::cout<<','<<id;std::cout<<'\n';
  return f;
 }std::cerr<<"No actually played capture for "<<id<<'\n';std::exit(6);
}
int main(int argc,char** argv){
 if(argc<7)return 2;const int scenario=std::atoi(argv[1]),grid=std::atoi(argv[2]),seed=std::atoi(argv[3]);const float z=std::atof(argv[4]);
 const bool cc=std::atoi(argv[5]);const int bars=std::atoi(argv[6]);const bool detail=argc>7&&std::atoi(argv[7]);const int controls=argc>8?std::atoi(argv[8]):0;const int block=argc>10?std::atoi(argv[10]):480;
 std::cout<<std::setprecision(9);
 const int ids[]={90065,40014,90018,90074,40010};std::array<CustomIdentity,5> palette;
 const int count=scenario==2?5:2;for(int i=0;i<count;++i)palette[i]=capture(scenario==8?40014:ids[i],seed,cc,scenario==8&&i?16:8);
 auto s=setup(6,seed,cc);s.customField=true;s.favorite=palette[0];s.change=grid;s.z=z;
 if(controls&1){s.padPattern=PadHeld;s.bassPattern=BassHeld;}
 if(controls&2){s.melody=false;s.mute[kGegenstimme]=true;}
 if(controls&4){s.octave[kBass]=-2;s.rangeOn[kOutputRange[OutBassLong]]=true;s.rangeLo[kOutputRange[OutBassLong]]=24;s.rangeHi[kOutputRange[OutBassLong]]=60;}
#if AUDIT_UNREST
 if(argc>9)s.customUnrest=std::atof(argv[9]);
#endif
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();int previous=-1;
 const int total=bars*115200;
 for(int at=0;at<total;){const int n=std::min({block,total-at,480-at%480});const double q=(at/480*480)/28800.;int index=scenario==7?1:0;float addressX=.1f;
  if(q>=17.5){
   if(scenario==1)index=1;
   if(scenario==2)index=(1+int((q-17.5)/1.))%5;
   if(scenario==3||scenario==4){const double duration=scenario==3?4:16;const double phase=std::fmod((q-17.5)/duration,2.);addressX=float(.1+.8*(phase<=1?phase:2-phase));index=addressX>.5?1:0;}
   if(scenario==5)index=q<49.5?(1+int((q-17.5)/1.))%2:1;
   if(scenario==6)index=q<49.5?(1+int((q-17.5)/1.))%2:0;
   if(scenario==8)index=(1+int((q-17.5)/4.))%2;
  }
  const float positions[5][2]={{.1f,.5f},{.9f,.5f},{.15f,.85f},{.85f,.85f},{.5f,.2f}};
  s.favorite=palette[index];s.x=scenario==3||scenario==4?addressX:positions[index][0];s.y=positions[index][1];
  if(index!=previous){std::cout<<"R,"<<at<<','<<index<<','<<s.favorite.id<<'\n';previous=index;}
  out->clear();g->process({true,at/28800.,100,48000},s,n,*out);if(out->overflow)return 7;
  for(int i=0;i<out->size;++i){const auto& e=out->events[i];std::cout<<"E,"<<at+e.offset<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}
  if(at%7200==0){std::cout<<"C,"<<at<<','<<s.favorite.id<<','<<g->customIdentityInUse()<<','<<(g->customTransitionAt()?g->customTransitionAt()->value:-1)<<'\n';if(detail)ExecutionTestAccess::details(*g,s,at);}
  at+=n;
 }
 out->clear();g->process({false,bars*4.,100,48000},s,480,*out);
 for(int i=0;i<out->size;++i){const auto& e=out->events[i];std::cout<<"E,"<<total+e.offset<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}
}
