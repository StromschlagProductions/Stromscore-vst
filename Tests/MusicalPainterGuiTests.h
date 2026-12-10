#pragma once
#include "UiPreferences.h"
int musicalPainterGuiTests(const juce::String& directory)
{
 struct Check final:juce::Timer {
  StromscoreProcessor processor;std::unique_ptr<juce::AudioProcessorEditor> editor;std::vector<std::function<void()>> steps;size_t index=0;juce::String directory;bool original=false;juce::String before;
  juce::Component* find(const juce::String& id){return drumFind(*editor,id);}
  juce::TextButton& button(const juce::String& id){auto* b=dynamic_cast<juce::TextButton*>(find(id));CHECK(b);return *b;}
  std::vector<LayerView*> boxes(){std::vector<LayerView*> r;std::function<void(juce::Component&)> scan=[&](auto& c){if(auto* l=dynamic_cast<LayerView*>(&c))r.push_back(l);for(auto* child:c.getChildren())scan(*child);};scan(*editor);return r;}
  void shot(const juce::String& name){if(directory.isEmpty())return;juce::File folder(directory);folder.createDirectory();auto stream=folder.getChildFile(name+".png").createOutputStream();CHECK(stream);CHECK(stream->setPosition(0)&&stream->truncate().wasOk());CHECK(juce::PNGImageFormat().writeImageToStream(editor->createComponentSnapshot(editor->getLocalBounds()),*stream));}
  Check(juce::String dir):directory(std::move(dir)){
   original=StromscoreUiPreferences::instance().sceneExpanded();StromscoreUiPreferences::instance().setSceneExpanded(false);processor.prepareToPlay(48000,128);
   editor.reset(processor.createEditor());editor->addToDesktop(0);editor->setVisible(true);before=processor.apvts.copyState().toXmlString();
   for(int theme=0;theme<2;++theme)for(bool expanded:{false,true})for(int width:{1200,960,600}){
    steps.push_back([this,theme,expanded,width]{processor.uiTheme=theme;processor.uiWidth=width;StromscoreUiPreferences::instance().setSceneExpanded(expanded);});
    steps.push_back([]{});
    steps.push_back([this,theme,expanded,width]{CHECK(editor->getWidth()==width);CHECK(editor->getHeight()==juce::roundToInt(width*(expanded?660.f:600.f)/1200));
     CHECK(find("scene-finish")->isShowing()&&find("drum-global-mute")->isShowing()&&find("drum-global-solo")->isShowing());CHECK(button("drum-global-mute").getButtonText()=="M"&&button("drum-global-solo").getButtonText()=="S");
     auto b=boxes();CHECK(b.size()==6);for(auto* x:b){CHECK(x->getHeight()==220&&x->getY()==(expanded?428:368));CHECK(x->soloButton.isShowing()&&x->muteButton.isShowing());}
     LayerView* melody=nullptr;for(auto* x:b)if(x->index==stromscore::kMelodie)melody=x;CHECK(melody);
     CHECK(find("drum-monitor-label")->getX()==melody->getX()+12);
     CHECK(find("drum-global-mute")->getX()==melody->getX()+melody->muteButton.getX());
     CHECK(find("drum-global-solo")->getX()==melody->getX()+melody->soloButton.getX());
     CHECK(find("drum-midi-activity")->getX()==melody->getX()+159);
     CHECK(find("drum-monitor-label")->getY()==(expanded?390:332));
     CHECK(find("scene-finish")->getBounds()==juce::Rectangle<int>(720,expanded?362:332,132,24));
     CHECK(drumEnding(*editor)&&drumEnding(*editor)->isShowing()&&drumEnding(*editor)->getBounds()==juce::Rectangle<int>(858,expanded?362:332,118,24));
     CHECK(!find("scene-status")->getBounds().intersects(find("scene-finish")->getBounds()));
     CHECK(processor.apvts.copyState().toXmlString()==before);shot("main-"+juce::String(theme?"light":"dark")+"-"+(expanded?"expanded":"folded")+"-"+juce::String(width));
    });
   }
   steps.push_back([this]{processor.uiWidth=1200;StromscoreUiPreferences::instance().setSceneExpanded(false);});steps.push_back([]{});
   steps.push_back([this]{button("scene-fold").triggerClick();});steps.push_back([]{});
   steps.push_back([this]{CHECK(StromscoreUiPreferences::instance().sceneExpanded());CHECK(editor->getHeight()==660);CHECK(processor.apvts.copyState().toXmlString()==before);editor.reset();editor.reset(processor.createEditor());editor->addToDesktop(0);editor->setVisible(true);});steps.push_back([]{});
   steps.push_back([this]{CHECK(editor->getHeight()==660);button("scene-fold").triggerClick();});steps.push_back([]{});
   steps.push_back([this]{CHECK(!StromscoreUiPreferences::instance().sceneExpanded());CHECK(editor->getHeight()==600);button("drum-view-button").triggerClick();});steps.push_back([]{});
   steps.push_back([this]{CHECK(find("drum-editor")->isShowing());CHECK(editor->getHeight()==656);shot("drum-editor");button("drum-view-button").triggerClick();});steps.push_back([]{});
   steps.push_back([this]{CHECK(editor->getHeight()==600);button("custom-view-button").triggerClick();});steps.push_back([]{});
   steps.push_back([this]{CHECK(editor->getHeight()==656);shot("custom-builder");button("custom-close").triggerClick();});steps.push_back([]{});
   steps.push_back([this]{CHECK(editor->getHeight()==600);CHECK(processor.apvts.copyState().toXmlString()==before);button("help-button").triggerClick();});steps.push_back([]{});
   steps.push_back([this]{shot("help");editor.reset();StromscoreUiPreferences::instance().setSceneExpanded(original);});
   startTimer(90);
  }
  ~Check(){editor.reset();StromscoreUiPreferences::instance().setSceneExpanded(original);}
  void timerCallback()override{steps[index++]();if(index==steps.size()){stopTimer();juce::MessageManager::getInstance()->stopDispatchLoop();}}
 } check(directory);juce::MessageManager::getInstance()->runDispatchLoop();CHECK(check.index==check.steps.size());std::cout<<"Musical Painter GUI: persistent fold, unchanged parameters, equal six boxes, themes/scales, quick finish, M/S, editor sizes passed\n";return 0;
}
