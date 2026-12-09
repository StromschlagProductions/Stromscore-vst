// Data-driven musical interpretation in the existing Generator performer.
// One harmonic projection, existing PPQ origin, dispatcher and physical owners.
struct MusicalMorph {
    composition::CustomMorphRequest customRequest;
    bool active=false,customHarmonicActive=false;
    int corridor=0,bass=0,stock=0;unsigned retire=0,sequenceDirty=0,layerDirty=0;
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

const composition::morphing::StockStyle* customMorphStock(const Settings& s)const
{const auto& r=musicalMorph.customRequest;return s.customField&&r.relation&&activeFavorite.valid()&&(activeFavorite.id==r.from||activeFavorite.id==r.to)?&r.style:nullptr;}
const composition::morphing::StockStyle* morphStock()const
{if(cur)if(const auto* stock=customMorphStock(*cur))return stock;return musicalMorph.active&&!locked.valid&&morphFamily().stockCount?&morphFamily().stock[musicalMorph.stock]:nullptr;}
const composition::morphing::SequenceStyle* morphSequenceStyle()const
{return musicalMorph.active&&!locked.valid&&morphFamily().sequenceCount?&morphFamily().sequences[musicalMorph.stock]:nullptr;}
const composition::morphing::LayerStyle* morphLayerStyle(const Settings& s)const
{return musicalMorph.active&&!locked.valid&&s.z<1.f&&morphFamily().layerCount?&morphFamily().layers[musicalMorph.stock]:nullptr;}
int morphSequenceId(int slot)const
{const auto* style=morphSequenceStyle();return style?style->sources[slot]:0;}
// Retire an old carrier only AFTER the existing destination performer has
// actually acquired notes. Failed range/polyphony/density admission keeps it.
void finishStockHandover(const Settings& s,int offset,EventList& out,unsigned admitted)
{
    if(!musicalMorph.retire)return;
    if(choosePad(s)==PadHeld)musicalMorph.retire&=~1u;
    if(bassOut(chooseBass(s,locate(nowTime).phrase))==OutBassLong)musicalMorph.retire&=~2u;
    const bool pad=(admitted&1u)!=0,bass=(admitted&2u)!=0;
    for(int i=0;i<numActive;){const auto& a=active[i];
        if(!a.pedalOwner&&!a.layerOwner&&((pad&&(musicalMorph.retire&1u)&&a.out==OutPadLong)
            ||(bass&&(musicalMorph.retire&2u)&&a.out==OutBassLong))){removeActive(i,offset,out);continue;}
        ++i;
    }
    if(pad)musicalMorph.retire&=~1u;if(bass)musicalMorph.retire&=~2u;
    for(int i=0;i<numActive;){const auto& a=active[i];
        if(!a.pedalOwner&&!a.layerOwner&&(((admitted&4u)&&(musicalMorph.retire&4u)&&a.out==OutPadShort)
            ||((admitted&8u)&&(musicalMorph.retire&8u)&&a.out==OutBassShort))){removeActive(i,offset,out);continue;}++i;
    }
    if(admitted&4u)musicalMorph.retire&=~4u;if(admitted&8u)musicalMorph.retire&=~8u;
}
// Reuse the existing carrier-transfer bits and physical claims. An Auto return
// to a held performer needs a real entry at WECHSEL, even without new harmony.
unsigned prepareStockHandover(musicaltime::Tick time,const Pos& p,const Settings& s,int offset,EventList& out)
{
    const int pad=choosePad(s),bass=chooseBass(s,p.phrase);
    const auto previousPad=observedStock[OutPadLong].material,previousBass=observedStock[OutBassLong].material;
    const bool padAuto=!layerOwns(OutPadLong,s);
    const bool bassAuto=!layerOwns(OutBassLong,s)&&!sequenceOwns(OutBassShort,s)&&!independentPedal.contains(time);
    if(padAuto&&previousPad.kind==composition::MaterialKind::stockPad&&previousPad.id!=static_cast<unsigned>(pad+1)){
        if(pad==PadHeld)musicalMorph.retire|=4u;else if(previousPad.id==PadHeld+1)musicalMorph.retire|=1u;
    }
    if(bassAuto&&previousBass.kind==composition::MaterialKind::stockBass&&previousBass.id!=static_cast<unsigned>(bass+1)){
        if(bass==BassHeld||bass==BassPedal)musicalMorph.retire|=8u;
        else if(bassOut(bass)==OutBassShort&&bassOut(static_cast<int>(previousBass.id)-1)==OutBassLong)musicalMorph.retire|=2u;
    }
    if(!padAuto||pad!=PadHeld)musicalMorph.retire&=~4u;
    if(!bassAuto||(bass!=BassHeld&&bass!=BassPedal))musicalMorph.retire&=~8u;
    unsigned mask=0;if(on[kFlaeche]&&(musicalMorph.retire&4u))mask|=1u;
    if(on[kBass]&&!bassRest&&(musicalMorph.retire&8u))mask|=2u;
    if(!isChangePoint(p,s))return 0u;
    // Keep the historical ordering of ordinary carriers. Only a possible
    // written piano-bass entry needs destination admission before its fallback.
    // This is not a reservation: an absent/failed/leading-rest entry still gets
    // the fallback at this very deadline after preparation.
    unsigned deferred=0;
    if((mask&2u)&&s.colours&&on[kPiano])for(const auto& cell:colours::pianoCells){
        if(!cell.bassMode)continue;
        for(const auto& route:colours::pianoRoutes)if(pianoRouteFits(route,cell,p,s)){deferred=2u;break;}
        if(deferred)break;
    }
    if(mask&~deferred){const bool saved=extendOnly;extendOnly=true;sustained(p,s,offset,out,true,mask&~deferred);extendOnly=saved;}
    return mask&deferred;
}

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
        // A contextual neighbour must not steal the exact shared endpoint
        // merely because float XY subtraction differs by one address ULP.
        // Preserve the established relation at that node, not along its route.
        const double precision=std::numeric_limits<float>::epsilon();
        auto node=[&](const Application& a,double u){return u<=precision?a.from:u>=1.-precision?a.to:static_cast<WendungId>(0);};
        const bool sharedNode=found&&families[app.family].contextual&&distance<=precision*precision&&d<=precision*precision
            &&node(app,t)!=static_cast<WendungId>(0)&&node(app,t)==node(applications[found-1],coordinate);
        const bool endpointWins=found&&(families[app.family].layerCount||families[applications[found-1].family].layerCount)&&d<=precision*precision&&distance<=precision*precision
            &&node(app,t)!=static_cast<WendungId>(0)&&node(applications[found-1],coordinate)==static_cast<WendungId>(0);
        if((d<distance||endpointWins)&&!sharedNode){distance=d;found=xy<=len*radiusRatio?static_cast<int>(i)+1:0;coordinate=static_cast<float>(t);}
    }
    if(!found)return 0;
    for(int i=0;i<wendungCount(s.genre,s.profile);++i){const auto& w=wendungAt(s.genre,i,s.profile);bool endpoint=false;
        for(const auto& app:applications)if(applies(app,s.profile,s.genre,s.meterNum,s.meterDen)&&(w.id==app.from||w.id==app.to)){endpoint=true;break;}
        if(endpoint)continue;
        const double dx=s.x-w.x,dy=s.y-w.y,dz=s.z-w.z;
        // Independent source objects must not be aliased by a component
        // corridor at the exact native anchor. Legacy single-layer geometry
        // keeps its musically accepted tie behavior unchanged.
        const double native=dx*dx+yWeight*dy*dy+(xyOnly?0.:zWeight*dz*dz);
        if(native<distance||(families[applications[found-1].family].layerCount&&native==distance))return 0;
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
        const bool sourceOwned=a.material.material.kind==composition::MaterialKind::sequence||a.material.material.kind==composition::MaterialKind::event;
        // Independent source intentions are revalidated by their own existing
        // sequence/event consumer, never reduced to the lower component chord.
        if((a.out!=OutArp&&a.out!=OutCounter&&a.out!=OutMelody)||a.layerOwner||a.pedalOwner||sourceOwned){++i;continue;}
        // The established foreground coordinator can end a countervoice at the
        // very same deadline. Do not invent a replacement attack for that tail.
        if(!on[kOutputLayer[a.out]]||(a.out==OutCounter&&!dialogueMayLead(p,s))){++i;continue;}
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
bool updateMusicalMorph(musicaltime::Tick time,const Settings& s,int offset,EventList& out,bool chase=false,bool* deferredForeground=nullptr)
{
    if(s.customField){
        // HARMONIE HALTEN freezes the actually performed projection, not the
        // unmodified captured endpoint. The button is still a user override.
        if(s.customMorphHold){musicalMorphPending=false;return false;}
        const auto desired=s.musicalMorphing?s.customMorph.at(curX,curY):composition::CustomMorphRequest{};
        const bool eligible=desired.harmony.count&&locked.valid&&s.padPattern==PadAuto&&s.follow[kFlaeche]
            &&activeFavorite.valid()&&(activeFavorite.id==desired.from||activeFavorite.id==desired.to);
        if(desired==musicalMorph.customRequest&&eligible==musicalMorph.customHarmonicActive){musicalMorphPending=false;return false;}
        musicalMorphPending=true;
        if(!chase&&!isChangePoint(locate(time),s))return false;
        const auto before=W();
        const int beforePad=choosePad(s),beforeBass=chooseBass(s,locate(time).phrase);
        musicalMorph.customRequest=desired;musicalMorph.customHarmonicActive=eligible;musicalMorphPending=false;
        if(eligible){musicalMorph.harmony=lockedProjection;
            for(int i=0;i<desired.harmony.count;++i)musicalMorph.harmony.ch[i].type=desired.colours[i];}
        const int afterPad=choosePad(s),afterBass=chooseBass(s,locate(time).phrase);
        if(beforePad==PadHeld&&afterPad!=PadHeld)musicalMorph.retire|=1u;
        if(bassOut(beforeBass)==OutBassLong&&bassOut(afterBass)==OutBassShort)musicalMorph.retire|=2u;
        bool harmonic=false;const auto& after=W();
        for(int i=0;i<after.n;++i)harmonic|=before.ch[i].type!=after.ch[i].type;
        if(!harmonic)return false;
        // Same saved ordered roots, bass anchors and durations: retain the
        // existing PPQ phase. Only the prepared colour intention changes.
        planValid=dispositionValid=false;authoredRhythmCache={};
        const auto p=locate(time);rememberHarmonicEntry(time,current,s,p.chordIdx);
        if(deferredForeground)*deferredForeground=true;else reconcileMorphForeground(p,s,offset,out);
        return true;
    }
    const bool firstInput=!musicalMorphPoint;
    const bool unrestChanged=musicalMorphPoint&&(*musicalMorphPoint)[2]!=s.z;
    const std::array<float,3> point{{s.x,s.y,s.z}};
    if(!musicalMorphPoint||*musicalMorphPoint!=point){musicalMorphPoint=point;musicalMorphPending=true;}
    if(locked.valid||!musicalMorphPending)return false;
    if(!chase&&!isChangePoint(locate(time),s))return false;
    if(s.policy.layers.coherentSources)musicalMorph.layerDirty=0x1ffu; // Re-evaluate the texture at the existing user deadline, not at a later cell boundary.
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
    const bool stockScope=(old.active&&composition::morphing::families[composition::morphing::applications[old.corridor-1].family].stockCount)
        ||(corridor&&composition::morphing::families[composition::morphing::applications[corridor-1].family].stockCount);
    const bool sequenceScope=(old.active&&composition::morphing::families[composition::morphing::applications[old.corridor-1].family].sequenceCount)
        ||(corridor&&composition::morphing::families[composition::morphing::applications[corridor-1].family].sequenceCount);
    const bool layerScope=(old.active&&composition::morphing::families[composition::morphing::applications[old.corridor-1].family].layerCount)
        ||(corridor&&composition::morphing::families[composition::morphing::applications[corridor-1].family].layerCount);
    const int oldPad=stockScope?choosePad(s):-1,oldBass=stockScope?chooseBass(s,locate(time).phrase):-1;
    if(corridor){
        const auto& app=composition::morphing::applications[corridor-1];const auto& family=composition::morphing::families[app.family];
        const auto id=composition::morphing::source(app,t);const auto* base=morphSource(id,s);if(!base)return false;
        bool sameTimeline=before.n==base->n;
        for(int i=0;i<before.n&&sameTimeline;++i){const auto& a=before.ch[i];const auto& b=base->ch[i];sameTimeline=a.root==b.root&&a.bass==b.bass&&sameChordSpan(a,b);}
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
        musicalMorph.bass=family.bassCount>1?state:0;musicalMorph.stock=(family.stockCount||family.sequenceCount||family.layerCount)?state:0;
        current=wendungIndex(s.genre,musicalMorph.harmony.id,s.profile);chordBase=0;
        if(contextual){chordBase=entry.first;wendungTime=time-entry.elapsed;}
        else if(!old.active&&!family.contextual)wendungTime=phraseBegin(phraseOf(time));
    }else{
        const int chosen=interpretationPick(s,locate(time).k*7+3);
        const auto entry=chosen!=previous?harmonicEntranceOffset(time,locate(time-musicaltime::Tick{1}),wendungAt(s.genre,chosen,s.profile),s):composition::HarmonicEntrance{};
        musicalMorph={};musicalMorph.retire=old.retire;musicalMorph.sequenceDirty=old.sequenceDirty;musicalMorph.layerDirty=old.layerDirty;current=chosen;
        // Leaving the experiment is not a request to restart the same material.
        // Different material uses the existing contextual harmonic entrance.
        if(chosen!=previous){chordBase=entry.first;wendungTime=time-entry.elapsed;}
    }
    if(stockScope){
        if(oldPad==PadHeld&&choosePad(s)!=PadHeld)musicalMorph.retire|=1u;
        if(bassOut(oldBass)==OutBassLong&&bassOut(chooseBass(s,locate(time).phrase))==OutBassShort)musicalMorph.retire|=2u;
    }
    const auto& after=W();bool harmonic=before.n!=after.n||before.coloration!=after.coloration;
    for(int i=0;i<before.n&&!harmonic;++i){const auto& a=before.ch[i];const auto& b=after.ch[i];
        harmonic=a.root!=b.root||a.type!=b.type||a.bass!=b.bass||!sameChordSpan(a,b);}
    const bool bassChanged=old.active!=musicalMorph.active||old.bass!=musicalMorph.bass;
    const bool stockChanged=(old.active&&composition::morphing::families[composition::morphing::applications[old.corridor-1].family].stockCount)
        ||(musicalMorph.active&&morphFamily().stockCount);
    const bool newStock=stockChanged&&(old.active!=musicalMorph.active||old.corridor!=musicalMorph.corridor||old.stock!=musicalMorph.stock);
    const bool newSequence=sequenceScope&&(old.active!=musicalMorph.active||old.corridor!=musicalMorph.corridor||old.stock!=musicalMorph.stock||unrestChanged);
    if(newSequence)for(int slot=0;slot<3;++slot){
        int prior=0;
        if(old.active){const auto& f=composition::morphing::families[composition::morphing::applications[old.corridor-1].family];if(f.sequenceCount)prior=f.sequences[old.stock].sources[slot];}
        if(prior||morphSequenceId(slot))musicalMorph.sequenceDirty|=1u<<slot;
    }
    const bool newLayers=layerScope&&(old.active!=musicalMorph.active||old.corridor!=musicalMorph.corridor||old.stock!=musicalMorph.stock||unrestChanged);
    if(newLayers)musicalMorph.layerDirty=0x1ffu;
    if(!harmonic&&!bassChanged&&!newStock&&!newSequence&&!newLayers)return false;
    if(bassChanged){musicalMorph.bassEnteredAt=time;musicalMorph.bassLastAt.reset();}
    planValid=dispositionValid=false;authoredRhythmCache={};
    const auto p=locate(time);
    if(harmonic){rememberHarmonicEntry(time,previous,s,p.chordIdx);if(deferredForeground)*deferredForeground=true;else reconcileMorphForeground(p,s,offset,out);
        if(stockScope){const auto c=chordFor(p,kFlaeche,s);unsigned mask=0;const auto& shape=kShapes[padType(c.type,s.z)];
            for(int i=0;i<shape.n;++i)mask|=composition::pitchBit(s.key+c.root+shape.iv[i]);
            for(int i=0;i<numActive;){const auto& a=active[i];if(a.out==OutPadLong&&!a.pedalOwner&&!a.layerOwner&&!(composition::pitchBit(a.note)&mask)){removeActive(i,offset,out);continue;}++i;}
        }
    }
    // A changed harmonic field must retire obsolete bass keys; surviving common
    // keys retain their exact performed octave and physical MIDI ownership.
    const auto c=chordFor(p,kBass,s);const int wanted=(s.key+bassRoot(c))%12;
    for(int i=0;i<numActive;){auto& a=active[i];
        if((a.out==OutBassLong||a.out==OutBassShort)&&!a.pedalOwner&&!a.layerOwner){
            if((s.follow[kBass]&&a.note%12!=wanted)||(morphBassOwns(s)&&a.out==OutBassShort)){removeActive(i,offset,out);continue;}
            limitClaim(a,p.chordEndTime,execution::Timing::nominal);
        }++i;
    }
    return true;
}
voiceleading::ChordVoicing morphVoicing(voiceleading::ChordVoicing original,const Settings& s,int output)const
{
    if(musicalMorph.customHarmonicActive){
        if(output!=OutPadLong||!heardHarmony.pad.n)return original;
        const auto p=locate(nowTime);const auto& slot=musicalMorph.customRequest.harmony.slots[p.chordIdx];
        if(slot.family<0)return original;
        const auto& f=composition::morphing::families[slot.family];
        const auto chord=chordFor(p,kFlaeche,s);const int root=(s.key+chord.root)%12;
        if(heardHarmony.root!=root)return original;
        const int oct=12*octaveOf(output);auto previous=heardHarmony.pad;for(int i=0;i<previous.n;++i)previous.notes[i]-=oct;
        const auto cap=outputDescription(s,output).track.instrument;const int lo=cap.range.low-oct,hi=cap.range.high-oct;
        voiceleading::VoiceBinding binding;
        int before=-1,after=-1;
        for(int i=0;i<f.colourCount;++i){if(f.colours[i]==heardHarmony.type)before=i;if(f.colours[i]==chord.type)after=i;}
        int oldGuide=-1;
        for(int i=0;i<numActive;++i)if(active[i].out==output){const int n=active[i].note-oct,pc=(n-root+1200)%12;
            if(before>=0&&pc==f.guides[before])oldGuide=n;
            if((f.commonMask&(1u<<pc))&&n>=lo&&n<=hi&&voiceleading::contains(previous,n)&&binding.required.n<6)binding.required.notes[binding.required.n++]=n;
        }
        if(oldGuide>=0&&after>=0&&f.guides[after]>=0)for(int i=0;i<original.n;++i)if((original.notes[i]-root+1200)%12==f.guides[after]){
            int nearest=original.notes[i];for(int n=lo;n<=hi;++n)if((n-root+1200)%12==f.guides[after]&&std::abs(n-oldGuide)<std::abs(nearest-oldGuide))nearest=n;
            original.notes[i]=nearest;break;
        }
        // Existing voicing search and physical claim transfer retain common
        // sounding MIDI keys, subject to the actual instrument capabilities.
        const auto result=voiceleading::lead(original,previous,lo,hi,-1,-1,&binding);
        return result.n?result:original;
    }
    if(!musicalMorph.active||locked.valid||output!=OutPadLong||!heardHarmony.pad.n)return original;
    // Authored register/held-tone geometry is already resolved by planHarmony.
    // Never reinterpret it as a generic close voicing while crossing a family.
    if(const auto* source=findHarmonyTemplate(W().id);source&&source->voicings[0].count)return original;
    auto previous=heardHarmony.pad;const int oct=12*octaveOf(output);for(int i=0;i<previous.n;++i)previous.notes[i]-=oct;
    const auto cap=outputDescription(s,output).track.instrument;
    const int lo=cap.range.low-oct,hi=cap.range.high-oct;
    const auto& family=morphFamily();const auto& app=composition::morphing::applications[musicalMorph.corridor-1];const auto p=locate(nowTime);
    voiceleading::VoiceBinding binding;bool guided=false;
    if(family.nearestGuide&&(app.colourSlots&(1u<<p.chordIdx))){
        const auto chord=chordFor(p,kFlaeche,s);const int root=(s.key+chord.root)%12;
        int before=-1,after=-1;
        for(int i=0;i<family.colourCount;++i){if(family.colours[i]==heardHarmony.type)before=i;if(family.colours[i]==chord.type)after=i;}
        if(before>=0&&after>=0&&before!=after&&heardHarmony.root==root){
            int oldNote=-1;
            for(int i=0;i<numActive;++i)if(active[i].out==output){const int n=active[i].note-oct,pc=(n-root+1200)%12;
                if(pc==family.guides[before])oldNote=n;
                if((family.commonMask&(1u<<pc))&&n>=lo&&n<=hi&&voiceleading::contains(previous,n)&&binding.required.n<6)binding.required.notes[binding.required.n++]=n;
            }
            if(oldNote>=0)for(int i=0;i<original.n;++i)if((original.notes[i]-root+1200)%12==family.guides[after]){
                int nearest=original.notes[i];for(int n=lo;n<=hi;++n)if((n-root+1200)%12==family.guides[after]&&std::abs(n-oldNote)<std::abs(nearest-oldNote))nearest=n;
                original.notes[i]=nearest;guided=true;break;
            }
        }
    }
    const auto result=voiceleading::lead(original,previous,lo,hi,-1,-1,guided?&binding:nullptr);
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
