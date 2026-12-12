#pragma once
#include "PerformanceCapture.h"
#include <bitset>
#include <juce_audio_basics/juce_audio_basics.h>
class CapturePlayback {
public:
    std::atomic<bool> engaged{false},rendering{false};
    std::bitset<128> changedControllers[16];
    int endOffset=0;
    void toggle(std::shared_ptr<const stromscore::capture::Buffer> take){
        if(engaged.load()){int pending=1;if(!rendering.load(std::memory_order_acquire)&&command.compare_exchange_strong(pending,0)){engaged.store(false,std::memory_order_release);return;}command.store(2,std::memory_order_release);return;}
        if(!take)return;owner=std::move(take);prepared.store(owner.get(),std::memory_order_release);
        engaged.store(true,std::memory_order_release);command.store(1,std::memory_order_release);
    }
    bool active()const noexcept{return audioTake!=nullptr;}
    bool pending()const noexcept{return command.load(std::memory_order_acquire)==1;}
    void stop(juce::MidiBuffer& midi)noexcept {
        endOffset=0;
        for(int ch=0;ch<16;++ch)for(int n=0;n<128;++n)if(held[ch][n]){midi.addEvent(juce::MidiMessage::noteOff(ch+1,n),0);held[ch][n]=false;}
        for(int ch=0;ch<16;++ch)for(int p=0;p<3;++p)if(pedals[ch][p]){midi.addEvent(juce::MidiMessage::controllerEvent(ch+1,pedalCc[p],0),0);pedals[ch][p]=false;}
        audioTake=nullptr;rendering.store(false,std::memory_order_release);command.store(0,std::memory_order_release);engaged.store(false,std::memory_order_release);
    }
    void render(juce::MidiBuffer& midi,int samples,double sr)noexcept {
        const int c=command.exchange(0,std::memory_order_acquire);
        if(c==2){stop(midi);return;}
        if(c==1){rendering.store(true,std::memory_order_release);audioTake=prepared.load(std::memory_order_acquire);cursor=0;seconds=0;for(auto& channel:held)channel.fill(false);for(auto& channel:pedals)channel.fill(false);for(auto& channel:changedControllers)channel.reset();}
        if(!audioTake||sr<=0)return;
        const double end=seconds+samples/sr;
        while(cursor<audioTake->count){
            const auto& e=audioTake->event(cursor);const auto due=std::llround((e.seconds-seconds)*sr);if(due>=samples)break;++cursor;
            const int offset=std::max(0,int(due));
            midi.addEvent(e.bytes.data(),int(e.size),offset);
            if(e.size==3){const int ch=e.bytes[0]&15,n=e.bytes[1]&127;
                if((e.bytes[0]&0xf0)==0x90)held[ch][n]=e.bytes[2]!=0;
                else if((e.bytes[0]&0xf0)==0x80)held[ch][n]=false;
                else if((e.bytes[0]&0xf0)==0xb0){changedControllers[ch].set(size_t(n));for(int p=0;p<3;++p)if(n==pedalCc[p])pedals[ch][p]=e.bytes[2]>=64;if(n==120||n==123)held[ch].fill(false);}}
        }
        seconds=end;
        if(cursor==audioTake->count&&seconds>=audioTake->seconds){endOffset=std::clamp(int(std::llround((audioTake->seconds-(seconds-samples/sr))*sr)),0,std::max(0,samples-1));audioTake=nullptr;rendering.store(false,std::memory_order_release);engaged.store(false,std::memory_order_release);}
    }
private:
    std::shared_ptr<const stromscore::capture::Buffer> owner;
    std::atomic<const stromscore::capture::Buffer*> prepared{nullptr};
    std::atomic<int> command{0};
    const stromscore::capture::Buffer* audioTake=nullptr;
    std::array<std::array<bool,128>,16> held{};
    static constexpr uint8_t pedalCc[3]={64,66,69};
    std::array<std::array<bool,3>,16> pedals{};
    size_t cursor=0;double seconds=0;
};
