#pragma once
#include "HarmonyRuntime.h"
#include "MusicalTransitions.generated.h"
namespace stromscore {
// Catalog roots are tonic-relative; custom roots remain absolute, like CustomChord.
// This is harmonic material, never sounding notes, voices or transport state.
// IDs retain the authored component/binding strategies in the shared catalog.
struct LockedHarmony {
    bool valid=false,custom=false;
    composition::ProfileId profile=composition::ProfileId::neutral;
    WendungId source=WendungId::invalid;
    uint64_t customContent=0;
    // Optional provenance of a prepared shared colour family (index + 1).
    std::array<unsigned char,kCatalogChordSlots> colourFamilies{};
    int count=0;
    std::array<Chord,kCatalogChordSlots> chords{};
};
inline bool validLockedHarmony(const LockedHarmony& material)
{
    if(!material.valid||!composition::findProfile(material.profile)||material.count<1||material.count>kCatalogChordSlots)return false;
    musicaltime::Tick duration{};
    for(int i=0;i<material.count;++i){const auto& c=material.chords[static_cast<size_t>(i)];
        if(c.root<0||c.root>11||c.type<0||c.type>=kNumChordTypes||c.bars<1||c.bars>4096||c.bass< -1||c.bass>11||(c.barDivisor!=1&&c.barDivisor!=2)||(c.barDivisor==2&&c.bars%2==0)||(material.custom&&c.barDivisor!=1))return false;
        const auto family=material.colourFamilies[i];
        if(family){if(family>std::size(composition::morphing::families))return false;
            const auto& f=composition::morphing::families[family-1];bool found=false;
            if(f.operation!=composition::morphing::Operation::colourVoice)return false;
            for(int j=0;j<f.colourCount;++j)found|=f.colours[j]==c.type;if(!found)return false;}
        duration+=chordDuration(c,4*musicaltime::quarter);
    }
    return duration>musicaltime::Tick{}&&duration<=4096*4*musicaltime::quarter;
}
}
