#pragma once
#include "Interpretation.h"
namespace stromscore::live {
// Single audio writer, fixed values only. No strings, networking or JSON.
struct Observation {
 struct Role {int claims=0;unsigned channels=0;uint64_t attacks=0;composition::MaterialReference planned,heard;musicaltime::Tick lastAttack{};};
 bool observed=false,playing=false,preview=false,harmonicValid=false,locked=false,customPending=false,alternativePending=false,bypassed=false;
 std::array<int,3> articulationStatus{},articulationFunction{};
 int style=0,harmony=0,chord=-1,root=0,type=0,nextRoot=0,nextType=0,key=0;
 int requestedField=-1,performedField=-1;
 uint64_t fieldRevision=0,performedFieldRevision=0,customIdentity=0,sequence=0,generation=0;
 float x=0,y=0,z=0,density=1;
 musicaltime::Tick at{},customAt{},alternativeAt{};
 composition::Interpretation adopted,requested;
 std::array<Role,kNumOutputs> roles{};
};
static_assert(std::is_trivially_copyable<Observation>::value,"RT value handoff");
}
