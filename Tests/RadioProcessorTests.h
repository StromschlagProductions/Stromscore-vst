#pragma once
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
 p->radio.configure({.41f,.72f,.67f,.18f,true});CHECK(p->startRadio(error));juce::MemoryBlock state;p->getStateInformation(state);p->setStateInformation(state.getData(),int(state.getSize()));CHECK(!p->radio.active);const auto cfg=p->radio.config();CHECK(cfg.speed==.41f&&cfg.dwell==.72f&&cfg.maxY==.67f&&cfg.maxZ==.18f&&cfg.rotate);
 if(outdir.isEmpty())return 0;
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
