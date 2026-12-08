#pragma once
#include "MusicalState.h"
#include "RoleRhythm.h"
#define STROMSCORE_HAS_MATERIAL_DEVELOPMENT 1

namespace stromscore::composition {
inline uint64_t musicalContent(const RoleRhythmSource& source)
{
    MaterialHash h;h.add(source.pedal);h.add(source.intervalCount);
    for(int i=0;i<source.intervalCount;++i)h.add(source.intervals[i]);
    for(const char* lane:{source.harmony,source.bass})for(int i=0;lane[i];++i)
        h.add(lane[i]=='X'||lane[i]=='x'?1:lane[i]=='-'?2:0);
    return h.value;
}
// Relative authored content, excluding source names/IDs, routing, velocity,
// register displacement and the current performer phase.
inline uint64_t musicalContent(const LayerFigure& source)
{
    MaterialHash h;h.add(source.period.value);h.add(source.count);
    if(source.unrestLow!=0.f||source.unrestHigh!=1.f||source.unrestBase){h.add(-1905);h.add(static_cast<int>(source.unrestLow*10000));h.add(static_cast<int>(source.unrestHigh*10000));h.add(source.unrestBase);}
    for(int i=0;i<source.count;++i){const auto& n=source.attacks[i];
        h.add(n.at.value);h.add(n.duration.value);h.add(n.pitch-source.attacks[0].pitch);
        h.add(static_cast<int>(n.reference));h.add(n.intent.function);h.add(n.intent.resolution);if(n.intent.targetEvent>=0){h.add(-1903);h.add(n.intent.targetEvent);}}
    return h.value;
}
inline uint64_t musicalContent(const AuthoredMotifSource& source)
{
    MaterialHash h;h.add(source.count);h.add(source.steps);h.add(source.num);h.add(source.den);
    if(source.unit!=musicaltime::sixteenth){h.add(-1904);h.add(source.unit.value);}
    for(int i=0;i<source.count;++i){h.add(source.pitches[i]-source.pitches[0]);h.add(source.at[i]);
        h.add(source.lengths[i]);h.add(source.functions[i]);
        h.add(source.functions[i]=='V'?source.targets[i]-source.pitches[0]:0);}
    return h.value;
}
struct MaterialExperience
{
    // Recency memory, not a catalog capacity. An evicted material remains eligible.
    struct Heard {MaterialReference material;int role=-1,uses=0;Tick occurrence{};uint64_t epoch=0,stamp=0;};
    std::array<Heard,64> heard{};uint64_t clock=0;
    struct StockChoice {uint64_t key=0;int selected=0;};
    mutable std::array<StockChoice,3> stock{};
    mutable bool introductionChosen=false;mutable uint32_t introduction=0;
    static MaterialReference canonical(MaterialReference ref)
    {
        if(!ref.content){MaterialHash h;h.add(static_cast<int>(ref.kind));h.add(ref.id);ref.content=h.value;}
        return ref;
    }
    static uint32_t draw(uint32_t seed,uint64_t content,int64_t position,uint32_t domain)
    {
        MaterialHash h;h.add(seed);h.add(static_cast<int64_t>(content));h.add(position);h.add(domain);
        auto x=h.value;x^=x>>30;x*=0xbf58476d1ce4e5b9ull;x^=x>>27;x*=0x94d049bb133111ebull;x^=x>>31;
        return static_cast<uint32_t>(x^(x>>32));
    }
    static double unit(uint32_t seed,uint64_t content,int64_t position,uint32_t domain)
    {return (static_cast<double>(draw(seed,content,position,domain))+1.)/4294967297.;}
    float preference(MaterialReference ref,int role,const MaterialDevelopmentPolicy& policy)const
    {
        ref=canonical(ref);
        for(const auto& item:heard)if(item.uses&&item.role==role&&sameMaterial(item.material,ref))
            return 1.f-(1.f-policy.leastReuseWeight)*std::min(item.uses,3)/3.f;
        return 1.f;
    }
    void observe(MaterialReference ref,int role,Tick occurrence,uint64_t epoch)
    {
        if(!ref.known())return;ref=canonical(ref);Heard* selected=nullptr;
        for(auto& item:heard)if(item.uses&&item.role==role&&sameMaterial(item.material,ref)){selected=&item;break;}
        if(!selected){selected=&heard[0];for(auto& item:heard)if(!item.uses||item.stamp<selected->stamp){selected=&item;if(!item.uses)break;}
            *selected={ref,role,0,occurrence,epoch,0};}
        if(selected->uses&&selected->occurrence==occurrence&&selected->epoch==epoch)return;
        selected->uses=std::min(selected->uses+1,3);selected->occurrence=occurrence;selected->epoch=epoch;selected->stamp=++clock;
    }
};
}
