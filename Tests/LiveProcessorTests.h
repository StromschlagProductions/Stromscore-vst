// Actual processor host, no musical simulator. Node drives its real loopback endpoint.
static int runLiveHost(const char* directory)
{
 struct Host final:juce::Timer {
  juce::File directory;StromscoreProcessor p,q;FakeHost a,b;juce::AudioBuffer<float> audio{2,480};juce::MidiBuffer midi;Counts ledger[2];
  std::unique_ptr<juce::AudioProcessorEditor> editor;bool done=false,freezeAudio=false;int status=0;
  explicit Host(const juce::File& dir):directory(dir){
   directory.createDirectory();a.numerator=b.numerator=4;a.denominator=b.denominator=4;
   p.setPlayHead(&a);q.setPlayHead(&b);p.prepareToPlay(48000,480);q.prepareToPlay(48000,480);midi.ensureSize(131072);
   for(auto* processor:{&p,&q}){setParam(*processor,"aufbau",0);setParam(*processor,"intensitaet",.75f);setParam(*processor,"faerbung",.45f);setParam(*processor,"unruhe",.65f);setParam(*processor,"melodie",1);}
   juce::String error;CHECK(p.loadCustomField(juce::File(STROMSCORE_TEST_SOURCE_DIR).getChildFile("docs/development/4.0/auftrag08/validation/BEST_OF_TEST.stromscore-field"),error));
   auto library=p.customLibrary();library.fields.erase(library.fields.begin());library.active=0;auto second=library.fields[0];second.name="Zweites Feld";library.fields.push_back(second);CHECK(p.replaceCustomLibrary(library,error));
   directory.getChildFile("geometry.json").replaceWithText(p.customFieldDescription());
   editor.reset(p.createEditor());
   p.setLiveEnabled(true,directory.getChildFile("first"));q.setLiveEnabled(true,directory.getChildFile("second"));
   startTimer(10);
  }
  ~Host()override{stopTimer();for(int i=0;i<2;++i){auto& proc=i?q:p;auto& host=i?b:a;host.playing=false;midi.clear();proc.processBlock(audio,midi);collect(midi,ledger[i]);CHECK(!ledger[i].broken&&ledger[i].ons==ledger[i].offs);proc.setLiveEnabled(false);proc.setPlayHead(nullptr);}}
  void timerCallback()override{
   if(directory.getChildFile("stop").exists()){done=true;stopTimer();juce::MessageManager::getInstance()->stopDispatchLoop();return;}
   const auto action=directory.getChildFile("local.json");
   if(action.existsAsFile()){
    const auto request=juce::JSON::parse(action.loadFileAsString());action.deleteFile();
    if(request["type"].toString()=="parameter")setParam(p,request["id"].toString().toRawUTF8(),float(double(request["value"])));
    if(request["type"].toString()=="midi"){midi.clear();midi.addEvent(juce::MidiMessage::controllerEvent(1,int(request["cc"]),int(request["value"])),0);{NoAllocations c;NoCHeap heap;p.processBlock(audio,midi);}collect(midi,ledger[0]);a.ppq+=.02;}
    if(request["type"].toString()=="stall"){directory.getChildFile("stalling").replaceWithText("true");juce::Thread::sleep(1000);}
    if(request["type"].toString()=="transport"){a.playing=bool(request["playing"]);if(request.hasProperty("ppq"))a.ppq=double(request["ppq"]);}
    if(request["type"].toString()=="reorderFields"){auto library=p.customLibrary();std::swap(library.fields[0],library.fields[1]);library.active=1-library.active;juce::String error;CHECK(p.replaceCustomLibrary(library,error));}
    if(request["type"].toString()=="freeze")freezeAudio=bool(request["value"]);
    if(request["type"].toString()=="disable")p.setLiveEnabled(false);
   }
   if(!freezeAudio)for(int speed=0;speed<8;++speed)for(int i=0;i<2;++i){auto& proc=i?q:p;auto& host=i?b:a;
    if(proc.alternativeStatus.load()==int(stromscore::composition::AlternativeStatus::searching)&&!proc.interpretationSearchFinished())continue;
    midi.clear();{NoAllocations c;NoCHeap heap;proc.processBlock(audio,midi);}collect(midi,ledger[i]);if(host.playing)host.ppq+=.02;
   }
   p.serviceLive();q.serviceLive();
   // Actual APVTS attachments, not a separately mirrored remote widget.
   std::function<void(juce::Component&)> check=[&](juce::Component& c){
    if(c.getComponentID()=="density"){auto* s=dynamic_cast<juce::Slider*>(&c);CHECK(s&&std::abs(s->getValue()-p.apvts.getRawParameterValue("dichte")->load())<1.e-5);}
    if(c.getComponentID()=="harmony-lock"){auto* button=dynamic_cast<juce::Button*>(&c);CHECK(button&&button->getToggleState()==(p.apvts.getRawParameterValue("harmonyLock")->load()>=.5f));}
    for(auto* child:c.getChildren())check(*child);
   };check(*editor);
  }
 };
 Host host{juce::File(directory)};juce::MessageManager::getInstance()->runDispatchLoop();return host.status;
}
static int testLiveNeutrality(){
 using Row=std::tuple<long long,int,int,int,int>;using namespace stromscore;
 const auto dir=juce::File::getSpecialLocation(juce::File::tempDirectory).getNonexistentChildFile("stromscore-live-neutrality",{},true);dir.createDirectory();
 for(int style=0;style<8;++style){
  StromscoreProcessor plain,linked;FakeHost a,b;a.numerator=b.numerator=4;a.denominator=b.denominator=4;
  auto setup=[&](StromscoreProcessor& p,FakeHost& host){p.setPlayHead(&host);p.prepareToPlay(48000,512);setParam(p,"komponist",style);setParam(p,"aufbau",0);setParam(p,"faerbung",.45f);setParam(p,"intensitaet",.8f);setParam(p,"unruhe",.65f);setParam(p,"swing",.6f);setParam(p,"dynamikCc",1);setParam(p,"melodie",1);};setup(plain,a);setup(linked,b);linked.setLiveEnabled(true,dir);
  CHECK(linked.liveState()["version"].toString()==juce::String(PLUGIN_VERSION_TEXT));
  // An authenticated real TCP peer observes without issuing any commands.
  for(int n=0;!linked.liveDescriptor().existsAsFile()&&n<200;++n)juce::Thread::sleep(5);
  CHECK(linked.liveDescriptor().existsAsFile());const auto descriptor=juce::JSON::parse(linked.liveDescriptor().loadFileAsString());
  juce::StreamingSocket peer;CHECK(peer.connect("127.0.0.1",int(descriptor["port"]),1000));juce::String line;
  for(int n=0;!line.containsChar('\n')&&n<200;++n){if(peer.waitUntilReady(true,5)>0){char b[1024];const int count=peer.read(b,sizeof(b),false);if(count>0)line+=juce::String::fromUTF8(b,count);}}
  const auto hello=juce::JSON::parse(line.trim());CHECK(hello["type"].toString()=="hello");
  juce::DynamicObject::Ptr auth=new juce::DynamicObject;auth->setProperty("schema",stromscore::live::schema);auth->setProperty("type","auth");auth->setProperty("instanceId",descriptor["instanceId"]);auth->setProperty("session",hello["session"]);auth->setProperty("token",descriptor["token"]);
  const auto frame=juce::JSON::toString(auth.get(),true)+"\n";CHECK(peer.write(frame.toRawUTF8(),int(frame.getNumBytesAsUTF8()))>0);
  for(int n=0;!linked.liveConnectionInfo().contains("Verbunden")&&n<200;++n)juce::Thread::sleep(5);
  CHECK(linked.liveConnectionInfo().contains("Verbunden"));
  juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer x,y;x.ensureSize(131072);y.ensureSize(131072);Counts lx,ly;
  auto rows=[](const juce::MidiBuffer& m){std::vector<Row> result;for(auto event:m){const auto data=event.getMessage();if(data.isNoteOnOrOff())result.emplace_back(event.samplePosition,data.isNoteOn()?1:0,data.getChannel(),data.getNoteNumber(),data.isNoteOn()?data.getVelocity():0);else if(data.isController())result.emplace_back(event.samplePosition,2,data.getChannel(),data.getControllerNumber(),data.getControllerValue());}return result;};
  for(int at=0;at<16*96000;at+=512){a.ppq=b.ppq=(at>=8*96000?at-4*96000:at)/24000.;x.clear();y.clear();
   {NoAllocations c;NoCHeap heap;plain.processBlock(audio,x);linked.processBlock(audio,y);}CHECK(rows(x)==rows(y));collect(x,lx);collect(y,ly);
   if(at%48000==0)linked.serviceLive();
  }
  a.playing=b.playing=false;x.clear();y.clear();plain.processBlock(audio,x);linked.processBlock(audio,y);CHECK(rows(x)==rows(y));collect(x,lx);collect(y,ly);CHECK(!lx.broken&&!ly.broken&&lx.ons==lx.offs&&ly.ons==ly.offs);
  peer.close();linked.setLiveEnabled(false);plain.setPlayHead(nullptr);linked.setPlayHead(nullptr);
 }
 dir.deleteRecursively();std::cout<<"LIVE: eight full MIDI/CC neutrality renders, loop, stop, enabled observer, callback heap guards passed\n";return 0;
}
