#pragma once
#include <type_traits>
#include <cstddef>
#include <utility>
// Historical feature experiments isolate their own change with an explicit
// composition policy. The production defaults are tested by MotifReprise,
// MotifWindowRegression, the actual processor and the 126-case musical audit.
// SFINAE lets the same offline probe compile against its pinned historical headers;
// this helper is never included by the plugin or the composition engine.
template<class Settings,class=void>struct HasMotifEstablishment:std::false_type{};
template<class Settings>struct HasMotifEstablishment<Settings,std::void_t<
    decltype(std::declval<Settings>().policy.motif.establishOriginal),
    decltype(std::declval<Settings>().policy.popHooks.recurrence.preserveContour)>>:std::true_type{};
// Keep these isolated historical feature controls out of later Morphing corridors.
// Raw current-production Morphing is independently checked by its full suites.
template<class Settings,class=void>struct HasHistoricalMorphing:std::false_type{};
template<class Settings>struct HasHistoricalMorphing<Settings,std::void_t<decltype(std::declval<Settings>().musicalMorphing)>>:std::true_type{};
template<class Settings>inline void pinMotifExperiment(Settings& s)
{
    if constexpr(HasHistoricalMorphing<Settings>::value)s.musicalMorphing=false;
    if constexpr(HasMotifEstablishment<Settings>::value)
    {
        s.policy.motif.establishOriginal=false;s.policy.motif.preserveContour=false;
        s.policy.popHooks.recurrence.establishOriginal=false;s.policy.popHooks.recurrence.preserveContour=false;
    }
}

// Older feature snapshots do not yet contain later out-of-scope policies.
template<class S,class=void>struct HasHistorical_popHooks:std::false_type{};
template<class S>struct HasHistorical_popHooks<S,std::void_t<decltype(std::declval<S>().policy.popHooks.enabled)>>:std::true_type{};
template<class S>inline void disableHistorical_popHooks(S& s){if constexpr(HasHistorical_popHooks<S>::value)s.policy.popHooks.enabled=false;}
template<class S,class=void>struct HasHistorical_bass:std::false_type{};
template<class S>struct HasHistorical_bass<S,std::void_t<decltype(std::declval<S>().policy.bass.enabled)>>:std::true_type{};
template<class S>inline void disableHistorical_bass(S& s){if constexpr(HasHistorical_bass<S>::value)s.policy.bass.enabled=false;}
template<class S,class=void>struct HasHistorical_rhythm:std::false_type{};
template<class S>struct HasHistorical_rhythm<S,std::void_t<decltype(std::declval<S>().policy.rhythm.enabled)>>:std::true_type{};
template<class S>inline void disableHistorical_rhythm(S& s){if constexpr(HasHistorical_rhythm<S>::value)s.policy.rhythm.enabled=false;}
template<class S,class=void>struct HasHistorical_chords:std::false_type{};
template<class S>struct HasHistorical_chords<S,std::void_t<decltype(std::declval<S>().policy.chords.enabled)>>:std::true_type{};
template<class S>inline void disableHistorical_chords(S& s){if constexpr(HasHistorical_chords<S>::value)s.policy.chords.enabled=false;}

template<class S,class=void>struct HasHistoricalVariants:std::false_type{};
template<class S>struct HasHistoricalVariants<S,std::void_t<decltype(std::declval<S>().policy.motif.variations)>>:std::true_type{};
template<class S>inline void pinHistoricalRhythmVariants(S& s){
 if constexpr(HasHistoricalVariants<S>::value){
  using V=std::decay_t<decltype(s.policy.motif.variations[0])>;
  for(std::size_t i=0;i<s.policy.motif.variations.size();++i)s.policy.motif.variations[i]=static_cast<V>(i%2);
 }
}
