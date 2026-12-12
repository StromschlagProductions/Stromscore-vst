#pragma once
int radioGuiTests(const juce::String& directory){
 struct Check final:juce::Timer {
  StromscoreProcessor processor;std::unique_ptr<juce::AudioProcessorEditor> editor;std::vector<std::function<void()>> steps;size_t index=0;juce::String directory;std::shared_ptr<const stromscore::capture::Buffer> oldTake;
  juce::Component* find(const char* id){return drumFind(*editor,id);}
  juce::TextButton& button(const char* id){auto* b=dynamic_cast<juce::TextButton*>(find(id));CHECK(b);return *b;}
  void shot(const juce::String& name){auto rendered=editor->createComponentSnapshot(editor->getLocalBounds());if(directory.isEmpty())return;juce::File folder(directory);CHECK(folder.createDirectory());auto out=folder.getChildFile(name+".png").createOutputStream();CHECK(out&&out->setPosition(0)&&out->truncate().wasOk());CHECK(juce::PNGImageFormat().writeImageToStream(rendered,*out));}
  Check(juce::String path):directory(path){processor.prepareToPlay(48000,128);editor.reset(processor.createEditor());editor->setVisible(true);
   for(int theme=0;theme<2;++theme){
    steps.push_back([this,theme]{processor.uiTheme=theme;button("radio-button").triggerClick();});steps.push_back([]{});
    steps.push_back([this,theme]{CHECK(find("radio-control-0")&&find("radio-control-3"));auto* frequency=dynamic_cast<juce::Slider*>(find("radio-control-4"));CHECK(frequency&&frequency->getValue()==50&&!frequency->isEnabled());auto* rotation=dynamic_cast<juce::ToggleButton*>(find("radio-rotate"));CHECK(rotation);rotation->setToggleState(true,juce::dontSendNotification);rotation->onClick();CHECK(frequency->isEnabled());frequency->setValue(75,juce::sendNotificationSync);CHECK(processor.radio.styleFrequency==.75f);frequency->setValue(50,juce::sendNotificationSync);rotation->setToggleState(false,juce::dontSendNotification);rotation->onClick();CHECK(!frequency->isEnabled());shot("settings-"+juce::String(theme));auto* toggle=dynamic_cast<juce::ToggleButton*>(find("radio-rotate"));CHECK(toggle&&toggle->findColour(juce::ToggleButton::textColourId)==toggle->getLookAndFeel().findColour(juce::PopupMenu::textColourId));button("radio-action").triggerClick();});steps.push_back([]{});
    steps.push_back([this,theme]{CHECK(processor.radio.active&&button("radio-button").getToggleState());CHECK(!find("radio-action"));shot("active-"+juce::String(theme));button("radio-button").triggerClick();});steps.push_back([]{});
    steps.push_back([this]{CHECK(button("radio-action").getButtonText()=="RADIO STOPPEN");button("radio-action").triggerClick();});steps.push_back([]{});
    steps.push_back([this]{CHECK(!processor.radio.active&&!find("radio-action"));});
   }
   steps.push_back([this]{CHECK(processor.midiCapture.toggle());});steps.push_back([]{});
   steps.push_back([this]{shot("rec-armed");processor.midiCapture.before(true,120,4,4,[](auto){});});steps.push_back([]{});
   steps.push_back([this]{shot("rec-running");juce::MidiBuffer out;processor.midiCapture.output(out,true,48000,48000,120,4,4);processor.midiCapture.toggle();processor.midiCapture.before(false,120,4,4,[](auto){});oldTake=processor.midiCapture.take();});steps.push_back([]{});
   steps.push_back([this]{shot("rec-complete");auto* box=dynamic_cast<MidiDragBox*>(find("capture-rec"));CHECK(box&&box->accent==juce::Colours::forestgreen);
#if JUCE_WINDOWS
box->onClick();
#endif
});steps.push_back([]{});
   steps.push_back([this]{
#if JUCE_WINDOWS
auto* dialog=dynamic_cast<juce::AlertWindow*>(juce::Component::getCurrentlyModalComponent());CHECK(dialog);dialog->exitModalState(0);
#endif
});steps.push_back([]{});
   steps.push_back([this]{CHECK(processor.midiCapture.take()==oldTake&&processor.midiCapture.mode==MidiCaptureSession::complete);editor.reset();});startTimer(90);
  }
  ~Check(){editor.reset();}
  void timerCallback()override{steps[index++]();if(index==steps.size()){stopTimer();juce::MessageManager::getInstance()->stopDispatchLoop();}}
 } check(directory);juce::MessageManager::getInstance()->runDispatchLoop();CHECK(check.index==check.steps.size());return 0;
}
