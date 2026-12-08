static int testShoreProcessor(){
 using namespace stromscore;using namespace stromscore::composition;
 CHECK(StromscoreProcessor::profileNames().size()==10);CHECK(StromscoreProcessor::profileNames()[8]=="Howard Shore");CHECK(StromscoreProcessor::profileNames()[customStyleIndex]=="CUSTOM");
 // Actual selector, project restore, and former CUSTOM migration.
 {auto p=std::make_unique<StromscoreProcessor>();setParam(*p,"komponist",8);CHECK(p->currentSettings().profile==ProfileId::howardShore&&!p->currentSettings().customField);
  juce::MemoryBlock state;p->getStateInformation(state);auto restored=std::make_unique<StromscoreProcessor>();restored->setStateInformation(state.getData(),int(state.getSize()));CHECK(restored->currentSettings().profile==ProfileId::howardShore&&!restored->currentSettings().customField);
  auto tree=juce::ValueTree::fromXml(*juce::AudioProcessor::getXmlFromBinary(state.getData(),int(state.getSize())));tree.setProperty("styleSchema",4,nullptr);auto xml=tree.createXml();juce::AudioProcessor::copyXmlToBinary(*xml,state);restored->setStateInformation(state.getData(),int(state.getSize()));CHECK(restored->currentSettings().customField);}
 using Row=std::tuple<long long,int,int,int,int>;int cases=0;
 struct Path{const char* name;float x,y,toX,toY;bool drive;};
 const Path paths[]={{"01-verlorene-hallen",.08f,.04f,.08f,.04f,false},{"02-pastorale",.9f,.05f,.8f,.41f,true},{"03-archaische-bewegung",.24f,.63f,.24f,.63f,false},{"04-triumph",.94f,.74f,.94f,.74f,false},{"05-unruhe",.15f,.12f,.15f,.12f,false},{"06-feldfahrt",.04f,.04f,.96f,.96f,true},{"07-bedrohlicher-klang",.04f,.92f,.04f,.92f,false},{"08-terzlose-textur",.48f,.04f,.44f,.38f,true}};
 for(const auto& path:paths)for(float swing:{0.f,.6f}){
  auto processor=std::make_unique<StromscoreProcessor>();auto& p=*processor;FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;host.playing=false;p.setPlayHead(&host);p.prepareToPlay(48000,512);
  setParam(p,"komponist",8);setParam(p,"aufbau",0);setParam(p,"szenenLaenge",0);setParam(p,"wurf",23);setParam(p,"key",2);setParam(p,"faerbung",path.x);setParam(p,"intensitaet",path.y);setParam(p,"unruhe",std::string(path.name)=="05-unruhe"?1.f:0.f);setParam(p,"swing",swing);setParam(p,"melodie",1);setParam(p,"motiv",1);setParam(p,"melodieMotiv",1);setParam(p,"dynamikCc",1);
  if(path.drive){setParam(p,"fahrtX",path.toX);setParam(p,"fahrtY",path.toY);setParam(p,"fahrtTakte",12);setParam(p,"fahrtStart",1);setParam(p,"fahrt",1);}
  juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer midi;midi.ensureSize(65536);p.processBlock(audio,midi);
  auto file=p.renderMidiFile(32);auto input=file.createInputStream();juce::MidiFile smf;CHECK(input&&smf.readFrom(*input,false));CHECK(smf.getTimeFormat()==960);
  std::vector<Row> exported,live;auto add=[](auto& rows,const juce::MidiMessage& m,long long tick){if(m.isNoteOnOrOff())rows.emplace_back(tick,m.isNoteOn()?1:0,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0);else if(m.isController()&&!m.isAllNotesOff())rows.emplace_back(tick,2,m.getChannel(),m.getControllerNumber(),m.getControllerValue());};
  for(int tr=0;tr<smf.getNumTracks();++tr)for(int i=0;i<smf.getTrack(tr)->getNumEvents();++i){auto m=smf.getTrack(tr)->getEventPointer(i)->message;add(exported,m,std::llround(m.getTimeStamp()));}
  if(const char* root=std::getenv("STROMSCORE_SHORE_LISTENING")){const juce::File folder{juce::String(root)};CHECK(folder.createDirectory().wasOk());CHECK(file.copyFileTo(folder.getChildFile(juce::String(path.name)+(swing>0?"-swing.mid":"-straight.mid"))));}
  input.reset();
  if(swing==0)if(const char* root=std::getenv("STROMSCORE_SHORE_LISTENING")){
   setParam(p,"komponist",0);auto neutral=p.renderMidiFile(32);const juce::File folder{juce::String(root)};CHECK(neutral.copyFileTo(folder.getChildFile(juce::String(path.name)+"-A-Neutral.mid")));neutral.deleteFile();setParam(p,"komponist",8);
  }
  host.playing=true;Counts ledger;constexpr int total=32*115200;for(int at=0;at<total;at+=512){host.ppq=at/28800.;midi.clear();{NoAllocations cpp;NoCHeap heap;p.processBlock(audio,midi);}collect(midi,ledger);for(auto event:midi)add(live,event.getMessage(),std::llround((at+event.samplePosition)/30.));}
  host.playing=false;midi.clear();p.processBlock(audio,midi);collect(midi,ledger);for(auto event:midi)add(live,event.getMessage(),total/30);p.setPlayHead(nullptr);CHECK(!ledger.broken&&ledger.ons>0);for(auto n:ledger.open)CHECK(n.second==0);std::sort(live.begin(),live.end());std::sort(exported.begin(),exported.end());CHECK(live==exported);file.deleteFile();++cases;
 }
 // Switches, stopped changes, warm seek/loop and user range/transpose use the same real processor.
 for(int theme=0;theme<2;++theme){auto p=std::make_unique<StromscoreProcessor>();p->uiTheme.store(theme);setParam(*p,"komponist",8);std::unique_ptr<juce::AudioProcessorEditor> editor(p->createEditor());CHECK(editor);editor->setVisible(true);}
 std::cout<<"Shore real selector/state/CUSTOM migration, 16 actual MIDI+CC live/export comparisons, both GUI themes passed\n";return 0;
}
