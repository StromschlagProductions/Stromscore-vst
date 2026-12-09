#pragma once
#include "MusicalTime.h"
#include "OutputLayout.h"
#include <array>
#include <iterator>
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
struct PianoPlan {const PianoCell* cell=nullptr;Tick origin{},begin{},end{};std::array<Note,128> notes{};int count=0,shift=0;bool bass=false,admitted=false;uint64_t key=0;};
struct BrassPlan {const BrassScore* score=nullptr;Tick origin{};std::array<int,4> shift{};uint64_t key=0;bool admitted=false;std::array<BrassNote,4> relative{};
 std::array<std::array<int,7>,3> articulationKeys{};std::array<bool,3> articulationChecked{},rangeOn{};std::array<int,3> octave{},rangeLow{},rangeHigh{};int tonic=0;
};
}
