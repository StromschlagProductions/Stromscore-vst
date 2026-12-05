#include "PluginProcessor.h"
#include <iostream>
#include <iomanip>
#include <memory>
#include <map>
#include <thread>
using namespace stromscore;using namespace stromscore::composition;
struct Host:juce::AudioPlayHead {bool playing=true;double ppq=0;juce::Optional<PositionInfo> getPosition()const override{PositionInfo p;p.setIsPlaying(playing);p.setPpqPosition(ppq);p.setBpm(100.);p.setTimeSignature(TimeSignature{4,4});return p;}};
static void set(StromscoreProcessor& p,const char* id,float v){auto* a=p.apvts.getParameter(id);if(!a)throw std::runtime_error(id);a->setValueNotifyingHost(a->convertTo0to1(v));}
struct R{Host h;std::unique_ptr<StromscoreProcessor> p=std::make_unique<StromscoreProcessor>();juce::AudioBuffer<float> a{2,480};juce::MidiBuffer m;int ons=0,offs=0,alloff=0;double energy=0;uint64_t hash=1469598103934665603ull;std::map<std::pair<int,int>,int> live;bool broken=false;
 R(int style=0){p->setPlayHead(&h);p->prepareToPlay(48000,480);set(*p,"komponist",style);set(*p,"aufbau",0);set(*p,"szenenLaenge",0);set(*p,"faerbung",.5);set(*p,"intensitaet",.8);set(*p,"unruhe",.3);set(*p,"melodie",1);set(*p,"motiv",1);set(*p,"wurf",7);set(*p,"key",2);set(*p,"dynamikCc",1);m.ensureSize(65536);}
 ~R(){p->setPlayHead(nullptr);}
 void block(int n=480){a.setSize(2,n);a.clear();m.clear();p->processBlock(a,m);for(auto e:m){auto z=e.getMessage();for(int i=0;i<z.getRawDataSize();++i){hash^=z.getRawData()[i];hash*=1099511628211ull;}hash^=e.samplePosition;hash*=1099511628211ull;if(z.isNoteOn()){++ons;if(++live[{z.getChannel(),z.getNoteNumber()}]!=1)broken=true;}else if(z.isNoteOff()){++offs;if(--live[{z.getChannel(),z.getNoteNumber()}]!=0)broken=true;}else if(z.isAllNotesOff())++alloff;}energy+=a.getRMSLevel(0,0,n);if(h.playing)h.ppq+=n/28800.;}
 void play(double a,double b){h.playing=true;h.ppq=a;int n=int(std::llround((b-a)*28800.));while(n>0){int k=std::min(n,480);block(k);n-=k;}}
 void stop(){h.playing=false;block();for(auto& n:live)if(n.second)broken=true;}
 void snap(const std::string& tag){Interpretation idea;p->currentInterpretation(idea);int count=0;for(auto n:live)count+=n.second;
 std::cout<<tag<<','<<p->profileInUse<<','<<h.ppq<<','<<p->wendung<<','<<p->chordIndex<<','<<p->chordRoot<<','<<p->chordType<<','<<p->sceneBar<<','<<p->hostPlaying<<','<<p->apvts.getRawParameterValue("preview")->load()<<','<<idea.valid<<','<<int(idea.harmony)<<','<<p->customInUse<<','<<p->alternativeStatus<<','<<p->alternativeHistory<<','<<ons<<','<<offs<<','<<alloff<<','<<count<<','<<broken<<','<<energy<<','<<hash<<'\n';ons=offs=alloff=0;energy=0;hash=1469598103934665603ull;
 }
 void alternative(bool back=false){p->requestInterpretation(back);block();for(int n=0;n<10000&&!p->interpretationSearchFinished();++n)std::this_thread::sleep_for(std::chrono::milliseconds(1));for(int i=0;i<300;++i){block();int st=p->alternativeStatus;if(st!=int(AlternativeStatus::searching)&&st!=int(AlternativeStatus::waiting))break;}}
};
int main(){juce::ScopedJuceInitialiser_GUI gui;std::cout<<std::setprecision(12)<<"case,style,ppq,wendung_index,slot,root,type,scene_bar,host_playing,preview_enabled,idea,idea_id,custom_id,alternative_status,history,ons,offs,cc123,open,broken,audio_energy,event_hash\n";
 for(int style=0;style<8;++style){
  for(int mode=0;mode<9;++mode){R r(style);r.play(0,13.5);r.snap("before-"+std::to_string(mode));r.stop();r.snap("stop1-"+std::to_string(mode));r.block();r.snap("stop2-"+std::to_string(mode));
   if(mode==1)set(*r.p,"harmonyLock",1);if(mode==2)set(*r.p,"key",7);if(mode==3){set(*r.p,"faerbung",.9);set(*r.p,"intensitaet",.2);set(*r.p,"unruhe",1);}if(mode==4)set(*r.p,"komponist",(style+1)%8);if(mode==5)r.h.ppq=0;if(mode==6)r.h.ppq=5.5;if(mode==7)r.h.ppq=35.5;if(mode==8)r.p->reset();r.block();r.snap("edited-"+std::to_string(mode));double at=r.h.ppq;r.play(at,at+.25);r.snap("resume-"+std::to_string(mode));r.stop();if(r.broken)throw std::runtime_error("ownership");
  }
  R r(style);r.play(0,8);r.alternative();r.snap("alternative-applied");r.stop();r.p->requestInterpretation();r.block();r.snap("alternative-stopped");r.play(13.5,13.75);r.snap("alternative-resume");r.alternative(true);r.snap("back-applied");r.stop();juce::MemoryBlock state;r.p->getStateInformation(state);R reloaded;reloaded.p->setStateInformation(state.getData(),int(state.getSize()));reloaded.h.playing=false;reloaded.block();reloaded.snap("reload-stopped");reloaded.play(13.5,13.75);reloaded.snap("reload-play");reloaded.stop();
  R preview(style);preview.h.playing=false;set(*preview.p,"preview",1);for(int i=0;i<300;++i)preview.block();preview.snap("preview-playing");preview.play(13.5,13.75);preview.snap("preview-to-host");preview.stop();
 }
 for(int style=0;style<8;++style)for(int mode=0;mode<2;++mode){R r(style);
  for(int bar=0;bar<7;++bar){set(*r.p,"faerbung",bar%2?.9f:.1f);set(*r.p,"unruhe",(bar%3)*.4f);r.play(bar*4.,(bar+1)*4.);}r.play(28.,29.5);if(mode)set(*r.p,"harmonyLock",1);r.block();r.snap("motion-before-"+std::to_string(mode));r.stop();r.h.ppq=0;r.block();r.play(0,.25);r.snap("motion-return-zero-"+std::to_string(mode));r.play(.25,8.25);r.snap("motion-after-two-bars-"+std::to_string(mode));r.stop();if(r.broken)throw std::runtime_error("motion ownership");}
 // Real saved palette, public document operations, no source/index forcing.
 for(bool hold:{false,true}){R r;juce::String error;auto file=juce::File("/workspace/work/stromscore-final/docs/development/4.0/auftrag08/validation/BEST_OF_TEST.stromscore-field");if(!r.p->loadCustomField(file,error))throw std::runtime_error(error.toStdString());set(*r.p,"komponist",8);r.play(0,13.5);r.snap("custom-before");r.stop();set(*r.p,"harmonyLock",hold);auto l=r.p->customLibrary();auto& f=l.fields[l.active];auto pt=f.points.back();set(*r.p,"faerbung",pt.x);set(*r.p,"intensitaet",pt.y);r.block();r.snap("custom-edited-stopped");r.play(13.5,13.75);r.snap("custom-resumed");r.stop();l=r.p->customLibrary();l.active=0;if(!r.p->replaceCustomLibrary(l,error))throw std::runtime_error(error.toStdString());r.block();r.play(0,.25);r.snap("custom-empty-field");r.stop();}
}
