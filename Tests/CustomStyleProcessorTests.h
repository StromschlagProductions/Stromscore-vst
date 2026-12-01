static int testCustomStyleProcessor(const char* snapshotDirectory){
 using namespace stromscore;using namespace stromscore::composition;using namespace stromscore::customstyle;
 using Note=std::tuple<long long,int,int,int,int>; // sample, kind, channel, pitch/controller, value
 auto record=[](const juce::MidiBuffer& midi,long long start,std::vector<Note>& out){for(auto meta:midi){const auto m=meta.getMessage();if(m.isNoteOnOrOff())out.emplace_back(start+meta.samplePosition,m.isNoteOn()?1:0,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0);else if(m.isController()&&!m.isAllNotesOff())out.emplace_back(start+meta.samplePosition,2,m.getChannel(),m.getControllerNumber(),m.getControllerValue());}};
 auto run=[&](StromscoreProcessor& p,int bars,int block){
  p.prepareToPlay(48000,block);FakeHost host;p.setPlayHead(&host);juce::AudioBuffer<float> audio(2,block);juce::MidiBuffer midi;midi.ensureSize(65536);std::vector<Note> notes;Counts ledger;
  const auto s=p.currentSettings();const int total=static_cast<int>(bars*4.0*s.meterNum/s.meterDen*24000);
  for(int at=0;at<total;){const int n=std::min(block,total-at);audio.setSize(2,n,false,false,true);host.ppq=at/24000.;midi.clear();
   {NoCHeap c;NoAllocations a;p.processBlock(audio,midi);}record(midi,at,notes);collect(midi,ledger);at+=n;}
  host.playing=false;midi.clear();p.processBlock(audio,midi);collect(midi,ledger);record(midi,total,notes);p.setPlayHead(nullptr);CHECK(!ledger.broken&&ledger.ons==ledger.offs);return notes;
 };
 auto p=std::make_unique<StromscoreProcessor>();CHECK(!p->rememberCurrent());CHECK(p->recentIdeas().count==0);
 std::vector<CustomIdentity> materials;
 for(int style=0;style<8;++style){
  setParam(*p,"komponist",style);setParam(*p,"aufbau",0);setParam(*p,"faerbung",.4f);setParam(*p,"intensitaet",.78f);setParam(*p,"unruhe",.65f);setParam(*p,"melodie",1);
  auto before=run(*p,16,512);CHECK(!before.empty());const auto history=p->recentIdeas();CHECK(history.count>0&&history.count<=CustomHistory::capacity);
  const auto f=history.ideas[0];const auto error=validate(f);if(error.isNotEmpty())std::cerr<<style<<": "<<error<<"\n";CHECK(error.isEmpty());CHECK(f.idea.profile==static_cast<ProfileId>(style));
  materials.push_back(f);CHECK(p->rememberCurrent());CHECK(p->rememberMaterial(f));CHECK(p->customLibrary().favorites.size()==static_cast<size_t>(style+1));
  auto after=run(*p,16,512);CHECK(before==after); // MERKEN does not modify playback.
 }
 auto l=p->customLibrary();CHECK(l.favorites.size()==8);l.fields[0].name="Best of · Test";
 for(int i=0;i<8;++i)l.fields[0].points.push_back({"Punkt "+juce::String(i+1),.1f+.8f*(i%4)/3,.2f+.6f*(i/4),false,materials[i]});
 juce::String error;CHECK(p->replaceCustomLibrary(l,error));
 auto tree=libraryState(l);Library decoded;CHECK(libraryFromState(tree,decoded,error));CHECK(decoded.fields[0].points.size()==8);
 auto bad=tree.createCopy();auto material=bad.getChildWithName("FIELD").getChild(0).getChildWithName("MATERIAL");material.setProperty("version",99,nullptr);CHECK(!libraryFromState(bad,decoded,error));CHECK(error.isNotEmpty());
 bad=tree.createCopy();material=bad.getChildWithName("FIELD").getChild(0).getChildWithName("MATERIAL");material.getChildWithName("INTERPRETATION").setProperty("sequence1",999999,nullptr);CHECK(!libraryFromState(bad,decoded,error));
 bad=tree.createCopy();bad.setProperty("active",88,nullptr);CHECK(!libraryFromState(bad,decoded,error));
 const auto saved=juce::File::getSpecialLocation(juce::File::tempDirectory).getNonexistentChildFile("custom08-test",".stromscore-field");CHECK(p->saveCustomField(saved,error));
 auto q=std::make_unique<StromscoreProcessor>();CHECK(q->loadCustomField(saved,error));CHECK(q->customLibrary().fields.back().points.size()==8);saved.deleteFile();
 CHECK(q->customLibrary().favorites.size()==8);CHECK(p->customLibrary().fields.size()==1);
 setParam(*p,"komponist",8);CHECK(p->currentSettings().customField);
 for(int i=0;i<8;++i){const auto point=l.fields[0].points[i];setParam(*p,"faerbung",point.x);setParam(*p,"intensitaet",point.y);const auto a=run(*p,4,512);CHECK(!a.empty());CHECK(p->customMaterialInUse().id==point.material.id);
  auto moved=l;moved.fields[0].points[i].x=.49f;moved.fields[0].points[i].y=.49f;CHECK(p->replaceCustomLibrary(moved,error));setParam(*p,"faerbung",.49f);setParam(*p,"intensitaet",.49f);const auto b=run(*p,4,128);CHECK(a==b);
  CHECK(p->replaceCustomLibrary(l,error));
 }
 // Voronoi ties, exact point addresses and preserving manually placed points.
 auto field=l.fields[0];for(int i=0;i<8;++i){CHECK(nearest(field,field.points[i].x,field.points[i].y)==i);CHECK(region(field,i).size()>=3);}
 field.points[0].manual=true;const float x=field.points[0].x,y=field.points[0].y;distribute(field,true);CHECK(field.points[0].x==x&&field.points[0].y==y);for(int i=0;i<8;++i)CHECK(field.points[i].material.id==materials[i].id);
 // Whole project, field selection and portable material roundtrip.
 setParam(*p,"faerbung",l.fields[0].points[3].x);setParam(*p,"intensitaet",l.fields[0].points[3].y);setParam(*p,"dichte",.3f);
 juce::MemoryBlock state;p->getStateInformation(state);q->setStateInformation(state.getData(),static_cast<int>(state.getSize()));CHECK(q->currentSettings().customField&&q->currentSettings().density==.3f);CHECK(q->customLibrary().fields[0].name==l.fields[0].name);
 CHECK(run(*p,8,512)==run(*q,8,256));
 // Actual plugin live/export notes AND CC, with preserved original material.
 setParam(*q,"dichte",1);setParam(*q,"dynamikCc",1);const auto file=q->renderMidiFile(8);auto stream=file.createInputStream();juce::MidiFile midiFile;CHECK(stream&&midiFile.readFrom(*stream));std::vector<Note> exported;
 for(int tr=0;tr<midiFile.getNumTracks();++tr)for(int e=0;e<midiFile.getTrack(tr)->getNumEvents();++e){const auto m=midiFile.getTrack(tr)->getEventPointer(e)->message;juce::MidiBuffer b;b.addEvent(m,0);record(b,std::llround(m.getTimeStamp())*25,exported);}
 auto live=run(*q,8,512);std::sort(live.begin(),live.end());std::sort(exported.begin(),exported.end());CHECK(live==exported);file.deleteFile();
 auto description=juce::JSON::parse(q->customFieldDescription());CHECK(description.isObject()&&description["points"].size()==8&&description["roles"].size()==9);
 // Real controls and both themes; no loss of the square XY field.
 struct GuiSteps:juce::Timer{std::vector<std::function<void()>> steps;size_t index=0;void timerCallback()override{steps[index++]();if(index==steps.size()){stopTimer();juce::MessageManager::getInstance()->stopDispatchLoop();}}} sequence;
 std::array<std::unique_ptr<StromscoreProcessor>,2> uiProcessors;std::array<std::unique_ptr<juce::AudioProcessorEditor>,2> editors;
 for(int theme=0;theme<2;++theme){uiProcessors[theme]=std::make_unique<StromscoreProcessor>();auto* ui=uiProcessors[theme].get();CHECK(ui->replaceCustomLibrary(l,error));setParam(*ui,"komponist",8);ui->uiTheme.store(theme);editors[theme].reset(ui->createEditor());auto* editor=editors[theme].get();editor->setVisible(true);
  auto* style=dynamic_cast<juce::ComboBox*>(drumFind(*editor,"komponist"));auto* remember=dynamic_cast<juce::TextButton*>(drumFind(*editor,"remember-idea"));auto* builder=dynamic_cast<juce::TextButton*>(drumFind(*editor,"custom-view-button"));CHECK(style&&style->getNumItems()==9&&style->getText()=="CUSTOM"&&remember&&builder);
  sequence.steps.push_back([=]{
   MoodPad* pad=nullptr;std::function<void(juce::Component&)> find=[&](juce::Component& c){if(auto* m=dynamic_cast<MoodPad*>(&c))pad=m;for(auto* child:c.getChildren())find(*child);};find(*editor);CHECK(pad&&pad->getWidth()==208&&pad->getHeight()==208&&pad->customField&&pad->customPoints.points.size()==8);
   if(snapshotDirectory){juce::File folder(juce::String::fromUTF8(snapshotDirectory));folder.createDirectory();auto output=folder.getChildFile(theme?"custom-normal-light.png":"custom-normal-dark.png").createOutputStream();CHECK(output);juce::PNGImageFormat png;CHECK(png.writeImageToStream(editor->createComponentSnapshot(editor->getLocalBounds()),*output));}
   builder->onClick();
  });
  sequence.steps.push_back([=]{auto* custom=drumFind(*editor,"custom-builder");CHECK(custom&&custom->isVisible());auto* canvas=drumFind(*editor,"custom-canvas");CHECK(canvas&&canvas->getWidth()==canvas->getHeight());
   if(snapshotDirectory){juce::File folder(juce::String::fromUTF8(snapshotDirectory));auto output=folder.getChildFile(theme?"custom-builder-light.png":"custom-builder-dark.png").createOutputStream();CHECK(output);juce::PNGImageFormat png;CHECK(png.writeImageToStream(editor->createComponentSnapshot(editor->getLocalBounds()),*output));}
  });
 }
 sequence.startTimer(100);juce::MessageManager::getInstance()->runDispatchLoop();CHECK(sequence.index==sequence.steps.size());
 std::cout<<"CustomStyle: eight actual styles; capture, replay, relocation, notes/CC export, field/project files, invalid references, independent instances, allocation guard, both GUI themes passed\n";return 0;
}
