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
enum class Operation { regular, colourVoice, articulation, texture };
struct StockStyle { int bass,pad,arp,rhythm; };
struct BassCell { musicaltime::Tick period{},rest{}; };
struct Family { const char* id;Operation operation;int colourCount;std::array<int,3> colours;bool terminalSource;float targetAt;bool explicitColour;bool sourceUnrest;bool contextual;bool nearestGuide;unsigned commonMask;std::array<int,3> guides;int bassCount;std::array<BassCell,3> bass;int meterCount;std::array<std::array<int,2>,1> meters;int stockCount;std::array<StockStyle,3> stock; };
struct Application { ProfileId profile;int genre;WendungId from,to;int family;unsigned colourSlots; };
inline constexpr Family families[]={
{"minor_colour_voice",Operation::colourVoice,3,{{MinMaj7,Min7,Min6}},true,0.75f,true,true,false,false,137u,{{11,10,9}},1,{{{musicaltime::Tick{0},musicaltime::Tick{0}}}},1,{{{4,4}}},0,{{}}},
{"tonic_bass_articulation",Operation::articulation,0,{{}},false,0.5f,false,false,false,false,0u,{{}},3,{{{musicaltime::Tick{0},musicaltime::Tick{0}},{musicaltime::Tick{3840},musicaltime::Tick{0}},{musicaltime::Tick{1920},musicaltime::Tick{240}}}},1,{{{4,4}}},0,{{}}},
{"regular_harmonic_entry",Operation::regular,0,{{}},false,0.5f,false,false,false,false,0u,{{}},0,{{}},1,{{{4,4}}},0,{{}}},
{"closing_third",Operation::colourVoice,2,{{Min,Maj}},true,0.5f,true,true,true,false,129u,{{3,4}},0,{{}},1,{{{4,4}}},0,{{}}},
{"bright_colour_exchange",Operation::colourVoice,2,{{Add9,Maj7}},true,0.5f,true,true,true,true,145u,{{2,11}},0,{{}},1,{{{4,4}}},0,{{}}},
{"lydian_colour_entry",Operation::colourVoice,2,{{Maj7,Major7Sharp11}},true,0.5f,true,true,true,false,2193u,{{-1,6}},0,{{}},1,{{{4,4}}},0,{{}}},
{"gentle_texture",Operation::texture,0,{{}},false,0.5f,false,false,true,false,0u,{{}},0,{{}},1,{{{4,4}}},3,{{{BassHeld,PadHeld,ArpUp,0},{BassQuarter,PadHeld,ArpCircle,18},{BassQuarter,PadPulse,ArpCircle,14}}}},
{"circling_texture",Operation::texture,0,{{}},false,0.5f,false,false,true,false,0u,{{}},0,{{}},1,{{{4,4}}},3,{{{BassQuarter,PadHeld,ArpCircle,18},{BassQuarter,PadPulse,ArpCircle,14},{BassEighth,PadPulse,ArpCircle,3}}}},
{"dramatic_texture",Operation::texture,0,{{}},false,0.5f,false,false,true,false,0u,{{}},0,{{}},1,{{{4,4}}},3,{{{BassQuarter,PadPulse,ArpCircle,14},{BassEighth,PadStaccato,ArpCircle,3},{BassEighth,PadGated,ArpCircle,13}}}},
};
inline constexpr Application applications[]={
{ProfileId::johnBarry,GenreScore,static_cast<WendungId>(30001),static_cast<WendungId>(30002),0,1u},
{ProfileId::johnBarry,GenreScore,static_cast<WendungId>(30002),static_cast<WendungId>(30007),1,0u},
{ProfileId::johnBarry,GenreScore,static_cast<WendungId>(30010),static_cast<WendungId>(30026),2,0u},
{ProfileId::johnBarry,GenreScore,static_cast<WendungId>(30010),static_cast<WendungId>(30036),3,4u},
{ProfileId::johnBarry,GenreScore,static_cast<WendungId>(30003),static_cast<WendungId>(30004),4,1u},
{ProfileId::johnBarry,GenreScore,static_cast<WendungId>(30004),static_cast<WendungId>(30042),5,1u},
{ProfileId::johnBarry,GenreScore,static_cast<WendungId>(30004),static_cast<WendungId>(30006),6,0u},
{ProfileId::johnBarry,GenreScore,static_cast<WendungId>(30003),static_cast<WendungId>(30011),6,0u},
{ProfileId::johnBarry,GenreScore,static_cast<WendungId>(30007),static_cast<WendungId>(30034),7,0u},
{ProfileId::johnBarry,GenreScore,static_cast<WendungId>(30019),static_cast<WendungId>(30020),7,0u},
{ProfileId::johnBarry,GenreScore,static_cast<WendungId>(30018),static_cast<WendungId>(30013),7,0u},
{ProfileId::johnBarry,GenreScore,static_cast<WendungId>(30013),static_cast<WendungId>(30014),8,0u},
{ProfileId::johnBarry,GenreScore,static_cast<WendungId>(30041),static_cast<WendungId>(1003),8,0u},
{ProfileId::johnBarry,GenreScore,static_cast<WendungId>(30027),static_cast<WendungId>(30045),8,0u},
};
inline constexpr bool xyOnly=true;
inline constexpr double yWeight=0.49,zWeight=0.64,radiusRatio=0.25;
inline bool applies(const Application& a,ProfileId p,int genre,int num,int den){if(a.profile!=p||a.genre!=genre)return false;const auto& f=families[a.family];for(int i=0;i<f.meterCount;++i)if(f.meters[i][0]==num&&f.meters[i][1]==den)return true;return false;}
inline int state(const Family& f,float t){const int count=f.stockCount?f.stockCount:f.colourCount?f.colourCount:f.bassCount;return std::clamp(static_cast<int>(std::lround((count-1)*t)),0,std::max(0,count-1));}
inline WendungId source(const Application& a,float t){const auto& f=families[a.family];return (f.terminalSource?state(f,t)==f.colourCount-1:t>=f.targetAt)?a.to:a.from;}
inline bool snapshotType(ProfileId profile,int genre,WendungId id,int slot,int type){if(slot<0||slot>=kCatalogChordSlots)return false;for(const auto& a:applications){const auto& f=families[a.family];if(a.profile!=profile||a.genre!=genre||f.operation!=Operation::colourVoice||!(a.colourSlots&(1u<<slot)))continue;for(int n=0;n<f.colourCount;++n){const auto base=n==f.colourCount-1?a.to:a.from;if(base==id&&f.colours[n]==type)return true;}}return false;}
}
