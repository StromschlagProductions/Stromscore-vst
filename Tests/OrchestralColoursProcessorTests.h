// Actual processor/GUI integration, not forced catalog playback.
static int testOrchestralColoursGui(const char* directory){
 auto& prefs=StromscoreUiPreferences::instance();const bool previous=prefs.sceneExpanded();prefs.setSceneExpanded(false);
 int snapshots=0;
 for(int theme=0;theme<2;++theme){auto p=std::make_unique<StromscoreProcessor>();p->uiTheme.store(theme);p->prepareToPlay(48000,64);
  std::unique_ptr<juce::AudioProcessorEditor> editor(p->createEditor());editor->setVisible(true);
  auto find=[&](const juce::String& id){return drumFind(*editor,id);};
  auto button=[&](const char* id){auto* b=dynamic_cast<juce::Button*>(find(id));CHECK(b&&b->onClick);return b;};
  auto click=[](juce::Button& b){b.onClick();};
  auto* page=button("colour-page");auto* base=button("basis-page");auto* fold=button("scene-fold");CHECK(find("scene-finish"));
  std::vector<float> before;for(auto* parameter:p->getParameters())before.push_back(parameter->getValue());
  for(bool expanded:{false,true}){if(prefs.sceneExpanded()!=expanded)click(*fold);
   CHECK(editor->getHeight()==(expanded?724:664));CHECK(prefs.sceneExpanded()==expanded);
   juce::PropertiesFile::Options options;juce::PropertiesFile disk(prefs.file(),options);CHECK(disk.getBoolValue("sceneExpanded",false)==expanded);
   CHECK(find("fahrtStart")->isVisible()==expanded);CHECK(find("scene-finish")->isVisible());
   for(bool colour:{false,true}){click(colour?*page:*base);CHECK(page->getToggleState()==colour);const int height=editor->getHeight();click(colour?*page:*base);CHECK(editor->getHeight()==height);
    auto* detail=find(colour?"colour-field-1":"instrument-detail-1");CHECK(detail&&detail->isVisible());
    for(int i=0;i<4;++i){auto* field=find("colour-field-"+juce::String(i+1));auto* available=dynamic_cast<juce::Button*>(find("colour-enabled-"+juce::String(i+1)));CHECK(field&&available&&available->getButtonText()==juce::String::fromUTF8("VERFÜGBAR"));for(auto* child:field->getChildren())if(auto* label=dynamic_cast<juce::Label*>(child))CHECK(label->getText()!="AUTO");}
    for(int i=0;i<6;++i){auto* field=find("instrument-detail-"+juce::String(i+1));CHECK(field&&field->getY()==find("instrument-detail-1")->getY()&&field->getHeight()==204);}
    for(int i=0;i<11;++i){auto* tile=find("role-overview-"+juce::String(i));CHECK(tile&&tile->isVisible());CHECK(tile->getHeight()==36&&tile->getY()>page->getBottom()&&tile->getBottom()<detail->getY());}
    for(int i=0;i<10;++i){auto* field=find("instrument-detail-"+juce::String(i+1));if(!field&&i>=6)field=find("colour-field-"+juce::String(i-5));CHECK(field);
     for(auto* child:field->getChildren())if(auto* b=dynamic_cast<juce::Button*>(child))CHECK(b->getButtonText()!="M"&&b->getButtonText()!="S");
     for(auto* child:field->getChildren())if(child->isVisible())CHECK(field->getLocalBounds().contains(child->getBounds()));
    }
    for(int width:{1200,960}){editor->setSize(width,juce::roundToInt(width*(expanded?724.:664.)/1200.));
     if(directory){juce::File folder(juce::String::fromUTF8(directory));folder.createDirectory();const auto name=juce::String(theme?"light-":"dark-")+(colour?"colours-":"basis-")+(expanded?"expanded-":"collapsed-")+juce::String(width)+".png";juce::FileOutputStream stream(folder.getChildFile(name));CHECK(stream.setPosition(0)&&stream.truncate().wasOk());CHECK(juce::PNGImageFormat().writeImageToStream(editor->createComponentSnapshot(editor->getLocalBounds()),stream));++snapshots;}
    }editor->setSize(1200,expanded?724:664);
   }
  }
  for(int i=0;i<int(before.size());++i)CHECK(before[i]==p->getParameters()[i]->getValue());CHECK(!p->currentSettings().colours);
  // Preference is personal; a fresh instance sees it, no APVTS parameter exists.
  auto second=std::make_unique<StromscoreProcessor>();std::unique_ptr<juce::AudioProcessorEditor> next(second->createEditor());CHECK(next->getHeight()==724);CHECK(!second->apvts.getParameter("sceneExpanded"));
  setParam(*p,"orchestralColours",1);setParam(*p,"colourEnabled1",1);setParam(*p,"kanal10",13);setParam(*p,"intensitaet7",.25f);setParam(*p,"umfang8",1);setParam(*p,"tief8",21);setParam(*p,"hoch8",108);setParam(*p,"oct7",3);
  juce::MemoryBlock state;p->getStateInformation(state);auto restored=std::make_unique<StromscoreProcessor>();restored->setStateInformation(state.getData(),int(state.getSize()));const auto settings=restored->currentSettings();CHECK(settings.colours&&settings.colourEnabled[0]&&settings.channel[stromscore::OutPiano]==14);CHECK(settings.octave[stromscore::kPiano]==1&&settings.rangeLo[7]==21&&settings.rangeHi[7]==108&&settings.rangeOn[7]);CHECK(std::abs(settings.layerIntensity[stromscore::kPiano]-.25f)<.00001f);CHECK(prefs.sceneExpanded());
  prefs.setSceneExpanded(false);
 }
 prefs.setSceneExpanded(previous);std::cout<<"Compact UI: pages/fold/size/theme preserve all musical parameters; one M/S owner; 664/724 height; personal persistence and state roundtrip; "<<snapshots<<" actual snapshots passed\n";return 0;
}
static int testOrchestralColoursProcessor(){
 using namespace stromscore;
 for(int mode=0;mode<4;++mode){auto p=std::make_unique<StromscoreProcessor>();FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;p->setPlayHead(&host);p->prepareToPlay(48000,128);
  setParam(*p,"komponist",11);setParam(*p,"aufbau",0);setParam(*p,"fahrt",0);setParam(*p,"szenenLaenge",0);setParam(*p,"wurf",23);setParam(*p,"faerbung",.35f);setParam(*p,"intensitaet",.5f);setParam(*p,"orchestralColours",mode?1:0);
  for(int i=0;i<4;++i)setParam(*p,("colourEnabled"+std::to_string(i+1)).c_str(),mode==3||(mode==1&&i==0)||(mode==2&&i>0)?1:0);
  juce::AudioBuffer<float> audio(2,128);juce::MidiBuffer midi;midi.ensureSize(65536);Counts counts;int colourOns=0;int64_t sample=0;
  for(int q=0;q<128;++q){const int phase=q%48;const float t=phase<24?phase/23.f:(47-phase)/23.f;setParam(*p,"faerbung",.03f+.92f*t);setParam(*p,"intensitaet",.03f+.92f*t);if(q==32)setParam(*p,"unruhe",.8f);if(q==64)setParam(*p,"unruhe",0);if(mode==3&&q==72){setParam(*p,"kanal10",9);p->drums.edit([](auto& d){d.settings.enabled=true;d.settings.lanes[0].note=60;d.settings.lanes[0].steps=0x5555u;});}
   if(mode==3&&q==80)setParam(*p,"mute7",1);if(mode==3&&q==88)setParam(*p,"mute7",0);
   if(q==96)setParam(*p,"orchestralColours",0);
   for(int at=0;at<28800;at+=128){const int n=std::min(128,28800-at);audio.setSize(2,n,false,false,true);host.ppq=double(sample)/28800.;midi.clear();{NoAllocations guard;NoCHeap c;p->processBlock(audio,midi);}collect(midi,counts);for(auto e:midi)if(e.getMessage().isNoteOn()&&e.getMessage().getChannel()>=11)++colourOns;sample+=n;}}
  host.playing=false;host.ppq=double(sample)/28800.;midi.clear();p->processBlock(audio,midi);collect(midi,counts);CHECK(!counts.broken);for(const auto& held:counts.open)CHECK(held.second==0);if(mode==0)CHECK(colourOns==0);if(mode==1||mode==3)CHECK(colourOns>0);p->setPlayHead(nullptr);
  const auto recent=p->recentIdeas();for(int i=0;i<recent.count;++i){const auto& idea=recent.ideas[i];CHECK(customstyle::validate(idea).isEmpty());auto tree=customstyle::materialState(idea);composition::CustomIdentity decoded;juce::String error;CHECK(customstyle::materialFromState(tree,decoded,error));CHECK(decoded.id==idea.id);}
  std::cout<<"Processor colour mode "<<mode<<": "<<colourOns<<" attacks, zero hanging/duplicate notes or RT allocation\n";
 }
 return 0;
}

static int testOrchestralColoursExport(){
 using namespace stromscore;using Row=std::tuple<long long,int,int,int,int>;
 for(int style:{0,1,2,3,4,5,6,7,8,9,11})for(float swing:{0.f,.27f}){
  auto p=std::make_unique<StromscoreProcessor>();FakeHost h;h.bpm=120;p->setPlayHead(&h);p->prepareToPlay(48000,127);
  for(const char* id:{"orchestralColours","colourEnabled1","colourEnabled2","colourEnabled3","colourEnabled4","melodie","motiv","melodieMotiv","dynamikCc"})setParam(*p,id,1);
  setParam(*p,"komponist",float(style));setParam(*p,"wurf",23);setParam(*p,"aufbau",0);setParam(*p,"swing",swing);setParam(*p,"faerbung",.4f);setParam(*p,"intensitaet",.7f);setParam(*p,"unruhe",.3f);
  std::vector<Row> live,exported;auto add=[](auto& rows,const juce::MidiMessage& m,long long tick){if(m.isNoteOnOrOff())rows.emplace_back(tick,m.isNoteOn()?1:0,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0);else if(m.isController()&&!m.isAllNotesOff())rows.emplace_back(tick,2,m.getChannel(),m.getControllerNumber(),m.getControllerValue());};
  auto file=p->renderMidiFile(8);auto stream=file.createInputStream();juce::MidiFile mf;CHECK(stream&&mf.readFrom(*stream));for(int t=0;t<mf.getNumTracks();++t)for(int e=0;e<mf.getTrack(t)->getNumEvents();++e){const auto& m=mf.getTrack(t)->getEventPointer(e)->message;add(exported,m,std::llround(m.getTimeStamp()));}
  juce::AudioBuffer<float> audio(2,127);juce::MidiBuffer midi;midi.ensureSize(65536);Counts counts;
  for(int at=0;at<32*24000;){const int n=std::min(127,32*24000-at);audio.setSize(2,n,false,false,true);h.ppq=at/24000.;midi.clear();{NoAllocations guard;NoCHeap c;p->processBlock(audio,midi);}collect(midi,counts);for(auto e:midi)add(live,e.getMessage(),std::llround((at+e.samplePosition)/25.));at+=n;}
  h.ppq=32;h.playing=false;midi.clear();p->processBlock(audio,midi);collect(midi,counts);for(auto e:midi)add(live,e.getMessage(),32*960);
  std::sort(live.begin(),live.end());std::sort(exported.begin(),exported.end());if(live!=exported)std::cerr<<"Colour export mismatch style "<<style<<" swing "<<swing<<" live "<<live.size()<<" export "<<exported.size()<<'\n';CHECK(live==exported);CHECK(!counts.broken&&counts.ons==counts.offs);file.deleteFile();p->setPlayHead(nullptr);
 }
 std::cout<<"22 actual processor live/export comparisons including colour notes and CC passed\n";return 0;
}
