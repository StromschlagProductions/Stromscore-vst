#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <vector>
#include <tuple>
using namespace stromscore;
using namespace stromscore::composition;
using Recorded=std::tuple<int64_t,int,int,int,int,int>;
struct Result {std::vector<Recorded> notes;CustomIdentity identity;MusicalState state;int ons=0;};
Result render(Settings s,int bars=16,int block=512){
    auto g=std::make_unique<Generator>();auto events=std::make_unique<EventList>();Result r;
    int64_t ledger[16][128]{};const double rate=48000,bpm=120,spq=rate*60/bpm;
    const int64_t count=static_cast<int64_t>(bars*4*s.meterNum*spq/s.meterDen);
    for(int64_t at=0;at<count;){int n=static_cast<int>(std::min<int64_t>(block,count-at));events->clear();g->process({true,at/spq,bpm,rate},s,n,*events);CHECK(!events->overflow);
        for(int i=0;i<events->size;++i){const auto& e=events->events[i];r.notes.emplace_back(at+e.offset,e.channel,e.note,e.velocity,e.out,e.type);if(e.type==0){if(e.velocity){++r.ons;CHECK(++ledger[e.channel-1][e.note]==1);}else CHECK(--ledger[e.channel-1][e.note]==0);}}
        const auto heard=g->captureCustomIdentity(s);if(heard.valid())r.identity=heard;at+=n;
    }
    r.state=g->musicalState();events->clear();g->process({false,count/spq,bpm,rate},s,64,*events);
    for(int i=0;i<events->size;++i){const auto& e=events->events[i];if(e.type==0&&!e.velocity)CHECK(--ledger[e.channel-1][e.note]==0);}
    for(auto& channel:ledger)for(auto n:channel)CHECK(n==0);return r;
}
std::vector<Recorded> transitions(const CustomIdentity& first,const CustomIdentity& second,int block,int numerator=4,int denominator=4,double bpm=120){
    Settings s;selectStyle(s,first.idea.profile);s.customField=true;s.favorite=first;s.scene=false;s.melody=true;s.automaticDevelopment=true;s.z=.65f;s.meterNum=numerator;s.meterDen=denominator;
    auto g=std::make_unique<Generator>();auto events=std::make_unique<EventList>();std::vector<Recorded> result;
    const double spq=48000.*60/bpm;const int64_t bar=static_cast<int64_t>(spq*4*numerator/denominator),total=32*bar;int ledger[16][128]{};
    for(int64_t at=0;at<total;){int n=static_cast<int>(std::min<int64_t>(block,total-at));const int64_t control=137;
        n=static_cast<int>(std::min<int64_t>(n,control-(at%control)));const int section=static_cast<int>((at/control*control)/bar);
        s.favorite=section>=5?second:first;s.harmonyLock=section>=4&&section<9;s.density=section>=12&&section<16?.15f:1;
        events->clear();{NoAllocations guard;g->process({true,at/spq,bpm,48000},s,n,*events);}CHECK(!events->overflow);
        for(int i=0;i<events->size;++i){const auto& e=events->events[i];result.emplace_back(at+e.offset,e.channel,e.note,e.velocity,e.out,e.type);if(!e.type){if(e.velocity)CHECK(++ledger[e.channel-1][e.note]==1);else CHECK(--ledger[e.channel-1][e.note]==0);}}
        if(section>=5&&section<9)CHECK(g->customIdentityInUse()==first.id);
        if(section==19)CHECK(g->customIdentityInUse()==second.id);
        at+=n;
    }
    events->clear();g->process({false,total/spq,bpm,48000},s,64,*events);for(int i=0;i<events->size;++i){const auto& e=events->events[i];if(!e.type&&!e.velocity)CHECK(--ledger[e.channel-1][e.note]==0);}for(auto& channel:ledger)for(int n:channel)CHECK(n==0);
    // Warm backward loop and cold seek reconstruct immutable material independently.
    s.customField=true;s.favorite=first;events->clear();g->process({true,12,bpm,48000},s,512,*events);CHECK(g->customIdentityInUse()==first.id);
    events->clear();g->process({true,4,bpm,48000},s,512,*events);CHECK(!events->overflow);events->clear();g->process({false,4,bpm,48000},s,64,*events);
    return result;
}
void pendingBackwardSeek(const CustomIdentity& first,const CustomIdentity& second){
    Settings s;s.customField=true;s.favorite=first;s.melody=true;s.automaticDevelopment=true;s.z=.65f;
    auto g=std::make_unique<Generator>();auto events=std::make_unique<EventList>();int ledger[16][128]{};bool verified=false;
    auto perform=[&](Transport t){events->clear();{NoAllocations guard;g->process(t,s,512,*events);}CHECK(!events->overflow);
        for(int i=0;i<events->size;++i){const auto& e=events->events[i];if(!e.type){if(e.velocity)CHECK(++ledger[e.channel-1][e.note]==1);else CHECK(--ledger[e.channel-1][e.note]==0);}}};
    for(int at=0;at<64*96000&&!verified;at+=512){perform({true,at/24000.,120,48000});const auto state=g->musicalState();
        for(const auto& v:state.development.voices)if(v.started&&v.planned&&v.begin>musicaltime::quarter*8&&v.end>state.development.observedAt){
            s.favorite=second;perform({true,(at+512)/24000.,120,48000});CHECK(g->customTransitionAt());
            perform({true,2,120,48000});CHECK(!g->customTransitionAt()&&g->customIdentityInUse()==second.id);
            perform({false,2,120,48000});for(auto& channel:ledger)for(int n:channel)CHECK(n==0);verified=true;break;
        }
    }CHECK(verified);
    puts("Custom pending backward seek: no old motif deadline, requested identity adopted, balanced note ownership");
}
int main(){
    std::vector<CustomIdentity> captured;int motifs=0;
    for(int profile=0;profile<8;++profile){Settings s;selectStyle(s,static_cast<ProfileId>(profile));s.x=.4f;s.y=.78f;s.z=.65f;s.melody=true;s.scene=false;s.automaticDevelopment=true;
        auto original=render(s);CHECK(original.ons>0);CHECK(original.identity.valid());const auto f=original.identity;captured.push_back(f);for(const auto& m:f.motifs)motifs+=m.complete;
        CHECK(f.id==customIdentityHash(f));CHECK(f.heard);CHECK(f.harmony.source==original.state.identity.harmony);
        for(int o=0;o<9;++o)if(f.heard&(1u<<o))CHECK(f.performed[o].known());
        s.customField=true;s.favorite=f;s.x=.01f;s.y=.01f;auto a=render(s);
        s.x=.99f;s.y=.99f;auto b=render(s);CHECK(a.notes==b.notes);CHECK(a.ons>0);CHECK(a.state.identity.harmony==f.harmony.source);
        CHECK(a.identity.id==f.id);CHECK(a.state.identity.style==f.idea.profile);
        for(int i=0;i<f.harmony.count;++i)CHECK(a.state.identity.chords[i].type==f.harmony.chords[i].type);
        for(int i=0;i<3;++i)if(f.motifs[i].complete)CHECK(a.state.development.voices[i].material.identity==f.motifs[i].identity);
        auto c=render(s,16,128);CHECK(b.notes==c.notes);
        s.z=.95f;s.density=.2f;auto sparse=render(s);CHECK(sparse.ons>0);CHECK(sparse.state.identity.harmony==f.harmony.source);
        for(int key=0;key<12;++key){s.key=key;auto transposed=render(s,2);CHECK(transposed.ons>0);CHECK(transposed.identity.id==f.id);}
    }
    CHECK(motifs>0);
    {auto context=captured[0];context.y=.1f;context.id=customIdentityHash(context);CHECK(context.id!=captured[0].id&&customFamilyHash(context)==customFamilyHash(captured[0]));
     CustomHistory history;history.add(captured[0]);history.add(context);CHECK(history.count==1&&history.ideas[0].id==context.id);
     Settings s;s.customField=true;s.favorite=captured[0];const auto energy=render(s,2);s.favorite=context;const auto calm=render(s,2);CHECK(energy.notes!=calm.notes);
    }
    Settings own;own.automaticDevelopment=true;own.custom=true;own.x=.4f;own.y=.8f;own.z=.6f;own.padPattern=PadStabs;own.bassPattern=BassQuarter;own.arpFigure=ArpCircle;own.arpRate=RateSixteenth;own.swing=.35f;
    for(int i=0;i<kMaxChords;++i)own.customChords[i]={i%2?7:0,i%2?Maj:Min,1};
    const auto recordedOwn=render(own,16);CHECK(recordedOwn.identity.valid()&&recordedOwn.identity.idea.custom);CHECK(recordedOwn.identity.explicitStyles==7u&&recordedOwn.identity.explicitArpPulse==musicaltime::sixteenth);
    own.custom=false;own.padPattern=PadAuto;own.bassPattern=BassAuto;own.arpFigure=ArpAuto;own.arpRate=RateAuto;own.customField=true;own.favorite=recordedOwn.identity;
    const auto ownReplay=render(own,16);CHECK(ownReplay.ons>0);CHECK(ownReplay.state.identity.customHarmony);CHECK(ownReplay.state.identity.chordCount==recordedOwn.identity.harmony.count);
    for(int i=0;i<recordedOwn.identity.harmony.count;++i)CHECK(ownReplay.state.identity.chords[i].root==recordedOwn.identity.harmony.chords[i].root);

    for(double bpm:{97.,120.,143.5})for(auto meter:std::array<std::pair<int,int>,4>{{{4,4},{3,8},{5,8},{7,8}}}){
        const auto a=transitions(captured[0],captured[5],128,meter.first,meter.second,bpm),b=transitions(captured[0],captured[5],1024,meter.first,meter.second,bpm);
        CHECK(a.size()==b.size());int differences=0;int64_t maximum=0;
        for(size_t i=0;i<a.size();++i){auto x=a[i],y=b[i];const auto ax=std::get<0>(x),by=std::get<0>(y);std::get<0>(x)=std::get<0>(y)=0;
            if(x!=y||std::abs(ax-by)>1)std::cerr<<"Transition mismatch "<<meter.first<<"/"<<meter.second<<" bpm "<<bpm<<" at "<<ax<<" / "<<by<<"\n";
            CHECK(x==y&&std::abs(ax-by)<=1);differences+=ax!=by;maximum=std::max<int64_t>(maximum,std::abs(ax-by));
        }
        std::cout<<"Custom transition "<<meter.first<<"/"<<meter.second<<" bpm "<<bpm<<": "<<a.size()<<" events, "<<differences<<" sample roundings, max "<<maximum<<"\n";
    }
    pendingBackwardSeek(captured[3],captured[5]);
    Settings empty;empty.customField=true;CHECK(render(empty,2).ons==0);
    puts("CustomIdentity: eight heard styles, relocation, block sizes, density, twelve keys, note ownership passed");
}
