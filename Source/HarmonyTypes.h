#pragma once
#include "WendungId.h"
#include "HarmonyLimits.generated.h"
#include "ChordTypes.generated.h"
#include "ModalContext.h"
#include "MusicalTime.h"
#include <array>
namespace stromscore
{
// User chord-editor limit; validated catalog slot capacity is derived from data.
inline constexpr int kMaxChords=8;
// Exact rational source-bar span. Runtime positions/durations remain 960-PPQ Tick.
// A denominator of two represents half bars without tempo or meter changes.
struct Chord {int root;int type;int bars;int bass=-1;int barDivisor=1;};
inline constexpr musicaltime::Tick chordDuration(const Chord& c,musicaltime::Tick bar)
{return c.barDivisor==1?bar*c.bars:bar*c.bars/c.barDivisor;}
inline constexpr bool sameChordSpan(const Chord& a,const Chord& b)
{return static_cast<int64_t>(a.bars)*b.barDivisor==static_cast<int64_t>(b.bars)*a.barDivisor;}
enum class ChordColoration { flexible, protectedColor };
// Only the flexible strategy changes the authored chord vocabulary.
inline constexpr int coloredChordType(int type,float unrest,ChordColoration strategy)
{
    if(strategy==ChordColoration::protectedColor)return type;
    if(unrest>=.75f&&(type==Min||type==MinMaj7))return MinMaj9;
    if(unrest>=.45f){if(type==Min)return MinMaj7;if(type==Maj)return Maj7;}
    return type;
}
struct TemplateTonality {int center;composition::Mode mode;};
// Authored pitches relative to the template tonic. Empty = generative voicing.
// A whole-voicing octave displacement is allowed; individual pitch-class snapping is not.
struct HarmonyVoicing
{
    int count=0;std::array<int,6> notes{};
    int heldCount=0;std::array<int,6> held{};
    int bass=0; // tonic-relative starting register, still chord-bound
};
struct HarmonicColourFrame {
    std::array<int,kCatalogChordSlots> types{};
    std::array<HarmonyVoicing,kCatalogChordSlots> voicings{};
};
// Explicit, immutable interpretations of one complete harmonic object.
struct HarmonicColours {float mildAt=0,strongAt=1;uint64_t fingerprint=0;std::array<HarmonicColourFrame,2> frames{};};
struct HarmonyTemplate
{
    WendungId id;const char* name;float x,y,z;int count;
    std::array<Chord,kCatalogChordSlots> chords;
    TemplateTonality tonality;unsigned genres;const char* sourceRef;
    ChordColoration coloration=ChordColoration::flexible;
    std::array<HarmonyVoicing,kCatalogChordSlots> voicings{};
    unsigned collection=0;int colours=-1;
};
}
