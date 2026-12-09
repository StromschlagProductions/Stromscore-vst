static int testArticulationProcessor(const char* screenshots){
 using namespace stromscore;using Row=std::tuple<long long,int,int,int,int>;
 int technicalAttacks=0;
 for(int style:{0,11})for(float swing:{0.f,.27f})for(bool drums:{false,true}){
  auto p=std::make_unique<StromscoreProcessor>();FakeHost h;h.bpm=120;h.numerator=4;h.denominator=4;p->setPlayHead(&h);p->prepareToPlay(48000,127);
  for(const char* id:{"orchestralColours","colourEnabled1","colourEnabled2","colourEnabled3","colourEnabled4","melodie","motiv","melodieMotiv","dynamikCc"})setParam(*p,id,1);
  setParam(*p,"komponist",float(style));setParam(*p,"wurf",23);setParam(*p,"aufbau",0);setParam(*p,"swing",swing);setParam(*p,"faerbung",.17f);setParam(*p,"intensitaet",.335f);setParam(*p,"unruhe",0);
  setParam(*p,"umfang9",1);setParam(*p,"tief9",48);setParam(*p,"hoch9",84);
  auto config=p->articulations.document();for(auto& c:config.settings){c.automatic=true;c.leadMs=drums?10:0;}CHECK(p->articulations.replace(config));CHECK(p->currentSettings().articulations[0].automatic);
  if(drums)p->drums.edit([](auto& d){d.settings.enabled=true;d.settings.lanes[0].steps=0x5555u;});
  auto append=[](auto& rows,const juce::MidiMessage& m,long long tick){if(m.isNoteOnOrOff())rows.emplace_back(tick,m.isNoteOn()?1:0,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0);else if(m.isController()&&!m.isAllNotesOff())rows.emplace_back(tick,2,m.getChannel(),m.getControllerNumber(),m.getControllerValue());};
  std::vector<Row> live,exported;auto file=p->renderMidiFile(8);auto stream=file.createInputStream();juce::MidiFile mf;CHECK(stream&&mf.readFrom(*stream));
  for(int t=0;t<mf.getNumTracks();++t){const auto* track=mf.getTrack(t);for(int e=0;e<track->getNumEvents();++e){const auto& m=track->getEventPointer(e)->message;append(exported,m,std::llround(m.getTimeStamp()));
    if(m.isNoteOn()&&m.getNoteNumber()<=6&&m.getChannel()>=12){++technicalAttacks;CHECK(m.getNoteNumber()<=3);for(int prior=e-1;prior>=0&&track->getEventPointer(prior)->message.getTimeStamp()==m.getTimeStamp();--prior){const auto& a=track->getEventPointer(prior)->message;CHECK(!a.isNoteOn()||a.getNoteNumber()<=6);}}}}
  juce::AudioBuffer<float> audio(2,127);juce::MidiBuffer midi;midi.ensureSize(65536);Counts counts;
  for(int at=0;at<32*24000;){const int n=std::min(127,32*24000-at);audio.setSize(2,n,false,false,true);h.ppq=at/24000.;midi.clear();{NoAllocations guard;NoCHeap c;p->processBlock(audio,midi);}collect(midi,counts);for(auto e:midi)append(live,e.getMessage(),std::llround((at+e.samplePosition)/25.));at+=n;}
  h.ppq=32;h.playing=false;midi.clear();p->processBlock(audio,midi);collect(midi,counts);for(auto e:midi)append(live,e.getMessage(),32*960);
  std::sort(live.begin(),live.end());std::sort(exported.begin(),exported.end());if(live!=exported)std::cerr<<"P2 export mismatch "<<style<<" swing "<<swing<<" drums "<<drums<<'\n';CHECK(live==exported);CHECK(!counts.broken&&counts.ons==counts.offs);file.deleteFile();p->setPlayHead(nullptr);
 }
 // The natural moving production path (no forced harmony/catalog index).
 {auto p=std::make_unique<StromscoreProcessor>();FakeHost h;h.bpm=100;h.numerator=4;h.denominator=4;p->setPlayHead(&h);p->prepareToPlay(48000,64);
  for(const char* id:{"orchestralColours","colourEnabled1","colourEnabled2","colourEnabled3","colourEnabled4","melodie","motiv","melodieMotiv","dynamikCc"})setParam(*p,id,1);
  setParam(*p,"komponist",11);setParam(*p,"wurf",23);setParam(*p,"aufbau",0);auto d=p->articulations.document();for(auto& c:d.settings)c.automatic=true;p->articulations.replace(d);
  juce::AudioBuffer<float> audio(2,64);juce::MidiBuffer midi;midi.ensureSize(65536);Counts counts;int64_t sample=0;
  for(int q=0;q<128;++q){float t=float(q%48<24?q%48:47-q%48)/23;setParam(*p,"faerbung",.03f+.92f*t);setParam(*p,"intensitaet",.03f+.92f*t);
   if(q==16||q==48){for(auto& c:d.settings){c.leadMs=q==16?50:0;c.holdSwitch=q==16;}p->articulations.replace(d);}if(q==24)setParam(*p,"mute8",1);if(q==32)setParam(*p,"mute8",0);
   if(q==40)setParam(*p,"kanal11",14);if(q==56)setParam(*p,"kanal11",10);if(q==72)setParam(*p,"kanal11",11);if(q==80)setParam(*p,"komponist",0);if(q==96)setParam(*p,"komponist",7);
   if(q==36){h.playing=false;midi.clear();p->processBlock(audio,midi);collect(midi,counts);h.playing=true;}if(q==44){midi.clear();p->processBlockBypassed(audio,midi);collect(midi,counts);}
   for(int at=0;at<28800;at+=64){audio.setSize(2,std::min(64,28800-at),false,false,true);h.ppq=double(sample)/28800-(q>=64?32:0);midi.clear();{NoAllocations guard;NoCHeap c;p->processBlock(audio,midi);}collect(midi,counts);for(auto e:midi){const auto m=e.getMessage();if(m.isNoteOn()&&m.getNoteNumber()<=6&&m.getChannel()>=12)++technicalAttacks;}sample+=audio.getNumSamples();}}
  h.playing=false;midi.clear();p->processBlock(audio,midi);collect(midi,counts);CHECK(!counts.broken&&counts.ons==counts.offs);p->setPlayHead(nullptr);}
 CHECK(technicalAttacks>0);
 // State/profile roundtrip, note zero, invalid duplicate keys, independent instances.
 {auto p=std::make_unique<StromscoreProcessor>();auto d=p->articulations.document();d.settings[0].automatic=true;d.settings[0].leadMs=17;d.settings[0].holdSwitch=true;d.names[0]="Mein Horn";CHECK(p->articulations.replace(d));
  juce::MemoryBlock state;p->getStateInformation(state);auto other=std::make_unique<StromscoreProcessor>();other->setStateInformation(state.getData(),int(state.getSize()));auto copy=other->articulations.document();CHECK(copy.settings==d.settings&&copy.names==d.names&&copy.settings[0].keys[0]==0);
  auto xml=ArticulationState::profile(d.settings[0],d.names[0]).createXml();articulation::Config decoded;juce::String name;CHECK(ArticulationState::parse(juce::ValueTree::fromXml(*xml),decoded,name));CHECK(decoded==d.settings[0]&&name==d.names[0]);
  auto bad=d;bad.settings[0].keys[1]=0;CHECK(!p->articulations.replace(bad));CHECK(p->articulations.document().settings==d.settings);
  auto fresh=std::make_unique<StromscoreProcessor>();CHECK(!fresh->currentSettings().articulations[0].automatic);
 }
 // Actual stopped input path: learning MIDI 0 must not play it through or leave an off.
 {auto p=std::make_unique<StromscoreProcessor>();FakeHost h;h.playing=false;p->setPlayHead(&h);p->prepareToPlay(48000,64);p->thruMask.store(1<<11);p->articulationLearn.store(0);juce::AudioBuffer<float> audio(2,64);juce::MidiBuffer midi;midi.ensureSize(65536);midi.addEvent(juce::MidiMessage::noteOn(1,0,juce::uint8(99)),0);p->processBlock(audio,midi);CHECK(p->articulationLearned.load()==0);for(auto e:midi)CHECK(!e.getMessage().isNoteOn());p->articulationLearn.store(-1);midi.clear();midi.addEvent(juce::MidiMessage::noteOff(1,0),0);p->processBlock(audio,midi);for(auto e:midi)CHECK(!e.getMessage().isNoteOnOrOff());p->setPlayHead(nullptr);}
 if(screenshots)for(int theme:{0,1}){auto p=std::make_unique<StromscoreProcessor>();p->uiTheme.store(theme);p->prepareToPlay(48000,64);std::unique_ptr<juce::AudioProcessorEditor> editor(p->createEditor());editor->setVisible(true);auto* page=dynamic_cast<juce::Button*>(drumFind(*editor,"colour-page"));CHECK(page);page->onClick();auto* b=dynamic_cast<juce::Button*>(drumFind(*editor,"articulations-0"));CHECK(b&&b->isVisible());b->onClick();auto* dialog=drumFind(*editor,"articulation-panel");CHECK(dialog);bool umlauts=false;for(auto* child:dialog->getChildren())if(auto* label=dynamic_cast<juce::Label*>(child)){CHECK(!label->getText().contains(juce::String::charToString(0xc3)));umlauts|=label->getText().contains(juce::String::fromUTF8("bestätigt"));}CHECK(umlauts);
  auto* key=dynamic_cast<juce::ComboBox*>(drumFind(*dialog,"articulation-key-0"));CHECK(key&&key->getText()=="C-2"&&key->getSelectedId()==2);auto* toggle=dynamic_cast<juce::Button*>(drumFind(*dialog,"articulation-auto"));CHECK(toggle);toggle->setToggleState(true,juce::dontSendNotification);toggle->onClick();CHECK(p->articulations.document().settings[0].automatic);auto external=p->articulations.document();external.settings[1].leadMs=37;external.names[1]="Extern geladen";CHECK(p->articulations.replace(external));toggle->setToggleState(false,juce::dontSendNotification);toggle->onClick();CHECK(p->articulations.document().settings[1]==external.settings[1]&&p->articulations.document().names[1]==external.names[1]);auto* reset=dynamic_cast<juce::Button*>(drumFind(*dialog,"articulation-reset"));CHECK(reset);reset->onClick();CHECK(!p->articulations.document().settings[0].automatic);for(auto* child:dialog->getChildren())CHECK(dialog->getLocalBounds().contains(child->getBounds()));
  juce::File folder(juce::String::fromUTF8(screenshots));folder.createDirectory();juce::FileOutputStream stream(folder.getChildFile(theme?"articulations-light.png":"articulations-dark.png"));CHECK(stream.setPosition(0)&&stream.truncate().wasOk());CHECK(juce::PNGImageFormat().writeImageToStream(editor->createComponentSnapshot(editor->getLocalBounds()),stream));
 }
 std::cout<<"P2 actual processor: 8 live/export pairs with KS/drums/swing, "<<technicalAttacks<<" technical attacks, profile/project/MIDI0/learning/isolation passed\n";return 0;
}
