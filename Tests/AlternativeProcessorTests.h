// Real host/APVTS/MIDI/export/state/GUI path. Search completion is explicitly
// supplied before advancing this offline host; the callback itself never waits.
static void alternativeWait(StromscoreProcessor& p){
 if(p.alternativeStatus.load()!=static_cast<int>(stromscore::composition::AlternativeStatus::searching))return;
 for(int n=0;n<10000&&!p.interpretationSearchFinished();++n)std::this_thread::sleep_for(std::chrono::milliseconds(1));
 CHECK(p.interpretationSearchFinished());
}
static int testAlternativeProcessor(){
 using namespace stromscore;using namespace composition;using Row=std::tuple<long long,int,int,int,int>;
 for(int style=0;style<8;++style){
  auto p=std::make_unique<StromscoreProcessor>();FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;
  p->setPlayHead(&host);p->prepareToPlay(48000,512);setParam(*p,"komponist",float(style));setParam(*p,"aufbau",0);setParam(*p,"szenenLaenge",0);
  setParam(*p,"faerbung",.45f);setParam(*p,"intensitaet",.75f);setParam(*p,"unruhe",.65f);setParam(*p,"variation",3);setParam(*p,"abwechslung",.6f);setParam(*p,"melodie",1);
  juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer midi;midi.ensureSize(131072);Counts ledger;int applied=0;int lastStatus=-1;
  for(int64_t at=0;at<56*28800;at+=512){host.ppq=at/28800.;if(at==230400||at==691200)p->requestInterpretation();if(at==1152000)p->requestInterpretation(true);
   midi.clear();{NoCHeap heap;NoAllocations guard;p->processBlock(audio,midi);}collect(midi,ledger);
   if(at==230400||at==691200||at==1152000)alternativeWait(*p);
   const int status=p->alternativeStatus.load();if(status!=lastStatus&&status==static_cast<int>(AlternativeStatus::applied))++applied;lastStatus=status;
   CHECK(p->diagnosticVariation.load()==3);CHECK(p->currentSettings().x==.45f&&p->currentSettings().y==.75f&&p->currentSettings().z==.65f);
  }
  CHECK(applied>0);CHECK(!ledger.broken);
  Interpretation idea;CHECK(p->currentInterpretation(idea)&&idea.valid);
  juce::MemoryBlock state;p->getStateInformation(state);host.playing=false;midi.clear();p->processBlock(audio,midi);collect(midi,ledger);CHECK(!ledger.broken&&ledger.ons==ledger.offs);
  auto q=std::make_unique<StromscoreProcessor>();FakeHost other;other.playing=false;other.bpm=100;other.numerator=4;other.denominator=4;
  q->setPlayHead(&other);q->prepareToPlay(48000,512);q->setStateInformation(state.getData(),static_cast<int>(state.getSize()));
  midi.clear();{NoCHeap heap;NoAllocations guard;q->processBlock(audio,midi);}
  Interpretation restored;CHECK(q->currentInterpretation(restored)&&restored.valid);CHECK(restored.harmony==idea.harmony&&restored.sequences==idea.sequences&&restored.layers==idea.layers);
  CHECK(q->alternativeHistory.load()==0); // History is session-local, not a favorite library.
  auto file=q->renderMidiFile(8);auto stream=file.createInputStream();juce::MidiFile mf;CHECK(stream&&mf.readFrom(*stream));std::vector<Row> exported,live;
  auto add=[](auto& rows,const juce::MidiMessage& m,long long tick){if(m.isNoteOnOrOff())rows.emplace_back(tick,m.isNoteOn()?1:0,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0);
   else if(m.isController()&&!m.isAllNotesOff())rows.emplace_back(tick,2,m.getChannel(),m.getControllerNumber(),m.getControllerValue());};
  for(int tr=0;tr<mf.getNumTracks();++tr)for(int e=0;e<mf.getTrack(tr)->getNumEvents();++e){const auto& m=mf.getTrack(tr)->getEventPointer(e)->message;add(exported,m,std::llround(m.getTimeStamp()));}
  other.playing=true;Counts check;const int total=8*115200;
  for(int at=0;at<total;at+=512){audio.setSize(2,std::min(512,total-at));other.ppq=at/28800.;midi.clear();{NoCHeap heap;NoAllocations guard;q->processBlock(audio,midi);}collect(midi,check);
   for(auto e:midi)add(live,e.getMessage(),std::llround((at+e.samplePosition)/30.));}
  other.playing=false;midi.clear();q->processBlock(audio,midi);collect(midi,check);for(auto e:midi)add(live,e.getMessage(),total/30);
  std::sort(live.begin(),live.end());std::sort(exported.begin(),exported.end());CHECK(live==exported&&!live.empty());CHECK(!check.broken&&check.ons==check.offs);
  stream.reset();file.deleteFile();q->setPlayHead(nullptr);p->setPlayHead(nullptr);
  CHECK(p->automaticMaterial.load()&&q->automaticMaterial.load());
  p->automaticMaterial=false;CHECK(!p->currentInterpretation(restored)); // No stale auto recipe in an expert preset before the next audio block.
  p->getStateInformation(state);q->setStateInformation(state.getData(),static_cast<int>(state.getSize()));
  CHECK(q->automaticMaterial.load()&&q->currentSettings().automaticDevelopment); // No saved expert mode.
  q->automaticMaterial=true;
  std::cout<<"Alternative actual processor style "<<style<<": "<<applied<<" decisions, unchanged parameters, state/live/export passed\n";
 }
 return 0;
}
static int testAlternativeGui(const char* directory){
 using AS=stromscore::composition::AlternativeStatus;
 struct GuiSequence final:juce::Timer {
  std::vector<std::function<void()>> steps;size_t index=0;
  void timerCallback()override{steps[index++]();if(index==steps.size()){stopTimer();juce::MessageManager::getInstance()->stopDispatchLoop();}}
 } sequence;
 std::array<std::unique_ptr<StromscoreProcessor>,2> processors;
 std::array<std::unique_ptr<juce::AudioProcessorEditor>,2> editors;
 for(int theme=0;theme<2;++theme){processors[theme]=std::make_unique<StromscoreProcessor>();auto* p=processors[theme].get();p->uiTheme=theme;editors[theme].reset(p->createEditor());auto* editor=editors[theme].get();CHECK(editor);
  auto* a=dynamic_cast<juce::TextButton*>(drumFind(*editor,"alternative"));auto* b=dynamic_cast<juce::TextButton*>(drumFind(*editor,"alternative-back"));auto* expert=drumFind(*editor,"expert-variation");CHECK(a&&b&&!expert);
  for(const char* removed:{"variation","abwechslung","durchgaenge"})CHECK(!p->apvts.getParameter(removed));
  CHECK(p->apvts.getParameter("harmonyLock"));
  auto* density=dynamic_cast<juce::Slider*>(drumFind(*editor,"density"));auto* densityLabel=dynamic_cast<juce::Label*>(drumFind(*editor,"density-label"));
  CHECK(density&&densityLabel&&densityLabel->getText()=="DICHTE");
  CHECK(density->getBounds()==juce::Rectangle<int>(418,240,160,24));CHECK(std::abs(density->getValue()-1.)<1.e-6);
  density->setValue(.27,juce::sendNotificationSync);CHECK(std::abs(p->currentSettings().density-.27f)<1.e-6f);
  setParam(*p,"dichte",.63f);
  sequence.steps.push_back([density]{CHECK(std::abs(density->getValue()-.63)<1.e-6);});

  auto* hold=dynamic_cast<juce::TextButton*>(drumFind(*editor,"harmony-lock"));CHECK(hold&&hold->getBounds()==juce::Rectangle<int>(422,188,152,26));
  hold->setToggleState(true,juce::sendNotificationSync);CHECK(p->currentSettings().harmonyLock);
  hold->setToggleState(false,juce::sendNotificationSync);CHECK(!p->currentSettings().harmonyLock);
  auto* status=dynamic_cast<juce::Label*>(drumFind(*editor,"interpretation-status"));CHECK(status&&!b->isEnabled());
  CHECK(status->getBounds()==juce::Rectangle<int>(256,220,142,18));
  // One real message loop drives both editors and verifies status/history
  // changes without opening the drum view or calling an editor refresh API.
  for(auto state:{AS::searching,AS::waiting,AS::applied,AS::expired,AS::unavailable,AS::backUnavailable,AS::cancelled,AS::stopped,AS::ready}){
   sequence.steps.push_back([p,state]{p->alternativeStatus=static_cast<int>(state);p->alternativeHistory=state==AS::applied?1:0;});
   sequence.steps.push_back([status,b,state]{
    CHECK(status->getText().startsWith("SPIELART"));CHECK(b->isEnabled()==(state==AS::applied));
    if(state==AS::searching)CHECK(status->getText().endsWith(juce::String::fromUTF8("PRÜFT")));
    if(state==AS::waiting)CHECK(status->getText().endsWith("WARTET"));
    if(state==AS::applied)CHECK(status->getText().endsWith("OK"));
    if(state==AS::ready)CHECK(status->getText()=="SPIELART");
   });
  }
  sequence.steps.push_back([p]{p->automaticMaterial=true;p->alternativeHistory=1;});
  sequence.steps.push_back([=]{CHECK(status->getText()=="SPIELART"&&b->isEnabled());
   CHECK(a->getButtonText()=="ALTERNATIVE"&&b->getButtonText()==juce::String::fromUTF8("ZURÜCK"));CHECK(a->getBounds()==juce::Rectangle<int>(256,240,88,24));CHECK(b->getBounds()==juce::Rectangle<int>(348,240,50,24));
   CHECK(!a->getBounds().intersects(b->getBounds()));
   bool square=false;std::function<void(juce::Component&)> scan=[&](auto& c){if(dynamic_cast<MoodPad*>(&c)){CHECK(c.getWidth()==208&&c.getHeight()==208);square=true;}for(auto* child:c.getChildren())scan(*child);};scan(*editor);CHECK(square);
   a->onClick(); // Only a queued command: no GUI-side query/mutation of Generator.
   if(directory){juce::File folder(juce::String::fromUTF8(directory));folder.createDirectory();auto stream=folder.getChildFile(theme?"alternative-light.png":"alternative-dark.png").createOutputStream();CHECK(stream);juce::PNGImageFormat png;CHECK(png.writeImageToStream(editor->createComponentSnapshot(editor->getLocalBounds()),*stream));}
  });
 }
 sequence.startTimer(60);juce::MessageManager::getInstance()->runDispatchLoop();CHECK(sequence.index==sequence.steps.size());
 std::cout<<"Alternative GUI: both themes, timer-driven status/history, compact controls, 208x208 XYZ, queued command passed\n";return 0;
}
