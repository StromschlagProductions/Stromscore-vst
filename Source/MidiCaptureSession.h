#pragma once
#include "PerformanceCapture.h"
#include <juce_audio_basics/juce_audio_basics.h>

// UI allocates and retains ownership; audio only dereferences published pointers.
// A completed take is immutable, including while a worker writes its MIDI file.
class MidiCaptureSession {
public:
    enum Mode { idle,armed,recording,complete,full };
    explicit MidiCaptureSession(size_t events=stromscore::capture::Buffer::defaultEvents):capacity(events){}
    std::atomic<int> mode{idle};
    void suspended()noexcept{if(writing)finish(false);} // Host guarantees no concurrent processBlock.
    bool toggle() { // message thread only
        const int m=mode.load(std::memory_order_acquire);
        if(m==armed||m==recording){command.store(2,std::memory_order_release);return true;}
        adopt();
        try{candidate=std::make_shared<stromscore::capture::Buffer>(capacity);}catch(const std::bad_alloc&){return false;}
        prepared.store(candidate.get(),std::memory_order_release);
        mode.store(armed,std::memory_order_release);command.store(1,std::memory_order_release);return true;
    }
    std::shared_ptr<const stromscore::capture::Buffer> take() {auto* p=ready.load(std::memory_order_acquire);if(!p)return {};if(candidate.get()==p){completed=candidate;return completed;}return completed.get()==p?completed:nullptr;}
    // Called before processing a block, so initial reconstruction precedes all
    // actual musical events in that block. Reconstruction emits only to take.
    template<class Snapshot>
    void before(bool playing,double bpm,int num,int den,Snapshot snapshot) noexcept {
        const int c=command.exchange(0,std::memory_order_acquire);
        if(c==2){if(writing)finish(false);else mode.store(ready.load()?complete:idle,std::memory_order_release);return;}
        if(mode.load(std::memory_order_relaxed)==armed&&playing){
            auto* next=prepared.load(std::memory_order_acquire);
            if(!next||!next->begin(bpm,num,den))return;
            writing=next;ready.store(nullptr,std::memory_order_release);
            snapshot([&](const uint8_t* d,int n){writing->append(d,n,0,48000,bpm);});
            writing->initialEvents=writing->count;
            if(writing->overflow){finish(true);return;}
            mode.store(recording,std::memory_order_release);
        }
    }
    void output(const juce::MidiBuffer& midi,bool playing,int samples,double sr,double bpm,int num,int den) noexcept {
        if(!writing)return;
        if(!writing->context(bpm,num,den)){finish(true);return;}
        for(const auto e:midi){
            if(!playing&&e.samplePosition>0)break;
            if(!writing->append(e.data,e.numBytes,e.samplePosition,sr,bpm)){
                writing->advance(e.samplePosition,sr,bpm);finish(true);return;
            }
        }
        if(playing)writing->advance(samples,sr,bpm);
        if(!playing)finish(false);
    }
private:
    const size_t capacity;
    std::shared_ptr<stromscore::capture::Buffer> candidate,completed;
    std::atomic<stromscore::capture::Buffer*> prepared{nullptr},ready{nullptr};
    std::atomic<int> command{0};
    stromscore::capture::Buffer* writing=nullptr;
    void adopt(){auto* p=ready.load(std::memory_order_acquire);if(p&&candidate.get()==p)completed=candidate;}
    void finish(bool overflow)noexcept {
        writing->finish();ready.store(writing,std::memory_order_release);writing=nullptr;
        mode.store(overflow?full:complete,std::memory_order_release);
    }
};
