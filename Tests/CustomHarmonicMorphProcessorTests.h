// M6.2 through actual public parameters, MERKEN, documents and production export.
static void testCustomHarmonicMorphProcessor(){
 using namespace stromscore;using namespace stromscore::composition;using namespace stromscore::customstyle;
 auto heard=[](float x,float y){auto p=std::make_unique<StromscoreProcessor>();FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;p->setPlayHead(&host);p->prepareToPlay(48000,512);
  setParam(*p,"komponist",1);setParam(*p,"aufbau",0);setParam(*p,"faerbung",x);setParam(*p,"intensitaet",y);setParam(*p,"unruhe",0);setParam(*p,"key",2);setParam(*p,"wurf",23);
  juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer midi;midi.ensureSize(65536);
  for(int at=0;at<16*28800;at+=512){host.ppq=at/28800.;midi.clear();p->processBlock(audio,midi);}auto f=p->recentIdeas().ideas[0];CHECK(f.valid()&&validate(f).isEmpty()&&p->rememberMaterial(f));p->setPlayHead(nullptr);return f;};
 const auto a=heard(.08f,.03f),b=heard(.24f,.10f),c=heard(.16f,.065f);
 CHECK(a.harmony.chords[0].type==MinMaj7&&b.harmony.chords[0].type==Min6);CHECK(a.harmony.source==c.harmony.source&&c.harmony.chords[0].type==Min7);
 Library library;auto& field=library.fields[0];field.name="M6.2 gespeicherte Farbstimmen";field.points={{"Moll-Major7",.1f,.1f,false,a},{"Moll6",.9f,.1f,false,b}};field.morph=prepareCustomMorph(field.points);CHECK(field.morph.edges.size()==1&&field.morph.edges[0].harmony.count==1);
 juce::String error;Library decoded;auto tree=libraryState(library);CHECK(libraryFromState(tree,decoded,error)&&decoded.fields[0].morph.fingerprint);
 auto corrupt=tree.createCopy();auto morph=corrupt.getChildWithName("FIELD").getChildWithName("MORPH");morph.getChild(0).getChildWithName("HARMONY").setProperty("family",99999,nullptr);CHECK(libraryFromState(corrupt,decoded,error)&&!decoded.fields[0].morph.fingerprint);
 auto old=tree.createCopy();old.getChildWithName("FIELD").getChildWithName("MORPH").setProperty("version",1,nullptr);CHECK(libraryFromState(old,decoded,error)&&!decoded.fields[0].morph.fingerprint);
 // Same original source ID, genuinely different heard colour: no ID-based inference.
 auto same=field.points;same[1].material=c;CHECK(prepareCustomMorph(same).edges[0].harmony.count==1);
 using Row=std::tuple<long long,int,int,int,int>;
 const char* listening=std::getenv("STROMSCORE_M62_LISTENING");const juce::File folder{juce::String(listening?listening:"")};if(listening)CHECK(folder.createDirectory().wasOk());
 // HARMONIE HALTEN must survive project save/reload as the actual middle
 // colour, rather than silently returning to the nearest captured endpoint.
 {auto p=std::make_unique<StromscoreProcessor>();CHECK(p->replaceCustomLibrary(library,error));setParam(*p,"komponist",static_cast<float>(stromscore::composition::customStyleIndex));setParam(*p,"aufbau",0);setParam(*p,"faerbung",.45f);setParam(*p,"intensitaet",.1f);setParam(*p,"unruhe",0);FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;p->setPlayHead(&host);p->prepareToPlay(48000,512);juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer midi;midi.ensureSize(65536);
  for(int at=0;at<4*28800;at+=512){host.ppq=at/28800.;midi.clear();p->processBlock(audio,midi);}CHECK(p->chordType.load()==Min7);const auto sourceContext=p->customMaterialInUse();setParam(*p,"harmonyLock",1);host.ppq=std::ceil(4*28800/512.)*512/28800.;midi.clear();p->processBlock(audio,midi);CHECK(p->chordType.load()==Min7);CHECK(p->customMaterialInUse().harmony.chords[0].type==Min7);CHECK(p->customMaterialInUse().x==sourceContext.x&&p->customMaterialInUse().y==sourceContext.y);
  juce::MemoryBlock state;p->getStateInformation(state);p->setPlayHead(nullptr);auto restored=std::make_unique<StromscoreProcessor>();restored->setStateInformation(state.getData(),int(state.getSize()));FakeHost resumed;resumed.bpm=100;resumed.numerator=4;resumed.denominator=4;restored->setPlayHead(&resumed);restored->prepareToPlay(48000,512);midi.clear();restored->processBlock(audio,midi);CHECK(restored->chordType.load()==Min7&&restored->customMaterialInUse().harmony.chords[0].type==Min7);restored->setPlayHead(nullptr);}
 int cases=0;
 for(bool prepared:{false,true})for(int route=0;route<2;++route)for(float swing:{0.f,.6f}){
  auto p=std::make_unique<StromscoreProcessor>();auto l=library;if(!prepared)l.fields[0].morph={};CHECK(p->replaceCustomLibrary(l,error));
  setParam(*p,"komponist",static_cast<float>(stromscore::composition::customStyleIndex));setParam(*p,"aufbau",0);setParam(*p,"szenenLaenge",0);setParam(*p,"faerbung",route?.9f:.1f);setParam(*p,"intensitaet",.1f);setParam(*p,"unruhe",0);setParam(*p,"key",2);setParam(*p,"wurf",23);setParam(*p,"swing",swing);setParam(*p,"dynamikCc",1);setParam(*p,"fahrtX",route?.1f:.9f);setParam(*p,"fahrtY",.1f);setParam(*p,"fahrtTakte",12);setParam(*p,"fahrtStart",1);setParam(*p,"fahrt",1);
  FakeHost host;host.playing=false;host.bpm=100;host.numerator=4;host.denominator=4;p->setPlayHead(&host);p->prepareToPlay(48000,512);juce::AudioBuffer<float> audio(2,512);juce::MidiBuffer midi;midi.ensureSize(65536);p->processBlock(audio,midi);host.playing=true;
  std::vector<Row> live,file;auto add=[](auto& rows,const juce::MidiMessage& m,long long t){if(m.isNoteOnOrOff())rows.emplace_back(t,m.isNoteOn()?1:0,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0);else if(m.isController()&&!m.isAllNotesOff())rows.emplace_back(t,2,m.getChannel(),m.getControllerNumber(),m.getControllerValue());};
  auto exported=p->renderMidiFile(24);auto stream=exported.createInputStream();juce::MidiFile smf;CHECK(stream&&smf.readFrom(*stream,false));for(int tr=0;tr<smf.getNumTracks();++tr)for(int i=0;i<smf.getTrack(tr)->getNumEvents();++i){auto m=smf.getTrack(tr)->getEventPointer(i)->message;add(file,m,std::llround(m.getTimeStamp()));}
  Counts ledger;bool snapshot=false;
  for(int at=0;at<24*115200;at+=512){host.ppq=at/28800.;midi.clear();{NoAllocations cpp;NoCHeap heap;p->processBlock(audio,midi);}collect(midi,ledger);for(auto event:midi)add(live,event.getMessage(),std::llround((at+event.samplePosition)/30.));
   // Actually heard intermediate material must remain portable after the old
   // endpoint is removed. Validate both owners around the geometric midpoint.
   if(prepared&&host.ppq>=20&&host.ppq<39){auto ideas=p->recentIdeas();if(ideas.count){auto actual=ideas.ideas[0];if(actual.harmony.chords[0].type==Min7){CHECK(validate(actual).isEmpty());auto state=materialState(actual);CustomIdentity restored;CHECK(materialFromState(state,restored,error));CHECK(restored.harmony.chords[0].type==Min7);CHECK(restored.harmony.colourFamilies[0]);auto proof=state.getChildWithName("HARMONY_LOCK").getChild(0);CHECK(proof.getProperty("colourFamily").toString()=="minor_colour_voice");proof.setProperty("colourFamily","unknown-family",nullptr);CHECK(!materialFromState(state,restored,error));snapshot=true;}}}
  }
  host.playing=false;midi.clear();p->processBlock(audio,midi);collect(midi,ledger);for(auto event:midi)add(live,event.getMessage(),24*3840);p->setPlayHead(nullptr);std::sort(live.begin(),live.end());std::sort(file.begin(),file.end());CHECK(live==file&&!live.empty()&&!ledger.broken&&ledger.ons==ledger.offs);if(prepared)CHECK(snapshot);
  if(listening&&swing==0){const juce::String stem=juce::String(route?"02-rueckwaerts":"01-hinweg")+(prepared?"-B-M62":"-A-regulaer");CHECK(exported.copyFileTo(folder.getChildFile(stem+".mid")));CHECK(p->saveCustomField(folder.getChildFile(prepared?"M62-vorbereitet.stromscore-field":"Regulaer.stromscore-field"),error));}
  stream.reset();exported.deleteFile();++cases;
 }
 std::cout<<"M6.2 processor: actual heard harmonic plans, stale/forged cache, same-ID colours, portable intermediate snapshots, "<<cases<<" actual MIDI/CC live-export pairs passed\n";
}
