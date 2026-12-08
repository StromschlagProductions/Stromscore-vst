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
 auto l=p->customLibrary();CHECK(l.favorites.size()==8);l.fields[0].name=juce::String::fromUTF8("Best of · Test");
 for(int i=0;i<8;++i)l.fields[0].points.push_back({"Punkt "+juce::String(i+1),.1f+.8f*(i%4)/3,.2f+.6f*(i/4),false,materials[i]});
 juce::String error;CHECK(p->replaceCustomLibrary(l,error));
 auto tree=libraryState(l);Library decoded;CHECK(libraryFromState(tree,decoded,error));CHECK(decoded.fields[0].points.size()==8);
 auto bad=tree.createCopy();auto material=bad.getChildWithName("FIELD").getChild(0).getChildWithName("MATERIAL");material.setProperty("version",99,nullptr);CHECK(!libraryFromState(bad,decoded,error));CHECK(error.isNotEmpty());
 bad=tree.createCopy();material=bad.getChildWithName("FIELD").getChild(0).getChildWithName("MATERIAL");material.getChildWithName("INTERPRETATION").setProperty("sequence1",999999,nullptr);CHECK(!libraryFromState(bad,decoded,error));
 bad=tree.createCopy();bad.setProperty("active",88,nullptr);CHECK(!libraryFromState(bad,decoded,error));
 const auto saved=juce::File::getSpecialLocation(juce::File::tempDirectory).getNonexistentChildFile("custom08-test",".stromscore-field");CHECK(p->saveCustomField(saved,error));
 if(snapshotDirectory){juce::File folder(juce::String::fromUTF8(snapshotDirectory));folder.createDirectory();CHECK(p->saveCustomField(folder.getChildFile("BEST_OF_TEST.stromscore-field"),error));}
 auto q=std::make_unique<StromscoreProcessor>();CHECK(q->loadCustomField(saved,error));CHECK(q->customLibrary().fields.back().points.size()==8);saved.deleteFile();
 CHECK(q->customLibrary().favorites.size()==8);CHECK(p->customLibrary().fields.size()==1);
 setParam(*p,"komponist",static_cast<float>(stromscore::composition::customStyleIndex));CHECK(p->currentSettings().customField);
 for(int i=0;i<8;++i){const auto point=l.fields[0].points[i];setParam(*p,"faerbung",point.x);setParam(*p,"intensitaet",point.y);const auto a=run(*p,4,512);CHECK(!a.empty());CHECK(p->customMaterialInUse().id==point.material.id);
  auto moved=l;moved.fields[0].points[i].x=.49f;moved.fields[0].points[i].y=.49f;CHECK(p->replaceCustomLibrary(moved,error));setParam(*p,"faerbung",.49f);setParam(*p,"intensitaet",.49f);const auto b=run(*p,4,128);CHECK(a==b);
  CHECK(p->replaceCustomLibrary(l,error));
 }
 // Merely importing/selecting a silent field is not evidence of heard music.
 {auto silent=std::make_unique<StromscoreProcessor>();CHECK(silent->replaceCustomLibrary(l,error));setParam(*silent,"komponist",static_cast<float>(stromscore::composition::customStyleIndex));for(int role=1;role<=6;++role)setParam(*silent,("mute"+juce::String(role)).toRawUTF8(),1);run(*silent,2,512);CHECK(silent->recentIdeas().count==0&&!silent->rememberCurrent());}
 // Voronoi ties, exact point addresses and preserving manually placed points.
 auto field=l.fields[0];for(int i=0;i<8;++i){CHECK(nearest(field,field.points[i].x,field.points[i].y)==i);CHECK(region(field,i).size()>=3);}
 field.points[0].manual=true;const float x=field.points[0].x,y=field.points[0].y;distribute(field,true);CHECK(field.points[0].x==x&&field.points[0].y==y);for(int i=0;i<8;++i)CHECK(field.points[i].material.id==materials[i].id);
 // Whole project, field selection and portable material roundtrip.
 setParam(*p,"faerbung",l.fields[0].points[3].x);setParam(*p,"intensitaet",l.fields[0].points[3].y);setParam(*p,"dichte",.3f);
 juce::MemoryBlock state;p->getStateInformation(state);q->setStateInformation(state.getData(),static_cast<int>(state.getSize()));CHECK(q->currentSettings().customField&&q->currentSettings().density==.3f);CHECK(q->customLibrary().fields[0].name==l.fields[0].name);
 CHECK(run(*p,8,512)==run(*q,8,256));
 // A held favorite survives a saved project even when the pointer has moved elsewhere.
 {setParam(*q,"dichte",1);setParam(*q,"faerbung",l.fields[0].points[0].x);setParam(*q,"intensitaet",l.fields[0].points[0].y);run(*q,2,512);const auto held=q->customMaterialInUse();CHECK(held.valid());setParam(*q,"harmonyLock",1);
  setParam(*q,"faerbung",l.fields[0].points[7].x);setParam(*q,"intensitaet",l.fields[0].points[7].y);juce::MemoryBlock locked;q->getStateInformation(locked);
  auto restored=std::make_unique<StromscoreProcessor>();restored->setStateInformation(locked.getData(),static_cast<int>(locked.getSize()));CHECK(restored->currentSettings().favorite.id==held.id);
  run(*restored,4,512);CHECK(restored->customMaterialInUse().id==held.id);setParam(*q,"harmonyLock",0);setParam(*q,"faerbung",l.fields[0].points[3].x);setParam(*q,"intensitaet",l.fields[0].points[3].y);
 }
 // Actual plugin live/export notes AND CC, with preserved original material.
 setParam(*q,"dichte",1);setParam(*q,"dynamikCc",1);const auto file=q->renderMidiFile(8);auto stream=file.createInputStream();juce::MidiFile midiFile;CHECK(stream&&midiFile.readFrom(*stream));std::vector<Note> exported;
 for(int tr=0;tr<midiFile.getNumTracks();++tr)for(int e=0;e<midiFile.getTrack(tr)->getNumEvents();++e){const auto m=midiFile.getTrack(tr)->getEventPointer(e)->message;juce::MidiBuffer b;b.addEvent(m,0);record(b,std::llround(m.getTimeStamp())*25,exported);}
 auto live=run(*q,8,512);std::sort(live.begin(),live.end());std::sort(exported.begin(),exported.end());CHECK(live==exported);file.deleteFile();
 // A Custom drive exports the same field changes as a fresh live scene.
 setParam(*q,"faerbung",.1f);setParam(*q,"intensitaet",.2f);setParam(*q,"fahrtX",.9f);setParam(*q,"fahrtY",.8f);setParam(*q,"fahrtStart",1);setParam(*q,"fahrtTakte",4);setParam(*q,"fahrt",1);
 for(int grid=0;grid<4;++grid){setParam(*q,"wechsel",grid);const auto driveFile=q->renderMidiFile(16);auto input=driveFile.createInputStream();juce::MidiFile mf;CHECK(input&&mf.readFrom(*input));std::vector<Note> expected;
  for(int tr=0;tr<mf.getNumTracks();++tr)for(int e=0;e<mf.getTrack(tr)->getNumEvents();++e){const auto m=mf.getTrack(tr)->getEventPointer(e)->message;juce::MidiBuffer b;b.addEvent(m,0);record(b,std::llround(m.getTimeStamp())*25,expected);}
  std::sort(expected.begin(),expected.end());for(int block:{128,1024}){auto heard=run(*q,16,block);std::sort(heard.begin(),heard.end());CHECK(heard==expected);}driveFile.deleteFile();}
 setParam(*q,"fahrt",0);
 auto description=juce::JSON::parse(q->customFieldDescription());CHECK(description.isObject()&&description["points"].size()==8&&description["roles"].size()==9);
 // Production control changes, field switches, swing, seek/loop and note ownership.
 for(int block:{128,1024}){auto moving=std::make_unique<StromscoreProcessor>();CHECK(moving->replaceCustomLibrary(l,error));setParam(*moving,"komponist",static_cast<float>(stromscore::composition::customStyleIndex));setParam(*moving,"aufbau",0);setParam(*moving,"melodie",1);setParam(*moving,"swing",.4f);
  FakeHost host;moving->setPlayHead(&host);moving->prepareToPlay(48000,block);juce::AudioBuffer<float> audio(2,block);juce::MidiBuffer midi;midi.ensureSize(65536);Counts ledger;std::set<uint64_t> heard;
  const auto immutable=libraryState(moving->customLibrary()).toXmlString();
  const int control=12000,total=32*96000;int stage=-1;
  for(int at=0;at<total;){const int n=std::min({block,total-at,control-at%control});audio.setSize(2,n,false,false,true);const int step=at/96000;
   if(step!=stage){stage=step;const int point=(step/4)%8;setParam(*moving,"faerbung",l.fields[0].points[point].x);setParam(*moving,"intensitaet",l.fields[0].points[point].y);setParam(*moving,"unruhe",step%3*.45f);setParam(*moving,"dichte",step%2?.25f:1.f);setParam(*moving,"harmonyLock",step>=8&&step<12?1:0);
    if(step==28)setParam(*moving,"komponist",0);if(step==30)setParam(*moving,"komponist",static_cast<float>(stromscore::composition::customStyleIndex));
    if(step==10)moving->requestInterpretation();if(step==14)moving->requestInterpretation(true);
    setParam(*moving,"mute5",step==16?1:0);setParam(*moving,"solo6",step==18?1:0);
    setParam(*moving,"padPattern",step>=24&&step<26?2:0);setParam(*moving,"bassPattern",step>=24&&step<26?3:0);
   }
   host.ppq=at/24000.;if(stage>=20&&stage<24)host.ppq-=32.;midi.clear();{NoCHeap c;NoAllocations guard;moving->processBlock(audio,midi);}collect(midi,ledger);if(moving->customInUse.load())heard.insert(moving->customInUse.load());at+=n;
  }
  host.playing=false;midi.clear();moving->processBlock(audio,midi);collect(midi,ledger);CHECK(!ledger.broken&&ledger.ons==ledger.offs&&heard.size()>=4);CHECK(libraryState(moving->customLibrary()).toXmlString()==immutable);moving->setPlayHead(nullptr);
 }
 // Real controls and both themes; no loss of the square XY field.
 struct GuiSteps:juce::Timer{std::vector<std::function<void()>> steps;size_t index=0;void timerCallback()override{steps[index++]();if(index==steps.size()){stopTimer();juce::MessageManager::getInstance()->stopDispatchLoop();}}} sequence;
 std::array<std::unique_ptr<StromscoreProcessor>,2> uiProcessors;std::array<std::unique_ptr<juce::AudioProcessorEditor>,2> editors;
 for(int theme=0;theme<2;++theme){uiProcessors[theme]=std::make_unique<StromscoreProcessor>();auto* ui=uiProcessors[theme].get();CHECK(ui->replaceCustomLibrary(l,error));setParam(*ui,"komponist",static_cast<float>(stromscore::composition::customStyleIndex));ui->uiTheme.store(theme);editors[theme].reset(ui->createEditor());auto* editor=editors[theme].get();editor->setVisible(true);
  auto* style=dynamic_cast<juce::ComboBox*>(drumFind(*editor,"komponist"));auto* remember=dynamic_cast<juce::TextButton*>(drumFind(*editor,"remember-idea"));auto* builder=dynamic_cast<juce::TextButton*>(drumFind(*editor,"custom-view-button"));CHECK(style&&style->getNumItems()==stromscore::composition::customStyleIndex+1&&style->getText()=="CUSTOM"&&remember&&builder);
  sequence.steps.push_back([=]{
   MoodPad* pad=nullptr;std::function<void(juce::Component&)> find=[&](juce::Component& c){if(auto* m=dynamic_cast<MoodPad*>(&c))pad=m;for(auto* child:c.getChildren())find(*child);};find(*editor);CHECK(pad&&pad->getWidth()==208&&pad->getHeight()==208&&pad->customField&&pad->customPoints.points.size()==8);
   if(snapshotDirectory){juce::File folder(juce::String::fromUTF8(snapshotDirectory));folder.createDirectory();auto output=folder.getChildFile(theme?"custom-normal-light.png":"custom-normal-dark.png").createOutputStream();CHECK(output);juce::PNGImageFormat png;CHECK(png.writeImageToStream(editor->createComponentSnapshot(editor->getLocalBounds()),*output));}
   builder->onClick();
  });
  sequence.steps.push_back([=]{auto* custom=drumFind(*editor,"custom-builder");CHECK(custom&&custom->isVisible());auto* canvas=drumFind(*editor,"custom-canvas");CHECK(canvas&&canvas->getWidth()==canvas->getHeight());
   if(snapshotDirectory){juce::File folder(juce::String::fromUTF8(snapshotDirectory));auto output=folder.getChildFile(theme?"custom-builder-light.png":"custom-builder-dark.png").createOutputStream();CHECK(output);juce::PNGImageFormat png;CHECK(png.writeImageToStream(editor->createComponentSnapshot(editor->getLocalBounds()),*output));}
   auto* create=dynamic_cast<juce::TextButton*>(drumFind(*editor,"custom-new-field"));auto* add=dynamic_cast<juce::TextButton*>(drumFind(*editor,"custom-add"));auto* distribute=dynamic_cast<juce::TextButton*>(drumFind(*editor,"custom-distribute"));auto* remove=dynamic_cast<juce::TextButton*>(drumFind(*editor,"custom-remove-point"));CHECK(create&&add&&distribute&&remove);
   // Existing older selection, then a new/duplicate MERKEN request by identity.
   auto* view=dynamic_cast<CustomStyleEditor*>(custom);auto* list=dynamic_cast<juce::ListBox*>(drumFind(*editor,"custom-favorites"));CHECK(view&&list);
   list->selectRow(3);const auto older=ui->customLibrary().favorites[1].material;
   const auto beforePoints=ui->customLibrary().fields[0].points.size();CHECK(ui->rememberMaterial(older));view->refresh();
   CHECK(ui->customLibrary().favorites[ui->customLibrary().favorites.size()-1-list->getSelectedRow()].material.id==older.id);
   CHECK(ui->customLibrary().fields[0].points.size()==beforePoints); // no automatic placement
   list->selectRow(2);view->refresh();CHECK(list->getSelectedRow()==2); // explicit choice wins
   CHECK(ui->rememberMaterial(older));view->refresh();CHECK(list->getSelectedRow()==6); // repeat same ID is a fresh request
   create->onClick();add->onClick();auto document=ui->customLibrary();CHECK(document.fields[1].points.back().material.id==older.id);CHECK(document.fields.size()==2&&document.fields[1].points.size()==1&&!document.fields[1].points[0].manual);const auto id=document.fields[1].points[0].material.id;
   distribute->onClick();document=ui->customLibrary();CHECK(document.fields[1].points[0].material.id==id);
   auto* field=dynamic_cast<CustomFieldCanvas*>(canvas);CHECK(field&&field->onMove);field->onMove(0,.3f,.7f);distribute->onClick();document=ui->customLibrary();CHECK(document.fields[1].points[0].x==.3f&&document.fields[1].points[0].y==.7f&&document.fields[1].points[0].manual);
   field->onSelect(0);auto* name=dynamic_cast<juce::TextEditor*>(drumFind(*editor,"custom-point-name"));CHECK(name);name->setText("Mein Punkt",false);name->onReturnKey();CHECK(ui->customLibrary().fields[1].points[0].name=="Mein Punkt");
   remove->onClick();CHECK(ui->customLibrary().fields[1].points.empty()&&ui->customLibrary().favorites.size()==8);
  });
 }
 sequence.startTimer(100);juce::MessageManager::getInstance()->runDispatchLoop();CHECK(sequence.index==sequence.steps.size());
 std::cout<<"CustomStyle: eight actual styles; capture, replay, relocation, notes/CC export, field/project files, invalid references, independent instances, allocation guard, both GUI themes passed\n";return 0;
}
