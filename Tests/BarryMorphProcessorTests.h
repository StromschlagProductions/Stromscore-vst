// Real APVTS field gestures, actual processor MIDI, actual MIDI-file exporter.
static int testBarryMorphProcessor()
{
 using Row=std::tuple<long long,int,int,int,int>;
 for(float unrest:{0.f,.3f,1.f})for(int route:{1,2})for(float swing:{0.f,.6f})for(bool foreground:{false,true}){
  StromscoreProcessor q;FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;q.setPlayHead(&host);q.prepareToPlay(48000,512);
  setParam(q,"komponist",1);setParam(q,"aufbau",0);setParam(q,"szenenLaenge",0);setParam(q,"key",2);
  setParam(q,"faerbung",route==1?.08f:.24f);setParam(q,"intensitaet",route==1?.03f:.10f);setParam(q,"unruhe",unrest);
  setParam(q,"dynamikCc",1);setParam(q,"melodie",foreground?1:0);setParam(q,"motiv",1);setParam(q,"swing",swing);
  setParam(q,"fahrtX",route==1?.24f:.35f);setParam(q,"fahrtY",route==1?.10f:.45f);setParam(q,"fahrtTakte",16);setParam(q,"fahrtStart",1);setParam(q,"fahrt",1);
  std::vector<Row> live,exported;auto add=[](auto& rows,const juce::MidiMessage& m,long long tick){
   if(m.isNoteOnOrOff())rows.emplace_back(tick,m.isNoteOn()?1:0,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0);
   else if(m.isController()&&!m.isAllNotesOff())rows.emplace_back(tick,2,m.getChannel(),m.getControllerNumber(),m.getControllerValue());};
  juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer messages;messages.ensureSize(65536);Counts ledger;
  host.playing=false;q.processBlock(audio,messages);host.playing=true;
  auto file=q.renderMidiFile(24);auto stream=file.createInputStream();juce::MidiFile midi;
  // Read the file's actual messages. JUCE's default matching pass synthesizes
  // extra offs after sorting zero-tick on/off pairs; those are not in the file.
  CHECK(stream&&midi.readFrom(*stream,false));
  for(int tr=0;tr<midi.getNumTracks();++tr)for(int i=0;i<midi.getTrack(tr)->getNumEvents();++i){const auto& m=midi.getTrack(tr)->getEventPointer(i)->message;add(exported,m,std::llround(m.getTimeStamp()));}
  bool middle=false,target=false;const int end=24*115200;
  for(int at=0;at<end;at+=512){host.ppq=at/28800.;messages.clear();{NoAllocations cpp;NoCHeap heap;q.processBlock(audio,messages);}collect(messages,ledger);
   for(auto event:messages)add(live,event.getMessage(),std::llround((at+event.samplePosition)/30.));
   if(route==1){middle|=q.chordType.load()==stromscore::Min7;target|=q.chordType.load()==stromscore::Min6;}
  }
  host.playing=false;messages.clear();q.processBlock(audio,messages);collect(messages,ledger);for(auto event:messages)add(live,event.getMessage(),end/30);
  std::sort(live.begin(),live.end());std::sort(exported.begin(),exported.end());
  if(live!=exported){std::cerr<<"Barry morph export mismatch Z="<<unrest<<" route="<<route<<" swing="<<swing<<" foreground="<<foreground<<" live="<<live.size()<<" file="<<exported.size()<<'\n';
   for(int side=0;side<2;++side){std::vector<Row> delta;const auto& a=side?exported:live;const auto& b=side?live:exported;
    std::set_difference(a.begin(),a.end(),b.begin(),b.end(),std::back_inserter(delta));
    for(size_t i=0;i<std::min<size_t>(delta.size(),16);++i){auto [t,k,c,n,v]=delta[i];std::cerr<<(side?"export-only ":"live-only ")<<t<<","<<k<<","<<c<<","<<n<<","<<v<<'\n';}
   }
  }
  CHECK(live==exported&&!live.empty());CHECK(!ledger.broken&&ledger.ons==ledger.offs);if(route==1)CHECK(middle&&target);
  q.setPlayHead(nullptr);stream.reset();file.deleteFile();
 }
 // A captured bridge survives project state and remains held, not a restored H01.
 StromscoreProcessor q,loaded;FakeHost host;host.bpm=100;q.setPlayHead(&host);q.prepareToPlay(48000,512);
 setParam(q,"komponist",1);setParam(q,"aufbau",0);setParam(q,"faerbung",.16f);setParam(q,"intensitaet",.065f);setParam(q,"unruhe",.19f);
 juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer midi;host.playing=true;host.ppq=0;q.processBlock(audio,midi);CHECK(q.chordType.load()==stromscore::Min7);
 setParam(q,"harmonyLock",1);host.ppq=512/28800.;midi.clear();q.processBlock(audio,midi);
 juce::MemoryBlock state;q.getStateInformation(state);loaded.setStateInformation(state.getData(),int(state.getSize()));loaded.setPlayHead(&host);loaded.prepareToPlay(48000,512);
 host.ppq=0;midi.clear();loaded.processBlock(audio,midi);CHECK(loaded.chordType.load()==stromscore::Min7);
 loaded.setPlayHead(nullptr);q.setPlayHead(nullptr);
 std::cout<<"Barry morph processor: 24 real zero/moderate/extreme-unrest field-drive/live/export cases, Swing, optional foreground, allocation/ownership, GUI harmonic state and held-bridge project restore passed\n";return 0;
}
