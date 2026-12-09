#include "PluginProcessor.h"
#include "realtime_probe.h"
#include <memory>
#include <fstream>
#include <iomanip>
static uint64_t cycles(){
#ifdef _WIN32
 ULONG64 n=0;QueryThreadCycleTime(GetCurrentThread(),&n);return n;
#else
 return 0;
#endif
}
struct Host:juce::AudioPlayHead {bool playing=true;double ppq=0,sr=48000;juce::Optional<PositionInfo>getPosition()const override{PositionInfo p;p.setIsPlaying(playing);p.setPpqPosition(ppq);p.setBpm(100.);p.setTimeSignature(TimeSignature{4,4});return p;}};
static void param(StromscoreProcessor& p,const char* id,float v){auto* a=p.apvts.getParameter(id);if(!a){std::cerr<<"Missing public parameter "<<id<<'\n';std::exit(2);}a->setValueNotifyingHost(a->convertTo0to1(v));}
int main(int argc,char** argv){juce::ScopedJuceInitialiser_GUI gui; if(argc<8)return 2;
 int style=std::atoi(argv[1]),path=std::atoi(argv[2]),block=std::atoi(argv[3]),bars=std::atoi(argv[5]),seed=std::atoi(argv[6]);double sr=std::atof(argv[4]);float z=std::atof(argv[7]);
 auto p=std::make_unique<StromscoreProcessor>();Host host;p->setPlayHead(&host);p->prepareToPlay(sr,block);param(*p,"komponist",style);param(*p,"wurf",seed);param(*p,"aufbau",0);param(*p,"fahrt",0);param(*p,"szenenLaenge",0);param(*p,"key",2);param(*p,"melodie",1);param(*p,"motiv",1);param(*p,"melodieMotiv",1);param(*p,"dynamikCc",1);
 if(style==stromscore::composition::customStyleIndex){const char* path=std::getenv("STROMSCORE_RT_CUSTOM_FILE");juce::String error;if(!path||!p->loadCustomField(juce::File(juce::String(path)),error)){std::cerr<<"CUSTOM fixture rejected "<<error;return 3;}}
 // Optional P1 instrumentation; zero leaves the historical baseline untouched.
 const int colours=argc>9?std::atoi(argv[9]):0;
 if(colours){param(*p,"orchestralColours",1);for(int i=0;i<4;++i)param(*p,("colourEnabled"+std::to_string(i+1)).c_str(),colours==3||(colours==1&&i==0)||(colours==2&&i>0)?1.f:0.f);}

#ifdef STROMSCORE_HAS_ARTICULATIONS
 if(argc>10&&std::atoi(argv[10])){auto d=p->articulations.document();for(auto& c:d.settings){c.automatic=true;c.leadMs=std::atoi(argv[10])==2?20:0;}p->articulations.replace(d);}
#endif
 juce::AudioBuffer<float> audio(2,block);juce::MidiBuffer midi;midi.ensureSize(65536);rtprobe::Series cpu,wall,cycleCounts;const auto total=int64_t(bars*4*sr*.6);cpu.values.reserve(total/block+1);wall.values.reserve(total/block+1);cycleCounts.values.reserve(total/block+1);rtprobe::Hash hash;
 struct Peak{double cpu,wall;uint64_t cycles;double q,x,y;int w,chord;};auto score=[](const Peak& a){
#ifdef _WIN32
 return a.wall;
#else
 return a.cpu;
#endif
 };std::vector<Peak> peaks;peaks.reserve(128);std::ofstream dump;if(argc>8&&std::string(argv[8])!="-")dump.open(argv[8]);
 for(int64_t at=0;at<total;at+=block){const double q=at/(sr*.6);float x=.17f,y=.335f;
  if(path==1){x=.17f+.008f*std::sin(q*.7);y=.335f+.035f*std::sin(q*.4);}if(path==2){x=.2f+.195f*std::sin(q*3.1);y=.225f+.22f*std::sin(q*2.7);}if(path==3){x=.4f*std::fmod(q/32.,1.);y=.225f+.22f*std::sin(q*.2);}if(path==4){x=.17f;y=std::fmod(q,8)<4?.30f:.37f;}if(path==5){x=.5f+.49f*std::sin(q*.73);y=.5f+.49f*std::sin(q*.51);}
  param(*p,"faerbung",x);param(*p,"intensitaet",y);param(*p,"unruhe",z);host.ppq=q;midi.clear();
  const auto cycles0=cycles();const double w0=rtprobe::wallUs(),c0=rtprobe::cpuUs();p->processBlock(audio,midi);const double c=rtprobe::cpuUs()-c0,w=rtprobe::wallUs()-w0;const auto usedCycles=cycles()-cycles0;cpu.values.push_back(c);wall.values.push_back(w);cycleCounts.values.push_back(double(usedCycles));
  Peak peak{c,w,usedCycles,q,x,y,p->wendung.load(),p->chordIndex.load()};if(peaks.size()<128)peaks.push_back(peak);else{auto i=std::min_element(peaks.begin(),peaks.end(),[&](auto a,auto b){return score(a)<score(b);});if(score(peak)>score(*i))*i=peak;}
  for(auto e:midi){hash.add(at+e.samplePosition);hash.add(e.numBytes);for(int i=0;i<e.numBytes;++i)hash.add(e.data[i]);if(dump){dump<<at+e.samplePosition;for(int i=0;i<e.numBytes;++i)dump<<','<<int(e.data[i]);dump<<'\n';}}
 }
 const auto stoppedAt=((total+block-1)/block)*block;host.ppq=stoppedAt/(sr*.6);host.playing=false;midi.clear();p->processBlock(audio,midi);for(auto e:midi){hash.add(stoppedAt+e.samplePosition);hash.add(e.numBytes);for(int i=0;i<e.numBytes;++i)hash.add(e.data[i]);if(dump){dump<<stoppedAt+e.samplePosition;for(int i=0;i<e.numBytes;++i)dump<<','<<int(e.data[i]);dump<<'\n';}}p->setPlayHead(nullptr);
 std::sort(peaks.begin(),peaks.end(),[&](auto a,auto b){return score(a)>score(b);});double budget=block*1.e6/sr;std::cout<<std::setprecision(10)<<"{\"style\":"<<style<<",\"path\":"<<path<<",\"block\":"<<block<<",\"sr\":"<<sr<<",\"bars\":"<<bars<<",\"seed\":"<<seed<<",\"z\":"<<z<<",\"digest\":\""<<hash.value<<"\",\"budget_us\":"<<budget<<",\"cpu\":";cpu.print(budget);std::cout<<",\"wall\":";wall.print(budget);std::cout<<",\"cpu_cycles\":";cycleCounts.print(1.e100);std::cout<<",\"peaks\":[";bool first=true;for(auto a:peaks){if(!first)std::cout<<',';first=false;std::cout<<"{\"cpu\":"<<a.cpu<<",\"wall\":"<<a.wall<<",\"cycles\":"<<a.cycles<<",\"q\":"<<a.q<<",\"x\":"<<a.x<<",\"y\":"<<a.y<<",\"harmony\":"<<a.w<<",\"chord\":"<<a.chord<<'}';}std::cout<<"]}\n";
}
