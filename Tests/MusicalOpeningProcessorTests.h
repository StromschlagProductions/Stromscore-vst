// Actual APVTS/host drive and actual renderMidiFile(), not two engine wrappers.
static int testMusicalOpeningProcessor()
{
 using Row=std::tuple<long long,int,int,int,int>;
 for(int style=0;style<8;++style)for(float y:{0.f,.12f,.8f})for(float swing:{0.f,.6f}){
  StromscoreProcessor q;FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;q.setPlayHead(&host);q.prepareToPlay(48000,512);
  setParam(q,"komponist",float(style));setParam(q,"aufbau",0);setParam(q,"szenenLaenge",0);setParam(q,"key",2.f);
  setParam(q,"faerbung",.1f);setParam(q,"intensitaet",y);setParam(q,"unruhe",1.f);setParam(q,"melodie",1);setParam(q,"dynamikCc",1);
  setParam(q,"fahrtX",.9f);setParam(q,"fahrtY",y);setParam(q,"fahrtTakte",16);setParam(q,"fahrtStart",1);setParam(q,"fahrt",1);
  setParam(q,"variation",3);setParam(q,"abwechslung",.1f);setParam(q,"swing",swing);
  std::vector<Row> live,exported;auto add=[](auto& rows,const juce::MidiMessage& m,long long tick){
   if(m.isNoteOnOrOff())rows.emplace_back(tick,m.isNoteOn()?1:0,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0);
   else if(m.isController()&&!m.isAllNotesOff())rows.emplace_back(tick,2,m.getChannel(),m.getControllerNumber(),m.getControllerValue());};
  juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer messages;messages.ensureSize(65536);Counts ledger;
  // The host tempo is delivered by processBlock, not setPlayHead. Prime a
  // stopped block so export and live playback both use the requested 100 BPM.
  host.playing=false;q.processBlock(audio,messages);
  for(auto event:messages)CHECK(!event.getMessage().isNoteOn());
  host.playing=true;
  auto file=q.renderMidiFile(24);auto stream=file.createInputStream();juce::MidiFile midi;
  // Compare actual exported events, without JUCE synthesising extra note-offs
  // after reordering simultaneous zero-tick on/off pairs during import.
  CHECK(stream&&midi.readFrom(*stream,false));
  for(int tr=0;tr<midi.getNumTracks();++tr)for(int i=0;i<midi.getTrack(tr)->getNumEvents();++i){const auto& m=midi.getTrack(tr)->getEventPointer(i)->message;add(exported,m,std::llround(m.getTimeStamp()));}
  const int end=24*115200;
  for(int at=0;at<end;at+=512){host.ppq=at/28800.;messages.clear();{NoAllocations cpp;NoCHeap heap;q.processBlock(audio,messages);}collect(messages,ledger);
   for(auto event:messages)add(live,event.getMessage(),std::llround((at+event.samplePosition)/30.));}
  host.playing=false;messages.clear();q.processBlock(audio,messages);collect(messages,ledger);for(auto event:messages)add(live,event.getMessage(),end/30);
  std::sort(live.begin(),live.end());std::sort(exported.begin(),exported.end());
  if(live!=exported){
   std::cerr<<"Musical opening mismatch style="<<style<<" y="<<y<<" swing="<<swing<<" live="<<live.size()<<" export="<<exported.size()<<"\n";
   const auto at=std::mismatch(live.begin(),live.end(),exported.begin(),exported.end());
   auto print=[](const char* label,const Row& row){std::cerr<<label<<" tick="<<std::get<0>(row)<<" type="<<std::get<1>(row)<<" channel="<<std::get<2>(row)<<" note="<<std::get<3>(row)<<" value="<<std::get<4>(row)<<"\n";};
   if(at.first!=live.end())print("live",*at.first);if(at.second!=exported.end())print("export",*at.second);
  }
  CHECK(live==exported&&!live.empty());CHECK(!ledger.broken&&ledger.ons==ledger.offs);
  q.setPlayHead(nullptr);stream.reset();file.deleteFile();
 }
 std::cout<<"Musical opening: 48 actual APVTS drive/live/export cases at low/high intensity and extreme unrest passed\n";return 0;
}
