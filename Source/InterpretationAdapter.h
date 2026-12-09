// Included inside Generator. Uses its existing planners and ownership only.
bool interpretationContextReady(const Settings& s,const Transport& t)const{
    if(!running||!t.playing||!hasWendung()||!previousSettings||lastProfile!=s.profile||genre!=s.genre||wasCustom!=s.custom
        ||previousSettings->automaticDevelopment!=s.automaticDevelopment||previousSettings->key!=s.key||previousSettings->meterNum!=s.meterNum||previousSettings->meterDen!=s.meterDen
        ||(s.custom&&customInterpretationContent(*previousSettings)!=customInterpretationContent(s)))return false;
    if(!std::isfinite(t.ppq)||!std::isfinite(t.bpm)||!std::isfinite(t.sampleRate)||t.bpm<=0||t.sampleRate<=0)return false;
    const auto tolerance=std::max(t.bpm/(t.sampleRate*60.),8*std::numeric_limits<double>::epsilon()*std::max(1.,std::abs(t.ppq)));
    return std::abs(t.ppq-lastPpqEnd)<=tolerance;
}
static bool sameInterpretationInputs(const Settings& a,const Settings& b){return sameSettings(a,b);}
static uint64_t customInterpretationContent(const Settings& s){composition::MaterialHash hash;
    for(const auto& chord:s.customChords){hash.add(chord.rootAbs);hash.add(chord.type);hash.add(chord.bars);}return hash.value;}
// Pure catalog/value validation: no engine state or planner, also usable off-thread.
static bool interpretationAllowed(const composition::Interpretation& idea,const Settings& s,bool retaining=false)
{
    if(idea.piano<0||idea.piano>int(std::size(colours::pianoCells))||idea.brass<0||idea.brass>int(std::size(colours::brassScores)))return false;
    if(!idea.valid||idea.profile!=s.profile||idea.genre!=s.genre||idea.custom!=s.custom)return false;
    if(s.custom&&idea.customContent!=customInterpretationContent(s))return false;
    if(!s.custom&&idea.borrowed!=idea.harmony)return false;
    const auto id=s.custom?idea.borrowed:idea.harmony;
    const int index=wendungIndex(s.genre,id,s.profile);
    if(index<0)return false;
    if(s.harmonyLock&&s.lockedHarmony.valid&&!s.custom&&idea.harmony!=s.lockedHarmony.source)return false;
    if(!s.custom&&!s.harmonyLock&&!s.customField){const auto fit=weight(wendungAt(s.genre,index,s.profile),s);
        const auto ratio=retaining&&s.automaticDevelopment?s.policy.material.movementRetention:keepRatio(s);
        if(!(fit>0.f)||fit<ratio*bestWeight(s)-1e-9f)return false;}
    if((s.padPattern!=PadAuto&&idea.pad!=s.padPattern)||(s.bassPattern!=BassAuto&&idea.bass!=s.bassPattern)
        ||(s.arpFigure!=ArpAuto&&idea.arp!=s.arpFigure))return false;
    if(idea.group){bool found=false;for(int i=0;i<s.policy.layers.count;++i)found|=s.policy.layers.figures[i].group==idea.group||(s.policy.layers.coherentSources&&s.policy.layers.figures[i].bundle==idea.group);if(!found)return false;}
    for(int output=0;output<9;++output)if(idea.layers[output]){bool found=false;for(int i=0;i<s.policy.layers.count;++i){const auto& source=s.policy.layers.figures[i];found|=source.id==idea.layers[output]&&static_cast<int>(source.part)==output;}if(!found)return false;}
    for(int slot=0;slot<3;++slot)if(idea.sequences[slot]){bool found=false;const int output=slot==0?OutBassShort:slot==1?OutArp:OutCounter;
        for(int i=0;i<s.policy.sequences.count;++i){const auto& source=s.policy.sequences.sources[i];found|=source.id==idea.sequences[slot]&&source.bass==(slot==0)&&(!source.outputs||(source.outputs&(1u<<output)));}if(!found)return false;}
    return idea.pad>=0&&idea.pad<kNumPadPatterns&&idea.bass>=0&&idea.bass<kNumBassPatterns&&idea.arp>=0&&idea.arp<kNumArpFigures;
}
composition::Interpretation captureInterpretation(const Settings& s)
{
    composition::Interpretation result;if(!hasWendung())return result;
    const auto* saved=cur;cur=&s;
    result.customContent=s.custom?customInterpretationContent(s):0;
    result.valid=true;result.profile=s.profile;result.genre=s.genre;result.custom=s.custom;
    result.harmony=W().id;result.borrowed=s.custom&&style>=0?SW().id:W().id;
    result.pad=choosePad(s);result.bass=rawBassPattern(s,phraseIndex);result.arp=chooseArp(s,phraseIndex);
    result.group=layerGroup;
    for(int i=0;i<9;++i)if(layerUses[i].source)result.layers[i]=layerUses[i].source->id;
    for(int i=0;i<3;++i)if(sequences[i].source)result.sequences[i]=sequences[i].source->id;
    result.piano=pianoColour.admitted?pianoColour.cell->id:0;result.brass=brassColour.admitted?brassColour.score->id:0;
    cur=saved;return result;
}
// For isolated candidate generation only. The temporary selector is never
// installed in the running engine, exported as an idea or saved in history.
composition::Interpretation proposeInterpretation(Settings s,int selector,WendungId harmony,musicaltime::Tick time)
{
    s.variation=selector;s.automaticDevelopment=false;cur=&s;interpretation={};pendingInterpretation={};
    const int selected=wendungIndex(s.genre,harmony,s.profile);if(selected<0){cur=nullptr;return {};}
    if(s.custom)style=selected;else if(!locked.valid){current=selected;chordBase=0;wendungTime=time;}
    phraseIndex=phraseOf(time);layerUses={};layerGroup=0;layerGroupEnd={};sequences={};bassHandover={};
    EventList discarded;nowTime=time;prepareAt(time,0,s,discarded);
    auto result=captureInterpretation(s);cur=nullptr;return result;
}
void scheduleInterpretation(const composition::Interpretation& idea,uint64_t ticket,musicaltime::Tick time)
{pendingInterpretation=idea;interpretationTicket=ticket;interpretationAt=time;}
void useInterpretationAtStart(const composition::Interpretation& idea){interpretation=idea;interpretationNeedsEntry=true;if(!running){current=-1;style=-1;phraseIndex=-1;}}
bool interpretationPending()const{return pendingInterpretation.valid;}
void cancelInterpretation(){pendingInterpretation={};interpretationTicket=0;}
musicaltime::Tick interpretationPosition()const{return interpretationAt;}
uint64_t interpretationCommit()const{return committedInterpretation;}
const composition::Interpretation& interpretationBeforeCommit()const{return previousInterpretation;}
const composition::Interpretation& activeInterpretation()const{return interpretation;}

private:
musicaltime::Tick interpretationSpanEnd(musicaltime::Tick at)const{
    const auto bar=musicaltime::sixteenth*meter.len;
    return phraseBegin(phraseOf(at+2*bar)+1);
}
bool interpretationFocus()const{return activeFavorite.valid()||interpretationNeedsEntry||nowTime<interpretationHarmonyUntil;}
int interpretationPick(const Settings& s,long long salt)const
{return interpretation.valid&&interpretationFocus()&&interpretationAllowed(interpretation,s,true)?wendungIndex(s.genre,interpretation.harmony,s.profile):developmentPick(s,salt);}
int interpretationStyle(const Settings& s,long long salt)const
{return interpretation.valid&&interpretationFocus()&&interpretationAllowed(interpretation,s,true)?wendungIndex(s.genre,interpretation.borrowed,s.profile):developmentPick(s,salt);}
void applyInterpretation(musicaltime::Tick time,const Settings& s,int offset,EventList& out)
{
    if(!pendingInterpretation.valid||time<interpretationAt)return;
    if(!interpretationAllowed(pendingInterpretation,s)||(locked.valid&&!s.custom&&pendingInterpretation.harmony!=locked.source)){cancelInterpretation();return;}
    const auto desired=pendingInterpretation;
    const bool harmonic=!s.custom&&W().id!=desired.harmony;
    if(harmonic){
        // A still sounding foreground note is an actual musical commitment.
        // Do not truncate it or place an incompatible new harmony underneath.
        // Test its whole remaining gate against the proposed timeline, using
        // the existing source-related pitch-intent rules.
        const int saved=current,savedBase=chordBase;const auto savedTime=wendungTime;
        const bool projected=musicalMorph.active;musicalMorph.active=false;
        current=wendungIndex(s.genre,desired.harmony,s.profile);chordBase=0;wendungTime=time;
        bool fits=true;
        for(int i=0;i<numActive&&fits;++i){const auto& a=active[i];
            if((a.out!=OutCounter&&a.out!=OutMelody&&a.out!=OutArp)||a.layerOwner||sequenceOwns(a.out,s))continue;
            const auto performedEnd=performed(a.endTime,a.timing);auto end=execution::floorTime(performedEnd);
            if(musicaltime::toQuarters(end)<performedEnd-1.e-12)end+=musicaltime::Tick{1}; // Cover a final fractional swing tick.
            auto at=time;
            for(int part=0;at<end&&part<32;++part){const auto p=locate(at);const auto chord=chordFor(p,kOutputLayer[a.out],s);
                unsigned allowed=0;
                if(a.out==OutArp){for(int n=0;n<kShapes[chord.type].n;++n)allowed|=composition::pitchBit(s.key+chord.root+kShapes[chord.type].iv[n]);}
                else allowed=motifPitchMask(chord,s,a.out);
                if(!(allowed&composition::pitchBit(a.note))||p.chordEndTime<=at){fits=false;break;}
                at=std::min(end,p.chordEndTime);
            }
            fits&=at>=end;
        }
        current=saved;chordBase=savedBase;wendungTime=savedTime;musicalMorph.active=projected;
        if(!fits){cancelInterpretation();return;}
    }
    previousInterpretation=interpretation.valid?interpretation:captureInterpretation(s);
    interpretation=desired;pendingInterpretation={};interpretationNeedsEntry=false;interpretationHarmonyUntil=interpretationSpanEnd(time);
    if(s.custom)style=wendungIndex(s.genre,desired.borrowed,s.profile);
    if(harmonic){musicalMorph={};const int old=current;phraseIndex=phraseOf(time);current=wendungIndex(s.genre,desired.harmony,s.profile);
        chordBase=0;wendungTime=time;rememberHarmonicEntry(time,old,s);resetVoicing();restartAt=time;
    }
    // Keep an identical component and its phase. Replace only changed sources;
    // existing claim ownership reconciles physically shared notes.
    for(int i=0;i<3;++i)if(desired.sequences[i]&&(sequences[i].source?sequences[i].source->id:0)!=desired.sequences[i]){
        const auto previous=sequences[i];
        releaseSequence(i==0?OutBassShort:i==1?OutArp:OutCounter,offset,out);sequences[i]={};sequenceFreezeEnd[i]={};
        if(i==0)bassHandover={};
        // Reuse Auftrag 03's entry decision for complete cells. Do not enter
        // only a meaningless last note because the DAW is already mid-scene.
        if(desired.sequences[i])sequences[i]=selectSequence(i,time,s,&previous);
        if(i==0)bassHandover.retireBoundLong=sequences[i].source!=nullptr;
        restartAt=time;
    }
    for(int output=0;output<9;++output)if(desired.layers[output]&&layerUses[output].source&&layerUses[output].source->id!=desired.layers[output]){
        for(int i=0;i<numActive;)if(active[i].out==output&&active[i].layerOwner&&!active[i].layerAnchor)removeActive(i,offset,out);else ++i;
        layerUses[output]={};
    }
    if(desired.group&&layerGroup!=desired.group){layerGroup=0;layerGroupEnd={};}
    if(harmonic){releaseHeld(offset,out,true);restartAt=time;}
    else if(previousInterpretation.pad!=desired.pad||previousInterpretation.bass!=desired.bass){
        for(int i=0;i<numActive;){const auto& a=active[i];const bool changed=(kOutputLayer[a.out]==kFlaeche&&previousInterpretation.pad!=desired.pad)
            ||(kOutputLayer[a.out]==kBass&&previousInterpretation.bass!=desired.bass);
            if(changed&&!a.pedalOwner&&!a.layerOwner&&!sequenceOwns(a.out,s))removeActive(i,offset,out);else ++i;}
        restartAt=time;
    }
    committedInterpretation=interpretationTicket;interpretationTicket=0;observationDirty=true;
}
public:
