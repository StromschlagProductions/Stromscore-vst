#pragma once
inline juce::ValueTree harmonyLockState(const stromscore::LockedHarmony& material)
{
    juce::ValueTree state("HARMONY_LOCK");if(!material.valid)return state;
    state.setProperty("profile",static_cast<int>(material.profile),nullptr);state.setProperty("source",static_cast<int>(material.source),nullptr);
    state.setProperty("custom",material.custom,nullptr);state.setProperty("customContent",juce::String::toHexString(static_cast<juce::int64>(material.customContent)),nullptr);
    for(int i=0;i<material.count;++i){const auto& c=material.chords[static_cast<size_t>(i)];juce::ValueTree slot("CHORD");
        slot.setProperty("root",c.root,nullptr);slot.setProperty("type",c.type,nullptr);slot.setProperty("bars",c.bars,nullptr);slot.setProperty("bass",c.bass,nullptr);if(c.barDivisor!=1)slot.setProperty("barDivisor",c.barDivisor,nullptr);if(material.colourFamilies[i])slot.setProperty("colourFamily",juce::String(stromscore::composition::morphing::families[material.colourFamilies[i]-1].id),nullptr);state.addChild(slot,-1,nullptr);}
    return state;
}
inline stromscore::LockedHarmony harmonyLockFromState(const juce::ValueTree& state)
{
    using namespace stromscore;LockedHarmony result;if(!state.hasType("HARMONY_LOCK"))return result;
    result.profile=static_cast<composition::ProfileId>(static_cast<int>(state.getProperty("profile",-1)));
    result.source=static_cast<WendungId>(static_cast<int>(state.getProperty("source",-1)));result.custom=static_cast<bool>(state.getProperty("custom",false));
    result.customContent=static_cast<uint64_t>(state.getProperty("customContent").toString().getHexValue64());result.count=state.getNumChildren();
    if(result.count<1||result.count>kCatalogChordSlots)return {};
    for(int i=0;i<result.count;++i){const auto slot=state.getChild(i);if(!slot.hasType("CHORD"))return {};
        result.chords[static_cast<size_t>(i)]={static_cast<int>(slot.getProperty("root",-1)),static_cast<int>(slot.getProperty("type",-1)),static_cast<int>(slot.getProperty("bars",0)),static_cast<int>(slot.getProperty("bass",-2)),static_cast<int>(slot.getProperty("barDivisor",1))};}
    for(int i=0;i<result.count;++i)if(state.getChild(i).hasProperty("colourFamily")){
        const auto id=state.getChild(i).getProperty("colourFamily").toString();
        for(size_t n=0;n<std::size(composition::morphing::families);++n)if(id==composition::morphing::families[n].id)result.colourFamilies[i]=static_cast<unsigned char>(n+1);
        if(!result.colourFamilies[i])return {};
    }
    result.valid=true;if(!validLockedHarmony(result))return {};
    Settings context;selectStyle(context,result.profile);
    if(result.custom?result.source!=WendungId::custom:wendungIndex(context.genre,result.source,result.profile)<0)return {};
    if(!result.custom){const auto& original=wendungAt(context.genre,wendungIndex(context.genre,result.source,result.profile),result.profile);
        if(original.n!=result.count)return {};
        for(int i=0;i<result.count;++i){const auto& a=original.ch[i];const auto& b=result.chords[static_cast<size_t>(i)];
            if(a.root!=b.root||!sameChordSpan(a,b)||a.bass!=b.bass)return {};
            bool supported=false;for(float z:{0.f,.5f,1.f})supported|=coloredChordType(a.type,z,original.coloration)==b.type;
            supported|=composition::morphing::snapshotType(result.profile,context.genre,result.source,i,b.type);
            if(const auto* source=findHarmonyTemplate(result.source))supported|=preparedColourType(*source,i,b.type);
            if(!supported&&result.colourFamilies[i]){
                const auto& family=composition::morphing::families[result.colourFamilies[i]-1];
                // A portable derived snapshot must connect to an already valid
                // source colour. This never licenses changed roots/bass/durations.
                for(int n=0;n<family.colourCount;++n){const int type=family.colours[n];
                    for(float z:{0.f,.5f,1.f})supported|=coloredChordType(a.type,z,original.coloration)==type;
                    supported|=composition::morphing::snapshotType(result.profile,context.genre,result.source,i,type);}
            }
            if(!supported)return {};
        }
    }
    return result;
}
