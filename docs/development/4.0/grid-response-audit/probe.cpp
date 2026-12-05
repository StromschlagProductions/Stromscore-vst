// Analysis only: actual V9 production Generator; no musical overrides.
#include <iostream>
#include <iomanip>
#include <memory>
#include <cstdlib>
#include "ScoreEngine.h"
using namespace stromscore;using namespace stromscore::composition;using namespace stromscore::musicaltime;
namespace stromscore {struct ExecutionTestAccess {
 static void state(Generator& g,const Settings& s,int sample){
  if(!g.hasWendung())return;const auto* saved=g.cur;g.cur=&s;const auto p=g.locate(fromQuarters(sample/28800.)-Tick{1});
  const auto* cached=g.authoredRhythmCache.source;int stable=8;for(int i=0;i<g.W().n;++i)stable=std::gcd(stable,g.W().ch[i].bars);
  if(g.wendungTime%(sixteenth*g.meter.len)!=Tick{})stable=0;
  const auto* fresh=barry::chooseRhythm(s.x,s.y,s.z,s.meterNum,s.meterDen,stable);
  std::cout<<"S,"<<sample<<','<<s.x<<','<<s.y<<','<<s.z<<','<<int(g.W().id)<<','<<g.curChord<<','<<g.curRoot<<','<<g.curType<<','<<g.chordMask<<','<<g.wendungTime.value<<','<<g.chordBase<<','<<p.chordStartTime.value<<','<<p.chordEndTime.value<<','<<g.choosePad(s)<<','<<g.rawBassPattern(s,p.phrase)<<','<<g.chooseArp(s,p.phrase)<<','<<g.arpeggioPeriod(s,p.phrase).value<<','<<(cached?cached->id:0)<<','<<(fresh?fresh->id:0)<<','<<g.planKey<<','<<g.layerGroup;
  for(bool on:g.on)std::cout<<','<<on;std::cout<<'\n';g.cur=saved;
 }
 static void grid(int style){Settings s;selectStyle(s,static_cast<ProfileId>(style));s.automaticDevelopment=true;s.seed=23;s.key=2;s.z=0;Generator g;
  for(int yi=0;yi<=20;++yi)for(int xi=0;xi<=20;++xi){s.x=xi/100.f;s.y=yi/100.f;
   int ids[kMaxWendungen];int n=Generator::candidates(s,ids,kMaxWendungen);
   std::cout<<"Q,"<<xi<<','<<yi<<','<<Generator::keepRatio(s)<<','<<n;
   for(int i=0;i<n;++i){const auto& w=wendungAt(s.genre,ids[i],s.profile);std::cout<<','<<int(w.id)<<':'<<Generator::weight(w,s)/Generator::bestWeight(s)<<':'<<harmonicPreference(s.profile,w.id)<<':'<<w.n<<':'<<int(wendungAt(s.genre,g.developmentPick(s,0),s.profile).id);}
   std::cout<<'\n';}
 }
};}
static void point(int sc,double q,float& x,float& y){x=y=0;if(!sc)return;
 if(sc==11||sc==12){x=y=(sc==11?.2f:.35f)*std::clamp(float((q-8)/120),0.f,1.f);return;}
 if(sc==1){x=y=.2f*std::clamp(float((q-8)/56),0.f,1.f);return;}
 if(sc==2){x=y=q>=8&&(int((q-8)/8)%2==0)?.2f:0.f;return;}
 if(sc==8){const float f=float(std::fmod(std::max(0.,q-8),64.)/32.);x=y=.2f*(f<1?f:2-f);return;}
 if(q<8)return;
 x=y=sc==4?.1f:sc==5?.05f:.2f;if(sc==6)y=0;if(sc==7)x=0;
 if(sc==9){x=.45f;y=.15f;}if(sc==10){x=.8f;y=.8f;}
}
int main(int argc,char** argv){std::cout<<std::setprecision(9);if(argc<2)return 2;
 if(std::string(argv[1])=="grid"){ExecutionTestAccess::grid(std::atoi(argv[2]));return 0;}
 int style=std::atoi(argv[1]),seed=std::atoi(argv[2]),sc=std::atoi(argv[3]),bars=std::atoi(argv[4]),grid=std::atoi(argv[5]);float z=std::atof(argv[6]);int block=argc>7?std::atoi(argv[7]):3600;
 Settings s;selectStyle(s,static_cast<ProfileId>(style));s.key=2;s.seed=seed;s.automaticDevelopment=true;s.scene=false;s.sceneBars=0;s.drive=false;s.harmonyLock=false;s.density=1;s.melody=true;s.motif=s.melodyMotif=true;s.legato=s.melodyLegato=true;s.inertia=true;s.stichFixed=true;s.z=z;s.change=grid;s.dynamics=true;s.ccRange=true;
 for(int k=0;k<2;++k)for(int ch=0;ch<16;++ch){s.ccLo[k][ch]=60;s.ccHi[k][ch]=127;}
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();int total=bars*115200;
 for(int at=0;at<total;){int n=std::min({block,total-at,3600-at%3600});point(sc,(at/3600*3600)/28800.,s.x,s.y);out->clear();g->process({true,at/28800.,100,48000},s,n,*out);if(out->overflow)return 4;
  for(int i=0;i<out->size;++i){const auto& e=out->events[i];std::cout<<"E,"<<at+e.offset<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}
#ifndef RESPONSE_AUDIT_PLAIN
  if((at+n)%7200==0||at+n==total)ExecutionTestAccess::state(*g,s,at+n);
#endif
 at+=n;}
 out->clear();g->process({false,bars*4.,100,48000},s,480,*out);
 for(int i=0;i<out->size;++i){const auto& e=out->events[i];std::cout<<"E,"<<total+e.offset<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}
}
