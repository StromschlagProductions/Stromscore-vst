// Experimental, explicitly bounded Barry P1 interpretation. Included in Generator.
// One harmonic projection, existing PPQ origin, dispatcher and physical owners.
struct BarryMorph {
    bool active=false;
    int corridor=0,bass=0;
    Wendung harmony{};
    musicaltime::Tick bassEnteredAt{};
    std::optional<musicaltime::Tick> bassLastAt;
} barryMorph;
std::optional<std::array<float,3>> barryMorphPoint;bool barryMorphPending=false;

const Wendung& morphSource(int id)const
{return wendungAt(GenreScore,wendungIndex(GenreScore,static_cast<WendungId>(id),composition::ProfileId::johnBarry),composition::ProfileId::johnBarry);}

// The third segment is deliberately an exclusion: H10/H26 use normal selection.
// XY distances use the same relative axis metric as the existing selector.
int morphCorridor(const Settings& s,float& coordinate)const
{
    if(!s.experimentalBarryMorph||s.profile!=composition::ProfileId::johnBarry||s.genre!=GenreScore
        ||s.custom||s.customField||s.meterNum!=4||s.meterDen!=4
        ||activeFavorite.valid())return 0;
    double distance=1.e30;
    constexpr int endpoints[][2]={{30001,30002},{30002,30007},{30010,30026}};
    int found=0;
    for(int i=0;i<3;++i){const auto& a=morphSource(endpoints[i][0]);const auto& b=morphSource(endpoints[i][1]);
        const double dx=b.x-a.x,dy=b.y-a.y,len=dx*dx+.49*dy*dy;
        const double t=std::clamp(((s.x-a.x)*dx+.49*(s.y-a.y)*dy)/len,0.,1.);
        const double ex=s.x-(a.x+t*dx),ey=s.y-(a.y+t*dy),ez=s.z-(a.z+t*(b.z-a.z)),xy=ex*ex+.49*ey*ey,d=xy+.64*ez*ez;
        if(d<distance){distance=d;found=xy<=len*.25?i+1:0;coordinate=static_cast<float>(t);}
    }
    // A neighbouring unrelated material anchor remains authoritative at its
    // own location. On the investigated segment itself the shared interpretation
    // is reachable, even where an unrelated discrete candidate formerly won.
    for(int i=0;i<wendungCount(s.genre,s.profile);++i){const auto& w=wendungAt(s.genre,i,s.profile);const int id=static_cast<int>(w.id);
        if(id==30001||id==30002||id==30007||id==30010||id==30026)continue;
        const double dx=s.x-w.x,dy=s.y-w.y,dz=s.z-w.z;
        if(dx*dx+.49*dy*dy+.64*dz*dz<distance)return 0;}
    return found==3?0:found;
}
bool morphBassEligible(const Settings& s)const
{return barryMorph.active&&!locked.valid&&s.bassPattern==BassAuto&&s.follow[kBass]&&bassOverride<0
    &&!(interpretation.valid&&interpretation.bass>BassAuto);}
bool morphBassOwns(const Settings& s)const
{return morphBassEligible(s)&&barryMorph.corridor==2&&barryMorph.bass>0&&!bassRest;}

// Keep compatible performed foreground tones. Adapt only an obsolete tone, with
// the same remaining gate/velocity, through the existing nearest-tone primitive.
// Stored motives, rhythms and recurrence state are not rewritten.
void reconcileMorphForeground(const Pos& p,const Settings& s,int offset,EventList& out)
{
    struct Replacement {int output,pitch,velocity;musicaltime::Tick end;execution::Timing timing;};
    std::array<Replacement,kMaxActive> replacements{};int count=0;
    for(int i=0;i<numActive;){const auto a=active[i];
        if((a.out!=OutArp&&a.out!=OutCounter&&a.out!=OutMelody)||a.layerOwner||a.pedalOwner){++i;continue;}
        const auto chord=chordFor(p,kOutputLayer[a.out],s);unsigned mask=0;
        if(a.out==OutArp){const auto& shape=kShapes[padType(chord.type,s.z)];for(int n=0;n<shape.n;++n)mask|=composition::pitchBit(s.key+chord.root+shape.iv[n]);}
        else mask=motifPitchMask(chord,s,a.out);
        if(composition::pitchBit(a.note)&mask){++i;continue;}
        const auto cap=outputDescription(s,a.out).track.instrument;
        // Finish a too-short remainder naturally; do not manufacture a new
        // articulation shorter than this instrument's existing duration limit.
        if(musicaltime::fromQuarters(performed(a.endTime,a.timing)-currentPerformanceQuarter)<cap.minDuration){++i;continue;}
        int ladder[128],n=0;
        for(int pitch=std::max(0,cap.range.low);pitch<=std::min(127,cap.range.high);++pitch)if(composition::pitchBit(pitch)&mask)ladder[n++]=pitch;
        if(!n){++i;continue;} // No invented/clamped foreign key for a narrow patch.
        replacements[count++]={a.out,composition::adaptMotifPitch(a.note,ladder,n)-12*octaveOf(a.out),a.velocity,a.endTime,a.timing};
        removeActive(i,offset,out);
    }
    const auto timing=currentTiming;const bool forced=forceOn;forceOn=true;
    for(int i=0;i<count;++i){const auto& r=replacements[i];currentTiming=r.timing;
        if(performed(r.end,r.timing)>currentPerformanceQuarter){noteOn(r.output,r.pitch,r.velocity,r.end,offset,out);if(r.output!=OutArp)voice(r.output).note=r.pitch;}}
    forceOn=forced;currentTiming=timing;
}

// Called only at the existing unswung change deadline (or transport chase).
bool updateBarryMorph(musicaltime::Tick time,const Settings& s,int offset,EventList& out,bool chase=false)
{
    const bool firstInput=!barryMorphPoint;
    const std::array<float,3> point{{s.x,s.y,s.z}};
    if(!barryMorphPoint||*barryMorphPoint!=point){barryMorphPoint=point;barryMorphPending=true;}
    if(locked.valid||!barryMorphPending)return false;
    if(!chase&&!isChangePoint(locate(time),s))return false;
    barryMorphPending=false;
    float t=0;const int corridor=morphCorridor(s,t);const auto old=barryMorph;
    if(firstInput&&corridor&&interpretation.valid&&interpretationFocus()){
        const int colour=static_cast<int>(std::lround(2*t));
        const int id=corridor==1?(colour==2?30002:30001):(t<.5f?30002:30007);
        // Replay the same idea/bridge, but do not replace an explicitly restored
        // different interpretation merely because its field address is nearby.
        if(static_cast<int>(interpretation.harmony)!=id)return false;
    }
    if(!corridor&&!old.active)return false;
    const int previous=current;const auto before=W();
    if(corridor){
        const int colour=static_cast<int>(std::lround(2*t));
        const int id=corridor==1?(colour==2?30002:30001):(t<.5f?30002:30007);
        barryMorph.active=true;barryMorph.corridor=corridor;barryMorph.harmony=morphSource(id);
        // The intermediate is H26's existing minor seventh colour, not H26's
        // unrelated subdominant schedule or an extension chosen by Z.
        if(corridor==1){barryMorph.harmony.ch[0].type=colour==0?MinMaj7:colour==1?Min7:Min6;
            barryMorph.harmony.coloration=ChordColoration::protectedColor;}
        barryMorph.bass=corridor==2?colour:0;
        current=wendungIndex(s.genre,barryMorph.harmony.id,s.profile);chordBase=0;
        if(!old.active)wendungTime=phraseBegin(phraseOf(time));
    }else{
        const int chosen=interpretationPick(s,locate(time).k*7+3);
        const auto entry=chosen!=previous?harmonicEntranceOffset(time,locate(time-musicaltime::Tick{1}),wendungAt(s.genre,chosen,s.profile),s):composition::HarmonicEntrance{};
        barryMorph={};current=chosen;
        // Leaving the experiment is not a request to restart the same material.
        // Different material uses the existing contextual harmonic entrance.
        if(chosen!=previous){chordBase=entry.first;wendungTime=time-entry.elapsed;}
    }
    const auto& after=W();bool harmonic=before.n!=after.n;
    for(int i=0;i<before.n&&!harmonic;++i){const auto& a=before.ch[i];const auto& b=after.ch[i];
        harmonic=a.root!=b.root||a.type!=b.type||a.bass!=b.bass||a.bars!=b.bars;}
    const bool bassChanged=old.active!=barryMorph.active||old.bass!=barryMorph.bass;
    if(!harmonic&&!bassChanged)return false;
    if(bassChanged){barryMorph.bassEnteredAt=time;barryMorph.bassLastAt.reset();}
    planValid=dispositionValid=false;authoredRhythmCache={};
    const auto p=locate(time);
    if(harmonic){rememberHarmonicEntry(time,previous,s,p.chordIdx);reconcileMorphForeground(p,s,offset,out);}
    // A changed harmonic field must retire obsolete bass keys; surviving common
    // keys retain their exact performed octave and physical MIDI ownership.
    const auto c=chordFor(p,kBass,s);const int wanted=(s.key+bassRoot(c))%12;
    for(int i=0;i<numActive;){auto& a=active[i];
        if((a.out==OutBassLong||a.out==OutBassShort)&&!a.pedalOwner){
            if((s.follow[kBass]&&a.note%12!=wanted)||(morphBassOwns(s)&&a.out==OutBassShort)){removeActive(i,offset,out);continue;}
            limitClaim(a,p.chordEndTime,execution::Timing::nominal);
        }++i;
    }
    return true;
}
voiceleading::ChordVoicing morphVoicing(voiceleading::ChordVoicing original,const Settings& s,int output)const
{
    if(!barryMorph.active||locked.valid||output!=OutPadLong||!heardHarmony.pad.n)return original;
    auto previous=heardHarmony.pad;const int oct=12*octaveOf(output);for(int i=0;i<previous.n;++i)previous.notes[i]-=oct;
    const auto cap=outputDescription(s,output).track.instrument;
    const auto result=voiceleading::lead(original,previous,cap.range.low-oct,cap.range.high-oct);
    return result.n?result:original;
}
void morphBassStep(musicaltime::Tick time,const Pos& p,const Settings& s,int offset,EventList& out,bool anchor=false)
{
    if(!morphBassOwns(s)||!on[kBass]||!muteSoloOk(s,kBass)||(barryMorph.bassLastAt&&*barryMorph.bassLastAt==time))return;
    const auto period=(barryMorph.bass==1?4:2)*musicaltime::quarter;
    const auto rel=time-sceneTime;if(rel<musicaltime::Tick{})return;
    const bool pulse=rel%period==musicaltime::Tick{};if(!pulse&&!anchor&&time!=barryMorph.bassEnteredAt)return;
    const auto chord=chordFor(p,kBass,s);const int wanted=(s.key+bassRoot(chord))%12;
    int pitch=bassPlacement(p,s,place(s.key+bassRoot(chord),bassLow(s)),false);
    for(int i=0;i<numActive;++i)if(active[i].out==OutBassLong&&active[i].note%12==wanted){
        if(!pulse&&time!=barryMorph.bassEnteredAt&&active[i].endTime>time)return;
        pitch=active[i].note-12*octaveOf(OutBassLong);break;}
    const auto next=sceneTime+execution::atOrAfter(rel+musicaltime::Tick{1},period);
    const auto gap=barryMorph.bass==1?musicaltime::Tick{}:musicaltime::sixteenth;
    const auto end=std::min({time+period-gap,next-gap,p.chordEndTime});
    const auto cap=outputDescription(s,OutBassLong).track.instrument;
    if(end-time<cap.minDuration)return;
    const bool saved=extendOnly;extendOnly=false;
    for(int i=0;i<numActive;++i)if(active[i].out==OutBassLong&&!active[i].pedalOwner)limitClaim(active[i],time,execution::Timing::nominal);
    noteOn(OutBassLong,pitch,static_cast<int>(58+38*layerY(s,kBass)),end,offset,out);
    extendOnly=saved;barryMorph.bassLastAt=time;
}
