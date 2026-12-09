#pragma once
namespace stromscore {
// Existing musical roles keep their identities. Colours are additional performers,
// not entries in the six-part scene/texture policy or another composition clock.
inline constexpr int kNumBaseLayers=6,kNumLayers=10,kNumBaseOutputs=9,kNumOutputs=13,kNumRanges=11;
enum Layer { kFlaeche=0,kBass,kArp,kAkzent,kGegenstimme,kMelodie,kPiano,kHorns,kTrumpets,kLowBrass };
enum Output { OutPadLong=0,OutPadShort,OutBassLong,OutBassShort,OutArp,OutTupfer,OutStich,OutCounter,OutMelody,OutPiano,OutHorns,OutTrumpets,OutLowBrass };
inline constexpr int kOutputLayer[kNumOutputs]={kFlaeche,kFlaeche,kBass,kBass,kArp,kAkzent,kAkzent,kGegenstimme,kMelodie,kPiano,kHorns,kTrumpets,kLowBrass};
inline constexpr int kOutputRange[kNumOutputs]={0,0,1,1,2,3,5,4,6,7,8,9,10};
inline constexpr int kDefaultChannel[kNumOutputs]={1,2,3,4,5,6,7,8,9,11,12,13,14};
}
