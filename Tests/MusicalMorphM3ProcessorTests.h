// Normal APVTS field drive, actual plugin MIDI and actual file exporter.
static int testMusicalMorphM3Processor(){
 using Row=std::tuple<long long,int,int,int,int>;
 const int pairs[][2]={{30010,30036},{30003,30004},{30004,30042},{30004,30006},{30019,30020},{30041,1003},{30027,30045},{30018,30013}};
 int cases=0;
 for(const auto& pair:pairs)for(float z:{0.f,.5f,1.f})for(bool lead:{false,true}){
  const auto profile=stromscore::composition::ProfileId::johnBarry;
  const auto& a=stromscore::wendungAt(stromscore::GenreScore,stromscore::wendungIndex(stromscore::GenreScore,static_cast<stromscore::WendungId>(pair[0]),profile),profile);
  const auto& b=stromscore::wendungAt(stromscore::GenreScore,stromscore::wendungIndex(stromscore::GenreScore,static_cast<stromscore::WendungId>(pair[1]),profile),profile);
  StromscoreProcessor q;FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;q.setPlayHead(&host);q.prepareToPlay(48000,512);
  setParam(q,"komponist",1);setParam(q,"aufbau",0);setParam(q,"szenenLaenge",0);setParam(q,"key",cases%12);
  setParam(q,"faerbung",a.x);setParam(q,"intensitaet",a.y);setParam(q,"unruhe",z);setParam(q,"melodie",lead?1:0);setParam(q,"motiv",1);setParam(q,"dynamikCc",1);setParam(q,"swing",lead?.6f:0.f);
  setParam(q,"fahrtX",b.x);setParam(q,"fahrtY",b.y);setParam(q,"fahrtTakte",16);setParam(q,"fahrtStart",1);setParam(q,"fahrt",1);
  std::vector<Row> live,exported;auto add=[](auto& rows,const juce::MidiMessage& m,long long tick){if(m.isNoteOnOrOff())rows.emplace_back(tick,m.isNoteOn()?1:0,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0);else if(m.isController()&&!m.isAllNotesOff())rows.emplace_back(tick,2,m.getChannel(),m.getControllerNumber(),m.getControllerValue());};
  juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer messages;messages.ensureSize(65536);Counts ledger;
  host.playing=false;q.processBlock(audio,messages);host.playing=true;
  auto file=q.renderMidiFile(24);auto stream=file.createInputStream();juce::MidiFile midi;CHECK(stream&&midi.readFrom(*stream,false));
  for(int tr=0;tr<midi.getNumTracks();++tr)for(int i=0;i<midi.getTrack(tr)->getNumEvents();++i){const auto& m=midi.getTrack(tr)->getEventPointer(i)->message;add(exported,m,std::llround(m.getTimeStamp()));}
  constexpr int end=24*115200;
  for(int at=0;at<end;at+=512){host.ppq=at/28800.;messages.clear();{NoAllocations cpp;NoCHeap heap;q.processBlock(audio,messages);}collect(messages,ledger);for(auto event:messages)add(live,event.getMessage(),std::llround((at+event.samplePosition)/30.));}
  host.playing=false;messages.clear();q.processBlock(audio,messages);collect(messages,ledger);for(auto event:messages)add(live,event.getMessage(),end/30);
  std::sort(live.begin(),live.end());std::sort(exported.begin(),exported.end());
  if(live!=exported)std::cerr<<"M3 live/export mismatch "<<pair[0]<<"/"<<pair[1]<<" Z="<<z<<" foreground="<<lead<<" live="<<live.size()<<" file="<<exported.size()<<'\n';
  CHECK(live==exported&&!live.empty());CHECK(!ledger.broken&&ledger.ons==ledger.offs);
  q.setPlayHead(nullptr);stream.reset();file.deleteFile();++cases;
 }
 std::cout<<"M3 processor: "<<cases<<" actual APVTS AUTO field-drive cases, Z0/50/100, all keys, CC, Swing/foreground, real file/live equality, ownership/allocation passed\n";return 0;
}
