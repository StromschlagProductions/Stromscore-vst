#pragma once
static int testStyleArchitectureV4()
{
 using namespace stromscore;using composition::ProfileId;
 CHECK(StromscoreProcessor::profileNames().size()==11);
 for(int old=0;old<7;++old)for(int genre=0;genre<2;++genre){
  StromscoreProcessor source,loaded;setParam(source,"komponist",old);setParam(source,"kanal3",10);setParam(source,"oct2",0);
  juce::MemoryBlock saved;source.getStateInformation(saved);auto xml=juce::AudioProcessor::getXmlFromBinary(saved.getData(),static_cast<int>(saved.getSize()));CHECK(xml);
  auto state=juce::ValueTree::fromXml(*xml);state.removeProperty("styleSchema",nullptr);state.getChildWithProperty("id","genre").setProperty("value",static_cast<float>(genre),nullptr);
  auto legacyXml=state.createXml();juce::MemoryBlock legacy;juce::AudioProcessor::copyXmlToBinary(*legacyXml,legacy);loaded.setStateInformation(legacy.getData(),static_cast<int>(legacy.getSize()));
  const auto s=loaded.currentSettings();CHECK(static_cast<int>(s.profile)==(genre?7:old));CHECK(s.genre==genre);CHECK(s.channel[2]==11&&s.octave[kBass]==-2);
  loaded.getStateInformation(saved);StromscoreProcessor again;again.setStateInformation(saved.getData(),static_cast<int>(saved.getSize()));CHECK(again.currentSettings().profile==s.profile);
 }
 for(int style=0;style<8;++style){
  StromscoreProcessor q,restored;setParam(q,"komponist",style);CHECK(!q.apvts.getParameter("genre")->isAutomatable());
  setParam(q,"genre",1);CHECK(static_cast<int>(q.currentSettings().profile)==style);CHECK(q.currentSettings().genre==(style==7?GenrePopRock:GenreScore));
  juce::MemoryBlock saved;q.getStateInformation(saved);restored.setStateInformation(saved.getData(),static_cast<int>(saved.getSize()));CHECK(static_cast<int>(restored.currentSettings().profile)==style);
  setParam(restored,"genre",0);CHECK(static_cast<int>(restored.currentSettings().profile)==style);
 }
 std::cout<<"4.0 styles: 14 legacy imports, eight new roundtrips; obsolete genre inert; routing and octaves preserved\n";return 0;
}
