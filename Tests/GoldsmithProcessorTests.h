// Automatic APVTS production: no forced source index and no injected layer plans.
static int testGoldsmithProcessor(const char* report)
{
 using namespace stromscore;
 CHECK(StromscoreProcessor::profileNames()[6]=="Jerry Goldsmith");
 struct Case {float x,y,z;int reg,bars,voices,variation;float variety;};std::vector<Case> cases;
 const float positions[][3]={{0,0,0},{.1f,.1f,.1f},{.15f,.25f,.8f},{.15f,.85f,.2f},{.15f,.85f,.85f},{.85f,.2f,.2f},{.85f,.25f,.8f},{.85f,.85f,.85f},{.5f,.5f,.5f}};
 for(const auto& xyz:positions)for(int reg:{0,1})for(int voices:{0,1})cases.push_back({xyz[0],xyz[1],xyz[2],reg,64,voices,voices?9:3,reg*.5f});
 cases.push_back({.85f,.4f,.15f,0,64,2,3,.5f});cases.push_back({.4f,.6f,.3f,1,64,2,9,.5f});
 for(float y:{0.f,.05f,.1f,.15f,.2f,.25f,.3f})for(int reg:{0,1})for(int voices:{0,1})for(float x:{0.f,.2f})cases.push_back({x,y,x==0?0.f:.5f,reg,64,voices,3,.5f});
 cases.push_back({.4f,.7f,.6f,0,64,0,3,.5f});cases.push_back({.4f,.7f,.6f,1,64,0,3,.5f});
 std::ofstream log;if(report)log.open(report);int id=0,totalArp=0;
 for(const auto& c:cases){StromscoreProcessor q;FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;q.setPlayHead(&host);q.prepareToPlay(48000,512);
  setParam(q,"komponist",6);setParam(q,"aufbau",0);setParam(q,"szenenLaenge",0);setParam(q,"fahrt",0);setParam(q,"key",2);
  setParam(q,"dynamikCc",id%2?1.f:0.f);
  setParam(q,"faerbung",c.x);setParam(q,"intensitaet",c.y);setParam(q,"unruhe",c.z);setParam(q,"variation",static_cast<float>(c.variation));setParam(q,"abwechslung",c.variety);
  setParam(q,"solo6",c.voices==2?1.f:0.f);setParam(q,"melodie",c.voices?1.f:0.f);setParam(q,"mute5",c.voices?0.f:1.f);
  const int channel=id%2?12:5;setParam(q,"kanal5",static_cast<float>(channel-1));
  if(c.reg){setParam(q,"umfang3",1);setParam(q,"tief3",60);setParam(q,"hoch3",86);setParam(q,"oct3",c.reg==2?1.f:2.f);
   setParam(q,"oct2",0);setParam(q,"umfang2",1);setParam(q,"tief2",24);setParam(q,"hoch2",67);
   setParam(q,"umfang4",1);setParam(q,"tief4",60);setParam(q,"hoch4",84);}
  if(c.reg==2){setParam(q,"oct1",1);setParam(q,"umfang1",1);setParam(q,"tief1",48);setParam(q,"hoch1",84);}
  using Row=std::tuple<long long,int,int,int,int>;std::vector<Row> live,exported;
  auto add=[](std::vector<Row>& rows,const juce::MidiMessage& m,long long tick){if(m.isNoteOnOrOff())rows.emplace_back(tick,m.isNoteOn()?1:0,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0);else if(m.isController()&&!m.isAllNotesOff())rows.emplace_back(tick,2,m.getChannel(),m.getControllerNumber(),m.getControllerValue());};
  auto file=q.renderMidiFile(c.bars);auto stream=file.createInputStream();juce::MidiFile smf;CHECK(stream&&smf.readFrom(*stream));
  for(int tr=0;tr<smf.getNumTracks();++tr)for(int i=0;i<smf.getTrack(tr)->getNumEvents();++i){const auto& m=smf.getTrack(tr)->getEventPointer(i)->message;add(exported,m,std::llround(m.getTimeStamp()));}
  juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer midi;midi.ensureSize(65536);Counts ledger;std::map<int,int> counts;const int end=c.bars*115200;
  for(int at=0;at<end;at+=512){host.ppq=at/28800.;midi.clear();{NoAllocations cpp;NoCHeap heap;q.processBlock(audio,midi);}collect(midi,ledger);
   for(auto e:midi){const auto m=e.getMessage();if(m.isController())CHECK(m.getControllerNumber()<16||m.getControllerNumber()>19);add(live,m,std::llround((at+e.samplePosition)/30.));if(m.isNoteOn()){++counts[m.getChannel()];if(c.reg&&m.getChannel()==channel)CHECK(m.getNoteNumber()>=60&&m.getNoteNumber()<=86);if(c.reg&&m.getChannel()==6)CHECK(m.getNoteNumber()>=60&&m.getNoteNumber()<=84);}}}
  host.playing=false;midi.clear();q.processBlock(audio,midi);collect(midi,ledger);for(auto e:midi)add(live,e.getMessage(),c.bars*3840);
  std::sort(live.begin(),live.end());std::sort(exported.begin(),exported.end());CHECK(live==exported);CHECK(!ledger.broken&&ledger.ons==ledger.offs);
  if(c.x==0.f&&c.y==0.f&&c.z==0.f&&c.voices!=2)CHECK(counts[3]>0);
  if(c.x==.4f&&c.y==.7f&&c.z==.6f)CHECK(counts[6]>=4);
  totalArp+=counts[channel];if(log){log<<id<<','<<c.x<<','<<c.y<<','<<c.z<<','<<c.reg<<','<<c.bars<<','<<channel;for(int ch=1;ch<=16;++ch)log<<','<<counts[ch];log<<'\n';}file.deleteFile();++id;
 }
 // Real running-host transitions, including the user's register, descending
 // intensity, profile changes, mute/solo, manual control, seeks and restart.
 {StromscoreProcessor q;FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;q.setPlayHead(&host);q.prepareToPlay(48000,512);
  setParam(q,"aufbau",0);setParam(q,"szenenLaenge",0);setParam(q,"fahrt",0);setParam(q,"key",2);setParam(q,"variation",3);setParam(q,"abwechslung",.5f);
  setParam(q,"umfang3",1);setParam(q,"tief3",60);setParam(q,"hoch3",86);setParam(q,"oct2",0);setParam(q,"umfang2",1);setParam(q,"tief2",24);setParam(q,"hoch2",67);
  const int profiles[]={6,6,0,1,3,2,6,6,6,6,6,6};Counts ledger;double base=0;int heardArp=0;
  juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer midi;midi.ensureSize(65536);
  for(int phase=0;phase<12;++phase){const bool quiet=phase==0||(phase>=2&&phase<=5);setParam(q,"komponist",static_cast<float>(profiles[phase]));setParam(q,"faerbung",quiet?0.f:.5f);setParam(q,"intensitaet",quiet?0.f:.85f);setParam(q,"unruhe",quiet?0.f:.8f);
   setParam(q,"mute3",phase==8?1.f:0.f);setParam(q,"solo2",phase==9?1.f:0.f);setParam(q,"arpFigure",phase==10?1.f:0.f);setParam(q,"arpRate",phase==10?3.f:0.f);setParam(q,"follow3",phase==10?0.f:1.f);
   int arp=0,soundingPad=0;const int end=16*115200;
   for(int at=0;at<end;at+=512){host.ppq=base+at/28800.;if(phase==6&&at>=end/2)host.ppq-=16.125;if(phase==7)setParam(q,"intensitaet",.2f*std::max(0.f,1.f-at/460800.f));
    midi.clear();{NoAllocations cpp;NoCHeap heap;q.processBlock(audio,midi);}collect(midi,ledger);for(auto e:midi)if(e.getMessage().isNoteOn()&&e.getMessage().getChannel()==5){CHECK(e.getMessage().getNoteNumber()>=60&&e.getMessage().getNoteNumber()<=86);++arp;}
    for(const auto& n:ledger.open)if(n.first.first==1&&n.second>0)++soundingPad;
   }

   if(phase==8||phase==9)CHECK(arp==0);heardArp+=arp;CHECK(!ledger.broken);base+=64;
   if(phase==5){host.playing=false;midi.clear();q.processBlock(audio,midi);collect(midi,ledger);CHECK(ledger.ons==ledger.offs);host.playing=true;}
  }
  host.playing=false;midi.clear();q.processBlock(audio,midi);collect(midi,ledger);CHECK(!ledger.broken&&ledger.ons==ledger.offs);CHECK(heardArp>0);
 }
 for(bool muted:{false,true})for(bool solo:{false,true})drumRenderProcessor(6,0,true,128,true,10,120,4,4,muted,solo);
 {StromscoreProcessor q,loaded;setParam(q,"komponist",6);juce::MemoryBlock state;q.getStateInformation(state);loaded.setStateInformation(state.getData(),static_cast<int>(state.getSize()));CHECK(loaded.currentSettings().profile==stromscore::composition::ProfileId::jerryGoldsmith);}
 std::cout<<"Goldsmith P1 real processor: "<<id<<" automatic cases, balanced live/export; AR note-ons "<<totalArp<<"\n";return 0;
}
