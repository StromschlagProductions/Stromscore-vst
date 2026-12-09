#pragma once
#include "ScoreEngine.h"
#include "InterpretationState.h"
#include "HarmonyLockState.h"
#include <memory>
#include <mutex>
#include <vector>

namespace stromscore::customstyle {
using composition::CustomIdentity;
struct Favorite {juce::String name;CustomIdentity material;};
struct Point {juce::String name;float x=.5f,y=.5f;bool manual=false;CustomIdentity material;};
struct Field {juce::String name="Mein Feld";std::vector<Point> points;composition::CustomMorphPreparation morph;};
struct Library {std::vector<Favorite> favorites;std::vector<Field> fields{{}};int active=0;};
inline juce::String hex(uint64_t n){return juce::String::toHexString(static_cast<juce::int64>(n));}
inline uint64_t number(const juce::ValueTree& t,const char* key){return static_cast<uint64_t>(t.getProperty(key).toString().getHexValue64());}
inline juce::String materialName(const CustomIdentity& f){
    const auto* profile=composition::findProfile(f.idea.profile);
    const auto* harmony=findHarmonyTemplate(f.harmony.source);
    juce::String name=(profile?juce::String(profile->name):juce::String("?"))+juce::String::fromUTF8(" · ")+(harmony?juce::String::fromUTF8(harmony->name):juce::String("Eigene Folge"));
    const char* pad[]={"","LF gehalten","KF Stabs","KF Puls","KF Staccato","KF Gate"};
    if(f.idea.pad>0&&f.idea.pad<kNumPadPatterns)name<<" / "<<pad[f.idea.pad];
    if(f.idea.sequences[1])name<<" / AR #"<<f.idea.sequences[1];else if(f.idea.layers[OutArp])name<<" / AR #"<<f.idea.layers[OutArp];
    else if(f.idea.arp>0){const char* arp[]={"","auf","ab","kreisend","Zelle","Riff","Glitzer","Spruenge","Kaskade","oktatonisch","Quarten","SID"};if(f.idea.arp<kNumArpFigures)name<<" / AR "<<arp[f.idea.arp];}
    if(f.idea.sequences[0])name<<" / KB #"<<f.idea.sequences[0];else if(f.idea.bass>0){const char* bass[]={"","gehalten","Halbe","Viertel","Achtel","Puls","Funk","Pendel","Walking","Wechsel","Herzschlag","gebrochen","Pedal","HiNRG","Galopp"};if(f.idea.bass<kNumBassPatterns)name<<" / Bass "<<bass[f.idea.bass];}
    for(const auto& m:f.motifs)if(m.complete){name<<" / Motiv "<<m.count<<" Toene";break;}return name;
}
inline juce::String validate(const CustomIdentity& f){
    if(!f.valid()||!validLockedHarmony(f.harmony)||!std::isfinite(f.x)||!std::isfinite(f.y)||!std::isfinite(f.z)||f.x<0||f.x>1||f.y<0||f.y>1||f.z<0||f.z>1||f.heard>8191)return "Ungueltige musikalische Identitaet";
    if(f.seed<0||f.seed>9999||f.seedReference<0||f.seedReference>9999)return "Ungueltiger Entwicklungskontext";
    if(f.explicitStyles>7u||(f.explicitArpPulse.value!=0&&f.explicitArpPulse!=musicaltime::sixteenth&&f.explicitArpPulse!=2*musicaltime::sixteenth&&f.explicitArpPulse!=musicaltime::quarter))return "Ungueltige Spielweisenzeit";
    for(float swing:f.motifSwing)if(!std::isfinite(swing)||swing<0||swing>1)return "Ungueltiger Motiv-Swing";
    if(!Generator::customHarmonyReferenceMatches(f.idea.profile,f.idea.borrowed,f.sourceSignature))return "Harmonische Quelle oder Schichtbindung hat sich geaendert";
    if(f.idea.profile!=f.harmony.profile||f.idea.custom!=f.harmony.custom||f.idea.harmony!=f.harmony.source)return "Widerspruechlicher Harmoniebezug";
    Settings s;selectStyle(s,f.idea.profile);s.x=f.x;s.y=f.y;s.z=f.z;s.harmonyLock=true;s.lockedHarmony=f.harmony;s.custom=f.idea.custom;
    if(s.custom){for(int i=0;i<kMaxChords;++i)if(i<f.harmony.count)s.customChords[i]={f.harmony.chords[i].root,f.harmony.chords[i].type,f.harmony.chords[i].bars};else s.customChords[i].bars=0;}
    auto idea=f.idea;if(s.custom)idea.customContent=Generator::customInterpretationContent(s);
    if(!Generator::interpretationAllowed(idea,s,true))return "Fehlende oder unpassende Figurenreferenz";
    for(int o=0;o<9;++o){const auto& m=f.performed[o];
        if(m.kind==composition::MaterialKind::sequence){bool found=false;for(int i=0;i<s.policy.sequences.count;++i){const auto& source=s.policy.sequences.sources[i];if(static_cast<uint32_t>(source.id)==m.id)found=composition::musicalContent(source)==m.content;}if(!found)return "Sequenzquelle fehlt oder hat sich geaendert";}
        if(m.kind==composition::MaterialKind::layer){bool found=false;for(int i=0;i<s.policy.layers.count;++i){const auto& source=s.policy.layers.figures[i];if(static_cast<uint32_t>(source.id)==m.id)found=composition::musicalContent(source)==m.content;}if(!found)return "Schichtquelle fehlt oder hat sich geaendert";}
    }
    for(int o=kNumBaseOutputs;o<kNumOutputs;++o){const auto& m=f.performed[o];if(!m.known())continue;
        if(o==OutPiano&&f.idea.profile==composition::ProfileId::popRock80s&&m.kind==composition::MaterialKind::stockPad&&m.id>0&&m.id<=kNumPadPatterns)continue;
        const bool piano=o==OutPiano&&m.id>500000&&m.id<=500000+std::size(colours::pianoCells);
        const bool brass=o!=OutPiano&&m.id>510000&&m.id<=510000+std::size(colours::brassScores);
        if(m.kind!=composition::MaterialKind::colour||(!piano&&!brass)||m.content!=(colours::notationFingerprint^m.id))return "Unbekannter Orchestral-Colours-Satz";
    }
    for(int id:f.rhythms)if(id){bool found=false;for(const auto& r:composition::barry::rhythms)found|=r.id==id;
        for(const auto& r:composition::williamsRhythms)found|=r.rhythm==id||r.bassId==id;if(!found)return "Unbekannte Rhythmusreferenz";}
    for(int i=0;i<2;++i)if(f.events[i]){bool found=false;const auto* sources=i?s.policy.sequences.leads:s.policy.sequences.events;const int count=i?s.policy.sequences.leadCount:s.policy.sequences.eventCount;
        for(int j=0;j<count;++j)found|=sources[j].id==f.events[i];if(!found)return "Unbekannte Ereignisreferenz";}
    auto knownVocabulary=[&](uint32_t id){
        if(!id)return true;bool found=false;for(int i=0;i<s.policy.authoredCount;++i)found|=static_cast<uint32_t>(s.policy.authoredSources[i].id)==id;
        if(f.idea.profile==composition::ProfileId::johnBarry)for(const auto& m:composition::barry::motifs)found|=static_cast<uint32_t>(m.id)==id;
        if(f.idea.profile==composition::ProfileId::johnWilliams)for(const auto& m:composition::williamsMotifs)found|=static_cast<uint32_t>(m.id)==id;
        for(int i=0;i<s.policy.sequences.eventCount;++i)found|=static_cast<uint32_t>(s.policy.sequences.events[i].id)==id;
        for(int i=0;i<s.policy.sequences.leadCount;++i)found|=static_cast<uint32_t>(s.policy.sequences.leads[i].id)==id;return found;
    };
    for(const auto& m:f.motifs)if(m.complete){
        if(!knownVocabulary(m.vocabularyId))return "Unbekannte Motivquelle";
        if(m.count<2||m.count>8||m.origin< -128||m.origin>255||m.cycleLength.value<0||m.cycleLength.value>960LL*4096)return "Ungueltiges Motiv";
        for(int i=0;i<m.count;++i){const auto& n=m.notes[i];if(n.at.value<0||n.at.value>960LL*4096||n.length.value<=0||n.length.value>960LL*4096||n.interval< -127||n.interval>127||n.velocity<1||n.velocity>127||(i&&n.at<m.notes[i-1].at))return "Ungueltige Motivnote";}
        auto check=m;check.complete=false;check.finish();if(!check.complete||check.identity!=m.identity)return "Motividentitaet stimmt nicht mit Noten ueberein";
    }
    if(composition::customIdentityHash(f)!=f.id)return "Material-Pruefsumme stimmt nicht ueberein";
    return {};
}
inline juce::ValueTree materialState(const CustomIdentity& f){
    juce::ValueTree t("MATERIAL");t.setProperty("version",CustomIdentity::formatVersion,nullptr);t.setProperty("id",hex(f.id),nullptr);t.setProperty("sourceSignature",hex(f.sourceSignature),nullptr);
    t.setProperty("x",f.x,nullptr);t.setProperty("y",f.y,nullptr);t.setProperty("z",f.z,nullptr);t.setProperty("seed",f.seed,nullptr);t.setProperty("seedReference",f.seedReference,nullptr);
    t.setProperty("heard",static_cast<int>(f.heard),nullptr);t.setProperty("heardChords",static_cast<int>(f.heardChords),nullptr);t.setProperty("explicitStyles",static_cast<int>(f.explicitStyles),nullptr);t.setProperty("explicitArpPulse",static_cast<juce::int64>(f.explicitArpPulse.value),nullptr);
    for(int i=0;i<3;++i)t.setProperty("motifSwing"+juce::String(i),f.motifSwing[i],nullptr);
    t.addChild(interpretationState(f.idea),-1,nullptr);t.addChild(harmonyLockState(f.harmony),-1,nullptr);
    for(int o=0;o<kNumOutputs;++o){juce::ValueTree r("ROLE");r.setProperty("output",o,nullptr);const auto& m=f.performed[o];
        r.setProperty("kind",static_cast<int>(m.kind),nullptr);r.setProperty("source",static_cast<int>(m.id),nullptr);r.setProperty("content",hex(m.content),nullptr);r.setProperty("rhythm",o<kNumBaseOutputs?f.rhythms[o]:0,nullptr);t.addChild(r,-1,nullptr);}
    for(int i=0;i<2;++i)t.setProperty("event"+juce::String(i),f.events[i],nullptr);
    for(int i=0;i<3;++i){const auto& m=f.motifs[i];if(!m.complete)continue;juce::ValueTree v("MOTIF");v.setProperty("voice",i,nullptr);
        v.setProperty("identity",hex(m.identity),nullptr);v.setProperty("source",static_cast<int>(m.vocabularyId),nullptr);v.setProperty("origin",m.origin,nullptr);
        v.setProperty("legato",m.legatoAtCapture,nullptr);v.setProperty("performed",m.performedTiming,nullptr);v.setProperty("cycle",static_cast<juce::int64>(m.cycleLength.value),nullptr);
        for(int n=0;n<m.count;++n){const auto& a=m.notes[n];juce::ValueTree note("NOTE");note.setProperty("at",static_cast<juce::int64>(a.at.value),nullptr);note.setProperty("duration",static_cast<juce::int64>(a.length.value),nullptr);note.setProperty("interval",a.interval,nullptr);note.setProperty("velocity",a.velocity,nullptr);v.addChild(note,-1,nullptr);}t.addChild(v,-1,nullptr);}
    return t;
}
inline bool materialFromState(const juce::ValueTree& t,CustomIdentity& f,juce::String& error){
    f={};if(!t.hasType("MATERIAL")||static_cast<int>(t.getProperty("version",0))!=1){error="Unbekanntes Materialformat";return false;}
    f.id=number(t,"id");f.sourceSignature=number(t,"sourceSignature");f.x=t.getProperty("x",-1.f);f.y=t.getProperty("y",-1.f);f.z=t.getProperty("z",-1.f);f.seed=t.getProperty("seed",1);f.seedReference=t.getProperty("seedReference",1);
    f.explicitStyles=static_cast<int>(t.getProperty("explicitStyles",0));f.explicitArpPulse={static_cast<juce::int64>(t.getProperty("explicitArpPulse",0))};
    for(int i=0;i<3;++i)f.motifSwing[i]=t.getProperty("motifSwing"+juce::String(i),0.f);
    f.heard=static_cast<int>(t.getProperty("heard",0));f.heardChords=static_cast<int>(t.getProperty("heardChords",0));
    f.idea=interpretationFromState(t.getChildWithName("INTERPRETATION"));f.harmony=harmonyLockFromState(t.getChildWithName("HARMONY_LOCK"));
    unsigned seenRoles=0,seenVoices=0;
    for(auto child:t){if(child.hasType("ROLE")){const int o=child.getProperty("output",-1);if(o<0||o>=kNumOutputs||(seenRoles&(1u<<o))){error="Ungueltige Rollenreferenz";return false;}seenRoles|=1u<<o;
            const int kind=child.getProperty("kind",-1);if(kind<0||kind>static_cast<int>(composition::MaterialKind::colour)){error="Unbekannte Materialart";return false;}
            f.performed[o]={static_cast<composition::MaterialKind>(kind),static_cast<uint32_t>(static_cast<int>(child.getProperty("source",0))),number(child,"content")};if(o<kNumBaseOutputs)f.rhythms[o]=child.getProperty("rhythm",0);
        }else if(child.hasType("MOTIF")){const int i=child.getProperty("voice",-1);if(i<0||i>2||(seenVoices&(1u<<i))||child.getNumChildren()<2||child.getNumChildren()>8){error="Ungueltige Motivstimme";return false;}seenVoices|=1u<<i;
            auto& m=f.motifs[i];m.complete=true;m.identity=number(child,"identity");m.vocabularyId=static_cast<int>(child.getProperty("source",0));m.origin=child.getProperty("origin",0);
            m.legatoAtCapture=child.getProperty("legato",false);m.performedTiming=child.getProperty("performed",false);m.cycleLength={static_cast<juce::int64>(child.getProperty("cycle",0))};m.count=child.getNumChildren();
            for(int n=0;n<m.count;++n){const auto a=child.getChild(n);if(!a.hasType("NOTE")){error="Ungueltige Motivnote";return false;}m.notes[n]={{static_cast<juce::int64>(a.getProperty("at",-1))},{static_cast<juce::int64>(a.getProperty("duration",0))},static_cast<int>(a.getProperty("interval",0)),static_cast<int>(a.getProperty("velocity",64))};}
        }}
    for(int i=0;i<2;++i)f.events[i]=t.getProperty("event"+juce::String(i),0);
    error=validate(f);return error.isEmpty();
}
inline juce::ValueTree morphState(const composition::CustomMorphPreparation& plan){
    juce::ValueTree t("MORPH");t.setProperty("version",2,nullptr);t.setProperty("fingerprint",hex(plan.fingerprint),nullptr);t.setProperty("harmonic",plan.harmonyEnabled,nullptr);
    for(const auto& e:plan.edges){juce::ValueTree edge("EDGE");edge.setProperty("from",e.from,nullptr);edge.setProperty("to",e.to,nullptr);edge.setProperty("id",hex(e.id),nullptr);
        for(const auto& v:e.states){juce::ValueTree state("STOCK");state.setProperty("bass",v.bass,nullptr);state.setProperty("pad",v.pad,nullptr);edge.addChild(state,-1,nullptr);}
        for(int i=0;i<e.harmony.count;++i){const auto& h=e.harmony.slots[i];juce::ValueTree slot("HARMONY");slot.setProperty("root",h.chord.root,nullptr);slot.setProperty("type",h.chord.type,nullptr);slot.setProperty("bars",h.chord.bars,nullptr);slot.setProperty("bass",h.chord.bass,nullptr);if(h.chord.barDivisor!=1)slot.setProperty("barDivisor",h.chord.barDivisor,nullptr);slot.setProperty("family",h.family,nullptr);slot.setProperty("first",h.first,nullptr);slot.setProperty("last",h.last,nullptr);edge.addChild(slot,-1,nullptr);}t.addChild(edge,-1,nullptr);}return t;
}
inline juce::ValueTree libraryState(const Library& l){
    juce::ValueTree t("CUSTOM_LIBRARY");t.setProperty("version",1,nullptr);t.setProperty("ppq",960,nullptr);t.setProperty("active",l.active,nullptr);
    for(const auto& f:l.favorites){juce::ValueTree v("FAVORITE");v.setProperty("name",f.name,nullptr);v.addChild(materialState(f.material),-1,nullptr);t.addChild(v,-1,nullptr);}
    for(const auto& f:l.fields){juce::ValueTree field("FIELD");field.setProperty("name",f.name,nullptr);if(f.morph.fingerprint)field.addChild(morphState(f.morph),-1,nullptr);
        for(const auto& p:f.points){juce::ValueTree point("POINT");point.setProperty("name",p.name,nullptr);point.setProperty("x",p.x,nullptr);point.setProperty("y",p.y,nullptr);point.setProperty("manual",p.manual,nullptr);point.addChild(materialState(p.material),-1,nullptr);field.addChild(point,-1,nullptr);}t.addChild(field,-1,nullptr);}return t;
}
inline bool libraryFromState(const juce::ValueTree& t,Library& l,juce::String& error){
    if(!t.hasType("CUSTOM_LIBRARY")||static_cast<int>(t.getProperty("version",0))!=1||static_cast<int>(t.getProperty("ppq",0))!=960){error="Unbekanntes Custom-Feldformat";return false;}
    Library result;result.fields.clear();
    for(auto child:t){if(child.hasType("FAVORITE")){Favorite f;f.name=child.getProperty("name").toString();if(!materialFromState(child.getChildWithName("MATERIAL"),f.material,error))return false;result.favorites.push_back(f);
        }else if(child.hasType("FIELD")){Field f;f.name=child.getProperty("name","Mein Feld").toString();for(auto p:child){if(p.hasType("MORPH"))continue;if(!p.hasType("POINT")){error="Unbekannter Feldeintrag";return false;}Point a;
                a.name=p.getProperty("name").toString();a.x=p.getProperty("x",-1.f);a.y=p.getProperty("y",-1.f);a.manual=p.getProperty("manual",false);
                if(!std::isfinite(a.x)||!std::isfinite(a.y)||a.x<0||a.x>1||a.y<0||a.y>1){error="Ungueltige XY-Adresse";return false;}
                if(!materialFromState(p.getChildWithName("MATERIAL"),a.material,error))return false;f.points.push_back(a);}
            // Cache validation/reconstruction is strictly on the document writer.
            // A stale/unknown/tampered derived cache falls back to regular play.
            const auto saved=child.getChildWithName("MORPH");int plans=0;for(auto c:child)plans+=c.hasType("MORPH");
            if(plans==1){const int version=saved.getProperty("version",0);
                if(version==2&&number(saved,"fingerprint")==composition::customMorphFingerprint(f.points)){
                    auto prepared=composition::prepareCustomMorph(f.points,static_cast<bool>(saved.getProperty("harmonic",true)));if(morphState(prepared).isEquivalentTo(saved))f.morph=std::move(prepared);
                }else if(version==1&&number(saved,"fingerprint")==composition::customMorphFingerprint(f.points,1)){
                    // Read an existing M6.1 document once, off-thread. Preserve
                    // its exact textures; harmonic expansion needs the button.
                    auto legacy=morphState(composition::prepareCustomMorph(f.points,false,1));legacy.setProperty("version",1,nullptr);legacy.removeProperty("harmonic",nullptr);
                    if(legacy.isEquivalentTo(saved))f.morph=composition::prepareCustomMorph(f.points,false);
                }
            }
            result.fields.push_back(std::move(f));
        }else{error="Unbekannter Bibliothekseintrag";return false;}}
    result.active=t.getProperty("active",0);if(result.fields.empty()||result.active<0||result.active>=static_cast<int>(result.fields.size())){error="Aktives Feld fehlt";return false;}
    l=std::move(result);return true;
}
inline int nearest(const Field& f,float x,float y){int best=-1;float distance=1e20f;for(size_t i=0;i<f.points.size();++i){const auto& p=f.points[i];const float d=(p.x-x)*(p.x-x)+(p.y-y)*(p.y-y);if(d<distance){distance=d;best=static_cast<int>(i);}}return best;}
// Exact clipped Voronoi polygons, also used in the machine-readable description.
inline std::vector<juce::Point<float>> region(const Field& field,int index){
    std::vector<juce::Point<float>> polygon{{0,0},{1,0},{1,1},{0,1}};const auto& p=field.points[index];
    for(int i=0;i<static_cast<int>(field.points.size())&&!polygon.empty();++i)if(i!=index){const auto& q=field.points[i];
        if(p.x==q.x&&p.y==q.y){if(i<index)polygon.clear();continue;}
        const float ax=q.x-p.x,ay=q.y-p.y,c=(q.x*q.x+q.y*q.y-p.x*p.x-p.y*p.y)*.5f;
        auto value=[&](juce::Point<float> a){return ax*a.x+ay*a.y-c;};std::vector<juce::Point<float>> clipped;
        for(size_t n=0;n<polygon.size();++n){const auto a=polygon[n],b=polygon[(n+1)%polygon.size()];const float va=value(a),vb=value(b);if(va<=0)clipped.push_back(a);if((va<0&&vb>0)||(va>0&&vb<0))clipped.push_back(a+(b-a)*(va/(va-vb)));}polygon=std::move(clipped);
    }return polygon;
}
inline void distribute(Field& field,bool preserveManual){
    const int count=static_cast<int>(field.points.size());if(!count)return;
    const int side=std::max(2,static_cast<int>(std::ceil(std::sqrt(static_cast<double>(count)))));
    std::vector<juce::Point<float>> occupied;for(const auto& p:field.points)if(preserveManual&&p.manual)occupied.push_back({p.x,p.y});
    for(auto& p:field.points)if(!(preserveManual&&p.manual)){float best=-1;juce::Point<float> chosen{.5f,.5f};
        for(int y=0;y<side;++y)for(int x=0;x<side;++x){juce::Point<float> at{.1f+.8f*x/(side-1),.1f+.8f*y/(side-1)};float distance=2;
            for(auto q:occupied)distance=std::min(distance,at.getDistanceSquaredFrom(q));if(distance>best){best=distance;chosen=at;}}
        p.x=chosen.x;p.y=chosen.y;p.manual=false;occupied.push_back(chosen);
    }
}
// Three immutable documents: readers only pin/copy; publication and reclamation
// (including strings/vectors) occur exclusively on the non-audio writer.
class Store {
    static constexpr unsigned writing=1u<<31;
    struct Slot {std::atomic<unsigned> readers{0};std::unique_ptr<Library> document;uint64_t revision=0;};
    mutable std::array<Slot,3> slots;
    std::atomic<int> active{0};mutable std::mutex writer;uint64_t serial=0;
public:
    struct Read {const Library* value=nullptr;std::atomic<unsigned>* readers=nullptr;uint64_t revision=0;
        Read()=default;Read(const Read&)=delete;Read& operator=(const Read&)=delete;
        Read(Read&& other)noexcept:value(other.value),readers(other.readers),revision(other.revision){other.readers=nullptr;}
        ~Read(){if(readers)readers->fetch_sub(1,std::memory_order_release);}};
    Store(){slots[0].document=std::make_unique<Library>();}
    Read read()const{
        Read r;for(int attempt=0;attempt<6;++attempt){const int index=active.load(std::memory_order_acquire);auto& slot=slots[index];auto count=slot.readers.load(std::memory_order_acquire);
            if(count&writing)continue;if(!slot.readers.compare_exchange_weak(count,count+1,std::memory_order_acquire))continue;
            if(active.load(std::memory_order_acquire)==index){r.value=slot.document.get();r.readers=&slot.readers;r.revision=slot.revision;return r;}slot.readers.fetch_sub(1,std::memory_order_release);
        }return r;
    }
    Library copy(uint64_t* revision=nullptr)const{std::lock_guard<std::mutex> lock(writer);const auto& slot=slots[active.load(std::memory_order_acquire)];if(revision)*revision=slot.revision;return *slot.document;}
    bool replace(Library document,std::optional<uint64_t> expected={}){
        std::lock_guard<std::mutex> lock(writer);if(expected&&slots[active.load(std::memory_order_acquire)].revision!=*expected)return false;for(int i=0;i<3;++i)if(i!=active.load(std::memory_order_acquire)){unsigned expected=0;
            if(!slots[i].readers.compare_exchange_strong(expected,writing,std::memory_order_acquire))continue;
            slots[i].document=std::make_unique<Library>(std::move(document));slots[i].revision=++serial;slots[i].readers.store(0,std::memory_order_release);active.store(i,std::memory_order_release);return true;}return false;
    }
};
}
