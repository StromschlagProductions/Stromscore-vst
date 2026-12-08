#pragma once
#include "CompositionPolicy.h"

namespace stromscore::composition
{
// Only immutable, compiled bindings are indexed. Runtime/custom policy arrays
// retain their original linear lookup, including duplicate/order semantics.
namespace bindingLookup
{
struct Entry {int id,index;};
constexpr int key(const HarmonicLayerBinding& b){return b.harmonyId;}
constexpr int key(const FigureHarmonyBinding& b){return b.id;}
template<class B,size_t N> constexpr auto prepare(const B (&bindings)[N])
{
    std::array<Entry,N> result{};
    for(size_t i=0;i<N;++i){const Entry entry{key(bindings[i]),static_cast<int>(i)};size_t j=i;
        while(j&&result[j-1].id>entry.id){result[j]=result[j-1];--j;}result[j]=entry;}
    return result;
}
template<size_t N> constexpr bool unique(const std::array<Entry,N>& index)
{for(size_t i=1;i<N;++i)if(index[i-1].id==index[i].id)return false;return true;}
inline constexpr auto herrmann=prepare(composition::herrmann::harmonies);
inline constexpr auto goldsmith=prepare(composition::goldsmith::harmonies);
inline constexpr auto darkSequences=prepare(darkSynth::harmonies);
inline constexpr auto americanaLayers=prepare(composition::americana::harmonies);
inline constexpr auto xmasLayers=prepare(composition::xmas::harmonies);
inline constexpr auto shoreLayers=prepare(composition::shore::harmonies);
inline constexpr auto goldSequences=prepare(composition::goldsmith::sequenceHarmonies);
static_assert(unique(americanaLayers)&&unique(xmasLayers)&&unique(shoreLayers)&&unique(herrmann)&&unique(goldsmith)&&unique(darkSequences)&&unique(goldSequences));
template<class B> struct Result {bool indexed=false;const B* value=nullptr;};
template<class B,size_t N> inline Result<B> find(const B* bindings,const std::array<Entry,N>& index,int id)
{
    size_t lo=0,hi=N;while(lo<hi){const auto mid=lo+(hi-lo)/2;if(index[mid].id<id)lo=mid+1;else hi=mid;}
    return {true,lo<N&&index[lo].id==id?bindings+index[lo].index:nullptr};
}
}
inline bindingLookup::Result<HarmonicLayerBinding> indexedLayerBinding(const LayerPolicy& p,int id)
{
    if(p.harmonies==americana::harmonies&&p.harmonyCount==static_cast<int>(std::size(americana::harmonies)))return bindingLookup::find(p.harmonies,bindingLookup::americanaLayers,id);
    if(p.harmonies==xmas::harmonies&&p.harmonyCount==static_cast<int>(std::size(xmas::harmonies)))return bindingLookup::find(p.harmonies,bindingLookup::xmasLayers,id);
    if(p.harmonies==shore::harmonies&&p.harmonyCount==static_cast<int>(std::size(shore::harmonies)))return bindingLookup::find(p.harmonies,bindingLookup::shoreLayers,id);
    if(p.harmonies==herrmann::harmonies&&p.harmonyCount==static_cast<int>(std::size(herrmann::harmonies)))return bindingLookup::find(p.harmonies,bindingLookup::herrmann,id);
    if(p.harmonies==goldsmith::harmonies&&p.harmonyCount==static_cast<int>(std::size(goldsmith::harmonies)))return bindingLookup::find(p.harmonies,bindingLookup::goldsmith,id);
    return {};
}
inline bindingLookup::Result<FigureHarmonyBinding> indexedSequenceBinding(const SequencePolicy& p,int id)
{
    if(p.harmonies==darkSynth::harmonies&&p.harmonyCount==static_cast<int>(std::size(darkSynth::harmonies)))return bindingLookup::find(p.harmonies,bindingLookup::darkSequences,id);
    if(p.harmonies==goldsmith::sequenceHarmonies&&p.harmonyCount==static_cast<int>(std::size(goldsmith::sequenceHarmonies)))return bindingLookup::find(p.harmonies,bindingLookup::goldSequences,id);
    return {};
}
}
