#pragma once
#include "MusicalTime.h"
#include "OutputLayout.h"
#include <array>
#include <iterator>
#include <algorithm>
#include <limits>
namespace stromscore::colours {
using musicaltime::Tick;
struct PitchRef { int kind=0,octave=0,diatonic=0; }; // B,Q,top,V,V-,NX,A1..A3, lower/upper component
struct PianoRoute {int profile=0,family=0,cellB=0,harmony=0,source=0,context=0;};
struct PianoAttack { Tick at{},duration{};int velocity=64;PitchRef pitch;int hand=0;char intent='A';int target=-1; };
struct PianoCell { int id=0;const char* name=nullptr;int family=0;bool twin=false;Tick period{};bool cyclic=false;
 const PianoAttack* attacks=nullptr;int count=0;unsigned replaces=0;int bassMode=0;std::array<int,2> sources{};float x=.5f,y=.5f; };
struct BrassNote { Tick at{},duration{};int output=0,pitch=0,velocity=64;bool tied=false;char intent='A';int target=-1;int articulation=0; };
struct BrassScore {int id=0;const char* name=nullptr;int profile=0,harmony=0;const char* form=nullptr;Tick period{};
 const BrassNote* notes=nullptr;int count=0;unsigned replaces=0,required=0;bool once=false,harmonicRelative=false;std::array<unsigned,4> takeover{};int leadCondition=0;std::array<int,4> peak{};bool separatedComponents=false;};
// A rendering of the existing thought, consumed by the ordinary dispatcher and
// physical note owner. Neither a harmonic selector nor a second execution clock.
struct Note {Tick at{},end{};int pitch=0,velocity=0,hand=0;bool tied=false;char intent='A';};
enum class HandStatus { withinGuideline,redistributed,wideVirtualGesture,reviewRequired };
struct PianoHands {std::array<uint8_t,128> assigned{};std::array<int,2> widest{};int moved=0,wideOnsets=0;HandStatus status=HandStatus::withinGuideline;};
struct PianoPlan {const PianoCell* cell=nullptr;Tick origin{},begin{},end{};std::array<Note,128> notes{};int count=0,shift=0;bool bass=false,admitted=false;uint64_t key=0;PianoHands hands;};
// Musical hand allocation of the already resolved, admitted pitches. This is
// not a veto on virtual gestures. Source hand/bass duties remain unchanged.
inline void assignPianoHands(PianoPlan& plan){
 auto& h=plan.hands;h={};for(int n=0;n<plan.count;++n)h.assigned[n]=plan.notes[n].hand?1:0;
 for(int i=0;i<plan.count;++i){const auto at=plan.notes[i].at;bool seen=false;for(int j=0;j<i;++j)seen|=plan.notes[j].at==at;if(seen)continue;
  auto spans=[&](int* low,int* high){low[0]=low[1]=1000;high[0]=high[1]=-1000;for(int n=0;n<plan.count;++n){const auto& note=plan.notes[n];if(note.at<=at&&note.end>at){const int hand=h.assigned[n];low[hand]=std::min(low[hand],note.pitch);high[hand]=std::max(high[hand],note.pitch);}}};
  int low[2],high[2];spans(low,high);
  for(int tries=0;tries<plan.count&&high[0]-low[0]>16;++tries){
   int candidate=-1;for(int n=0;n<plan.count;++n)if(plan.notes[n].at==at&&!h.assigned[n]&&plan.notes[n].pitch==low[0]){candidate=n;break;}
   if(candidate<0)break;const int pitch=plan.notes[candidate].pitch;
   if(std::max(high[1],pitch)-std::min(low[1],pitch)>16)break;
   // Never relabel an already held key as a new left-hand attack.
   bool held=false;for(int n=0;n<plan.count;++n)held|=plan.notes[n].at<at&&plan.notes[n].end>at&&plan.notes[n].pitch==pitch&&!h.assigned[n];if(held)break;
   for(int n=0;n<plan.count;++n)if(plan.notes[n].at==at&&!h.assigned[n]&&plan.notes[n].pitch==pitch){h.assigned[n]=1;++h.moved;}
   spans(low,high);
  }
  bool wide=false;for(int hand=0;hand<2;++hand){const int span=std::max(0,high[hand]-low[hand]);h.widest[hand]=std::max(h.widest[hand],span);wide|=span>16;}h.wideOnsets+=wide;
 }
 h.status=h.wideOnsets?(plan.cell&&plan.cell->family==8?HandStatus::wideVirtualGesture:HandStatus::reviewRequired):h.moved?HandStatus::redistributed:HandStatus::withinGuideline;
}
struct BrassPlan {const BrassScore* score=nullptr;Tick origin{};std::array<int,4> shift{};uint64_t key=0;bool admitted=false;std::array<BrassNote,4> relative{};
 std::array<std::array<int,7>,3> articulationKeys{};std::array<bool,3> articulationChecked{},rangeOn{};std::array<int,3> octave{},rangeLow{},rangeHigh{};int tonic=0;
};
}
