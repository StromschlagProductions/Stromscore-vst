// Actual OS pointer events, nested PopupMenu and timers, not setSelectedId mocks.
class Revision11Pointer {
#if JUCE_WINDOWS
 juce::DynamicLibrary user{"user32.dll"};
public:
 void move(juce::Point<int> p){using Fn=int(__stdcall*)(int,int);auto f=reinterpret_cast<Fn>(user.getFunction("SetCursorPos"));CHECK(f);CHECK(f(p.x,p.y));}
 void button(bool down){using Fn=void(__stdcall*)(unsigned long,unsigned long,unsigned long,unsigned long,uintptr_t);auto f=reinterpret_cast<Fn>(user.getFunction("mouse_event"));CHECK(f);f(down?2ul:4ul,0,0,0,0);}
#else
 juce::DynamicLibrary x{"libX11.so.6"},test{"libXtst.so.6"};void* display=nullptr;
public:
 Revision11Pointer(){using Fn=void*(*)(const char*);auto f=reinterpret_cast<Fn>(x.getFunction("XOpenDisplay"));CHECK(f);display=f(nullptr);CHECK(display);}
 ~Revision11Pointer(){button(false);using Fn=int(*)(void*);reinterpret_cast<Fn>(x.getFunction("XCloseDisplay"))(display);}
 void flush(){using Fn=int(*)(void*);auto f=reinterpret_cast<Fn>(x.getFunction("XFlush"));CHECK(f);f(display);}
 void move(juce::Point<int> p){using Fn=int(*)(void*,int,int,int,unsigned long);auto f=reinterpret_cast<Fn>(test.getFunction("XTestFakeMotionEvent"));CHECK(f);CHECK(f(display,-1,p.x,p.y,0));flush();}
 void button(bool down){using Fn=int(*)(void*,unsigned int,int,unsigned long);auto f=reinterpret_cast<Fn>(test.getFunction("XTestFakeButtonEvent"));CHECK(f);CHECK(f(display,1,down?1:0,0));flush();}
#endif
public:
 void click(juce::Component& c,juce::Point<int> local){const auto at=c.localPointToGlobal(local);std::cout<<"Native click "<<c.getComponentID()<<" "<<at.x<<","<<at.y<<std::endl;move(at);juce::Timer::callAfterDelay(50,[this]{button(true);});juce::Timer::callAfterDelay(170,[this]{button(false);});}
 void click(juce::Component& c){click(c,c.getLocalBounds().getCentre());}
};
static int testRevision11Gui(const char* directory){
 struct Check final:juce::Timer {
  Revision11Pointer mouse;std::vector<std::function<void()>> steps;size_t index=0;
  std::unique_ptr<StromscoreProcessor> p;std::unique_ptr<StromscoreEditor> editor;
  juce::Component::SafePointer<juce::Component> panel;
  stromscore::customstyle::Favorite extra;stromscore::customstyle::Library before;
  uint64_t chosen=0;juce::String directory;int theme=0;
  explicit Check(const char* path):directory(path?juce::String::fromUTF8(path):juce::String{}){
   for(int mode=0;mode<2;++mode){
    steps.push_back([this,mode]{theme=mode;p=std::make_unique<StromscoreProcessor>();p->uiTheme=mode;
     for(int ch=1;ch<=16;++ch){setParam(*p,("cc0Lo"+juce::String(ch)).toRawUTF8(),float(ch));setParam(*p,("cc0Hi"+juce::String(ch)).toRawUTF8(),float(100+ch));setParam(*p,("cc1Lo"+juce::String(ch)).toRawUTF8(),float(20+ch));setParam(*p,("cc1Hi"+juce::String(ch)).toRawUTF8(),float(127-ch));}
     juce::String error;CHECK(p->loadCustomField(juce::File(STROMSCORE_TEST_SOURCE_DIR).getChildFile("docs/development/4.0/auftrag08/validation/BEST_OF_TEST.stromscore-field"),error));
     auto l=p->customLibrary();CHECK(l.favorites.size()==8);extra=l.favorites.back();l.favorites.pop_back();CHECK(p->replaceCustomLibrary(l,error));setParam(*p,"komponist",static_cast<float>(stromscore::composition::customStyleIndex));
     editor.reset(dynamic_cast<StromscoreEditor*>(p->createEditor()));CHECK(editor);editor->addToDesktop(0);editor->setTopLeftPosition(8,8);editor->setSize(mode?1000:960,mode?547:525);editor->setVisible(true);editor->toFront(true);editor->getPeer()->grabFocus();mouse.button(false);
    });
    steps.push_back([]{});steps.push_back([]{});
    // Open the existing MIDI/CC menu and its real range command with the OS pointer.
    steps.push_back([this]{auto* cc=findText(*editor,"MIDI / CC");CHECK(cc);shot(*editor,"initial");mouse.click(*cc);});
    steps.push_back([]{});
    steps.push_back([this]{auto* menu=juce::ModalComponentManager::getInstance()->getModalComponent(0);CHECK(menu);auto* item=findAccessible(*menu,juce::String::fromUTF8("Ausgang: CC-Bereiche …"));CHECK(item);shot(*menu,"cc-menu");mouse.click(*item);});
    steps.push_back([]{});steps.push_back([]{});
    steps.push_back([this]{panel=find("cc-range-panel");CHECK(panel&&panel->isShowing());});
    for(int ch=1;ch<=16;++ch){
     steps.push_back([this]{auto* c=dynamic_cast<juce::ComboBox*>(find("cc-range-channel"));CHECK(c&&c->getNumItems()==16);mouse.click(*c,{c->getWidth()-10,c->getHeight()/2});});
     steps.push_back([]{}); // Keep the child modal menu alive across several GUI ticks.
     steps.push_back([this,ch]{CHECK(panel&&panel->isShowing());auto* combo=dynamic_cast<juce::ComboBox*>(find("cc-range-channel"));CHECK(combo&&combo->isPopupActive());
      auto* menu=juce::ModalComponentManager::getInstance()->getModalComponent(0);CHECK(menu&&menu!=panel->getParentComponent());auto* item=findAccessible(*menu,p->ccChannelDescription(ch));CHECK(item);if(ch==16)shot(*menu,"cc-channel-popup");mouse.click(*item);
     });
     steps.push_back([]{});steps.push_back([]{});
     steps.push_back([this,ch]{CHECK(panel&&panel->isShowing());auto* combo=dynamic_cast<juce::ComboBox*>(find("cc-range-channel"));CHECK(combo&&combo->getSelectedId()==ch);
      const double expected[]={double(ch),double(100+ch),double(20+ch),double(127-ch)};
      for(int k=0;k<4;++k){auto* slider=dynamic_cast<juce::Slider*>(find("cc-range-value-"+juce::String(k)));CHECK(slider&&slider->getValue()==expected[k]);}
      dynamic_cast<juce::Slider*>(find("cc-range-value-0"))->setValue(ch+1,juce::sendNotificationSync);
      CHECK(p->apvts.getRawParameterValue("cc0Lo"+juce::String(ch))->load()==ch+1);if(ch==16)shot(*editor,"cc-ranges");
     });
    }
    steps.push_back([this]{auto* box=dynamic_cast<juce::CallOutBox*>(panel->getParentComponent());CHECK(box);box->dismiss();});
    steps.push_back([this]{CHECK(!panel);juce::MemoryBlock state;p->getStateInformation(state);auto restored=std::make_unique<StromscoreProcessor>();restored->setStateInformation(state.getData(),int(state.getSize()));
     for(int ch=1;ch<=16;++ch)CHECK(restored->apvts.getRawParameterValue("cc0Lo"+juce::String(ch))->load()==ch+1);
     auto* builder=dynamic_cast<juce::TextButton*>(find("custom-view-button"));CHECK(builder);mouse.click(*builder);
    });
    steps.push_back([this]{auto* list=dynamic_cast<juce::ListBox*>(find("custom-favorites"));CHECK(list&&list->getHeight()/list->getRowHeight()>=5);CHECK(list->getModel()->getNumRows()==7);
     chosen=p->customLibrary().favorites[p->customLibrary().favorites.size()-3].material.id;mouse.click(*list,list->getRowPosition(2,true).getCentre());
     auto* close=dynamic_cast<juce::TextButton*>(find("custom-close"));CHECK(close&&close->getButtonText()==juce::String::fromUTF8("ZURÜCK")&&close->getWidth()>=130&&close->getWidth()<=150&&close->getHeight()==26);auto* load=findText(*editor,"LADEN");auto* save=findText(*editor,"SPEICHERN");CHECK(load&&save&&close->getY()==load->getY()&&close->getY()==save->getY()&&close->getX()>=load->getRight()+12&&close->getHeight()==load->getHeight());auto* canvas=dynamic_cast<CustomFieldCanvas*>(find("custom-canvas"));CHECK(canvas&&close->findColour(juce::TextButton::textColourOffId)==canvas->accent&&close->findColour(juce::TextButton::buttonColourId)==canvas->bg);
    });
    steps.push_back([this]{CHECK(p->rememberMaterial(extra.material));});
    for(int n=0;n<5;++n)steps.push_back([]{});
    steps.push_back([this]{auto* list=dynamic_cast<juce::ListBox*>(find("custom-favorites"));CHECK(list&&list->getSelectedRow()==0);CHECK(p->customLibrary().favorites.back().material.id==extra.material.id);
     mouse.click(*list,list->getRowPosition(3,true).getCentre());
    });
    steps.push_back([this]{auto* list=dynamic_cast<juce::ListBox*>(find("custom-favorites"));CHECK(list&&list->getSelectedRow()==3);const auto l=p->customLibrary();CHECK(l.favorites[l.favorites.size()-1-list->getSelectedRow()].material.id==chosen);
     before=l;auto* c=dynamic_cast<CustomFieldCanvas*>(find("custom-canvas"));CHECK(c&&c->getWidth()==c->getHeight());const auto& point=c->field.points[0];mouse.move(c->localPointToGlobal(juce::Point<int>{juce::roundToInt(12+point.x*(c->getWidth()-24)),juce::roundToInt(c->getHeight()-12-point.y*(c->getHeight()-24))}));mouse.button(true);
    });
    steps.push_back([this]{moveDraft(.73f,.31f);});
    // More than four real 2-Hz refreshes while the physical mouse button stays down.
    for(int n=0;n<14;++n)steps.push_back([this]{auto* c=dynamic_cast<CustomFieldCanvas*>(find("custom-canvas"));CHECK(c&&c->isDragging()&&c->selected==0);CHECK(std::abs(c->field.points[0].x-.73f)<.006f&&std::abs(c->field.points[0].y-.31f)<.006f);CHECK(p->customLibrary().fields[before.active].points[0].x==before.fields[before.active].points[0].x);});
    steps.push_back([this]{mouse.button(false);});
    steps.push_back([this]{const auto l=p->customLibrary();const auto& point=l.fields[l.active].points[0];CHECK(std::abs(point.x-.73f)<.006f&&std::abs(point.y-.31f)<.006f&&point.manual);CHECK(point.material.id==before.fields[before.active].points[0].material.id);
     CHECK(l.fields[l.active].points.size()==before.fields[before.active].points.size());for(size_t i=1;i<l.fields[l.active].points.size();++i){const auto& a=l.fields[l.active].points[i];const auto& b=before.fields[before.active].points[i];CHECK(a.x==b.x&&a.y==b.y&&a.material.id==b.material.id&&a.name==b.name);}
     auto* name=dynamic_cast<juce::TextEditor*>(find("custom-point-name"));auto* origin=dynamic_cast<juce::Label*>(find("custom-point-origin"));CHECK(name&&origin&&name->getHeight()>=48&&!origin->getText().isEmpty()&&!name->getTooltip().isEmpty());auto* status=dynamic_cast<juce::Label*>(find("custom-status"));CHECK(status&&status->getText()==juce::String::fromUTF8("Feld gespeichert · CUSTOM in der Stilauswahl spielen"));shot(*editor,"custom-builder");
     auto* add=dynamic_cast<juce::TextButton*>(find("custom-add"));CHECK(add&&add->getButtonText()==juce::String::fromUTF8("HINZUFÜGEN"));mouse.click(*add);
    });
    steps.push_back([this]{auto l=p->customLibrary();CHECK(l.fields[l.active].points.back().material.id==chosen);auto* forget=dynamic_cast<juce::TextButton*>(find("custom-forget"));CHECK(forget);mouse.click(*forget);});
    steps.push_back([this]{auto l=p->customLibrary();CHECK(std::none_of(l.favorites.begin(),l.favorites.end(),[this](const auto& f){return f.material.id==chosen;}));CHECK(l.fields[l.active].points.back().material.id==chosen);editor.reset();p.reset();});
   }
   // JUCE popup menus deliberately ignore release within 250 ms of creation.
   startTimer(350);
  }
  ~Check()override{mouse.button(false);}
  juce::Component* find(const juce::String& id){return drumFind(*editor,id);}
  static juce::TextButton* findText(juce::Component& c,const juce::String& text){if(auto* b=dynamic_cast<juce::TextButton*>(&c))if(b->getButtonText()==text)return b;for(auto* child:c.getChildren())if(auto* b=findText(*child,text))return b;return nullptr;}
  static juce::Component* findAccessible(juce::Component& c,const juce::String& title){if(auto* h=c.getAccessibilityHandler())if(h->getTitle()==title)return &c;for(auto* child:c.getChildren())if(auto* item=findAccessible(*child,title))return item;return nullptr;}
  void moveDraft(float x,float y){auto* c=dynamic_cast<CustomFieldCanvas*>(find("custom-canvas"));CHECK(c);mouse.move(c->localPointToGlobal(juce::Point<int>{juce::roundToInt(12+x*(c->getWidth()-24)),juce::roundToInt(c->getHeight()-12-y*(c->getHeight()-24))}));}
  void shot(juce::Component& c,const juce::String& name){if(directory.isEmpty())return;juce::File folder(directory);folder.createDirectory();auto stream=folder.getChildFile(name+(theme?"-light.png":"-dark.png")).createOutputStream();CHECK(stream);CHECK(stream->setPosition(0)&&stream->truncate().wasOk());juce::PNGImageFormat png;CHECK(png.writeImageToStream(c.createComponentSnapshot(c.getLocalBounds()),*stream));}
  void timerCallback()override{steps[index++]();if(index==steps.size()){stopTimer();juce::MessageManager::getInstance()->stopDispatchLoop();}}
 } check(directory);
 juce::MessageManager::getInstance()->runDispatchLoop();CHECK(check.index==check.steps.size());
 std::cout<<"Revision11 GUI: OS pointer menu/dropdown, all16 channel ranges/state, two themes/scales, stable favorite identity/list, multi-timer drag/drop, source labels and immutable musical material passed\n";return 0;
}
