// Generated offline by scripts/generate_musical_transitions.py. Do not edit.
#pragma once
#include "HarmonyTypes.h"
#include "ArrangementTypes.h"
#include "ProfileIdentity.generated.h"
#include "MusicalTime.h"
#include <array>
#include <algorithm>
#include <cmath>
namespace stromscore::composition::morphing {
enum class Operation { regular, colourVoice, articulation };
struct BassCell { musicaltime::Tick period{},rest{}; };
struct Family { const char* id;Operation operation;int colourCount;std::array<int,3> colours;bool terminalSource;float targetAt;bool explicitColour;bool sourceUnrest;int bassCount;std::array<BassCell,3> bass;int meterCount;std::array<std::array<int,2>,1> meters; };
struct Application { ProfileId profile;int genre;WendungId from,to;int family; };
inline constexpr Family families[]={
{"minor_colour_voice",Operation::colourVoice,3,{{MinMaj7,Min7,Min6}},true,0.75f,true,true,1,{{{musicaltime::Tick{0},musicaltime::Tick{0}}}},1,{{{4,4}}}},
{"tonic_bass_articulation",Operation::articulation,0,{{}},false,0.5f,false,false,3,{{{musicaltime::Tick{0},musicaltime::Tick{0}},{musicaltime::Tick{3840},musicaltime::Tick{0}},{musicaltime::Tick{1920},musicaltime::Tick{240}}}},1,{{{4,4}}}},
{"regular_harmonic_entry",Operation::regular,0,{{}},false,0.5f,false,false,0,{{}},1,{{{4,4}}}},
};
inline constexpr Application applications[]={
{ProfileId::johnBarry,GenreScore,static_cast<WendungId>(30001),static_cast<WendungId>(30002),0},
{ProfileId::johnBarry,GenreScore,static_cast<WendungId>(30002),static_cast<WendungId>(30007),1},
{ProfileId::johnBarry,GenreScore,static_cast<WendungId>(30010),static_cast<WendungId>(30026),2},
};
inline constexpr bool xyOnly=true;
inline constexpr double yWeight=0.49,zWeight=0.64,radiusRatio=0.25;
inline bool applies(const Application& a,ProfileId p,int genre,int num,int den){if(a.profile!=p||a.genre!=genre)return false;const auto& f=families[a.family];for(int i=0;i<f.meterCount;++i)if(f.meters[i][0]==num&&f.meters[i][1]==den)return true;return false;}
inline int state(const Family& f,float t){const int count=f.colourCount?f.colourCount:f.bassCount;return std::clamp(static_cast<int>(std::lround((count-1)*t)),0,std::max(0,count-1));}
inline WendungId source(const Application& a,float t){const auto& f=families[a.family];return (f.terminalSource?state(f,t)==f.colourCount-1:t>=f.targetAt)?a.to:a.from;}
inline bool snapshotType(ProfileId profile,int genre,WendungId id,int slot,int type){if(slot!=0)return false;for(const auto& a:applications){const auto& f=families[a.family];if(a.profile!=profile||a.genre!=genre||f.operation!=Operation::colourVoice)continue;for(int n=0;n<f.colourCount;++n){const auto base=n==f.colourCount-1?a.to:a.from;if(base==id&&f.colours[n]==type)return true;}}return false;}
}
