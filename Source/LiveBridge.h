#pragma once
#include <juce_core/juce_core.h>
#include <deque>
#include <vector>

namespace stromscore::live {
inline constexpr const char* schema="stromscore.live/1";
class Bridge final : private juce::Thread {
public:
 struct Command {juce::var message;uint64_t connection=0,received=0;juce::int64 seq=0;};
 explicit Bridge(juce::File directory={});
 ~Bridge()override;
 bool start();
 void setState(juce::String);
 std::vector<Command> takeCommands();
 bool current(const Command&)const;
 void reply(const Command&,const juce::String& status,const juce::String& error={});
 juce::String id()const{return instance;}
 juce::File descriptor()const{return file;}
 juce::String status()const;
 std::atomic<bool> connected{false};
 std::atomic<int> port{0};
 static juce::File defaultDirectory();
private:
 void run()override;
 void serve(juce::StreamingSocket&);
 juce::String envelope(const juce::String& type,const juce::String& session,juce::DynamicObject::Ptr={})const;
 const juce::String instance=juce::Uuid().toString(),token=juce::Uuid().toString()+juce::Uuid().toString();
 juce::File directory,file;
 mutable juce::CriticalSection lock;
 juce::String state,error;
 std::deque<Command> commands;
 std::deque<juce::String> replies;
 std::atomic<uint64_t> connection{0};
 JUCE_DECLARE_NON_COPYABLE_WITH_LEAK_DETECTOR(Bridge)
};
}
