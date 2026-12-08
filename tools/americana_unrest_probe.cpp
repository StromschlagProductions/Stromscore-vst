#include "ScoreEngine.h"
#include "TestSupport.h"
#include <memory>
#include <vector>
#include <tuple>
using namespace stromscore;
namespace stromscore {struct ExecutionTestAccess {
 static unsigned mask(const Generator& g,musicaltime::Tick at,int key){auto pos=g.locate(at);const auto& c=g.W().ch[pos.chordIdx];unsigned mask=0;for(int n=0;n<kShapes[c.type].n;++n)mask|=composition::pitchBit(key+c.root+kShapes[c.type].iv[n]);if(const auto* h=findHarmonyTemplate(g.W().id)){(void)h;mask|=composition::pitchBit(key+c.bass);}return mask;}
};}
using Row=std::tuple<int64_t,int,int,int,int,int>;
static auto render(int key,int block,bool gesture){Settings s;selectStyle(s,composition::ProfileId::americana);s.key=key;const auto& source=wendungAt(GenreScore,wendungIndex(GenreScore,static_cast<WendungId>(120025),composition::ProfileId::americana),composition::ProfileId::americana);s.x=source.x;s.y=source.y;s.z=0;s.seed=23;s.variety=0;s.change=ChangeBeat;s.melody=true;s.melodyMotif=true;s.motif=true;s.dynamics=true;
 auto g=std::make_unique<Generator>();auto out=std::make_unique<EventList>();std::vector<Row> rows;int ledger[16][128]{};constexpr int64_t total=64*28800;constexpr float z[]={0,.2f,.6f,1,.6f,.2f,0,.6f};
 auto collect=[&](int64_t sample){for(int i=0;i<out->size;++i){const auto& e=out->events[i];rows.emplace_back(sample+e.offset,e.type,e.channel,e.note,e.velocity,e.out);if(e.type)continue;auto& open=ledger[e.channel-1][e.note];if(e.velocity){CHECK(!open);open=1;if(e.out==OutPadLong){auto at=musicaltime::Tick{std::llround((sample+e.offset)/30.)};CHECK(ExecutionTestAccess::mask(*g,at,key)&composition::pitchBit(e.note));}}else{CHECK(open);open=0;}}};
 for(int64_t at=0;at<total;){int n=int(std::min<int64_t>({block,total-at,28800-at%28800}));s.z=gesture?z[(at/28800)/8]:0;out->clear();{NoAllocations guard;g->process({true,at/28800.,100,48000},s,n,*out);}CHECK(!out->overflow);collect(at);at+=n;}
 out->clear();g->process({false,64,100,48000},s,64,*out);collect(total);for(auto& channel:ledger)for(int note:channel)CHECK(!note);return rows;
}
int main(){for(int key=0;key<12;++key){const auto a=render(key,64,true),b=render(key,512,true);CHECK(a==b);const auto control=render(key,64,false);CHECK(a!=control);auto harmonic=[](const auto& rows){std::vector<Row> result;for(const auto& row:rows)if(std::get<5>(row)==OutPadLong)result.push_back(row);return result;};CHECK(harmonic(a)!=harmonic(control));}std::cout<<"12 keys: actual dynamic unrest0/.2/.6/1/reversal, LF pitch consistency, MIDI+CC block equivalence, balanced physical ownership; dynamic output differs from matched static control\n";}
