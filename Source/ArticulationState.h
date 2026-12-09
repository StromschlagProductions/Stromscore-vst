#pragma once
#define STROMSCORE_HAS_ARTICULATIONS 1
#include "Articulation.h"
#include <juce_core/juce_core.h>
#include <mutex>
// Non-audio document; audio keeps its previous coherent bank on publication overlap.
class ArticulationState {
public:
 struct Document{stromscore::articulation::Bank settings;std::array<juce::String,3> names{{"ARO Foundations Horns","ARO Foundations Trumpets","ARO Foundations Low Brass"}};
  Document(){for(auto& c:settings)for(int i=0;i<stromscore::articulation::count;++i)c.keys[i]=i;} // User-confirmed factory data; never a musical-core default.
 };
 ArticulationState(){replace(Document{});}
 Document document()const{std::lock_guard<std::mutex> lock(writer);return stored;}
 bool replace(const Document& next){for(const auto& c:next.settings)if(!c.valid())return false;
  std::lock_guard<std::mutex> lock(writer);generation.fetch_add(1);
  for(int i=0;i<3;++i){const auto& c=next.settings[i];uint64_t keys=0;for(int n=0;n<7;++n)keys|=uint64_t(uint8_t(c.keys[n]))<<(8*n);
   keyWords[i].store(keys);optionWords[i].store(uint64_t(c.automatic)|(uint64_t(c.preservesHeld)<<1)|(uint64_t(c.switchingVerified)<<2)|(uint64_t(c.leadMs)<<3)|(uint64_t(c.pulseMs)<<13)|(uint64_t(c.velocity)<<23)|(uint64_t(c.holdSwitch)<<30));}
  stored=next;generation.fetch_add(1,std::memory_order_release);return true;
 }
 bool tryRead(stromscore::articulation::Bank& result,uint32_t& seen)const{
  const auto before=generation.load(std::memory_order_acquire);if(before==seen)return true;if(before&1)return false;
  stromscore::articulation::Bank bank;for(int i=0;i<3;++i){const auto keys=keyWords[i].load(),v=optionWords[i].load();auto& c=bank[i];
   for(int n=0;n<7;++n)c.keys[n]=int8_t(uint8_t(keys>>(8*n))); // 128..254 are never published; FF means unassigned.
   for(int n=0;n<7;++n)if(uint8_t(keys>>(8*n))!=255)c.keys[n]=uint8_t(keys>>(8*n));
   c.automatic=v&1;c.preservesHeld=(v>>1)&1;c.switchingVerified=(v>>2)&1;c.leadMs=(v>>3)&1023;c.pulseMs=(v>>13)&1023;c.velocity=(v>>23)&127;c.holdSwitch=(v>>30)&1;}
  if(generation.load(std::memory_order_acquire)!=before)return false;result=bank;seen=before;return true;
 }
 static juce::ValueTree profile(const stromscore::articulation::Config& c,juce::String name){
  juce::ValueTree t("INSTRUMENT");t.setProperty("schema",1,nullptr);t.setProperty("name",name,nullptr);t.setProperty("auto",c.automatic,nullptr);t.setProperty("preservesHeld",c.preservesHeld,nullptr);t.setProperty("switchingVerified",c.switchingVerified,nullptr);
  t.setProperty("mappingSource","Eigene Instrumentenzuordnung; Umschaltverhalten separat pruefen",nullptr);
  t.setProperty("holdSwitch",c.holdSwitch,nullptr);t.setProperty("leadMs",c.leadMs,nullptr);t.setProperty("pulseMs",c.pulseMs,nullptr);t.setProperty("velocity",c.velocity,nullptr);
  for(int n=0;n<7;++n)t.setProperty("key"+juce::String(n),c.keys[n],nullptr);return t;
 }
 static bool parse(const juce::ValueTree& t,stromscore::articulation::Config& c,juce::String& name){
  if(!t.hasType("INSTRUMENT")||int(t.getProperty("schema",0))!=1)return false;
  c.automatic=bool(t.getProperty("auto",false));c.preservesHeld=bool(t.getProperty("preservesHeld",true));c.switchingVerified=bool(t.getProperty("switchingVerified",false));
  c.holdSwitch=bool(t.getProperty("holdSwitch",false));c.leadMs=int(t.getProperty("leadMs",0));c.pulseMs=int(t.getProperty("pulseMs",30));c.velocity=int(t.getProperty("velocity",96));
  for(int n=0;n<7;++n){const auto value=t.getProperty("key"+juce::String(n),-1).toString();if(value!="-1"&&(!value.containsOnly("0123456789")||value.length()>3||value.isEmpty()))return false;c.keys[n]=value.getIntValue();}name=t.getProperty("name","Eigenes Instrument").toString().substring(0,128);return c.valid();
 }
private:
 mutable std::mutex writer;Document stored;std::atomic<uint32_t> generation{0};std::array<std::atomic<uint64_t>,3> keyWords{},optionWords{};
};
