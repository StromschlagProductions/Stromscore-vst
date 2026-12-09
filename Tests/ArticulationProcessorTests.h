#include "ArticulationPanel.h"
static void testArticulationProfileLibrary(){
 const auto folder=juce::File::getSpecialLocation(juce::File::tempDirectory).getNonexistentChildFile("stromscore-profile-test",{},false);CHECK(folder.createDirectory().wasOk());
 ArticulationProfiles library(folder);juce::String error;ArticulationProfiles::Entry saved,copy;
 const auto factory=ArticulationProfiles::factoryConfig();auto own=factory;own.automatic=true;own.keys[1]=7;own.leadMs=17;own.switchingVerified=true;
 CHECK(library.save(own,juce::String::fromUTF8("Geprüftes Horn"),saved,error));CHECK(library.save(own,saved.name,copy,error));CHECK(saved.file!=copy.file);CHECK(ArticulationProfiles::factoryConfig()==factory);
 CHECK(ArticulationProfiles::write(folder.getChildFile("export.strominstrument"),own,"Exportiertes Horn",error));ArticulationProfiles::Entry imported;CHECK(ArticulationProfiles::read(folder.getChildFile("export.strominstrument"),imported,error)&&imported.config==own);
 auto invalid=own;invalid.keys[1]=0;CHECK(!ArticulationProfiles::write(folder.getChildFile("invalid.strominstrument"),invalid,"Invalid",error));
 CHECK(ArticulationState::profile(invalid,"Invalid").createXml()->writeTo(folder.getChildFile("invalid.strominstrument")));CHECK(folder.getChildFile("large.strominstrument").replaceWithText(juce::String::repeatedString("x",65537)));
 int rejected=0;CHECK(library.scan(&rejected).size()==3&&rejected==2);
 auto p=std::make_unique<StromscoreProcessor>(),q=std::make_unique<StromscoreProcessor>();const auto original=p->articulations.document();
 ArticulationPanel panel(*p,0,juce::Colours::black,juce::Colours::white,juce::Colours::orange,folder);
 ArticulationPanel second(*q,1,juce::Colours::white,juce::Colours::black,juce::Colours::orange,folder);
 auto* choices=dynamic_cast<juce::ComboBox*>(drumFind(panel,"articulation-profile"));auto* others=dynamic_cast<juce::ComboBox*>(drumFind(second,"articulation-profile"));CHECK(choices&&others);
 CHECK(p->articulations.document().settings==original.settings&&p->articulations.document().names==original.names);CHECK(choices->getSelectedId()==1&&others->getSelectedId()==2);
 for(int i=1;i<=3;++i){choices->setSelectedId(i,juce::dontSendNotification);choices->onChange();CHECK(p->articulations.document().settings[0]==factory);CHECK(choices->getText()==ArticulationProfiles::factoryName(i-1));}
 for(int i=4;i<=6;++i)CHECK(!choices->isItemEnabled(i));
 choices->setSelectedId(100,juce::dontSendNotification);choices->onChange();CHECK(p->articulations.document().settings[0]==own);CHECK(q->articulations.document().settings[1]==factory);
 auto* key=dynamic_cast<juce::ComboBox*>(drumFind(panel,"articulation-key-2"));CHECK(key);key->setSelectedId(129,juce::dontSendNotification);key->onChange();CHECK(p->articulations.document().settings[0].keys[2]==127);CHECK(choices->getSelectedId()==7);
 CHECK(panel.saveOwnProfile(juce::String::fromUTF8("Mein persönliches Horn")));second.reloadProfiles();int local=0;for(int i=0;i<others->getNumItems();++i)if(others->getItemText(i)==juce::String::fromUTF8("Mein persönliches Horn"))local=others->getItemId(i);CHECK(local>=100);
 others->setSelectedId(local,juce::dontSendNotification);others->onChange();CHECK(q->articulations.document().settings[1].keys[2]==127);
 juce::MemoryBlock state;p->getStateInformation(state);const auto snapshot=p->articulations.document();CHECK(folder.deleteRecursively());auto restored=std::make_unique<StromscoreProcessor>();restored->setStateInformation(state.getData(),int(state.getSize()));CHECK(restored->articulations.document().settings==snapshot.settings&&restored->articulations.document().names==snapshot.names);
 panel.reloadProfiles();CHECK(choices->getSelectedId()==7);CHECK(p->articulations.document().settings==snapshot.settings);
 auto* reset=dynamic_cast<juce::Button*>(drumFind(panel,"articulation-reset"));CHECK(reset);reset->onClick();CHECK(p->articulations.document().settings[0]==factory);CHECK(choices->getSelectedId()==1);
 CHECK(!panel.saveOwnProfile("   "));CHECK(library.scan().empty());CHECK(!folder.exists()||folder.deleteRecursively());
 std::cout<<"Profile library: confirmed/unconfirmed templates, edit/copy/reset, duplicate names, invalid files, central discovery, cross-instance isolation and self-contained project snapshots passed\n";
}
static int testArticulationProcessor(const char* screenshots){
 testArticulationProfileLibrary();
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
  auto shot=[&](juce::Component& c,const char* stem){juce::FileOutputStream file(folder.getChildFile(juce::String(stem)+(theme?"-light.png":"-dark.png")));CHECK(file.setPosition(0)&&file.truncate().wasOk());CHECK(juce::PNGImageFormat().writeImageToStream(c.createComponentSnapshot(c.getLocalBounds()),file));};
  auto* profile=dynamic_cast<juce::ComboBox*>(drumFind(*dialog,"articulation-profile"));CHECK(profile&&profile->getText()==ArticulationProfiles::factoryName(0));profile->showPopup();bool menuShot=false;
  for(int i=0;i<juce::Desktop::getInstance().getNumComponents();++i){auto* c=juce::Desktop::getInstance().getComponent(i);if(c->isVisible()&&c->getName()=="menu"){shot(*c,"profile-menu");menuShot=true;}}CHECK(menuShot);juce::PopupMenu::dismissAllActiveMenus();
  auto* save=dynamic_cast<juce::Button*>(drumFind(*dialog,"articulation-save"));CHECK(save);save->onClick();juce::AlertWindow* prompt=nullptr;for(int i=0;i<juce::TopLevelWindow::getNumTopLevelWindows();++i)if(auto* a=dynamic_cast<juce::AlertWindow*>(juce::TopLevelWindow::getTopLevelWindow(i)))prompt=a;CHECK(prompt&&prompt->getTextEditor("name"));shot(*prompt,"profile-save");prompt->exitModalState(0);
 }
 std::cout<<"P2 actual processor: 8 live/export pairs with KS/drums/swing, "<<technicalAttacks<<" technical attacks, profile/project/MIDI0/learning/isolation passed\n";return 0;
}
