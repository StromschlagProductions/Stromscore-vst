#pragma once
#include "MusicalTime.h"
#include <algorithm>
#include <array>
#include <cmath>

namespace stromscore::composition {
// Values are derived from a performed thought, not a free-running oscillator.
struct ExpressionGesture {
    musicaltime::Tick begin{},end{};
    int velocity=80;
    bool valid=false;
    void attack(musicaltime::Tick at,musicaltime::Tick until,int vel,bool connected) {
        if(!valid||at<begin||at>end||!connected){begin=at;end=until;velocity=vel;valid=true;}
        else {end=std::max(end,until);velocity=std::max(velocity,vel);}
    }
    std::array<float,2> target(musicaltime::Tick at,float energy,bool sustained,bool melodic,bool staticTone)const {
        const auto duration=end-begin;
        const bool shaped=valid&&duration>=musicaltime::quarter&&(sustained||melodic);
        const float phase=shaped?std::clamp(float((at-begin).value)/float(duration.value),0.f,1.f):0.f;
        auto smooth=[](float x){x=std::clamp(x,0.f,1.f);return x*x*(3.f-2.f*x);};
        // One asymmetrical gesture over the actual gate/phrase. Long drones
        // remain almost static; short articulations retain their note velocity.
        const float arch=shaped?smooth(phase/.45f)*(1.f-smooth((phase-.65f)/.35f)):0.f;
        const float breadth=staticTone?.025f:melodic?.16f:sustained?.11f:0.f;
        const float tone=.66f+.18f*std::clamp((velocity-40.f)/80.f,0.f,1.f)+.045f*energy;
        const float delivery=.91f+(melodic?.07f:.035f)*(shaped?smooth(phase/.25f):0.f)
            -(shaped&&!staticTone?.055f*smooth((phase-.8f)/.2f):0.f);
        return {std::clamp(tone+breadth*arch,0.f,1.f),std::clamp(delivery,0.f,1.f)};
    }
};
struct ExpressionChannel {
    std::array<float,2> value{};
    musicaltime::Tick at{};
    bool valid=false;
    std::array<float,2> approach(std::array<float,2> target,musicaltime::Tick time) {
        if(!valid||time<at){value=target;valid=true;}
        else {
            const float quarters=std::clamp(float((time-at).value)/musicaltime::ticksPerQuarter,0.f,1.f);
            for(int i=0;i<2;++i){const float limit=(i==0?.14f:.20f)*quarters;value[i]+=std::clamp(target[i]-value[i],-limit,limit);}
        }
        at=time;return value;
    }
};
inline constexpr musicaltime::Tick expressionPulse{120};
}
