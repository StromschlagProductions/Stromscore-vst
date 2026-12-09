#pragma once
#include "MusicalTime.h"
#include "MidiEvents.h"
#include <array>
#include <cmath>
#include <limits>
namespace stromscore::articulation {
enum Function { Long,Staccatissimo,Marcato,Tenuto,SwellShort,SwellMedium,SwellLong,count };
inline constexpr const char* names[count]={"Long","Staccatissimo","Marcato","Tenuto","Swell kurz","Swell mittel","Swell lang"};
enum Status { fixed,ready,late,unmapped,sharedChannel,keyConflict,heldConflict };
inline constexpr const char* statusNames[]={"Fest – keine Umschaltung","Auto bereit","Ohne erfüllbaren Vorlauf: P1-Technik","Technik nicht zugeordnet","Geteilter Zielkanal: Fest","Tastenkollision: Fest","Gehaltene Stimme: bisherige Technik"};
struct Config {
 bool automatic=false,preservesHeld=true,switchingVerified=false,holdSwitch=false;
 int leadMs=0,pulseMs=30,velocity=96;
 std::array<int,count> keys{{-1,-1,-1,-1,-1,-1,-1}};
 bool valid()const{if(leadMs<0||leadMs>500||pulseMs<1||pulseMs>500||velocity<1||velocity>127)return false;
  for(int i=0;i<count;++i){if(keys[i]<-1||keys[i]>127)return false;for(int j=0;j<i;++j)if(keys[i]>=0&&keys[i]==keys[j])return false;}return true;}
 friend bool operator==(const Config&a,const Config&b){return a.automatic==b.automatic&&a.preservesHeld==b.preservesHeld&&a.switchingVerified==b.switchingVerified&&a.holdSwitch==b.holdSwitch&&a.leadMs==b.leadMs&&a.pulseMs==b.pulseMs&&a.velocity==b.velocity&&a.keys==b.keys;}
 friend bool operator!=(const Config&a,const Config&b){return !(a==b);}
};
using Bank=std::array<Config,3>;
// Technical claims, not musical notes. All times are performed positions on the
// existing 960-PPQ timeline; no second clock and no harmonic/registry processing.
struct State {
 int channel=0,key=-1,sent=-1,status=fixed;musicaltime::Tick release{INT64_MAX};Config config;bool enabled=false;
 void off(int offset,int output,EventList& events){if(key>=0)events.addTechnical(offset,channel,key,0,output);key=-1;release={INT64_MAX};}
 void clear(int offset,int output,EventList& events){off(offset,output,events);sent=-1;enabled=false;status=fixed;}
 void configure(const Config& next,int target,bool allowed,int reason,int offset,int output,EventList& events){
  if(config!=next||channel!=target||enabled!=allowed){clear(offset,output,events);config=next;channel=target;enabled=allowed;}
  if(!allowed)status=reason;
 }
 void expire(double quarter,int offset,int output,EventList& events){if(key>=0&&musicaltime::toQuarters(release)<=quarter+1.e-12)off(offset,output,events);}
 void select(int wanted,int fallback,double now,double onset,double bpm,bool sounding,int offset,int output,EventList& events){
  if(!enabled)return;
  if(config.keys[wanted]<0){wanted=fallback;status=unmapped;}else status=ready;
  if(config.keys[wanted]<0){status=unmapped;return;}
  if(sent==wanted)return;
  if(sounding&&!config.preservesHeld){status=heldConflict;return;}
  const bool missed=config.leadMs>0&&now>onset-config.leadMs*bpm/60000.+.51/960.;
  if(missed){status=late;if(sent==fallback||(wanted!=Long&&sent==Long))return;wanted=fallback;if(config.keys[wanted]<0)return;}
  // First/spontaneous late entry retains P1's fixed technique without delaying
  // any music. Initial zero-lead establishment is the documented work hypothesis.
  if(events.size+3>EventList::kCapacity){events.overflow=true;return;}
  off(offset,output,events);events.addTechnical(offset,channel,config.keys[wanted],config.velocity,output);
  key=config.keys[wanted];sent=wanted;
  if(config.holdSwitch){release={INT64_MAX};return;}
  release=musicaltime::fromQuarters(now+config.pulseMs*bpm/60000.);
  if(release<=musicaltime::fromQuarters(now))release=musicaltime::fromQuarters(now)+musicaltime::Tick{1};
 }
};
}
