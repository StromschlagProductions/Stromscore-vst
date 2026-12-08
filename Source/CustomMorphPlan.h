#pragma once
#include "CustomIdentity.h"
#include "MusicalTransitions.generated.h"
#include <vector>
namespace stromscore::composition {
// Derived off-thread from the complete saved progression. Family indices refer
// to the same validated colour-voice descriptions used by the stock performer.
struct CustomHarmonicSlot {
 Chord chord{};int family=-1,first=0,last=0;
 int type(float t)const{
  if(family<0)return chord.type;const auto& f=morphing::families[family];
  const int at=first+static_cast<int>(std::lround((last-first)*t));return f.colours[at];
 }
};
struct CustomHarmonicMorph {
 int count=0;std::array<CustomHarmonicSlot,kCatalogChordSlots> slots{};
};
// Prepared musical texture intentions, not another clock, voice or composition.
struct CustomMorphRequest {
 uint64_t relation=0,from=0,to=0;
 morphing::StockStyle style{BassAuto,PadAuto,ArpAuto,0};
 CustomHarmonicMorph harmony;std::array<int,kCatalogChordSlots> colours{};
 std::array<float,4> coordinates{};
 std::array<morphing::StockStyle,3> states{};
 CustomMorphRequest at(float x,float y)const{
  if(!relation)return {};const float dx=coordinates[2]-coordinates[0],dy=coordinates[3]-coordinates[1],len=dx*dx+dy*dy;if(len<=0)return {};
  const float t=std::clamp(((x-coordinates[0])*dx+(y-coordinates[1])*dy)/len,0.f,1.f),ex=x-coordinates[0]-t*dx,ey=y-coordinates[1]-t*dy;
  if(ex*ex+ey*ey>len*morphing::radiusRatio)return {};auto result=*this;result.style=states[std::min(2,static_cast<int>(t*3))];
  for(int i=0;i<harmony.count;++i)result.colours[i]=harmony.slots[i].type(t);return result;
 }
 bool operator==(const CustomMorphRequest& r)const{
  if(harmony.count!=r.harmony.count||colours!=r.colours||relation!=r.relation||from!=r.from||to!=r.to||coordinates!=r.coordinates||style.bass!=r.style.bass||style.pad!=r.style.pad||style.arp!=r.style.arp||style.rhythm!=r.style.rhythm)return false;
  for(int i=0;i<3;++i)if(states[i].bass!=r.states[i].bass||states[i].pad!=r.states[i].pad||states[i].arp!=r.states[i].arp||states[i].rhythm!=r.states[i].rhythm)return false;return true;
 }
 bool operator!=(const CustomMorphRequest& r)const{return !(*this==r);}
};
struct CustomMorphEdge {int from=0,to=0;uint64_t id=0;std::array<morphing::StockStyle,3> states{};CustomHarmonicMorph harmony;};
struct CustomMorphPreparation {bool harmonyEnabled=true;uint64_t fingerprint=0;std::vector<CustomMorphEdge> edges;};
template<class Points> uint64_t customMorphFingerprint(const Points& points,int version=2){
 MaterialHash h;h.add(version);h.add(static_cast<int64_t>(points.size()));
 for(const auto& p:points){h.add(p.material.id);if(version>=2)h.add(customIdentityHash(p.material));uint32_t x=0,y=0;std::memcpy(&x,&p.x,4);std::memcpy(&y,&p.y,4);h.add(x);h.add(y);}return h.value?h.value:1;
}
inline bool simpleMorphBass(const CustomIdentity& f){
 if(!f.valid()||(f.explicitStyles&2u)||f.idea.sequences[0]||f.idea.layers[2]||f.idea.layers[3]||f.rhythms[2]||f.rhythms[3])return false;
 for(int o:{2,3})if(f.performed[o].kind!=MaterialKind::none&&f.performed[o].kind!=MaterialKind::stockBass)return false;
 const int b=f.idea.bass;if(b!=BassHeld&&b!=BassHalf&&b!=BassQuarter&&b!=BassEighth)return false;
 return (f.performed[2].kind==MaterialKind::stockBass||f.performed[3].kind==MaterialKind::stockBass);
}
inline bool simpleMorphPad(const CustomIdentity& f){
 if(!f.valid()||(f.explicitStyles&1u)||f.idea.layers[0]||f.idea.layers[1]||f.rhythms[0]||f.rhythms[1])return false;
 for(int o:{0,1})if(f.performed[o].kind!=MaterialKind::none&&f.performed[o].kind!=MaterialKind::stockPad)return false;
 // A hash is not a licence to discard source-authored held-voice geometry.
 if(const auto* source=findHarmonyTemplate(f.harmony.source))for(const auto& v:source->voicings)if(v.count||v.heldCount)return false;
 return f.idea.pad>PadAuto&&f.idea.pad<kNumPadPatterns&&(f.performed[0].kind==MaterialKind::stockPad||f.performed[1].kind==MaterialKind::stockPad);
}
// A harmonic relationship never overrides an independently authored component,
// pedal, sequence, register geometry or manually captured pad performance.
inline bool simpleMorphHarmony(const CustomIdentity& f){
 if(!simpleMorphPad(f)||!validLockedHarmony(f.harmony))return false;
 for(int id:f.idea.layers)if(id)return false;
 for(int id:f.idea.sequences)if(id)return false;
 for(const auto& use:f.performed)if(use.kind==MaterialKind::pedal||use.kind==MaterialKind::harmonicAnchor)return false;
 return true;
}
inline CustomHarmonicMorph prepareCustomHarmony(const CustomIdentity& a,const CustomIdentity& b){
 CustomHarmonicMorph result;if(!simpleMorphHarmony(a)||!simpleMorphHarmony(b)||a.harmony.count!=b.harmony.count)return result;
 bool changes=false;
 for(int i=0;i<a.harmony.count;++i){const auto& x=a.harmony.chords[i];const auto& y=b.harmony.chords[i];
  // Same ordered harmonic anchors AND durations establish an exact phase map.
  // Unequal timelines/root or slash-bass functions retain the regular entrance.
  if(x.root!=y.root||x.bass!=y.bass||!sameChordSpan(x,y))return {};
  auto& slot=result.slots[i];slot.chord=x;if(x.type==y.type)continue;
  bool found=false;
  for(size_t n=0;n<std::size(morphing::families)&&!found;++n){const auto& f=morphing::families[n];if(f.operation!=morphing::Operation::colourVoice)continue;
   int first=-1,last=-1;for(int j=0;j<f.colourCount;++j){if(f.colours[j]==x.type)first=j;if(f.colours[j]==y.type)last=j;}
   if(first>=0&&last>=0){slot.family=static_cast<int>(n);slot.first=first;slot.last=last;found=true;}
  }
  if(!found)return {};changes=true;
 }
 if(changes)result.count=a.harmony.count;return result;
}
// Off audio thread only. Local nearest neighbours, at most three candidates per
// point, not an all-pairs musical cross-product. Actual stored sources decide.
template<class Points> CustomMorphPreparation prepareCustomMorph(const Points& points,bool harmonics=true,int fingerprintVersion=2){
 CustomMorphPreparation plan;plan.harmonyEnabled=harmonics;plan.fingerprint=customMorphFingerprint(points,fingerprintVersion);
 for(int i=0;i<static_cast<int>(points.size());++i){std::vector<std::pair<float,int>> near;
  for(int j=0;j<static_cast<int>(points.size());++j)if(i!=j){const float dx=points[j].x-points[i].x,dy=points[j].y-points[i].y,d=dx*dx+dy*dy;if(d>0)near.emplace_back(d,j);}
  std::sort(near.begin(),near.end());for(int n=0;n<std::min(3,static_cast<int>(near.size()));++n){const int j=near[n].second;bool seen=false;for(const auto& e:plan.edges)seen|=(e.from==i&&e.to==j)||(e.from==j&&e.to==i);if(seen)continue;
   const auto& a=points[i].material;const auto& b=points[j].material;const bool bass=simpleMorphBass(a)&&simpleMorphBass(b)&&a.idea.bass!=b.idea.bass;
   const bool pad=simpleMorphPad(a)&&simpleMorphPad(b)&&a.idea.pad!=b.idea.pad;const auto harmony=harmonics?prepareCustomHarmony(a,b):CustomHarmonicMorph{};if(!bass&&!pad&&!harmony.count)continue;
   CustomMorphEdge e;e.harmony=harmony;e.from=i;e.to=j;MaterialHash id;id.add(plan.fingerprint);id.add(i);id.add(j);e.id=id.value?id.value:1;
   for(auto& state:e.states)state={BassAuto,PadAuto,ArpAuto,0};
   if(bass){e.states[0].bass=a.idea.bass;e.states[2].bass=b.idea.bass;
    // Reuse the accepted held/half/native stock development, with the actually
    // heard destination articulation instead of inventing a new pitch figure.
    e.states[1].bass=(a.idea.bass==BassHeld||b.idea.bass==BassHeld)?BassHalf:(a.idea.bass==BassEighth||b.idea.bass==BassEighth)?BassQuarter:BassHalf;}
   if(pad){e.states[0].pad=a.idea.pad;e.states[1].pad=a.idea.pad;e.states[2].pad=b.idea.pad;}
   plan.edges.push_back(e);
  }
 }return plan;
}
// Allocation-free query against an immutable, already validated field snapshot.
template<class Points> CustomMorphRequest queryCustomMorph(const Points& points,const CustomMorphPreparation& plan,int owner,float x,float y){
 CustomMorphRequest result;if(!plan.fingerprint||owner<0||owner>=static_cast<int>(points.size()))return result;float best=1e20f;
 for(const auto& e:plan.edges){if(e.from<0||e.to<0||e.from>=static_cast<int>(points.size())||e.to>=static_cast<int>(points.size())||(e.from!=owner&&e.to!=owner))continue;const auto& a=points[e.from];const auto& b=points[e.to];
  const float dx=b.x-a.x,dy=b.y-a.y,len=dx*dx+dy*dy;if(len<=0)continue;const float t=std::clamp(((x-a.x)*dx+(y-a.y)*dy)/len,0.f,1.f);
  const float ex=x-a.x-t*dx,ey=y-a.y-t*dy,d=ex*ex+ey*ey;
  if(d>len*morphing::radiusRatio||d>=best)continue;best=d;
  result.relation=e.id;result.from=a.material.id;result.to=b.material.id;result.coordinates={a.x,a.y,b.x,b.y};result.states=e.states;result.harmony=e.harmony;result=result.at(x,y);
 }return result;
}
}
