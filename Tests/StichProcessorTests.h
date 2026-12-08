// Real automatic APVTS/processor path; no forced catalog/source indices.
using StichRow=std::tuple<long long,int,int,int,int>;
struct StichRun {std::vector<StichRow> notes;int ons=0;};
static StichRun renderStichProcessor(int profile,int genre,int key,bool fixed,int octave,int range,int block,
                                   bool checkExport,bool moving=false,bool switching=false,int trigger=37,int channel=7)
{
 using namespace stromscore;
 StromscoreProcessor q;FakeHost host;host.bpm=100;host.numerator=4;host.denominator=4;
 q.setPlayHead(&host);q.prepareToPlay(48000,block);
 setParam(q,"komponist",static_cast<float>(profile));setTestGenre(q,static_cast<float>(genre));
 setParam(q,"key",static_cast<float>(key));setParam(q,"aufbau",0);setParam(q,"fahrt",0);setParam(q,"szenenLaenge",0);
 setParam(q,"faerbung",.45f);setParam(q,"intensitaet",.9f);setParam(q,"unruhe",.8f);setParam(q,"variation",3);
 setParam(q,"stichModus",fixed?0.f:1.f);setParam(q,"stichTon",static_cast<float>(trigger));setParam(q,"oct4",static_cast<float>(octave+2));
 setParam(q,"kanal7",static_cast<float>(channel-1));
 if(range){setParam(q,"umfang6",1);setParam(q,"tief6",range==2?60.f:36.f);setParam(q,"hoch6",range==2?60.f:84.f);}
 StichRun result;Counts ledger;std::vector<StichRow> exported;
 auto add=[](std::vector<StichRow>& rows,const juce::MidiMessage& m,long long tick){
  if(m.isNoteOnOrOff())rows.emplace_back(tick,m.isNoteOn()?1:0,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0);
  else if(m.isController()&&!m.isAllNotesOff())rows.emplace_back(tick,2,m.getChannel(),m.getControllerNumber(),m.getControllerValue());};
 if(checkExport){auto file=q.renderMidiFile(16);auto stream=file.createInputStream();juce::MidiFile smf;CHECK(stream&&smf.readFrom(*stream));
  for(int tr=0;tr<smf.getNumTracks();++tr)for(int i=0;i<smf.getTrack(tr)->getNumEvents();++i){const auto& m=smf.getTrack(tr)->getEventPointer(i)->message;add(exported,m,std::llround(m.getTimeStamp()));}
  file.deleteFile();}
 juce::AudioBuffer<float> audio(2,block);juce::MidiBuffer midi;midi.ensureSize(65536);
 const int total=16*115200;
 for(int at=0;at<total;at+=block){audio.setSize(2,std::min(block,total-at));host.ppq=at/28800.;
  if(moving){const double u=(at/230400)*8.;setParam(q,"faerbung",.5f+.45f*std::sin(u*.41));setParam(q,"unruhe",.5f+.45f*std::cos(u*.61));}
  if(switching){const int phase=at/460800;setParam(q,"stichModus",phase%2?0.f:1.f);
   setParam(q,"komponist",static_cast<float>(phase==2?(profile+1)%static_cast<int>(composition::compositionProfiles.size()):profile));
   if(phase==2)host.ppq-=8.125; // Seek/loop reconstruction while changing mode.
   if(phase==3)host.ppq=std::fmod(host.ppq,16.);}
  midi.clear();{NoAllocations cpp;NoCHeap heap;q.processBlock(audio,midi);}collect(midi,ledger);
  for(auto e:midi){const auto m=e.getMessage();add(result.notes,m,std::llround((at+e.samplePosition)/30.));
   if(m.isNoteOn()&&m.getChannel()==channel){++result.ons;
    const bool nowFixed=switching?(at/460800)%2!=0:fixed;
    if(nowFixed)CHECK(m.getNoteNumber()==trigger);
    else if(range)CHECK(m.getNoteNumber()>=(range==2?60:36)&&m.getNoteNumber()<=(range==2?60:84));
   }}
  int voices=0;for(const auto& n:ledger.open)if(n.first.first==channel)voices+=n.second;CHECK(voices<=1);
 }
 host.playing=false;midi.clear();q.processBlock(audio,midi);collect(midi,ledger);
 for(auto e:midi)add(result.notes,e.getMessage(),total/30);
 CHECK(!ledger.broken&&ledger.ons==ledger.offs);
 if(switching){
  setParam(q,"komponist",static_cast<float>(profile));setParam(q,"stichModus",1);
  setParam(q,"faerbung",.45f);setParam(q,"unruhe",.8f);host.playing=true;int restarted=0;
  for(int at=0;at<8*115200;at+=block){host.ppq=at/28800.;midi.clear();
   {NoAllocations cpp;NoCHeap heap;q.processBlock(audio,midi);}collect(midi,ledger);
   for(auto e:midi){const auto m=e.getMessage();add(result.notes,m,std::llround((total+at+e.samplePosition)/30.));
    if(m.isNoteOn()&&m.getChannel()==channel){CHECK(m.getNoteNumber()>=50&&m.getNoteNumber()<=61);++restarted;}}
  }
  host.playing=false;midi.clear();q.processBlock(audio,midi);collect(midi,ledger);
  for(auto e:midi)add(result.notes,e.getMessage(),24*3840);
  CHECK(restarted>0&&!ledger.broken&&ledger.ons==ledger.offs);
 }
 if(checkExport){auto live=result.notes;std::sort(live.begin(),live.end());std::sort(exported.begin(),exported.end());CHECK(live==exported);}
 return result;
}
static int testStichProcessor(const char* trace=nullptr,bool recordOnly=false)
{
 std::ofstream log;if(trace)log.open(trace);int cases=0;
 const int profileCount=static_cast<int>(stromscore::composition::compositionProfiles.size());
 for(int context=0;context<=profileCount;++context)for(int key=0;key<12;++key){const int profile=context==profileCount?0:static_cast<int>(stromscore::composition::compositionProfiles[static_cast<size_t>(context)].id),genre=context==profileCount?1:0;
  const int octave=key%3-1,range=key%2;std::vector<std::tuple<long long,int,int>> fixedTimes;
  for(bool fixed:{true,false}){
   const auto run=renderStichProcessor(profile,genre,key,fixed,octave,range,512,true);
   if(!recordOnly)CHECK(run.ons>0);
   std::vector<std::tuple<long long,int,int>> times;
   for(const auto& e:run.notes){if(log)log<<context<<','<<key<<','<<fixed<<','<<std::get<0>(e)<<','<<std::get<1>(e)<<','<<std::get<2>(e)<<','<<std::get<3>(e)<<','<<std::get<4>(e)<<'\n';
    if(std::get<2>(e)==7)times.emplace_back(std::get<0>(e),std::get<1>(e),std::get<4>(e));}
   if(fixed)fixedTimes=times;else if(!recordOnly)CHECK(times==fixedTimes);
   ++cases;
  }
 }
 if(!recordOnly)for(int context=0;context<=profileCount;++context){const int profile=context==profileCount?0:static_cast<int>(stromscore::composition::compositionProfiles[static_cast<size_t>(context)].id),genre=context==profileCount?1:0;
  const auto a=renderStichProcessor(profile,genre,2,false,0,0,64,false,true,true);
  const auto b=renderStichProcessor(profile,genre,2,false,0,0,1024,false,true,true);CHECK(a.notes==b.notes);
  renderStichProcessor(profile,genre,2,false,1,2,128,false);
  for(int trigger:{0,127})CHECK(renderStichProcessor(profile,genre,2,true,2,2,256,true,false,false,trigger,13).ons>0);
 }
 std::cout<<"Stich real processor: "<<cases<<" static cases, both modes, twelve keys, live/export and note ledger checked\n";
 return 0;
}
