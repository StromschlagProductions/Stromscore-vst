// Actual APVTS/host drive and actual renderMidiFile(), not two engine wrappers.
static int testBassTransitionProcessor()
{
 using Row=std::tuple<long long,int,int,int,int>;
 for(int key:{0,2,11})for(float swing:{0.f,.6f})for(bool reverse:{false,true}){
  StromscoreProcessor q;FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;q.setPlayHead(&host);q.prepareToPlay(48000,512);
  setParam(q,"komponist",5);setParam(q,"aufbau",0);setParam(q,"szenenLaenge",0);setParam(q,"key",float(key));
  setParam(q,"faerbung",.3f);setParam(q,"intensitaet",reverse?.9f:.18f);setParam(q,"unruhe",.4f);
  setParam(q,"fahrtX",.3f);setParam(q,"fahrtY",reverse?.18f:.9f);setParam(q,"fahrtTakte",32);setParam(q,"fahrtStart",1);setParam(q,"fahrt",1);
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
  auto file=q.renderMidiFile(40);auto stream=file.createInputStream();juce::MidiFile midi;CHECK(stream&&midi.readFrom(*stream));
  for(int tr=0;tr<midi.getNumTracks();++tr)for(int i=0;i<midi.getTrack(tr)->getNumEvents();++i){const auto& m=midi.getTrack(tr)->getEventPointer(i)->message;add(exported,m,std::llround(m.getTimeStamp()));}
  const int end=40*115200;
  for(int at=0;at<end;at+=512){host.ppq=at/28800.;messages.clear();{NoAllocations cpp;NoCHeap heap;q.processBlock(audio,messages);}collect(messages,ledger);
   for(auto event:messages)add(live,event.getMessage(),std::llround((at+event.samplePosition)/30.));}
  host.playing=false;messages.clear();q.processBlock(audio,messages);collect(messages,ledger);for(auto event:messages)add(live,event.getMessage(),end/30);
  std::sort(live.begin(),live.end());std::sort(exported.begin(),exported.end());
  if(live!=exported){
   std::cerr<<"Bass transition mismatch key="<<key<<" swing="<<swing<<" reverse="<<reverse<<" live="<<live.size()<<" export="<<exported.size()<<"\n";
   const auto at=std::mismatch(live.begin(),live.end(),exported.begin(),exported.end());
   auto print=[](const char* label,const Row& row){std::cerr<<label<<" tick="<<std::get<0>(row)<<" type="<<std::get<1>(row)<<" channel="<<std::get<2>(row)<<" note="<<std::get<3>(row)<<" value="<<std::get<4>(row)<<"\n";};
   if(at.first!=live.end())print("live",*at.first);if(at.second!=exported.end())print("export",*at.second);
  }
  CHECK(live==exported&&!live.empty());CHECK(!ledger.broken&&ledger.ons==ledger.offs);
  q.setPlayHead(nullptr);stream.reset();file.deleteFile();
 }
 std::cout<<"Auto bass transitions: 12 real processor drive/live/export cases passed\n";return 0;
}
