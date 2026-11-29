// Final production checks use the real processor, no injected harmony or note claims.
static void productionParameter(StromscoreProcessor& p,const juce::String& id,float value){setParam(p,id.toRawUTF8(),value);}
static void productionBass(StromscoreProcessor& p,int channel){
 setParam(p,"aufbau",0);setParam(p,"fahrt",0);setParam(p,"szenenLaenge",0);setParam(p,"intensitaet",.7f);setParam(p,"unruhe",0);
 setParam(p,"solo2",1);setParam(p,"bassPattern",1);setParam(p,"kanal3",static_cast<float>(channel-1));
}
static void productionProcess(StromscoreProcessor& p,FakeHost& host,juce::AudioBuffer<float>& audio,juce::MidiBuffer& midi,Counts& ledger){
 {NoAllocations cpp;NoCHeap heap;p.processBlock(audio,midi);}collect(midi,ledger);host.ppq+=audio.getNumSamples()*host.bpm/(60.*48000.);
}
static int testProductionOwnership(){
 for(int ch=1;ch<=16;++ch){StromscoreProcessor p;FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;p.setPlayHead(&host);p.prepareToPlay(48000,128);productionBass(p,ch);
  juce::AudioBuffer<float> audio(2,128);juce::MidiBuffer midi;midi.ensureSize(65536);Counts ledger;productionProcess(p,host,audio,midi,ledger);
  int pitch=-1;for(auto e:midi)if(e.getMessage().isNoteOn()&&e.getMessage().getChannel()==ch)pitch=e.getMessage().getNoteNumber();CHECK(pitch>=0);
  p.thruMask=1<<(ch-1);midi.clear();midi.addEvent(juce::MidiMessage::noteOn(1,pitch,static_cast<juce::uint8>(91)),0);productionProcess(p,host,audio,midi,ledger);
  if(ledger.broken)std::cerr<<"Shared music/thru address failed on channel "<<ch<<", pitch "<<pitch<<"\n";
  CHECK(!ledger.broken);
  midi.clear();midi.addEvent(juce::MidiMessage::noteOff(1,pitch),0);productionProcess(p,host,audio,midi,ledger);CHECK(ledger.open[std::make_pair(ch,pitch)]==1&&!ledger.broken);
  p.thruMask=0;p.audition(pitch,1<<(ch-1));midi.clear();productionProcess(p,host,audio,midi,ledger);CHECK(!ledger.broken);
  for(int i=0;i<155;++i){midi.clear();productionProcess(p,host,audio,midi,ledger);CHECK(!ledger.broken);}
  CHECK(ledger.open[std::make_pair(ch,pitch)]==1);
  host.playing=false;midi.clear();productionProcess(p,host,audio,midi,ledger);CHECK(!ledger.broken&&ledger.ons==ledger.offs);
 }
 std::cout<<"Production ownership: music/thru/audition on all 16 channels passed\n";return 0;
}
static int testProductionChannels(){
 int cases=0;
 for(int genre=0;genre<2;++genre)for(int profile=0;profile<7;++profile)for(int ch=1;ch<=16;++ch){
  StromscoreProcessor p;FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;p.setPlayHead(&host);p.prepareToPlay(48000,128);productionBass(p,ch);
  setParam(p,"komponist",static_cast<float>(profile));setParam(p,"genre",static_cast<float>(genre));setParam(p,"dynamikCc",1);
  for(int out=1;out<=9;++out)productionParameter(p,"kanal"+juce::String(out),static_cast<float>(ch-1));
  p.ccOut[0]=2;p.ccOut[1]=11;productionParameter(p,"cc0Lo"+juce::String(ch),23);productionParameter(p,"cc0Hi"+juce::String(ch),79);
  juce::AudioBuffer<float> audio(2,128);juce::MidiBuffer midi;midi.ensureSize(131072);Counts ledger;int on=0;
  for(int i=0;i<16;++i){midi.clear();productionProcess(p,host,audio,midi,ledger);CHECK(!ledger.broken);for(auto e:midi){const auto m=e.getMessage();if(m.isNoteOn()){CHECK(m.getChannel()==ch);++on;}if(m.isController()&&!m.isAllNotesOff())CHECK(m.getChannel()==ch);}}
  CHECK(on>0);const int next=ch%16+1;setParam(p,"kanal3",static_cast<float>(next-1));
  for(int i=0;i<1000;++i){midi.clear();productionProcess(p,host,audio,midi,ledger);CHECK(!ledger.broken);}
  host.playing=false;midi.clear();productionProcess(p,host,audio,midi,ledger);CHECK(!ledger.broken&&ledger.ons==ledger.offs);
  setParam(p,"dynamikCc",0);midi.clear();productionProcess(p,host,audio,midi,ledger);
  std::set<std::pair<int,int>> reset;for(auto e:midi){const auto m=e.getMessage();if(m.isController()&&(m.getControllerNumber()==2||m.getControllerNumber()==11)){CHECK(m.getControllerValue()==127);reset.insert({m.getChannel(),m.getControllerNumber()});}}
  CHECK(reset.count({ch,2})&&reset.count({ch,11})&&reset.count({next,2})&&reset.count({next,11}));
  for(int i=0;i<4;++i){midi.clear();productionProcess(p,host,audio,midi,ledger);for(auto e:midi)CHECK(!e.getMessage().isController());}
  CHECK(p.apvts.getRawParameterValue("cc0Lo"+juce::String(ch))->load()==23&&p.apvts.getRawParameterValue("cc0Hi"+juce::String(ch))->load()==79);
  ++cases;
 }
 std::cout<<"Production routing/CC: "<<cases<<" native configurations, all 16 channels, rerouting and stopped custom CC reset passed\n";return 0;
}
static int testProductionState(){
 for(int theme=0;theme<2;++theme)for(int profile=0;profile<7;++profile){StromscoreProcessor p;setParam(p,"komponist",static_cast<float>(profile));p.uiTheme=theme;p.uiWidth=theme?1800:1200;
  for(int r=1;r<=7;++r){productionParameter(p,"umfang"+juce::String(r),1);productionParameter(p,"tief"+juce::String(r),static_cast<float>(20+r));productionParameter(p,"hoch"+juce::String(r),static_cast<float>(80+r));}
  for(int o=1;o<=9;++o)productionParameter(p,"kanal"+juce::String(o),static_cast<float>((o+profile)%16));
  for(int o=1;o<=6;++o)productionParameter(p,"oct"+juce::String(o),static_cast<float>(o%5));
  setParam(p,"drumMute",1);setParam(p,"drumSolo",1);setParam(p,"dynamikCc",1);p.ccOut[0]=2;p.ccOut[1]=19;
  p.drums.edit([](auto& d){d.settings.enabled=true;d.settings.channel=4;d.settings.length=32;for(int i=0;i<12;++i){d.names[i]="RC Spur "+juce::String(i);d.settings.lanes[i].note=30+i;d.settings.lanes[i].setStep(31,2);}});
  juce::MemoryBlock saved;p.getStateInformation(saved);StromscoreProcessor other;other.setStateInformation(saved.getData(),static_cast<int>(saved.getSize()));
  const auto compare=[&]{for(int i=0;i<p.getParameters().size();++i)CHECK(p.getParameters()[i]->getValue()==other.getParameters()[i]->getValue());};compare();
  CHECK(other.uiTheme==theme&&other.uiWidth==p.uiWidth&&other.ccOut[0]==2&&other.ccOut[1]==19);
  CHECK(other.drums.document().names==p.drums.document().names&&other.drums.document().settings.lanes[11].step(31)==2);
  const auto ranges=other.currentSettings();
  for(int next=0;next<7;++next){setParam(other,"komponist",static_cast<float>(next));setParam(other,"genre",static_cast<float>(next%2));const auto s=other.currentSettings();for(int r=0;r<7;++r)CHECK(s.rangeOn[r]==ranges.rangeOn[r]&&s.rangeLo[r]==ranges.rangeLo[r]&&s.rangeHi[r]==ranges.rangeHi[r]);}
  other.setStateInformation(saved.getData(),static_cast<int>(saved.getSize()));compare();
  {std::unique_ptr<juce::AudioProcessorEditor> editor(other.createEditor());editor->setSize(theme?600:3600,theme?328:1968);}
  compare();for(int r=1;r<=7;++r)CHECK(other.apvts.getRawParameterValue("umfang"+juce::String(r))->load()==1);
 }
 std::cout<<"Production state: all ranges, octaves, channels, CC, drums, 7 styles, 2 themes, independent instances and editor lifecycle passed\n";return 0;
}
static int testProductionCallout(){
 for(int kind=0;kind<3;++kind){auto p=std::make_unique<StromscoreProcessor>();auto editor=std::unique_ptr<juce::AudioProcessorEditor>(p->createEditor());editor->addToDesktop(0);editor->setVisible(true);
 LayerView* bass=nullptr;std::function<void(juce::Component&)> find=[&](juce::Component& c){if(auto* v=dynamic_cast<LayerView*>(&c))if(v->index==stromscore::kBass)bass=v;for(auto* child:c.getChildren())find(*child);};find(*editor);CHECK(bass);if(kind==0)bass->rangeButton.onClick();else if(kind==1)dynamic_cast<StromscoreEditor*>(editor.get())->showOutputCcRanges(3);else{juce::TextButton* info=nullptr;std::function<void(juce::Component&)> seek=[&](juce::Component& c){if(auto* b=dynamic_cast<juce::TextButton*>(&c))if(b->getButtonText()=="Wendungsinfo")info=b;for(auto* child:c.getChildren())seek(*child);};seek(*editor);CHECK(info);info->onClick();}
 auto* box=juce::ModalComponentManager::getInstance()->getModalComponent(0);CHECK(box);juce::Component::SafePointer<juce::Component> panel(box->getChildComponent(0));
 editor.reset();std::cout<<"Range panel after editor destruction: "<<(panel?"still alive":"released")<<std::endl;
 p.reset();juce::Timer::callAfterDelay(100,[]{juce::MessageManager::getInstance()->stopDispatchLoop();});juce::MessageManager::getInstance()->runDispatchLoop();
 CHECK(panel==nullptr);}
 std::cout<<"Editor/callout/processor destruction ordering passed\n";return 0;
}
class ProductionStressCheck final:private juce::Timer {
 struct Part {StromscoreProcessor p;FakeHost host;juce::AudioBuffer<float> audio{2,128};juce::MidiBuffer midi;Counts ledger;std::unique_ptr<juce::AudioProcessorEditor> editor;int64_t samples=0;int blocks=0;double sr=48000;Part(){midi.ensureSize(262144);}};
 std::array<std::unique_ptr<Part>,3> parts;std::atomic<bool> running{false};std::thread worker;int frame=0,cycle=0;int64_t totalSamples=0,totalOns=0;juce::MemoryBlock saved;
 juce::TextButton* button(juce::Component& c,const char* id){if(c.getComponentID()==id)return dynamic_cast<juce::TextButton*>(&c);for(auto* child:c.getChildren())if(auto* b=button(*child,id))return b;return nullptr;}
 void begin(){for(int i=0;i<3;++i){parts[i]=std::make_unique<Part>();auto& q=*parts[i];q.sr=i==0?44100:48000;q.host.bpm=100;q.host.numerator=4;q.host.denominator=4;q.p.setPlayHead(&q.host);q.p.prepareToPlay(q.sr,128);setParam(q.p,"aufbau",0);setParam(q.p,"szenenLaenge",0);setParam(q.p,"melodie",1);q.editor.reset(q.p.createEditor());q.editor->addToDesktop(0);q.editor->setVisible(true);}
  running=true;worker=std::thread([this]{while(running){for(auto& ptr:parts){auto& q=*ptr;const double u=q.samples*100./(60*q.sr);q.host.ppq=q.blocks%4000<2000?u:std::fmod(u,64.);q.host.playing=q.blocks%997!=996;q.midi.clear();
    if(q.blocks%256==0)q.midi.addEvent(juce::MidiMessage::noteOn(1,60,static_cast<juce::uint8>(93)),0);
    if(q.blocks%256==128)q.midi.addEvent(juce::MidiMessage::noteOff(1,60),0);
    {NoAllocations cpp;NoCHeap heap;if(q.blocks%4001==4000)q.p.processBlockBypassed(q.audio,q.midi);else q.p.processBlock(q.audio,q.midi);}
    collect(q.midi,q.ledger);CHECK(!q.ledger.broken);q.samples+=128;++q.blocks;
   }}for(auto& ptr:parts){auto& q=*ptr;q.p.thruMask=0;q.host.playing=false;for(int n=0;n<160;++n){q.midi.clear();q.p.processBlock(q.audio,q.midi);collect(q.midi,q.ledger);}CHECK(!q.ledger.broken&&q.ledger.ons==q.ledger.offs);}});
 }
 void end(){running=false;if(worker.joinable())worker.join();for(auto& q:parts){totalSamples+=q->samples;totalOns+=q->ledger.ons;q->editor.reset();q.reset();}}
public:
 bool passed=false;ProductionStressCheck(){begin();startTimer(50);}~ProductionStressCheck()override{stopTimer();if(worker.joinable())end();}
private:
 void timerCallback()override{
  for(int i=0;i<3;++i){auto& q=*parts[i];const int stage=frame+i;
   setParam(q.p,"komponist",static_cast<float>((stage/3)%7));setParam(q.p,"genre",static_cast<float>((stage/11)%2));
   setParam(q.p,"faerbung",static_cast<float>((stage*7)%101)/100);setParam(q.p,"intensitaet",static_cast<float>((stage*11)%101)/100);setParam(q.p,"unruhe",static_cast<float>((stage*13)%101)/100);
   setParam(q.p,"variation",static_cast<float>(1+stage%19));setParam(q.p,"abwechslung",static_cast<float>(stage%11)/10);
   setParam(q.p,"dynamikCc",static_cast<float>((stage/4)%2));setParam(q.p,"melodie",static_cast<float>((stage/5)%2));
   setParam(q.p,"drumMute",static_cast<float>((stage/7)%2));setParam(q.p,"drumSolo",static_cast<float>((stage/9)%2));
   productionParameter(q.p,"mute"+juce::String(1+stage%6),static_cast<float>((stage/8)%2));productionParameter(q.p,"solo"+juce::String(1+stage%6),static_cast<float>((stage/13)%2));
   q.p.drums.edit([&](auto& d){d.settings.enabled=(stage/6)%2;d.settings.channel=1+stage%16;d.settings.lanes[stage%12].setStep(stage%16,stage%3);});
   if(stage%11==0)q.p.audition(60,1<<(stage%16));q.p.thruMask=stage%3?1<<(stage%16):0;
   if(frame%8==0){q.p.getStateInformation(saved);q.p.setStateInformation(saved.getData(),static_cast<int>(saved.getSize()));}
   if(frame%10==0){q.editor.reset();q.p.uiTheme=(stage/10)%2;q.editor.reset(q.p.createEditor());q.editor->addToDesktop(0);q.editor->setVisible(true);q.editor->setSize(frame%20?600:1800,frame%20?328:984);}
   if(frame%10==1)dynamic_cast<StromscoreEditor*>(q.editor.get())->showOutputCcRanges(1+stage%16);
   if(frame%5==0){auto* b=button(*q.editor,"drum-view-button");CHECK(b);b->onClick();}
   if(frame%17==0)q.p.reset();
  }
  if(++frame==100){end();std::cout<<"Production stress cycle "<<cycle<<": MIDI balanced"<<std::endl;if(++cycle==3){passed=true;stopTimer();std::cout<<"Production GUI/audio/state stress: "<<totalSamples<<" accelerated samples, "<<totalOns<<" physical note-ons, 9 processor lifetimes passed\n";juce::MessageManager::getInstance()->stopDispatchLoop();}else{frame=0;begin();}}
 }
};
static int testProductionStress(){auto test=std::make_unique<ProductionStressCheck>();juce::MessageManager::getInstance()->runDispatchLoop();CHECK(test->passed);return 0;}
static int testProductionNativeRouting(){
 using Row=std::tuple<int64_t,int,int,int,int>;int cases=0;
 for(int genre=0;genre<2;++genre)for(int profile=0;profile<7;++profile){std::vector<Row> reference;
  for(int shift=0;shift<16;++shift){StromscoreProcessor p;FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;p.setPlayHead(&host);p.prepareToPlay(48000,512);
   setParam(p,"komponist",static_cast<float>(profile));setParam(p,"genre",static_cast<float>(genre));setParam(p,"aufbau",0);setParam(p,"szenenLaenge",0);setParam(p,"intensitaet",.85f);setParam(p,"unruhe",.8f);setParam(p,"melodie",1);setParam(p,"dynamikCc",1);
   for(int out=0;out<9;++out)productionParameter(p,"kanal"+juce::String(out+1),static_cast<float>((out+shift)%16));
   juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer midi;midi.ensureSize(262144);Counts ledger;std::vector<Row> rows;
   auto collectRows=[&](int64_t at){collect(midi,ledger);CHECK(!ledger.broken);for(auto e:midi){const auto m=e.getMessage();CHECK(m.isNoteOnOrOff()||m.isController());const int original=(m.getChannel()-1-shift+16)%16;CHECK(original<9);rows.emplace_back(at+e.samplePosition,original,m.isController()?2:m.isNoteOn()?1:0,m.isController()?m.getControllerNumber():m.getNoteNumber(),m.isController()?m.getControllerValue():m.isNoteOn()?m.getVelocity():0);}};
   for(int at=0;at<8*115200;at+=512){host.ppq=at/28800.;midi.clear();{NoAllocations cpp;NoCHeap heap;p.processBlock(audio,midi);}collectRows(at);}
   host.playing=false;midi.clear();p.processBlock(audio,midi);collectRows(8*115200);CHECK(ledger.ons>0&&ledger.ons==ledger.offs);
   std::sort(rows.begin(),rows.end());if(shift==0)reference=rows;else CHECK(rows==reference);++cases;
  }
 }
 std::cout<<"Native automatic routing: "<<cases<<" complete event translations across all 16 channels, 7 styles and both genres passed\n";return 0;
}
