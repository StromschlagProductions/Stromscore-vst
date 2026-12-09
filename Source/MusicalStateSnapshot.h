// Included at namespace scope after Generator. Never invokes a musical planner.
inline composition::MusicalState Generator::musicalState()const
{
    using namespace composition;MusicalState state;
    auto& idea=state.identity;auto& progress=state.development;
    idea.style=lastProfile;idea.popStrategy=genre==GenrePopRock;
    idea.customHarmony=current==kCustomWendung;
    const Settings* settings=cur?cur:previousSettings?&*previousSettings:nullptr;
    if(settings){idea.key=settings->key;idea.scoreDevelopment=settings->policy.motif;idea.popHookDevelopment=settings->policy.popHooks.recurrence;
        idea.layerStrategy=layerStrategy(*settings);idea.sequenceStrategy=sequenceStrategy(*settings);}
    progress.observedAt=nowTime;progress.scene=sceneTime;progress.section=wendungTime;
    progress.independentPedal=independentPedal;progress.layerStage=lastLayerStage;
    progress.bassPhrase=bassPhrase;progress.arpeggioPhrase=arpPhrase;progress.echoHistory=figureHistory;
    progress.chord=curChord;progress.chordTones=chordMask;
    state.realized=realization;state.execution.playing=running;state.execution.outputOverflow=observedOverflow;state.execution.epoch=observationEpoch;
    state.execution.blockEnd=musicaltime::fromQuarters(lastPpqEnd);
    for(int i=0;i<numActive;++i){const auto& owner=active[i];auto& r=state.execution.roles[owner.out];
        ++r.claims;r.pedalClaims+=owner.pedalOwner;r.heldLayerClaims+=owner.layerAnchor;
        r.channels|=1u<<(owner.channel-1);r.lastClaim=owner.material;
        state.execution.claims[state.execution.count++]={owner.out,owner.channel,owner.note,owner.endTime,
            owner.timing==execution::Timing::groove,owner.pedalOwner,owner.layerOwner,owner.layerAnchor,owner.material};}
    if(hasWendung()){
        const auto& w=W();idea.harmony=w.id;idea.coloration=w.coloration;idea.chordCount=w.n;
        MaterialHash h;h.add(static_cast<int>(w.coloration));h.add(w.n);
        for(int i=0;i<w.n;++i){const auto& c=w.ch[i];idea.chords[i]=c;
            h.add(c.root);h.add(c.type);h.add(c.bars);h.add(c.bass);if(c.barDivisor!=1){h.add(-1900);h.add(c.barDivisor);}}
        if(const auto* source=findHarmonyTemplate(w.id))for(int i=0;i<source->count;++i){
            const auto& v=source->voicings[i];unsigned held=0;
            for(int j=0;j<v.heldCount;++j)held|=pitchBit(v.held[j]);idea.boundTones[i]=held;h.add(held);
        }
        if(settings)if(const auto* b=layerBinding(*settings)){
            idea.hasLayerBinding=true;idea.layerBinding=*b;
            h.add(b->pedal);h.add(b->highPedal);h.add(b->upperRoot);h.add(b->upperType);h.add(b->fused);
            h.add(b->bassMode);h.add(b->sustainedOnly);h.add(b->stages);
            for(int n:b->upperNotes)h.add(n);for(int n:b->bassNotes)h.add(n);
            for(int i=0;i<b->stages;++i){h.add(b->evolution[i].at.value);h.add(b->evolution[i].shift);h.add(b->evolution[i].fused);}
            progress.upperRoot=b->upperRoot;progress.upperType=b->upperType;progress.highPedal=b->highPedal;
            progress.bassMode=b->bassMode;progress.fused=layerFused(*b,*settings);
        }
        if(settings){idea.tonalContext=modalContextFor(*settings);h.add(static_cast<int>(idea.tonalContext.mode));h.add(static_cast<int>(idea.tonalContext.status));
            unsigned relative=0;for(int n=0;n<12;++n)if(idea.tonalContext.mask&pitchBit(n+idea.key))relative|=1u<<n;h.add(relative);}
        idea.harmonicContent=h.value;
        const auto position=locate(nowTime);progress.phraseBegin=position.phraseStartTime;progress.phraseEnd=position.phraseEndTime;
        progress.chordBegin=position.chordStartTime;progress.chordEnd=position.chordEndTime;
    }
    for(int o=0;o<9;++o){auto& role=progress.roles[o];role.enabled=on[kOutputLayer[o]];
        role.selected=observedPlan(o);idea.roles[o].foundation=role.selected.material;
        role.authority=settings&&layerOwns(o,*settings)?MaterialKind::layer:
            settings&&((o==OutTupfer&&sequenceStrategy(*settings))||sequenceOwns(o,*settings))?MaterialKind::sequence:role.selected.material.kind;
        if(observedRhythm[o].harmony==idea.harmony)idea.roles[o].rhythm=observedRhythm[o].material;
        if(const auto* source=layerUses[o].source;source&&role.selected.material.kind==MaterialKind::layer){
            MaterialHash hash;hash.add(source->period.value);hash.add(source->count);
            for(int j=0;j<source->count;++j){const auto& n=source->attacks[j];
                hash.add(n.at.value);hash.add(n.duration.value);hash.add(n.pitch-source->attacks[0].pitch);
                hash.add(static_cast<int>(n.reference));hash.add(n.intent.function);hash.add(n.intent.resolution);if(n.intent.targetEvent>=0){hash.add(-1903);hash.add(n.intent.targetEvent);}}
            role.selected={{MaterialKind::layer,static_cast<uint32_t>(source->id),hash.value},layerUses[o].origin,static_cast<WendungId>(layerUses[o].harmony)};
            role.period=role.cycle=source->period;role.group=source->group;
            idea.roles[o].foundation=role.selected.material;
            for(int j=0;j<9;++j)if(j!=o&&source->group&&layerUses[j].source&&layerUses[j].source->group==source->group)idea.roles[o].companions|=1u<<j;
        }
    }
    for(int o=OutPiano;o<kNumOutputs;++o){auto& role=progress.roles[o];role.enabled=on[kOutputLayer[o]];role.selected=observedPlan(o);role.authority=role.selected.material.kind;idea.roles[o].foundation=role.selected.material;
        if(o==OutPiano&&pianoColour.admitted){role.period=role.cycle=pianoColour.cell->period;role.phase=nowTime-pianoColour.begin;}
        else if(brassColour.admitted){role.period=role.cycle=brassColour.score->period;role.phase=nowTime-brassColour.origin;}}
    const int sequenceOutputs[]={OutBassShort,OutArp,OutCounter};
    auto useDescription=[&](const SequenceUse& use){return MaterialUse{
        use.source?MaterialReference{MaterialKind::sequence,static_cast<uint32_t>(use.source->id),musicalContent(*use.source)}:MaterialReference{},use.origin,idea.harmony};};
    for(int slot=0;slot<3;++slot){const auto& use=sequences[slot];if(!use.source||progress.roles[sequenceOutputs[slot]].selected.material.kind!=MaterialKind::sequence)continue;
        const int o=sequenceOutputs[slot];auto& r=progress.roles[o];r.selected=useDescription(use);
        r.period=use.source->period;r.cycle=use.source->cycle();idea.roles[o].foundation=r.selected.material;
        for(int j=0;j<3;++j)if(j!=slot&&use.source->complement&&sequences[j].source&&sequences[j].source->complement==use.source->complement)idea.roles[o].companions|=1u<<sequenceOutputs[j];
    }
    for(auto& r:progress.roles)if(r.cycle>Tick{}&&nowTime>=r.selected.origin)r.phase=(nowTime-r.selected.origin)%r.cycle;
    for(int o:{OutTupfer,OutMelody}){const auto& event=o==OutTupfer?figureEvent:leadEvent;if(!event.ready)continue;
        auto& r=progress.roles[o];r.event={{MaterialKind::event,static_cast<uint32_t>(event.figure.id),musicalContent(event.figure)},event.begin,idea.harmony};r.eventEnd=event.end();
    }
    const int voiceOutputs[]={OutCounter,OutMelody,OutTupfer};
    for(int i=0;i<3;++i){const auto& v=voices[i];auto& m=progress.voices[i];const int o=voiceOutputs[i];
        m.output=o;m.material=v.motif.material(motifCatalog);m.origin=v.motif.originTime;m.introduction=v.motif.introduction;
        m.begin=v.recurrence.plan.begin;m.end=v.recurrence.plan.end;m.ordinal=v.recurrence.plan.ordinal;
        m.variation=v.recurrence.plan.figure.variation;m.planned=v.recurrence.plan.active;m.started=v.recurrence.started;
        m.answerMaterial=v.answer.material(motifCatalog).identity;m.answerOrigin=v.answer.originTime;
        m.completedRecalls=v.reprise.completed;m.firstFullRepriseEnd=v.reprise.establishedAt;m.playedNotes=v.reprise.played;
        m.lineNote=v.note;m.pendingNote=v.pending;m.pendingAt=v.pendingAt;
        if(m.material.complete)idea.roles[o].establishedMotif={MaterialKind::motif,m.material.vocabularyId,m.material.identity};
    }
    if(const auto* rhythm=authoredRhythmCache.source;rhythm&&authoredRhythmCache.harmony==idea.harmony){
        MaterialHash h;h.add(rhythm->num);h.add(rhythm->den);h.add(rhythm->bars);
        for(const char* p: {rhythm->bass,rhythm->movement})for(;*p;++p)h.add(*p);
        for(int o:{OutBassShort,OutArp})idea.roles[o].rhythm={MaterialKind::rhythm,static_cast<uint32_t>(rhythm->id),h.value};
    }
    const auto& handover=bassHandover.plan;progress.bassTransition={useDescription(handover.previous),useDescription(handover.desired),handover.requested,handover.at,handover.reason,handover.urgency,handover.pending};
    for(auto& role:progress.roles){role.selected.executionEpoch=role.event.executionEpoch=observationEpoch;}
    progress.bassTransition.previous.executionEpoch=progress.bassTransition.desired.executionEpoch=observationEpoch;
    return state;
}
