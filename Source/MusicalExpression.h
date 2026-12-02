#pragma once
#include "MusicalTime.h"
#include <algorithm>
#include <array>
#include <cmath>

namespace stromscore::composition {
// Model defaults, not fitted laws or a transcription of the reference MIDIs.
// See Auftrag 11 CC_EXPRESSION_RESEARCH.md: dynamics, phrase and articulation
// have separate jobs; an unchanged musical thought has no free-running LFO.
enum class ExpressionShape { steady, crescendo, diminuendo, swell, accentRelease, development };
struct ExpressionGesture {
    using Tick=musicaltime::Tick;
    struct Point {Tick at{};std::array<float,2> value{};};
    Tick begin{},end{};
    int velocity=80,direction=0;
    bool valid=false;
    ExpressionShape shape=ExpressionShape::steady;
    void attack(Tick at,Tick until,int vel,bool connected) {
        connectedAttack=connected;
        if(!valid||at<begin||at>end||!connected){begin=at;end=until;velocity=vel;valid=true;prepared=false;direction=0;}
        else {end=std::max(end,until);velocity=std::max(velocity,vel);}
    }
    void intention(int contour){if(!prepared)direction=contour;}
    void phrase(Tick first,Tick last,int contour){
        begin=first;end=last;
        if(count>0&&plannedBegin==begin&&plannedEnd==end)prepared=true;
        intention(contour);
    }
    std::array<float,2> target(Tick at,float energy,bool sustained,bool melodic,bool staticTone) {
        energy=std::clamp(energy,0.f,1.f);
        const bool shaped=valid&&end-begin>=musicaltime::quarter&&(sustained||melodic)&&!staticTone;
        if(!prepared||plannedBegin!=begin||plannedShaped!=shaped||at<lastQuery){
            const bool carry=count>0&&connectedAttack&&plannedBegin<begin&&shaped;
            const auto carried=carry?sample(at):std::array<float,2>{};
            count=0;shape=ExpressionShape::steady;
            if(shaped){
                if(melodic&&velocity>=100)shape=ExpressionShape::accentRelease;
                else if(end-begin>=8*musicaltime::quarter)shape=ExpressionShape::development;
                else if(direction>0)shape=ExpressionShape::crescendo;
                else if(direction<0)shape=ExpressionShape::diminuendo;
                else shape=ExpressionShape::swell;
            }
            auto point=[&](float phase,float d,float e){add(begin+Tick{static_cast<int64_t>(std::llround((end-begin).value*static_cast<double>(phase)))},{d,e});};
            switch(shape){
                case ExpressionShape::crescendo: point(0,-.7f,-.18f);point(.68f,.72f,.04f);point(1,.5f,-.08f);break;
                case ExpressionShape::diminuendo: point(0,.55f,.02f);point(.4f,.25f,0);point(1,-.8f,-.65f);break;
                case ExpressionShape::swell: point(0,-.65f,-.3f);point(.38f,.2f,0);point(.66f,.7f,.03f);point(1,-.6f,-.6f);break;
                case ExpressionShape::accentRelease: point(0,.85f,.08f);point(.15f,.45f,.04f);point(.55f,-.15f,-.1f);point(1,-.45f,-.4f);break;
                case ExpressionShape::development: point(0,-.45f,-.1f);point(.28f,.3f,.02f);point(.47f,.15f,-.04f);point(.74f,.8f,.04f);point(1,-.5f,-.6f);break;
                case ExpressionShape::steady:point(0,0,0);point(1,0,0);break;
            }
            if(carry&&count>0)points[0].value=carried;
            plannedBegin=begin;plannedEnd=end;plannedShaped=shaped;prepared=true;
        }else if(end!=plannedEnd){
            // A bound chord/legato extension must not renormalize its elapsed
            // phase or restart an attack. Continue from the exact current point.
            const auto current=sample(at);count=0;add(at,current);
            if(end>at){add(at+(end-at)/2,{current[0]*.5f,current[1]*.5f});add(end,{current[0]*.35f,current[1]*.35f});}
            plannedEnd=end;
        }
        lastQuery=at;const auto phrase=sample(at);
        // Energy is the unthinned musical intensity. Short articulations keep
        // their existing velocity; CC does not manufacture a per-hit mini swell.
        const float accent=std::clamp((velocity-80.f)/47.f,-1.f,1.f);
        const float base=.1f+.78f*energy+(shaped?.035f:.06f)*accent;
        const float breadth=staticTone?0.f:.14f+.1f*energy;
        const float expression=shaped?.82f+.16f*energy:.98f;
        return {std::clamp(base+breadth*phrase[0],0.f,1.f),
                std::clamp(expression+(melodic?.42f:.35f)*phrase[1],0.f,1.f)};
    }
private:
    std::array<Point,6> points{};int count=0;bool prepared=false,plannedShaped=false,connectedAttack=false;
    Tick plannedBegin{},plannedEnd{},lastQuery{};
    void add(Tick time,std::array<float,2> value){if(count&&time<=points[count-1].at){points[count-1]={time,value};return;}if(count<int(points.size()))points[count++]={time,value};}
    float slope(int i,int kind)const{
        auto secant=[&](int a){return (points[a+1].value[kind]-points[a].value[kind])/float((points[a+1].at-points[a].at).value);};
        if(i==0)return count>1?secant(0):0.f;
        if(i==count-1)return 0.f;
        const float a=secant(i-1),b=secant(i);if(a*b<=0)return 0;
        const float left=float((points[i].at-points[i-1].at).value),right=float((points[i+1].at-points[i].at).value);
        const float w1=2*right+left,w2=right+2*left;
        return (w1+w2)/(w1/a+w2/b);
    }
    std::array<float,2> sample(Tick time)const{
        if(!count)return {};
        if(time<=points[0].at)return points[0].value;
        if(time>=points[count-1].at)return points[count-1].value;
        int i=0;while(i+1<count&&time>points[i+1].at)++i;
        const float dt=float((points[i+1].at-points[i].at).value),u=float((time-points[i].at).value)/dt;
        const float h00=(2*u-3)*u*u+1,h10=((u-2)*u+1)*u,h01=(-2*u+3)*u*u,h11=(u-1)*u*u;
        std::array<float,2> value{};
        for(int k=0;k<2;++k){const float a=points[i].value[k],b=points[i+1].value[k];
            value[k]=std::clamp(h00*a+h10*dt*slope(i,k)+h01*b+h11*dt*slope(i+1,k),std::min(a,b),std::max(a,b));}
        return value;
    }
};
struct ExpressionChannel {
    std::array<float,2> value{};
    musicaltime::Tick at{};
    bool valid=false;
    static constexpr std::array<float,2> maxRate{.65f,.85f}; // normalized units / quarter, discontinuity guard
    std::array<float,2> approach(std::array<float,2> target,musicaltime::Tick time) {
        if(!valid||time<at){value=target;valid=true;}
        else {
            const float quarters=std::clamp(float((time-at).value)/musicaltime::ticksPerQuarter,0.f,1.f);
            for(int i=0;i<2;++i){const float limit=maxRate[i]*quarters;value[i]+=std::clamp(target[i]-value[i],-limit,limit);}
        }
        at=time;return value;
    }
};
// Controller interpolation only; this never schedules a musical onset/planning call.
inline constexpr musicaltime::Tick expressionPulse{60};
}
