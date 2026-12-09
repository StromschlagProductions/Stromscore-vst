// Analysis-only executable. Links the existing frozen P2 processor library.
// Does not force a harmony, source, orchestration, Solo or interpretation.
#include "PluginProcessor.h"
#include <fstream>
#include <memory>
#include <cmath>
struct Host:juce::AudioPlayHead {bool playing=true;double ppq=0;juce::Optional<PositionInfo>getPosition()const override{PositionInfo p;p.setIsPlaying(playing);p.setPpqPosition(ppq);p.setBpm(100.);p.setTimeSignature(TimeSignature{4,4});return p;}};
static void param(StromscoreProcessor& p,const char* id,float v){auto* a=p.apvts.getParameter(id);if(!a){std::cerr<<"Missing public parameter "<<id<<'\n';std::exit(2);}a->setValueNotifyingHost(a->convertTo0to1(v));}
int main(int argc,char** argv){juce::ScopedJuceInitialiser_GUI gui;if(argc!=9)return 2;
 const int style=std::atoi(argv[1]),path=std::atoi(argv[2]),seed=std::atoi(argv[4]),bars=std::atoi(argv[5]);const float z=std::atof(argv[3]);const auto out=juce::File(juce::String::fromUTF8(argv[6]));out.createDirectory();
 auto p=std::make_unique<StromscoreProcessor>();Host h;p->setPlayHead(&h);p->prepareToPlay(48000,256);
 for(const char* id:{"orchestralColours","colourEnabled1","colourEnabled2","colourEnabled3","colourEnabled4","melodie","motiv","melodieMotiv","dynamikCc"})param(*p,id,1);
 param(*p,"komponist",style);param(*p,"wurf",seed);param(*p,"aufbau",0);param(*p,"fahrt",0);param(*p,"szenenLaenge",0);param(*p,"key",2);param(*p,"unruhe",z);param(*p,"wechsel",0);param(*p,"customUnruhe",z);p->customJam.store(std::atoi(argv[8])!=0);
 if(style==10){juce::String error;if(!p->loadCustomField(juce::File(juce::String::fromUTF8(argv[7])),error)){std::cerr<<error;return 3;}}
 auto d=p->articulations.document();for(auto& c:d.settings)c.automatic=true;p->articulations.replace(d);
 // The public observation API is reused; no client or remote command is sent.
 p->setLiveEnabled(true,juce::File("/tmp/stromscore-oi-observation"));
 juce::AudioBuffer<float> audio(2,256);juce::MidiBuffer midi;midi.ensureSize(65536);
 std::ofstream notes(out.getChildFile("events.csv").getFullPathName().toStdString()),states(out.getChildFile("states.jsonl").getFullPathName().toStdString());notes<<"sample,status,note,value\n";
 auto snapshot=[&]{const auto s=p->liveState();auto* r=new juce::DynamicObject;r->setProperty("q",h.ppq);r->setProperty("harmony",s["harmony"]);r->setProperty("performed",s["performed"]);r->setProperty("roles",s["roles"]);r->setProperty("colours",s["colours"]);states<<juce::JSON::toString(juce::var(r),true).toStdString()<<'\n';};
 auto collect=[&](int64_t sample){for(auto e:midi){const auto m=e.getMessage();if(m.isNoteOnOrOff()||m.isController())notes<<sample+e.samplePosition<<','<<int(e.data[0])<<','<<int(e.data[1])<<','<<int(e.data[2])<<'\n';}};
 const int64_t total=int64_t(bars)*4*28800;int lastQuarter=-1;
 for(int64_t at=0;at<total;){const int n=int(std::min<int64_t>({256,total-at,28800-at%28800}));const double q=at/28800.;float x=0,y=0;
  if(path==1)x=y=.2f;if(path==2)x=y=.5f;if(path==3){x=.8f;y=.6f;}if(path==4){x=.75f;y=.95f;}
  const float u=float(q/(bars*4.));const float triangle=1-std::abs(2*u-1);
  if(path==5){x=.02f+.96f*triangle;y=.35f;}if(path==6){x=.35f;y=.02f+.96f*triangle;}if(path==7)x=y=.02f+.96f*triangle;
  if(path==8){const float points[][2]={{0,0},{.9f,.9f},{.1f,.8f},{.8f,.1f},{.2f,.2f},{.95f,.95f},{.5f,.5f},{0,0}};const int k=int(q/4)%8;x=points[k][0];y=points[k][1];}
  param(*p,"faerbung",x);param(*p,"intensitaet",y);h.ppq=q;audio.setSize(2,n,false,false,true);midi.clear();p->processBlock(audio,midi);collect(at);
  if(int(q)!=lastQuarter){lastQuarter=int(q);snapshot();}at+=n;
 }
 h.ppq=bars*4;h.playing=false;midi.clear();p->processBlock(audio,midi);collect(total);snapshot();p->setLiveEnabled(false);p->setPlayHead(nullptr);
 std::cout<<"natural processor observation completed "<<style<<' '<<path<<' '<<z<<' '<<seed<<'\n';
}
