static int testExpressionProcessor()
{
 using Row=std::tuple<long long,int,int,int,int>;
 auto add=[](auto& rows,const juce::MidiMessage& m,long long tick){
  if(m.isNoteOnOrOff())rows.emplace_back(tick,m.isNoteOn()?1:0,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0);
  else if(m.isController()&&!m.isAllNotesOff())rows.emplace_back(tick,2,m.getChannel(),m.getControllerNumber(),m.getControllerValue());};
 for(int style=0;style<8;++style){
  auto p=std::make_unique<StromscoreProcessor>();FakeHost host;host.playing=false;host.numerator=4;host.denominator=4;
  p->setPlayHead(&host);p->prepareToPlay(48000,512);setParam(*p,"komponist",float(style));setParam(*p,"aufbau",0);setParam(*p,"dynamikCc",1);
  setParam(*p,"faerbung",.45f);setParam(*p,"intensitaet",.8f);setParam(*p,"unruhe",.65f);setParam(*p,"melodie",1);setParam(*p,"dichte",.35f);setParam(*p,"swing",.6f);
  juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer midi;midi.ensureSize(65536);
  midi.clear();p->processBlock(audio,midi);
  auto file=p->renderMidiFile(8);auto stream=file.createInputStream();juce::MidiFile mf;CHECK(stream&&mf.readFrom(*stream));std::vector<Row> exported,live;
  for(int tr=0;tr<mf.getNumTracks();++tr)for(int e=0;e<mf.getTrack(tr)->getNumEvents();++e){const auto& m=mf.getTrack(tr)->getEventPointer(e)->message;add(exported,m,std::llround(m.getTimeStamp()));}
  Counts ledger;host.playing=true;
  for(int at=0;at<8*96000;at+=512){host.ppq=at/24000.;midi.clear();{NoAllocations cpp;NoCHeap heap;p->processBlock(audio,midi);}collect(midi,ledger);for(auto event:midi)add(live,event.getMessage(),std::llround((at+event.samplePosition)/25.));}
  host.playing=false;midi.clear();p->processBlock(audio,midi);collect(midi,ledger);for(auto event:midi)add(live,event.getMessage(),8*3840);
  std::sort(live.begin(),live.end());std::sort(exported.begin(),exported.end());CHECK(live==exported&&!live.empty());CHECK(!ledger.broken&&ledger.ons==ledger.offs);
  // Project mapping/ranges and enable state retain their real values.
  juce::MemoryBlock state;p->getStateInformation(state);StromscoreProcessor restored;restored.setStateInformation(state.getData(),int(state.getSize()));
  CHECK(restored.currentSettings().dynamics&&restored.currentSettings().density==.35f);
  for(int kind=0;kind<2;++kind)for(int ch=0;ch<16;++ch){CHECK(restored.currentSettings().ccLo[kind][ch]==p->currentSettings().ccLo[kind][ch]);CHECK(restored.currentSettings().ccHi[kind][ch]==p->currentSettings().ccHi[kind][ch]);}
  stream.reset();file.deleteFile();p->setPlayHead(nullptr);
 }
 // A mapping change must not leave the previously controlled assignment behind.
 {StromscoreProcessor p;FakeHost host;host.playing=false;p.setPlayHead(&host);p.prepareToPlay(48000,128);
  juce::AudioBuffer<float> audio(2,128);juce::MidiBuffer midi;midi.ensureSize(65536);
  setParam(p,"dynamikCc",1);p.ccOut[0]=21;p.ccOut[1]=22;p.processBlock(audio,midi);
  p.ccOut[0]=1;p.ccOut[1]=11;midi.clear();p.processBlock(audio,midi);setParam(p,"dynamikCc",0);midi.clear();{NoAllocations cpp;NoCHeap heap;p.processBlock(audio,midi);}
  std::set<std::pair<int,int>> resets;for(auto event:midi){const auto m=event.getMessage();if(!m.isController())continue;CHECK(m.getControllerValue()==127);CHECK(m.getControllerNumber()==1||m.getControllerNumber()==11||m.getControllerNumber()==21||m.getControllerNumber()==22);CHECK(resets.insert({m.getChannel(),m.getControllerNumber()}).second);}
  CHECK(resets.size()==36);midi.clear();p.processBlock(audio,midi);CHECK(midi.isEmpty());p.setPlayHead(nullptr);
 }
 // Equal IDs have one owner; a disabled individual output cannot send its CC.
 {StromscoreProcessor p;FakeHost host;p.setPlayHead(&host);p.prepareToPlay(48000,128);setParam(p,"aufbau",0);setParam(p,"intensitaet",.8f);setParam(p,"dynamikCc",1);
  p.ccOut[0]=74;p.ccOut[1]=74;juce::AudioBuffer<float> audio(2,128);juce::MidiBuffer midi;midi.ensureSize(65536);int controls=0;
  for(int i=0;i<1000;++i){host.ppq=i*128/24000.;midi.clear();{NoAllocations cpp;NoCHeap heap;p.processBlock(audio,midi);}std::set<std::tuple<int,int,int>> unique;for(auto event:midi){const auto m=event.getMessage();if(!m.isController())continue;CHECK(m.getControllerNumber()==74);CHECK(unique.insert({event.samplePosition,m.getChannel(),74}).second);++controls;}}
  CHECK(controls>0);host.playing=false;midi.clear();p.processBlock(audio,midi);p.setPlayHead(nullptr);
 }
 std::cout<<"Expression processor: eight real notes+CC live/export renders, range/state/density, mapping union reset, individual IDs and callback heap guards passed\n";return 0;
}
