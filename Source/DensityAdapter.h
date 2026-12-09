// Included in Generator. Density admits complete existing musical uses; it
// never changes XYZ, source selection, pitches, velocities, CC or note releases.
composition::DensityMemory densityMemory;
int densityEmissionOutput=-1;
bool densityUsed=false;musicaltime::Tick densityFullUntil{INT64_MIN};
struct DensityUse {
    composition::DensityUnit unit;
    float importance=.08f;
    bool essential=false,explicitUse=false;
    int cacheOutput=0;
};
DensityUse densityUse(int output,musicaltime::Tick time,const Settings& s,
    const composition::MaterialUse& material={},bool pedal=false,bool anchor=false)const
{
    using namespace composition;using musicaltime::Tick;
    const auto p=locate(time);const auto bar=musicaltime::sixteenth*meter.len;
    const int role=kOutputLayer[output];DensityUse result;result.cacheOutput=output;
    result.unit.begin=p.bar*bar;result.unit.end=result.unit.begin+bar;
    MaterialHash key;key.add(static_cast<int>(W().id));key.add(role);
    bool solo=hasSolo(s);
    result.explicitUse=solo||s.layerIntensity[role]>0.f
        ||(role==kFlaeche&&(s.padPattern!=PadAuto||!s.follow[kFlaeche]))
        ||(role==kBass&&(s.bassPattern!=BassAuto||!s.follow[kBass]))
        ||(role==kArp&&(s.arpFigure!=ArpAuto||s.arpRate!=RateAuto||!s.follow[kArp]));
    // Harmonic components, authored ties and independent pedals are musical
    // necessities, not optional repetitions. Never remove half a polychord.
    result.essential=pedal||anchor||output==OutPadLong
        ||(role==kBass&&W().ch[p.chordIdx].bass>=0
            &&(output!=OutBassShort||!sequenceRetainsBass(s)));
    if(const auto* binding=layerBinding(s);binding&&binding->upperRoot>=0&&!layerFused(*binding,s)&&output==OutArp)
        result.essential=true; // The broken upper object is a harmonic component, not optional AR decoration.
    const int core=on[kFlaeche]?kFlaeche:on[kBass]?kBass:on[kArp]?kArp:on[kGegenstimme]?kGegenstimme:on[kMelodie]?kMelodie:kAkzent;
    result.importance=role==core?.45f:.06f;
    if(role==kAkzent)result.importance=.035f;
    auto cycle=[&](Tick origin,Tick period){if(period>Tick{}){result.unit.begin=origin+period*floorDiv((time-origin).value,period.value);result.unit.end=result.unit.begin+period;}};
    if(role==kBass&&bassPhrase.valid&&time>=bassPhrase.begin&&time<bassPhrase.end){result.unit.begin=bassPhrase.begin;result.unit.end=bassPhrase.end;result.importance=std::max(result.importance,.22f);}
    // Derive the existing stock contour's complete cycle, including the actual
    // range-folded tone count. A long held chord must not become one enormous
    // density lockout; harmonic boundaries may still end the original thought.
    if(role==kArp&&!layerOwns(OutArp,s)&&!sequenceOwns(OutArp,s)){
        const int figure=chooseArp(s,p.phrase);const auto chord=chordFor(p,kArp,s);const auto& shape=kShapes[chord.type];
        const int n=std::min(shape.n,5);int count=2*n,tones[10];
        const int base=place(s.key+chord.root,55+static_cast<int>(std::lround(s.x*7.f)))+(figure==ArpGlitter?12:0);
        for(int i=0;i<count;++i)tones[i]=base+shape.iv[i%n]+12*(i/n);
        if(rangeOn(OutArp))count=fitGroup(OutArp,tones,count);
        int steps=count;
        switch(figure){case ArpCircle:steps=std::max(1,2*count-2);break;case ArpCell:steps=4;break;
            case ArpRiff:steps=8;break;case ArpLeaps:case ArpQuartal:steps=6;break;
            case ArpCascade:steps=3*n;break;case ArpOctatonic:steps=14;break;case ArpSid:steps=std::min(3,shape.n);break;default:break;}
        auto period=arpeggioPeriod(s,p.phrase)*std::max(1,steps);
        if(movementRhythm(p,s).active)period=Tick{std::lcm(period.value,bar.value)};
        cycle(s.follow[kArp]?p.chordStartTime:p.phraseStartTime,period);
        result.unit.end=std::min(result.unit.end,s.follow[kArp]?p.chordEndTime:p.phraseEndTime);
    }
    const int slot=role==kBass?0:role==kArp?1:output==OutCounter?2:-1;
    if(slot>=0&&sequences[static_cast<size_t>(slot)].source){const auto& use=sequences[static_cast<size_t>(slot)];
        cycle(use.origin,use.source->cycle());key=MaterialHash{};key.add(1);key.add(use.source->id);
        result.importance=std::max(result.importance,use.source->chordBound?.13f:.28f);
        // Explicit complementary sequencers retain their common musical cycle.
        for(const auto& other:sequences)if(other.source&&use.source->complement>0
            &&(other.source->id==use.source->complement||other.source->complement==use.source->complement)){
            cycle(use.origin,Tick{std::lcm(use.source->cycle().value,other.source->cycle().value)});
            result.unit.group=use.source->complement;result.importance=.28f;
        }
    }
    if(output<kNumBaseOutputs&&layerUses[static_cast<size_t>(output)].source){const auto& use=layerUses[static_cast<size_t>(output)];const auto& source=*use.source;
        auto period=source.period;
        if(source.group)for(int i=0;i<s.policy.layers.count;++i)if(s.policy.layers.figures[i].group==source.group)
            period=Tick{std::lcm(period.value,s.policy.layers.figures[i].period.value)};
        cycle(use.origin,period);key=MaterialHash{};key.add(2);key.add(source.id);result.importance=std::max(result.importance,source.sparse?.6f:.22f);
        if(source.group){result.unit.group=source.group;result.importance=.28f;}
    }
    if(role==kBass&&independentPedal.contains(time)){result.essential=true;result.unit.begin=independentPedal.begin;result.unit.end=independentPedal.end;}
    if(output==OutTupfer&&figureEvent.ready&&time>=figureEvent.begin&&time<figureEvent.end()){
        result.unit.begin=figureEvent.begin;result.unit.end=figureEvent.end();key.add(figureEvent.figure.id);result.importance=.14f;
    }
    if(output==OutMelody&&leadEvent.ready&&time>=leadEvent.begin&&time<leadEvent.end()){
        result.unit.begin=leadEvent.begin;result.unit.end=leadEvent.end();key.add(leadEvent.figure.id);result.importance=.18f;
    }else if((output==OutCounter||output==OutMelody)&&!(slot>=0&&sequences[static_cast<size_t>(slot)].source)){
        const auto& state=voice(output);
        const auto& cache=state.recurrence.plan.active&&time>=state.recurrence.plan.begin&&time<state.recurrence.plan.end?state.recurrence:state.reservationRecurrence;
        const auto& occurrence=cache.plan;
        key=MaterialHash{};key.add(3);key.add(role);key.add(static_cast<int>(s.profile));
        if(occurrence.active&&time>=occurrence.begin&&time<occurrence.end){result.unit.begin=occurrence.begin;result.unit.end=occurrence.end;}
        else if(output==OutCounter&&s.genre==GenreScore&&!s.motif){const auto plan=freeLinePhrase(p,s);
            if(plan.valid){result.unit.begin=plan.begin;result.unit.end=plan.end;}}
        else{auto period=std::min(2*bar,p.phraseEndTime-p.phraseStartTime);
            if(output==OutCounter&&s.genre==GenrePopRock)period=musicaltime::sixteenth*(popHookPattern(W().id)>=0&&!s.custom?2LL*meter.len:8LL*(layerY(s,kGegenstimme)<.45f?4:2));
            cycle(p.phraseStartTime,period);}
        result.importance=std::max(result.importance,.12f);
        if(material.material.kind==MaterialKind::answer){result.unit.begin=material.origin;result.unit.end=material.origin+2*bar;}
    }
    if(output<kNumBaseOutputs&&!sequenceStrategy(s)&&!layerUses[output].source){
        if((role==kBass||role==kArp)&&authoredRhythmCache.source){const auto& source=*authoredRhythmCache.source;
            cycle(source.staticHarmony?wendungTime:sceneTime,bar*source.bars);result.unit.group=source.id;result.importance=.26f;
        }else if(role==kFlaeche||role==kBass){const auto rhythm=roleRhythm(p,s);
            if(rhythm.source&&((role==kFlaeche&&rhythm.harmony.active)||(role==kBass&&rhythm.bass.active))){
                cycle(sceneTime,2*bar);result.unit.group=rhythm.source->rhythm;result.importance=.26f;
            }
        }
    }
    if(result.unit.group){key=MaterialHash{};key.add(static_cast<int>(s.profile));key.add(result.unit.group);result.cacheOutput=OutArp;}
    result.unit.material=key.value;
    // A real initial carrier is admitted even at zero. Thereafter complete
    // rhythmic cells may breathe, while long harmonic anchors keep their ties.
    if(role==core&&result.unit.begin<=sceneTime&&result.unit.end>sceneTime)result.essential=true;
    return result;
}
bool densityAdmits(int output,musicaltime::Tick time,const Settings& s,
    const composition::MaterialUse& material={},bool pedal=false,bool anchor=false,bool preview=false)
{
    if(s.density>=1.f&&!densityUsed)return true;
    const auto use=densityUse(output,time,s,material,pedal,anchor);
    const auto draw=composition::MaterialExperience::unit(s.seed,use.unit.material,use.unit.begin.value,7907u);
    return densityMemory.decide(use.cacheOutput,use.unit,s.density,use.importance,draw,use.essential||use.unit.begin<densityFullUntil,use.explicitUse,preview);
}

bool densitySpanAdmits(int output,musicaltime::Tick begin,musicaltime::Tick end,const Settings& s,bool preview=false)
{
    if(s.density>=1.f&&!densityUsed)return true;
    auto use=densityUse(output,begin,s);use.unit.begin=begin;use.unit.end=end;
    const auto draw=composition::MaterialExperience::unit(s.seed,use.unit.material,begin.value,7907u);
    return densityMemory.decide(use.cacheOutput,use.unit,s.density,use.importance,draw,use.essential||begin<densityFullUntil,use.explicitUse,preview);
}
struct DensityFigureScope {
    Generator& g;int previous;bool allowed;
    DensityFigureScope(Generator& owner,int output,musicaltime::Tick begin,musicaltime::Tick end,const Settings& s)
        :g(owner),previous(owner.densityEmissionOutput),allowed(owner.densitySpanAdmits(output,begin,end,s))
        {if(allowed)g.densityEmissionOutput=output;}
    ~DensityFigureScope(){g.densityEmissionOutput=previous;}
};
