using DrumRow=std::tuple<long long,int,int,int,int>;
static void drumCollect(std::vector<DrumRow>& rows,const juce::MidiBuffer& midi,long long base,double samplesPerTick){
 for(auto e:midi){const auto m=e.getMessage();const auto at=std::llround((base+e.samplePosition)/samplesPerTick);
  if(m.isNoteOnOrOff())rows.emplace_back(at,m.isNoteOn()?1:0,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0);
  else if(m.isController()&&!m.isAllNotesOff())rows.emplace_back(at,2,m.getChannel(),m.getControllerNumber(),m.getControllerValue());}
}
static std::vector<DrumRow> drumRenderProcessor(int profile,int genre,bool enabled,int block,bool exportCheck=false,int channel=10,double bpm=120,int numerator=4,int denominator=4,bool monitorMute=false,bool monitorSolo=false,int musicSolos=0){
 StromscoreProcessor q;FakeHost host;host.bpm=bpm;host.numerator=numerator;host.denominator=denominator;q.setPlayHead(&host);q.prepareToPlay(48000,block);
 setParam(q,"komponist",static_cast<float>(profile));setTestGenre(q,static_cast<float>(genre));setParam(q,"faerbung",.45f);setParam(q,"intensitaet",.8f);setParam(q,"unruhe",.8f);setParam(q,"aufbau",0);setParam(q,"szenenLaenge",0);setParam(q,"fahrt",0);
 setParam(q,"drumMute",monitorMute?1.f:0.f);setParam(q,"drumSolo",monitorSolo?1.f:0.f);
 for(int i=0;i<stromscore::kNumLayers;++i)setParam(q,("solo"+juce::String(i+1)).toRawUTF8(),(musicSolos&(1<<i))?1.f:0.f);
 if(musicSolos&(1<<stromscore::kMelodie))setParam(q,"melodie",1);
 q.drums.edit([&](auto& d){d.settings.enabled=enabled;d.settings.channel=channel;d.settings.length=32;stromscore::drums::startingPattern(d.settings,5);});
 juce::AudioBuffer<float> audio(2,block);juce::MidiBuffer midi;midi.ensureSize(262144);std::vector<DrumRow> live,fileNotes;Counts ledger;
 host.playing=false;q.processBlock(audio,midi);host.playing=true; // Cache the actual host tempo, including before export.
 const int bars=8;const double spq=48000*60/bpm;const int64_t total=static_cast<int64_t>(std::ceil(bars*numerator*4./denominator*spq));
 if(exportCheck){auto file=q.renderMidiFile(bars);auto stream=file.createInputStream();juce::MidiFile smf;CHECK(stream&&smf.readFrom(*stream));
  for(int tr=0;tr<smf.getNumTracks();++tr)for(int i=0;i<smf.getTrack(tr)->getNumEvents();++i){const auto& m=smf.getTrack(tr)->getEventPointer(i)->message;
   if(m.isNoteOnOrOff())fileNotes.emplace_back(std::llround(m.getTimeStamp()),m.isNoteOn()?1:0,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0);
   else if(m.isController()&&!m.isAllNotesOff())fileNotes.emplace_back(std::llround(m.getTimeStamp()),2,m.getChannel(),m.getControllerNumber(),m.getControllerValue());}
  file.deleteFile();}
 for(int64_t at=0;at<total;at+=block){const int n=static_cast<int>(std::min<int64_t>(block,total-at));audio.setSize(2,n);host.ppq=at/spq;midi.clear();
  {NoCHeap c;NoAllocations guard;q.processBlock(audio,midi);}collect(midi,ledger);drumCollect(live,midi,at,spq/960);}
 host.playing=false;midi.clear();q.processBlock(audio,midi);collect(midi,ledger);drumCollect(live,midi,total,spq/960);CHECK(!ledger.broken&&ledger.ons==ledger.offs);
 if(exportCheck){auto sorted=live;std::sort(sorted.begin(),sorted.end());std::sort(fileNotes.begin(),fileNotes.end());if(sorted!=fileNotes){std::cerr<<"Drum export mismatch: profile="<<profile<<" genre="<<genre<<" channel="<<channel<<" bpm="<<bpm<<" meter="<<numerator<<"/"<<denominator<<" live="<<sorted.size()<<" file="<<fileNotes.size()<<'\n';
  for(size_t i=0,count=0;i<std::min(sorted.size(),fileNotes.size())&&count<12;++i)if(sorted[i]!=fileNotes[i]){auto show=[](auto row){std::cerr<<std::get<0>(row)<<","<<std::get<1>(row)<<","<<std::get<2>(row)<<","<<std::get<3>(row)<<","<<std::get<4>(row);};std::cerr<<i<<" live ";show(sorted[i]);std::cerr<<" file ";show(fileNotes[i]);std::cerr<<'\n';++count;}}
 CHECK(sorted==fileNotes);}
 return live;
}
static void testDrumLiveChanges(){
 StromscoreProcessor q,other;FakeHost host;q.setPlayHead(&host);other.setPlayHead(&host);q.prepareToPlay(48000,128);other.prepareToPlay(48000,128);
 for(auto* instance:{&q,&other})for(int i=1;i<=6;++i)setParam(*instance,("mute"+juce::String(i)).toRawUTF8(),1);
 q.drums.edit([](auto& d){d.settings.enabled=true;for(auto& l:d.settings.lanes){l.note=36;l.setStep(0,1);}});
 juce::AudioBuffer<float> audio(2,128);juce::MidiBuffer midi;midi.ensureSize(262144);Counts ledger;int drumOns=0;
 auto run=[&](double ppq,bool bypass=false){host.ppq=ppq;midi.clear();{NoAllocations guard;NoCHeap c;if(bypass)q.processBlockBypassed(audio,midi);else q.processBlock(audio,midi);}collect(midi,ledger);CHECK(!ledger.broken);int hits=0;for(auto e:midi)if(e.getMessage().isNoteOn()){CHECK(e.getMessage().getChannel()==q.drums.document().settings.channel);++hits;}drumOns+=hits;return hits;};
 CHECK(run(0)==1); // twelve duplicate lanes: one physical attack
 q.drums.edit([](auto& d){d.settings.channel=13;});CHECK(run(128./24000)==0&&ledger.ons==ledger.offs);
 CHECK(run(4)==1);q.drums.edit([](auto& d){for(auto& l:d.settings.lanes)l.note=0;});CHECK(run(4+128./24000)==0&&ledger.ons==ledger.offs);
 CHECK(run(8)==1);q.drums.edit([](auto& d){for(auto& l:d.settings.lanes)l.mute=true;});CHECK(run(8+128./24000)==0&&ledger.ons==ledger.offs);
 q.drums.edit([](auto& d){for(auto& l:d.settings.lanes)l.mute=false;});CHECK(run(12)==1);
 q.drums.edit([](auto& d){d.settings.enabled=false;});CHECK(run(12+128./24000)==0&&ledger.ons==ledger.offs);CHECK(run(16)==0);
 q.drums.edit([](auto& d){d.settings.enabled=true;});CHECK(run(20)==1);CHECK(run(0)==1); // loop: old note released before phase-correct new hit
 host.playing=false;CHECK(run(.01)==0&&ledger.ons==ledger.offs);host.playing=true;CHECK(run(.125)==0);CHECK(run(4)==1);
 CHECK(run(4+128./24000,true)==0&&ledger.ons==ledger.offs);CHECK(run(8)==1);
 juce::MemoryBlock saved;q.getStateInformation(saved);q.setStateInformation(saved.getData(),static_cast<int>(saved.getSize()));CHECK(run(8+128./24000)==0&&ledger.ons==ledger.offs);
 CHECK(run(12)==1);juce::MemoryBlock empty;other.getStateInformation(empty);q.setStateInformation(empty.getData(),static_cast<int>(empty.getSize()));CHECK(run(12+128./24000)==0&&ledger.ons==ledger.offs);
 // An unrelated instance never inherits another instance's enabled pattern or note claims.
 midi.clear();other.processBlock(audio,midi);for(auto e:midi)CHECK(!e.getMessage().isNoteOn());CHECK(drumOns==9);
 // Drum timing and pitch ignore profile/genre/XYZ/swing and global musical CC output.
 setParam(q,"dynamikCc",1);q.drums.edit([](auto& d){d.settings.enabled=true;stromscore::drums::startingPattern(d.settings,5);});
 for(int i=0;i<7;++i){setParam(q,"komponist",static_cast<float>(i%6));setTestGenre(q,static_cast<float>(i==6));setParam(q,"swing",.8f);setParam(q,"faerbung",i/6.f);setParam(q,"intensitaet",i/6.f);setParam(q,"unruhe",i/6.f);
  CHECK(run(16.+i*4)==2);for(auto e:midi){auto m=e.getMessage();if(m.getChannel()==10)CHECK(!m.isController());}}
 host.playing=false;run(48);CHECK(ledger.ons==ledger.offs&&!ledger.broken);
}
static void testDrumActualCollision(bool monitor=false){
 StromscoreProcessor q;FakeHost host;q.setPlayHead(&host);q.prepareToPlay(48000,128);setParam(q,"aufbau",0);setParam(q,"padPattern",1);setParam(q,"intensitaet",.8f);
 for(int i=2;i<=6;++i)setParam(q,("mute"+juce::String(i)).toRawUTF8(),1);
 juce::AudioBuffer<float> audio(2,128);juce::MidiBuffer midi;midi.ensureSize(262144);q.processBlock(audio,midi);Counts ledger;collect(midi,ledger);int pitch=-1;
 for(auto e:midi)if(e.getMessage().isNoteOn()&&e.getMessage().getChannel()==1)pitch=e.getMessage().getNoteNumber();CHECK(pitch>=0);
 q.drums.edit([&](auto& d){d.settings.enabled=true;d.settings.channel=1;d.settings.lanes[0].note=pitch;d.settings.lanes[0].velocity=127;d.settings.lanes[0].setStep(1,1);});
 bool retrigger=false;for(int at=128;at<12000;at+=128){if(monitor&&at==7040)setParam(q,"drumSolo",1);host.ppq=at/24000.;midi.clear();{NoAllocations guard;NoCHeap heap;q.processBlock(audio,midi);}collect(midi,ledger);CHECK(!ledger.broken);
  for(auto e:midi)if(e.getMessage().isNoteOn()&&e.getMessage().getNoteNumber()==pitch&&e.getMessage().getVelocity()==127){CHECK(at+e.samplePosition==6000);retrigger=true;}}
 CHECK(retrigger&&ledger.open[std::make_pair(1,pitch)]==(monitor?0:1));host.playing=false;midi.clear();q.processBlock(audio,midi);collect(midi,ledger);CHECK(!ledger.broken&&ledger.ons==ledger.offs);
}
static void testDrumMonitoring(){
 // The six original groups share their nine targets with drums. Disabled
 // optional colour groups are intentionally absent from the solo selection.
 for(int context=0;context<7;++context){const int p=context==6?0:context,g=context==6?1:0;
  const auto reference=drumRenderProcessor(p,g,false,128);
  CHECK(drumRenderProcessor(p,g,true,128,true,10,120,4,4,true)==reference);
  const auto drumsOnly=drumRenderProcessor(p,g,true,128,true,10,120,4,4,false,true);
  CHECK(!drumsOnly.empty());for(auto row:drumsOnly)CHECK(std::get<2>(row)==10);
  CHECK(drumRenderProcessor(p,g,false,128,true,10,120,4,4,false,true)==reference); // disabled solo ignored
  for(int group=0;group<stromscore::kNumBaseLayers;++group)for(bool join:{false,true}){
   const int solos=1<<group;const auto events=drumRenderProcessor(p,g,true,128,true,10,120,4,4,false,join,solos);
   int drumHits=0;for(auto row:events){const int ch=std::get<2>(row);if(ch==10){CHECK(join);drumHits+=std::get<1>(row)==1;}
    else {bool allowed=false;for(int o=0;o<stromscore::kNumBaseOutputs;++o)allowed|=stromscore::kOutputLayer[o]==group&&ch==stromscore::kDefaultChannel[o];CHECK(allowed);}}
   CHECK((drumHits>0)==join);
  }
  if(context==0){const auto full=drumRenderProcessor(p,g,true,128);for(int group=stromscore::kNumBaseLayers;group<stromscore::kNumLayers;++group)CHECK(drumRenderProcessor(p,g,true,128,false,10,120,4,4,false,false,1<<group)==full);}
  const auto both=drumRenderProcessor(p,g,true,128,true,10,120,4,4,true,true,3);
  for(auto row:both)CHECK(std::get<2>(row)==10||std::get<2>(row)<=4); // multi-solo, solo > global mute
 }
 // Live mute and solo release held notes, retain phase, never replay skipped hits.
 StromscoreProcessor q;FakeHost host;q.setPlayHead(&host);q.prepareToPlay(48000,128);
 for(int i=1;i<=6;++i)setParam(q,("mute"+juce::String(i)).toRawUTF8(),1);
 q.drums.edit([](auto& d){d.settings.enabled=true;for(int i=0;i<16;++i)d.settings.lanes[0].setStep(i,1);d.settings.lanes[1].mute=true;d.settings.lanes[1].setStep(31,2);});
 const auto material=q.drums.document();std::vector<int> attacks;Counts ledger;juce::AudioBuffer<float> audio(2,128);juce::MidiBuffer midi;midi.ensureSize(262144);
 for(int at=0;at<48000;at+=128){
  if(at==128)setParam(q,"drumMute",1);if(at==5120)setParam(q,"drumMute",0);
  if(at==8192)setParam(q,"solo1",1);if(at==12288)setParam(q,"drumSolo",1);
  if(at==16384)setParam(q,"drumMute",1);if(at==20480)setParam(q,"drumSolo",0);
  if(at==24576)setParam(q,"solo1",0);if(at==28672)setParam(q,"drumMute",0);
  if(at==32768){q.drums.edit([](auto& d){d.settings.enabled=false;});setParam(q,"drumSolo",1);}
  if(at==36864)q.drums.edit([](auto& d){d.settings.enabled=true;});
  host.ppq=at/24000.;midi.clear();{NoAllocations guard;NoCHeap heap;q.processBlock(audio,midi);}collect(midi,ledger);CHECK(!ledger.broken);
  bool hit=false;for(auto e:midi)if(e.getMessage().isNoteOn()&&e.getMessage().getChannel()==10){attacks.push_back(at+e.samplePosition);hit=true;}
  CHECK((q.drumActivity.exchange(0.f)>0)==hit);
 }
 CHECK(attacks==std::vector<int>({0,6000,18000,30000,42000}));host.playing=false;midi.clear();q.processBlock(audio,midi);collect(midi,ledger);CHECK(!ledger.broken&&ledger.ons==ledger.offs);
 const auto after=q.drums.document();for(int i=0;i<12;++i){CHECK(after.settings.lanes[i].steps==material.settings.lanes[i].steps);CHECK(after.settings.lanes[i].mute==material.settings.lanes[i].mute);}
 setParam(q,"drumMute",1);setParam(q,"drumSolo",1);juce::MemoryBlock state;q.getStateInformation(state);StromscoreProcessor other;other.setStateInformation(state.getData(),static_cast<int>(state.getSize()));
 CHECK(other.apvts.getRawParameterValue("drumMute")->load()==1&&other.apvts.getRawParameterValue("drumSolo")->load()==1);
 setParam(other,"drumMute",0);CHECK(q.apvts.getRawParameterValue("drumMute")->load()==1);
 auto xml=juce::AudioProcessor::getXmlFromBinary(state.getData(),static_cast<int>(state.getSize()));CHECK(xml);auto v1=juce::ValueTree::fromXml(*xml);
 for(const char* id:{"drumMute","drumSolo"})v1.removeChild(v1.getChildWithProperty("id",id),nullptr);
 auto v1xml=v1.createXml();juce::MemoryBlock oldState;juce::AudioProcessor::copyXmlToBinary(*v1xml,oldState);other.setStateInformation(oldState.getData(),static_cast<int>(oldState.getSize()));
 CHECK(other.apvts.getRawParameterValue("drumMute")->load()==0&&other.apvts.getRawParameterValue("drumSolo")->load()==0);CHECK(other.drums.document().settings.lanes[0].steps==material.settings.lanes[0].steps);
 std::cout<<"Global drum monitoring: all profiles, all nine targets, multi-solo, phase, activity, export and state passed\n";
}
static int testDrumProcessor(){
 testDrumMonitoring();
 testDrumActualCollision();
 testDrumActualCollision(true);
 testDrumLiveChanges();
 for(int context=0;context<7;++context){const int p=context==6?0:context,g=context==6?1:0;
  const auto off=drumRenderProcessor(p,g,false,128),on=drumRenderProcessor(p,g,true,128,true);std::vector<DrumRow> music;int hits=0;
  for(auto e:on){if(std::get<2>(e)==10){CHECK(std::get<1>(e)!=2);hits+=std::get<1>(e)==1;}else music.push_back(e);}CHECK(music==off&&hits>100);
 }
 for(double bpm:{73.,173.})for(int num:{3,5,7}){const auto a=drumRenderProcessor(5,0,true,64,true,10,bpm,num,8),b=drumRenderProcessor(5,0,true,1024,false,10,bpm,num,8);CHECK(a==b);}
 drumRenderProcessor(0,0,true,128,true,1); // actual shared musical/drum MIDI channel
 // Complete document roundtrip, instance independence and retained steps 17-32.
 StromscoreProcessor first,second;first.drums.edit([](auto& d){d.settings.enabled=true;d.settings.channel=16;d.settings.length=16;d.names[11]="Orchester Metall";d.settings.lanes[11].note=127;d.settings.lanes[11].velocity=120;d.settings.lanes[11].mute=true;d.settings.lanes[11].setStep(31,2);});
 juce::MemoryBlock state;first.getStateInformation(state);second.setStateInformation(state.getData(),static_cast<int>(state.getSize()));const auto restored=second.drums.document();
 CHECK(restored.settings.enabled&&restored.settings.channel==16&&restored.settings.length==16&&restored.names[11]=="Orchester Metall");
 CHECK(restored.settings.lanes[11].step(31)==2&&restored.settings.lanes[11].note==127&&restored.settings.lanes[11].mute&&restored.settings.lanes[11].velocity==120);
 second.drums.edit([](auto& d){d.settings.lanes[11].steps=0;});CHECK(first.drums.document().settings.lanes[11].step(31)==2);
 // Untrusted project values cannot escape MIDI/raster bounds.
 DrumState invalid;invalid.edit([](auto& d){d.settings.channel=99;d.settings.length=17;d.settings.lanes[0].note=-12;d.settings.lanes[0].velocity=999;d.settings.lanes[0].setStep(31,3);d.names[0]=juce::String::repeatedString("x",80);});
 const auto valid=invalid.document();CHECK(valid.settings.channel==16&&valid.settings.length==16&&valid.settings.lanes[0].note==0&&valid.settings.lanes[0].velocity==127&&valid.settings.lanes[0].step(31)==0&&valid.names[0].length()==32);
 // Bounded audio snapshots never contain a partly published transaction.
 DrumState shared;std::atomic<bool> done{false};std::thread writer([&]{for(int i=0;i<4000;++i)shared.edit([&](auto& d){d.settings.channel=i%16+1;d.settings.lanes[0].note=i%16+1;});done=true;});
 stromscore::drums::Settings snapshot;uint32_t revision=0;while(!done){if(shared.tryRead(snapshot,revision)&&revision>2)CHECK(snapshot.channel==snapshot.lanes[0].note);}writer.join();
 std::cout<<"Drum processor: seven contexts, musical neutrality, odd meters, tempo/block/export, shared routing and state passed\n";
 return 0;
}
