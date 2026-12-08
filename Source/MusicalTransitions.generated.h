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
enum class Operation { regular, colourVoice, articulation, texture, sequenceTexture, layerTexture };
struct StockStyle { int bass,pad,arp,rhythm; };
struct SequenceStyle { std::array<int,3> sources; };
struct LayerStyle { int group;std::array<int,9> sources; };
struct BassCell { musicaltime::Tick period{},rest{}; };
struct Family { const char* id;Operation operation;int colourCount;std::array<int,3> colours;bool terminalSource;float targetAt;bool explicitColour;bool sourceUnrest;bool contextual;bool nearestGuide;unsigned commonMask;std::array<int,3> guides;int bassCount;std::array<BassCell,3> bass;int meterCount;std::array<std::array<int,2>,1> meters;int stockCount;std::array<StockStyle,3> stock;int sequenceCount;std::array<SequenceStyle,3> sequences;int layerCount;std::array<LayerStyle,3> layers; };
struct Application { ProfileId profile;int genre;WendungId from,to;int family;unsigned colourSlots; };
inline constexpr Family families[]={
{"minor_colour_voice",Operation::colourVoice,3,{{MinMaj7,Min7,Min6}},true,0.75f,true,true,false,false,137u,{{11,10,9}},1,{{{musicaltime::Tick{0},musicaltime::Tick{0}}}},1,{{{4,4}}},0,{{}},0,{{}},0,{{}}},
{"tonic_bass_articulation",Operation::articulation,0,{{}},false,0.5f,false,false,false,false,0u,{{}},3,{{{musicaltime::Tick{0},musicaltime::Tick{0}},{musicaltime::Tick{3840},musicaltime::Tick{0}},{musicaltime::Tick{1920},musicaltime::Tick{240}}}},1,{{{4,4}}},0,{{}},0,{{}},0,{{}}},
{"regular_harmonic_entry",Operation::regular,0,{{}},false,0.5f,false,false,false,false,0u,{{}},0,{{}},1,{{{4,4}}},0,{{}},0,{{}},0,{{}}},
{"closing_third",Operation::colourVoice,2,{{Min,Maj}},true,0.5f,true,true,true,false,129u,{{3,4}},0,{{}},1,{{{4,4}}},0,{{}},0,{{}},0,{{}}},
{"bright_colour_exchange",Operation::colourVoice,2,{{Add9,Maj7}},true,0.5f,true,true,true,true,145u,{{2,11}},0,{{}},1,{{{4,4}}},0,{{}},0,{{}},0,{{}}},
{"lydian_colour_entry",Operation::colourVoice,2,{{Maj7,Major7Sharp11}},true,0.5f,true,true,true,false,2193u,{{-1,6}},0,{{}},1,{{{4,4}}},0,{{}},0,{{}},0,{{}}},
{"gentle_texture",Operation::texture,0,{{}},false,0.5f,false,false,true,false,0u,{{}},0,{{}},1,{{{4,4}}},3,{{{BassHeld,PadHeld,ArpUp,0},{BassQuarter,PadHeld,ArpCircle,18},{BassQuarter,PadPulse,ArpCircle,14}}},0,{{}},0,{{}}},
{"circling_texture",Operation::texture,0,{{}},false,0.5f,false,false,true,false,0u,{{}},0,{{}},1,{{{4,4}}},3,{{{BassQuarter,PadHeld,ArpCircle,18},{BassQuarter,PadPulse,ArpCircle,14},{BassEighth,PadPulse,ArpCircle,3}}},0,{{}},0,{{}}},
{"dramatic_texture",Operation::texture,0,{{}},false,0.5f,false,false,true,false,0u,{{}},0,{{}},1,{{{4,4}}},3,{{{BassQuarter,PadPulse,ArpCircle,14},{BassEighth,PadStaccato,ArpCircle,3},{BassEighth,PadGated,ArpCircle,13}}},0,{{}},0,{{}}},
{"lyrical_bass_fields",Operation::texture,0,{{}},false,0.5f,false,false,true,false,0u,{{}},0,{{}},1,{{{4,4}}},3,{{{BassHeld,PadHeld,ArpAuto,0},{BassHalf,PadHeld,ArpAuto,0},{BassAlternating,PadHeld,ArpAuto,0}}},0,{{}},0,{{}}},
{"minor_added_ninth",Operation::colourVoice,2,{{Min,MinorAdd9}},true,0.5f,true,true,true,false,137u,{{-1,2}},0,{{}},1,{{{4,4}}},0,{{}},0,{{}},0,{{}}},
{"sequenced_stasis",Operation::sequenceTexture,0,{{}},false,0.5f,false,false,true,false,0u,{{}},0,{{}},1,{{{4,4}}},0,{{}},3,{{{{2014,1039,0}},{{2011,1023,0}},{{2009,1041,0}}}},0,{{}}},
{"sequenced_harmonic_movement",Operation::sequenceTexture,0,{{}},false,0.5f,false,false,true,false,0u,{{}},0,{{}},1,{{{4,4}}},0,{{}},3,{{{{2014,1039,0}},{{2011,1024,0}},{{2009,1023,0}}}},0,{{}}},
{"sequenced_independent_cycles",Operation::sequenceTexture,0,{{}},false,0.5f,false,false,true,false,0u,{{}},0,{{}},1,{{{4,4}}},0,{{}},3,{{{{2011,4006,0}},{{2009,4002,0}},{{2012,4010,0}}}},0,{{}}},
{"orchestral_native_development",Operation::texture,0,{{}},false,0.5f,false,false,true,false,0u,{{}},0,{{}},1,{{{4,4}}},3,{{{BassHeld,PadHeld,ArpAuto,0},{BassHalf,PadAuto,ArpAuto,0},{BassAuto,PadAuto,ArpAuto,0}}},0,{{}},0,{{}}},
{"pop_groove_development",Operation::texture,0,{{}},false,0.5f,false,false,true,false,0u,{{}},0,{{}},1,{{{4,4}}},3,{{{BassHalf,PadHeld,ArpAuto,0},{BassQuarter,PadAuto,ArpAuto,0},{BassAuto,PadAuto,ArpAuto,0}}},0,{{}},0,{{}}},
{"coordinated_goldsmith_figures",Operation::layerTexture,0,{{}},false,0.5f,false,false,true,false,0u,{{}},0,{{}},1,{{{4,4}}},0,{{}},0,{{}},3,{{{0,{{0,0,0,0,0,0,0,0,0}}},{0,{{0,91321,0,91023,0,0,0,0,0}}},{0,{{0,91321,0,92011,0,0,0,0,0}}}}}},
{"herrmann_lyrical_objects",Operation::layerTexture,0,{{}},false,0.5f,false,false,true,false,0u,{{}},0,{{}},1,{{{4,4}}},0,{{}},0,{{}},3,{{{54,{{0,0,0,0,0,0,0,0,0}}},{16,{{0,0,0,0,0,0,0,0,0}}},{2,{{0,0,0,0,0,0,0,0,0}}}}}},
{"herrmann_obsessive_objects",Operation::layerTexture,0,{{}},false,0.5f,false,false,true,false,0u,{{}},0,{{}},1,{{{4,4}}},0,{{}},0,{{}},3,{{{2,{{0,0,0,0,0,0,0,0,0}}},{15,{{0,0,0,0,0,0,0,0,0}}},{29,{{0,0,0,0,0,0,0,0,0}}}}}},
{"augmented_added_seventh",Operation::colourVoice,2,{{Aug,Major7Sharp5}},true,0.5f,true,true,true,false,273u,{{-1,11}},0,{{}},1,{{{4,4}}},0,{{}},0,{{}},0,{{}}},
{"shore_pastoral_motion",Operation::layerTexture,0,{{}},false,0.5f,false,false,true,false,0u,{{}},0,{{}},1,{{{4,4}}},0,{{}},0,{{}},2,{{{0,{{0,0,0,0,0,0,0,0,0}}},{0,{{0,0,0,101083,0,0,0,0,0}}}}}},
{"xmas_lyrical_motion",Operation::layerTexture,0,{{}},false,0.5f,false,false,true,false,0u,{{}},0,{{}},1,{{{4,4}}},0,{{}},0,{{}},2,{{{0,{{0,0,0,0,0,0,0,0,0}}},{0,{{0,0,0,111333,0,0,0,0,0}}}}}},
{"xmas_celesta_motion",Operation::layerTexture,0,{{}},false,0.5f,false,false,true,false,0u,{{}},0,{{}},1,{{{4,4}}},0,{{}},0,{{}},2,{{{0,{{0,0,0,0,111094,0,0,0,0}}},{0,{{0,0,0,0,111154,0,0,0,0}}}}}},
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
{ProfileId::ennioMorricone,GenreScore,static_cast<WendungId>(50056),static_cast<WendungId>(50004),10,8u},
{ProfileId::ennioMorricone,GenreScore,static_cast<WendungId>(50009),static_cast<WendungId>(50051),9,0u},
{ProfileId::ennioMorricone,GenreScore,static_cast<WendungId>(50004),static_cast<WendungId>(50005),9,0u},
{ProfileId::ennioMorricone,GenreScore,static_cast<WendungId>(50009),static_cast<WendungId>(50010),9,0u},
{ProfileId::ennioMorricone,GenreScore,static_cast<WendungId>(50016),static_cast<WendungId>(50019),9,0u},
{ProfileId::ennioMorricone,GenreScore,static_cast<WendungId>(50016),static_cast<WendungId>(50022),9,0u},
{ProfileId::ennioMorricone,GenreScore,static_cast<WendungId>(50023),static_cast<WendungId>(50057),9,0u},
{ProfileId::johnCarpenter,GenreScore,static_cast<WendungId>(60001),static_cast<WendungId>(60003),11,0u},
{ProfileId::johnCarpenter,GenreScore,static_cast<WendungId>(60017),static_cast<WendungId>(60018),11,0u},
{ProfileId::johnCarpenter,GenreScore,static_cast<WendungId>(60018),static_cast<WendungId>(60023),12,0u},
{ProfileId::johnCarpenter,GenreScore,static_cast<WendungId>(60006),static_cast<WendungId>(60033),12,0u},
{ProfileId::johnCarpenter,GenreScore,static_cast<WendungId>(60023),static_cast<WendungId>(60026),12,0u},
{ProfileId::johnCarpenter,GenreScore,static_cast<WendungId>(61034),static_cast<WendungId>(61028),12,0u},
{ProfileId::johnCarpenter,GenreScore,static_cast<WendungId>(60027),static_cast<WendungId>(60040),12,0u},
{ProfileId::johnCarpenter,GenreScore,static_cast<WendungId>(61032),static_cast<WendungId>(61036),12,0u},
{ProfileId::johnCarpenter,GenreScore,static_cast<WendungId>(60017),static_cast<WendungId>(61001),13,0u},
{ProfileId::neutral,GenreScore,static_cast<WendungId>(1003),static_cast<WendungId>(1001),14,0u},
{ProfileId::neutral,GenreScore,static_cast<WendungId>(1004),static_cast<WendungId>(1009),14,0u},
{ProfileId::neutral,GenreScore,static_cast<WendungId>(1009),static_cast<WendungId>(1017),14,0u},
{ProfileId::neutral,GenreScore,static_cast<WendungId>(1034),static_cast<WendungId>(1033),14,0u},
{ProfileId::neutral,GenreScore,static_cast<WendungId>(1033),static_cast<WendungId>(1047),14,0u},
{ProfileId::neutral,GenreScore,static_cast<WendungId>(1039),static_cast<WendungId>(1048),14,0u},
{ProfileId::johnWilliams,GenreScore,static_cast<WendungId>(40041),static_cast<WendungId>(40012),14,0u},
{ProfileId::johnWilliams,GenreScore,static_cast<WendungId>(40034),static_cast<WendungId>(40042),14,0u},
{ProfileId::johnWilliams,GenreScore,static_cast<WendungId>(40010),static_cast<WendungId>(40002),14,0u},
{ProfileId::johnWilliams,GenreScore,static_cast<WendungId>(40001),static_cast<WendungId>(40033),14,0u},
{ProfileId::johnWilliams,GenreScore,static_cast<WendungId>(40003),static_cast<WendungId>(40004),14,0u},
{ProfileId::johnWilliams,GenreScore,static_cast<WendungId>(40011),static_cast<WendungId>(40014),14,0u},
{ProfileId::popRock80s,GenrePopRock,static_cast<WendungId>(2024),static_cast<WendungId>(2025),15,0u},
{ProfileId::popRock80s,GenrePopRock,static_cast<WendungId>(2002),static_cast<WendungId>(2003),15,0u},
{ProfileId::popRock80s,GenrePopRock,static_cast<WendungId>(2003),static_cast<WendungId>(2010),15,0u},
{ProfileId::popRock80s,GenrePopRock,static_cast<WendungId>(2014),static_cast<WendungId>(2015),15,0u},
{ProfileId::popRock80s,GenrePopRock,static_cast<WendungId>(2016),static_cast<WendungId>(2026),15,0u},
{ProfileId::popRock80s,GenrePopRock,static_cast<WendungId>(2018),static_cast<WendungId>(2020),15,0u},
{ProfileId::jerryGoldsmith,GenreScore,static_cast<WendungId>(90001),static_cast<WendungId>(90006),16,0u},
{ProfileId::jerryGoldsmith,GenreScore,static_cast<WendungId>(90067),static_cast<WendungId>(90065),16,0u},
{ProfileId::jerryGoldsmith,GenreScore,static_cast<WendungId>(90040),static_cast<WendungId>(90042),16,0u},
{ProfileId::jerryGoldsmith,GenreScore,static_cast<WendungId>(90021),static_cast<WendungId>(90018),16,0u},
{ProfileId::jerryGoldsmith,GenreScore,static_cast<WendungId>(90051),static_cast<WendungId>(90068),16,0u},
{ProfileId::jerryGoldsmith,GenreScore,static_cast<WendungId>(90023),static_cast<WendungId>(90008),16,0u},
{ProfileId::bernardHerrmann,GenreScore,static_cast<WendungId>(70051),static_cast<WendungId>(70053),17,0u},
{ProfileId::bernardHerrmann,GenreScore,static_cast<WendungId>(70064),static_cast<WendungId>(70009),17,0u},
{ProfileId::bernardHerrmann,GenreScore,static_cast<WendungId>(70010),static_cast<WendungId>(70038),17,0u},
{ProfileId::bernardHerrmann,GenreScore,static_cast<WendungId>(70053),static_cast<WendungId>(70060),18,0u},
{ProfileId::bernardHerrmann,GenreScore,static_cast<WendungId>(70076),static_cast<WendungId>(70057),18,0u},
{ProfileId::bernardHerrmann,GenreScore,static_cast<WendungId>(70046),static_cast<WendungId>(70035),18,0u},
{ProfileId::bernardHerrmann,GenreScore,static_cast<WendungId>(70013),static_cast<WendungId>(70016),19,1u},
{ProfileId::howardShore,GenreScore,static_cast<WendungId>(100026),static_cast<WendungId>(100042),20,0u},
{ProfileId::howardShore,GenreScore,static_cast<WendungId>(100013),static_cast<WendungId>(100040),20,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110003),static_cast<WendungId>(110014),22,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110022),static_cast<WendungId>(110028),21,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110006),static_cast<WendungId>(110046),21,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110010),static_cast<WendungId>(110036),21,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110011),static_cast<WendungId>(110033),21,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110016),static_cast<WendungId>(110048),21,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110025),static_cast<WendungId>(110044),21,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110021),static_cast<WendungId>(110024),21,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110007),static_cast<WendungId>(110009),22,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110014),static_cast<WendungId>(110017),22,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110001),static_cast<WendungId>(110007),22,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110004),static_cast<WendungId>(110018),22,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110029),static_cast<WendungId>(110045),21,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110036),static_cast<WendungId>(110042),21,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110042),static_cast<WendungId>(110038),21,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110038),static_cast<WendungId>(110044),21,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110041),static_cast<WendungId>(110048),21,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110031),static_cast<WendungId>(110046),21,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110008),static_cast<WendungId>(110014),22,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110002),static_cast<WendungId>(110023),21,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110019),static_cast<WendungId>(110034),21,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110046),static_cast<WendungId>(110047),21,0u},
{ProfileId::xmas,GenreScore,static_cast<WendungId>(110015),static_cast<WendungId>(110024),21,0u},
};
inline constexpr bool xyOnly=true;
inline constexpr double yWeight=0.49,zWeight=0.64,radiusRatio=0.25;
inline bool applies(const Application& a,ProfileId p,int genre,int num,int den){if(a.profile!=p||a.genre!=genre)return false;const auto& f=families[a.family];for(int i=0;i<f.meterCount;++i)if(f.meters[i][0]==num&&f.meters[i][1]==den)return true;return false;}
inline int state(const Family& f,float t){const int count=f.layerCount?f.layerCount:f.sequenceCount?f.sequenceCount:f.stockCount?f.stockCount:f.colourCount?f.colourCount:f.bassCount;return std::clamp(static_cast<int>(std::lround((count-1)*t)),0,std::max(0,count-1));}
inline WendungId source(const Application& a,float t){const auto& f=families[a.family];return (f.terminalSource?state(f,t)==f.colourCount-1:t>=f.targetAt)?a.to:a.from;}
inline bool snapshotType(ProfileId profile,int genre,WendungId id,int slot,int type){if(slot<0||slot>=kCatalogChordSlots)return false;for(const auto& a:applications){const auto& f=families[a.family];if(a.profile!=profile||a.genre!=genre||f.operation!=Operation::colourVoice||!(a.colourSlots&(1u<<slot)))continue;for(int n=0;n<f.colourCount;++n){const auto base=n==f.colourCount-1?a.to:a.from;if(base==id&&f.colours[n]==type)return true;}}return false;}
}
