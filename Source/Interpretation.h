#pragma once
#include "MusicalState.h"
#include <atomic>
#include <tuple>

namespace stromscore::composition {
static_assert(std::atomic<uint64_t>::is_always_lock_free&&std::atomic<int>::is_always_lock_free,"Realtime handoff requires lock-free native atomics");
// A material decision, never a transport/motif snapshot or another random seed.
// Zero source IDs leave the existing performer in charge.
struct Interpretation {
    ProfileId profile=ProfileId::neutral;
    int genre=0;
    bool valid=false,custom=false;
    uint64_t customContent=0;
    WendungId harmony=WendungId::invalid,borrowed=WendungId::invalid;
    int pad=-1,bass=-1,arp=-1,group=0;
    int piano=0,brass=0; // Heard orchestration identity, never routing or patch settings.
    std::array<int,9> layers{};
    std::array<int,3> sequences{};
};
enum class AlternativeCommand : uint8_t { none,alternative,back };
enum class AlternativeStatus : uint8_t { ready,searching,waiting,applied,unavailable,backUnavailable,cancelled,stopped,expired };
// Small value mailbox: one writer, arbitrary readers. A reader owns a slot
// while copying; the audio writer never waits for it or overwrites it.
template<class T> class ValueMailbox {
    struct Slot {std::atomic<int> state{0};std::atomic<uint64_t> serial{0};T value{};};
    mutable std::array<Slot,3> slots{};
    uint64_t serial=0;
public:
    bool publish(const T& value) {
        for(int attempt=0;attempt<3;++attempt){
            int selected=-1,expectedState=0;uint64_t oldest=UINT64_MAX;
            for(int i=0;i<3;++i){const int state=slots[i].state.load(std::memory_order_acquire);
                if(state==0){selected=i;expectedState=0;break;}
                if(state==2){const auto n=slots[i].serial.load(std::memory_order_relaxed);if(n<oldest){oldest=n;selected=i;expectedState=2;}}
            }
            if(selected<0)return false;auto& slot=slots[selected];
            if(!slot.state.compare_exchange_strong(expectedState,1,std::memory_order_acquire))continue;
            slot.value=value;slot.serial.store(++serial,std::memory_order_relaxed);
            slot.state.store(2,std::memory_order_release);return true;
        }return false;
    }
    bool read(T& value)const {
        for(int attempt=0;attempt<3;++attempt){int best=-1;uint64_t newest=0;
            for(int i=0;i<3;++i)if(slots[i].state.load(std::memory_order_acquire)==2){const auto n=slots[i].serial.load(std::memory_order_relaxed);if(n>newest){newest=n;best=i;}}
            if(best<0)return false;auto& slot=slots[best];int expected=2;
            if(!slot.state.compare_exchange_strong(expected,3,std::memory_order_acquire))continue;
            value=slot.value;slot.state.store(2,std::memory_order_release);return true;
        }return false;
    }
};
}
