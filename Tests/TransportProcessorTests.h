static int testTransportProcessor(){
 using namespace stromscore;using namespace composition;
 for(int style=0;style<8;++style){
  auto p=std::make_unique<StromscoreProcessor>();FakeHost h;h.bpm=100;h.numerator=4;h.denominator=4;p->setPlayHead(&h);p->prepareToPlay(48000,480);
  setParam(*p,"komponist",style);setParam(*p,"aufbau",0);setParam(*p,"faerbung",.45f);setParam(*p,"intensitaet",.85f);setParam(*p,"unruhe",.5f);setParam(*p,"melodie",1);setParam(*p,"motiv",1);setParam(*p,"wurf",7);
  juce::AudioBuffer<float> a(2,480);juce::MidiBuffer m;m.ensureSize(65536);Counts counts;
  auto block=[&](bool play,double q,int n=480){h.playing=play;h.ppq=q;a.setSize(2,n);m.clear();{NoCHeap heap;NoAllocations guard;p->processBlock(a,m);}collect(m,counts);CHECK(!counts.broken);};
  auto perform=[&](double first,double last){int total=juce::roundToInt((last-first)*28800.);for(int at=0;at<total;){int n=std::min(480,total-at);block(true,first+at/28800.,n);at+=n;}};
  perform(0,29.375);const int wd=p->wendung.load();const int seed=p->activeSceneSeed.load();
  block(false,29.375);CHECK(counts.ons==counts.offs);block(false,29.375);block(true,29.375,1);CHECK(p->sceneBar.load()==7);CHECK(p->wendung.load()==wd);CHECK(p->activeSceneSeed.load()==seed);
  block(false,29.375+1./28800.);setParam(*p,"harmonyLock",1);block(false,0);block(true,0,1);CHECK(p->sceneBar.load()==0&&p->chordIndex.load()==0);CHECK(p->wendung.load()==wd);CHECK(p->activeSceneSeed.load()==seed);
  block(false,1./28800.);setParam(*p,"harmonyLock",0);setParam(*p,"komponist",(style+1)%8);block(false,45.375);block(true,45.375,1);CHECK(p->chordIndex.load()==0&&p->sceneBar.load()==0);
  block(false,45.375+1./28800.);setParam(*p,"key",4);block(false,45.375);block(true,45.375,1);CHECK(p->chordIndex.load()==0&&p->sceneBar.load()==0);
  block(false,45.375+1./28800.);CHECK(counts.ons==counts.offs);p->setPlayHead(nullptr);
 }
 // Public Custom document and actual UI performance mode share transport rules.
 for(bool jam:{false,true}){auto p=std::make_unique<StromscoreProcessor>();juce::String error;CHECK(p->loadCustomField(juce::File(STROMSCORE_TEST_SOURCE_DIR).getChildFile("docs/development/4.0/auftrag08/validation/BEST_OF_TEST.stromscore-field"),error));p->customJam=jam;
  setParam(*p,"komponist",static_cast<float>(stromscore::composition::customStyleIndex));setParam(*p,"aufbau",0);FakeHost h;h.bpm=100;h.numerator=4;h.denominator=4;p->setPlayHead(&h);p->prepareToPlay(48000,480);juce::AudioBuffer<float>a(2,480);juce::MidiBuffer m;Counts c;
  auto run=[&](bool playing,double at,int n=480){h.playing=playing;h.ppq=at;a.setSize(2,n);m.clear();p->processBlock(a,m);collect(m,c);CHECK(!c.broken);};
  for(int at=0;at<12*28800;at+=480)run(true,at/28800.);auto id=p->customInUse.load();CHECK(id);run(false,12);run(true,12,1);CHECK(p->customInUse.load()==id&&p->sceneBar.load()==3);run(false,12+1./28800.);run(false,0);run(true,0,1);CHECK(p->customInUse.load()==id&&p->chordIndex.load()==0);
  run(false,1./28800.);CHECK(c.ons==c.offs);p->setPlayHead(nullptr);
 }
 std::cout<<"Transport actual processor: eight styles pause/Home/style/key; Custom/Jam; displayed state and balanced notes passed\n";return 0;
}
