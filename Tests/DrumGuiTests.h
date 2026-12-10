static juce::ComboBox* drumEnding(juce::Component& root){auto names=StromscoreProcessor::endingNames();if(auto* b=dynamic_cast<juce::ComboBox*>(&root))if(b->getNumItems()==names.size()&&b->getItemText(0)==names[0]&&b->getItemText(1)==names[1])return b;for(auto* child:root.getChildren())if(auto* b=drumEnding(*child))return b;return nullptr;}
static juce::Component* drumFind(juce::Component& root,const juce::String& id){if(root.getComponentID()==id)return &root;for(int i=0;i<root.getNumChildComponents();++i)if(auto* c=drumFind(*root.getChildComponent(i),id))return c;return nullptr;}
class DrumGuiCheck final:private juce::Timer {
 StromscoreProcessor processor;FakeHost host;std::unique_ptr<StromscoreEditor> editor;std::thread audio;
 std::atomic<bool> running{true};std::atomic<int> hits{0};Counts ledger;int frame=0;uint32_t viewRevision=0;juce::String directory;juce::MemoryBlock saved;
 juce::Component& find(const char* id){auto* c=drumFind(*editor,id);CHECK(c);return *c;}
 juce::TextButton& button(const char* id){auto* b=dynamic_cast<juce::TextButton*>(&find(id));CHECK(b);return *b;}
 juce::ComboBox& combo(const char* id){auto* c=dynamic_cast<juce::ComboBox*>(&find(id));CHECK(c);return *c;}
 void click(const char* id){waitingForClick=true;button(id).triggerClick();juce::MessageManager::callAsync([this]{waitingForClick=false;});}
 void shot(const char* name){if(directory.isEmpty())return;juce::File folder(directory);folder.createDirectory();auto stream=folder.getChildFile(name).createOutputStream();CHECK(stream);CHECK(stream->setPosition(0)&&stream->truncate().wasOk());juce::PNGImageFormat png;CHECK(png.writeImageToStream(editor->createComponentSnapshot(editor->getLocalBounds()),*stream));}
 void gridClick(int row,int col,bool right=false){auto& grid=find("drum-grid");const int length=processor.drums.document().settings.length;
  const juce::Point<float> pos((col+.5f)*grid.getWidth()/length,24+row*32+15.f);const auto time=juce::Time::getCurrentTime();
  juce::MouseEvent e(juce::Desktop::getInstance().getMainMouseSource(),pos,juce::ModifierKeys(right?juce::ModifierKeys::rightButtonModifier:juce::ModifierKeys::leftButtonModifier),1,0,0,0,0,&grid,&grid,time,pos,time,1,false);grid.mouseDown(e);}
public:
 explicit DrumGuiCheck(juce::String output):directory(std::move(output)){
  processor.setPlayHead(&host);processor.prepareToPlay(48000,128);setParam(processor,"aufbau",0);
  for(int i=1;i<=6;++i)setParam(processor, ("mute"+juce::String(i)).toRawUTF8(),1);
  editor.reset(dynamic_cast<StromscoreEditor*>(processor.createEditor()));CHECK(editor);editor->addToDesktop(0);editor->setVisible(true);
  audio=std::thread([this]{juce::AudioBuffer<float> data(2,128);juce::MidiBuffer midi;midi.ensureSize(262144);int64_t at=0;const auto clock=std::chrono::steady_clock::now();
   while(running){host.ppq=at/24000.;midi.clear();{NoCHeap heap;NoAllocations guard;processor.processBlock(data,midi);}collect(midi,ledger);
    for(auto e:midi)if(e.getMessage().isNoteOn()&&e.getMessage().getChannel()==10){CHECK((at+e.samplePosition)%6000==0);++hits;}
    at+=128;std::this_thread::sleep_until(clock+std::chrono::microseconds(at*1000000/48000));}
   host.playing=false;midi.clear();processor.processBlock(data,midi);collect(midi,ledger);
  });startTimer(100);
 }
 ~DrumGuiCheck()override{stopTimer();running=false;if(audio.joinable())audio.join();editor->removeFromDesktop();}
 bool passed=false;bool waitingForClick=false;
private:
 void timerCallback()override{
  if(waitingForClick)return;
  switch(frame++){
   case 0:{
    combo("fahrtStart").setText("4096",juce::sendNotificationSync);combo("fahrtTakte").setText("3072",juce::sendNotificationSync);combo("fahrtKurve").setSelectedId(4,juce::sendNotificationSync);
    CHECK(processor.apvts.getRawParameterValue("fahrtStart")->load()==4096&&processor.apvts.getRawParameterValue("fahrtTakte")->load()==3072);
    CHECK(processor.apvts.getParameter("fahrtStart")->getNormalisableRange().end==4096&&processor.apvts.getParameter("fahrtTakte")->getNormalisableRange().end==4096);
    CHECK(find("drum-global-mute").getY()==334&&find("drum-global-solo").getHeight()==20);
    CHECK(button("drum-global-mute").getButtonText()=="M"&&button("drum-global-solo").getButtonText()=="S");
    CHECK(!find("drum-global-mute").getBounds().intersects(find("scene-status").getBounds()));
    CHECK(combo("fahrtStart").getWidth()==68&&combo("fahrtTakte").getWidth()==68);
    LayerView* melody=nullptr;auto& body=find("music-body");for(int i=0;i<body.getNumChildComponents();++i)if(auto* v=dynamic_cast<LayerView*>(body.getChildComponent(i)))if(v->index==stromscore::kMelodie)melody=v;CHECK(melody);
    CHECK(find("drum-monitor-label").getRight()<=find("drum-global-mute").getX());
    CHECK(find("drum-global-mute").getRight()<find("drum-global-solo").getX());
    CHECK(find("drum-global-solo").getRight()<find("drum-midi-activity").getX());
    CHECK(drumEnding(*editor));
    CHECK(find("scene-finish").getRight()<drumEnding(*editor)->getX());
    CHECK(drumEnding(*editor)->getRight()<find("drum-monitor-label").getX());
    CHECK(!processor.drums.outputEnabled()&&!find("drum-editor").isVisible());click("drum-view-button");break;}
   case 2:CHECK(find("drum-editor").isShowing()&&!find("music-body").isShowing());CHECK(!processor.drums.outputEnabled());combo("drum-presets").setSelectedId(5,juce::sendNotificationSync);break;
   case 4:CHECK(processor.drums.document().settings.lanes[2].steps!=0);click("drum-enable");break;
   case 6:CHECK(processor.drums.outputEnabled()&&button("drum-view-button").getToggleState());gridClick(0,1);break;
   case 8:CHECK(processor.drums.document().settings.lanes[0].step(1)==1);gridClick(0,1,true);break;
   case 10:CHECK(processor.drums.document().settings.lanes[0].step(1)==2);combo("drum-length").setSelectedId(32,juce::sendNotificationSync);break;
   case 12:gridClick(11,31,true);break;
   case 14:CHECK(processor.drums.document().settings.lanes[11].step(31)==2);combo("drum-length").setSelectedId(16,juce::sendNotificationSync);break;
   case 16:CHECK(processor.drums.document().settings.lanes[11].step(31)==2);viewRevision=processor.drums.revision();click("drum-view-button");break;
   case 18:CHECK(!find("drum-editor").isShowing()&&find("music-body").isShowing());CHECK(processor.drums.revision()==viewRevision&&processor.drums.outputEnabled());click("drum-view-button");break;
   case 20:shot("drums-dark-16.png");combo("drum-length").setSelectedId(32,juce::sendNotificationSync);break;
   case 22:shot("drums-dark-32.png");processor.uiTheme=1;break;
   case 24:shot("drums-light-32.png");editor->setSize(1800,984);break;
   case 26:shot("drums-light-150.png");editor->setSize(600,328);break;
   case 28:shot("drums-light-50.png");editor->setSize(3600,1968);break;
   case 29:shot("drums-light-300.png");editor->setSize(1200,656);break;
   case 30:click("drum-clear");break;
   case 32:CHECK(find("drum-confirm").isVisible());CHECK(processor.drums.document().settings.lanes[11].step(31)==2);click("drum-cancel");break;
   case 34:CHECK(!find("drum-confirm").isVisible());click("drum-row-clear-11");break;
   case 36:click("drum-confirm");break;
   case 38:CHECK(processor.drums.document().settings.lanes[11].steps==0);dynamic_cast<juce::TextEditor&>(find("drum-name-0")).setText("Linn Kick",true);break;
   case 40:CHECK(processor.drums.document().names[0]=="Linn Kick");processor.getStateInformation(saved);click("drum-enable");break;
   case 42:CHECK(!processor.drums.outputEnabled()&&!button("drum-view-button").getToggleState());CHECK(find("drum-editor").isShowing());shot("drums-light-disabled.png");break;
   case 43:processor.setStateInformation(saved.getData(),static_cast<int>(saved.getSize()));break;
   case 45:CHECK(processor.drums.outputEnabled()&&button("drum-view-button").getToggleState());CHECK(find("drum-editor").isShowing());click("drum-enable");break;
   case 48:processor.uiTheme=0;setParam(processor,"szenenLaenge",64);processor.drums.edit([](auto& d){d.settings.enabled=true;});viewRevision=processor.drums.revision();click("drum-view-button");break;
   case 50:CHECK(find("music-body").isShowing());click("drum-global-mute");break;
   case 52:CHECK(dynamic_cast<juce::Label&>(find("scene-status")).getText().contains("64 T, Rest"));CHECK(button("drum-global-mute").getToggleState()&&!processor.drumOutputAudible());CHECK(button("drum-view-button").getToggleState());shot("drum-monitor-dark-muted.png");click("drum-global-solo");break;
   case 54:CHECK(button("drum-global-solo").getToggleState()&&processor.drumOutputAudible());shot("drum-monitor-dark-solo.png");processor.uiTheme=1;processor.getStateInformation(saved);break;
   case 56:click("drum-view-button");break;
   case 58:CHECK(find("drum-editor").isShowing()&&button("drum-global-mute").getToggleState()&&button("drum-global-solo").getToggleState());click("drum-view-button");break;
   case 60:CHECK(find("music-body").isShowing());shot("drum-monitor-light.png");editor->setSize(600,328);break;
   case 62:shot("drum-monitor-light-50.png");editor->setSize(3600,1968);break;
   case 64:shot("drum-monitor-light-300.png");editor->setSize(1200,656);click("drum-global-solo");break;
   case 66:CHECK(!processor.drumOutputAudible()&&button("drum-global-mute").getToggleState());click("drum-global-mute");break;
   case 68:CHECK(processor.drumOutputAudible());CHECK(processor.drums.revision()==viewRevision);processor.setStateInformation(saved.getData(),static_cast<int>(saved.getSize()));break;
   case 70:CHECK(button("drum-global-mute").getToggleState()&&button("drum-global-solo").getToggleState()&&processor.drumOutputAudible());setParam(processor,"drumMute",0);setParam(processor,"drumSolo",0);break;
   case 72:CHECK(!button("drum-global-mute").getToggleState()&&!button("drum-global-solo").getToggleState());shot("drum-monitor-light-resumed.png");break;
   case 74:running=false;audio.join();CHECK(!ledger.broken&&ledger.ons==ledger.offs&&hits>0);passed=true;stopTimer();juce::MessageManager::getInstance()->stopDispatchLoop();break;
   default:break;
  }
  // Native snapshot rendering may take longer than a timer interval. Do not
  // race queued button messages by catching up several test steps at once.
  if(isTimerRunning())startTimer(100);
 }
};
static int testDrumGui(const char* directory){auto check=std::make_unique<DrumGuiCheck>(directory?directory:"");juce::MessageManager::getInstance()->runDispatchLoop();CHECK(check->passed);std::cout<<"Real native drum GUI, both looks, resizing, mouse edits, confirmations and concurrent MIDI passed\n";return 0;}
