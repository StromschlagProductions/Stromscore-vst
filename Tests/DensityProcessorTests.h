static int testDensityProcessor(){
 auto p=std::make_unique<StromscoreProcessor>();auto q=std::make_unique<StromscoreProcessor>();
 CHECK(p->currentSettings().density==1.f&&q->currentSettings().density==1.f);
 CHECK(p->apvts.getParameter("dichte")->isAutomatable());
 setParam(*p,"dichte",.23f);CHECK(std::abs(p->currentSettings().density-.23f)<1.e-6f&&q->currentSettings().density==1.f);
 juce::MemoryBlock state;p->getStateInformation(state);q->setStateInformation(state.getData(),static_cast<int>(state.getSize()));CHECK(std::abs(q->currentSettings().density-.23f)<1.e-6f);
 setParam(*p,"dichte",.8f);CHECK(std::abs(q->currentSettings().density-.23f)<1.e-6f);
 auto xml=juce::AudioProcessor::getXmlFromBinary(state.getData(),static_cast<int>(state.getSize()));CHECK(xml);auto tree=juce::ValueTree::fromXml(*xml);tree.removeChild(tree.getChildWithProperty("id","dichte"),nullptr);
 juce::MemoryBlock absent;auto old=tree.createXml();juce::AudioProcessor::copyXmlToBinary(*old,absent);q->setStateInformation(absent.getData(),static_cast<int>(absent.getSize()));CHECK(q->currentSettings().density==1.f);
 // Reuse the production lock/ALT/BACK/state/notes+CC export proof at reduced density.
 return testHarmonyLockProcessor(.35f);
}
