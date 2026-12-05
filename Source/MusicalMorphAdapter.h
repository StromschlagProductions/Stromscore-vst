// Data-driven musical interpretation in the existing Generator performer.
// One harmonic projection, existing PPQ origin, dispatcher and physical owners.
struct MusicalMorph {
    bool active=false;
    int corridor=0,bass=0;
    Wendung harmony{};
    musicaltime::Tick bassEnteredAt{};
    std::optional<musicaltime::Tick> bassLastAt;
} musicalMorph;
std::optional<std::array<float,3>> musicalMorphPoint;bool musicalMorphPending=false;

const Wendung* morphSource(WendungId id,const Settings& s)const
{
    const int index=wendungIndex(s.genre,id,s.profile);
    return index>=0?&wendungAt(s.genre,index,s.profile):nullptr;
}
const composition::morphing::Family& morphFamily()const
{return composition::morphing::families[composition::morphing::applications[musicalMorph.corridor-1].family];}
const composition::morphing::BassCell& morphBassCell()const
{return morphFamily().bass[musicalMorph.bass];}

int morphCorridor(const Settings& s,float& coordinate)const
{
    using namespace composition::morphing;
    if(!s.musicalMorphing||s.custom||s.customField||activeFavorite.valid())return 0;
    double distance=1.e30;int found=0;
    for(size_t i=0;i<std::size(applications);++i){const auto& app=applications[i];
        if(!applies(app,s.profile,s.genre,s.meterNum,s.meterDen))continue;
        const auto* ap=morphSource(app.from,s);const auto* bp=morphSource(app.to,s);if(!ap||!bp)continue;
        const auto& a=*ap;const auto& b=*bp;
        const double dx=b.x-a.x,dy=b.y-a.y,len=dx*dx+yWeight*dy*dy;
        const double t=std::clamp(((s.x-a.x)*dx+yWeight*(s.y-a.y)*dy)/len,0.,1.);
        const double ex=s.x-(a.x+t*dx),ey=s.y-(a.y+t*dy),ez=s.z-(a.z+t*(b.z-a.z)),xy=ex*ex+yWeight*ey*ey,d=xy+(xyOnly?0.:zWeight*ez*ez);
        if(d<distance){distance=d;found=xy<=len*radiusRatio?static_cast<int>(i)+1:0;coordinate=static_cast<float>(t);}
    }
    if(!found)return 0;
    for(int i=0;i<wendungCount(s.genre,s.profile);++i){const auto& w=wendungAt(s.genre,i,s.profile);bool endpoint=false;
        for(const auto& app:applications)if(applies(app,s.profile,s.genre,s.meterNum,s.meterDen)&&(w.id==app.from||w.id==app.to)){endpoint=true;break;}
        if(endpoint)continue;
        const double dx=s.x-w.x,dy=s.y-w.y,dz=s.z-w.z;
        if(dx*dx+yWeight*dy*dy+(xyOnly?0.:zWeight*dz*dz)<distance)return 0;
    }
    return families[applications[found-1].family].operation==Operation::regular?0:found;
}
bool morphBassEligible(const Settings& s)const
{return musicalMorph.active&&morphFamily().bassCount>0&&!locked.valid&&s.bassPattern==BassAuto&&s.follow[kBass]&&bassOverride<0
    &&!(interpretation.valid&&interpretation.bass>BassAuto);}
bool morphBassOwns(const Settings& s)const
{return morphBassEligible(s)&&morphBassCell().period>musicaltime::Tick{}&&!bassRest;}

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
bool updateMusicalMorph(musicaltime::Tick time,const Settings& s,int offset,EventList& out,bool chase=false)
{
    const bool firstInput=!musicalMorphPoint;
    const std::array<float,3> point{{s.x,s.y,s.z}};
    if(!musicalMorphPoint||*musicalMorphPoint!=point){musicalMorphPoint=point;musicalMorphPending=true;}
    if(locked.valid||!musicalMorphPending)return false;
    if(!chase&&!isChangePoint(locate(time),s))return false;
    musicalMorphPending=false;
    float t=0;const int corridor=morphCorridor(s,t);const auto old=musicalMorph;
    if(firstInput&&corridor&&interpretation.valid&&interpretationFocus()){
        const auto id=composition::morphing::source(composition::morphing::applications[corridor-1],t);
        // Replay the same idea/bridge, but do not replace an explicitly restored
        // different interpretation merely because its field address is nearby.
        if(interpretation.harmony!=id)return false;
    }
    if(!corridor&&!old.active)return false;
    const int previous=current;const auto before=W();
    if(corridor){
        const auto& app=composition::morphing::applications[corridor-1];const auto& family=composition::morphing::families[app.family];
        const auto id=composition::morphing::source(app,t);const auto* base=morphSource(id,s);if(!base)return false;
        bool sameTimeline=before.n==base->n;
        for(int i=0;i<before.n&&sameTimeline;++i){const auto& a=before.ch[i];const auto& b=base->ch[i];sameTimeline=a.root==b.root&&a.bass==b.bass&&a.bars==b.bars;}
        const bool contextual=family.contextual&&!sameTimeline;
        const auto entry=contextual?harmonicEntranceOffset(time,locate(time-musicaltime::Tick{1}),*base,s):composition::HarmonicEntrance{};
        musicalMorph.active=true;musicalMorph.corridor=corridor;musicalMorph.harmony=*base;
        const int state=composition::morphing::state(family,t);
        if(family.colourCount){for(int slot=0;slot<musicalMorph.harmony.n;++slot)if(app.colourSlots&(1u<<slot))musicalMorph.harmony.ch[slot].type=family.colours[state];
            if(family.explicitColour){
                // The authored guide remains explicit at calm Z. Native source
                // colouring and native extreme accents remain independent of
                // the XY approach; they are not a condition for entering it.
                bool sourceUnrest=family.sourceUnrest&&base->coloration==ChordColoration::flexible&&s.z>=kRissStart;
                if(family.sourceUnrest)for(int n=0;n<family.colourCount;++n)
                    sourceUnrest|=coloredChordType(family.colours[n],s.z,base->coloration)!=family.colours[n];
                if(!sourceUnrest)musicalMorph.harmony.coloration=ChordColoration::protectedColor;
            }}
        musicalMorph.bass=family.bassCount>1?state:0;
        current=wendungIndex(s.genre,musicalMorph.harmony.id,s.profile);chordBase=0;
        if(contextual){chordBase=entry.first;wendungTime=time-entry.elapsed;}
        else if(!old.active&&!family.contextual)wendungTime=phraseBegin(phraseOf(time));
    }else{
        const int chosen=interpretationPick(s,locate(time).k*7+3);
        const auto entry=chosen!=previous?harmonicEntranceOffset(time,locate(time-musicaltime::Tick{1}),wendungAt(s.genre,chosen,s.profile),s):composition::HarmonicEntrance{};
        musicalMorph={};current=chosen;
        // Leaving the experiment is not a request to restart the same material.
        // Different material uses the existing contextual harmonic entrance.
        if(chosen!=previous){chordBase=entry.first;wendungTime=time-entry.elapsed;}
    }
    const auto& after=W();bool harmonic=before.n!=after.n||before.coloration!=after.coloration;
    for(int i=0;i<before.n&&!harmonic;++i){const auto& a=before.ch[i];const auto& b=after.ch[i];
        harmonic=a.root!=b.root||a.type!=b.type||a.bass!=b.bass||a.bars!=b.bars;}
    const bool bassChanged=old.active!=musicalMorph.active||old.bass!=musicalMorph.bass;
    if(!harmonic&&!bassChanged)return false;
    if(bassChanged){musicalMorph.bassEnteredAt=time;musicalMorph.bassLastAt.reset();}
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
    if(!musicalMorph.active||locked.valid||output!=OutPadLong||!heardHarmony.pad.n)return original;
    auto previous=heardHarmony.pad;const int oct=12*octaveOf(output);for(int i=0;i<previous.n;++i)previous.notes[i]-=oct;
    const auto cap=outputDescription(s,output).track.instrument;
    const auto result=voiceleading::lead(original,previous,cap.range.low-oct,cap.range.high-oct);
    return result.n?result:original;
}
void morphBassStep(musicaltime::Tick time,const Pos& p,const Settings& s,int offset,EventList& out,bool anchor=false)
{
    if(!morphBassOwns(s)||!on[kBass]||!muteSoloOk(s,kBass)||(musicalMorph.bassLastAt&&*musicalMorph.bassLastAt==time))return;
    const auto period=morphBassCell().period;
    const auto rel=time-sceneTime;if(rel<musicaltime::Tick{})return;
    const bool pulse=rel%period==musicaltime::Tick{};if(!pulse&&!anchor&&time!=musicalMorph.bassEnteredAt)return;
    const auto chord=chordFor(p,kBass,s);const int wanted=(s.key+bassRoot(chord))%12;
    int pitch=bassPlacement(p,s,place(s.key+bassRoot(chord),bassLow(s)),false);
    for(int i=0;i<numActive;++i)if(active[i].out==OutBassLong&&active[i].note%12==wanted){
        if(!pulse&&time!=musicalMorph.bassEnteredAt&&active[i].endTime>time)return;
        pitch=active[i].note-12*octaveOf(OutBassLong);break;}
    const auto next=sceneTime+execution::atOrAfter(rel+musicaltime::Tick{1},period);
    const auto gap=morphBassCell().rest;
    const auto end=std::min({time+period-gap,next-gap,p.chordEndTime});
    const auto cap=outputDescription(s,OutBassLong).track.instrument;
    if(end-time<cap.minDuration)return;
    const bool saved=extendOnly;extendOnly=false;
    for(int i=0;i<numActive;++i)if(active[i].out==OutBassLong&&!active[i].pedalOwner)limitClaim(active[i],time,execution::Timing::nominal);
    noteOn(OutBassLong,pitch,static_cast<int>(58+38*layerY(s,kBass)),end,offset,out);
    extendOnly=saved;musicalMorph.bassLastAt=time;
}
