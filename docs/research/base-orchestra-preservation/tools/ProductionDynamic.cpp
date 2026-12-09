// Analysis-only actual-processor recorder. Build separately against each frozen Source.
#include "PluginProcessor.h"
#include <fstream>
#include <memory>
#include <cmath>
struct Host:juce::AudioPlayHead {
 bool playing=true,loop=false;double ppq=0,bpm=100;int num=4,den=4;
 juce::Optional<PositionInfo>getPosition()const override{PositionInfo p;p.setIsPlaying(playing);p.setPpqPosition(ppq);p.setBpm(bpm);p.setTimeSignature(TimeSignature{num,den});p.setIsLooping(loop);return p;}
};
static void param(StromscoreProcessor& p,const juce::String& id,float value){auto* a=p.apvts.getParameter(id);if(!a){std::cerr<<"Missing common parameter "<<id<<'\n';std::exit(2);}a->setValueNotifyingHost(a->convertTo0to1(value));}
static void parameters(StromscoreProcessor& p,const juce::var& values){if(auto* o=values.getDynamicObject())for(const auto& v:o->getProperties())param(p,v.name.toString(),float(v.value));}
int main(int argc,char** argv){juce::ScopedJuceInitialiser_GUI gui;if(argc!=3)return 2;
 const auto cfg=juce::JSON::parse(juce::File(juce::String::fromUTF8(argv[1])));const juce::File folder(juce::String::fromUTF8(argv[2]));folder.createDirectory();
 const int block=int(cfg.getProperty("block",256)),bars=int(cfg.getProperty("bars",64));const double sr=double(cfg.getProperty("sr",48000)),bpm=double(cfg.getProperty("bpm",100));const float z=float(cfg.getProperty("z",0));
 auto p=std::make_unique<StromscoreProcessor>();Host h;h.bpm=bpm;h.num=int(cfg.getProperty("num",4));h.den=int(cfg.getProperty("den",4));p->setPlayHead(&h);p->prepareToPlay(sr,block);
 for(const char* id:{"melodie","motiv","melodieMotiv","dynamikCc"})param(*p,id,1);
 param(*p,"komponist",float(cfg["style"]));param(*p,"wurf",float(cfg.getProperty("seed",23)));param(*p,"aufbau",0);param(*p,"fahrt",0);param(*p,"szenenLaenge",0);param(*p,"key",2);param(*p,"wechsel",0);param(*p,"unruhe",z);param(*p,"customUnruhe",z);
 if(int(cfg["style"])==10){juce::String error;if(!p->loadCustomField(juce::File(cfg["field"].toString()),error)){std::cerr<<error;return 3;}}p->customJam.store(bool(cfg.getProperty("jam",false)));
 parameters(*p,cfg["params"]);
 if(bool(cfg.getProperty("drums",false)))p->drums.edit([](auto& d){d.settings.enabled=true;d.settings.lanes[0].steps=0x5555u;});
#ifdef STROMSCORE_HAS_ARTICULATIONS
 param(*p,"orchestralColours",0);
 const int noise=int(cfg.getProperty("extraNoise",0));
 for(int i=0;i<4;++i){param(*p,"colourEnabled"+juce::String(i+1),noise?1:0);if(noise){param(*p,"solo"+juce::String(i+7),1);param(*p,"kanal"+juce::String(i+10),float((2*i)%9));param(*p,"oct"+juce::String(i+7),float(i%2?0:4));}}
 if(noise){auto d=p->articulations.document();for(auto& c:d.settings){c.automatic=true;c.leadMs=500;c.holdSwitch=true;c.preservesHeld=false;}p->articulations.replace(d);}
#endif
 if(bool(cfg.getProperty("export",false))){const auto f=p->renderMidiFile(bars);f.copyFileTo(folder.getChildFile("export.mid"));f.deleteFile();}
 juce::AudioBuffer<float> audio(2,block);juce::MidiBuffer midi;midi.ensureSize(65536);
 std::ofstream notes(folder.getChildFile("events.csv").getFullPathName().toStdString()),states(folder.getChildFile("states.jsonl").getFullPathName().toStdString());notes<<"sample,status,note,value\n";
 p->setLiveEnabled(true,juce::File("/tmp/stromscore-base-audit"));
 auto snapshot=[&](int64_t elapsed){const auto s=p->liveState();auto* r=new juce::DynamicObject;r->setProperty("sample",juce::int64(elapsed));r->setProperty("q",h.ppq);r->setProperty("playing",h.playing);r->setProperty("harmony",s["harmony"]);r->setProperty("performed",s["performed"]);r->setProperty("roles",s["roles"]);r->setProperty("colours",s["colours"]);states<<juce::JSON::toString(juce::var(r),true).toStdString()<<'\n';};
 auto collect=[&](int64_t at){for(auto e:midi){if(e.numBytes!=3){std::cerr<<"Unexpected MIDI message size";std::exit(4);}notes<<at+e.samplePosition<<','<<int(e.data[0])<<','<<int(e.data[1])<<','<<int(e.data[2])<<'\n';}};
 juce::Array<juce::var> sections;if(auto* array=cfg["sections"].getArray())sections=*array;else{auto* s=new juce::DynamicObject;s->setProperty("duration",bars*4);s->setProperty("hostQ",0);s->setProperty("playing",true);sections.add(s);}
 int64_t elapsed=0;double globalQ=0;const double samplesPerQ=sr*60/bpm;
 for(const auto& section:sections){h.playing=bool(section.getProperty("playing",true));h.loop=bool(section.getProperty("loop",false));const double start=double(section.getProperty("hostQ",globalQ));parameters(*p,section["params"]);
  if(section.hasProperty("field")){juce::String error;if(!p->loadCustomField(juce::File(section["field"].toString()),error)){std::cerr<<error;return 3;}}
  if(section.hasProperty("hold"))param(*p,"harmonyLock",bool(section["hold"])?1:0);
  const int64_t count=std::llround(double(section.getProperty("duration",1))*samplesPerQ);int64_t lastQuarter=-1;
  for(int64_t at=0;at<count;){const int n=int(std::min<int64_t>({block,count-at,int64_t(std::llround(samplesPerQ))-at%int64_t(std::llround(samplesPerQ))}));const double q=globalQ+at/samplesPerQ;const double u=q/(bars*4.);float x=0,y=0,unrest=z;
   const int path=int(cfg.getProperty("path",0));if(path==1)x=y=.2f;if(path==2)x=y=.5f;if(path==3){x=.8f;y=.6f;}if(path==4){x=.75f;y=.95f;}
   const float triangle=1-std::abs(2*float(u)-1);
   if(path==5){x=.02f+.96f*triangle;y=.35f;}if(path==6){x=.35f;y=.02f+.96f*triangle;}if(path==7)x=y=.02f+.96f*triangle;
   if(path==8){const float pts[][2]={{0,0},{.9f,.9f},{.1f,.8f},{.8f,.1f},{.2f,.2f},{.95f,.95f},{.5f,.5f},{0,0}};const int k=int(q/4)%8;x=pts[k][0];y=pts[k][1];}
   if(path==9){x=.5f+.49f*std::sin(q*.73);y=.5f+.49f*std::sin(q*.51);}
   if(path==10){x=.2f+.195f*std::sin(q*3.1);y=.225f+.22f*std::sin(q*2.7);}
   if(path==11){x=.5f;y=.7f;unrest=float(std::fmod(q/32.,2.));if(unrest>1)unrest=2-unrest;}
   if(path==12){x=.98f;y=.02f;}if(path==13){x=.02f;y=.98f;}
   if(cfg.hasProperty("x"))x=float(cfg["x"]);if(cfg.hasProperty("y"))y=float(cfg["y"]);
   param(*p,"faerbung",x);param(*p,"intensitaet",y);param(*p,"unruhe",unrest);param(*p,"customUnruhe",unrest);parameters(*p,section["point"]);

#ifdef STROMSCORE_HAS_ARTICULATIONS
   const int dynamicMode=int(cfg.getProperty("dynamicMode",0));
   if(dynamicMode){const int phase=int((elapsed+at)/32000)%2;
    if(dynamicMode==1||dynamicMode==3)for(int i=0;i<4;++i){param(*p,"colourEnabled"+juce::String(i+1),float(phase));param(*p,"solo"+juce::String(i+7),float(phase));param(*p,"kanal"+juce::String(i+10),float(phase?i:10+i));param(*p,"oct"+juce::String(i+7),float(phase?4:0));}
    if(dynamicMode==1||dynamicMode==2){auto d=p->articulations.document();for(auto& c:d.settings){c.automatic=bool(phase);c.leadMs=phase?500:0;c.preservesHeld=!phase;c.holdSwitch=bool(phase);for(int i=0;i<7;++i)c.keys[i]=i;}if(d.settings!=p->articulations.document().settings)p->articulations.replace(d);}
   }
#endif
   h.ppq=start+(h.playing?at/samplesPerQ:0);audio.setSize(2,n,false,false,true);midi.clear();p->processBlock(audio,midi);collect(elapsed+at);
   if(int64_t(at/samplesPerQ)!=lastQuarter){lastQuarter=int64_t(at/samplesPerQ);snapshot(elapsed+at);}at+=n;
  }elapsed+=count;globalQ+=count/samplesPerQ;h.ppq=start+(h.playing?count/samplesPerQ:0);snapshot(elapsed);
 }
 h.playing=false;midi.clear();p->processBlock(audio,midi);collect(elapsed);snapshot(elapsed);p->setLiveEnabled(false);p->setPlayHead(nullptr);
 std::cout<<"Actual processor completed "<<cfg["id"].toString()<<'\n';
}
