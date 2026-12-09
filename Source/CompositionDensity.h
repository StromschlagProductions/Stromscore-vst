#include "OutputLayout.h"
#pragma once
#include "MusicalTime.h"
#include <array>
#include <cmath>
#include <algorithm>
namespace stromscore::composition {
// Admission of a complete musical use, not a velocity/dynamic or onset mask.
// A decision is latched for its unit: automation cannot splice a playing cell.
struct DensityUnit {
    musicaltime::Tick begin{},end{};
    uint64_t material=0;
    int group=0;
};
struct DensityAdmission {
    DensityUnit unit;
    bool valid=false,allowed=true;
    float amount=1.f;
};
struct DensityMemory {
    std::array<std::array<DensityAdmission,4>,kNumOutputs> uses{};
    bool decide(int output,const DensityUnit& unit,float amount,float importance,double draw,bool essential,bool explicitUse,bool preview=false)
    {
        amount=std::isfinite(amount)?std::clamp(amount,0.f,1.f):1.f;
        auto& entries=uses[static_cast<size_t>(output)];
        for(auto& entry:entries)if(entry.valid&&entry.unit.begin==unit.begin
            &&entry.unit.material==unit.material&&entry.unit.group==unit.group){if(!preview)entry.unit.end=std::max(entry.unit.end,unit.end);return essential||explicitUse||entry.allowed;}
        const float minimum=std::clamp(importance,0.02f,1.f);
        const bool allowed=essential||explicitUse||amount>=1.f||draw<minimum+(1.f-minimum)*amount;
        if(!preview){auto* selected=&entries[0];for(auto& entry:entries){if(!entry.valid){selected=&entry;break;}if(entry.unit.end<selected->unit.end)selected=&entry;}
            *selected={unit,true,allowed,amount};}
        return allowed;
    }
};
}
