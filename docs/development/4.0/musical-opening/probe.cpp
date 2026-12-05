// Offline, production Generator. Only friend visibility is added by ExecutionFixtures.py.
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
 static bool pedal(WendungId id){return Generator::williamsPedalSource(id);}
 static uint64_t harmony(const Wendung& w,const Settings& s){return Generator::developmentHarmonyContent(w,s);}
 static uint64_t recipe(Generator& g,const Wendung& w,const Settings& s){return g.developmentArrangementContent(w,s,harmony(w,s));}
 static int initial(Generator& g,const Settings& s){return g.developmentPick(s,0);}
 static void state(Generator& g,const Settings& s,int sample){
  if(!g.hasWendung())return;const auto* saved=g.cur;g.cur=&s;const auto p=g.locate(fromQuarters(sample/28800.)-Tick{1});int candidates[kMaxWendungen];const int n=Generator::candidates(s,candidates,kMaxWendungen);
  std::cout<<"S,"<<sample<<','<<s.x<<','<<s.y<<','<<s.z<<','<<int(g.W().id)<<','<<g.curChord<<','<<g.curRoot<<','<<g.curType<<','<<g.chordMask<<','<<false<<','<<g.wendungTime.value<<','<<g.chordBase<<','<<p.chordStartTime.value<<','<<p.chordEndTime.value<<','<<n<<','<<Generator::weight(g.W(),s)/std::max(1.e-30f,Generator::bestWeight(s))<<','<<Generator::keepRatio(s);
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
static void grid(){
 std::map<std::tuple<int,int,int>,int> origins;
 auto g=std::make_unique<Generator>();std::vector<int> points;for(int i=0;i<=35;++i)points.push_back(i);for(int i=40;i<=100;i+=5)points.push_back(i);
 std::cout<<"style,x,y,z,candidates,distinct_harmonies,distinct_recipes,first_masks,best_fit,distance,ratio,dominant,dominant_fraction,initial_unique,stationary_probability,candidate_weights,draws,origin_retained,origin_retained_outside_pool,origin_same_initial\n";
 for(int style=0;style<8;++style){auto s=setup(style,0,0,0);for(int iz:{0,25,50,75,100})for(int iy:points)for(int ix:points){s.x=ix/100.f;s.y=iy/100.f;s.z=iz/100.f;int options[kMaxWendungen];const int n=Generator::candidates(s,options,kMaxWendungen);std::set<uint64_t> harmonies,recipes;std::set<unsigned> first;std::map<int,int> draws;std::ostringstream weights,frequencies;
  for(int j=0;j<n;++j){const auto& w=wendungAt(s.genre,options[j],s.profile);harmonies.insert(ExecutionTestAccess::harmony(w,s));recipes.insert(ExecutionTestAccess::recipe(*g,w,s));first.insert(mask(w.ch[0]));weights<<int(w.id)<<':'<<Generator::weight(w,s)*harmonicPreference(s.profile,w.id)<<';';}
  int stationary=0,retained=0,retainedOutside=0,sameOrigin=0;for(int seed=0;seed<32;++seed){s.seed=seed;auto key=std::make_tuple(style,iz,seed);if(!origins.count(key)){auto origin=s;origin.x=origin.y=0;origins[key]=ExecutionTestAccess::initial(*g,origin);}const auto& origin=wendungAt(s.genre,origins[key],s.profile);const float relative=Generator::weight(origin,s)/std::max(1.e-30f,Generator::bestWeight(s));retained+=relative>=s.policy.material.movementRetention;retainedOutside+=relative>=s.policy.material.movementRetention&&relative<Generator::keepRatio(s);const int index=ExecutionTestAccess::initial(*g,s);const auto& w=wendungAt(s.genre,index,s.profile);++draws[int(w.id)];sameOrigin+=int(w.id)==int(origin.id);std::set<unsigned> m;for(int j=0;j<w.n;++j)m.insert(mask(w.ch[j]));stationary+=m.size()==1;}
  auto best=std::max_element(draws.begin(),draws.end(),[](auto a,auto b){return a.second<b.second;});for(auto d:draws)frequencies<<d.first<<':'<<d.second<<';';const auto fit=Generator::bestWeight(s);
  std::cout<<style<<','<<s.x<<','<<s.y<<','<<s.z<<','<<n<<','<<harmonies.size()<<','<<recipes.size()<<','<<first.size()<<','<<fit<<','<<std::sqrt(std::max(0.f,-.05f*std::log(std::max(fit,1.e-30f))))<<','<<Generator::keepRatio(s)<<','<<best->first<<','<<best->second/32.f<<','<<draws.size()<<','<<stationary/32.f<<','<<quote(weights.str())<<','<<quote(frequencies.str())<<','<<retained/32.f<<','<<retainedOutside/32.f<<','<<sameOrigin/32.f<<'\n';
 }}
}
struct Point {float x,y;};
static Point point(int scenario,double q,int bars,float x,float y,double leg){
 const double start=8,span=std::max(1.,bars*2.-8),f=std::clamp((q-start)/span,0.,1.);
 if(scenario==0||scenario==16)return{x,y};if(scenario==14)return q<8?Point{0,0}:Point{x,y};if(scenario==1)return{float(.2*f),0};if(scenario==2)return{0,float(.2*f)};if(scenario==3)return{float(.2*f),float(.2*f)};
 if(scenario==5)return{float(f),.08f};if(scenario==6)return{float(f),.18f};if(scenario==7)return{.08f,float(f)};if(scenario==11)return{float(f),.3f};
 float low=.02f,high=.30f;if(scenario==8){low=.4f;high=.68f;}if(scenario==9){low=.7f;high=.98f;}if(scenario==10)high=.18f;
 const double phase=std::fmod(std::max(0.,q-start)/leg,4.);int side=int(phase);const float amount=float(phase-side);const Point corners[]={{low,low},{high,low},{high,high},{low,high},{low,low}};
 return{corners[side].x+(corners[side+1].x-corners[side].x)*amount,corners[side].y+(corners[side+1].y-corners[side].y)*amount};
}
static CustomIdentity captureForAudit(Settings s){
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();for(int at=0;at<16*28800;at+=7200){out->clear();g->process({true,at/28800.,100,48000},s,7200,*out);}return g->captureCustomIdentity(s);
}
static int render(int argc,char** argv){
 if(argc<11)return 2;const int profile=std::atoi(argv[2]),seed=std::atoi(argv[3]),scenario=std::atoi(argv[4]),grid=std::atoi(argv[5]);const float z=std::atof(argv[6]);const int bars=std::atoi(argv[7]),variant=std::atoi(argv[8]);const float x=std::atof(argv[9]),y=std::atof(argv[10]);const int block=argc>11?std::atoi(argv[11]):7200;const double leg=argc>12?std::atof(argv[12]):16.;const bool cc=argc>13&&std::atoi(argv[13]);
 auto s=setup(profile,seed,z,grid);s.dynamics=cc;s.ccRange=true;for(int k=0;k<2;++k)for(int ch=0;ch<16;++ch){s.ccLo[k][ch]=60;s.ccHi[k][ch]=127;}
 if(variant==2||variant==3)s.policy.material.movementRetention=1.f;
 if(variant==4)s.policy.material.continuityWeight=1.f;
 const int custom=argc>14?std::atoi(argv[14]):-1;
 if(custom>=0){s.x=x;s.y=y;auto f=captureForAudit(s);if(!f.valid())return 6;s.customField=true;s.favorite=f;s.customUnrest=custom/100.f;std::cout<<"F,"<<int(f.harmony.source)<<','<<f.id<<','<<f.heard<<'\n';}
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();const int total=bars*115200;
 for(int at=0;at<total;){const int control=scenario?3600:7200;const int n=std::min({block,total-at,control-at%control});auto p=point(scenario,(at/control*control)/28800.,bars,x,y,leg);s.x=p.x;s.y=p.y;if(scenario==16)s.z=std::clamp(float(((at/control*control)/28800.-8)/std::max(1.,bars*2.-8)),0.f,1.f);
  out->clear();g->process({true,at/28800.,100,48000},s,n,*out);if(out->overflow)return 4;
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
static void contracts(){
 std::cout<<"style,id,source,held_slots,independent_bass_pedal,upper_pedal,upper_component,evolution,sequence_pedal,williams_pedal\n";
 for(int style=0;style<8;++style){const auto s=setup(style,0,0,0);for(int i=0;i<wendungCount(s.genre,s.profile);++i){const auto& w=wendungAt(s.genre,i,s.profile);const auto* h=findHarmonyTemplate(w.id);int held=0;bool pedal=false,high=false,upper=false,stages=false,seq=false;
  if(h)for(int j=0;j<h->count;++j)held+=h->voicings[j].heldCount>0;
  for(int j=0;j<s.policy.layers.harmonyCount;++j){const auto& b=s.policy.layers.harmonies[j];if(b.harmonyId==int(w.id)){pedal|=b.pedal>=0;high|=b.highPedal>=0;upper|=b.upperRoot>=0;stages|=b.stages>0;}}
  for(int j=0;j<s.policy.sequences.harmonyCount;++j){const auto& b=s.policy.sequences.harmonies[j];if(b.id==int(w.id))seq|=b.independentPedal;}
  const bool wp=style==3&&s.policy.pedal.enabled&&ExecutionTestAccess::pedal(w.id);
  if(held||pedal||high||upper||stages||seq||wp)std::cout<<style<<','<<int(w.id)<<','<<quote(h?h->sourceRef:"")<<','<<held<<','<<pedal<<','<<high<<','<<upper<<','<<stages<<','<<seq<<','<<wp<<'\n';
 }}
}
int main(int argc,char** argv){std::cout<<std::setprecision(9);if(argc<2)return 2;const std::string mode=argv[1];if(mode=="contracts"){contracts();return 0;}if(mode=="catalog"){catalog();return 0;}if(mode=="grid"){grid();return 0;}return render(argc,argv);}
