#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <fstream>
#include <iomanip>
using namespace stromscore;
namespace stromscore {struct ExecutionTestAccess {
 static void state(Generator& g,const Settings& s,double q,std::ostream& out){const auto saved=g.cur;g.cur=&s;auto p=g.locate(musicaltime::fromQuarters(q));const auto c=g.chordFor(p,kFlaeche,s);out<<std::setprecision(9)<<q<<','<<static_cast<int>(g.W().id)<<','<<p.chordIdx<<','<<c.root<<','<<c.type<<','<<c.bass<<','<<g.wendungTime.value<<','<<g.chordBase<<','<<g.musicalMorph.active;
 for(const auto& u:g.layerUses)out<<','<<(u.source?u.source->id:0)<<','<<u.origin.value;
 for(int o:{OutMelody,OutCounter})out<<','<<g.voice(o).motif.material(g.motifCatalog).vocabularyId;
 out<<'\n';g.cur=saved;}
};}
int main(int argc,char** argv){CHECK(argc==7);int profile=std::stoi(argv[1]),path=std::stoi(argv[2]),seed=std::stoi(argv[3]),mode=std::stoi(argv[4]),bars=std::stoi(argv[5]);std::string prefix=argv[6];Settings s;selectStyle(s,static_cast<composition::ProfileId>(profile));s.x=.3f;s.y=.1f;s.z=0;s.key=2;s.seed=seed;s.automaticDevelopment=true;s.change=ChangeBeat;s.melody=true;s.motif=s.melodyMotif=true;
 if(mode==1){s.policy.layers.count=0;s.melody=false;s.motif=false;}if(mode==2)s.harmonyLock=true;if(mode==3)s.musicalMorphing=false;
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();std::ofstream events(prefix+"-events.csv"),state(prefix+"-state.csv");events<<"q,type,out,channel,note,velocity,source,harmony\n";state<<"q,harmony,slot,root,type,bass,origin,base,morph";for(int o=0;o<9;++o)state<<",source"<<o<<",origin"<<o;state<<",HM,GS\n";
 int ledger[16][128]{};auto collect=[&](int64_t sample){for(int i=0;i<out->size;++i){const auto& e=out->events[i];events<<std::setprecision(12)<<double(sample+e.offset)/28800.<<','<<int(e.type)<<','<<int(e.out)<<','<<int(e.channel)<<','<<int(e.note)<<','<<int(e.velocity)<<','<<e.diagnosticSource<<','<<e.diagnosticHarmony<<'\n';if(e.type)continue;int& n=ledger[e.channel-1][e.note];if(e.velocity){CHECK(!n);n=1;}else{CHECK(n);n=0;}}};
 const int64_t total=int64_t(bars)*4*28800;for(int64_t at=0;at<total;){int n=static_cast<int>(std::min<int64_t>({512,total-at,7200-at%7200}));const double q=double(at)/28800.;float t=std::fmod(q,128)/128;t=t<.5f?2*t:2-2*t;
 if(path==1){s.x=.05f+.3f*t;s.y=.03f+.17f*t;}else if(path==2){s.x=.05f+.9f*t;s.y=.1f+.7f*t;}else if(path==3){s.x=std::fmod(q,32)<16?.1f:.8f;s.y=std::fmod(q,32)<16?.08f:.65f;}else if(path==4){s.x=.8f;s.y=.65f;}else if(path==5){s.x=.1f;s.y=.03f;}else if(path==6){s.x=.5f;s.y=.4f;s.z=.6f;}else if(path==7){s.x=.05f+.9f*t;s.y=.4f;}else if(path==8){s.x=.2f;s.y=.03f+.9f*t;}else if(path==9){s.x=.8f;s.y=.65f;s.z=1.f;}
 out->clear();{NoAllocations guard;g->process({true,q,100,48000},s,n,*out);}CHECK(!out->overflow);collect(at);if(at%7200==0)ExecutionTestAccess::state(*g,s,q,state);at+=n;}
 out->clear();g->process({false,double(bars)*4,100,48000},s,64,*out);collect(total);for(auto& channel:ledger)for(int note:channel)CHECK(!note);std::cout<<prefix<<" complete, balanced\n";
}
