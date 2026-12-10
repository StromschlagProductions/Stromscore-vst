// Standalone actual-processor laboratory; never an installable plugin.
#include "PluginProcessor.h"
#include "realtime_probe.h"
#include <sys/resource.h>
#include <fstream>
#include <iomanip>
#include <memory>
#include <cmath>
#include <sstream>
#ifdef AUDIT_INSPECT
struct AuditAccess {
 static juce::var snapshot(StromscoreProcessor& p){
  const auto& g=p.generator;auto* d=new juce::DynamicObject;
  d->setProperty("profile",static_cast<int>(g.lastProfile));d->setProperty("tick",juce::int64(g.nowTime.value));d->setProperty("scene",juce::int64(g.sceneTime.value));d->setProperty("harmony",g.hasWendung()?static_cast<int>(g.W().id):0);d->setProperty("chord",g.curChord);
  d->setProperty("morph",g.musicalMorph.active);d->setProperty("corridor",g.musicalMorph.corridor);d->setProperty("stock",g.musicalMorph.stock);d->setProperty("bass",g.musicalMorph.bass);d->setProperty("customHarmonic",g.musicalMorph.customHarmonicActive);d->setProperty("customRelation",juce::String(g.musicalMorph.customRequest.relation));d->setProperty("customIdentity",juce::String(g.activeFavorite.id));
  juce::Array<juce::var> voices;for(int o:{stromscore::OutCounter,stromscore::OutMelody}){const auto& v=g.voice(o);const auto& m=v.motif.material(g.motifCatalog);auto* a=new juce::DynamicObject;a->setProperty("output",o);a->setProperty("identity",juce::String(m.identity));a->setProperty("vocabulary",int(m.vocabularyId));a->setProperty("count",m.count);a->setProperty("origin",juce::int64(v.motif.originTime.value));a->setProperty("planBegin",juce::int64(v.recurrence.plan.begin.value));a->setProperty("planEnd",juce::int64(v.recurrence.plan.end.value));a->setProperty("note",v.note);voices.add(juce::var(a));}d->setProperty("voices",voices);
  juce::Array<juce::var> sequences;for(const auto& u:g.sequences){auto* a=new juce::DynamicObject;a->setProperty("source",u.source?int(u.source->id):0);a->setProperty("origin",juce::int64(u.origin.value));sequences.add(juce::var(a));}d->setProperty("sequences",sequences);
  d->setProperty("root",g.curRoot);d->setProperty("type",g.curType);d->setProperty("nextType",g.curNextType);
  juce::Array<juce::var> chords;if(g.hasWendung())for(int i=0;i<g.W().n;++i){const auto& c=g.W().ch[i];auto* a=new juce::DynamicObject;a->setProperty("root",c.root);a->setProperty("type",c.type);a->setProperty("bass",c.bass);a->setProperty("bars",c.bars);a->setProperty("barDivisor",c.barDivisor);chords.add(juce::var(a));}d->setProperty("harmonySlots",chords);
  d->setProperty("wendungTime",juce::int64(g.wendungTime.value));d->setProperty("layerGroup",g.layerGroup);
  juce::Array<juce::var> layers;for(const auto& u:g.layerUses){auto* a=new juce::DynamicObject;a->setProperty("source",u.source?int(u.source->id):0);a->setProperty("origin",juce::int64(u.origin.value));a->setProperty("placement",u.placement);a->setProperty("admitted",u.admitted);layers.add(juce::var(a));}d->setProperty("layers",layers);
  juce::Array<juce::var> claims;for(int i=0;i<g.numActive;++i){const auto& n=g.active[size_t(i)];auto* a=new juce::DynamicObject;a->setProperty("output",int(n.out));a->setProperty("pitch",int(n.note));a->setProperty("end",juce::int64(n.endTime.value));a->setProperty("layer",n.layerOwner);a->setProperty("pedal",n.pedalOwner);a->setProperty("materialKind",int(n.material.material.kind));a->setProperty("materialId",int(n.material.material.id));claims.add(juce::var(a));}d->setProperty("claims",claims);
  return juce::var(d);
 }
};
#endif
struct Host:juce::AudioPlayHead {bool playing=true;double ppq=0,bpm=100;int num=4,den=4;juce::Optional<PositionInfo>getPosition()const override{PositionInfo p;p.setIsPlaying(playing);p.setPpqPosition(ppq);p.setBpm(bpm);p.setTimeSignature(TimeSignature{num,den});return p;}};
static void param(StromscoreProcessor& p,const juce::String& id,float value){auto* a=p.apvts.getParameter(id);if(!a){std::cerr<<"Missing parameter "<<id<<'\n';std::exit(2);}a->setValueNotifyingHost(a->convertTo0to1(value));}
static void parameters(StromscoreProcessor& p,const juce::var& values){if(auto* o=values.getDynamicObject())for(const auto& v:o->getProperties())param(p,v.name.toString(),float(v.value));}
int main(int argc,char**argv){juce::ScopedJuceInitialiser_GUI gui;if(argc!=3)return 2;const auto cfg=juce::JSON::parse(juce::File(juce::String::fromUTF8(argv[1])));juce::File out(juce::String::fromUTF8(argv[2]));out.createDirectory();
 int block=int(cfg.getProperty("block",64)),bars=int(cfg.getProperty("bars",32)),instances=int(cfg.getProperty("instances",1));double sr=double(cfg.getProperty("sr",48000)),bpm=double(cfg.getProperty("bpm",100));float z=float(cfg.getProperty("z",0));Host h;h.bpm=bpm;h.num=int(cfg.getProperty("num",4));h.den=int(cfg.getProperty("den",4));
 std::vector<std::unique_ptr<StromscoreProcessor>> processors;for(int i=0;i<instances;++i){auto p=std::make_unique<StromscoreProcessor>();p->setPlayHead(&h);p->prepareToPlay(sr,block);for(auto id:{"melodie","motiv","melodieMotiv","dynamikCc"})param(*p,id,1);param(*p,"komponist",float(cfg["style"]));param(*p,"wurf",float(cfg.getProperty("seed",23)));param(*p,"aufbau",0);param(*p,"fahrt",0);param(*p,"szenenLaenge",0);param(*p,"key",2);param(*p,"wechsel",0);
 if(int(cfg["style"])==10){juce::String error;if(!p->loadCustomField(juce::File(cfg["field"].toString()),error)){std::cerr<<error;return 3;}}p->customJam.store(bool(cfg.getProperty("jam",false)));parameters(*p,cfg["params"]);if(bool(cfg.getProperty("reload",false))){juce::MemoryBlock state;p->getStateInformation(state);p->setStateInformation(state.getData(),int(state.getSize()));}processors.push_back(std::move(p));}
 juce::Array<juce::var> parts;if(auto* a=cfg["sections"].getArray())parts=*a;else{auto* d=new juce::DynamicObject;d->setProperty("duration",bars*4);d->setProperty("hostQ",0);parts.add(juce::var(d));}
 double duration=0;for(auto& part:parts)duration+=double(part["duration"]);const double spq=sr*60/bpm;const auto reserve=size_t(duration*spq/block+parts.size()*2+8);rtprobe::Series cpu,wall;cpu.values.reserve(reserve);wall.values.reserve(reserve);rtprobe::Hash hash;
 struct Peak{double cpu,wall,q,x,y,user,sys;long minflt,majflt,nvcsw,nivcsw;int64_t sample;int harmony,chord;};std::vector<Peak> peaks;peaks.reserve(64);double threshold=0;long sumMinor=0,sumMajor=0,sumVol=0,sumInvol=0;double sumUser=0,sumSys=0;
 std::ofstream midi,state,profile;if(bool(cfg.getProperty("capture",false)))midi.open(out.getChildFile("events.csv").getFullPathName().toStdString());if(midi)midi<<"sample,instance,status,note,value\n";
#ifdef AUDIT_INSPECT
 if(bool(cfg.getProperty("inspect",true)))state.open(out.getChildFile("states.jsonl").getFullPathName().toStdString());juce::String last;int lastQuarter=-1;
#endif
#ifdef AUDIT_PROFILE
 profile.open(out.getChildFile("counts.jsonl").getFullPathName().toStdString());
#endif
 juce::AudioBuffer<float> audio(2,block);std::vector<juce::MidiBuffer> perMessages(static_cast<size_t>(instances));for(auto& m:perMessages)m.ensureSize(65536);int64_t elapsed=0;double globalQ=0;int lastStyle=-1;std::vector<std::array<double,5>> startup;startup.reserve(parts.size()*32);int sectionIndex=0;
 auto collect=[&](int instance,int64_t at,const juce::MidiBuffer& messages){for(auto e:messages){if(instances>1)hash.add(instance);hash.add(at+e.samplePosition);hash.add(e.numBytes);for(int k=0;k<e.numBytes;++k)hash.add(e.data[k]);if(midi&&e.numBytes==3)midi<<at+e.samplePosition<<','<<instance<<','<<int(e.data[0])<<','<<int(e.data[1])<<','<<int(e.data[2])<<'\n';}};
 for(const auto& part:parts){h.playing=bool(part.getProperty("playing",true));double start=double(part.getProperty("hostQ",globalQ));for(auto& p:processors)parameters(*p,part["params"]);const int64_t total=std::llround(double(part["duration"])*spq);
  for(int64_t at=0;at<total;){int n=int(std::min<int64_t>({block,total-at,int64_t(std::llround(spq))-at%int64_t(std::llround(spq))}));double q=globalQ+at/spq;float x=.17f,y=.335f,unrest=z;int path=int(cfg.getProperty("path",0));if(path==5){x=.5f+.49f*std::sin(q*.73);y=.5f+.49f*std::sin(q*.51);}if(path==8){const float pts[][2]={{0,0},{.9f,.9f},{.1f,.8f},{.8f,.1f},{.2f,.2f},{.95f,.95f},{.5f,.5f},{0,0}};x=pts[int(q/4)%8][0];y=pts[int(q/4)%8][1];}if(path==11){x=.5f;y=.7f;unrest=float(std::fmod(q/32.,2.));if(unrest>1)unrest=2-unrest;}
   if(auto* points=cfg["points"].getArray()){const double period=double(cfg.getProperty("pointPeriod",4));size_t index=size_t(q/period);if(index>=size_t(points->size()-1))index=points->size()-1;auto a=points->getReference(int(index));auto b=points->getReference(std::min(int(index)+1,points->size()-1));float t=bool(cfg.getProperty("step",false))?0.f:float(std::fmod(q/period,1.));x=float(a[0])+(float(b[0])-float(a[0]))*t;y=float(a[1])+(float(b[1])-float(a[1]))*t;if(a.size()>2)unrest=float(a[2])+(float(b[2])-float(a[2]))*t;}
   if(cfg.hasProperty("x"))x=float(cfg["x"]);if(cfg.hasProperty("y"))y=float(cfg["y"]);int style=int(part.getProperty("style",cfg["style"]));if(bool(cfg.getProperty("styleCycle",false)))style=int(q/8)%12==10?0:int(q/8)%12;
   for(auto& p:processors){if(lastStyle!=style)param(*p,"komponist",float(style));param(*p,"faerbung",x);param(*p,"intensitaet",y);param(*p,"unruhe",unrest);param(*p,"customUnruhe",unrest);parameters(*p,part["point"]);}lastStyle=style;h.ppq=start+(h.playing?at/spq:0);audio.setSize(2,n,false,false,true);
   rusage r0{},r1{};getrusage(RUSAGE_THREAD,&r0);double w0=rtprobe::wallUs(),c0=rtprobe::cpuUs();
#ifdef AUDIT_PROFILE
   audit::begin();
#endif
   for(int i=0;i<instances;++i){auto& m=perMessages[size_t(i)];m.clear();processors[size_t(i)]->processBlock(audio,m);}
#ifdef AUDIT_PROFILE
   audit::enabled=false;
#endif
   double c=rtprobe::cpuUs()-c0,w=rtprobe::wallUs()-w0;getrusage(RUSAGE_THREAD,&r1);for(int i=0;i<instances;++i)collect(i,elapsed+at,perMessages[size_t(i)]);cpu.values.push_back(c);wall.values.push_back(w);
   if(at<int64_t(block)*32)startup.push_back({double(sectionIndex),double(elapsed+at),h.ppq,c,w});
   auto us=[](timeval t){return t.tv_sec*1.e6+t.tv_usec;};Peak hit{c,w,h.ppq,x,y,us(r1.ru_utime)-us(r0.ru_utime),us(r1.ru_stime)-us(r0.ru_stime),r1.ru_minflt-r0.ru_minflt,r1.ru_majflt-r0.ru_majflt,r1.ru_nvcsw-r0.ru_nvcsw,r1.ru_nivcsw-r0.ru_nivcsw,elapsed+at,processors[0]->wendung.load(),processors[0]->chordIndex.load()};sumMinor+=hit.minflt;sumMajor+=hit.majflt;sumVol+=hit.nvcsw;sumInvol+=hit.nivcsw;sumUser+=hit.user;sumSys+=hit.sys;
   if(peaks.size()<64||c>threshold){if(peaks.size()==64){auto it=std::min_element(peaks.begin(),peaks.end(),[](auto a,auto b){return a.cpu<b.cpu;});*it=hit;}else peaks.push_back(hit);threshold=std::min_element(peaks.begin(),peaks.end(),[](auto a,auto b){return a.cpu<b.cpu;})->cpu;}
#ifdef AUDIT_PROFILE
   if(bool(cfg.getProperty("profileAll",false))){
    std::ostringstream sink;audit::write(sink,elapsed+at,h.ppq,c,w);
    profile<<"{\"sample\":"<<elapsed+at<<",\"q\":"<<h.ppq<<",\"instrumented_cpu_us\":"<<c<<",\"instrumented_wall_us\":"<<w<<",\"counts\":[";bool firstCount=true;
    for(int k=0;k<audit::N;++k)if(audit::calls[k]){if(!firstCount)profile<<',';firstCount=false;profile<<"{\"name\":\""<<audit::names[k]<<"\",\"calls\":"<<audit::calls[k]<<",\"inclusive_us\":"<<audit::inclusive[k]<<",\"self_us\":"<<audit::self[k]<<'}';}profile<<"]}\n";
   }else audit::write(profile,elapsed+at,h.ppq,c,w);
#endif
#ifdef AUDIT_INSPECT
   if(bool(cfg.getProperty("inspect",true))){auto snapshot=AuditAccess::snapshot(*processors[0]);auto tick=snapshot.getDynamicObject()->getProperty("tick");snapshot.getDynamicObject()->removeProperty("tick");auto key=juce::JSON::toString(snapshot,true);if(key!=last||int(h.ppq)!=lastQuarter){snapshot.getDynamicObject()->setProperty("tick",tick);lastQuarter=int(h.ppq);auto* d=snapshot.getDynamicObject();d->setProperty("sample",juce::int64(elapsed+at));d->setProperty("q",h.ppq);d->setProperty("x",x);d->setProperty("y",y);d->setProperty("z",unrest);state<<juce::JSON::toString(snapshot,true).toStdString()<<'\n';last=key;}}
#endif
   at+=n;
  }++sectionIndex;elapsed+=total;globalQ+=total/spq;h.ppq=start+(h.playing?total/spq:0);
 }
 std::ofstream starts(out.getChildFile("startup.csv").getFullPathName().toStdString());starts<<std::setprecision(12)<<"section,sample,q,cpu_us,wall_us\n";for(const auto& row:startup)starts<<row[0]<<','<<row[1]<<','<<row[2]<<','<<row[3]<<','<<row[4]<<'\n';
 h.playing=false;for(int i=0;i<instances;++i){auto& m=perMessages[size_t(i)];m.clear();processors[i]->processBlock(audio,m);collect(i,elapsed,m);processors[i]->setPlayHead(nullptr);}
 double budget=block*1.e6/sr;std::sort(peaks.begin(),peaks.end(),[](auto a,auto b){return a.cpu>b.cpu;});std::ofstream f(out.getChildFile("timing.json").getFullPathName().toStdString());f<<std::setprecision(12)<<"{\"cpu\":";
 auto stats=[&](const std::vector<double>& src){auto v=src;std::sort(v.begin(),v.end());auto q=[&](double t){return v[size_t((v.size()-1)*t)];};f<<"{\"mean\":"<<std::accumulate(v.begin(),v.end(),0.)/v.size()<<",\"median\":"<<q(.5)<<",\"p95\":"<<q(.95)<<",\"p99\":"<<q(.99)<<",\"p999\":"<<q(.999)<<",\"max\":"<<v.back()<<",\"over_budget\":"<<std::count_if(v.begin(),v.end(),[&](double x){return x>budget;})<<'}';};stats(cpu.values);f<<",\"wall\":";stats(wall.values);f<<",\"blocks\":"<<cpu.values.size()<<",\"instances\":"<<instances<<",\"budget_us\":"<<budget<<",\"hash\":\""<<hash.value<<"\",\"rusage\":{\"user_us\":"<<sumUser<<",\"system_us\":"<<sumSys<<",\"minor_faults\":"<<sumMinor<<",\"major_faults\":"<<sumMajor<<",\"voluntary_switches\":"<<sumVol<<",\"involuntary_switches\":"<<sumInvol<<"},\"peaks\":[";bool first=true;for(auto p:peaks){if(!first)f<<',';first=false;f<<"{\"sample\":"<<p.sample<<",\"q\":"<<p.q<<",\"cpu_us\":"<<p.cpu<<",\"wall_us\":"<<p.wall<<",\"x\":"<<p.x<<",\"y\":"<<p.y<<",\"harmony\":"<<p.harmony<<",\"chord\":"<<p.chord<<",\"user_us\":"<<p.user<<",\"system_us\":"<<p.sys<<",\"minor_faults\":"<<p.minflt<<",\"major_faults\":"<<p.majflt<<",\"nvcsw\":"<<p.nvcsw<<",\"nivcsw\":"<<p.nivcsw<<'}';}f<<"]}\n";
#ifdef AUDIT_PROFILE
 audit::finish(out.getChildFile("profile-total.json").getFullPathName().toStdString());
#endif
}
