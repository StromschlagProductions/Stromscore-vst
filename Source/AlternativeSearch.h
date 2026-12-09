#pragma once
#include "ScoreEngine.h"

namespace stromscore {
// Non-realtime, isolated search. All sound comes from the same Generator;
// candidates are explicit material plans, not changes to Settings::variation.
class AlternativeSearch {
public:
    using Idea=composition::Interpretation;
    using Status=composition::AlternativeStatus;
    static constexpr int attemptLimit=8;
    Status status=Status::ready;
    int attempts=0,rejectedFit=0,rejectedSilent=0,rejectedRecent=0,rejectedEligibility=0;
    musicaltime::Tick adoption{};
    void begin(const Generator& live,const Settings& s,const Transport& t,const Idea* back,
               const std::array<uint64_t,16>& visited,int count,uint64_t ordinal){
        using namespace musicaltime;
        context=s;if(s.harmonyLock)context.lockedHarmony=live.harmonyLockMaterial();transport=t;returning=back!=nullptr;requestedBack=back?*back:Idea{};
        attempts=0;rejectedFit=rejectedSilent=rejectedRecent=rejectedEligibility=0;candidate={};selectedFingerprint=0;recent=visited;recentSize=count;generation=ordinal;
        baseline=live;previous=baseline.captureInterpretation(s);referenceKnown=false;
        const auto bar=sixteenth*Meter::from(s.meterNum,s.meterDen).len;
        units=static_cast<int>(2*bar/sixteenth);
        // Fixed musical deadline, independent of host block size and of which
        // candidate passes first. Late results are discarded by the session.
        const auto earliest=fromQuarters(t.ppq+std::max(1.,(units*(attemptLimit+1)+attemptLimit+4)*64./t.sampleRate)*t.bpm/60.);
        adoption=bar*(static_cast<int64_t>(std::floor(static_cast<double>(earliest.value)/bar.value))+1);
        const auto state=baseline.musicalState();const auto& bass=state.development.roles[OutBassShort];
        if(bass.cycle>Tick{}&&adoption>=bass.selected.origin){
            const auto end=bass.selected.origin+bass.cycle*((adoption-bass.selected.origin)/bass.cycle+1);
            if(end-adoption<=bar)adoption=end;
        }
        units=static_cast<int>(std::ceil((toQuarters(adoption+2*bar)-t.ppq)/toQuarters(sixteenth)));
        proofEnd=adoption+2*bar;
        remember(fingerprint(state.identity,previous));
        probe=baseline;baselineProof={};baselineProof.prime(state.execution);candidateProof={};step=0;phase=1;status=Status::searching;
    }
    void advance(){
        using namespace musicaltime;
        if(!phase)return;
        if(phase==1||phase==3){
            auto sim=transport;sim.ppq=transport.ppq+toQuarters(sixteenth)*step;
            const int count=std::max(1,static_cast<int>(std::llround(toQuarters(sixteenth)*sim.sampleRate*60./sim.bpm)));
            events.clear();probe.process(sim,context,count,events);
            auto& proof=phase==1?baselineProof:candidateProof;proof.observe(events,sim,adoption,proofEnd);
            if(phase==1&&!referenceKnown&&sim.ppq+toQuarters(sixteenth)>toQuarters(adoption)+1.e-12){
                reference=comparable(probe.musicalState().identity);referenceIdea=probe.captureInterpretation(context);referenceKnown=true;
            }
            if(phase==3&&!entryKnown&&probe.interpretationCommit()==probeTicket){
                entry=comparable(probe.musicalState().identity);admitted=probe.captureInterpretation(context);entryKnown=true;
            }
            if(events.overflow){phase=0;status=returning?Status::backUnavailable:Status::unavailable;return;}
            if(++step==units){if(phase==1){phase=2;}else finishCandidate();}
        }else{
            if(returning){candidate=requestedBack;++attempts;}
            else{
                if(attempts==attemptLimit){phase=0;status=Status::unavailable;return;}
                std::array<int,kMaxWendungen> choices{};
                int n=0;
                if(context.harmonyLock&&context.lockedHarmony.valid&&!context.custom){const int index=wendungIndex(context.genre,context.lockedHarmony.source,context.profile);if(index>=0)choices[n++]=index;}
                else n=Generator::candidates(context,choices.data(),static_cast<int>(choices.size()));
                if(!n){phase=0;status=Status::unavailable;return;}
                const auto ordinal=(generation-1)*attemptLimit+static_cast<unsigned>(attempts);
                const auto id=wendungAt(context.genre,choices[ordinal%static_cast<unsigned>(n)],context.profile).id;
                probe=baseline;candidate=probe.proposeInterpretation(context,1+static_cast<int>(ordinal%16),id,adoption);++attempts;
            }
            if(!baseline.interpretationAllowed(candidate,context)){++rejectedEligibility;
                if(returning){phase=0;status=Status::backUnavailable;}return;
            }
            probe=baseline;probeTicket=baseline.interpretationCommit()+1;probe.scheduleInterpretation(candidate,probeTicket,adoption);candidateProof={};candidateProof.prime(baseline.musicalState().execution);entryKnown=false;step=0;phase=3;
        }
    }
    const Idea& resultIdea()const{return candidate;}
    uint64_t resultFingerprint()const{return selectedFingerprint;}
private:
    struct Proof {
        std::array<composition::MaterialHash,kNumOutputs> hashes{};
        std::array<int,kNumOutputs> attacks{};
        std::array<std::array<int,128>,16> held{};
        std::array<int,12> pitches{},initial{},last{};
        composition::MaterialHash gates,rearticulations;
        bool initialized=false;
        void prime(const composition::MusicalExecutionState& execution){
            for(int i=0;i<execution.count;++i){const auto& claim=execution.claims[i];
                auto& note=held[claim.channel-1][claim.note];if(!note){note=1;++pitches[claim.note%12];}}
        }
        void initialize(){initial=last=pitches;initialized=true;}
        uint64_t signature()const{composition::MaterialHash h;for(int n:initial)h.add(n);h.add(gates.value);h.add(rearticulations.value);return h.value;}
        void observe(const EventList& list,const Transport& t,musicaltime::Tick origin,musicaltime::Tick end){
            // Physical MIDI, with channel/role/octave-independent comparison.
            // A reattack at the adoption boundary alone is not a new figure:
            // compare the sounding pitch-class counts and subsequent attacks.
            struct Record {int64_t tick;int output,pc,gate,channel,note;};
            std::array<Record,EventList::kCapacity> records{};int n=0;
            for(int i=0;i<list.size;++i){const auto& e=list.events[i];if(e.type||e.out>=kNumOutputs)continue;
                const auto time=musicaltime::fromQuarters(t.ppq+e.offset/t.sampleRate*t.bpm/60.);if(time>=end)continue;
                records[n++]={time.value-origin.value,e.out,e.note%12,e.velocity>0,e.channel-1,e.note};
            }
            std::sort(records.begin(),records.begin()+n,[](const Record& a,const Record& b){return std::tie(a.tick,a.pc,a.gate,a.output)<std::tie(b.tick,b.pc,b.gate,b.output);});
            for(int first=0;first<n;){int next=first+1;while(next<n&&records[next].tick==records[first].tick)++next;
                const auto time=records[first].tick;if(time>0&&!initialized)initialize();
                for(int i=first;i<next;++i){const auto& r=records[i];const int delta=r.gate?1:-1;
                    held[r.channel][r.note]+=delta;pitches[r.pc]+=delta;
                    if(time>=0){auto& h=hashes[r.output];h.add(time);h.add(r.pc);h.add(r.gate);attacks[r.output]+=r.gate;}
                }
                if(time==0)initialize();
                if(time>0){
                    if(pitches!=last){gates.add(time);for(int count:pitches)gates.add(count);last=pitches;}
                    for(int i=first;i<next;++i)if(records[i].gate){rearticulations.add(time);rearticulations.add(records[i].pc);}
                }
                first=next;
            }
            const auto quarterEnd=t.ppq+musicaltime::toQuarters(musicaltime::sixteenth);
            if(!initialized&&quarterEnd>musicaltime::toQuarters(origin)+1.e-9)initialize();
        }
    };
    static composition::MusicalIdentity comparable(composition::MusicalIdentity identity){
        // Anchor IDs name harmonic sources, not distinct sounding material.
        for(auto& role:identity.roles)if(role.foundation.kind==composition::MaterialKind::harmonicAnchor)role.foundation.content=identity.harmonicContent;
        return identity;
    }
    static uint64_t fingerprint(const composition::MusicalIdentity& id,const Idea& idea){
        composition::MaterialHash h;h.add(id.harmonicContent);h.add(idea.pad);h.add(idea.bass);h.add(idea.arp);
        for(int output=0;output<kNumBaseOutputs;++output){const auto& role=id.roles[output];h.add(static_cast<int>(role.foundation.kind));h.add(role.foundation.kind==composition::MaterialKind::harmonicAnchor?id.harmonicContent:role.foundation.content?role.foundation.content:role.foundation.id);h.add(role.rhythm.content);h.add(role.companions);}
        for(int o=kNumBaseOutputs;o<kNumOutputs;++o)if(id.roles[o].foundation.known()){const auto& m=id.roles[o].foundation;h.add(0x4f430000+o);h.add(static_cast<int>(m.kind));h.add(m.content?m.content:m.id);}
        return h.value;
    }
    void remember(uint64_t f){if(recentSize==static_cast<int>(recent.size())){std::move(recent.begin()+1,recent.end(),recent.begin());--recentSize;}recent[recentSize++]=f;}
    void finishCandidate(){
        const auto& resolved=admitted;
        bool matches=entryKnown&&resolved.valid&&resolved.harmony==candidate.harmony&&resolved.borrowed==candidate.borrowed
            &&resolved.pad==candidate.pad&&resolved.bass==candidate.bass&&resolved.arp==candidate.arp&&(!candidate.group||resolved.group==candidate.group);
        // Match actual admission, not a source still being selected two bars
        // later. A correctly played cell may retire on the next chord; that is
        // development, not failed admission. The entire window still has to
        // produce a genuine musical difference through the normal validators.
        for(int i=0;i<9;++i)if(candidate.layers[i])matches&=candidate.layers[i]==resolved.layers[i];
        for(int i=0;i<3;++i)if(candidate.sequences[i])matches&=candidate.sequences[i]==resolved.sequences[i];
        const auto& actual=entry;
        const auto difference=composition::compareIdentity(reference,actual);
        bool heard=false;
        for(int o=0;o<kNumOutputs;++o){const bool material=!composition::sameMaterial(reference.roles[o].foundation,actual.roles[o].foundation)
            ||!composition::sameMaterial(reference.roles[o].rhythm,actual.roles[o].rhythm)
            ||reference.roles[o].companions!=actual.roles[o].companions
            ||(o<2&&referenceIdea.pad!=candidate.pad)||(o>=2&&o<=3&&referenceIdea.bass!=candidate.bass)||(o==OutArp&&referenceIdea.arp!=candidate.arp);
            if((difference.harmony||material)&&candidateProof.attacks[o]>0&&baselineProof.hashes[o].value!=candidateProof.hashes[o].value)heard=true;
        }
        heard=heard&&baselineProof.signature()!=candidateProof.signature();
        const auto f=fingerprint(actual,candidate);
        const bool seen=std::find(recent.begin(),recent.begin()+recentSize,f)!=recent.begin()+recentSize;
        if(!matches)++rejectedFit;if(!heard)++rejectedSilent;if(seen)++rejectedRecent;
        // BACK restores an admitted previous decision, even if its next two
        // bars happen to equal the ongoing development or contain a rest.
        // Admission/fit stays mandatory; only ALT needs new audible material.
        if(matches&&(returning||(heard&&!seen))){
            selectedFingerprint=f;status=Status::waiting;phase=0;
        }else if(returning){status=Status::backUnavailable;phase=0;}
        else phase=2;
    }
    Generator baseline,probe;
    EventList events;
    Settings context;Transport transport;
    Idea previous,candidate,requestedBack,referenceIdea,admitted;
    composition::MusicalIdentity reference,entry;
    std::array<uint64_t,16> recent{};
    Proof baselineProof,candidateProof;
    int phase=0,step=0,units=0,recentSize=0;
    uint64_t generation=1,selectedFingerprint=0,probeTicket=0;
    musicaltime::Tick proofEnd{};
    bool returning=false,referenceKnown=false,entryKnown=false;
};
}
