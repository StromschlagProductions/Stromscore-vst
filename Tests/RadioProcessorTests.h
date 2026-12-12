#pragma once
#include <chrono>
#include <numeric>
int radioProcessorTests(const juce::String& outdir){
 auto p=std::make_unique<StromscoreProcessor>();FakeHost host;p->setPlayHead(&host);p->prepareToPlay(48000,64);setParam(*p,"aufbau",0);juce::String error;
 setParam(*p,"fahrt",1);CHECK(!p->startRadio(error));CHECK(p->apvts.getRawParameterValue("fahrt")->load()==1);setParam(*p,"fahrt",0);CHECK(p->startRadio(error));
 juce::AudioBuffer<float> audio(2,64);juce::MidiBuffer midi;midi.ensureSize(262144);
 for(int i=0;i<1000;++i){host.ppq=i*64/24000.;midi.clear();{NoCHeap c;NoAllocations guard;p->processBlock(audio,midi);}if(i%38==0)p->serviceRadio();}CHECK(p->radio.active);
 auto stopped=p->radio.point();host.playing=false;for(int i=0;i<100;++i){midi.clear();p->processBlock(audio,midi);p->serviceRadio();}CHECK(p->radio.active);CHECK(p->radio.point().x==stopped.x&&p->radio.point().y==stopped.y);
 setParam(*p,"unruhe",.17f);CHECK(!p->radio.active);CHECK(p->apvts.getRawParameterValue("unruhe")->load()==.17f);
 CHECK(p->startRadio(error));p->beginManualPosition();CHECK(!p->radio.active);
 CHECK(p->startRadio(error));setParam(*p,"faerbung",.123f);CHECK(!p->radio.active);
 CHECK(p->startRadio(error));setParam(*p,"komponist",9);CHECK(!p->radio.active);
 p->radio.configure({.41f,.72f,.67f,.18f,true,.83f});CHECK(p->startRadio(error));juce::MemoryBlock state;p->getStateInformation(state);p->setStateInformation(state.getData(),int(state.getSize()));CHECK(!p->radio.active);const auto cfg=p->radio.config();CHECK(cfg.speed==.41f&&cfg.dwell==.72f&&cfg.maxY==.67f&&cfg.maxZ==.18f&&cfg.rotate&&cfg.styleFrequency==.83f);
 // Host tempo/seek changes do not become RADIO travel-distance jumps.
 CHECK(p->startRadio(error));host.playing=true;host.bpm=90;host.ppq=999;const double before=p->radio.quarters.load();midi.clear();p->processBlock(audio,midi);p->serviceRadio();CHECK(p->radio.active);CHECK(std::abs(p->radio.quarters.load()-before-64.*90/(48000*60))<1.e-9);
 host.ppq=0;midi.clear();p->processBlock(audio,midi);p->serviceRadio();CHECK(p->radio.active);p->radio.stop();
 // CUSTOM uses the actual saved field. REC copies final host bytes while RADIO
 // continues; no editor exists throughout this test.
 {auto q=std::make_unique<StromscoreProcessor>();juce::String e;CHECK(q->loadCustomField(juce::File(__FILE__).getParentDirectory().getParentDirectory().getChildFile("docs/development/4.0/morph-m62/listening/M62-vorbereitet.stromscore-field"),e));setParam(*q,"komponist",10);setParam(*q,"aufbau",0);setParam(*q,"dynamikCc",1);FakeHost h;q->setPlayHead(&h);q->prepareToPlay(48000,64);CHECK(q->startRadio(e));CHECK(q->midiCapture.toggle());
  struct Row{long long sample;std::vector<uint8_t> bytes;};std::vector<Row> rows;
  for(int i=0;i<1500;++i){h.ppq=i*64/24000.;midi.clear();{NoCHeap c;NoAllocations guard;q->processBlock(audio,midi);}for(const auto event:midi)rows.push_back({i*64+event.samplePosition,{event.data,event.data+event.numBytes}});if(i%38==0)q->serviceRadio();CHECK(q->radio.active&&q->radio.style()==10);}
  h.playing=false;midi.clear();q->processBlock(audio,midi);for(const auto event:midi)rows.push_back({1500*64+event.samplePosition,{event.data,event.data+event.numBytes}});auto take=q->midiCapture.take();CHECK(take&&take->finished&&take->capturedEventsEnd-take->initialEvents==rows.size());for(size_t n=0;n<rows.size();++n){const auto& event=take->event(n+take->initialEvents);CHECK(std::llround(event.seconds*48000)==rows[n].sample);CHECK(rows[n].bytes==std::vector<uint8_t>(event.bytes.data(),event.bytes.data()+event.size));}
  q->capturePlayback.toggle(take);h.playing=false;midi.clear();q->processBlock(audio,midi);CHECK(q->capturePlayback.engaged.load());const auto stopped=q->radio.point();q->serviceRadio();CHECK(q->radio.active&&q->radio.point().x==stopped.x);setParam(*q,"customUnruhe",.13f);CHECK(!q->radio.active);
 }
 if(outdir.isEmpty())return 0;
 // Real sample-rate callback timings with active RADIO, outside-callback
 // controller servicing. No timing threshold hides scheduling outliers.
 {juce::File folder(outdir);CHECK(folder.createDirectory());std::ofstream timing(folder.getChildFile("active-performance.csv").getFullPathName().toStdString());timing<<"style,sample_rate,block,blocks,first_us,mean_us,p95_us,p99_us,max_us,budget_overruns\n";
 for(int style=0;style<12;++style)for(double sr:{44100.,48000.})for(int block:{64,128}){
  auto q=std::make_unique<StromscoreProcessor>();FakeHost h;q->setPlayHead(&h);q->prepareToPlay(sr,block);setParam(*q,"aufbau",0);setParam(*q,"komponist",float(style));setParam(*q,"intensitaet",.6f);if(style==10){juce::String e;CHECK(q->loadCustomField(juce::File(__FILE__).getParentDirectory().getParentDirectory().getChildFile("docs/development/4.0/morph-m62/listening/M62-vorbereitet.stromscore-field"),e));}CHECK(q->startRadio(error));juce::AudioBuffer<float> a(2,block);juce::MidiBuffer m;m.ensureSize(262144);std::vector<double> samples;double nextService=0;
  for(int at=0;at<int(sr);at+=block){h.ppq=at/(sr*.5);m.clear();const auto begin=std::chrono::steady_clock::now();{NoCHeap c;NoAllocations guard;q->processBlock(a,m);}samples.push_back(std::chrono::duration<double,std::micro>(std::chrono::steady_clock::now()-begin).count());if(at>=nextService){q->serviceRadio();nextService+=sr*.05;}}
  const double first=samples.front(),mean=std::accumulate(samples.begin(),samples.end(),0.)/samples.size();int overruns=0;for(auto v:samples)overruns+=v>block/sr*1.e6;std::sort(samples.begin(),samples.end());timing<<style<<','<<sr<<','<<block<<','<<samples.size()<<','<<first<<','<<mean<<','<<samples[size_t(.95*(samples.size()-1))]<<','<<samples[size_t(.99*(samples.size()-1))]<<','<<samples.back()<<','<<overruns<<'\n';
 }}
 // Actual generator/host output, accelerated musical-time simulations. The
 // low sample rate is for offline coverage only, not a performance benchmark.
 for(int style:{9,4,0}){
  auto q=std::make_unique<StromscoreProcessor>();FakeHost h;h.bpm=100;q->setPlayHead(&h);q->prepareToPlay(1000,50);setParam(*q,"komponist",float(style));setParam(*q,"aufbau",0);setParam(*q,"szenenLaenge",0);setParam(*q,"fahrt",0);setParam(*q,"intensitaet",.2f);setParam(*q,"faerbung",.2f);setParam(*q,"dynamikCc",1);
  q->radio.rotate=style==0;CHECK(q->startRadio(error));q->radio.start({.2f,.2f,0},style,23);
  juce::AudioBuffer<float> a(2,50);juce::MidiBuffer m;m.ensureSize(65536);std::set<std::pair<int,int>> heard;std::set<int> styles;int ons=0;std::ofstream trace;if(outdir.isNotEmpty()){juce::File folder(outdir);CHECK(folder.createDirectory());trace.open(folder.getChildFile("radio-"+juce::String(style)+".csv").getFullPathName().toStdString());trace<<"bar,x,y,z,requested_style,performed_style,performed_material,mode,note_ons\n";}
  int lastBar=-1;
  for(int at=0;at<2880000;at+=50){h.ppq=at/600.;m.clear();{NoCHeap c;NoAllocations n;q->processBlock(a,m);}q->serviceRadio();for(auto e:m)ons+=e.getMessage().isNoteOn();const int performed=q->profileInUse.load(),material=q->wendung.load();if(material>=0)heard.insert({performed,material});styles.insert(juce::roundToInt(q->apvts.getRawParameterValue("komponist")->load()));const auto xyz=q->radio.point();CHECK(q->radio.active);CHECK(xyz.y<=.8f&&xyz.z<=.25f);const int bar=int(h.ppq/4);if(trace&&bar!=lastBar){trace<<bar<<','<<xyz.x<<','<<xyz.y<<','<<xyz.z<<','<<q->radio.style()<<','<<performed<<','<<material<<','<<q->radio.mode<<','<<ons<<'\n';lastBar=bar;}}
  CHECK(ons>100&&heard.size()>8);if(style==0)CHECK(styles.size()==11);else CHECK(styles.size()==1);if(style==0){int total=0;for(int s=0;s<12;++s)total+=q->radio.regions(s);CHECK(total>100);}else CHECK(q->radio.regions(style)>12);std::cout<<"RADIO actual style "<<style<<": "<<heard.size()<<" performed materials, "<<styles.size()<<" styles, "<<ons<<" note-ons\n";
 }
 return 0;
}
