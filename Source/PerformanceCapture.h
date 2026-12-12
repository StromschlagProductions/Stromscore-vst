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
    double quarter=0,seconds=0;
    std::array<uint8_t,3> bytes{};
    uint8_t size=0;
};
struct Context { double quarter=0,bpm=120; int numerator=4,denominator=4; };
enum class State { empty, prepared, armed, recording, complete, full };
class Buffer {
public:
    static constexpr size_t defaultEvents=2*1024*1024;
    explicit Buffer(size_t events=defaultEvents,size_t contexts=65536)
      : capacity(events), contextCapacity(contexts), events_(new Event[events+2096]), contexts_(new Context[contexts]) {}
    // These functions have one owner. Publication of a completed Buffer must
    // use release/acquire outside this class; no concurrent read while writing.
    bool begin(double bpm,int num,int den) noexcept {
        if(!std::isfinite(bpm)||bpm<=0||num<=0||den<=0)return false;
        count=contextsCount=initialEvents=capturedEventsEnd=0;quarter=seconds=0;overflow=finished=false;
        for(auto& channel:held)channel.fill(false);for(auto& channel:pedals)channel.fill(false);
        return context(bpm,num,den);
    }
    bool context(double bpm,int num,int den) noexcept {
        if(finished||!std::isfinite(bpm)||bpm<=0||num<=0||den<=0)return false;
        if(contextsCount){auto& p=contexts_[contextsCount-1];if(p.bpm==bpm&&p.numerator==num&&p.denominator==den)return true;}
        if(contextsCount==contextCapacity){overflow=true;return false;}
        contexts_[contextsCount++]={quarter,bpm,num,den};return true;
    }
    bool append(const uint8_t* data,int size,int offset,double sampleRate,double bpm) noexcept {
        if(finished||!data||size<1||size>3||offset<0||!std::isfinite(sampleRate)||sampleRate<=0||!std::isfinite(bpm)||bpm<=0)return false;
        // Channel voice only. SysEx/LIVE control frames are not musical output.
        if(data[0]<0x80||data[0]>=0xf0)return true;
        if(count>=capacity){overflow=true;return false;}
        auto& e=events_[count++];e.quarter=quarter+offset*bpm/(60.*sampleRate);e.seconds=seconds+offset/sampleRate;e.size=static_cast<uint8_t>(size);
        for(int i=0;i<size;++i)e.bytes[static_cast<size_t>(i)]=data[i];
        if(size==3){const int ch=data[0]&15,n=data[1]&127;
            if((data[0]&0xf0)==0x90)held[ch][n]=data[2]!=0;
            else if((data[0]&0xf0)==0x80)held[ch][n]=false;
            else if((data[0]&0xf0)==0xb0){if(n==120||n==123)held[ch].fill(false);for(int p=0;p<3;++p)if(n==pedalCc[p])pedals[ch][p]=data[2]>=64;}}
        return true;
    }
    void finish() noexcept {
        if(finished)return;finished=true;capturedEventsEnd=count;
        for(int ch=0;ch<16;++ch)for(int n=0;n<128;++n)if(held[ch][n]){
            auto& e=events_[count++];e.quarter=quarter;e.seconds=seconds;e.bytes={uint8_t(0x80+ch),uint8_t(n),0};e.size=3;held[ch][n]=false;
        }
        for(int ch=0;ch<16;++ch)for(int p=0;p<3;++p)if(pedals[ch][p]){auto& e=events_[count++];e.quarter=quarter;e.seconds=seconds;e.bytes={uint8_t(0xb0+ch),pedalCc[p],0};e.size=3;pedals[ch][p]=false;}
    }
    bool advance(int samples,double sampleRate,double bpm) noexcept {
        if(finished||samples<0||!std::isfinite(sampleRate)||sampleRate<=0||!std::isfinite(bpm)||bpm<=0)return false;
        quarter+=samples*bpm/(60.*sampleRate);seconds+=samples/sampleRate;return true;
    }
    const Event& event(size_t i)const noexcept{return events_[i];}
    const Context& timing(size_t i)const noexcept{return contexts_[i];}
    size_t count=0,contextsCount=0,initialEvents=0,capturedEventsEnd=0;
    double quarter=0,seconds=0;
    bool overflow=false,finished=false;
    const size_t capacity,contextCapacity;
private:
    std::array<std::array<bool,128>,16> held{};
    static constexpr uint8_t pedalCc[3]={64,66,69};
    std::array<std::array<bool,3>,16> pedals{};
    std::unique_ptr<Event[]> events_;
    std::unique_ptr<Context[]> contexts_;
};
}
