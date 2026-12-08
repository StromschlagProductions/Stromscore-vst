// Generated offline source presets: apply only to an explicitly selected user lane.
#pragma once
 #include "XmasDrums.generated.h"
namespace stromscore::drums {
inline constexpr AuthoredDrumPreset americanaPresets[]={
{"AM-R26 Kleinstadt-Schritt / besen",16,{40,0,0,0,0,0,0,0,40,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0}},
{"AM-R26 Kleinstadt-Schritt / rim",16,{0,0,0,0,50,0,0,0,0,0,0,0,50,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0}},
{"AM-R27 Besen-Puls / besen",16,{40,0,34,0,46,0,34,0,40,0,34,0,46,0,34,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0}},
{"AM-R31 Abenteuer-Trommel / snare",16,{90,0,60,64,80,0,60,0,86,0,60,64,80,0,60,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0}},
{"AM-R31 Abenteuer-Trommel / tief",16,{96,0,0,0,0,0,0,0,90,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0}},
{"AM-R33 Pauken-Drama / pauke",32,{100,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,64,68,72,76,80,84,88,92}},
{"AM-R35 Tiefer Herzschlag / tief",16,{70,0,0,56,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0}},
{"AM-R36 Uhr im Flur / holz",16,{50,0,0,0,40,0,0,0,46,0,0,0,40,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0}},
};
inline bool applyAmericanaPreset(Settings& s,int preset,int row){if(preset<0||preset>=int(std::size(americanaPresets))||row<0||row>=tracks)return false;const auto& source=americanaPresets[preset];auto& lane=s.lanes[row];lane.steps=0;lane.stepVelocity={};for(int i=0;i<source.length;++i){lane.setStep(i,source.velocity[i]?1:0);lane.stepVelocity[i]=source.velocity[i];}return true;}
}
