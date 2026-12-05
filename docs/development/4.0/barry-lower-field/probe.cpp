// Offline, production Generator. Only friend visibility is added by ExecutionFixtures.py.
namespace stromscore {inline float barryAuditRetention=-1.f;}
#include "ScoreEngine.h"
#include <iostream>
#include <iomanip>
#include <memory>
#include <map>
#include <set>
#include <sstream>
#include <cstdlib>
#include <vector>
#include <tuple>
using namespace stromscore;using namespace stromscore::composition;using namespace stromscore::musicaltime;
static unsigned mask(const Chord& c){unsigned v=0;for(int i=0;i<kShapes[c.type].n;++i)v|=1u<<((c.root+kShapes[c.type].iv[i])%12);return v;}
static std::string quote(const std::string& s){std::string v="\"";for(char c:s){if(c=='\"')v+='\"';v+=c;}return v+'\"';}
static Settings setup(int profile,int seed,float z,int grid){Settings s;selectStyle(s,static_cast<ProfileId>(profile));s.key=2;s.seed=seed;s.automaticDevelopment=true;s.scene=false;s.sceneBars=0;s.drive=false;s.harmonyLock=false;s.density=1;s.melody=true;s.motif=s.melodyMotif=true;s.legato=s.melodyLegato=true;s.inertia=true;s.stichFixed=true;s.z=z;s.change=grid;return s;}
namespace stromscore {struct ExecutionTestAccess {
 static bool singleField(const Generator& g){return g.hasWendung()&&g.W().n==1;}
 static uint64_t harmony(const Wendung& w,const Settings& s){return Generator::developmentHarmonyContent(w,s);}
 static uint64_t recipe(Generator& g,const Wendung& w,const Settings& s){return g.developmentArrangementContent(w,s,harmony(w,s));}
 static int initial(Generator& g,const Settings& s){return g.developmentPick(s,0);}
 static void state(Generator& g,const Settings& s,int sample){
  if(!g.hasWendung())return;const auto* saved=g.cur;g.cur=&s;const auto p=g.locate(fromQuarters(sample/28800.)-Tick{1});int candidates[kMaxWendungen];const int n=Generator::candidates(s,candidates,kMaxWendungen);
  std::cout<<"S,"<<sample<<','<<s.x<<','<<s.y<<','<<s.z<<','<<int(g.W().id)<<','<<g.curChord<<','<<g.curRoot<<','<<g.curType<<','<<g.chordMask<<','<<0<<','<<g.wendungTime.value<<','<<g.chordBase<<','<<p.chordStartTime.value<<','<<p.chordEndTime.value<<','<<n<<','<<Generator::weight(g.W(),s)/std::max(1.e-30f,Generator::bestWeight(s))<<','<<Generator::keepRatio(s);
  for(bool on:g.on)std::cout<<','<<on;std::cout<<'\n';g.cur=saved;
 }
 static bool contextual(Generator& g,const Wendung& w,const Settings& s){return g.contextualEntrance(w,s);}
};}
static void catalog(){auto g=std::make_unique<Generator>();
 std::cout<<"style,id,name,x,y,z,slots,bars,first_bars,distinct_chords,distinct_masks,stationary,contextual,preference,harmony_content,recipe_content,coloration,chords\n";
 for(int style=0;style<8;++style){auto s=setup(style,0,0,0);for(int j=0;j<wendungCount(s.genre,s.profile);++j){const auto& w=wendungAt(s.genre,j,s.profile);std::set<std::tuple<int,int,int>> ch;std::set<unsigned> masks;int bars=0;std::ostringstream content;
  for(int i=0;i<w.n;++i){const auto& c=w.ch[i];ch.emplace(c.root,c.type,c.bass);masks.insert(mask(c));bars+=c.bars;content<<c.root<<':'<<c.type<<':'<<c.bass<<':'<<c.bars<<';';}
  std::cout<<style<<','<<int(w.id)<<','<<quote(w.name)<<','<<w.x<<','<<w.y<<','<<w.z<<','<<w.n<<','<<bars<<','<<w.ch[0].bars<<','<<ch.size()<<','<<masks.size()<<','<<(masks.size()==1)<<','<<ExecutionTestAccess::contextual(*g,w,s)<<','<<harmonicPreference(s.profile,w.id)<<','<<ExecutionTestAccess::harmony(w,s)<<','<<ExecutionTestAccess::recipe(*g,w,s)<<','<<int(w.coloration)<<','<<quote(content.str())<<'\n';
 }}
}
struct Point {float x,y;};
static Point point(int scenario,double q,int bars,float x,float y,double leg){
 const double start=8,span=std::max(1.,bars*2.-8),f=std::clamp((q-start)/span,0.,1.);
 if(scenario==0||scenario==16)return{x,y};if(scenario==14)return q<8?Point{0,0}:Point{x,y};if(scenario==1)return{float(.35*f),0};if(scenario==2)return{0,float(.35*f)};if(scenario==3)return{float(.35*f),float(.35*f)};
 if(scenario==5)return{float(f),.08f};if(scenario==6)return{float(f),.18f};if(scenario==7)return{.08f,float(f)};if(scenario==11)return{float(f),.3f};
 float low=.02f,high=.35f;if(scenario==8){low=.4f;high=.68f;}if(scenario==9){low=.7f;high=.98f;}if(scenario==10)high=.18f;
 const double phase=std::fmod(std::max(0.,q-start)/leg,4.);int side=int(phase);const float amount=float(phase-side);const Point corners[]={{low,low},{high,low},{high,high},{low,high},{low,low}};
 return{corners[side].x+(corners[side+1].x-corners[side].x)*amount,corners[side].y+(corners[side+1].y-corners[side].y)*amount};
}

static void configure(int v){
 if(v==2||v==3||v==4){
 for(auto& w:profileScore1)if(int(w.id)==30010){w.x=0.08f;w.y=0.06f;w.z=0.08f;}
 for(auto& w:profileScore1)if(int(w.id)==30026){w.x=0.22f;w.y=0.16f;w.z=0.12f;}
 for(auto& w:profileScore1)if(int(w.id)==30036){w.x=0.33f;w.y=0.27f;w.z=0.16f;}
 for(auto& w:profileScore1)if(int(w.id)==30030){w.x=0.18f;w.y=0.32f;w.z=0.22f;}
 }
 if(v==1||v==3||v==4){
 for(auto& p:templatePreferences)if(int(p.id)==30001)p.weights[1]=1.2f;
 for(auto& p:templatePreferences)if(int(p.id)==30002)p.weights[1]=1.2f;
 for(auto& p:templatePreferences)if(int(p.id)==30010)p.weights[1]=1.5f;
 for(auto& p:templatePreferences)if(int(p.id)==30026)p.weights[1]=1.3f;
 for(auto& p:templatePreferences)if(int(p.id)==30036)p.weights[1]=1.3f;
 for(auto& p:templatePreferences)if(int(p.id)==30030)p.weights[1]=1.2f;
 }
 if(v>=6){
 for(auto& w:profileScore1)if(int(w.id)==30001){w.x=0.08f;w.y=0.03f;w.z=0.2f;}
 for(auto& w:profileScore1)if(int(w.id)==30002){w.x=0.24f;w.y=0.1f;w.z=0.18f;}
 for(auto& w:profileScore1)if(int(w.id)==30010){w.x=0.1f;w.y=0.25f;w.z=0.2f;}
 for(auto& w:profileScore1)if(int(w.id)==30026){w.x=0.24f;w.y=0.28f;w.z=0.12f;}
 for(auto& w:profileScore1)if(int(w.id)==30036){w.x=0.35f;w.y=0.3f;w.z=0.2f;}
 for(auto& w:profileScore1)if(int(w.id)==30022){w.x=0.32f;w.y=0.12f;w.z=0.15f;}
 }
 if(v>=9){
 for(auto& p:templatePreferences)if(int(p.id)==30001)p.weights[1]=1.0f;
 for(auto& p:templatePreferences)if(int(p.id)==30002)p.weights[1]=1.0f;
 for(auto& p:templatePreferences)if(int(p.id)==30010)p.weights[1]=1.6f;
 for(auto& p:templatePreferences)if(int(p.id)==30026)p.weights[1]=1.3f;
 for(auto& p:templatePreferences)if(int(p.id)==30036)p.weights[1]=1.3f;
 for(auto& p:templatePreferences)if(int(p.id)==30022)p.weights[1]=1.3f;
 }
}
static void applyRetention(Settings& s,int variant,bool started,Point previous,Point p,bool stationary=false){
 barryAuditRetention=-1.f;
 if((variant==4||variant==5||variant==7||variant==8||variant==10||variant==11)&&s.profile==ProfileId::johnBarry&&started){
  if(variant==11&&!stationary)return;
  const float edge=std::max(p.x,p.y);const float local=std::clamp((.5f-edge)/.15f,0.f,1.f);
  barryAuditRetention=.5f+(variant==10?std::max(0.f,Generator::keepRatio(s)-.5f):variant==8?.4f:.3f)*local;
 }
}
static CustomIdentity captureForAudit(Settings s){
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();for(int at=0;at<16*28800;at+=7200){out->clear();g->process({true,at/28800.,100,48000},s,7200,*out);}return g->captureCustomIdentity(s);
}
static int render(int argc,char** argv){
 if(argc<11)return 2;const int profile=std::atoi(argv[2]),seed=std::atoi(argv[3]),scenario=std::atoi(argv[4]),grid=std::atoi(argv[5]);const float z=std::atof(argv[6]);const int bars=std::atoi(argv[7]),variant=std::atoi(argv[8]);const float x=std::atof(argv[9]),y=std::atof(argv[10]);const int block=argc>11?std::atoi(argv[11]):7200;const double leg=argc>12?std::atof(argv[12]):16.;const bool cc=argc>13&&std::atoi(argv[13]);
 auto s=setup(profile,seed,z,grid);s.dynamics=cc;s.ccRange=true;for(int k=0;k<2;++k)for(int ch=0;ch<16;++ch){s.ccLo[k][ch]=60;s.ccHi[k][ch]=127;}



 const int custom=argc>14?std::atoi(argv[14]):-1;
 if(custom>=0){s.x=x;s.y=y;auto f=captureForAudit(s);if(!f.valid())return 6;s.customField=true;s.favorite=f;s.customUnrest=custom/100.f;std::cout<<"F,"<<int(f.harmony.source)<<','<<f.id<<','<<f.heard<<'\n';}
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();const int total=bars*115200;Point previousPoint{};bool moving=false;
 for(int at=0;at<total;){const int control=scenario?3600:7200;const int n=std::min({block,total-at,control-at%control});auto p=point(scenario,(at/control*control)/28800.,bars,x,y,leg);s.x=p.x;s.y=p.y;if(scenario==16)s.z=std::clamp(float(((at/control*control)/28800.-8)/std::max(1.,bars*2.-8)),0.f,1.f);
  if(at%control==0){moving=at>0&&(previousPoint.x!=p.x||previousPoint.y!=p.y);previousPoint=p;}applyRetention(s,variant,moving,previousPoint,p,ExecutionTestAccess::singleField(*g));out->clear();g->process({true,at/28800.,100,48000},s,n,*out);if(out->overflow)return 4;
  for(int i=0;i<out->size;++i){const auto& e=out->events[i];std::cout<<"E,"<<at+e.offset<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}
#ifdef STROMSCORE_FIELD_AUDIT_COUNTS
  for(int i=0;i<out->size;++i){const auto& e=out->events[i];if(e.velocity&&e.type==0&&e.diagnosticSource<0)std::cout<<"D,"<<at+e.offset<<','<<e.diagnosticSource<<','<<int(e.out)<<','<<int(e.note)<<','<<int(e.velocity)<<'\n';}
#endif
  if((at+n)%7200==0||at+n==total)ExecutionTestAccess::state(*g,s,at+n);at+=n;
 }
 out->clear();g->process({false,bars*4.,100,48000},s,480,*out);for(int i=0;i<out->size;++i){const auto& e=out->events[i];std::cout<<"E,"<<total+e.offset<<','<<int(e.type)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<int(e.out)<<'\n';}
#ifdef STROMSCORE_FIELD_AUDIT_COUNTS
 std::cout<<"A";for(auto v:g->auditCounts)std::cout<<','<<v;std::cout<<'\n';
#endif
 return 0;
}

static void localGrid(){auto g=std::make_unique<Generator>();
 std::cout<<"x,y,z,candidates,dominant,dominant_fraction,stationary_fraction,unique_draws,origin_retained,origin_fit,pool_ratio\n";
 for(float z:{0.f,.2f,.5f,.8f,1.f})for(int y=0;y<=35;++y)for(int x=0;x<=35;++x){auto s=setup(1,0,z,0);s.x=x/100.f;s.y=y/100.f;int options[kMaxWendungen];int n=Generator::candidates(s,options,kMaxWendungen);std::map<int,int> draws;int stationary=0,retained=0;float fit=0;
  for(int seed=0;seed<64;++seed){s.seed=seed;auto origin=s;origin.x=origin.y=0;auto ow=wendungAt(s.genre,ExecutionTestAccess::initial(*g,origin),s.profile);fit=Generator::weight(ow,s)/Generator::bestWeight(s);retained+=fit>=.5f;
   const auto& w=wendungAt(s.genre,ExecutionTestAccess::initial(*g,s),s.profile);++draws[int(w.id)];std::set<unsigned> masks;for(int k=0;k<w.n;++k)masks.insert(mask(w.ch[k]));stationary+=masks.size()==1;
  }
  auto best=std::max_element(draws.begin(),draws.end(),[](auto a,auto b){return a.second<b.second;});std::cout<<s.x<<','<<s.y<<','<<z<<','<<n<<','<<best->first<<','<<best->second/64.f<<','<<stationary/64.f<<','<<draws.size()<<','<<retained/64.f<<','<<fit<<','<<Generator::keepRatio(s)<<'\n';
 }
}
int main(int argc,char** argv){std::cout<<std::setprecision(9);if(argc<3)return 2;int v=std::atoi(argv[std::string(argv[1])=="render"?8:2]);configure(v);std::string mode=argv[1];if(mode=="catalog"){catalog();return 0;}if(mode=="grid"){localGrid();return 0;}
 // CLI retained from the existing audit: render style seed scenario grid Z bars variant X Y block leg CC.
 return render(argc,argv);}
