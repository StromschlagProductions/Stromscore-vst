#include "ScoreEngine.h"
#include <iostream>
#include <memory>
#include <iomanip>
#include <map>
using namespace stromscore;using namespace stromscore::composition;using namespace stromscore::musicaltime;
namespace stromscore {struct ExecutionTestAccess{
 static int nextType(const Generator& g){return g.curNextType;}
 static void clearNextType(Generator& g){g.curNextType=Min;}
 static void snapshot(Generator& g,const Settings& input,double q,const std::string& tag,int ons,int offs,uint64_t hash){
  auto s=g.customPlanningSettings(input);auto old=g.cur;g.cur=&s;
  int id=g.hasWendung()?int(g.W().id):0;int slot=-1,root=-1,type=-1;Tick start{},end{};
  if(g.hasWendung()){auto p=g.locate(fromQuarters(q));slot=p.chordIdx;start=p.chordStartTime;end=p.chordEndTime;auto c=g.chordFor(p,kFlaeche,s);root=c.root;type=c.type;}
  int entries=0,complete=0;for(auto& x:g.harmonicEntries)entries+=x.target>=0;for(auto& v:g.voices)complete+=v.motif.material(g.motifCatalog).complete;
  std::cout<<tag<<','<<int(input.profile)<<','<<q<<','<<id<<','<<slot<<','<<root<<','<<type<<','<<g.wendungTime.value<<','<<g.chordBase<<','<<g.sceneTime.value<<','<<g.phraseIndex<<','<<g.running<<','<<g.numActive<<','<<g.locked.valid<<','<<g.interpretation.valid<<','<<g.interpretationNeedsEntry<<','<<entries<<','<<complete<<','<<g.sequenceLast[0]<<','<<start.value<<','<<end.value<<','<<ons<<','<<offs<<','<<hash<<'\n';g.cur=old;
 }
};}
struct Run {std::unique_ptr<Generator> g=std::make_unique<Generator>();Settings s;double q=0;int ons=0,offs=0;uint64_t hash=1469598103934665603ull;std::map<std::pair<int,int>,int> live;bool broken=false;
 Run(int style=0){selectStyle(s,static_cast<ProfileId>(style));s.automaticDevelopment=true;s.inertia=true;s.seed=7;s.key=2;s.x=.5;s.y=.8;s.z=.3;s.scene=false;s.sceneBars=0;s.drive=false;s.density=1;s.melody=true;s.motif=s.melodyMotif=true;s.change=ChangeBeat;s.dynamics=true;}
 void block(bool play,int n=480){EventList e;g->process({play,q,100.,48000.},s,n,e);if(e.overflow)throw 1;for(int i=0;i<e.size;++i){auto& a=e.events[i];for(auto v:{int(a.offset),int(a.type),int(a.channel),int(a.note),int(a.velocity),int(a.out)}){hash^=uint32_t(v);hash*=1099511628211ull;}if(!a.type){if(a.velocity){++ons;if(++live[{a.channel,a.note}]!=1)broken=true;}else{++offs;if(--live[{a.channel,a.note}]!=0)broken=true;}}}if(play)q+=n/28800.;}
 void play(double a,double b){q=a;int n=int(std::llround((b-a)*28800.));while(n>0){int k=std::min(n,480);block(true,k);n-=k;}}
 void snap(const std::string& tag){ExecutionTestAccess::snapshot(*g,s,q,tag,ons,offs,hash);ons=offs=0;hash=1469598103934665603ull;}
 void stop(){block(false);for(auto a:live)if(a.second)broken=true;}
};
int main(){std::cout<<std::setprecision(12)<<"case,style,ppq,id,slot,root,type,wendung_tick,chord_base,scene_tick,phrase,running,claims,lock,idea,needs_entry,entries,motifs,last_bass,chord_start,chord_end,ons,offs,event_hash\n";
 for(int style=0;style<8;++style){
  for(int mode=0;mode<9;++mode){Run r(style);r.play(0,13.5);if(mode==1)r.s.harmonyLock=true;if(mode==2){r.g->useInterpretationAtStart(r.g->captureInterpretation(r.s));}r.block(true);r.snap("before-"+std::to_string(mode));r.stop();r.snap("stopped-"+std::to_string(mode));
   if(mode==3)r.s.key=7;if(mode==4){r.s.x=.9;r.s.y=.2;r.s.z=1;}if(mode==5)selectStyle(r.s,static_cast<ProfileId>((style+1)%8));
   if(mode==6)r.q=0;if(mode==7)r.q=5.5;if(mode==8)r.q=35.5;
   r.block(false);r.snap("edited-"+std::to_string(mode));double at=r.q;r.play(at,at+.25);r.snap("replayed-"+std::to_string(mode));r.stop();if(r.broken)throw 2;
  }
  Run cold(style);cold.play(13.5,13.75);cold.snap("cold-13.5");cold.stop();if(cold.broken)throw 3;
  Run warm(style);warm.play(0,13.5);warm.play(5.5,5.75);warm.snap("warm-back-5.5");warm.play(35.5,35.75);warm.snap("warm-forward-35.5");warm.stop();if(warm.broken)throw 4;
 }
 for(int style=0;style<8;++style)for(int mode=0;mode<3;++mode){
  Run original(style);for(int bar=0;bar<7;++bar){original.s.x=(bar%2)? .9f:.1f;original.s.z=(bar%3)*.4f;original.play(bar*4.,(bar+1)*4.);}original.play(28.,29.5);
  if(mode==1)original.s.harmonyLock=true;
  if(mode==2)original.g->useInterpretationAtStart(original.g->captureInterpretation(original.s));
  original.block(true);original.snap("motion-before-"+std::to_string(mode));const double last=original.q;
  Run continuous(style);continuous.s=original.s;*continuous.g=*original.g;continuous.play(last,last+.25);continuous.snap("motion-continuous-"+std::to_string(mode));continuous.stop();if(continuous.broken){} // clone already owns prior claims; not an ownership test.
  original.stop();original.snap("motion-stop-"+std::to_string(mode));
  for(double at:{last,13.5,0.}){Run r(style);r.s=original.s;*r.g=*original.g;r.play(at,at+.25);r.snap("motion-restart-"+std::to_string(mode)+"-"+std::to_string(at));r.stop();if(r.broken)throw 7;}
 }
 // An explicit user chord sequence makes the slot placement independently checkable.
 for(bool lock:{false,true}){Run r;r.s.custom=true;for(auto& c:r.s.customChords)c.bars=0;int roots[]={2,5,9,7};for(int i=0;i<4;++i)r.s.customChords[i]={roots[i],Min,1};r.s.harmonyLock=lock;r.play(5.5,5.75);r.snap("own-cold-5.5");r.stop();r.q=0;r.block(false);r.play(0,.25);r.snap("own-return-zero");r.stop();if(r.broken)throw 5;}
 return 0;
}
