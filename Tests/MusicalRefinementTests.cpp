#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <vector>
#include <tuple>
#include <set>
#include <iostream>
using namespace stromscore;
using namespace stromscore::musicaltime;
namespace stromscore {struct ExecutionTestAccess {
 static void sharedRissKey(){Settings s;s.key=2;s.colours=false;auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();g->process({true,0,100,48000},s,64,*out);g->allNotesOff(*out,0);out->clear();g->cur=&s;g->forceOn=true;g->beginDispatch(0);g->nowTime={};
  g->colourEmission=true;g->noteOn(OutPadShort,86,105,Tick{240},0,*out);g->colourEmission=false;g->noteOn(OutPadShort,86,78,Tick{720},0,*out);CHECK(out->size==1&&out->events[0].velocity==105);int claims=0;for(int n=0;n<g->numActive;++n)claims+=g->active[n].out==OutPadShort;CHECK(claims==2);
  out->clear();g->releaseAt(.25,0,*out);CHECK(out->size==0);g->releaseAt(.75,0,*out);CHECK(out->size==1&&out->events[0].velocity==0);g->cur=nullptr;
 }
 static colours::PianoPlan piano(const Generator& g){return g.pianoColour;}
};}
struct NoteRow {int64_t sample;int output,note,velocity;};
static Settings auditSettings(int profile,float x,float y,float z){Settings s;selectStyle(s,static_cast<composition::ProfileId>(profile));s.key=2;s.seed=23;s.x=x;s.y=y;s.z=z;s.automaticDevelopment=true;s.inertia=true;s.scene=false;s.melody=s.melodyMotif=s.motif=true;s.dynamics=true;s.ccRange=true;s.stichFixed=true;s.colours=true;for(auto& b:s.colourEnabled)b=true;for(int k=0;k<2;++k)for(int c=0;c<16;++c){s.ccLo[k][c]=60;s.ccHi[k][c]=127;}for(auto& c:s.articulations){c.automatic=true;for(int n=0;n<7;++n)c.keys[n]=n;}return s;}
static std::vector<NoteRow> run(Settings s,int quarters=8,int block=256,int path=0){auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();std::vector<NoteRow> rows;int ledger[16][128]{};
 auto add=[&](int64_t at){CHECK(!out->overflow);for(int i=0;i<out->size;++i){const auto& e=out->events[i];if(e.type)continue;int& n=ledger[e.channel-1][e.note];if(e.velocity){CHECK(!n);n=1;}else{CHECK(n);n=0;}rows.push_back({at+e.offset,e.out,e.note,e.velocity});}};
 int64_t total=int64_t(quarters)*28800;for(int64_t at=0;at<total;){int n=std::min<int64_t>({block,total-at,28800-at%28800});const double q=at/28800.;const float u=float(q/quarters),triangle=1-std::abs(2*u-1);
  if(path==5){s.x=.02f+.96f*triangle;s.y=.35f;}if(path==6){s.x=.35f;s.y=.02f+.96f*triangle;}if(path==8){const float pts[][2]={{0,0},{.9f,.9f},{.1f,.8f},{.8f,.1f},{.2f,.2f},{.95f,.95f},{.5f,.5f},{0,0}};const int k=int(q/4)%8;s.x=pts[k][0];s.y=pts[k][1];}out->clear();{NoAllocations guard;g->process({true,at/28800.,100,48000},s,n,*out);}add(at);at+=n;}
 out->clear();g->process({false,double(quarters),100,48000},s,64,*out);add(total);for(auto& c:ledger)for(int n:c)CHECK(!n);return rows;
}
static void rissLong(){auto notes=run(auditSettings(1,.2f,.2f,1));int attacks=0,immediate=0,riss=0;for(auto r:notes){if(r.sample==0&&r.output==OutPadLong){attacks+=r.velocity>0;immediate+=r.velocity==0;}if(r.sample==0&&r.output==OutPadShort&&r.velocity>0)++riss;}CHECK(attacks>=3&&riss==3);CHECK(immediate==0);ExecutionTestAccess::sharedRissKey();std::cout<<"A01 independent RISS preserves the already valid long Barry chord\n";}
static void rissGate(){auto notes=run(auditSettings(0,.8f,.6f,1));int attacks=0;for(auto r:notes)if(r.sample==57600&&r.output==OutPadShort&&r.velocity>0&&(r.note==86||r.note==87||r.note==99)){CHECK(r.velocity==(r.note==99?97:105));++attacks;int64_t end=-1;for(auto off:notes)if(off.sample>=r.sample&&off.output==r.output&&off.note==r.note&&off.velocity==0){end=off.sample;break;}CHECK(end==64800);}CHECK(attacks==3);std::cout<<"A02 complete RISS pitches/relative velocities/240-tick gates at simultaneous ordinary chord attack\n";}
static void handovers(){
 struct Case {int profile,path;float z;int quarters;};
 for(auto c:{Case{0,8,.5f,128},Case{1,8,0,256},Case{5,5,0,256},Case{8,2,.5f,32},Case{11,6,.5f,256}}){
  auto rows=run(auditSettings(c.profile,.5f,.5f,c.z),c.quarters,256,c.path);int64_t starts[13][128];for(auto& r:starts)for(auto& v:r)v=-1;
  for(auto r:rows)if(r.output==OutBassLong||r.output==OutArp||r.output==OutCounter||r.output==OutMelody){auto& at=starts[r.output][r.note];if(r.velocity)at=r.sample;else{CHECK(at>=0);CHECK(r.sample>at);at=-1;}}
 }
 std::cout<<"A03 actual role/context/destination preparation: no phantom LB/AR/GS/HM attacks in five reproductions\n";
}
static void hands(){using namespace colours;
 PianoCell cell;cell.family=3;PianoPlan p;p.cell=&cell;p.count=4;
 p.notes[0]={{},{1920},36,80,1};p.notes[1]={{},{1920},48,80,0};p.notes[2]={{},{1920},60,80,0};p.notes[3]={{},{1920},67,80,0};
 const auto before=p.notes;assignPianoHands(p);CHECK(p.hands.status==HandStatus::redistributed&&p.hands.moved==1&&p.hands.assigned[1]==1);CHECK(p.hands.widest[0]==7&&p.hands.widest[1]==12);
 for(int n=0;n<p.count;++n)CHECK(p.notes[n].pitch==before[n].pitch&&p.notes[n].at==before[n].at&&p.notes[n].end==before[n].end&&p.notes[n].hand==before[n].hand);
 p={};cell.family=8;p.cell=&cell;p.count=7;int pitches[]={38,50,62,69,75,78,84};for(int n=0;n<7;++n)p.notes[n]={{},{3840},pitches[n],96,n<2?1:0};assignPianoHands(p);CHECK(p.hands.status==HandStatus::wideVirtualGesture&&p.hands.widest[0]==22&&p.hands.wideOnsets==1);CHECK(p.hands.moved==0);
 cell.family=3;assignPianoHands(p);CHECK(p.hands.status==HandStatus::reviewRequired);p.count=1;assignPianoHands(p);CHECK(p.hands.status==HandStatus::withinGuideline);
 // The actual natural runtime resolves the documented D7b9 gesture before hand assessment.
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();auto settings=auditSettings(0,.5f,.5f,.5f);bool actual=false;
 for(int64_t at=0;at<65*28800;){const int n=int(std::min<int64_t>({256,65*28800-at,28800-at%28800}));out->clear();g->process({true,at/28800.,100,48000},settings,n,*out);if(at==64*28800){const auto plan=ExecutionTestAccess::piano(*g);CHECK(plan.cell&&plan.cell->id==11);CHECK(plan.hands.status==HandStatus::wideVirtualGesture&&plan.hands.widest[0]==22);actual=true;}at+=n;}CHECK(actual);
 std::cout<<"B01 resolved hands: pure redistribution, overlapping holds, unchanged source bass duties, unresolved virtual wide grip retained\n";
}
static void brassExpression(){
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();auto s=auditSettings(0,.5f,.5f,.5f);std::set<int> horn1,horn11;int longNotes=0;
 for(int64_t at=0;at<128*28800;at+=256){const int n=int(std::min<int64_t>(256,128*28800-at));out->clear();{NoAllocations guard;g->process({true,at/28800.,100,48000},s,n,*out);}
  for(int i=0;i<out->size;++i){const auto& e=out->events[i];if(e.out==OutHorns){if(e.type==1){if(e.note==1)horn1.insert(e.velocity);if(e.note==11)horn11.insert(e.velocity);}else if(!e.type&&e.velocity)++longNotes;}}
 }
 CHECK(longNotes>0&&horn1.size()>3&&horn11.size()>3);std::cout<<"B02 actual sustained horn CC1/CC11 phrasing: "<<horn1.size()<<" / "<<horn11.size()<<" distinct values, unchanged written attacks\n";
}
int main(int argc,char** argv){const std::string mode=argc>1?argv[1]:"all";if(mode=="all"||mode=="riss-long")rissLong();if(mode=="all"||mode=="riss-gate")rissGate();if(mode=="all"||mode=="handovers")handovers();if(mode=="all"||mode=="hands")hands();if(mode=="all"||mode=="brass-expression")brassExpression();}
