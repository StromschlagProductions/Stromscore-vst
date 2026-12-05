// Included inside Generator. Same musical owners/planners; no worker or renderer.
const composition::MaterialExperience& materialDevelopment()const{return materialExperience;}
private:
composition::MaterialExperience materialExperience;
std::array<composition::MaterialUse,9> experienceUse{};
std::array<musicaltime::Tick,9> experienceOccurrence{};
composition::MaterialUse experienceHarmony;

static uint64_t developmentHarmonyContent(const Wendung& w,const Settings& s)
{
    composition::MaterialHash h;h.add(w.n);h.add(static_cast<int>(w.coloration));
    for(int i=0;i<w.n;++i){const auto& c=w.ch[i];h.add(c.root);h.add(c.type);h.add(c.bars);h.add(c.bass);}
    if(const auto* source=findHarmonyTemplate(w.id)){
        h.add(source->tonality.center);h.add(static_cast<int>(source->tonality.mode));
        for(int i=0;i<source->count;++i){const auto& v=source->voicings[i];h.add(v.count);h.add(v.heldCount);
            for(int j=0;j<v.count;++j)h.add(v.notes[j]);for(int j=0;j<v.heldCount;++j)h.add(v.held[j]);}
    }
    for(int i=0;i<s.policy.layers.harmonyCount;++i){const auto& b=s.policy.layers.harmonies[i];if(b.harmonyId!=static_cast<int>(w.id))continue;
        h.add(b.pedal);h.add(b.highPedal);h.add(b.upperRoot);h.add(b.upperType);h.add(b.fused);h.add(b.bassMode);h.add(b.sustainedOnly);h.add(b.stages);
        for(int n:b.upperNotes)h.add(n);for(int n:b.bassNotes)h.add(n);
        for(int j=0;j<b.stages;++j){h.add(b.evolution[j].at.value);h.add(b.evolution[j].shift);h.add(b.evolution[j].fused);}}
    return h.value;
}
uint64_t developmentArrangementContent(const Wendung& w,const Settings& s,uint64_t harmony)const
{
    composition::MaterialHash h;h.add(static_cast<int64_t>(harmony));h.add(w.pad);
    for(int pattern:w.bass)h.add(pattern);for(int pattern:w.arp)h.add(pattern);
    if(s.genre==GenrePopRock)h.add(popHookPattern(w.id));
    for(int i=0;i<s.policy.sequences.harmonyCount;++i){const auto& b=s.policy.sequences.harmonies[i];if(b.id==static_cast<int>(w.id)){
        h.add(b.independentPedal);h.add(b.bassless);h.add(b.retainBoundBass);}}
    return h.value;
}
composition::MaterialReference developmentContent(composition::MaterialReference ref,const Settings& s)const
{
    using K=composition::MaterialKind;
    if(ref.content)return ref;
    if(ref.kind==K::sequence)for(int i=0;i<s.policy.sequences.count;++i){const auto& v=s.policy.sequences.sources[i];if(ref.id==static_cast<uint32_t>(v.id)){ref.content=composition::musicalContent(v);return ref;}}
    if(ref.kind==K::layer)for(int i=0;i<s.policy.layers.count;++i){const auto& v=s.policy.layers.figures[i];if(ref.id==static_cast<uint32_t>(v.id)){ref.content=composition::musicalContent(v);return ref;}}
    if(ref.kind==K::event){for(const auto* plan:{&figureEvent,&leadEvent})if(plan->ready&&ref.id==static_cast<uint32_t>(plan->figure.id)){ref.content=composition::musicalContent(plan->figure);return ref;}}
    if(ref.kind==K::rhythm&&s.profile==composition::ProfileId::johnWilliams)for(const auto& rhythm:composition::williamsRhythms)
        if(ref.id==static_cast<uint32_t>(rhythm.rhythm)||ref.id==static_cast<uint32_t>(rhythm.bassId)){ref.content=composition::musicalContent(rhythm);return ref;}
    return composition::MaterialExperience::canonical(ref);
}
void developmentHeard(int output,const composition::MaterialUse& use)
{
    if(!cur||!cur->automaticDevelopment||continuingChase)return;
    auto occurrence=use.origin;
    if(use.material.kind==composition::MaterialKind::sequence){const int slot=output==OutBassLong||output==OutBassShort?0:output==OutArp?1:output==OutCounter?2:-1;
        if(slot>=0&&sequences[slot].source){const auto cycle=sequences[slot].source->cycle();if(cycle>musicaltime::Tick{})occurrence+=cycle*std::max<int64_t>(0,(nowTime-use.origin)/cycle);}}
    if(use.material.kind==composition::MaterialKind::layer&&layerUses[output].source){const auto cycle=layerUses[output].source->period;
        if(cycle>musicaltime::Tick{})occurrence+=cycle*std::max<int64_t>(0,(nowTime-use.origin)/cycle);}
    if(!composition::sameUse(experienceUse[output],use)||experienceOccurrence[output]!=occurrence){
        materialExperience.observe(developmentContent(use.material,*cur),kOutputLayer[output],occurrence,use.executionEpoch);
        experienceUse[output]=use;experienceOccurrence[output]=occurrence;
    }
    // A sequencer/pedal alone is not evidence that the harmony was played.
    if(output<=OutPadShort&&hasWendung()){
        composition::MaterialUse harmonic{{composition::MaterialKind::harmonicAnchor,static_cast<uint32_t>(W().id),0},wendungTime,W().id,observationEpoch};
        if(!composition::sameUse(harmonic,experienceHarmony)){
            harmonic.material.content=developmentHarmonyContent(W(),*cur);materialExperience.observe(harmonic.material,-1,wendungTime,observationEpoch);experienceHarmony=harmonic;}
    }
}
float developmentPreference(composition::MaterialKind kind,uint32_t id,uint64_t content,int role,const Settings& s)const
{return s.automaticDevelopment?materialExperience.preference({kind,id,content},role,s.policy.material):1.f;}
int developmentStock(int slot,int first,int second,long long phrase,const Settings& s)const
{
    if(!s.automaticDevelopment)return slot==0?SW().arp[hashInt(31u,phrase)%2]:SW().bass[hashInt(47u,phrase)%2];
    const auto kind=slot==0?composition::MaterialKind::stockArp:composition::MaterialKind::stockBass;
    const int role=slot==0?kArp:kBass;
    composition::MaterialHash key;key.add(s.seed);key.add(static_cast<int>(SW().id));key.add(phrase);key.add(first);key.add(second);
    auto& cache=materialExperience.stock[static_cast<size_t>(slot)];
    if(cache.key!=key.value){
        double best=1.e30;cache.selected=first;
        for(int candidate:{first,second}){
            const auto ref=composition::MaterialExperience::canonical({kind,static_cast<uint32_t>(candidate+1),0});
            const auto weight=materialExperience.preference(ref,role,s.policy.material);
            const auto rank=-std::log(composition::MaterialExperience::unit(s.seed,ref.content,phrase,static_cast<uint32_t>(kind)))/weight;
            if(rank<best){best=rank;cache.selected=candidate;}
        }
        cache.key=key.value;
    }
    return cache.selected;
}
int developmentPick(const Settings& s,long long position)const
{
    if(!s.automaticDevelopment)return pick(s,position);
    std::array<int,kMaxWendungen> nearby{};const int n=candidates(s,nearby.data(),static_cast<int>(nearby.size()));
    if(!n)return pick(s,position); // Same existing no-eligible-material handling.
    double best=1.e30;int selected=nearby[0];
    for(int i=0;i<n;++i){const auto& w=wendungAt(s.genre,nearby[i],s.profile);const auto content=developmentHarmonyContent(w,s);
        float weight=Generator::weight(w,s)*composition::harmonicPreference(s.profile,w.id)
            *developmentPreference(composition::MaterialKind::harmonicAnchor,static_cast<uint32_t>(w.id),content,-1,s);
        if(current>=0&&W().id==w.id)weight*=s.policy.material.continuityWeight;
        if(weight<=0)continue;
        // Equal harmony does not make different rhythmic/default-role recipes
        // equivalent. Conversely a mere alias ID must not buy another ticket.
        const auto recipe=developmentArrangementContent(w,s,content);
        const auto rank=-std::log(composition::MaterialExperience::unit(s.seed,recipe,position,911u))/weight;
        if(rank<best){best=rank;selected=nearby[i];}
    }
    return selected;
}
float movementRetention(const Settings& s,bool xyMovement=false)const
{
    const float usual=s.automaticDevelopment?s.policy.material.movementRetention:std::min(kKeepRatio,keepRatio(s));
    // Barry V11: release only a stationary single field during a real XY gesture.
    // No new material, change grid, or rule for complete multi-chord thoughts.
    if(!xyMovement||!s.automaticDevelopment||s.profile!=composition::ProfileId::johnBarry
        ||s.custom||s.customField||s.harmonyLock||locked.valid||!hasWendung()||W().n!=1)return usual;
    const float local=std::clamp((.5f-std::max(s.x,s.y))/.15f,0.f,1.f);
    return usual+(.8f-usual)*local;
}
int selectionRevision(const Settings& s)const
{return s.automaticDevelopment?-1-(s.seed&0x3fffffff):s.variation;}
public:
