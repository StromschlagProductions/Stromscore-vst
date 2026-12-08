static int testCustomJamProcessor(){
 using namespace stromscore;using Event=std::tuple<long long,int,int,int,int>;
 auto run=[](StromscoreProcessor& p,int bars,int block){
  p.prepareToPlay(48000,block);FakeHost host;host.numerator=4;host.denominator=4;p.setPlayHead(&host);
  juce::AudioBuffer<float> audio(2,block);juce::MidiBuffer midi;midi.ensureSize(65536);Counts ledger;std::vector<Event> notes;
  auto record=[&](long long at){for(auto meta:midi){const auto m=meta.getMessage();if(m.isNoteOnOrOff())notes.emplace_back(at+meta.samplePosition,m.isNoteOn()?1:0,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0);else if(m.isController()&&!m.isAllNotesOff())notes.emplace_back(at+meta.samplePosition,2,m.getChannel(),m.getControllerNumber(),m.getControllerValue());}};
  const int total=bars*96000;for(int at=0;at<total;){const int n=std::min(block,total-at);host.ppq=at/24000.;audio.setSize(2,n,false,false,true);midi.clear();{NoCHeap heap;NoAllocations guard;p.processBlock(audio,midi);}record(at);collect(midi,ledger);at+=n;}
  host.playing=false;midi.clear();p.processBlock(audio,midi);record(total);collect(midi,ledger);CHECK(!ledger.broken&&ledger.ons==ledger.offs);p.setPlayHead(nullptr);return notes;
 };
 // A positive extra knob in normal styles is a musical no-op, including CC.
 for(int style=0;style<8;++style){StromscoreProcessor p;setParam(p,"aufbau",0);setParam(p,"komponist",style);setParam(p,"intensitaet",.78f);setParam(p,"unruhe",.65f);setParam(p,"dynamikCc",1);
  setParam(p,"customUnruhe",0);const auto before=run(p,16,512);setParam(p,"customUnruhe",1);CHECK(run(p,16,512)==before);CHECK(p.currentSettings().z==.65f);
 }
 auto p=std::make_unique<StromscoreProcessor>();juce::String error;CHECK(p->loadCustomField(juce::File(STROMSCORE_TEST_SOURCE_DIR).getChildFile("docs/development/4.0/auftrag08/validation/BEST_OF_TEST.stromscore-field"),error));
 const auto l=p->customLibrary();const auto immutable=stromscore::customstyle::libraryState(l).toXmlString();CHECK(l.fields[l.active].points.size()==8);
 setParam(*p,"komponist",static_cast<float>(stromscore::composition::customStyleIndex));setParam(*p,"aufbau",0);setParam(*p,"unruhe",0);setParam(*p,"dichte",1);
 CHECK(p->apvts.getParameter("customUnruhe")->getText(.525f,32)=="90.5");
 CHECK(std::abs(p->apvts.getParameter("customUnruhe")->getValueForText("90.5")-.525f)<.0001f);
 CHECK(std::abs(p->apvts.getParameter("customUnruhe")->getValueForText("90,5")-.525f)<.0001f);
 int changed=0;
 for(const auto& point:l.fields[l.active].points){setParam(*p,"faerbung",point.x);setParam(*p,"intensitaet",point.y);setParam(*p,"customUnruhe",0);const auto before=run(*p,16,512);CHECK(p->customMaterialInUse().id==point.material.id);
  setParam(*p,"customUnruhe",1);const auto after=run(*p,16,512);CHECK(p->customMaterialInUse().id==point.material.id);CHECK(p->currentSettings().favorite.id==point.material.id&&p->currentSettings().z==0);if(after!=before)++changed;
  CHECK(run(*p,16,128)==after);CHECK(stromscore::customstyle::libraryState(p->customLibrary()).toXmlString()==immutable);
 }
 CHECK(changed>0); // Actual automatic plugin output, no forced catalog index.
 setParam(*p,"customUnruhe",.73f);setParam(*p,"unruhe",.24f);p->customJam=true;
 juce::MemoryBlock state;p->getStateInformation(state);StromscoreProcessor q;q.setStateInformation(state.getData(),int(state.getSize()));CHECK(q.customJam.load()&&q.currentSettings().customUnrest==.73f&&q.currentSettings().z==.24f);
 setParam(q,"komponist",0);CHECK(q.currentSettings().z==.24f&&q.currentSettings().customUnrest==.73f);setParam(q,"komponist",static_cast<float>(stromscore::composition::customStyleIndex));
 // New additive LIVE command never aliases z; rejection remains atomic.
 const auto live=q.liveState();CHECK(live["capabilities"]["customUnrest"]==juce::var(true));
 // Positive performance changes and seek/loop while the real transport keeps running.
 {FakeHost host;host.numerator=4;host.denominator=4;q.setPlayHead(&host);q.prepareToPlay(48000,512);juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer midi;midi.ensureSize(65536);Counts ledger;
  const auto point=l.fields[l.active].points.front();setParam(q,"faerbung",point.x);setParam(q,"intensitaet",point.y);setParam(q,"umfang1",1);setParam(q,"tief1",60);setParam(q,"hoch1",84);
  for(int at=0;at<16*96000;at+=512){host.ppq=at/24000.;if(at>=8*96000)host.ppq-=16.;if(at>=12*96000)host.ppq-=16.;
   setParam(q,"customUnruhe",float((at/24000)%5)/4);setParam(q,"mute1",at>=4*96000&&at<6*96000?1:0);setParam(q,"solo2",at>=6*96000&&at<8*96000?1:0);
   midi.clear();{NoCHeap heap;NoAllocations guard;q.processBlock(audio,midi);}collect(midi,ledger);CHECK(q.customMaterialInUse().id==point.material.id);
   for(auto meta:midi){const auto m=meta.getMessage();if(m.isNoteOn()&&m.getChannel()==q.currentSettings().channel[OutPadShort]){CHECK(m.getNoteNumber()>=60&&m.getNoteNumber()<=84);CHECK(!(at>=4*96000&&at<8*96000));}}
  }
  host.playing=false;midi.clear();q.processBlock(audio,midi);collect(midi,ledger);CHECK(!ledger.broken&&ledger.ons==ledger.offs);q.setPlayHead(nullptr);setParam(q,"mute1",0);setParam(q,"solo2",0);setParam(q,"umfang1",0);
 }
 // Actual processor/SMF note and controller parity at positive custom tension.
 setParam(q,"dynamikCc",1);const auto file=q.renderMidiFile(8);auto stream=file.createInputStream();juce::MidiFile mf;CHECK(stream&&mf.readFrom(*stream));std::vector<Event> exported;
 for(int tr=0;tr<mf.getNumTracks();++tr)for(int e=0;e<mf.getTrack(tr)->getNumEvents();++e){const auto m=mf.getTrack(tr)->getEventPointer(e)->message;const auto at=std::llround(m.getTimeStamp())*25;if(m.isNoteOnOrOff())exported.emplace_back(at,m.isNoteOn()?1:0,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0);else if(m.isController()&&!m.isAllNotesOff())exported.emplace_back(at,2,m.getChannel(),m.getControllerNumber(),m.getControllerValue());}
 auto heard=run(q,8,512);std::sort(heard.begin(),heard.end());std::sort(exported.begin(),exported.end());CHECK(heard==exported);file.deleteFile();
 std::cout<<"Custom Jam: eight normal styles unchanged, eight immutable custom sources, actual tension "<<changed<<"/8, block/ownership, state, additive LIVE and actual export passed\n";return 0;
}
static int testCustomJamGui(const char* directory){
 struct Check final:juce::Timer{
  Revision11Pointer mouse;std::vector<std::function<void()>> steps;size_t index=0;
  std::unique_ptr<StromscoreProcessor> p;std::unique_ptr<StromscoreEditor> editor;juce::String before,directory;int theme=0;
  FakeHost host;juce::AudioBuffer<float> audio{2,512};juce::MidiBuffer midi;Counts ledger;bool hostRunning=false;
  juce::Component* find(const char* id){return drumFind(*editor,id);}
  CustomFieldCanvas* canvas(){auto* c=dynamic_cast<CustomFieldCanvas*>(find("custom-canvas"));CHECK(c);return c;}
  void move(float x,float y){auto* c=canvas();mouse.move(c->localPointToGlobal(juce::Point<int>{juce::roundToInt(12+x*(c->getWidth()-24)),juce::roundToInt(c->getHeight()-12-y*(c->getHeight()-24))}));}
  explicit Check(const char* path):directory(path?juce::String::fromUTF8(path):juce::String{}){
   for(int mode=0;mode<2;++mode){
    steps.push_back([this,mode]{theme=mode;p=std::make_unique<StromscoreProcessor>();p->uiTheme=mode;juce::String error;CHECK(p->loadCustomField(juce::File(STROMSCORE_TEST_SOURCE_DIR).getChildFile("docs/development/4.0/auftrag08/validation/BEST_OF_TEST.stromscore-field"),error));setParam(*p,"unruhe",.23f);
     editor.reset(dynamic_cast<StromscoreEditor*>(p->createEditor()));editor->addToDesktop(0);editor->setTopLeftPosition(8,8);editor->setSize(mode?1000:960,mode?547:525);editor->setVisible(true);editor->toFront(true);editor->getPeer()->grabFocus();mouse.button(false);
    });steps.push_back([]{});
    steps.push_back([this]{mouse.click(*find("custom-view-button"));});steps.push_back([]{});
    steps.push_back([this]{CHECK(!canvas()->jam);before=stromscore::customstyle::libraryState(p->customLibrary()).toXmlString();mouse.click(*find("custom-jam"));});steps.push_back([]{});
    steps.push_back([this]{CHECK(canvas()->jam&&p->currentSettings().customField&&!p->hostPlaying.load());CHECK(!find("custom-add")->isEnabled()&&!find("custom-new-field")->isEnabled());
     setParam(*p,"aufbau",0);host.ppq=0;host.playing=true;host.numerator=4;host.denominator=4;ledger={};midi.ensureSize(65536);p->setPlayHead(&host);p->prepareToPlay(48000,512);hostRunning=true;move(.2f,.25f);mouse.button(true);});
    steps.push_back([this]{move(.76f,.64f);});
    for(int n=0;n<5;++n)steps.push_back([]{});
    steps.push_back([this]{mouse.button(false);});steps.push_back([]{});
    steps.push_back([this]{const auto s=p->currentSettings();CHECK(std::abs(s.x-.76f)<.01f&&std::abs(s.y-.64f)<.01f);CHECK(stromscore::customstyle::libraryState(p->customLibrary()).toXmlString()==before);
     juce::MouseWheelDetails w;w.deltaY=.16f;canvas()->mouseWheelMove(juce::MouseEvent(juce::Desktop::getInstance().getMainMouseSource(),{},juce::ModifierKeys{},1,0,0,0,0,canvas(),canvas(),juce::Time::getCurrentTime(),{},juce::Time::getCurrentTime(),1,false),w);
    });steps.push_back([]{});
    steps.push_back([this]{CHECK(std::abs(p->currentSettings().customUnrest-.2f)<.001f&&p->currentSettings().z==.23f);auto* knob=dynamic_cast<juce::Slider*>(find("custom-unrest"));CHECK(knob&&std::abs(knob->getValue()-.2)<.001&&knob->getTextFromValue(0)=="80"&&knob->getTextFromValue(1)=="100"&&knob->getTextFromValue(.8)=="96");CHECK(std::abs(knob->getValueFromText("90")-.5)<.001);CHECK(p->apvts.getParameter("customUnruhe")->getText(.5f,32)=="90");knob->setValue(.8,juce::sendNotificationSync);});steps.push_back([]{});
    steps.push_back([this]{CHECK(std::abs(canvas()->unrest-.8f)<.001f&&canvas()->playing&&canvas()->sounding!=0);CHECK(canvas()->field.points[canvas()->target()].material.id!=canvas()->sounding);auto* close=find("custom-close");CHECK(close->getHeight()==26);if(directory.isNotEmpty()){juce::File dir(directory);dir.createDirectory();auto image=editor->createComponentSnapshot(editor->getLocalBounds(),true,1.f);juce::FileOutputStream stream(dir.getChildFile(theme?"custom-jam-light.png":"custom-jam-dark.png"));CHECK(stream.setPosition(0)&&stream.truncate().wasOk());juce::PNGImageFormat{}.writeImageToStream(image,stream);}mouse.click(*close);});steps.push_back([]{});
    steps.push_back([this]{mouse.click(*find("custom-view-button"));});steps.push_back([]{});
    steps.push_back([this]{CHECK(canvas()->jam);auto* fields=dynamic_cast<juce::ComboBox*>(find("custom-fields"));CHECK(fields&&fields->isEnabled());fields->setSelectedId(1,juce::sendNotificationSync);CHECK(canvas()->field.points.empty());fields->setSelectedId(2,juce::sendNotificationSync);CHECK(canvas()->field.points.size()==8);mouse.click(*find("custom-edit"));});steps.push_back([]{});
    steps.push_back([this]{CHECK(!canvas()->jam&&find("custom-add")->isEnabled()&&find("custom-new-field")->isEnabled());CHECK(stromscore::customstyle::libraryState(p->customLibrary()).toXmlString()==before);mouse.click(*find("custom-close"));});steps.push_back([]{});
    steps.push_back([this]{MoodPad* pad=nullptr;std::function<void(juce::Component&)> scan=[&](juce::Component& c){if(auto* m=dynamic_cast<MoodPad*>(&c))pad=m;for(auto* child:c.getChildren())scan(*child);};scan(*editor);CHECK(pad&&std::abs(pad->z-.8f)<.001f);setParam(*p,"komponist",0);});steps.push_back([]{});
    steps.push_back([this]{CHECK(p->currentSettings().z==.23f);ChordDisplay* bars=nullptr;std::function<void(juce::Component&)> scan=[&](juce::Component& c){if(auto* b=dynamic_cast<ChordDisplay*>(&c))bars=b;for(auto* child:c.getChildren())scan(*child);};scan(*editor);CHECK(bars);
     bars->onBarStart(2);setParam(*p,"komponist",static_cast<float>(stromscore::composition::customStyleIndex));bars->onBar(2,.31f);bars->onBarEnd(2);CHECK(p->currentSettings().z==.31f&&p->currentSettings().customUnrest==.8f);
     hostRunning=false;host.playing=false;midi.clear();p->processBlock(audio,midi);collect(midi,ledger);CHECK(!ledger.broken&&ledger.ons==ledger.offs);p->setPlayHead(nullptr);editor.reset();p.reset();});
   }startTimer(250);
  }
  void timerCallback()override{if(hostRunning){midi.clear();{NoCHeap heap;NoAllocations guard;p->processBlock(audio,midi);}collect(midi,ledger);host.ppq+=512/24000.;}steps[index++]();if(index==steps.size()){stopTimer();juce::MessageManager::getInstance()->stopDispatchLoop();}}
 } check(directory);juce::MessageManager::getInstance()->runDispatchLoop();
 std::cout<<"Custom Jam GUI: native EDIT/JAM/XY drag, wheel/knob, immutability, main-view position and normal z, two themes/scales passed\n";return 0;
}
