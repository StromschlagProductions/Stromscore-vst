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
int main(){
    for(int profile=0;profile<8;++profile){Settings s;selectStyle(s,static_cast<ProfileId>(profile));s.x=.4f;s.y=.78f;s.z=.65f;s.melody=true;s.scene=false;s.automaticDevelopment=true;
        auto original=render(s);CHECK(original.ons>0);CHECK(original.identity.valid());const auto f=original.identity;
        CHECK(f.id==customIdentityHash(f));CHECK(f.heard);CHECK(f.harmony.source==original.state.identity.harmony);
        for(int o=0;o<9;++o)if(f.heard&(1u<<o))CHECK(f.performed[o].known());
        s.customField=true;s.favorite=f;s.x=.01f;s.y=.01f;auto a=render(s);
        s.x=.99f;s.y=.99f;auto b=render(s);CHECK(a.notes==b.notes);CHECK(a.ons>0);CHECK(a.state.identity.harmony==f.harmony.source);
        CHECK(a.identity.id==f.id);CHECK(a.state.identity.style==f.idea.profile);
        auto c=render(s,16,128);CHECK(b.notes==c.notes);
        s.z=.95f;s.density=.2f;auto sparse=render(s);CHECK(sparse.ons>0);CHECK(sparse.state.identity.harmony==f.harmony.source);
        for(int key=0;key<12;++key){s.key=key;auto transposed=render(s,2);CHECK(transposed.ons>0);CHECK(transposed.identity.id==f.id);}
    }
    Settings empty;empty.customField=true;CHECK(render(empty,2).ons==0);
    puts("CustomIdentity: eight heard styles, relocation, block sizes, density, twelve keys, note ownership passed");
}
