// Real APVTS edits while the host is running, including MIDI/CC output.
static int testRoleReentryProcessor()
{
 using namespace stromscore;
 for(int role:{kFlaeche,kBass})for(int event=0;event<4;++event){
  StromscoreProcessor q;FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;q.setPlayHead(&host);q.prepareToPlay(48000,480);
  setParam(q,"aufbau",0);setParam(q,"fahrt",0);setParam(q,"szenenLaenge",0);setParam(q,"eigeneFolge",1);
  setParam(q,"intensitaet",.8f);setParam(q,"unruhe",.2f);setParam(q,"padPattern",PadHeld);setParam(q,"bassPattern",BassHeld);setParam(q,"dynamikCc",1);
  const auto mute="mute"+juce::String(role+1),solo="solo"+juce::String(role+1),other="solo"+juce::String(2-role);
  for(int l=0;l<kNumLayers;++l)setParam(q,("mute"+juce::String(l+1)).toRawUTF8(),l!=role);
  if(event==1){setParam(q,("mute"+juce::String(2-role)).toRawUTF8(),0);setParam(q,solo.toRawUTF8(),1);}
  if(event==3)setParam(q,role==kFlaeche?"padPattern":"bassPattern",role==kFlaeche?PadPulse:BassQuarter);
  const int oldChannel=role==kFlaeche?1:3;Counts ledger;int newAttacks=0;
  juce::AudioBuffer<float> audio(2,480);juce::MidiBuffer midi;midi.ensureSize(65536);
  for(int at=0;at<3*28800;at+=480){
   if(at==36000){if(event==0)setParam(q,mute.toRawUTF8(),1);if(event==1){setParam(q,solo.toRawUTF8(),0);setParam(q,other.toRawUTF8(),1);}}
   if(at==64800){if(event==0)setParam(q,mute.toRawUTF8(),0);if(event==1){setParam(q,solo.toRawUTF8(),1);setParam(q,other.toRawUTF8(),0);}
    if(event==2)setParam(q,role==kFlaeche?"kanal1":"kanal3",9);
    if(event==3)setParam(q,role==kFlaeche?"padPattern":"bassPattern",role==kFlaeche?PadHeld:BassHeld);}
   host.ppq=at/28800.;midi.clear();{NoAllocations cpp;NoCHeap heap;q.processBlock(audio,midi);}collect(midi,ledger);
   if(at==64800)for(auto e:midi)if(e.getMessage().isNoteOn()&&e.getMessage().getChannel()==(event==2?10:oldChannel))++newAttacks;
  }
  CHECK(newAttacks>0);host.playing=false;midi.clear();q.processBlock(audio,midi);collect(midi,ledger);CHECK(!ledger.broken&&ledger.ons==ledger.offs);
  q.setPlayHead(nullptr);
 }
 std::cout<<"Eight real processor Mute/Solo/channel/pattern reentries with CC passed\n";return 0;
}
