// Analysis only: enumerate compiled tables/policies without changing or selecting runtime material.
#include "ScoreEngine.h"
#include <iostream>
#include <iomanip>
int main(){using namespace stromscore;using namespace composition;
 std::cout<<"{\"williams_rhythm_cells\":"<<std::size(williamsRhythms)<<",\"barry_rhythm_cells\":"<<std::size(barry::rhythms)<<",\"profiles\":[";bool first=true;
 for(const auto& profile:profileIdentities){Settings s;selectStyle(s,profile.id);if(!first)std::cout<<',';first=false;
  std::cout<<"{\"id\":"<<int(profile.id)<<",\"name\":"<<std::quoted(profile.name)<<",\"genre\":"<<s.genre<<",\"layers\":"<<s.policy.layers.count<<",\"authored_motifs\":"<<s.policy.authoredCount<<",\"sequences\":"<<s.policy.sequences.count<<",\"events\":"<<s.policy.sequences.eventCount<<",\"leads\":"<<s.policy.sequences.leadCount<<",\"harmonies\":[";
  for(int n=0;n<wendungCount(s.genre,profile.id);++n){const auto& w=wendungAt(s.genre,n,profile.id);if(n)std::cout<<',';std::cout<<"{\"id\":"<<int(w.id)<<",\"weight\":"<<harmonicPreference(profile.id,w.id)<<'}';}std::cout<<"],\"compiled_sources\":[";bool sf=true;
  auto sequence=[&](const SequenceSource& a,const char* kind){if(!sf)std::cout<<',';sf=false;std::cout<<"{\"id\":"<<a.id<<",\"kind\":"<<std::quoted(kind)<<",\"reference\":"<<std::quoted(a.reference)<<",\"period\":"<<a.period.value<<",\"tones\":"<<a.tones<<",\"events\":"<<a.count<<",\"outputs\":"<<a.outputs<<'}';};
  for(int n=0;n<s.policy.sequences.count;++n)sequence(s.policy.sequences.sources[n],"sequence");
  for(int n=0;n<s.policy.sequences.eventCount;++n)sequence(s.policy.sequences.events[n],"event");
  for(int n=0;n<s.policy.sequences.leadCount;++n)sequence(s.policy.sequences.leads[n],"lead");
  for(int n=0;n<s.policy.layers.count;++n){const auto& a=s.policy.layers.figures[n];if(!sf)std::cout<<',';sf=false;std::cout<<"{\"id\":"<<a.id<<",\"kind\":\"layer\",\"reference\":"<<std::quoted(a.reference)<<",\"period\":"<<a.period.value<<",\"events\":"<<a.count<<",\"part\":"<<int(a.part)<<'}';}
  const auto* motifs=s.policy.authoredSources;int count=s.policy.authoredCount;if(profile.id==ProfileId::johnBarry){motifs=barry::motifs;count=std::size(barry::motifs);}if(profile.id==ProfileId::johnWilliams){motifs=williamsMotifs;count=std::size(williamsMotifs);}
  for(int n=0;n<count;++n){const auto& a=motifs[n];if(!sf)std::cout<<',';sf=false;std::cout<<"{\"id\":"<<a.id<<",\"kind\":\"motif\",\"period\":"<<(a.unit*a.steps).value<<",\"events\":"<<a.count<<'}';}std::cout<<"]}";
 }
 std::cout<<"],\"piano\":[";first=true;for(const auto& c:colours::pianoCells){if(!first)std::cout<<',';first=false;std::cout<<"{\"id\":"<<c.id<<",\"name\":"<<std::quoted(c.name)<<",\"family\":"<<c.family<<",\"twin\":"<<c.twin<<",\"period\":"<<c.period.value<<",\"cyclic\":"<<c.cyclic<<",\"events\":"<<c.count<<",\"replaces\":"<<c.replaces<<",\"sources\":["<<c.sources[0]<<','<<c.sources[1]<<"]}";}
 std::cout<<"],\"brass\":[";first=true;for(const auto& c:colours::brassScores){if(!first)std::cout<<',';first=false;std::cout<<"{\"id\":"<<c.id<<",\"name\":"<<std::quoted(c.name)<<",\"form\":"<<std::quoted(c.form)<<",\"profile\":"<<c.profile<<",\"harmony\":"<<c.harmony<<",\"period\":"<<c.period.value<<",\"events\":"<<c.count<<",\"required\":"<<c.required<<",\"once\":"<<c.once<<",\"relative\":"<<c.harmonicRelative<<",\"lead_condition\":"<<c.leadCondition<<",\"articulations\":[";
  bool nf=true;for(int f=0;f<7;++f){int count=0;for(int n=0;n<c.count;++n)count+=c.notes[n].articulation==f;if(!nf)std::cout<<',';nf=false;std::cout<<count;}std::cout<<"]}";}
 std::cout<<"]}\n";
}
