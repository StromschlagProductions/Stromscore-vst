// Controlled offline corridor only. No product parameter or general morph framework.
mutable Wendung studyView{};mutable bool studyReady=false;
std::array<float,3> studyPoint{};bool studyObserved=false,studyPending=false,studyChanged=false;
float studyT=0;int studyBass=0;musicaltime::Tick studyBassOrigin{},studyBassEnteredAt{};
static int studyA(){return studyContract==1?30001:studyContract==2?30002:30010;}
static int studyB(){return studyContract==1?30002:studyContract==2?30007:30026;}
const Wendung& studySource(int id)const{return wendungAt(GenreScore,wendungIndex(GenreScore,static_cast<WendungId>(id),composition::ProfileId::johnBarry),composition::ProfileId::johnBarry);}
void studyInit()const{studyView=studySource(studyA());studyView.id=WendungId::custom;studyView.name="Study: one shared harmonic projection";studyReady=true;}
float studyCoordinate(const Settings& s)const{
 const auto& a=studySource(studyA());const auto& b=studySource(studyB());
 // Log affinity ratio is affine along the weighted XYZ segment. Calibrated
 // endpoints remove editorial selection-preference bias from the coordinate.
 auto ratio=[&](const Settings& p){return std::log(std::max(1.e-30f,weight(b,p)*composition::harmonicPreference(s.profile,b.id))/std::max(1.e-30f,weight(a,p)*composition::harmonicPreference(s.profile,a.id)));};
 auto pa=s,pb=s;pa.x=a.x;pa.y=a.y;pa.z=a.z;pb.x=b.x;pb.y=b.y;pb.z=b.z;
 return std::clamp((ratio(s)-ratio(pa))/std::max(1.e-6f,ratio(pb)-ratio(pa)),0.f,1.f);
}
bool studyCommit(musicaltime::Tick time,const Settings& s,int offset,EventList& out){
 if(studyMode==0)return false;
 const std::array<float,3> point{{s.x,s.y,s.z}};
 if(!studyObserved){studyPoint=point;studyObserved=true;}
 if(studyPoint!=point){studyPending=true;studyPoint=point;}
 const auto before=locate(time);
 if(!studyPending||!isChangePoint(before,s))return false;
 studyPending=false;const float t=studyCoordinate(s);const auto previous=studyView;
 studyT=t;studyView=studySource(t<.5f?studyA():studyB());
 if(studyContract==1){
  studyView=studySource(studyA());
  const int colour=studyMode==1?(t<.5f?11:9):static_cast<int>(std::lround(11-2*t));
  studyView.ch[0].type=colour==11?MinMaj7:colour==10?Min7:Min6;
 }
 studyView.id=WendungId::custom;studyView.name="Study: one shared harmonic projection";
 bool harmony=studyView.n!=previous.n;
 for(int i=0;i<studyView.n&&!harmony;++i){const auto& a=studyView.ch[i];const auto& b=previous.ch[i];harmony|=a.root!=b.root||a.type!=b.type||a.bass!=b.bass||a.bars!=b.bars;}
 const int bass=studyContract==2?(studyMode==1?(t>=.5f?2:0):static_cast<int>(std::lround(2*t))):0;const bool bassChanged=bass!=studyBass;
 if(bassChanged&&bass){studyBassOrigin=sceneTime;studyBassEnteredAt=time;} // join the existing metric cell; only its entry is new
 studyBass=bass;
 if(bassChanged&&bass)for(int i=0;i<numActive;++i)if(active[i].out==OutBassLong&&!active[i].pedalOwner)limitClaim(active[i],time,execution::Timing::nominal);
 const auto position=locate(time);
 if(harmony){planValid=false;dispositionValid=false;}
 // Only retire currently sounding harmonic claims which are genuinely obsolete.
 // Common tones and unchanged bass keys keep their existing physical owners.
 if(harmony||bassChanged){
  const auto chord=chordFor(position,kBass,s);const int wanted=(s.key+bassRoot(chord))%12;
  for(int i=0;i<numActive;)if(active[i].out==OutBassLong&&!active[i].pedalOwner&&active[i].note%12!=wanted)removeActive(i,offset,out);else ++i;
 }
 for(int i=0;i<numActive;++i)if(active[i].out==OutBassLong&&!active[i].pedalOwner)limitClaim(active[i],position.chordEndTime,execution::Timing::nominal);
 studyChanged=harmony||bassChanged;
 std::cout<<"M,"<<time.value<<','<<t<<','<<studyView.n<<','<<position.chordIdx<<','<<studyView.ch[position.chordIdx].root<<','<<studyView.ch[position.chordIdx].type<<','<<studyBass<<','<<harmony<<','<<bassChanged<<','<<studyBassOrigin.value<<','<<studyBassEnteredAt.value<<'\n';
 return studyChanged;
}
voiceleading::ChordVoicing studyVoicing(voiceleading::ChordVoicing original,const Settings& s,int output){
 if(studyMode==0||output!=OutPadLong||!heardHarmony.pad.n)return original;
 const int oct=12*octaveOf(output);auto previous=heardHarmony.pad;for(int i=0;i<previous.n;++i)previous.notes[i]-=oct;
 const auto cap=outputDescription(s,output).track.instrument;
 const auto result=voiceleading::lead(original,previous,cap.range.low-oct,cap.range.high-oct);
 return result.n?result:original;
}
void studyBassStep(musicaltime::Tick time,const Pos& p,const Settings& s,int offset,EventList& out,bool anchor=false){
 if(studyMode==0||!studyBass||!on[kBass]||!muteSoloOk(s,kBass))return;
 const auto rel=time-studyBassOrigin;if(rel<musicaltime::Tick{})return;
 const auto period=(studyBass==1?4:2)*musicaltime::quarter;const bool pulse=rel%period==musicaltime::Tick{};
 if(!pulse&&!anchor)return;
 const auto chord=chordFor(p,kBass,s);const int wanted=(s.key+bassRoot(chord))%12;
 int pitch=bassPlacement(p,s,place(s.key+bassRoot(chord),bassLow(s)),false);
 for(int i=0;i<numActive;++i)if(active[i].out==OutBassLong&&active[i].note%12==wanted){if(!pulse&&time!=studyBassEnteredAt&&active[i].endTime>time)return;pitch=active[i].note-12*octaveOf(OutBassLong);break;}
 for(int i=0;i<numActive;)if(active[i].out==OutBassLong&&!active[i].pedalOwner&&active[i].note%12!=wanted)removeActive(i,offset,out);else ++i;
 const auto next=studyBassOrigin+execution::atOrAfter(rel+musicaltime::Tick{1},period);
 const auto gap=studyBass==1?musicaltime::Tick{}:musicaltime::sixteenth;
 const auto end=std::min({time+period-gap,next-gap,p.chordEndTime});
 noteOn(OutBassLong,pitch,static_cast<int>(58+38*layerY(s,kBass)),end,offset,out);
}
