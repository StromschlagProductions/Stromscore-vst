// Included in Generator. Observation only; no selection or scheduling decisions.
std::array<composition::RoleRealization,kNumOutputs> realization{};
std::array<composition::MaterialUse,kNumOutputs> observedStock{};
std::array<composition::MaterialUse,kNumOutputs> observedRhythm{};
bool observedOverflow=false;
bool observationDirty=false;
uint64_t observationEpoch=0;
composition::MaterialUse emissionMaterial{};int emissionOutput=-1;
composition::MaterialUse observedPlan(int o)const
{
    using K=composition::MaterialKind;const auto harmony=hasWendung()?W().id:WendungId::invalid;
    const Settings* settings=cur?cur:previousSettings?&*previousSettings:nullptr;
    if(o>=OutPiano){
        if(o==OutPiano&&pianoColour.admitted)return {{K::colour,static_cast<uint32_t>(500000+pianoColour.cell->id),colours::notationFingerprint^uint64_t(500000+pianoColour.cell->id)},pianoColour.begin,harmony};
        if(o!=OutPiano&&brassColour.admitted)return {{K::colour,static_cast<uint32_t>(510000+brassColour.score->id),colours::notationFingerprint^uint64_t(510000+brassColour.score->id)},brassColour.origin,harmony};
        return {};
    }
    if(settings&&layerOwns(o,*settings)){
        if(layerUses[o].source)return {{K::layer,static_cast<uint32_t>(layerUses[o].source->id),0},layerUses[o].origin,harmony};
        const auto* binding=layerBinding(*settings);
        if(o==OutPadLong||(o==OutBassLong&&binding&&binding->bassMode==0))return {{K::harmonicAnchor,static_cast<uint32_t>(layerHarmony),0},wendungTime,harmony};
        return {};
    }
    if(o==OutTupfer||o==OutMelody){const auto& event=o==OutTupfer?figureEvent:leadEvent;
        if(event.ready&&nowTime>=event.begin&&nowTime<event.end())return {{K::event,static_cast<uint32_t>(event.figure.id),0},event.begin,harmony};}
    const int slot=o==OutBassShort?0:o==OutArp?1:o==OutCounter?2:-1;
    if(slot>=0&&sequences[slot].source){const auto& use=sequences[slot];return {{K::sequence,static_cast<uint32_t>(use.source->id),0},use.origin,harmony};}
    if(settings&&((o==OutTupfer&&sequenceStrategy(*settings))||sequenceOwns(o,*settings)))return {};
    if(o==OutCounter||o==OutMelody){const auto& v=voice(o);const auto& p=v.recurrence.plan;const auto& m=v.motif.material(motifCatalog);
        if(p.active&&m.complete&&nowTime>=p.begin&&nowTime<p.end)return {{K::motif,m.vocabularyId,m.identity},p.begin,harmony};}
    if(observedRhythm[o].harmony==harmony&&observedRhythm[o].material.known())return observedRhythm[o];
    if(observedStock[o].harmony==harmony)return observedStock[o];
    return {};
}
void observePlans()
{
    for(int o=0;o<kNumOutputs;++o){auto& r=realization[o];auto& p=r.plan;auto next=observedPlan(o);next.executionEpoch=observationEpoch;
        if(!composition::sameUse(p.selected,next)){
            if(p.selected.material.known()){p.lastRetired=p.selected;p.retiredContributed=p.contributed;}
            p.selected=next;p.contributed=false;
        }
        p.contributed|=next.material.known()&&r.lastAdmission.style==lastProfile&&r.lastAdmission.result!=composition::AttemptResult::outputOverflow
            &&r.lastAdmission.result!=composition::AttemptResult::none&&composition::sameUse(next,r.lastAdmission.use);
    }
    observationDirty=false;
}
struct ObservationBoundary {Generator& generator;const EventList& events;bool wasRunning=generator.running;
    ~ObservationBoundary(){generator.observedOverflow=events.overflow;if(generator.observationDirty||wasRunning!=generator.running)generator.observePlans();}};
void observeStock(int first,int second,composition::MaterialKind kind,int pattern)
{
    composition::MaterialUse use{{kind,static_cast<uint32_t>(pattern+1),0},wendungTime,hasWendung()?W().id:WendungId::invalid};
    observedStock[first]=use;observedStock[second]=use;
}
struct MaterialScope {
    Generator& generator;composition::MaterialUse previous;int output;
    MaterialScope(Generator& g,int o,composition::MaterialUse use):generator(g),previous(g.emissionMaterial),output(g.emissionOutput)
    {g.emissionMaterial=use;g.emissionOutput=o;}
    ~MaterialScope(){generator.emissionMaterial=previous;generator.emissionOutput=output;}
};
composition::MaterialUse emissionUse(int o,bool pedal,bool anchor)const
{
    using K=composition::MaterialKind;
    const auto harmony=hasWendung()?W().id:WendungId::invalid;
    if(pedal)return {{K::pedal,static_cast<uint32_t>(independentPedal.pitchClass+1),0},independentPedal.begin,harmony};
    if(layerEmission){
        if(anchor)return {{K::harmonicAnchor,static_cast<uint32_t>(layerHarmony),0},wendungTime,harmony};
        const auto& use=layerUses[o];if(use.source)return {{K::layer,static_cast<uint32_t>(use.source->id),0},use.origin,harmony};
    }
    if(sequenceEmission){
        if(o==OutTupfer||o==OutMelody){const auto& event=o==OutTupfer?figureEvent:leadEvent;
            if(event.ready)return {{K::event,static_cast<uint32_t>(event.figure.id),0},event.begin,harmony};}
        const int slot=o==OutBassLong||o==OutBassShort?0:o==OutArp?1:o==OutCounter?2:-1;
        if(slot>=0&&sequences[slot].source){const auto& use=sequences[slot];
            return {{K::sequence,static_cast<uint32_t>(use.source->id),0},use.origin,harmony};}
    }
    if(emissionOutput==o)return emissionMaterial;
    if(observedStock[o].harmony==harmony&&observedStock[o].material.known())return observedStock[o];
    return {{o==OutTupfer||o==OutStich?K::accent:K::freeLine,0,0},wendungTime,harmony};
}
struct AdmissionReceipt {
    Generator& generator;int output,note;musicaltime::Tick end;
    composition::MaterialUse use;
    bool admitted=false,physical=false,overflow=false;
    AdmissionReceipt(Generator& g,int o,int pitch,musicaltime::Tick until,bool pedal,bool anchor)
        :generator(g),output(o),note(pitch),end(until),use(g.emissionUse(o,pedal,anchor)){use.executionEpoch=g.observationEpoch;g.observationDirty=true;}
    ~AdmissionReceipt(){
        auto& state=generator.realization[output];++state.attempts;
        const auto result=overflow?composition::AttemptResult::outputOverflow:physical?composition::AttemptResult::physicalAttack
            :admitted?composition::AttemptResult::claimContinued:composition::AttemptResult::notAdmitted;
        state.lastAttempt={use,generator.nowTime,end,note,result,generator.lastProfile};
        if(admitted){++state.admissions;state.lastAdmission=state.lastAttempt;}
        if(physical){
            if(const auto* settings=generator.cur){using K=composition::MaterialKind;unsigned explicitStyle=0;
                if(use.material.kind==K::stockPad&&settings->padPattern!=PadAuto)explicitStyle|=1u;
                if(use.material.kind==K::stockBass&&settings->bassPattern!=BassAuto)explicitStyle|=2u;
                if(use.material.kind==K::stockArp){if(settings->arpFigure!=ArpAuto)explicitStyle|=4u;
                    const int figure=static_cast<int>(use.material.id)-1;
                    generator.customEmittedArpPulse=settings->arpRate==RateAuto?musicaltime::Tick{}:(figure==ArpGlitter||figure==ArpSid||settings->arpRate==RateSixteenth)?musicaltime::sixteenth:settings->arpRate==RateEighth?2*musicaltime::sixteenth:musicaltime::quarter;
                }
                generator.customEmittedStyles[output]=explicitStyle;
            }
            ++state.physicalAttacks;state.lastAttack=state.lastAttempt;generator.developmentHeard(output,use);}
    }
};
