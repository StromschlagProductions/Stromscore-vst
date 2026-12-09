// Included inside Generator. Uses existing interpretation, harmonic projection,
// immutable motif catalog and note ownership. No second performer or clock.
// An admitted join can change the heard articulation without a new MIDI key-on.
// Require the still sounding owner, not a merely selected or rejected source.
const composition::PerformanceReceipt& customHeardReceipt(int output)const
{
    const auto& role=realization[output];const auto& joined=role.lastAdmission;
    if(joined.result==composition::AttemptResult::claimContinued&&joined.at>=role.lastAttack.at
        &&joined.use.executionEpoch==observationEpoch)
        for(int i=0;i<numActive;++i)if(active[i].out==output&&active[i].note==joined.note
            &&composition::sameUse(active[i].material,joined.use))return joined;
    return role.lastAttack;
}
composition::CustomIdentity captureCustomIdentity(const Settings& settings)const
{
    using namespace composition;
    if(activeFavorite.valid()&&!musicalMorph.customRequest.relation){
        if(!running||observedOverflow)return {};
        for(const auto& role:realization){const auto& r=role.lastAttack;
            if(r.result==AttemptResult::physicalAttack&&r.style==activeFavorite.idea.profile&&r.use.executionEpoch==observationEpoch&&r.at>=favoriteEnteredAt)return activeFavorite;
        }return {};
    }
    CustomIdentity f;if(!hasWendung()||!running||observedOverflow)return f;
    Settings s=activeFavorite.valid()?customPlanningSettings(settings):settings;if(s.profile!=lastProfile)selectStyle(s,lastProfile);s.custom=current==kCustomWendung;
    f.idea.valid=true;f.idea.profile=lastProfile;f.idea.genre=genre;f.idea.custom=s.custom;
    f.idea.customContent=s.custom?customInterpretationContent(s):0;
    f.idea.harmony=W().id;f.idea.borrowed=s.custom&&style>=0?SW().id:W().id;
    // A CUSTOM point's address is not the source's performed musical context.
    // Keep the real artist intensity/register when recalling a derived snapshot.
    f.x=activeFavorite.valid()?s.x:curX;f.y=activeFavorite.valid()?s.y:curY;f.z=s.z;f.seed=sceneSeed;f.seedReference=s.seed;
    f.sourceSignature=customHarmonyReferenceHash(f.idea.profile,f.idea.borrowed);
    f.harmony.valid=true;f.harmony.custom=s.custom;f.harmony.profile=s.profile;f.harmony.source=W().id;
    f.harmony.customContent=f.idea.customContent;f.harmony.count=W().n;
    if(locked.valid)f.harmony.colourFamilies=locked.colourFamilies;
    if(musicalMorph.customHarmonicActive)for(int i=0;i<W().n;++i){const int family=musicalMorph.customRequest.harmony.slots[i].family;if(family>=0)f.harmony.colourFamilies[i]=static_cast<unsigned char>(family+1);}
    for(int i=0;i<W().n;++i){auto c=W().ch[i];c.type=coloredChordType(c.type,s.z,W().coloration);
        if(i==curChord&&c.root==curRoot)c.type=curType;
        f.harmony.chords[i]=c;}
    // A selector alone is not evidence. Unheard sources are deliberately not
    // pinned. They can develop within the original strategy, never from another favorite.
    f.idea.layers={};f.idea.sequences={};f.idea.group=0;
    f.idea.pad=f.idea.bass=f.idea.arp=0;
    for(int o=0;o<9;++o){const auto& r=customHeardReceipt(o);
        if((r.result!=AttemptResult::physicalAttack&&r.result!=AttemptResult::claimContinued)||r.style!=s.profile||r.use.executionEpoch!=observationEpoch||r.use.harmony!=W().id)continue;
        f.heard|=1u<<o;f.performed[o]=developmentContent(r.use.material,s);
        if(curChord>=0)f.heardChords|=1u<<curChord;
        const auto id=static_cast<int>(r.use.material.id);
        if(s.profile==ProfileId::johnBarry&&authoredRhythmCache.source&&(o==OutArp||o==OutBassLong||o==OutBassShort)){
            const auto& source=*authoredRhythmCache.source;const auto bar=musicaltime::sixteenth*meter.len;
            const auto local=r.at-bar*floorDiv(r.at.value,bar.value);
            const auto plan=barry::planBar(source,o!=OutArp,floorDiv((r.at-(source.staticHarmony?wendungTime:sceneTime)).value,bar.value));
            if(plan.at(local))f.rhythms[o]=source.id;
        }
        switch(r.use.material.kind){
            case MaterialKind::stockPad:f.idea.pad=id-1;break;
            case MaterialKind::stockBass:f.idea.bass=id-1;break;
            case MaterialKind::stockArp:f.idea.arp=id-1;break;
            case MaterialKind::layer:f.idea.layers[o]=id;f.idea.group=layerGroup;break;
            case MaterialKind::sequence:{const int slot=o==OutBassLong||o==OutBassShort?0:o==OutArp?1:o==OutCounter?2:-1;if(slot>=0)f.idea.sequences[slot]=id;break;}
            case MaterialKind::rhythm:f.rhythms[o]=id;break;
            case MaterialKind::event:if(o==OutTupfer||o==OutMelody){const auto* sources=o==OutMelody?s.policy.sequences.leads:s.policy.sequences.events;const int count=o==OutMelody?s.policy.sequences.leadCount:s.policy.sequences.eventCount;
                for(int n=0;n<count;++n)if(sources[n].id==id)f.events[o==OutMelody?1:0]=id;
                // Generated echoes have performed content, not a catalog source ID.
                // Their source/history relationship continues under the existing echo policy.
            }break;
            default:break;
        }
    }
    for(int o=OutPiano;o<kNumOutputs;++o){const auto& r=customHeardReceipt(o);
        if(r.result!=AttemptResult::physicalAttack||r.style!=s.profile||r.use.executionEpoch!=observationEpoch||r.use.harmony!=W().id||(r.use.material.kind!=MaterialKind::colour&&!(o==OutPiano&&r.use.material.kind==MaterialKind::stockPad)))continue;
        f.heard|=1u<<o;f.performed[o]=r.use.material;if(curChord>=0)f.heardChords|=1u<<curChord;
        const int id=static_cast<int>(r.use.material.id);
        if(o==OutPiano&&id>500000&&id<=500000+int(std::size(colours::pianoCells))){f.idea.piano=id-500000;
            const auto& cell=colours::pianoCells[f.idea.piano-1];
            // A heard projection retains its complete original source when recalled
            // with the palette disabled; technical channel/patch data is excluded.
            for(int source:cell.sources)if(source)for(int j=0;j<s.policy.layers.count;++j)if(s.policy.layers.figures[j].id==source){const int part=static_cast<int>(s.policy.layers.figures[j].part);if(part<kNumBaseOutputs)f.idea.layers[part]=source;}
        }else if(o!=OutPiano&&id>510000&&id<=510000+int(std::size(colours::brassScores)))f.idea.brass=id-510000;
    }
    // Long and short outputs describe one performer. Array order is not
    // chronology: an old short attack must not overwrite a newer held return.
    auto latestStyle=[&](int first,int second,MaterialKind kind){
        std::optional<musicaltime::Tick> last;int value=0;
        for(int o:{first,second}){const auto& r=customHeardReceipt(o);
            if((r.result!=AttemptResult::physicalAttack&&r.result!=AttemptResult::claimContinued)||r.style!=s.profile||r.use.executionEpoch!=observationEpoch||r.use.harmony!=W().id)continue;
            if(!last||r.at>=*last){last=r.at;value=r.use.material.kind==kind?static_cast<int>(r.use.material.id)-1:0;}
        }return value;
    };
    f.idea.pad=latestStyle(OutPadLong,OutPadShort,MaterialKind::stockPad);
    f.idea.bass=latestStyle(OutBassLong,OutBassShort,MaterialKind::stockBass);
    if(f.performed[OutPiano].kind==MaterialKind::stockPad)f.idea.pad=static_cast<int>(f.performed[OutPiano].id)-1;
    if(f.idea.pad>0)f.explicitStyles|=(customEmittedStyles[OutPadLong]|customEmittedStyles[OutPadShort])&1u;
    if(f.idea.bass>0)f.explicitStyles|=(customEmittedStyles[OutBassLong]|customEmittedStyles[OutBassShort])&2u;
    if(f.idea.arp>0)f.explicitStyles|=customEmittedStyles[OutArp]&4u;
    if(f.performed[OutArp].kind==MaterialKind::stockArp)f.explicitArpPulse=customEmittedArpPulse;
    for(int i=0;i<3;++i){const int output=i==0?OutCounter:i==1?OutMelody:OutTupfer;
        const auto& m=voice(output).motif.material(motifCatalog);
        if(!(f.heard&(1u<<output))||!m.complete)continue;
        if(i==0&&!s.motif||i==1&&!s.melodyMotif)continue;
        const auto kind=f.performed[output].kind;
        if(kind!=MaterialKind::motif&&kind!=MaterialKind::answer&&kind!=MaterialKind::hook&&kind!=MaterialKind::event)continue;
        // Both score and performed pop material retain their recorded timing.
        f.motifSwing[i]=voice(output).captureSwing;f.motifs[i]=m;f.motifs[i].origin-=s.key+12*s.octave[kOutputLayer[output]];
    }
    if(f.heard)f.id=customIdentityHash(f);
    return f;
}
static uint64_t customHarmonyReferenceHash(composition::ProfileId profile,WendungId id){
    Settings s;selectStyle(s,profile);const int index=wendungIndex(s.genre,id,profile);return index>=0?developmentHarmonyContent(wendungAt(s.genre,index,profile),s):0;
}
// Interpretation preference is not part of a captured harmonic source's validity.
// Compare the same complete chord/voicing/layer contract under either coloration;
// changed pitches, durations, held voices or components still invalidate it.
static bool customHarmonyReferenceMatches(composition::ProfileId profile,WendungId id,uint64_t signature){
    Settings s;selectStyle(s,profile);const int index=wendungIndex(s.genre,id,profile);if(index<0)return false;
    auto w=wendungAt(s.genre,index,profile);
    if(developmentHarmonyContent(w,s)==signature)return true;
    w.coloration=w.coloration==ChordColoration::flexible?ChordColoration::protectedColor:ChordColoration::flexible;
    return developmentHarmonyContent(w,s)==signature;
}
uint64_t customObservationSerial()const{
    composition::MaterialHash h;h.add(observationEpoch);
    for(int o=0;o<9;++o){h.add(realization[o].physicalAttacks);const auto& r=customHeardReceipt(o);
        h.add(static_cast<int>(r.use.material.kind));h.add(r.use.material.id);h.add(r.use.material.content);h.add(static_cast<int>(r.use.harmony));}
    for(int o=OutPiano;o<kNumOutputs;++o)if(realization[o].physicalAttacks){const auto& r=customHeardReceipt(o);
        h.add(5010+o);h.add(realization[o].physicalAttacks);h.add(static_cast<int>(r.use.material.kind));h.add(r.use.material.id);h.add(r.use.material.content);h.add(static_cast<int>(r.use.harmony));}

    for(const auto& v:voices){const auto& m=v.motif.material(motifCatalog);h.add(m.complete?m.identity:0);}
    h.add(activeFavorite.id);return h.value;
}
const composition::CustomIdentity& customMaterialInUse()const{return activeFavorite;}
std::array<int,kNumOutputs> customRoleClaims()const{std::array<int,kNumOutputs> result{};for(int i=0;i<numActive;++i)++result[active[i].out];return result;}
uint64_t customIdentityInUse()const{return activeFavorite.id;}
std::optional<musicaltime::Tick> customTransitionAt()const{return favoriteSwitchAt;}
Settings customPlanningSettings(Settings s)const{if(activeFavorite.valid())applyCustomMaterialSettings(s,activeFavorite);return s;}
private:
std::array<unsigned,kNumOutputs> customEmittedStyles{};musicaltime::Tick customEmittedArpPulse{};
composition::CustomIdentity activeFavorite;
musicaltime::Tick favoriteEnteredAt{};
std::optional<musicaltime::Tick> favoriteSwitchAt;
bool favoriteChanged=false,favoriteKeepHarmony=false,favoriteReconciling=false;
int favoriteEventBegin=0;
composition::MaterialHandover favoriteHandover;
std::array<composition::SequenceUse,3> favoritePreviousSequences{};
std::array<bool,3> favoriteSequenceCarry{};
void finishFavoriteHandover(int offset,EventList& out)
{
    if(!favoriteReconciling)return;
    // Only the destination's ordinary, capability-checked performer can acquire
    // a candidate. Unacquired old notes leave at this very event, not one block later.
    for(int i=0;i<numActive;)if(active[i].transitionCarry)removeActive(i,offset,out);else ++i;
    // Reconcile before allocating voices in an external finite-polyphony patch:
    // old releases at this event precede new attacks, never an intermediate
    // seven-note chord in a six-voice instrument. No reordering at other events.
    for(int i=favoriteEventBegin;i<out.size;++i)if(out.events[i].type==0&&!out.events[i].velocity){
        auto off=out.events[i];int j=i;
        while(j>favoriteEventBegin&&out.events[j-1].offset==off.offset
            &&(out.events[j-1].type!=0||out.events[j-1].velocity)){
            out.events[j]=out.events[j-1];--j;
        }out.events[j]=off;
    }
    favoriteReconciling=false;
    favoritePreviousSequences={};
    favoriteSequenceCarry={};
    favoritePreviousHarmony={};
}
static void applyCustomMaterialSettings(Settings& s,const composition::CustomIdentity& favorite){
        s.customField=true;s.favorite=favorite;
        s.seed=(favorite.seed+s.seed-favorite.seedReference+10000)%10000;
        selectStyle(s,favorite.idea.profile);s.x=favorite.x;s.y=favorite.y;
        if(s.padPattern==PadAuto&&(favorite.explicitStyles&1u))s.padPattern=favorite.idea.pad;
        if(s.bassPattern==BassAuto&&(favorite.explicitStyles&2u))s.bassPattern=favorite.idea.bass;
        if(s.arpFigure==ArpAuto&&(favorite.explicitStyles&4u))s.arpFigure=favorite.idea.arp;
        const bool userHarmony=s.custom;
        if(!userHarmony&&favorite.idea.custom){s.custom=true;
            for(int i=0;i<kMaxChords;++i)if(i<favorite.harmony.count){const auto& c=favorite.harmony.chords[i];s.customChords[i]={(c.root+s.key)%12,c.type,c.bars};}else s.customChords[i].bars=0;
        }
        if(!userHarmony){s.harmonyLock=true;s.lockedHarmony=favorite.harmony;
            if(s.custom){for(int i=0;i<s.lockedHarmony.count;++i){auto& c=s.lockedHarmony.chords[i];c.root=(c.root+s.key)%12;if(c.bass>=0)c.bass=(c.bass+s.key)%12;}s.lockedHarmony.customContent=customInterpretationContent(s);}
        }
}
static bool sameFavoriteHarmony(const composition::CustomIdentity& a,const composition::CustomIdentity& b)
{
    if(!a.valid()||!b.valid()||a.idea.profile!=b.idea.profile||a.harmony.source!=b.harmony.source
        ||a.harmony.count!=b.harmony.count||a.sourceSignature!=b.sourceSignature)return false;
    for(int i=0;i<b.harmony.count;++i){const auto& x=a.harmony.chords[i];const auto& y=b.harmony.chords[i];
        if(x.root!=y.root||x.type!=y.type||x.bass!=y.bass||!sameChordSpan(x,y))return false;}
    return true;
}
static bool sameFavoriteCarrier(int output,const composition::CustomIdentity& a,const composition::CustomIdentity& b)
{
    if(output==OutPadLong)return a.idea.pad==b.idea.pad&&a.idea.layers[output]==b.idea.layers[output]
        &&composition::sameMaterial(a.performed[output],b.performed[output]);
    return a.idea.bass==b.idea.bass&&a.idea.sequences[0]==b.idea.sequences[0]&&a.idea.layers[output]==b.idea.layers[output]
        &&composition::sameMaterial(a.performed[output],b.performed[output]);
}
std::array<bool,3> favoriteSequenceContinuations(const composition::CustomIdentity& desired,const Settings& input)const
{
    std::array<bool,3> result{};
    if(!previousSettings||!sameFavoriteHarmony(activeFavorite,desired))return result;
    auto target=input;applyCustomMaterialSettings(target,desired);const auto& old=*previousSettings;
    for(int slot=0;slot<3;++slot){const int output=slot==0?OutBassShort:slot==1?OutArp:OutCounter;
        const int layer=kOutputLayer[output],range=kOutputRange[output];
        result[slot]=sequences[slot].source&&desired.idea.sequences[slot]==sequences[slot].source->id
            &&sequenceEligible(output,target)&&old.key==target.key&&old.channel[output]==target.channel[output]
            &&old.octave[layer]==target.octave[layer]&&old.follow[layer]==target.follow[layer]
            &&old.rangeOn[range]==target.rangeOn[range]
            &&(!target.rangeOn[range]||(old.rangeLo[range]==target.rangeLo[range]&&old.rangeHi[range]==target.rangeHi[range]));
    }return result;
}
void resolveFavoriteInput(Settings& s,const Transport& t,EventList& out)
{
    s.customMorphHold=s.customField&&s.harmonyLock;
    if(s.customMorphHold&&musicalMorph.customHarmonicActive&&activeFavorite.valid()){
        // Freeze the heard idea through the EXISTING held-favorite document,
        // so project reload also retains the intermediate colour. No private
        // morph-only hold state or additional playback clock is required.
        const auto frozen=captureCustomIdentity(s);
        if(frozen.valid()){
            const auto original=W();auto target=s;applyCustomMaterialSettings(target,frozen);
            activeFavorite=frozen;locked=target.lockedHarmony;projectLockedHarmony(original,s.key);
            interpretation=frozen.idea;interpretationNeedsEntry=false;
            musicalMorph.customHarmonicActive=false;musicalMorph.customRequest={};
        }
    }
    s.customAddressX=s.x;s.customAddressY=s.y;
    const auto desired=s.customField&&(!s.customSelectionAvailable||s.harmonyLock)&&activeFavorite.valid()?activeFavorite:s.customField?s.favorite:composition::CustomIdentity{};
    const bool validTime=std::isfinite(t.ppq)&&std::abs(t.ppq)<=1.e9&&std::isfinite(t.bpm)&&t.bpm>0&&std::isfinite(t.sampleRate)&&t.sampleRate>0;
    const bool transportJump=validTime&&running&&std::abs(t.ppq-lastPpqEnd)>std::max(t.bpm/(t.sampleRate*60.),1.e-8);
    if(!validTime||transportJump){favoriteSwitchAt.reset();favoriteHandover={};}
    if(desired.id!=activeFavorite.id){
        const auto at=validTime?execution::floorTime(t.ppq):musicaltime::Tick{};
        if(validTime&&running&&!transportJump&&t.playing&&!favoriteSwitchAt){
            auto requested=at;if(musicaltime::toQuarters(requested)<t.ppq-1.e-12)requested+=musicaltime::Tick{1};
            favoriteSwitchAt=changeDeadline(requested,s);
            favoriteHandover={};favoriteHandover.requested=at;
            // Until the agreed handover the current accompaniment is still
            // valid, even if its present cell has not physically attacked yet.
            // The explicit cell/foreground rules below may retire it earlier.
            for(auto& role:favoriteHandover.roles)role.retireAt=*favoriteSwitchAt;
            // A new foreground thought/echo still needs its whole existing
            // window. No permission to start a late fragment merely to fill a gap.
            for(int output:{OutCounter,OutMelody,OutTupfer})favoriteHandover.roles[output].retireAt=at;
            // End entered cells at an available boundary within the user's
            // budget. Never make a long density/module window the global clock.
            if(previousSettings&&hasWendung()){
                const auto* saved=cur;cur=&*previousSettings;
                for(int output:{OutPadShort,OutBassShort,OutArp,OutCounter,OutMelody,OutTupfer,OutStich}){
                    const auto& heard=realization[output].lastAttack;auto unit=densityUse(output,at,*previousSettings,heard.use).unit;
                    // Finish only a cell actually entered in this execution.
                    // A planned future source must never delay the switch.
                    if(heard.use.executionEpoch==observationEpoch&&heard.at>=unit.begin&&unit.begin<at&&unit.end>at){
                        auto& role=favoriteHandover.roles[output];const auto period=unit.end-unit.begin;
                        role.completeCell=unit.end<=*favoriteSwitchAt;
                        // Do not silence all accompaniment at the FIRST cell
                        // ending when the user requested a later handover. Keep
                        // ordinary full cycles until the last fitting boundary.
                        role.retireAt=role.completeCell&&period>musicaltime::Tick{}
                            ?unit.end+period*((*favoriteSwitchAt-unit.end)/period):*favoriteSwitchAt;
                    }
                }
                cur=saved;
            }
            for(int i=0;i<3;++i){const auto& voiceState=voices[i];const int output=i==0?OutCounter:i==1?OutMelody:OutTupfer;
                if(voiceState.recurrence.started&&voiceState.recurrence.plan.active&&voiceState.recurrence.plan.end>at)
                    favoriteHandover.roles[output].retireAt=std::min(*favoriteSwitchAt,voiceState.recurrence.plan.end);}
            // If a whole melodic thought does not fit, prefer its already
            // sounding note's natural release and leave a breath. Do not start
            // another fragment of the old line just to fill the remaining time.
            // Independent GS sequencers retain their full rhythmic cell contract.
            for(int output:{OutCounter,OutMelody}){
                const auto& occurrence=voice(output).recurrence;
                if(output==OutCounter&&sequences[2].source)continue;
                if(favoriteHandover.roles[output].completeCell)continue;
                if(occurrence.started&&occurrence.plan.active&&occurrence.plan.end<=*favoriteSwitchAt)continue;
                auto end=at;for(int i=0;i<numActive;++i)if(active[i].out==output)end=std::max(end,active[i].endTime);
                if(end>at)favoriteHandover.roles[output].retireAt=std::min(*favoriteSwitchAt,end);
            }
            // Long harmonic carriers continue; they are reconciled against the
            // actual destination, not transposed or licensed by shared pitch class.
            favoriteHandover.roles[OutPadLong].retireAt=*favoriteSwitchAt;
            favoriteHandover.roles[OutBassLong].retireAt=*favoriteSwitchAt;

        }
        if(favoriteSwitchAt){
            // An unchanged independent carrier need not stop at an earlier
            // cell end: its very same clock/gate can pass into the destination.
            // A later contrary request may still cut it at the fixed deadline;
            // already played preparation is never retrospectively undone.
            const auto carry=favoriteSequenceContinuations(desired,s);
            for(int slot=0;slot<3;++slot)if(carry[slot])
                favoriteHandover.roles[slot==0?OutBassShort:slot==1?OutArp:OutCounter].retireAt=*favoriteSwitchAt;
        }
        if(!validTime||transportJump||!running||!t.playing||(favoriteSwitchAt&&at>=*favoriteSwitchAt)){
            // Existing ownership emits individual note-offs (including shared claims).
            // No CC reset and no generator reset or stale sounding-note bitmap.
            favoriteKeepHarmony=sameFavoriteHarmony(activeFavorite,desired);
            favoriteReconciling=validTime&&running&&t.playing&&!transportJump&&desired.valid();
            favoriteEventBegin=out.size;
            favoritePreviousSequences=(favoriteReconciling||favoriteKeepHarmony)?sequences:std::array<composition::SequenceUse,3>{};
            favoriteSequenceCarry=favoriteReconciling?favoriteSequenceContinuations(desired,s):std::array<bool,3>{};
            favoritePreviousHarmony=favoriteReconciling&&!favoriteKeepHarmony?heardHarmony:HeardHarmony{};
            if(favoriteReconciling&&!favoriteKeepHarmony){
                for(int i=0;i<numActive;){auto& a=active[i];
                    if(a.out==OutPadLong||a.out==OutBassLong){
                        a.transitionCarry=true;a.layerOwner=a.layerAnchor=a.pedalOwner=false;
                        a.endTime=at;a.timing=execution::Timing::nominal;++i;
                    }else removeActive(i,0,out);
                }
                independentPedal={};bassHandover={};
            }else if(favoriteKeepHarmony){
                // Preserve an identical harmonic foundation and its current chord
                // phase. Changed figures have completed their own cells above.
                for(int i=0;i<numActive;){const int output=active[i].out;
                    const bool pad=output==OutPadLong&&sameFavoriteCarrier(output,activeFavorite,desired);
                    const bool bass=output==OutBassLong&&sameFavoriteCarrier(output,activeFavorite,desired);
                    const int slot=output==OutBassShort?0:output==OutArp?1:output==OutCounter?2:-1;
                    const bool sequence=slot>=0&&favoriteSequenceCarry[slot]&&!active[i].layerOwner;
                    if(!pad&&!bass&&!sequence){if(active[i].pedalOwner)independentPedal={};removeActive(i,0,out);}else ++i;
                }
            }else allNotesOff(out,0);
            activeFavorite=desired;favoriteEnteredAt=at;favoriteSwitchAt.reset();favoriteHandover={};favoriteChanged=true;
        }
    }else {favoriteSwitchAt.reset();favoriteHandover={};}
    if(favoriteSwitchAt&&!activeFavorite.valid()&&previousSettings){
        // During entry from a normal style, finish the music actually playing;
        // do not run the requested favorite's artist at its new XY address first.
        selectStyle(s,previousSettings->profile);s.customField=false;s.favorite={};
        s.x=previousSettings->x;s.y=previousSettings->y;s.drive=false;
        s.custom=previousSettings->custom;std::copy(std::begin(previousSettings->customChords),std::end(previousSettings->customChords),std::begin(s.customChords));
        s.harmonyLock=previousSettings->harmonyLock;s.lockedHarmony=previousSettings->lockedHarmony;
    }
    if(activeFavorite.valid()){
        applyCustomMaterialSettings(s,activeFavorite);
        if(favoriteChanged&&!favoriteKeepHarmony)sceneSeed=s.seed;
    }
}
void enterFavorite(const Settings& s)
{
    musicalMorph={};musicalMorphPoint.reset();musicalMorphPending=false;
    const auto frozen=sequenceFreezeEnd;const auto last=sequenceLast;
    if(!favoriteKeepHarmony){current=-1;style=-1;phraseIndex=-1;locked={};}
    preparedTime.reset();
    resetLayers();sequences={};sequenceFreezeEnd={};figureEvent={};leadEvent={};figureEventSlot=leadEventSlot=-1;
    motifCatalog.clear();voices={};authoredRhythmCache={};arpPhrase={};bassPhrase={};bassPairStart.reset();
    if(!favoriteKeepHarmony){clearHarmonicEntries();resetVoicing();}
    if(!activeFavorite.valid()){interpretation={};return;}
    auto idea=activeFavorite.idea;
    idea.custom=s.custom;idea.customContent=s.custom?customInterpretationContent(s):0;
    if(s.custom){idea.borrowed=activeFavorite.idea.borrowed;idea.harmony=WendungId::custom;}
    if(s.padPattern!=PadAuto)idea.pad=s.padPattern;
    if(s.bassPattern!=BassAuto)idea.bass=s.bassPattern;
    if(s.arpFigure!=ArpAuto)idea.arp=s.arpFigure;
    if(favoriteKeepHarmony){interpretation=idea;interpretationNeedsEntry=false;}else useInterpretationAtStart(idea);
    if(favoriteKeepHarmony){
        for(int slot=0;slot<3;++slot)if(favoriteSequenceCarry[slot]){
            sequences[slot]=favoritePreviousSequences[slot];sequences[slot].revision=selectionRevision(s);
            sequenceFreezeEnd[slot]=frozen[slot];sequenceLast[slot]=last[slot];
        }
    }
    if(favoriteReconciling&&!favoriteKeepHarmony)restartAt=favoriteEnteredAt;
}
void seedFavoriteMotifs(const Settings& s,musicaltime::Tick at)
{
    if(!activeFavorite.valid())return;
    for(int i=0;i<3;++i){const int output=i==0?OutCounter:i==1?OutMelody:OutTupfer;
        if(voice(output).motif.material(motifCatalog).complete)continue;
        auto m=activeFavorite.motifs[i];if(!m.complete)continue;
        m.origin+=s.key+12*s.octave[kOutputLayer[output]];
        const auto ref=motifCatalog.publish(m);if(ref.value<0)continue;
        voice(output).captureSwing=activeFavorite.motifSwing[i];
        voice(output).motif.adopt({ref,std::max<int64_t>(0,phraseOf(at)),at},motifCatalog);
    }
}
public:
