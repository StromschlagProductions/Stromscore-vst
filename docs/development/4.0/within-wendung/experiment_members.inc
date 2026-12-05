// Offline fixture only. Two bounded arrangement experiments, no catalogue edits.
bool fieldProbeEligible(const Settings& s)const {
 if(fieldExperiment<1||s.profile!=composition::ProfileId::johnBarry||s.genre!=GenreScore||s.custom||s.customField||s.harmonyLock
  ||s.padPattern!=PadAuto||s.bassPattern!=BassAuto||!s.follow[kFlaeche]||!s.follow[kBass]||s.density<1.f||s.x>.35f||s.y>.35f||s.z>.2f||!hasWendung())return false;
 if(const auto* h=findHarmonyTemplate(W().id))for(int i=0;i<h->count;++i)if(h->voicings[i].heldCount)return false;
 return true;
}
voiceleading::ChordVoicing fieldProbeVoicing(const voiceleading::ChordVoicing& original,const Pos& p,const Settings& s,int output) {
 if(output!=OutPadLong||!fieldProbeEligible(s))return original;
 const auto cap=outputDescription(s,output).track.instrument;const int oct=12*octaveOf(output);
 composition::ChordDispositionRequest r;r.original=original;r.previous=heardHarmony.pad;for(int i=0;i<r.previous.n;++i)r.previous.notes[i]-=oct;
 r.low=cap.range.low-oct;r.high=cap.range.high-oct;r.polyphony=cap.polyphony;
 const auto chord=chordFor(p,kFlaeche,s);r.root=(s.key+chord.root)%12;
 const auto& shape=kShapes[padType(chord.type,s.z)];
 for(int i=0;i<shape.n;++i){const int iv=shape.iv[i]%12;const auto bit=composition::pitchBit(r.root+iv);r.chordMask|=bit;if(iv!=0&&iv!=7)r.required|=bit;}
 if(chord.type==Quartal||chord.type==Fifth)r.required=r.chordMask;
 // Only an actually sounding ordinary bass may cover the pad's root.
 for(int i=0;i<numActive;++i)if(active[i].out==OutBassLong&&!active[i].pedalOwner)r.bass=active[i].note;
 if(fieldProbeStage==1)r.required|=r.chordMask&composition::pitchBit(r.root+7);
 r.disposition.population=fieldProbeStage<2?composition::ChordPopulation::lean:composition::ChordPopulation::complete;
 r.disposition.spacing=fieldProbeStage==2?composition::ChordSpacing::open:composition::ChordSpacing::natural;
 const auto result=composition::realizeChord(r,s.policy.chords);
 if(result.applied){if((composition::dispositionMask(result.notes)&r.required)!=r.required)std::abort();return result.notes;}
 return original;
}
void fieldProbeCommit(musicaltime::Tick time,const Pos& p,const Settings& s,int offset,EventList& out){
 if(!fieldProbeEligible(s))return;
 const std::array<float,3> point{{s.x,s.y,s.z}};
 if(!fieldProbeObserved){fieldProbePoint=point;fieldProbeObserved=true;}
 if(point!=fieldProbePoint){fieldProbePending=true;fieldProbePoint=point;}
 if(!fieldProbePending||!isChangePoint(p,s))return;
 fieldProbePending=false;
 // A declared two-anchor feasibility mapping, not a universal artist grammar.
 const auto& a=wendungAt(GenreScore,wendungIndex(GenreScore,static_cast<WendungId>(30001),s.profile),s.profile);
 const auto& b=wendungAt(GenreScore,wendungIndex(GenreScore,static_cast<WendungId>(30010),s.profile),s.profile);
 auto share=[&](Settings point){const float wa=weight(a,point)*composition::harmonicPreference(s.profile,a.id),wb=weight(b,point)*composition::harmonicPreference(s.profile,b.id);return wb/(wa+wb);};
 auto origin=s;origin.x=origin.y=0;auto end=s;end.x=end.y=.2f;
 const float progress=std::clamp((share(s)-share(origin))/std::max(1.e-6f,share(end)-share(origin)),0.f,1.f);
 const int stage=progress<.25f?0:progress<.65f?1:2;
 std::cout<<"X,"<<time.value<<','<<s.x<<','<<s.y<<','<<progress<<','<<stage<<','<<int(W().id)<<'\n';
 if(stage==fieldProbeStage)return;
 const int old=fieldProbeStage;fieldProbeStage=stage;
 if(on[kFlaeche]){const bool saved=favoriteReconciling;favoriteReconciling=true;
  padChord(p,s,OutPadLong,offset,p.chordEndTime,static_cast<int>(40+45*layerY(s,kFlaeche)),out);favoriteReconciling=saved;}
 if(fieldExperiment==2&&old>0&&stage==0&&on[kBass]){
  const bool saved=extendOnly;extendOnly=true;sustained(p,s,offset,out,false,2u);extendOnly=saved;}
}
