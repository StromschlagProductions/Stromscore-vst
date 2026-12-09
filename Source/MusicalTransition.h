#pragma once
#include "SequencePlan.h"
#include <array>
#include <optional>

namespace stromscore::composition {
// One bounded musical handover, executed by the existing performers/owners.
// The deadline is stored by its dispatcher; these are per-role exit decisions,
// not another clock, instrument state or mutable copy of a target identity.
struct RoleHandover {
 std::optional<Tick> retireAt;
 bool completeCell=false;
};
struct MaterialHandover {
 Tick requested{};
 std::array<RoleHandover,kNumOutputs> roles{};
};
// Handover intent, not another performer/note owner. The first consumer is Auto
// bass; source identity, musical phase and physical claims use existing plans.
enum class TransitionReason { preference, harmonicContext };
enum class TransitionUrgency { finishCell, nextAccent, conflict };
struct SequenceTransition {
 SequenceUse previous,desired;
 Tick requested{},at{};
 TransitionReason reason=TransitionReason::preference;
 TransitionUrgency urgency=TransitionUrgency::finishCell;
 bool pending=false;
};
inline Tick transitionBoundary(Tick time,Tick origin,Tick cycle,Tick bar,bool urgent)
{
 if(!urgent&&cycle>Tick{}){
  if((time-origin)%cycle==Tick{})return time;
  const auto end=origin+cycle*((time-origin)/cycle+1);
  // A short complete cell includes its authored rests. A long multi-period
  // structure can hand over on a metric accent; drastic input never waits here.
  if(end-time<=2*bar)return end;
 }
 return musicaltime::quarter*((time.value+musicaltime::quarter.value-1)/musicaltime::quarter.value);
}
// Preserve scene phase when a useful tail exists. A newly acquired source with
// no playable cell left gets its own entry; never reset existing/other voices.
inline Tick transitionOrigin(const SequenceSource& source,Tick scene,Tick at,Tick bar)
{
 const auto cycle=source.cycle();
 const auto end=scene+cycle*((at-scene)/cycle+1);
 SequenceUse use{&source,scene};int count=0;
 for(auto next=use.next(at);next<end&&count<2;next=use.next(next+Tick{1}))++count;
 return count<std::min(2,source.count)&&end-at<std::max(bar,source.period)?at:scene;
}
}
