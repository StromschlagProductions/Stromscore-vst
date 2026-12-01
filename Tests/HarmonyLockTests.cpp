#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <iostream>
#include <vector>
#include <tuple>
using namespace stromscore;
using MidiRow=std::tuple<int,int,int,int,int,int>;
static std::vector<MidiRow> lockedTransport(int style,int block,bool manual){
 Settings s;selectStyle(s,static_cast<composition::ProfileId>(style));s.automaticDevelopment=true;s.scene=false;s.key=2;s.x=.45f;s.y=.75f;s.z=.65f;s.melody=true;s.motif=true;
 if(manual){s.padPattern=PadHeld;s.bassPattern=BassEighth;s.arpFigure=ArpUp;s.arpRate=RateEighth;}
 auto g=std::make_unique<Generator>();g->reset();Transport t;t.playing=true;t.sampleRate=48000;t.bpm=100;EventList out;std::vector<MidiRow> rows;int held[16][128]{};
 auto collect=[&](int at){CHECK(!out.overflow);for(int i=0;i<out.size;++i){const auto& e=out.events[i];rows.emplace_back(at+e.offset,e.out,e.channel,e.note,e.velocity,e.type);if(e.type)continue;auto& note=held[e.channel-1][e.note];if(e.velocity){CHECK(!note);note=1;}else{CHECK(note);note=0;}}};
 for(int at=0;at<12*115200;){const int boundary=at<4*115200?4*115200:at<8*115200?8*115200:at<10*115200?10*115200:12*115200;const int n=std::min(block,boundary-at);
  s.harmonyLock=at>=4*115200;t.ppq=(at<8*115200?at:at<10*115200?at-6*115200:at-10*115200)/28800.;out.clear();{NoAllocations guard;g->process(t,s,n,out);}collect(at);at+=n;
 }
 t.playing=false;out.clear();{NoAllocations guard;g->process(t,s,block,out);}collect(12*115200);for(const auto& lane:held)for(int note:lane)CHECK(!note);return rows;
}
int main(){
 for(int style=0;style<8;++style)CHECK(lockedTransport(style,128,false)==lockedTransport(style,1024,false));
 CHECK(lockedTransport(0,128,true)==lockedTransport(0,1024,true));
for(int style=0;style<8;++style)for(int key=0;key<12;++key){Settings s;selectStyle(s,static_cast<composition::ProfileId>(style));s.automaticDevelopment=true;s.scene=false;s.key=key;s.x=.45;s.y=.75;s.z=.65;s.melody=true;s.motif=true;auto g=std::make_unique<Generator>();g->reset();Transport t;t.playing=true;t.sampleRate=48000;t.bpm=100;EventList out;LockedHarmony saved;int notes=0;int held[16][128]{};uint64_t content=0;
 auto collect=[&]{CHECK(!out.overflow);for(int i=0;i<out.size;++i){const auto& e=out.events[i];if(e.type)continue;auto& h=held[e.channel-1][e.note];if(e.velocity){CHECK(h==0);h=1;++notes;}else{CHECK(h==1);h=0;}}};for(int at=0;at<24*115200;at+=512){s.harmonyLock=at>=4*115200;if(s.harmonyLock){s.x=.5+.49*std::sin(at/115200.);s.y=.5+.49*std::sin(at/115200.+1);s.z=.5+.49*std::sin(at/115200.+2);}t.ppq=at/28800.;out.clear();{NoAllocations guard;g->process(t,s,512,out);}collect();const auto& lock=g->harmonyLockMaterial();if(lock.valid){if(!saved.valid){saved=lock;content=g->musicalState().identity.harmonicContent;}else if(content!=g->musicalState().identity.harmonicContent)return 6;else if(lock.source!=saved.source||lock.count!=saved.count)return 2;for(int n=0;n<lock.count;++n)if(lock.chords[n].type!=saved.chords[n].type||lock.chords[n].root!=saved.chords[n].root||lock.chords[n].bars!=saved.chords[n].bars)return 3;}}if(!saved.valid||!notes)return 4;t.playing=false;out.clear();{NoAllocations guard;g->process(t,s,512,out);}collect();for(const auto& lane:held)for(int note:lane)CHECK(!note);t.playing=true;
 s.lockedHarmony=saved;auto restored=std::make_unique<Generator>();restored->reset();t.ppq=0;out.clear();restored->process(t,s,512,out);if(restored->harmonyLockMaterial().source!=saved.source)return 5;
 s.harmonyLock=false;t.ppq=512/28800.;out.clear();{NoAllocations guard;restored->process(t,s,512,out);}CHECK(!restored->harmonyLockMaterial().valid);}{
 Settings s;s.automaticDevelopment=true;s.scene=false;s.key=0;s.padPattern=PadHeld;s.harmonyLock=true;s.y=.7f;
 for(auto& mute:s.mute)mute=true;s.mute[kFlaeche]=false;auto g=std::make_unique<Generator>();g->reset();Transport t;t.playing=true;t.sampleRate=48000;t.bpm=100;EventList out;
 g->process(t,s,512,out);out.clear();s.key=2;t.ppq=512/28800.;{NoAllocations guard;g->process(t,s,512,out);}int off=0,on=0;
 for(int i=0;i<out.size;++i){const auto& e=out.events[i];if(e.type)continue;if(e.velocity){++on;const auto c=g->harmonyLockMaterial().chords[static_cast<size_t>(g->chordInWendung())];unsigned mask=0;for(int n=0;n<kShapes[c.type].n;++n)mask|=composition::pitchBit(s.key+c.root+kShapes[c.type].iv[n]);CHECK(mask&composition::pitchBit(e.note));}else ++off;}CHECK(off&&on);
 const auto saved=g->harmonyLockMaterial();
 for(double ppq:{16.,2.,32.,0.}){t.ppq=ppq;out.clear();{NoAllocations guard;g->process(t,s,512,out);}CHECK(g->harmonyLockMaterial().source==saved.source);}
 s.custom=true;s.customChords[0]={0,Maj,4};s.customChords[1]={7,Maj,4};selectStyle(s,composition::ProfileId::johnBarry);t.ppq=512/28800.;out.clear();g->process(t,s,512,out);CHECK(g->harmonyLockMaterial().profile==s.profile&&g->harmonyLockMaterial().custom);
 s.customChords[0].rootAbs=5;t.ppq+=512/28800.;out.clear();g->process(t,s,512,out);CHECK(g->harmonyLockMaterial().chords[0].root==5);
 s.key=9;t.ppq+=512/28800.;out.clear();g->process(t,s,512,out);CHECK(g->harmonyLockMaterial().chords[0].root==5);
}
std::cout<<"8 styles x12 keys: frozen actual harmony under full XYZ movement, full component identity, balanced MIDI, no callback allocations, fresh restore/unlock passed\n";}
