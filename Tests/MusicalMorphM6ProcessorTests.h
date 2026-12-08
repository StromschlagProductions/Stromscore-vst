// Actual MERKEN/APVTS documents, immutable publication, project/file persistence
// and the same real MIDI-file export used by users.
static int testMusicalMorphM6Processor(){
 testCustomHarmonicMorphProcessor();
 using namespace stromscore;using namespace stromscore::composition;using namespace stromscore::customstyle;
 auto heard=[](int style,float y){auto processor=std::make_unique<StromscoreProcessor>();auto& p=*processor;FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;p.setPlayHead(&host);p.prepareToPlay(48000,512);
  setParam(p,"komponist",style);setParam(p,"aufbau",0);setParam(p,"faerbung",.3f);setParam(p,"intensitaet",y);setParam(p,"unruhe",0);juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer midi;midi.ensureSize(65536);
  for(int at=0;at<16*28800;at+=512){host.ppq=at/28800.;midi.clear();p.processBlock(audio,midi);}CHECK(p.recentIdeas().count);auto f=p.recentIdeas().ideas[0];CHECK(validate(f).isEmpty()&&p.rememberMaterial(f));CHECK(p.customLibrary().favorites.size()==1);host.playing=false;midi.clear();p.processBlock(audio,midi);p.setPlayHead(nullptr);return f;};
 const auto a=heard(0,.2f),b=heard(3,.85f),c=heard(7,.2f),d=heard(6,.5f),e=heard(4,.85f);
 Library library;auto& field=library.fields[0];field.name="M6 gemischtes Merkfeld";field.points={{"Neutral",.1f,.1f,false,a},{"Williams",.9f,.1f,false,b},{"Pop",.45f,.85f,false,c},{"Goldsmith",.9f,.9f,false,d},{"Morricone",.05f,.8f,false,e}};
 field.morph=prepareCustomMorph(field.points);CHECK(!field.morph.edges.empty());juce::String error;Library decoded;auto tree=libraryState(library);CHECK(libraryFromState(tree,decoded,error));CHECK(morphState(decoded.fields[0].morph).isEquivalentTo(morphState(field.morph)));
 // Existing version-1 texture documents upgrade without silently activating
 // harmonic relationships, and remain stable on the next save/load.
 {auto legacyLibrary=library;auto& legacyField=legacyLibrary.fields[0];legacyField.morph=prepareCustomMorph(legacyField.points,false,1);auto legacyTree=libraryState(legacyLibrary);auto saved=legacyTree.getChildWithName("FIELD").getChildWithName("MORPH");saved.setProperty("version",1,nullptr);saved.removeProperty("harmonic",nullptr);
  CHECK(libraryFromState(legacyTree,decoded,error)&&decoded.fields[0].morph.fingerprint&&!decoded.fields[0].morph.harmonyEnabled);auto upgraded=libraryState(decoded);CHECK(libraryFromState(upgraded,decoded,error)&&!decoded.fields[0].morph.harmonyEnabled);}
 // Name-only edits retain the cache; position/order/material changes invalidate.
 auto renamed=library;renamed.fields[0].points[0].name="Neuer Name";CHECK(libraryFromState(libraryState(renamed),decoded,error)&&decoded.fields[0].morph.fingerprint);
 auto moved=library;moved.fields[0].points[0].x+=.001f;CHECK(libraryFromState(libraryState(moved),decoded,error)&&!decoded.fields[0].morph.fingerprint);
 auto removed=library;removed.fields[0].points.erase(removed.fields[0].points.begin());CHECK(libraryFromState(libraryState(removed),decoded,error)&&!decoded.fields[0].morph.fingerprint);
 auto altered=library;auto& actual=altered.fields[0].points[0].material;actual.harmony.chords[0].root=(actual.harmony.chords[0].root+1)%12;actual.id=customIdentityHash(actual);CHECK(!libraryFromState(libraryState(altered),decoded,error)&&error.isNotEmpty()); // catalog-linked root rewrite is an invalid material payload, not a new inferred harmony
 auto reseeded=library;auto& updated=reseeded.fields[0].points[0].material;updated.seed=(updated.seed+1)%10000;updated.id=customIdentityHash(updated);CHECK(libraryFromState(libraryState(reseeded),decoded,error)&&!decoded.fields[0].morph.fingerprint);
 auto forged=tree.createCopy();forged.getChildWithName("FIELD").getChildWithName("MORPH").getChild(0).getChild(0).setProperty("bass",99999,nullptr);CHECK(libraryFromState(forged,decoded,error)&&!decoded.fields[0].morph.fingerprint);
 auto persistedStorage=std::make_unique<StromscoreProcessor>();auto& persisted=*persistedStorage;CHECK(persisted.replaceCustomLibrary(library,error));juce::MemoryBlock state;persisted.getStateInformation(state);auto restoredStorage=std::make_unique<StromscoreProcessor>();auto& restored=*restoredStorage;restored.setStateInformation(state.getData(),int(state.getSize()));CHECK(restored.customLibrary().fields[0].morph.fingerprint==field.morph.fingerprint);
 const auto disk=juce::File::getSpecialLocation(juce::File::tempDirectory).getNonexistentChildFile("morph-m6",".stromscore-field");CHECK(persisted.saveCustomField(disk,error));auto importedStorage=std::make_unique<StromscoreProcessor>();auto& imported=*importedStorage;CHECK(imported.loadCustomField(disk,error));CHECK(imported.customLibrary().fields.back().morph.fingerprint==field.morph.fingerprint);disk.deleteFile();
 // Optional listening output uses the real production exporter and the same
 // actually remembered field. No forced IDs, synthetic notes or injected plans.
 if(const char* root=std::getenv("STROMSCORE_M6_LISTENING")){
  const juce::File folder{juce::String(root)};CHECK(folder.createDirectory().wasOk());
  for(bool prepared:{false,true}){auto l=library;if(!prepared)l.fields[0].morph={};auto processor=std::make_unique<StromscoreProcessor>();auto& p=*processor;CHECK(p.replaceCustomLibrary(l,error));CHECK(p.saveCustomField(folder.getChildFile(prepared?"M6-vorbereitet.stromscore-field":"M5-regulaer.stromscore-field"),error));
   struct Path{const char* name;float x,y,toX,toY;int bars;};
   const Path paths[]={{"01-langsam-horizontal",.1f,.1f,.9f,.1f,12},{"02-rueckwaerts",.9f,.1f,.1f,.1f,12},{"03-schnell",.1f,.1f,.9f,.1f,2},{"04-vertikal",.1f,.1f,.05f,.8f,12},{"05-diagonal-regulaer",.1f,.1f,.9f,.9f,12},{"06-statisch",.1f,.1f,.1f,.1f,12}};
   setParam(p,"komponist",static_cast<float>(stromscore::composition::customStyleIndex));setParam(p,"aufbau",0);setParam(p,"szenenLaenge",0);setParam(p,"unruhe",0);setParam(p,"key",2);setParam(p,"melodie",1);setParam(p,"dynamikCc",1);FakeHost hearingHost;hearingHost.playing=false;hearingHost.bpm=100;hearingHost.numerator=4;hearingHost.denominator=4;p.setPlayHead(&hearingHost);p.prepareToPlay(48000,512);juce::AudioBuffer<float> silentAudio(2,512);juce::MidiBuffer initial;p.processBlock(silentAudio,initial);
   for(const auto& path:paths){setParam(p,"faerbung",path.x);setParam(p,"intensitaet",path.y);setParam(p,"fahrtX",path.toX);setParam(p,"fahrtY",path.toY);setParam(p,"fahrtTakte",path.bars);setParam(p,"fahrtStart",1);setParam(p,"fahrt",1);auto midi=p.renderMidiFile(32);CHECK(midi.existsAsFile());const auto target=folder.getChildFile(juce::String(path.name)+(prepared?"-B-M6.mid":"-A-regulaer.mid"));CHECK(midi.copyFileTo(target));midi.deleteFile();}p.setPlayHead(nullptr);
  }
 }
 using Row=std::tuple<long long,int,int,int,int>;int cases=0;
 for(float z:{0.f,.5f,1.f})for(float swing:{0.f,.6f})for(int duration:{12,16}){
  auto processor=std::make_unique<StromscoreProcessor>();auto& p=*processor;CHECK(p.replaceCustomLibrary(library,error));FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;p.setPlayHead(&host);p.prepareToPlay(48000,512);
  setParam(p,"komponist",static_cast<float>(stromscore::composition::customStyleIndex));setParam(p,"aufbau",0);setParam(p,"szenenLaenge",0);setParam(p,"faerbung",.1f);setParam(p,"intensitaet",.1f);setParam(p,"unruhe",z);setParam(p,"swing",swing);setParam(p,"melodie",1);setParam(p,"dynamikCc",1);
  setParam(p,"fahrtX",.9f);setParam(p,"fahrtY",.1f);setParam(p,"fahrtTakte",duration);setParam(p,"fahrtStart",1);setParam(p,"fahrt",1);
  std::vector<Row> live,file;auto add=[](auto& rows,const juce::MidiMessage& m,long long t){if(m.isNoteOnOrOff())rows.emplace_back(t,m.isNoteOn()?1:0,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0);else if(m.isController()&&!m.isAllNotesOff())rows.emplace_back(t,2,m.getChannel(),m.getControllerNumber(),m.getControllerValue());};
  juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer midi;midi.ensureSize(65536);Counts ledger;host.playing=false;p.processBlock(audio,midi);host.playing=true;
  auto exportFile=p.renderMidiFile(24);auto stream=exportFile.createInputStream();juce::MidiFile smf;CHECK(stream&&smf.readFrom(*stream,false));for(int tr=0;tr<smf.getNumTracks();++tr)for(int i=0;i<smf.getTrack(tr)->getNumEvents();++i){auto m=smf.getTrack(tr)->getEventPointer(i)->message;add(file,m,std::llround(m.getTimeStamp()));}
  constexpr int total=24*115200;for(int at=0;at<total;at+=512){host.ppq=at/28800.;midi.clear();{NoAllocations cpp;NoCHeap heap;p.processBlock(audio,midi);}collect(midi,ledger);for(auto event:midi)add(live,event.getMessage(),std::llround((at+event.samplePosition)/30.));}
  host.playing=false;midi.clear();p.processBlock(audio,midi);collect(midi,ledger);for(auto event:midi)add(live,event.getMessage(),total/30);p.setPlayHead(nullptr);std::sort(live.begin(),live.end());std::sort(file.begin(),file.end());
  if(live!=file)std::cerr<<"M6 file/live mismatch Z="<<z<<" swing="<<swing<<" duration="<<duration<<'\n';CHECK(live==file&&!live.empty()&&!ledger.broken&&ledger.ons==ledger.offs);stream.reset();exportFile.deleteFile();++cases;
 }
 // Unsupported explicit own harmony / odd meter keeps exactly regular
 // CUSTOM playback in the actual file exporter as well as currentSettings.
 for(int context:{0,1}){juce::MemoryBlock reference;
  for(bool prepared:{false,true}){auto l=library;if(!prepared)l.fields[0].morph={};auto processor=std::make_unique<StromscoreProcessor>();auto& p=*processor;CHECK(p.replaceCustomLibrary(l,error));setParam(p,"komponist",static_cast<float>(stromscore::composition::customStyleIndex));setParam(p,"aufbau",0);setParam(p,"faerbung",.38f);setParam(p,"intensitaet",.1f);setParam(p,"fahrt",1);setParam(p,"fahrtTakte",4);setParam(p,"fahrtX",.9f);setParam(p,"fahrtY",.1f);
   if(context==0)setParam(p,"takt",5);else setParam(p,"eigeneFolge",1);CHECK(!p.currentSettings().customMorph.relation);auto file=p.renderMidiFile(8);juce::MemoryBlock bytes;CHECK(file.loadFileAsData(bytes));if(!prepared)reference=bytes;else CHECK(reference==bytes);file.deleteFile();}
 }
 // Real processor seeks/loop-like jumps and stop/resume while the prepared
 // texture changes. The host trace, not an injected generator plan, drives it.
 {auto processor=std::make_unique<StromscoreProcessor>();auto& p=*processor;CHECK(p.replaceCustomLibrary(library,error));setParam(p,"komponist",static_cast<float>(stromscore::composition::customStyleIndex));setParam(p,"aufbau",0);setParam(p,"faerbung",.38f);setParam(p,"intensitaet",.1f);p.prepareToPlay(48000,512);FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;p.setPlayHead(&host);juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer midi;midi.ensureSize(65536);Counts ledger;
  for(int section=0;section<9;++section){host.playing=section!=2&&section!=5;const double starts[]={0,4,8,8,24,28,4,0,4};setParam(p,"faerbung",section%2?.9f:.38f);if(section==4)setParam(p,"mute2",1);if(section==6)setParam(p,"mute2",0);
   for(int at=0;at<4*28800;at+=512){host.ppq=starts[section]+at/28800.;midi.clear();{NoAllocations cpp;NoCHeap heap;p.processBlock(audio,midi);}collect(midi,ledger);}}
  host.playing=false;midi.clear();p.processBlock(audio,midi);collect(midi,ledger);p.setPlayHead(nullptr);CHECK(!ledger.broken&&ledger.ons==ledger.offs&&ledger.ons>0);
 }
 // Document preparation/publication remains off the audio thread, including
 // concurrent edits. Readers retain immutable snapshots; no vector is reclaimed
 // by processBlock and an unsuccessful publication remains a writer concern.
 {auto processor=std::make_unique<StromscoreProcessor>();auto& p=*processor;CHECK(p.replaceCustomLibrary(library,error));setParam(p,"komponist",static_cast<float>(stromscore::composition::customStyleIndex));setParam(p,"faerbung",.38f);setParam(p,"intensitaet",.1f);setParam(p,"aufbau",0);p.prepareToPlay(48000,128);FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;p.setPlayHead(&host);
  std::atomic<bool> go{false};std::thread writer([&]{while(!go.load())std::this_thread::yield();for(int i=0;i<80;++i){uint64_t revision=0;auto l=p.customLibrary(&revision);l.fields[0].points[0].x=i%2?.1f:.12f;l.fields[0].morph=prepareCustomMorph(l.fields[0].points);juce::String failure;p.replaceCustomLibrary(std::move(l),failure,revision);}});
  juce::AudioBuffer<float> audio(2,128);juce::MidiBuffer midi;midi.ensureSize(65536);Counts ledger;go.store(true);
  for(int at=0;at<8*28800;at+=128){host.ppq=at/28800.;midi.clear();{NoAllocations cpp;NoCHeap heap;p.processBlock(audio,midi);}collect(midi,ledger);}writer.join();host.playing=false;midi.clear();p.processBlock(audio,midi);collect(midi,ledger);CHECK(!ledger.broken&&ledger.ons==ledger.offs&&ledger.ons>0);p.setPlayHead(nullptr);
 }
 // One ordinary JUCE event loop, with asynchronous button dispatch in both themes.
 struct Steps:juce::Timer{std::vector<std::function<void()>> work;size_t index=0;void timerCallback()override{work[index++]();if(index==work.size()){stopTimer();juce::MessageManager::getInstance()->stopDispatchLoop();}}} steps;
 std::array<std::unique_ptr<StromscoreProcessor>,2> ui;
 std::array<std::unique_ptr<juce::AudioProcessorEditor>,2> editors;
 for(int theme=0;theme<2;++theme){ui[theme]=std::make_unique<StromscoreProcessor>();auto* p=ui[theme].get();p->uiTheme.store(theme);auto unprepared=library;unprepared.fields[0].morph={};CHECK(p->replaceCustomLibrary(unprepared,error));setParam(*p,"komponist",static_cast<float>(stromscore::composition::customStyleIndex));editors[theme].reset(p->createEditor());auto* editor=editors[theme].get();editor->setVisible(true);
  steps.work.push_back([=]{auto* open=dynamic_cast<juce::Button*>(drumFind(*editor,"custom-view-button"));CHECK(open);open->triggerClick();});
  steps.work.push_back([=]{auto* button=dynamic_cast<juce::Button*>(drumFind(*editor,"custom-morph-prepare"));CHECK(button&&button->isVisible()&&button->getWidth()>100&&!button->getToggleState());CHECK(button->getBounds().getRight()<=button->getParentWidth());button->triggerClick();});
  steps.work.push_back([=]{CHECK(p->customLibrary().fields[0].morph.fingerprint);auto* button=dynamic_cast<juce::Button*>(drumFind(*editor,"custom-morph-prepare"));CHECK(button&&button->getToggleState());editor->setVisible(false);});
 }
 steps.startTimer(60);juce::MessageManager::getInstance()->runDispatchLoop();
 std::cout<<"M6 processor: real remembered mixed fields, validated persisted cache/stale edits, project/file round trips, "<<cases<<" actual MIDI/CC export-live cases, both Builder themes and allocation/ownership passed\n";return 0;
}
