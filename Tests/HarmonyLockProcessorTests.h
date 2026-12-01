static int testHarmonyLockProcessor(float density=1.f){
 using namespace stromscore;using Row=std::tuple<long long,int,int,int,int>;int acceptedAlternatives=0;
 for(int style=0;style<8;++style){
  auto p=std::make_unique<StromscoreProcessor>();FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;
  p->setPlayHead(&host);p->prepareToPlay(48000,512);setParam(*p,"dichte",density);setParam(*p,"komponist",style);setParam(*p,"aufbau",0);setParam(*p,"szenenLaenge",0);
  setParam(*p,"faerbung",.45f);setParam(*p,"intensitaet",.75f);setParam(*p,"unruhe",.65f);
  juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer midi;midi.ensureSize(131072);Counts ledger;LockedHarmony saved;
  for(int at=0;at<16*115200;at+=512){host.ppq=at/28800.;if(at==4*115200)setParam(*p,"harmonyLock",1);
   if(at>=4*115200&&at%115200==0&&!(at>8*115200&&at<10*115200)&&!(at>12*115200&&at<14*115200)){const double phase=at/115200.;setParam(*p,"faerbung",.5f+.49f*std::sin(phase));setParam(*p,"intensitaet",.5f+.49f*std::sin(phase+1));setParam(*p,"unruhe",.5f+.49f*std::sin(phase+2));}
   const bool request=at==8*115200||(at==12*115200&&p->alternativeHistory.load()>0);
   if(request)p->requestInterpretation(at==12*115200);
   midi.clear();{NoCHeap heap;NoAllocations guard;p->processBlock(audio,midi);}if(request)alternativeWait(*p);collect(midi,ledger);CHECK(!ledger.broken);
   const auto lock=p->currentSettings().lockedHarmony;
   if(at>=4*115200){CHECK(lock.valid);if(!saved.valid)saved=lock;CHECK(lock.source==saved.source&&lock.count==saved.count);for(int i=0;i<lock.count;++i)CHECK(lock.chords[i].root==saved.chords[i].root&&lock.chords[i].type==saved.chords[i].type&&lock.chords[i].bars==saved.chords[i].bars&&lock.chords[i].bass==saved.chords[i].bass);}
  }
  acceptedAlternatives+=p->alternativeHistory.load()>0;
  juce::MemoryBlock state;p->getStateInformation(state);host.playing=false;midi.clear();p->processBlock(audio,midi);collect(midi,ledger);CHECK(!ledger.broken&&ledger.ons==ledger.offs);
  auto q=std::make_unique<StromscoreProcessor>();FakeHost other;other.playing=false;other.bpm=100;other.numerator=4;other.denominator=4;q->setPlayHead(&other);q->prepareToPlay(48000,512);
  q->setStateInformation(state.getData(),static_cast<int>(state.getSize()));CHECK(std::abs(q->currentSettings().density-density)<1.e-6f);CHECK(q->currentSettings().harmonyLock&&q->currentSettings().lockedHarmony.source==saved.source);
  midi.clear();q->processBlock(audio,midi);CHECK(q->currentSettings().lockedHarmony.source==saved.source);
  auto file=q->renderMidiFile(8);auto stream=file.createInputStream();juce::MidiFile mf;CHECK(stream&&mf.readFrom(*stream));std::vector<Row> exported,live;
  auto add=[](auto& rows,const juce::MidiMessage& m,long long tick){if(m.isNoteOnOrOff())rows.emplace_back(tick,m.isNoteOn()?1:0,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0);else if(m.isController()&&!m.isAllNotesOff())rows.emplace_back(tick,2,m.getChannel(),m.getControllerNumber(),m.getControllerValue());};
  for(int tr=0;tr<mf.getNumTracks();++tr)for(int e=0;e<mf.getTrack(tr)->getNumEvents();++e){const auto& m=mf.getTrack(tr)->getEventPointer(e)->message;add(exported,m,std::llround(m.getTimeStamp()));}
  other.playing=true;Counts check;const int total=8*115200;
  for(int at=0;at<total;at+=512){audio.setSize(2,std::min(512,total-at));other.ppq=at/28800.;midi.clear();{NoCHeap heap;NoAllocations guard;q->processBlock(audio,midi);}collect(midi,check);for(auto e:midi)add(live,e.getMessage(),std::llround((at+e.samplePosition)/30.));}
  other.playing=false;midi.clear();q->processBlock(audio,midi);collect(midi,check);for(auto e:midi)add(live,e.getMessage(),total/30);std::sort(live.begin(),live.end());std::sort(exported.begin(),exported.end());CHECK(live==exported&&!live.empty());CHECK(!check.broken&&check.ons==check.offs);
  stream.reset();file.deleteFile();p->setPlayHead(nullptr);q->setPlayHead(nullptr);
  std::cout<<"Harmony lock processor style "<<style<<": XYZ/state/live/export/ownership passed\n";
 }
 CHECK(acceptedAlternatives>0);return 0;
}
