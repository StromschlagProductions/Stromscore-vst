#pragma once
int capture42GuiTests(const juce::String& directory){
 struct Check final:juce::Timer {
  StromscoreProcessor processor;std::unique_ptr<juce::AudioProcessorEditor> editor;std::vector<std::function<void()>> steps;size_t index=0;juce::String directory;
  juce::Component* find(const char* id){return drumFind(*editor,id);}
  void shot(const juce::String& name){if(directory.isEmpty())return;juce::File folder(directory);CHECK(folder.createDirectory());auto out=folder.getChildFile(name+".png").createOutputStream();CHECK(out&&out->setPosition(0)&&out->truncate().wasOk());CHECK(juce::PNGImageFormat().writeImageToStream(editor->createComponentSnapshot(editor->getLocalBounds()),*out));}
  Check(juce::String dir):directory(std::move(dir)){
   processor.prepareToPlay(48000,128);editor.reset(processor.createEditor());editor->setVisible(true);
   // Restore a saved count while this same editor is open. An old prepared
   // export must not remain attached to a different restored bar count.
   steps.push_back([this]{auto* box=dynamic_cast<MidiDragBox*>(find("midi-export"));CHECK(box&&box->label=="MIDI 8");box->readyFile=juce::File(__FILE__);juce::MemoryBlock state;processor.getStateInformation(state);auto xml=juce::AudioProcessor::getXmlFromBinary(state.getData(),int(state.getSize()));CHECK(xml);xml->setAttribute("exportTakte",4096);juce::AudioProcessor::copyXmlToBinary(*xml,state);processor.setStateInformation(state.getData(),int(state.getSize()));});steps.push_back([]{});
   steps.push_back([this]{auto* box=dynamic_cast<MidiDragBox*>(find("midi-export"));CHECK(box&&box->label=="MIDI 4096"&&!box->readyFile.existsAsFile());});
   for(int theme=0;theme<2;++theme)for(int width:{1200,960,600}){
    steps.push_back([this,theme,width]{processor.uiTheme=theme;processor.uiWidth=width;});steps.push_back([]{});
    steps.push_back([this,theme,width]{CHECK(find("capture-rec")->getBounds()==juce::Rectangle<int>(490,280,56,26));CHECK(find("capture-play")->getBounds()==juce::Rectangle<int>(548,280,26,26));CHECK(!find("capture-play")->isEnabled());shot("idle-"+juce::String(theme)+"-"+juce::String(width));});
   }
   steps.push_back([this]{processor.uiTheme=0;processor.uiWidth=1200;CHECK(processor.midiCapture.toggle());});steps.push_back([]{});
   steps.push_back([this]{CHECK(dynamic_cast<MidiDragBox*>(find("capture-rec"))->label.contains("REC"));shot("armed");processor.midiCapture.before(true,120,4,4,[](auto){});});steps.push_back([]{});
   steps.push_back([this]{shot("recording");juce::MidiBuffer out;out.addEvent(juce::MidiMessage::noteOn(1,60,juce::uint8(99)),0);processor.midiCapture.output(out,true,48000,48000,120,4,4);processor.midiCapture.toggle();processor.midiCapture.before(false,120,4,4,[](auto){});});steps.push_back([]{});
   steps.push_back([this]{CHECK(find("capture-play")->isEnabled());CHECK(dynamic_cast<MidiDragBox*>(find("capture-rec"))->label=="0:01");shot("complete");editor.reset();});startTimer(90);
  }
  ~Check(){editor.reset();}
  void timerCallback()override{steps[index++]();if(index==steps.size()){stopTimer();juce::MessageManager::getInstance()->stopDispatchLoop();}}
 } check(directory);juce::MessageManager::getInstance()->runDispatchLoop();CHECK(check.index==check.steps.size());return 0;
}
