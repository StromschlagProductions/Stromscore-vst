static int testXmasProcessor(){
 using namespace stromscore;using namespace stromscore::composition;
 CHECK(StromscoreProcessor::profileNames().size()==12);CHECK(StromscoreProcessor::profileNames()[9]=="X-MAS");CHECK(StromscoreProcessor::profileNames()[customStyleIndex]=="CUSTOM");
 // Actual selector, project restore, and former CUSTOM migration.
 {auto p=std::make_unique<StromscoreProcessor>();setParam(*p,"komponist",9);CHECK(p->currentSettings().profile==ProfileId::xmas&&!p->currentSettings().customField);
  juce::MemoryBlock state;p->getStateInformation(state);auto restored=std::make_unique<StromscoreProcessor>();restored->setStateInformation(state.getData(),int(state.getSize()));CHECK(restored->currentSettings().profile==ProfileId::xmas&&!restored->currentSettings().customField);
  auto tree=juce::ValueTree::fromXml(*juce::AudioProcessor::getXmlFromBinary(state.getData(),int(state.getSize())));tree.setProperty("styleSchema",5,nullptr);auto xml=tree.createXml();juce::AudioProcessor::copyXmlToBinary(*xml,state);restored->setStateInformation(state.getData(),int(state.getSize()));CHECK(restored->currentSettings().customField);}
 // New optional source dynamics persist independently per instance and preserve routing.
 {auto p=std::make_unique<StromscoreProcessor>();p->drums.edit([](auto& d){d.settings.lanes[4].note=78;d.settings.lanes[4].velocity=93;d.settings.lanes[4].mute=true;d.names[4]="Meine Schellen";CHECK(stromscore::drums::applyAuthoredPreset(d.settings,0,4));});
  const auto before=p->drums.document();juce::MemoryBlock state;p->getStateInformation(state);auto r=std::make_unique<StromscoreProcessor>();r->setStateInformation(state.getData(),int(state.getSize()));const auto after=r->drums.document();CHECK(after.settings.lanes[4].stepVelocity==before.settings.lanes[4].stepVelocity&&after.settings.lanes[4].note==78&&after.settings.lanes[4].mute&&after.names[4]=="Meine Schellen");CHECK(r->drums.document().settings.lanes[0].steps==0);}
 using Row=std::tuple<long long,int,int,int,int>;int cases=0;
 struct Path{const char* name;float x,y,toX,toY;bool drive;};
 const Path paths[]={{"01-schneestille",.06f,.03f,.06f,.03f,false},{"02-magie",.6f,.08f,.9f,.3f,true},{"03-melancholie",.16f,.12f,.5f,.2f,true},{"04-festlichkeit",.94f,.74f,.94f,.74f,false},{"05-unruhe",.65f,.2f,.65f,.2f,false},{"06-feldfahrt",.04f,.04f,.96f,.96f,true},{"07-winterabenteuer",.55f,.92f,.55f,.92f,false},{"08-maerchen",.3f,.04f,.65f,.38f,true}};
 for(const auto& path:paths)for(float swing:{0.f,.6f}){
  auto processor=std::make_unique<StromscoreProcessor>();auto& p=*processor;FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;host.playing=false;p.setPlayHead(&host);p.prepareToPlay(48000,512);
  setParam(p,"komponist",9);setParam(p,"aufbau",0);setParam(p,"szenenLaenge",0);setParam(p,"wurf",23);setParam(p,"key",2);setParam(p,"faerbung",path.x);setParam(p,"intensitaet",path.y);setParam(p,"unruhe",std::string(path.name)=="05-unruhe"?1.f:0.f);setParam(p,"swing",swing);setParam(p,"melodie",1);setParam(p,"motiv",1);setParam(p,"melodieMotiv",1);setParam(p,"dynamikCc",1);
  if(path.drive){setParam(p,"fahrtX",path.toX);setParam(p,"fahrtY",path.toY);setParam(p,"fahrtTakte",12);setParam(p,"fahrtStart",1);setParam(p,"fahrt",1);}
  juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer midi;midi.ensureSize(65536);p.processBlock(audio,midi);
  auto file=p.renderMidiFile(32);auto input=file.createInputStream();juce::MidiFile smf;CHECK(input&&smf.readFrom(*input,false));CHECK(smf.getTimeFormat()==960);
  std::vector<Row> exported,live;auto add=[](auto& rows,const juce::MidiMessage& m,long long tick){if(m.isNoteOnOrOff())rows.emplace_back(tick,m.isNoteOn()?1:0,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0);else if(m.isController()&&!m.isAllNotesOff())rows.emplace_back(tick,2,m.getChannel(),m.getControllerNumber(),m.getControllerValue());};
  for(int tr=0;tr<smf.getNumTracks();++tr)for(int i=0;i<smf.getTrack(tr)->getNumEvents();++i){auto m=smf.getTrack(tr)->getEventPointer(i)->message;add(exported,m,std::llround(m.getTimeStamp()));}
  if(const char* root=std::getenv("STROMSCORE_XMAS_LISTENING")){const juce::File folder{juce::String(root)};CHECK(folder.createDirectory().wasOk());CHECK(file.copyFileTo(folder.getChildFile(juce::String(path.name)+(swing>0?"-swing.mid":"-straight.mid"))));}
  input.reset();
  if(swing==0)if(const char* root=std::getenv("STROMSCORE_XMAS_LISTENING")){
   setParam(p,"komponist",0);auto neutral=p.renderMidiFile(32);const juce::File folder{juce::String(root)};CHECK(neutral.copyFileTo(folder.getChildFile(juce::String(path.name)+"-A-Neutral.mid")));neutral.deleteFile();setParam(p,"komponist",9);
  }
  host.playing=true;Counts ledger;constexpr int total=32*115200;for(int at=0;at<total;at+=512){host.ppq=at/28800.;midi.clear();{NoAllocations cpp;NoCHeap heap;p.processBlock(audio,midi);}collect(midi,ledger);for(auto event:midi)add(live,event.getMessage(),std::llround((at+event.samplePosition)/30.));}
  host.playing=false;midi.clear();p.processBlock(audio,midi);collect(midi,ledger);for(auto event:midi)add(live,event.getMessage(),total/30);p.setPlayHead(nullptr);CHECK(!ledger.broken&&ledger.ons>0);for(auto n:ledger.open)CHECK(n.second==0);std::sort(live.begin(),live.end());std::sort(exported.begin(),exported.end());CHECK(live==exported);file.deleteFile();++cases;
 }
 // Switches, stopped changes, warm seek/loop and user range/transpose use the same real processor.
 for(int theme=0;theme<2;++theme){auto p=std::make_unique<StromscoreProcessor>();p->uiTheme.store(theme);setParam(*p,"komponist",9);std::unique_ptr<juce::AudioProcessorEditor> editor(p->createEditor());CHECK(editor);editor->setVisible(true);}
 // The source catalog can exceed the eight-row custom editor. Exercise real
 // natural selection plus timer-driven GUI updates for all nine H46 chips.
 for(int theme=0;theme<2;++theme){auto p=std::make_unique<StromscoreProcessor>();p->uiTheme.store(theme);FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;p->setPlayHead(&host);p->prepareToPlay(48000,512);setParam(*p,"komponist",9);setParam(*p,"aufbau",0);setParam(*p,"faerbung",.68f);setParam(*p,"intensitaet",.66f);setParam(*p,"unruhe",0);juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer midi;
  bool nine=false;for(int seed=1;seed<=64&&!nine;++seed){setParam(*p,"wurf",float(seed));host.playing=true;host.ppq=0;midi.clear();p->processBlock(audio,midi);const int index=p->wendung.load();nine=index>=0&&wendungAt(GenreScore,index,ProfileId::xmas).n==9;if(!nine){host.playing=false;midi.clear();p->processBlock(audio,midi);}}CHECK(nine);
  std::unique_ptr<juce::AudioProcessorEditor> editor(p->createEditor());editor->setVisible(true);ChordDisplay* display=nullptr;std::function<void(juce::Component&)> find=[&](auto& c){if(auto* d=dynamic_cast<ChordDisplay*>(&c))display=d;for(auto* child:c.getChildren())find(*child);};find(*editor);CHECK(display);for(int wait=0;display->numChips!=9&&wait<100;++wait){juce::Thread::sleep(10);juce::Timer::callPendingTimersSynchronously();}if(display->numChips!=9)std::cerr<<"Xmas GUI: playing="<<p->hostPlaying.load()<<" w="<<p->wendung.load()<<" profile="<<int(p->currentSettings().profile)<<" chips="<<display->numChips<<" displayPlaying="<<display->playing<<"\n";CHECK(display&&display->numChips==9&&display->chips[8].isNotEmpty());auto image=display->createComponentSnapshot(display->getLocalBounds());CHECK(image.isValid());host.playing=false;midi.clear();p->processBlock(audio,midi);p->setPlayHead(nullptr);
 }
 std::cout<<"X-MAS real selector/state/CUSTOM migration, 16 actual MIDI+CC live/export comparisons, both GUI themes passed\n";return 0;
}
