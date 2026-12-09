#pragma once
// Message-thread serialization only. The audio thread receives a bounded value.
inline juce::ValueTree interpretationState(const stromscore::composition::Interpretation& idea)
{
    juce::ValueTree tree("INTERPRETATION");if(!idea.valid)return tree;
    auto put=[&](const char* name,int value){tree.setProperty(name,value,nullptr);};
    tree.setProperty("customContent",juce::String::toHexString(static_cast<juce::int64>(idea.customContent)),nullptr);
    put("version",1);put("profile",static_cast<int>(idea.profile));put("genre",idea.genre);put("custom",idea.custom);
    put("harmony",static_cast<int>(idea.harmony));put("borrowed",static_cast<int>(idea.borrowed));
    put("pad",idea.pad);put("bass",idea.bass);put("arp",idea.arp);put("group",idea.group);
    put("piano",idea.piano);put("brass",idea.brass);
    for(int i=0;i<9;++i)tree.setProperty("layer"+juce::String(i),idea.layers[i],nullptr);
    for(int i=0;i<3;++i)tree.setProperty("sequence"+juce::String(i),idea.sequences[i],nullptr);
    return tree;
}
inline stromscore::composition::Interpretation interpretationFromState(const juce::ValueTree& tree)
{
    stromscore::composition::Interpretation idea;
    if(static_cast<int>(tree.getProperty("version",0))!=1)return idea;
    auto get=[&](const char* name){return static_cast<int>(tree.getProperty(name,-1));};
    idea.customContent=static_cast<uint64_t>(tree.getProperty("customContent","0").toString().getHexValue64());
    idea.valid=true;idea.profile=static_cast<stromscore::composition::ProfileId>(get("profile"));idea.genre=get("genre");idea.custom=get("custom")==1;
    idea.harmony=static_cast<stromscore::WendungId>(get("harmony"));idea.borrowed=static_cast<stromscore::WendungId>(get("borrowed"));
    idea.pad=get("pad");idea.bass=get("bass");idea.arp=get("arp");idea.group=get("group");
    idea.piano=static_cast<int>(tree.getProperty("piano",0));idea.brass=static_cast<int>(tree.getProperty("brass",0));
    for(int i=0;i<9;++i)idea.layers[i]=static_cast<int>(tree.getProperty("layer"+juce::String(i),0));
    for(int i=0;i<3;++i)idea.sequences[i]=static_cast<int>(tree.getProperty("sequence"+juce::String(i),0));
    return idea; // Full catalog/constraint admission is performed by Generator.
}
