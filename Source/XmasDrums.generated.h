// Generated offline source presets: apply only to an explicitly selected user lane.
#pragma once
#include "DrumSequencer.h"
namespace stromscore::drums {
struct AuthoredDrumPreset {const char* name;int length;std::array<uint8_t,32> velocity;};
inline constexpr AuthoredDrumPreset xmasPresets[]={
{"XM-R21 Countdown-Tick / holz",16,{80,0,0,0,64,0,0,0,80,0,0,0,64,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0}},
{"XM-R26 Schlittenschellen-Achtel / schelle",16,{104,0,64,0,80,0,64,0,104,0,64,0,80,0,64,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0}},
{"XM-R27 Schlittengalopp / schelle",16,{96,0,62,66,88,0,62,66,94,0,62,66,88,0,62,66,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0}},
{"XM-R28 Festliche Glocken / glocke",16,{104,0,0,0,0,0,0,0,96,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0}},
{"XM-R28 Festliche Glocken / schelle",16,{82,58,58,58,82,58,58,58,82,58,58,58,82,58,58,58,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0}},
{"XM-R34 Lokomotiv-Ostinato / schelle",32,{80,0,0,0,60,0,0,0,76,0,0,0,60,0,0,0,84,0,62,0,84,0,62,0,84,0,62,0,84,0,62,0}},
{"XM-R35 Abenteuer-Trommeln / snare",16,{0,0,0,70,84,0,66,0,0,0,0,70,86,0,70,74,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0}},
{"XM-R35 Abenteuer-Trommeln / tief",16,{100,0,0,0,0,0,0,0,96,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0}},
{"XM-R36 Sturmwirbel / becken",32,{96,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0}},
{"XM-R36 Sturmwirbel / pauke",32,{90,61,64,67,70,73,76,79,90,61,64,67,70,73,76,79,90,61,64,67,70,73,76,79,90,61,64,67,70,73,76,79}},
{"XM-R37 Metallischer Herzschlag / triangel",16,{64,0,48,0,0,0,0,0,64,0,48,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0}},
};
inline bool applyAuthoredPreset(Settings& s,int preset,int row){if(preset<0||preset>=int(std::size(xmasPresets))||row<0||row>=tracks)return false;const auto& source=xmasPresets[preset];auto& lane=s.lanes[row];lane.steps=0;lane.stepVelocity={};for(int i=0;i<source.length;++i){lane.setStep(i,source.velocity[i]?1:0);lane.stepVelocity[i]=source.velocity[i];}return true;}
}
