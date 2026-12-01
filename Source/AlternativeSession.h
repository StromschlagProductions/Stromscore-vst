#pragma once
#include "AlternativeSearch.h"
#include <thread>
#include <chrono>
#include <memory>

namespace stromscore {
// Non-realtime work owns its private Generator copies. The sole producer and
// consumer exchange bounded values; neither accesses the other's live engine.
class AlternativeWorker {
public:
    using Idea=composition::Interpretation;using Command=composition::AlternativeCommand;using Status=composition::AlternativeStatus;
    struct Job {Generator generator;Settings settings;Transport transport;Idea back;Command command=Command::none;
        uint64_t serial=0;std::array<uint64_t,16> recent{};int recentSize=0;uint64_t ordinal=1;};
    struct Result {Idea idea;uint64_t serial=0,fingerprint=0;musicaltime::Tick at{};Status status=Status::unavailable;int attempts=0;std::array<int,4> rejections{};};
    AlternativeWorker(){thread=std::thread([this]{run();});}
    ~AlternativeWorker(){stop.store(true);thread.join();}
    void post(const Generator& live,const Settings& s,const Transport& t,Command c,const Idea* back,uint64_t serial,
              const std::array<uint64_t,16>& recent,int recentSize,uint64_t ordinal){
        scratch.generator=live;scratch.settings=s;scratch.transport=t;scratch.command=c;scratch.back=back?*back:Idea{};
        scratch.serial=serial;scratch.recent=recent;scratch.recentSize=recentSize;scratch.ordinal=ordinal;
        wanted.store(serial,std::memory_order_release);jobs.publish(scratch);posted.store(serial,std::memory_order_release);
    }
    void cancel(uint64_t serial){wanted.store(serial,std::memory_order_release);}
    bool result(uint64_t serial,Result& value)const{return finished.load(std::memory_order_acquire)==serial&&results.read(value)&&value.serial==serial;}
    // Test/diagnostic readiness only. Never called by the audio callback.
    bool finishedJob(uint64_t serial)const{return finished.load(std::memory_order_acquire)==serial;}
private:
    void run(){
        uint64_t seen=0;
        while(!stop.load(std::memory_order_acquire)){
            const auto postedJob=posted.load(std::memory_order_acquire);
            if(postedJob==seen){std::this_thread::sleep_for(std::chrono::milliseconds(20));continue;}
            if(!jobs.read(work)){std::this_thread::yield();continue;}
            seen=work.serial;if(wanted.load(std::memory_order_acquire)!=seen)continue;
            search.begin(work.generator,work.settings,work.transport,work.command==Command::back?&work.back:nullptr,work.recent,work.recentSize,work.ordinal);
            // Independent absolute bound as well as the search's candidate and
            // musical-horizon bounds. Cancellation is checked between units.
            for(int unit=0;unit<2048&&search.status==Status::searching&&!stop.load(std::memory_order_acquire)
                &&wanted.load(std::memory_order_acquire)==seen;++unit)
                search.advance();
            if(wanted.load(std::memory_order_acquire)!=seen)continue;
            Result result;result.serial=seen;result.status=search.status;result.at=search.adoption;
            result.attempts=search.attempts;result.rejections={{search.rejectedFit,search.rejectedSilent,search.rejectedRecent,search.rejectedEligibility}};result.idea=search.resultIdea();result.fingerprint=search.resultFingerprint();
            if(result.status==Status::searching)result.status=Status::unavailable;
            results.publish(result);finished.store(seen,std::memory_order_release);
        }
    }
    composition::ValueMailbox<Job> jobs;
    composition::ValueMailbox<Result> results;
    Job scratch,work;
    AlternativeSearch search;
    std::atomic<uint64_t> wanted{0},posted{0},finished{0};
    std::atomic<bool> stop{false};
    std::thread thread;
};

// Only this small session runs on the audio thread. History is committed only
// after the live Generator acknowledges the exact request ticket.
class AlternativeSession {
public:
    using Idea=composition::Interpretation;using Command=composition::AlternativeCommand;using Status=composition::AlternativeStatus;
    Status status=Status::ready;int historySize=0,attempts=0;std::array<int,4> rejections{};
    AlternativeSession():worker(std::make_unique<AlternativeWorker>()){}
    void reset(){worker->cancel(++serial);historySize=recentSize=0;searchOrdinal=0;haveContext=false;pending=false;status=Status::ready;lastEnd=-1;observedStyle=-1;}
    bool searchFinished()const{return worker->finishedJob(querySerial.load(std::memory_order_acquire));}
    void before(Generator& live,const Transport& t,const Settings& s,int,Command command=Command::none){
        const bool differentStyle=observedStyle!=static_cast<int>(s.profile);
        if(differentStyle){historySize=recentSize=0;observedStyle=static_cast<int>(s.profile);}
        const double tolerance=std::max(1.,t.bpm)*2./(60.*std::max(1.,t.sampleRate));
        const bool jump=lastEnd>=0&&std::abs(t.ppq-lastEnd)>tolerance;
        const bool changed=haveContext&&!Generator::sameInterpretationInputs(context,s);
        if(pending&&(!t.playing||jump||differentStyle||changed||t.bpm!=requestedTransport.bpm||t.sampleRate!=requestedTransport.sampleRate)){
            live.cancelInterpretation();worker->cancel(++serial);pending=false;status=t.playing?Status::cancelled:Status::stopped;
        }else if(!pending&&changed&&status==Status::applied)status=Status::ready;
        if(command!=Command::none){
            live.cancelInterpretation();worker->cancel(++serial);pending=false;
            if(!t.playing||live.wendung()<0){status=Status::stopped;return;}
            if(!live.interpretationContextReady(s,t)){status=Status::cancelled;return;}
            if(!std::isfinite(t.ppq)||std::abs(t.ppq)>1.e9||!std::isfinite(t.bpm)||t.bpm<1.||t.bpm>1000.
                ||!std::isfinite(t.sampleRate)||t.sampleRate<1000.||t.sampleRate>1.e6){status=Status::unavailable;return;}
            if(command==Command::back&&!historySize){status=Status::backUnavailable;return;}
            if(!haveContext||!Generator::sameInterpretationInputs(context,s))recentSize=0;
            haveContext=true;context=s;requestedTransport=t;request=command;pending=true;status=Status::searching;
            querySerial.store(serial,std::memory_order_release);
            worker->post(live,s,t,command,command==Command::back?&history[historySize-1]:nullptr,serial,recent,recentSize,++searchOrdinal);
        }
        if(pending&&status==Status::searching){
            AlternativeWorker::Result result;
            if(worker->result(serial,result)){
                attempts=result.attempts;rejections=result.rejections;
                if(result.status==Status::waiting&&t.ppq>musicaltime::toQuarters(result.at)+1.e-12){
                    status=Status::expired;pending=false;
                }else if(result.status!=Status::waiting||!live.interpretationAllowed(result.idea,s)){
                    status=request==Command::back?Status::backUnavailable:Status::unavailable;pending=false;
                }else{live.scheduleInterpretation(result.idea,serial,result.at);pendingFingerprint=result.fingerprint;status=Status::waiting;}
            }
        }
    }
    void after(Generator& live,const Transport& t,int frames){
        if(pending&&status==Status::waiting&&live.interpretationCommit()==serial){
            if(request==Command::back)--historySize;
            else{if(historySize==static_cast<int>(history.size())){std::move(history.begin()+1,history.end(),history.begin());--historySize;}
                history[historySize++]=live.interpretationBeforeCommit();}
            if(recentSize==static_cast<int>(recent.size())){std::move(recent.begin()+1,recent.end(),recent.begin());--recentSize;}
            recent[recentSize++]=pendingFingerprint;pending=false;status=Status::applied;
        }
        if(pending&&status==Status::waiting&&!live.interpretationPending()){
            pending=false;status=request==Command::back?Status::backUnavailable:Status::unavailable;
        }
        lastEnd=t.playing?t.ppq+frames/t.sampleRate*t.bpm/60.:-1;
    }
private:
    std::unique_ptr<AlternativeWorker> worker;
    Settings context;Transport requestedTransport;
    std::array<Idea,8> history{};std::array<uint64_t,16> recent{};
    int observedStyle=-1,recentSize=0;
    uint64_t serial=0,pendingFingerprint=0,searchOrdinal=0;
    std::atomic<uint64_t> querySerial{0};
    bool pending=false,haveContext=false;double lastEnd=-1;
    Command request=Command::none;
};
}
