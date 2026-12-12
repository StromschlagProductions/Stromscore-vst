#include "TestSupport.h"
#include "PerformanceCapture.h"
int main(){
 using namespace stromscore::capture;
 Buffer b(3,3);CHECK(b.begin(120,4,4));
 const uint8_t cc[]={0xb2,1,80},on[]={0x92,36,95},off[]={0x82,36,0};
 {NoAllocations guard;
 CHECK(b.append(cc,3,0,48000,120));CHECK(b.append(on,3,0,48000,120));
 CHECK(b.advance(48000,48000,120));CHECK(b.context(60,3,8));
 CHECK(b.append(off,3,24000,48000,60));CHECK(b.advance(48000,48000,60));
 CHECK(!b.append(on,3,0,48000,60));}
 CHECK(b.overflow&&b.count==3);CHECK(b.event(0).bytes[0]==0xb2);CHECK(b.event(1).bytes[0]==0x92);
 CHECK(b.event(2).quarter==2.5&&b.quarter==3);CHECK(b.timing(1).quarter==2);
 CHECK(b.begin(120,4,4));CHECK(b.count==0&&!b.overflow);
 const uint8_t sysex[]={0xf0,1,2};CHECK(b.append(sysex,3,0,48000,120));CHECK(b.count==0);
 CHECK(!b.append(on,3,0,0,120));CHECK(!b.advance(1,48000,0));CHECK(!b.begin(0,4,4));
 Buffer contexts(1,1);CHECK(contexts.begin(120,4,4));CHECK(!contexts.context(80,4,4));CHECK(contexts.overflow);
 Buffer ending(4);CHECK(ending.begin(120,4,4));const uint8_t pedal[]={0xb2,64,127};CHECK(ending.append(on,3,0,48000,120));CHECK(ending.append(pedal,3,0,48000,120));CHECK(ending.advance(128,48000,120));{NoAllocations guard;ending.finish();}CHECK(ending.count==4&&ending.capturedEventsEnd==2);CHECK(ending.event(2).bytes[0]==0x82&&ending.event(3).bytes[1]==64&&ending.event(3).bytes[2]==0);ending.finish();CHECK(ending.count==4);CHECK(!ending.advance(1,48000,120)&&!ending.context(90,4,4));
 for(uint8_t pedal:{uint8_t(64),uint8_t(66),uint8_t(69)}){Buffer heldPedal(4);CHECK(heldPedal.begin(120,4,4));const uint8_t control[]={0xb2,pedal,127};CHECK(heldPedal.append(on,3,0,48000,120));CHECK(heldPedal.append(control,3,0,48000,120));CHECK(heldPedal.append(off,3,0,48000,120));heldPedal.finish();CHECK(heldPedal.count==4&&heldPedal.event(3).bytes[1]==pedal&&heldPedal.event(3).bytes[2]==0);}
}
