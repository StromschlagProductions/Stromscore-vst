#pragma once
#include "DrumSequencer.h"
#include <juce_core/juce_core.h>
#include <mutex>
class DrumState {
 static_assert(std::atomic<uint64_t>::is_always_lock_free,"Drum snapshots require lock-free 64-bit atomics");
public:
 struct Document {stromscore::drums::Settings settings;std::array<juce::String,stromscore::drums::tracks> names;
  Document(){for(int i=0;i<stromscore::drums::tracks;++i)names[i]=stromscore::drums::defaultNames[i];}};
 DrumState(){publish(Document{});}
 uint32_t revision()const{return generation.load(std::memory_order_acquire);}
 bool outputEnabled()const{return enabled.load();}
 // A bounded seqlock read: audio never waits for a writer or retries in a loop.
 bool tryRead(stromscore::drums::Settings& result,uint32_t& seen)const {
  const auto before=revision();if(before==seen)return true;if(before&1u)return false;
  stromscore::drums::Settings s;s.enabled=enabled.load();s.channel=channel.load();s.length=length.load();
  for(int i=0;i<stromscore::drums::tracks;++i){s.lanes[i].note=notes[i].load();s.lanes[i].velocity=velocity[i].load();s.lanes[i].mute=mutes[i].load();s.lanes[i].steps=steps[i].load();for(int word=0;word<4;++word){const auto data=stepVelocity[i][word].load();for(int j=0;j<8;++j)s.lanes[i].stepVelocity[word*8+j]=uint8_t(data>>(j*8));}}
  if(revision()!=before)return false;result=s;seen=before;return true;
 }
 Document document()const{std::lock_guard<std::mutex> lock(writer);return stored;}
 template<class Edit>void edit(Edit edit){std::lock_guard<std::mutex> lock(writer);auto next=stored;edit(next);publish(next);}
 void replace(const Document& d){std::lock_guard<std::mutex> lock(writer);publish(d);}
private:
 void publish(Document d){using namespace stromscore::drums;
  d.settings.channel=std::clamp(d.settings.channel,1,16);d.settings.length=d.settings.length==32?32:16;
  for(int i=0;i<tracks;++i){auto& lane=d.settings.lanes[i];lane.note=std::clamp(lane.note,0,127);lane.velocity=std::clamp(lane.velocity,1,127);
   for(int j=0;j<maxSteps;++j){if(lane.step(j)>2)lane.setStep(j,0);lane.stepVelocity[j]=std::min<uint8_t>(127,lane.stepVelocity[j]);}d.names[i]=d.names[i].substring(0,32);}
  generation.fetch_add(1,std::memory_order_acq_rel);
  enabled.store(d.settings.enabled);channel.store(d.settings.channel);length.store(d.settings.length);
  for(int i=0;i<tracks;++i){notes[i].store(d.settings.lanes[i].note);velocity[i].store(d.settings.lanes[i].velocity);mutes[i].store(d.settings.lanes[i].mute);steps[i].store(d.settings.lanes[i].steps);for(int word=0;word<4;++word){uint64_t data=0;for(int j=0;j<8;++j)data|=uint64_t(d.settings.lanes[i].stepVelocity[word*8+j])<<(j*8);stepVelocity[i][word].store(data);}}
  stored=std::move(d);generation.fetch_add(1,std::memory_order_release);
 }
 mutable std::mutex writer;Document stored;
 std::atomic<uint32_t> generation{0};std::atomic<bool> enabled{false};std::atomic<int> channel{10},length{16};
 std::array<std::atomic<int>,12> notes{},velocity{};std::array<std::atomic<bool>,12> mutes{};std::array<std::atomic<uint64_t>,12> steps{};std::array<std::array<std::atomic<uint64_t>,4>,12> stepVelocity{};
};
