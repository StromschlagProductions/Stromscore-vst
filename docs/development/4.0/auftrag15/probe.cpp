// Read-only research harness over the unchanged production Generator.
// ExecutionFixtures.py adds only friend visibility to a temporary header copy.
#include "ScoreEngine.h"
#include <memory>
#include <iostream>
#include <fstream>
#include <sstream>
#include <iomanip>
#include <cstdlib>
#include <vector>
using namespace stromscore;
namespace stromscore {
struct ExecutionTestAccess {
 static void units(const Generator& g,std::ostream& f,long long sample){
  if(!g.previousSettings||!g.hasWendung())return;
  auto copy=std::make_unique<Generator>(g);copy->cur=&*copy->previousSettings;
  const auto at=execution::floorTime(sample/28800.);
  for(int output:{OutPadShort,OutBassShort,OutArp,OutCounter,OutMelody,OutTupfer,OutStich}){
   const auto& heard=copy->realization[output].lastAttack;
   const auto unit=copy->densityUse(output,at,*copy->previousSettings,heard.use).unit;
   const bool entered=heard.use.executionEpoch==copy->observationEpoch&&heard.at>=unit.begin&&unit.begin<at&&unit.end>at;
   f<<sample<<','<<output<<','<<heard.at.value<<','<<unit.begin.value<<','<<unit.end.value<<','<<entered<<'\n';
  }
 }
 static void state(const Generator& g,std::ostream& f,long long sample){
  f<<sample<<','<<int(g.lastProfile)<<','<<(g.hasWendung()?int(g.W().id):-1)<<','<<g.curChord<<','<<g.curRoot<<','<<g.curType<<','<<g.activeFavorite.id<<','<<(g.favoriteSwitchAt?g.favoriteSwitchAt->value:-1)<<','<<g.still<<','<<g.numActive;
  for(int i=0;i<3;++i)f<<','<<(g.sequences[i].source?g.sequences[i].source->id:0)<<','<<g.sequences[i].origin.value<<','<<(g.sequences[i].source?g.sequences[i].source->cycle().value:0);
  f<<','<<g.bassHandover.plan.pending<<','<<g.bassHandover.plan.requested.value<<','<<g.bassHandover.plan.at.value<<','<<g.layerGroup;
  for(int o=0;o<9;++o){const auto& a=g.realization[o].lastAttack;f<<','<<int(a.use.material.kind)<<','<<int(a.use.material.id)<<','<<g.expressionGestures[o].referenceId()<<','<<g.expressionGestures[o].generation();}
  for(int o:{OutCounter,OutMelody}){const auto& v=g.voice(o);f<<','<<v.motif.material(g.motifCatalog).identity<<','<<(v.recurrence.plan.active?v.recurrence.plan.end.value:0)<<','<<v.recurrence.started;}f<<'\n';
 }
 static void claims(const Generator& g,std::ostream& f,long long sample){
  for(int i=0;i<g.numActive;++i){const auto& a=g.active[i];f<<sample<<','<<int(a.out)<<','<<int(a.channel)<<','<<int(a.note)<<','<<a.endTime.value<<','<<int(a.timing)<<','<<a.pedalOwner<<','<<a.layerOwner<<','<<a.layerAnchor<<'\n';}
 }
};}
struct Spec{int style;float x,y,z;};
static Spec A(int c){switch(c){case 18:return {1,.3f,.4f,.25f};case 0:return {0,.30f,.50f,.20f};case 1:return {0,.12f,.88f,.65f};case 2:return {5,.15f,.25f,.2f};case 3:return {3,.65f,.32f,.2f};case 4:return {7,.3f,.45f,.35f};case 5:return {4,.25f,.45f,.25f};case 6:return {1,.3f,.4f,.25f};case 7:return {3,.65f,.32f,.2f};case 8:return {0,.25f,.35f,.2f};case 9:return {3,.6f,.95f,.8f};case 10:return {4,.25f,.45f,.25f};case 14:return {6,.35f,.35f,.2f};case 15:return {1,.3f,.4f,.2f};case 16:return {2,.2f,.35f,.2f};default:return {0,.4f,.7f,.4f};}}
static Spec B(int c){switch(c){case 18:return {5,.15f,.85f,.8f};case 0:return {0,.34f,.54f,.22f};case 1:return {0,.88f,.24f,.2f};case 2:return {5,.15f,.88f,.85f};case 3:return {3,.65f,.88f,.7f};case 4:return {7,.7f,.85f,.65f};case 5:return {4,.75f,.30f,.15f};case 6:return {2,.15f,.82f,.82f};case 7:return {6,.65f,.88f,.65f};case 8:return {5,.15f,.85f,.8f};case 9:return {0,.75f,.22f,.1f};case 10:return A(10);case 14:return {6,.65f,.9f,.8f};case 15:return {1,.3f,.9f,.9f};case 16:return {2,.4f,.85f,.85f};default:return {2,.15f,.82f,.82f};}}
static Settings setting(Spec p){Settings s;selectStyle(s,static_cast<composition::ProfileId>(p.style));s.x=p.x;s.y=p.y;s.z=p.z;s.scene=false;s.sceneBars=0;s.automaticDevelopment=true;s.seed=0;s.melody=false;s.dynamics=true;return s;}
static composition::CustomIdentity record(Spec p){
 auto g=std::make_unique<Generator>();g->reset();auto s=setting(p);Transport t;t.playing=true;t.bpm=100;t.sampleRate=48000;EventList out;
 for(int at=0;at<16*115200;at+=480){t.ppq=at/28800.;out.clear();g->process(t,s,480,out);}auto f=g->captureCustomIdentity(s);if(!f.valid()){std::cerr<<"No actually played material "<<p.style<<'\n';std::exit(2);}return f;
}
int main(int argc,char** argv){
 if(argc<4)return 2;const int c=std::atoi(argv[1]),grid=std::atoi(argv[2]);const std::string prefix=argv[3];
 const int block=argc>4?std::atoi(argv[4]):480;const float swing=argc>5?float(std::atof(argv[5])):0;const bool melody=argc>6&&std::atoi(argv[6]);
 const bool custom=(c>=6&&c<=13)||c==17||c==18;auto s=setting(A(c));s.change=grid;s.swing=swing;s.melody=melody;
 auto first=custom?record(A(c)):composition::CustomIdentity{};auto second=custom?record(B(c)):composition::CustomIdentity{};auto third=c==17?record(Spec{3,.65f,.32f,.2f}):composition::CustomIdentity{};
 if(custom){s.customField=true;s.favorite=first;s.x=.2f;s.y=c==17?.2f:.5f;s.z=.25f;}
 if(c==12)s.harmonyLock=true;
 auto g=std::make_unique<Generator>();g->reset();Transport t;t.playing=true;t.bpm=100;t.sampleRate=48000;EventList out;
 std::ofstream events(prefix+"-events.csv"),states(prefix+"-states.csv"),claims(prefix+"-claims.csv"),requests(prefix+"-requests.csv"),material(prefix+"-material.csv"),units(prefix+"-units.csv");
 units<<"sample,output,last_attack_tick,unit_begin_tick,unit_end_tick,qualifies_for_wait\n";
 events<<"sample,type,channel,note,value,output\n";states<<"sample,profile,harmony,chord,root,chord_type,custom_id,pending_tick,still,active";
 for(int i=0;i<3;++i)states<<",seq"<<i<<",origin"<<i<<",cycle"<<i;states<<",bass_pending,bass_requested,bass_at,layer_group";
 for(int o=0;o<9;++o)states<<",kind"<<o<<",material"<<o<<",expr"<<o<<",generation"<<o;states<<",gs_motif,gs_end,gs_started,hm_motif,hm_end,hm_started\n";
 claims<<"sample,output,channel,note,end_tick,timing,pedal,layer,anchor\n";requests<<"sample,index,x,y,z,custom_id\n";
 material<<"index,id,profile,x,y,z,harmony,slots,heard\n";
 if(custom)for(int i=0;i<(c==17?3:2);++i){const auto& f=i==2?third:i?second:first;material<<i<<','<<f.id<<','<<int(f.idea.profile)<<','<<f.x<<','<<f.y<<','<<f.z<<','<<int(f.harmony.source)<<','<<f.harmony.count<<','<<f.heard<<'\n';}
 // Request is 1.5 quarter notes after bar 4 (zero-based), not a grid boundary.
 std::vector<std::pair<int,int>> changes{{273600,1}};
 if(c==11)changes={{273600,1},{288000,0},{302400,1},{316800,0},{374400,1}};
 if(c==17)changes={{273600,1},{288000,2},{302400,0},{316800,1},{374400,2}};
 if(c==13)changes={{273600,1},{288000,0},{302400,1},{316800,0}};
 for(auto& step:changes)step.first+=argc>7?std::atoi(argv[7]):230400;
 int next=0;const int total=24*115200;std::string previousState;
 for(int at=0;at<total;){
  if(next<int(changes.size())&&at==changes[next].first){const int index=changes[next++].second;const auto spec=index?B(c):A(c);
   if(custom){s.favorite=index==2?third:index?second:first;s.x=index==2?.5f:index?.8f:.2f;s.y=c==17?(index==2?.8f:.2f):.5f;}else{const auto rest=s;s=setting(spec);s.change=grid;s.swing=swing;s.melody=melody;s.harmonyLock=rest.harmonyLock;}
   requests<<at<<','<<index<<','<<s.x<<','<<s.y<<','<<s.z<<','<<s.favorite.id<<'\n';ExecutionTestAccess::claims(*g,claims,at);ExecutionTestAccess::units(*g,units,at);
  }
  int n=std::min(block,total-at);n=std::min(n,28800-at%28800);if(next<int(changes.size()))n=std::min(n,changes[next].first-at);
  ExecutionTestAccess::claims(*g,claims,at);t.ppq=at/28800.;out.clear();g->process(t,s,n,out);
  for(int i=0;i<out.size;++i){const auto& e=out.events[i];events<<at+e.offset<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}
  std::ostringstream row;ExecutionTestAccess::state(*g,row,0);if(row.str()!=previousState){previousState=row.str();ExecutionTestAccess::state(*g,states,at);}
  at+=n;
 }
 t.playing=false;out.clear();g->process(t,s,block,out);for(int i=0;i<out.size;++i){const auto& e=out.events[i];events<<total+e.offset<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}
 for(auto* file:{&events,&states,&claims,&requests,&material,&units}){file->flush();if(!*file)return 3;}
}
