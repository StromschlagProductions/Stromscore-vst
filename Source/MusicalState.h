#include "OutputLayout.h"
#pragma once
#include "HarmonyTypes.h"
#include "CompositionCore.h"
#include "PedalPlan.h"
#include "MusicalTransition.h"
#include "ProfileIdentity.generated.h"
#include "LayerPlan.h"
#include "FigureEvent.h"
#include "BassPhrase.h"
#include "ArpeggioPhrase.h"
#include <type_traits>

namespace stromscore::composition {
// Description, not another plan, clock, note owner or persistent favorite format.
enum class MaterialKind : uint8_t { none,stockPad,stockBass,stockArp,accent,freeLine,hook,
    rhythm,layer,sequence,event,motif,pedal,harmonicAnchor,answer,colour };
struct MaterialReference {
    MaterialKind kind=MaterialKind::none;
    uint32_t id=0;
    uint64_t content=0; // Relative pitches, rhythm and duration; never velocity/RNG/phase.
    bool known()const{return kind!=MaterialKind::none;}
};
inline bool sameMaterial(MaterialReference a,MaterialReference b)
{return a.kind==b.kind&&(a.content&&b.content?a.content==b.content:a.id==b.id&&a.content==b.content);}
struct MaterialUse {
    MaterialReference material;
    Tick origin{};WendungId harmony=WendungId::invalid;
    uint64_t executionEpoch=0; // Disambiguates restart/seek evidence, NOT musical identity.
};
inline bool sameUse(const MaterialUse& a,const MaterialUse& b)
{return a.material.kind==b.material.kind&&a.material.id==b.material.id&&(!a.material.content||!b.material.content||a.material.content==b.material.content)
    &&a.origin==b.origin&&a.harmony==b.harmony&&a.executionEpoch==b.executionEpoch;}
struct MaterialHash {
    uint64_t value=1469598103934665603ull;
    void add(int64_t n){value^=static_cast<uint64_t>(n);value*=1099511628211ull;}
};
inline uint64_t musicalContent(const SequenceSource& s)
{
    MaterialHash h;h.add(s.tones);h.add(s.count);h.add(s.period.value);
    for(int i=0;i<s.tones;++i){h.add(s.pitches[i]-s.pitches[0]);h.add(s.functions[i]);}
    for(int i=0;i<s.count;++i){h.add(s.attacks[i].at.value);h.add(s.attacks[i].duration.value);}
    h.add(s.mutationStep);h.add(s.mutationAfter);h.add(s.mutationInterval);h.add(s.freezeAfter);h.add(s.freezeCycles);
    h.add(s.gateBreathing);h.add(s.chordBound);h.add(s.major);h.add(s.dorian);
    return h.value;
}
struct RoleMaterial {
    MaterialReference foundation,establishedMotif,rhythm;
    unsigned companions=0;
};
struct MusicalIdentity {
    ProfileId style=ProfileId::neutral;
    bool popStrategy=false,customHarmony=false;
    bool layerStrategy=false,sequenceStrategy=false;
    MotifRecurrencePolicy scoreDevelopment,popHookDevelopment;
    ModalContext tonalContext;
    WendungId harmony=WendungId::invalid;
    uint64_t harmonicContent=0; // Authored chord colors, basses, durations and binding intent.
    ChordColoration coloration=ChordColoration::flexible;
    int chordCount=0;
    std::array<Chord,kCatalogChordSlots> chords{};
    std::array<unsigned,kCatalogChordSlots> boundTones{};
    bool hasLayerBinding=false;
    HarmonicLayerBinding layerBinding{};
    int key=0; // Context. Transposition alone is not an alternative idea.
    std::array<RoleMaterial,kNumOutputs> roles{}; // Musical targets, never MIDI channel numbers.
};
struct IdentityDifference {
    bool style=false,harmony=false,material=false,enrichment=false,context=false;
    bool musicalChange()const{return style||harmony||material;}
};
inline IdentityDifference compareIdentity(const MusicalIdentity& a,const MusicalIdentity& b)
{
    IdentityDifference d;d.style=a.style!=b.style||a.popStrategy!=b.popStrategy;
    d.context=a.key!=b.key;
    d.harmony=a.harmonicContent&&b.harmonicContent&&a.harmonicContent!=b.harmonicContent;
    d.enrichment=bool(a.harmonicContent)!=bool(b.harmonicContent);
    auto part=[&](MaterialReference x,MaterialReference y){
        if(x.known()&&y.known())d.material|=!sameMaterial(x,y);
        else d.enrichment|=x.known()!=y.known();
    };
    for(size_t i=0;i<a.roles.size();++i){part(a.roles[i].foundation,b.roles[i].foundation);
        part(a.roles[i].establishedMotif,b.roles[i].establishedMotif);part(a.roles[i].rhythm,b.roles[i].rhythm);
        d.material|=a.roles[i].companions&&b.roles[i].companions&&a.roles[i].companions!=b.roles[i].companions;}
    return d;
}
struct RoleDevelopment {
    MaterialUse selected,event;
    MaterialKind authority=MaterialKind::none;
    Tick period{},cycle{},phase{},eventEnd{};
    int group=0;
    bool enabled=false;
};
struct MotifDevelopment {
    int output=-1;
    RememberedMotif material; // Owned read-only snapshot of existing catalog material, not another store.
    Tick origin{},begin{},end{};
    int64_t introduction=-1,ordinal=0;
    MotifVariation variation=MotifVariation::original;
    bool planned=false,started=false;
    uint64_t answerMaterial=0;Tick answerOrigin{};
    int64_t completedRecalls=0;
    std::optional<Tick> firstFullRepriseEnd;
    unsigned playedNotes=0;
    int lineNote=-1,pendingNote=-1;
    std::optional<Tick> pendingAt;
};
struct BassTransitionDescription {
    MaterialUse previous,desired;
    Tick requested{},at{};
    TransitionReason reason=TransitionReason::preference;
    TransitionUrgency urgency=TransitionUrgency::finishCell;
    bool pending=false;
};
struct MusicalDevelopment {
    Tick observedAt{},scene{},section{},phraseBegin{},phraseEnd{},chordBegin{},chordEnd{};
    int chord=-1,layerStage=-1;unsigned chordTones=0;
    std::array<RoleDevelopment,kNumOutputs> roles{};
    std::array<MotifDevelopment,3> voices{};
    PedalPlan independentPedal;
    BassPhrasePlan bassPhrase;
    ArpeggioPhrasePlan arpeggioPhrase;
    FigureHistory echoHistory;
    int upperRoot=-1,upperType=0,highPedal=-1,bassMode=0;
    bool fused=false;
    BassTransitionDescription bassTransition;
};
enum class AttemptResult : uint8_t { none,notAdmitted,claimContinued,physicalAttack,outputOverflow };
struct PerformanceReceipt {
    MaterialUse use;
    Tick at{},end{};
    int note=-1;
    AttemptResult result=AttemptResult::none;
    ProfileId style=ProfileId::neutral;
};
struct PlanEvidence {
    MaterialUse selected,lastRetired;
    bool contributed=false,retiredContributed=false;
};
struct RoleRealization {
    PerformanceReceipt lastAttempt,lastAdmission,lastAttack;
    uint64_t attempts=0,admissions=0,physicalAttacks=0;
    PlanEvidence plan;
};
struct RoleExecution {
    int claims=0,pedalClaims=0,heldLayerClaims=0;
    unsigned channels=0;
    MaterialUse lastClaim;
};
struct MusicalExecutionState {
    static constexpr int claimCapacity=192; // Existing Generator ownership bound.
    struct Claim {
        uint8_t output=0,channel=0,note=0;
        Tick end{};
        bool groove=false,pedal=false,layer=false,anchor=false;
        MaterialUse material;
    };
    bool playing=false;
    uint64_t epoch=0;
    bool outputOverflow=false;
    Tick blockEnd{};
    std::array<RoleExecution,kNumOutputs> roles{}; // Summaries of the existing ownership array only.
    std::array<Claim,claimCapacity> claims{};
    int count=0;
};
struct MusicalState {
    MusicalIdentity identity;
    MusicalDevelopment development;
    MusicalExecutionState execution;
    std::array<RoleRealization,kNumOutputs> realized{};
};
static_assert(std::is_trivially_copyable<MusicalState>::value,"Bounded value snapshot; no pointers/allocations");
}
