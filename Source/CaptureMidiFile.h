#pragma once
#include "PerformanceCapture.h"
#include <juce_audio_basics/juce_audio_basics.h>
#include <juce_core/juce_core.h>

namespace stromscore::capture {
// JUCE's SMF writer uses signed 32-bit absolute ticks. A sparse, long take
// can exceed that even though every legal SMF delta fits in four bytes.
// Emit our already ordered channel/meta sequences with 64-bit absolute ticks.
inline bool writeTrack64(juce::OutputStream& out,const juce::MidiMessageSequence& sequence){
    juce::MemoryOutputStream body;int64_t previous=0;
    for(int i=0;i<sequence.getNumEvents();++i){const auto& m=sequence.getEventPointer(i)->message;const int64_t tick=std::llround(m.getTimeStamp());const auto delta=tick-previous;
        if(delta<0||delta>0x0fffffff)return false;
        uint8_t bytes[4];int count=0;uint32_t value=uint32_t(delta);bytes[count++]=uint8_t(value&127);
        while((value>>=7)!=0)bytes[count++]=uint8_t((value&127)|128);
        while(count>0)body.writeByte(char(bytes[--count]));
        if(!body.write(m.getRawData(),size_t(m.getRawDataSize())))return false;previous=tick;
    }
    return out.writeIntBigEndian(0x4d54726b)&&out.writeIntBigEndian(int(body.getDataSize()))&&out.write(body.getData(),body.getDataSize());
}
// 32 subdivisions of the engine's tick. No musical quantisation is applied.
inline juce::File write(const Buffer& take,const std::function<bool(double)>& progress={}) {
    constexpr int ppq=30720;
    juce::MidiMessageSequence tracks[16],conductor;
    double last[16]{},lastConductor=0;
    auto add=[](juce::MidiMessageSequence& seq,juce::MidiMessage m,double tick,double& previous){
        constexpr double maxDelta=268435455;
        while(tick-previous>maxDelta){previous+=maxDelta;seq.addEvent(juce::MidiMessage::textMetaEvent(1,""),previous);}
        m.setTimeStamp(tick);seq.addEvent(m);previous=tick;
    };
    for(size_t i=0;i<take.contextsCount;++i){const auto& c=take.timing(i);
        if(c.bpm<60000000./16777215.||c.bpm>60000000.)return {};
        add(conductor,juce::MidiMessage::tempoMetaEvent(juce::roundToInt(60000000./c.bpm)),std::llround(c.quarter*ppq),lastConductor);
        add(conductor,juce::MidiMessage::timeSignatureMetaEvent(c.numerator,c.denominator),std::llround(c.quarter*ppq),lastConductor);
    }
    for(size_t i=0;i<take.count;++i){
        if(i%4096==0&&progress&&!progress(double(i)/double(std::max(size_t(1),take.count))))return {};
        const auto& e=take.event(i);const int ch=e.bytes[0]&15;
        add(tracks[ch],juce::MidiMessage(e.bytes.data(),int(e.size),0),std::llround(e.quarter*ppq),last[ch]);
    }
    const double end=std::llround(take.quarter*ppq);
    add(conductor,juce::MidiMessage::endOfTrack(),end,lastConductor);
    int numberOfTracks=1;for(auto& track:tracks)if(track.getNumEvents())++numberOfTracks;
    juce::MidiMessageSequence namedTracks[16];
    for(int ch=0;ch<16;++ch)if(tracks[ch].getNumEvents()){
        auto& named=namedTracks[ch];named.addEvent(juce::MidiMessage::textMetaEvent(3,juce::String::fromUTF8("Mitschnitt · Kanal ")+juce::String(ch+1)));
        add(tracks[ch],juce::MidiMessage::endOfTrack(),end,last[ch]);named.addSequence(tracks[ch],0);
    }
    auto out=juce::File::getSpecialLocation(juce::File::tempDirectory).getChildFile("Stromscore").getNonexistentChildFile("Stromscore Mitschnitt",".mid");
    if(!out.getParentDirectory().createDirectory())return {};
    bool ok=false;{auto stream=out.createOutputStream();if(stream){
        ok=stream->writeIntBigEndian(0x4d546864)&&stream->writeIntBigEndian(6)&&stream->writeShortBigEndian(1)&&stream->writeShortBigEndian(short(numberOfTracks))&&stream->writeShortBigEndian(ppq)&&writeTrack64(*stream,conductor);
        for(auto& track:namedTracks)if(ok&&track.getNumEvents())ok=writeTrack64(*stream,track);
        stream->flush();ok&=stream->getStatus().wasOk();}}
    if(progress&&!progress(1))ok=false;
    if(!ok){out.deleteFile();return {};}return out;
}
}
