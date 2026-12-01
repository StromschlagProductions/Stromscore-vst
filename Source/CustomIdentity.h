#pragma once
#include "Interpretation.h"
#include "HarmonyLock.h"

namespace stromscore::composition {
// Portable musical material. No generator state, phase, local catalog index,
// MIDI routing, user range, name or XY address belongs to this value.
struct CustomIdentity {
    static constexpr int formatVersion=1;
    uint64_t id=0;
    Interpretation idea;
    LockedHarmony harmony;
    float x=.5f,y=.5f,z=0;
    int seed=1;
    unsigned heard=0,heardChords=0;
    std::array<MaterialReference,9> performed{};
    std::array<RememberedMotif,3> motifs{}; // Origins relative to tonic and user octave.
    std::array<int,9> rhythms{};
    std::array<int,2> events{};
    bool valid()const{return id&&idea.valid&&heard&&validLockedHarmony(harmony);}
};
inline uint64_t customIdentityHash(const CustomIdentity& f)
{
    MaterialHash h;h.add(static_cast<int>(f.idea.profile));h.add(f.idea.custom);h.add(static_cast<int>(f.idea.harmony));
    for(int i=0;i<f.harmony.count;++i){const auto& c=f.harmony.chords[i];h.add(c.root);h.add(c.type);h.add(c.bars);h.add(c.bass);}
    h.add(f.idea.pad);h.add(f.idea.bass);h.add(f.idea.arp);h.add(f.idea.group);
    for(int id:f.idea.layers)h.add(id);for(int id:f.idea.sequences)h.add(id);
    for(auto m:f.performed){h.add(static_cast<int>(m.kind));h.add(m.id);h.add(m.content);}
    for(auto m:f.motifs)h.add(m.complete?m.identity:0);
    for(int id:f.rhythms)h.add(id);for(int id:f.events)h.add(id);
    return h.value?h.value:1;
}
struct CustomHistory {
    static constexpr int capacity=12;
    std::array<CustomIdentity,capacity> ideas{};
    int count=0;
    void add(const CustomIdentity& value){
        if(!value.valid())return;
        if(count&&ideas[0].id==value.id){const auto heard=ideas[0].heardChords;ideas[0]=value;ideas[0].heardChords|=heard;return;}
        for(int i=std::min(count,capacity-1);i>0;--i)ideas[i]=ideas[i-1];
        ideas[0]=value;count=std::min(count+1,capacity);
    }
};
static_assert(std::is_trivially_copyable<CustomIdentity>::value);
}
