#pragma once
#include <array>
#include <cstdint>
#include <algorithm>
namespace stromscore {
struct Transport
{
    bool playing = false;
    double ppq = 0.0;           // Position am Blockanfang in Viertelnoten
    double bpm = 120.0;
    double sampleRate = 48000.0;
};

// velocity 0 = Note aus
// type 0: Note (velocity 0 = aus), type 1: Controller (note = CC-Nummer, velocity = Wert)
struct Event { int offset; uint8_t channel; uint8_t note; uint8_t velocity; uint8_t type = 0; uint8_t out = 0;
#ifdef STROMSCORE_DIAGNOSTIC_EVENTS
    int diagnosticSource=0,diagnosticHarmony=0; // Offline provenance; absent from the plugin ABI.
#endif
};

struct EventList
{
    static constexpr int kCapacity = 2048;
    std::array<Event, kCapacity> events {};
    int size = 0;
    bool overflow = false;
    void clear() { size = 0; overflow = false; }
    void add (int offset, int channel, int note, int velocity, int out = 0)
    {
        if (size >= kCapacity) { overflow = true; return; }
        events[(size_t) size++] = { offset, (uint8_t) channel, (uint8_t) note, (uint8_t) velocity, 0, (uint8_t) out };
    }
    void addCc (int offset, int channel, int controller, int value, int out = 0)
    {
        if (size >= kCapacity) { overflow = true; return; }
        events[(size_t) size++] = { offset, (uint8_t) channel, (uint8_t) controller, (uint8_t) std::clamp (value, 0, 127), 1, (uint8_t) out };
    }
    // Technical keyswitch on/off. Never a musical note or expression controller.
    void addTechnical(int offset,int channel,int key,int velocity,int out){
        if(size>=kCapacity){overflow=true;return;}
        events[static_cast<size_t>(size++)]={offset,uint8_t(channel),uint8_t(key),uint8_t(velocity),2,uint8_t(out)};
    }
};

}
