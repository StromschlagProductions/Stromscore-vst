#pragma once
#include <atomic>
#include <array>
#include <cstdint>
#include <memory>
#include <cmath>

namespace stromscore::capture {
// This is an output recorder, never a musical planner. UI owns allocation and
// completed buffers; the audio thread is sole writer between begin and finish.
struct Event {
    double quarter=0;
    std::array<uint8_t,3> bytes{};
    uint8_t size=0;
};
struct Context { double quarter=0,bpm=120; int numerator=4,denominator=4; };
enum class State { empty, prepared, armed, recording, complete, full };
class Buffer {
public:
    static constexpr size_t defaultEvents=2*1024*1024;
    explicit Buffer(size_t events=defaultEvents,size_t contexts=65536)
      : capacity(events), contextCapacity(contexts), events_(new Event[events]), contexts_(new Context[contexts]) {}
    // These functions have one owner. Publication of a completed Buffer must
    // use release/acquire outside this class; no concurrent read while writing.
    bool begin(double bpm,int num,int den) noexcept {
        if(!std::isfinite(bpm)||bpm<=0||num<=0||den<=0)return false;
        count=contextsCount=0;quarter=0;overflow=false;
        return context(bpm,num,den);
    }
    bool context(double bpm,int num,int den) noexcept {
        if(!std::isfinite(bpm)||bpm<=0||num<=0||den<=0)return false;
        if(contextsCount){auto& p=contexts_[contextsCount-1];if(p.bpm==bpm&&p.numerator==num&&p.denominator==den)return true;}
        if(contextsCount==contextCapacity){overflow=true;return false;}
        contexts_[contextsCount++]={quarter,bpm,num,den};return true;
    }
    bool append(const uint8_t* data,int size,int offset,double sampleRate,double bpm) noexcept {
        if(size<1||size>3||offset<0||!std::isfinite(sampleRate)||sampleRate<=0||!std::isfinite(bpm)||bpm<=0)return false;
        // Channel voice only. SysEx/LIVE control frames are not musical output.
        if(data[0]<0x80||data[0]>=0xf0)return true;
        if(count==capacity){overflow=true;return false;}
        auto& e=events_[count++];e.quarter=quarter+offset*bpm/(60.*sampleRate);e.size=static_cast<uint8_t>(size);
        for(int i=0;i<size;++i)e.bytes[static_cast<size_t>(i)]=data[i];
        return true;
    }
    bool advance(int samples,double sampleRate,double bpm) noexcept {
        if(samples<0||!std::isfinite(sampleRate)||sampleRate<=0||!std::isfinite(bpm)||bpm<=0)return false;
        quarter+=samples*bpm/(60.*sampleRate);return true;
    }
    const Event& event(size_t i)const noexcept{return events_[i];}
    const Context& timing(size_t i)const noexcept{return contexts_[i];}
    size_t count=0,contextsCount=0;
    double quarter=0;
    bool overflow=false;
    const size_t capacity,contextCapacity;
private:
    std::unique_ptr<Event[]> events_;
    std::unique_ptr<Context[]> contexts_;
};
}
