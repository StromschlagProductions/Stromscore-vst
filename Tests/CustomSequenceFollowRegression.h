#pragma once
#include "TestSupport.h"
#include "ScoreEngine.h"
#include <memory>
#include <cstdio>
using namespace stromscore;
using namespace stromscore::composition;
static void customSequenceFollowRegression() {
 auto capture=std::make_unique<Generator>();
 Settings source;selectStyle(source,ProfileId::johnCarpenter);
 source.x=.15f;source.y=.85f;source.z=.8f;source.seed=0;
 source.automaticDevelopment=true;source.scene=false;source.melody=false;source.dynamics=true;
 auto events=std::make_unique<EventList>();
 for(int at=0;at<16*115200;at+=480){events->clear();capture->process({true,at/28800.,100,48000},source,480,*events);}
 const auto a=capture->captureCustomIdentity(source);auto b=a;b.x+=.001f;b.id=customIdentityHash(b);
 std::fprintf(stderr,"captured valid=%d sequences=%d,%d,%d\n",a.valid(),a.idea.sequences[0],a.idea.sequences[1],a.idea.sequences[2]);
 Settings s;selectStyle(s,a.idea.profile);s.customField=true;s.favorite=a;s.seed=0;s.scene=false;
 s.automaticDevelopment=true;s.z=a.z;s.change=ChangeBeat;s.melody=false;
 auto g=std::make_unique<Generator>();
 for(int at=0;at<8*115200;at+=480){
  if(at==4*115200)s.favorite=b;
  events->clear();g->process({true,at/28800.,100,48000},s,480,*events);
 }
 CHECK(a.valid() && a.idea.sequences[2] != 0);
 std::puts("CUSTOM sequence Follow bounds regression passed");
}
