// Offline document/publication scale probe; actual saved mixed-field material.
#include "PluginProcessor.h"
#include "TestSupport.h"
#include <chrono>
#include <memory>
#include <iostream>
using namespace stromscore;
int main(int argc,char** argv){CHECK(argc==2);juce::ScopedJuceInitialiser_GUI gui;
 const auto xml=juce::XmlDocument::parse(juce::File(juce::String(argv[1])));CHECK(xml);customstyle::Library source;juce::String error;CHECK(customstyle::libraryFromState(juce::ValueTree::fromXml(*xml),source,error));
 for(int count:{3,5,10,20,30,50,100}){auto library=source;auto& field=library.fields[0];field.points.clear();int side=int(std::ceil(std::sqrt(count)));for(int i=0;i<count;++i){auto point=source.fields[0].points[i%source.fields[0].points.size()];point.x=float(i%side)/side;point.y=float(i/side)/side;field.points.push_back(point);}
  const auto start=std::chrono::steady_clock::now();field.morph=composition::prepareCustomMorph(field.points);auto p=std::make_unique<StromscoreProcessor>();CHECK(p->replaceCustomLibrary(library,error));juce::MemoryBlock state;p->getStateInformation(state);auto restored=std::make_unique<StromscoreProcessor>();restored->setStateInformation(state.getData(),int(state.getSize()));const auto decoded=restored->customLibrary();CHECK(decoded.fields[0].points.size()==size_t(count)&&decoded.fields[0].morph.fingerprint==field.morph.fingerprint);CHECK(customstyle::morphState(decoded.fields[0].morph).isEquivalentTo(customstyle::morphState(field.morph)));
  const auto micros=std::chrono::duration_cast<std::chrono::microseconds>(std::chrono::steady_clock::now()-start).count();std::cout<<count<<','<<field.morph.edges.size()<<','<<state.getSize()<<','<<micros<<'\n';
 }
}
