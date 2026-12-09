#pragma once
#include "ArticulationState.h"
#include <vector>

// Message-thread files only. Projects keep complete Config/name snapshots;
// no profile path or external file is consulted by the audio processor.
class ArticulationProfiles {
public:
 struct Entry { juce::File file;juce::String name;stromscore::articulation::Config config; };
 static juce::String factoryName(int index){
  static const char* names[]={"Abbey Road One Foundations Horns","Abbey Road One Foundations Trumpets","Abbey Road One Foundations Low Brass",
   "Abbey Road One Thematic Horns","Abbey Road One Thematic Trumpets","Abbey Road One Grand Brass"};
  return index>=0&&index<6?juce::String(names[index]):juce::String{};
 }
 static bool factoryReady(int index){return index>=0&&index<3;}
 static stromscore::articulation::Config factoryConfig(){
  stromscore::articulation::Config c;for(int i=0;i<stromscore::articulation::count;++i)c.keys[i]=i;return c;
 }
 static bool factoryAlias(const juce::String& name,int index){
  if(!factoryReady(index))return false;
  return name==factoryName(index)||name==ArticulationState::Document{}.names[index];
 }
 static juce::File defaultDirectory(){
  #if JUCE_LINUX || JUCE_BSD
   const auto configured=juce::SystemStats::getEnvironmentVariable("XDG_CONFIG_HOME",{});
   const auto base=juce::File::isAbsolutePath(configured)?juce::File(configured):juce::File::getSpecialLocation(juce::File::userHomeDirectory).getChildFile(".config");
  #else
   const auto base=juce::File::getSpecialLocation(juce::File::userApplicationDataDirectory);
  #endif
  return base.getChildFile("Stromschlag Audio/STROMSCORE/Instrument Profiles");
 }
 explicit ArticulationProfiles(juce::File folder=defaultDirectory()):directory(std::move(folder)){}
 const juce::File& folder()const{return directory;}
 static bool read(const juce::File& file,Entry& result,juce::String& error){
  if(!file.existsAsFile()||file.getSize()>65536){error=juce::String::fromUTF8("Profildatei fehlt oder ist zu groß");return false;}
  auto xml=juce::XmlDocument::parse(file);Entry next;next.file=file;
  if(!xml||!ArticulationState::parse(juce::ValueTree::fromXml(*xml),next.config,next.name)||next.name.trim().isEmpty()){
   error=juce::String::fromUTF8("Ungültiges Instrumentenprofil");return false;}
  result=next;return true;
 }
 std::vector<Entry> scan(int* invalid=nullptr)const{
  std::vector<Entry> result;int rejected=0;
  for(const auto& file:directory.findChildFiles(juce::File::findFiles,false,"*.strominstrument")){
   Entry entry;juce::String error;if(read(file,entry,error))result.push_back(entry);else ++rejected;
  }
  std::sort(result.begin(),result.end(),[](const auto& a,const auto& b){const int names=a.name.compareIgnoreCase(b.name);return names?names<0:a.file.getFileName().compareIgnoreCase(b.file.getFileName())<0;});
  if(invalid)*invalid=rejected;return result;
 }
 static bool write(const juce::File& target,const stromscore::articulation::Config& config,const juce::String& name,juce::String& error){
  if(!config.valid()||name.trim().isEmpty()||name.length()>128){error=juce::String::fromUTF8("Ungültiger Profilname oder ungültige Zuordnung");return false;}
  juce::TemporaryFile temp(target);auto xml=ArticulationState::profile(config,name).createXml();
  if(!xml||!xml->writeTo(temp.getFile())||!temp.overwriteTargetFileWithTemporary()){
   error="Instrumentenprofil konnte nicht gespeichert werden";return false;}
  return true;
 }
 bool save(const stromscore::articulation::Config& config,const juce::String& name,Entry& result,juce::String& error)const{
  if(directory.createDirectory().failed()){error="Profilordner konnte nicht angelegt werden";return false;}
  auto stem=juce::File::createLegalFileName(name.trim()).substring(0,100);if(stem.isEmpty())stem="Instrument";
  const auto file=directory.getNonexistentChildFile(stem,".strominstrument",false);
  if(!write(file,config,name.trim(),error))return false;
  result={file,name.trim(),config};return true; // Always a new user copy; factories are immutable data.
 }
private:
 juce::File directory;
};
