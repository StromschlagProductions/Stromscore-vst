// Included inside Generator. Uses existing interpretation, harmonic projection,
// immutable motif catalog and note ownership. No second performer or clock.
composition::CustomIdentity captureCustomIdentity(const Settings& settings)const
{
    using namespace composition;
    if(activeFavorite.valid())return activeFavorite;
    CustomIdentity f;if(!hasWendung()||!running||observedOverflow)return f;
    Settings s=settings;
    // captureInterpretation only observes selectors; it does not change plans.
    f.idea=const_cast<Generator*>(this)->captureInterpretation(s);
    f.x=curX;f.y=curY;f.z=s.z;f.seed=sceneSeed;
    f.harmony.valid=true;f.harmony.custom=s.custom;f.harmony.profile=s.profile;f.harmony.source=W().id;
    f.harmony.customContent=f.idea.customContent;f.harmony.count=W().n;
    for(int i=0;i<W().n;++i){auto c=W().ch[i];c.type=coloredChordType(c.type,s.z,W().coloration);
        if(i==curChord&&c.root==curRoot)c.type=curType;
        f.harmony.chords[i]=c;}
    // A selector alone is not evidence. Unheard sources are deliberately not
    // pinned. They can develop within the original strategy, never from another favorite.
    f.idea.layers={};f.idea.sequences={};f.idea.group=0;
    f.idea.pad=f.idea.bass=f.idea.arp=0;
    for(int o=0;o<9;++o){const auto& r=realization[o].lastAttack;
        if(r.result!=AttemptResult::physicalAttack||r.style!=s.profile||r.use.executionEpoch!=observationEpoch||r.use.harmony!=W().id)continue;
        f.heard|=1u<<o;f.performed[o]=r.use.material;
        if(curChord>=0)f.heardChords|=1u<<curChord;
        const auto id=static_cast<int>(r.use.material.id);
        switch(r.use.material.kind){
            case MaterialKind::stockPad:f.idea.pad=id-1;break;
            case MaterialKind::stockBass:f.idea.bass=id-1;break;
            case MaterialKind::stockArp:f.idea.arp=id-1;break;
            case MaterialKind::layer:f.idea.layers[o]=id;f.idea.group=layerGroup;break;
            case MaterialKind::sequence:{const int slot=o==OutBassLong||o==OutBassShort?0:o==OutArp?1:o==OutCounter?2:-1;if(slot>=0)f.idea.sequences[slot]=id;break;}
            case MaterialKind::rhythm:f.rhythms[o]=id;break;
            case MaterialKind::event:if(o==OutTupfer||o==OutMelody)f.events[o==OutMelody?1:0]=id;break;
            default:break;
        }
    }
    for(int i=0;i<3;++i){const int output=i==0?OutCounter:i==1?OutMelody:OutTupfer;
        const auto& m=voice(output).motif.material(motifCatalog);
        if(!(f.heard&(1u<<output))||!m.complete)continue;
        // Both score and performed pop material retain their recorded timing.
        f.motifs[i]=m;f.motifs[i].origin-=s.key+12*s.octave[kOutputLayer[output]];
    }
    if(f.heard)f.id=customIdentityHash(f);
    return f;
}
uint64_t customObservationSerial()const{
    uint64_t n=observationEpoch;for(const auto& r:realization)n+=r.physicalAttacks;
    for(const auto& v:voices){const auto& m=v.motif.material(motifCatalog);if(m.complete)n^=m.identity;}
    return n;
}
const composition::CustomIdentity& customMaterialInUse()const{return activeFavorite;}
std::array<int,9> customRoleClaims()const{std::array<int,9> result{};for(int i=0;i<numActive;++i)++result[active[i].out];return result;}
uint64_t customIdentityInUse()const{return activeFavorite.id;}
std::optional<musicaltime::Tick> customTransitionAt()const{return favoriteSwitchAt;}
private:
composition::CustomIdentity activeFavorite;
std::optional<musicaltime::Tick> favoriteSwitchAt;
bool favoriteChanged=false;
void resolveFavoriteInput(Settings& s,const Transport& t,EventList& out)
{
    const auto desired=s.customField&&s.harmonyLock&&activeFavorite.valid()?activeFavorite:s.customField?s.favorite:composition::CustomIdentity{};
    if(running&&std::abs(t.ppq-lastPpqEnd)>std::max(t.bpm/(t.sampleRate*60.),1.e-8))favoriteSwitchAt.reset();
    if(desired.id!=activeFavorite.id){
        const auto at=execution::floorTime(t.ppq);
        const auto bar=musicaltime::quarter*4*s.meterNum/s.meterDen;
        if(running&&t.playing&&!favoriteSwitchAt){
            auto end=at;
            // Finish already sounding foreground gates and whole source cells.
            for(int i=0;i<numActive;++i)if(active[i].out==OutCounter||active[i].out==OutMelody)end=std::max(end,active[i].endTime);
            for(const auto& u:sequences)if(u.source&&u.source->period>musicaltime::Tick{}){
                const auto cycle=(at-u.origin)/u.source->period;end=std::max(end,u.origin+(cycle+1)*u.source->period);}
            favoriteSwitchAt=bar*(floorDiv(end.value,bar.value)+1);
        }
        if(!running||!t.playing||(favoriteSwitchAt&&at>=*favoriteSwitchAt)){
            // Existing ownership emits individual note-offs (including shared claims).
            // No CC reset and no generator reset or stale sounding-note bitmap.
            allNotesOff(out,0);activeFavorite=desired;favoriteSwitchAt.reset();favoriteChanged=true;
        }
    }else favoriteSwitchAt.reset();
    if(activeFavorite.valid()){
        s.customField=true;s.favorite=activeFavorite;
        selectStyle(s,activeFavorite.idea.profile);s.x=activeFavorite.x;s.y=activeFavorite.y;
        const bool userHarmony=s.custom;
        if(!userHarmony&&activeFavorite.idea.custom){s.custom=true;
            for(int i=0;i<kMaxChords;++i)if(i<activeFavorite.harmony.count){const auto& c=activeFavorite.harmony.chords[i];s.customChords[i]={(c.root+s.key)%12,c.type,c.bars};}else s.customChords[i].bars=0;
        }
        if(!userHarmony){s.harmonyLock=true;s.lockedHarmony=activeFavorite.harmony;
            if(s.custom){for(int i=0;i<s.lockedHarmony.count;++i){auto& c=s.lockedHarmony.chords[i];c.root=(c.root+s.key)%12;if(c.bass>=0)c.bass=(c.bass+s.key)%12;}s.lockedHarmony.customContent=customInterpretationContent(s);}
        }
    }
}
void enterFavorite(const Settings& s)
{
    current=-1;style=-1;phraseIndex=-1;preparedTime.reset();locked={};
    resetLayers();sequences={};sequenceFreezeEnd={};figureEvent={};leadEvent={};figureEventSlot=leadEventSlot=-1;
    motifCatalog.clear();voices={};authoredRhythmCache={};arpPhrase={};bassPhrase={};bassPairStart.reset();
    clearHarmonicEntries();resetVoicing();
    if(!activeFavorite.valid()){interpretation={};return;}
    auto idea=activeFavorite.idea;
    idea.custom=s.custom;idea.customContent=s.custom?customInterpretationContent(s):0;
    if(s.custom){idea.borrowed=activeFavorite.idea.borrowed;idea.harmony=WendungId::custom;}
    if(s.padPattern!=PadAuto)idea.pad=s.padPattern;
    if(s.bassPattern!=BassAuto)idea.bass=s.bassPattern;
    if(s.arpFigure!=ArpAuto)idea.arp=s.arpFigure;
    useInterpretationAtStart(idea);
}
void seedFavoriteMotifs(const Settings& s,musicaltime::Tick at)
{
    if(!activeFavorite.valid())return;
    for(int i=0;i<3;++i){const int output=i==0?OutCounter:i==1?OutMelody:OutTupfer;
        if(voice(output).motif.material(motifCatalog).complete)continue;
        auto m=activeFavorite.motifs[i];if(!m.complete)continue;
        m.origin+=s.key+12*s.octave[kOutputLayer[output]];
        const auto ref=motifCatalog.publish(m);if(ref.value<0)continue;
        voice(output).motif.adopt({ref,std::max<int64_t>(0,phraseOf(at)),at},motifCatalog);
    }
}
public:
