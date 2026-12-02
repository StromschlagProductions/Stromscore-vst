#pragma once
#include "MusicalTime.h"
#include "ExpressionGestures.generated.h"
#include <algorithm>
#include <array>
#include <cmath>

namespace stromscore::composition {
enum class ExpressionShape { steady, crescendo, diminuendo, swell, accentRelease, development };
enum class ExpressionReason { firstThought, phraseBoundary, continuedThought, pedal, shortArticulation, recordedLimit };
// One bounded musical interpreter, fed by actual note claims and existing plans.
// No XYZ/energy input. Measured values are mapped directly into the user's ranges.
struct ExpressionGesture {
    using Tick=musicaltime::Tick;
    Tick begin{},end{};
    int direction=0;
    bool valid=false;
    ExpressionShape shape=ExpressionShape::steady;
    void role(int output){roleKey=output;}
    void released(uint64_t dispatch){releasedIn=dispatch;}
    bool releasedAt(uint64_t dispatch)const{return valid&&releasedIn==dispatch;}
    void attack(Tick at,Tick until,int /*velocity*/,bool connected,bool physical=true,bool freshRole=false){
        const bool anotherTime=!valid||at!=lastAttack;
        if(!valid||at<lastAttack){begin=at;end=until;noteBegin=at;noteEnd=until;curve={};onset={};}
        if(anotherTime){
            articulated=physical&&(!connected||freshRole);releaseEligible=physical&&!connected;linked=connected&&!freshRole;noteBegin=at;noteEnd=until;
            if(!planned&&(!connected||freshRole)){begin=at;end=until;}
            if(articulated)pendingArticulation=true;
        }else noteEnd=std::max(noteEnd,until);
        if(connected)end=std::max(end,until);else if(!planned)end=until;
        lastAttack=at;valid=true;
    }
    void intention(int contour){direction=contour;}
    void phrase(Tick first,Tick last,int contour){begin=first;end=last;direction=contour;planned=true;}
    std::array<float,2> target(Tick at,bool sustained,bool melodic,bool pedal){
        const bool shaped=valid&&(sustained||melodic)&&!pedal&&end-begin>=musicaltime::quarter;
        const bool newThought=!curve.source||begin!=thoughtBegin||at<lastQuery||shaped!=wasShaped||pedal!=wasPedal;
        const bool extension=!newThought&&at>=curve.end&&end>curve.end;
        if(newThought||extension){
            const bool connected=curve.source&&linked&&at>=curve.begin;
            const auto carry=curve.source?curve.sample(at):std::array<float,2>{};
            why=pedal?ExpressionReason::pedal:!shaped?ExpressionReason::shortArticulation:
                extension?ExpressionReason::continuedThought:curve.source?ExpressionReason::phraseBoundary:ExpressionReason::firstThought;
            const auto& preferred=choose(shaped,melodic,pedal,end-at);
            const RecordedExpression* selected=&preferred;
            // Do not turn a repeated crescendo into a compensating hump back
            // to its starting value. Pick a recorded reachable target; if both
            // rises are already exhausted, a real recession allows a new bow.
            if(connected&&preferred.kind==RecordedExpressionKind::crescendo&&preferred.points[preferred.count-1].value[0]<=carry[0]){
                selected=expressionRef12003.points[expressionRef12003.count-1].value[0]>carry[0]?&expressionRef12003:&expressionRef12002;
                why=ExpressionReason::recordedLimit;
            }else if(connected&&preferred.kind==RecordedExpressionKind::diminuendo&&preferred.points[preferred.count-1].value[0]>=carry[0]){
                selected=&expressionRef12001;why=ExpressionReason::recordedLimit;
            }
            const auto& source=*selected;
            shape=source.kind==RecordedExpressionKind::crescendo?ExpressionShape::crescendo:
                source.kind==RecordedExpressionKind::diminuendo?ExpressionShape::diminuendo:
                source.kind==RecordedExpressionKind::swell?ExpressionShape::swell:
                source.kind==RecordedExpressionKind::accentRelease?ExpressionShape::accentRelease:
                source.kind==RecordedExpressionKind::steady?ExpressionShape::steady:ExpressionShape::development;
            curve.start(source,at,std::max(at+Tick{1},end),connected,carry);
            thoughtBegin=begin;wasShaped=shaped;wasPedal=pedal;++serial;
            // The chosen phrase already contains its recorded entry: never double it.
            bool recordedEntry=false;for(int n=1;n<source.count;++n)recordedEntry|=source.cc11Phrase&&source.points[n].value[1]>source.points[0].value[1];
            pendingArticulation=articulated&&!recordedEntry;onset={};
        }
        if(pendingArticulation){
            if(shaped&&noteEnd-noteBegin>=2*musicaltime::quarter){
                const auto& ref=expressionRef12007;const Tick span{static_cast<int64_t>(std::llround(ref.quarters*musicaltime::ticksPerQuarter))};
                onset.start(ref,noteBegin,std::min(noteEnd,noteBegin+span),false,{});
            }
            pendingArticulation=false;
        }
        auto value=curve.sample(at);
        // Independent note articulation, only for a real detached long onset.
        // Delta is the measured CC11 entry-to-body difference, not another swell.
        if(shaped&&onset.source&&at>=onset.begin&&at<onset.end)
            value[1]+=onset.sample(at)[1]-onset.source->points[onset.source->count-1].value[1];
        // A known detached long note can close inside a larger thought. Bound
        // notes/anchors never get a per-chord release dip; the library keeps its envelope.
        if(shaped&&releaseEligible&&noteEnd-noteBegin>=2*musicaltime::quarter&&noteEnd<end){
            const auto& ref=expressionRef12008;const Tick span{static_cast<int64_t>(std::llround(ref.quarters*musicaltime::ticksPerQuarter))};
            const auto first=std::max(noteBegin,noteEnd-span);
            if(at>=first&&at<noteEnd){Curve release;release.start(ref,first,noteEnd,false,{});value[1]+=release.sample(at)[1]-ref.points[0].value[1];}
        }
        lastQuery=at;
        for(auto& v:value)v=std::clamp(v,0.f,1.f);
        return value;
    }
    int referenceId()const{return curve.source?curve.source->id:0;}
    ExpressionReason reason()const{return why;}
    int generation()const{return serial;}
    Tick curveBegin()const{return curve.begin;}
    Tick curveEnd()const{return curve.end;}
    int articulationReferenceId()const{return onset.source?onset.source->id:0;}
    Tick articulationBegin()const{return onset.begin;}
    Tick articulationEnd()const{return onset.end;}
    Tick actualNoteBegin()const{return noteBegin;}
    Tick actualNoteEnd()const{return noteEnd;}
private:
    struct Curve {
        const RecordedExpression* source=nullptr;Tick begin{},end{};std::array<float,2> join{};
        void start(const RecordedExpression& ref,Tick first,Tick last,bool connected,std::array<float,2> value){
            source=&ref;begin=first;end=last;
            for(int k=0;k<2;++k)join[k]=connected?value[k]-((k==1&&!ref.cc11Phrase)?ref.points[ref.count-1].value[k]:ref.points[0].value[k]):0.f;
        }
        float tangent(int i,int kind)const{
            auto secant=[&](int n){return (source->points[n+1].value[kind]-source->points[n].value[kind])/(source->points[n+1].phase-source->points[n].phase);};
            if(i==0)return secant(0);if(i==source->count-1)return 0;
            const float a=secant(i-1),b=secant(i);if(a*b<=0)return 0;
            const float left=source->points[i].phase-source->points[i-1].phase,right=source->points[i+1].phase-source->points[i].phase;
            const float w1=2*right+left,w2=right+2*left;return (w1+w2)/(w1/a+w2/b);
        }
        std::array<float,2> sample(Tick time)const{
            if(!source)return {};
            const float phase=std::clamp(float((time-begin).value)/float(std::max<int64_t>(1,(end-begin).value)),0.f,1.f);
            int i=0;while(i+1<source->count-1&&phase>source->points[i+1].phase)++i;
            const auto& a=source->points[i];const auto& b=source->points[i+1];const float dt=b.phase-a.phase,u=std::clamp((phase-a.phase)/dt,0.f,1.f);
            std::array<float,2> value{};
            for(int k=0;k<2;++k){const float h00=(2*u-3)*u*u+1,h10=((u-2)*u+1)*u,h01=(-2*u+3)*u*u,h11=(u-1)*u*u;
                const auto measured=std::clamp(h00*a.value[k]+h10*dt*tangent(i,k)+h01*b.value[k]+h11*dt*tangent(i+1,k),std::min(a.value[k],b.value[k]),std::max(a.value[k],b.value[k]));
                // A connected thought starts at the last value and reaches the
                // recorded endpoint. Extensions NEVER multiply the motion away.
                const auto contextual=(k==1&&!source->cc11Phrase)?source->points[source->count-1].value[k]:measured;
                value[k]=contextual+join[k]*(1-phase);
            }
            return value;
        }
    } curve,onset;
    Tick thoughtBegin{},noteBegin{},noteEnd{},lastAttack{},lastQuery{};
    bool releaseEligible=false,linked=false,planned=false,articulated=false,pendingArticulation=false,wasShaped=false,wasPedal=false;
    uint64_t releasedIn=~uint64_t{0};
    int roleKey=0,serial=0;ExpressionReason why=ExpressionReason::firstThought;
    const RecordedExpression& choose(bool shaped,bool melodic,bool pedal,Tick duration)const{
        if(!shaped||pedal)return expressionRef12011;
        // Selection is a musical rule over real phrase duration/contour and role,
        // not an energy-to-volume curve. No extra random-number state.
        if(direction>0)return (duration<=4*musicaltime::quarter?expressionRef12003:expressionRef12001);
        if(direction<0)return ((roleKey+serial)%2?expressionRef12002:expressionRef12012);
        if(melodic&&duration<=4*musicaltime::quarter)return expressionRef12010;
        if(melodic&&duration<=8*musicaltime::quarter)return expressionRef12009;
        if(duration>=16*musicaltime::quarter&&(roleKey+serial)%3==0)return expressionRef12004;
        return ((roleKey+serial)%2?expressionRef12005:expressionRef12006);
    }
};
struct ExpressionChannel {
    std::array<float,2> value{};musicaltime::Tick at{};bool valid=false;
    static constexpr std::array<float,2> maxRate{.65f,.85f}; // retained discontinuity guard, normalized units/quarter
    std::array<float,2> approach(std::array<float,2> target,musicaltime::Tick time){
        if(!valid||time<at){value=target;valid=true;}
        else{const float quarters=std::clamp(float((time-at).value)/musicaltime::ticksPerQuarter,0.f,1.f);
            for(int i=0;i<2;++i){const float limit=maxRate[i]*quarters;value[i]+=std::clamp(target[i]-value[i],-limit,limit);}}
        at=time;return value;
    }
};
inline constexpr musicaltime::Tick expressionPulse{60};
}
