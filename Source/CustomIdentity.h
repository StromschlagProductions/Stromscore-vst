#pragma once
#include <algorithm>

namespace stromscore {
// Display/gesture conversion only. The stored/automated value stays 0..1;
// neither the normal Z axis nor the musical extra-tension model is remapped.
inline float customUnrestDisplay(float value){return 80.f+20.f*std::clamp(value,0.f,1.f);}
inline float customUnrestValue(float display){return std::clamp((display-80.f)/20.f,0.f,1.f);}
inline constexpr float customUnrestWheelScale=5.f;
}
#include "Interpretation.h"
#include "HarmonyLock.h"
#include <cstring>

namespace stromscore::composition {
// Portable musical material. No generator state, phase, local catalog index,
// MIDI routing, user range, name or XY address belongs to this value.
struct CustomIdentity {
    static constexpr int formatVersion=1;
    uint64_t id=0,sourceSignature=0;
    Interpretation idea;
    LockedHarmony harmony;
    float x=.5f,y=.5f,z=0;
    int seed=1,seedReference=1;
    unsigned heard=0,heardChords=0;
    std::array<MaterialReference,kNumOutputs> performed{};
    std::array<RememberedMotif,3> motifs{}; // Origins relative to tonic and user octave.
    std::array<float,3> motifSwing{};
    unsigned explicitStyles=0;
    musicaltime::Tick explicitArpPulse{};
    std::array<int,9> rhythms{};
    std::array<int,2> events{};
    bool valid()const{return id&&idea.valid&&heard&&harmony.valid;}
};
inline uint64_t customFamilyHash(const CustomIdentity& f)
{
    MaterialHash h;h.add(f.sourceSignature);h.add(static_cast<int>(f.idea.profile));h.add(f.idea.custom);h.add(static_cast<int>(f.idea.harmony));
    for(int i=0;i<f.harmony.count;++i){const auto& c=f.harmony.chords[i];h.add(c.root);h.add(c.type);h.add(c.bars);h.add(c.bass);if(c.barDivisor!=1){h.add(-1900);h.add(c.barDivisor);}}
    // Existing identities retain their hashes when no derived-colour proof exists.
    for(int i=0;i<f.harmony.count;++i)if(const auto family=f.harmony.colourFamilies[i]){h.add(0x434f4c52);h.add(i);
        // Persisted identities refer to stable family names, never array order.
        if(family<=std::size(morphing::families))for(const char* c=morphing::families[family-1].id;*c;++c)h.add(static_cast<unsigned char>(*c));else h.add(family);
    }
    h.add(f.idea.pad);h.add(f.idea.bass);h.add(f.idea.arp);h.add(f.idea.group);
    for(int id:f.idea.layers)h.add(id);for(int id:f.idea.sequences)h.add(id);
    for(int o=0;o<kNumBaseOutputs;++o){const auto& m=f.performed[o];h.add(static_cast<int>(m.kind));h.add(m.id);h.add(m.content);}
    if(f.idea.piano||f.idea.brass){h.add(0x4f435031);h.add(f.idea.piano);h.add(f.idea.brass);}
    for(int o=kNumBaseOutputs;o<kNumOutputs;++o)if(f.performed[o].known()){const auto& m=f.performed[o];h.add(0x4f430000+o);h.add(m.id);h.add(m.content);}
    for(int i=0;i<3;++i){const auto& m=f.motifs[i];h.add(m.complete?m.identity:0);if(m.complete&&m.performedTiming)h.add(static_cast<int64_t>(std::lround(f.motifSwing[i]*1000000)));}
    h.add(f.explicitStyles);h.add(f.explicitArpPulse.value);
    for(int id:f.rhythms)h.add(id);for(int id:f.events)h.add(id);
    return h.value?h.value:1;
}
// A favorite also owns its musical source context. Different source intensity,
// register or recorded accent patterns must not alias merely because the same
// harmonic/figure family was heard. Point names/addresses remain separate.
inline uint64_t customIdentityHash(const CustomIdentity& f){
    MaterialHash h;h.add(customFamilyHash(f));
    for(float coordinate:{f.x,f.y}){uint32_t bits=0;std::memcpy(&bits,&coordinate,sizeof(bits));h.add(bits);}
    h.add(f.seed);h.add(f.seedReference);
    for(const auto& m:f.motifs)if(m.complete){h.add(m.origin);h.add(m.legatoAtCapture);h.add(m.performedTiming);for(int i=0;i<m.count;++i)h.add(m.notes[i].velocity);}
    return h.value?h.value:1;
}
struct CustomHistory {
    static constexpr int capacity=12;
    std::array<CustomIdentity,capacity> ideas{};
    int count=0;
    void add(const CustomIdentity& value){
        if(!value.valid())return;
        if(count&&customFamilyHash(ideas[0])==customFamilyHash(value)){const auto heard=ideas[0].heardChords;ideas[0]=value;ideas[0].heardChords|=heard;return;}
        for(int i=std::min(count,capacity-1);i>0;--i)ideas[i]=ideas[i-1];
        ideas[0]=value;count=std::min(count+1,capacity);
    }
};
static_assert(std::is_trivially_copyable<CustomIdentity>::value);
}
