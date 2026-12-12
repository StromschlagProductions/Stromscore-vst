static int testTooltipPreferenceRead(bool expected){return StromscoreUiPreferences::instance().tooltipsEnabled()==expected?0:1;}
static int testTooltipPreferenceGui(){
 struct Check final:juce::Timer{
  std::unique_ptr<StromscoreProcessor> p,q;std::unique_ptr<juce::AudioProcessorEditor> editor,second;
  std::unique_ptr<StromscoreTooltipWindow> tip,otherTip;std::unique_ptr<RangePanel> dialog;
  juce::ToggleButton* box=nullptr;MoodPad* pad=nullptr;std::vector<std::function<void()>> steps;size_t index=0;
  bool original=StromscoreUiPreferences::instance().tooltipsEnabled();juce::String padText;
  Check(){
   StromscoreUiPreferences::instance().setTooltipsEnabled(true);
   for(int theme=0;theme<2;++theme){
    steps.push_back([this,theme]{p=std::make_unique<StromscoreProcessor>();q=std::make_unique<StromscoreProcessor>();p->uiTheme=theme;q->uiTheme=1-theme;editor.reset(p->createEditor());second.reset(q->createEditor());editor->addToDesktop(0);editor->setVisible(true);editor->toFront(true);editor->getPeer()->grabFocus();
     auto* help=dynamic_cast<juce::TextButton*>(drumFind(*editor,"help-button"));CHECK(help&&help->onClick);help->onClick();box=dynamic_cast<juce::ToggleButton*>(drumFind(*editor,"show-tooltips"));CHECK(box&&box->isShowing()&&box->getToggleState());
     std::function<void(juce::Component&)> scan=[&](juce::Component& c){if(auto* f=dynamic_cast<MoodPad*>(&c))pad=f;for(auto* child:c.getChildren())scan(*child);};scan(*editor);CHECK(pad);padText=pad->getTooltip();CHECK(padText.isNotEmpty());
     tip=std::make_unique<StromscoreTooltipWindow>(editor.get());otherTip=std::make_unique<StromscoreTooltipWindow>(second.get());
    });
    steps.push_back([this]{tip->displayTip(editor->localPointToGlobal(juce::Point<int>{400,180}),"visible tooltip");CHECK(tip->isVisible());box->setToggleState(false,juce::sendNotificationSync);
     CHECK(!StromscoreUiPreferences::instance().tooltipsEnabled());CHECK(!tip->isVisible());CHECK(tip->getTipFor(*pad).isEmpty());CHECK(otherTip->getTipFor(*pad).isEmpty());CHECK(pad->getTooltip()==padText);
     juce::PropertiesFile::Options options;juce::PropertiesFile saved(StromscoreUiPreferences::instance().file(),options);CHECK(!saved.getBoolValue("showTooltips",true));
     juce::ChildProcess child;CHECK(child.start({juce::File::getSpecialLocation(juce::File::currentExecutableFile).getFullPathName(),"--tooltip-pref","0"}));CHECK(child.waitForProcessToFinish(10000)&&child.getExitCode()==0);
     // A project restore must not replace the personal global preference.
     juce::MemoryBlock state;p->getStateInformation(state);q->setStateInformation(state.getData(),int(state.getSize()));CHECK(!StromscoreUiPreferences::instance().tooltipsEnabled());CHECK(!q->apvts.getParameter("showTooltips"));
     dialog=std::make_unique<RangePanel>(*p,0,juce::Colours::black,juce::Colours::orange,juce::Colours::white,juce::Colours::grey);editor->addAndMakeVisible(*dialog);dialog->setBounds(50,90,600,400);
     int texts=0;std::function<void(juce::Component&)> scan=[&](juce::Component& c){if(auto* t=dynamic_cast<juce::TooltipClient*>(&c);t&&t->getTooltip().isNotEmpty()){++texts;CHECK(tip->getTipFor(c).isEmpty());}for(auto* child:c.getChildren())scan(*child);};scan(*dialog);CHECK(texts>0);
    });
    steps.push_back([this]{auto* otherBox=dynamic_cast<juce::ToggleButton*>(drumFind(*second,"show-tooltips"));CHECK(otherBox&&!otherBox->getToggleState());dialog.reset();box->setToggleState(true,juce::sendNotificationSync);CHECK(StromscoreUiPreferences::instance().tooltipsEnabled());CHECK(pad->getTooltip()==padText);
     // TooltipWindow legitimately suppresses tips outside the foreground app.
     // Re-establish the desktop precondition after the persistence child exits.
     std::cout<<"Tooltip desktop before focus: foreground="<<juce::Process::isForegroundProcess()<<" mouse="<<juce::ModifierKeys::currentModifiers.isAnyMouseButtonDown()<<" modal="<<pad->isCurrentlyBlockedByAnotherModalComponent()<<"\n";
     editor->toFront(true);editor->getPeer()->grabFocus();
#if JUCE_LINUX
     // JUCE's grabFocus uses _NET_WM_USER_TIME. After a child process has
     // owned focus that timestamp can predate the server's last focus change,
     // so X11 correctly ignores it. The robot explicitly focuses its own
     // native test window with CurrentTime; the following step still checks
     // real JUCE foreground state and the original tooltip result.
     juce::DynamicLibrary x{"libX11.so.6"};
     auto open=reinterpret_cast<void*(*)(const char*)>(x.getFunction("XOpenDisplay"));
     auto focus=reinterpret_cast<int(*)(void*,unsigned long,int,unsigned long)>(x.getFunction("XSetInputFocus"));
     auto get=reinterpret_cast<int(*)(void*,unsigned long*,int*)>(x.getFunction("XGetInputFocus"));
     auto sync=reinterpret_cast<int(*)(void*,int)>(x.getFunction("XSync"));
     auto close=reinterpret_cast<int(*)(void*)>(x.getFunction("XCloseDisplay"));
     CHECK(open&&focus&&get&&sync&&close);auto* display=open(nullptr);CHECK(display);
     const auto window=static_cast<unsigned long>(reinterpret_cast<uintptr_t>(editor->getPeer()->getNativeHandle()));
     unsigned long before=0,after=0;int revert=0;get(display,&before,&revert);
     focus(display,window,2,0);sync(display,0);get(display,&after,&revert);
     std::cout<<"Tooltip native focus: before="<<before<<" target="<<window<<" after="<<after<<"\n";
     CHECK(after==window);close(display);
#endif
    });
    steps.push_back([this]{CHECK(juce::Process::isForegroundProcess());CHECK(!juce::ModifierKeys::currentModifiers.isAnyMouseButtonDown());CHECK(!pad->isCurrentlyBlockedByAnotherModalComponent());CHECK(StromscoreUiPreferences::instance().tooltipsEnabled());CHECK(pad->getTooltip()==padText);CHECK(tip->getTipFor(*pad).isNotEmpty());tip.reset();otherTip.reset();editor.reset();second.reset();p.reset();q.reset();pad=nullptr;});
   }
   steps.push_back([this]{StromscoreUiPreferences::instance().setTooltipsEnabled(original);});startTimer(200);
  }
  void timerCallback()override{steps[index++]();if(index==steps.size()){stopTimer();juce::MessageManager::getInstance()->stopDispatchLoop();}}
 } test;
 juce::MessageManager::getInstance()->runDispatchLoop();std::cout<<"Tooltip preference: both themes, immediate hide, XY/dialog filtering, shared instances, process/disk persistence and project independence passed\n";return 0;
}
