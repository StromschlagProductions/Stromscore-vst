#pragma once
#include "PluginProcessor.h"
#include "ArticulationProfiles.h"
// Message-thread instrument configuration. No creative/automatable control.
class ArticulationPanel:public juce::Component,private juce::Timer {
 static juce::String tr(const char* value){return juce::String::fromUTF8(value);}
 struct ProfileBox:juce::ComboBox {
  std::function<void()> opening;
  void showPopup()override{if(opening)opening();juce::ComboBox::showPopup();}
 };
 StromscoreProcessor& processor;int role;ArticulationState::Document doc;
 ArticulationProfiles library;std::vector<ArticulationProfiles::Entry> ownProfiles;
 juce::Colour panel,text,accent;juce::Label title,info,status,execution;
 juce::ToggleButton automatic{"Automatische Artikulationen"},verified{tr("Umschaltverhalten praktisch geprüft")},preserves{tr("Gehaltene Noten bleiben unverändert")},holdSwitch{tr("KS bis zum nächsten Wechsel halten")};
 ProfileBox profileChoice;std::array<juce::Label,7> labels;std::array<juce::ComboBox,7> keys;std::array<juce::TextButton,7> learn;
 juce::Label leadLabel,pulseLabel,velocityLabel;juce::Slider lead,pulse,velocity;
 juce::TextButton reset{tr("Vorlage zurücksetzen")},load{"Datei importieren"},exportFile{"Datei exportieren"},save{"Eigenes Profil speichern"};
 std::unique_ptr<juce::FileChooser> chooser;std::unique_ptr<juce::AlertWindow> namePrompt;
 void populateProfiles(){
  int selected=7;const auto& c=doc.settings[role];const auto& name=doc.names[role];
  for(int i=0;i<3;++i)if(ArticulationProfiles::factoryAlias(name,i)&&c==ArticulationProfiles::factoryConfig())selected=i+1;
  for(size_t i=0;i<ownProfiles.size();++i)if(ownProfiles[i].name==name&&ownProfiles[i].config==c){selected=100+int(i);break;}
  profileChoice.clear(juce::dontSendNotification);
  for(int i=0;i<6;++i){profileChoice.addItem(ArticulationProfiles::factoryName(i)+(i<3?juce::String{}:tr(" – noch nicht konfiguriert")),i+1);profileChoice.setItemEnabled(i+1,ArticulationProfiles::factoryReady(i));}
  auto custom=tr("Benutzerdefiniert");if(selected==7&&name.isNotEmpty()&&name!=custom)custom+=" – "+name;
  profileChoice.addSeparator();profileChoice.addItem(custom,7);
  if(!ownProfiles.empty()){profileChoice.addSeparator();profileChoice.addSectionHeading("Eigene Instrumentenprofile");}
  for(size_t i=0;i<ownProfiles.size();++i){auto label=ownProfiles[i].name;int duplicates=0;for(const auto& other:ownProfiles)duplicates+=other.name==label;
   if(duplicates>1)label+=" ["+ownProfiles[i].file.getFileNameWithoutExtension()+"]";profileChoice.addItem(label,100+int(i));}
  profileChoice.setSelectedId(selected,juce::dontSendNotification);
  profileChoice.setTooltip(tr("Instrumentenprofil auswählen. Änderungen gelten im Projekt; Originalvorlagen bleiben erhalten.\nEigene Profile: ")+library.folder().getFullPathName());
 }
 void refresh(){const auto& c=doc.settings[role];automatic.setToggleState(c.automatic,juce::dontSendNotification);preserves.setToggleState(c.preservesHeld,juce::dontSendNotification);verified.setToggleState(c.switchingVerified,juce::dontSendNotification);
  holdSwitch.setToggleState(c.holdSwitch,juce::dontSendNotification);for(int i=0;i<7;++i){keys[i].setSelectedId(c.keys[i]+2,juce::dontSendNotification);keys[i].setTooltip(c.keys[i]<0?tr("Keine Zuordnung"):StromscoreProcessor::noteName(c.keys[i])+" (MIDI "+juce::String(c.keys[i])+")");}
  lead.setValue(c.leadMs,juce::dontSendNotification);pulse.setValue(c.pulseMs,juce::dontSendNotification);velocity.setValue(c.velocity,juce::dontSendNotification);populateProfiles();}
 bool apply(){auto next=processor.articulations.document();auto& c=next.settings[role];c.holdSwitch=holdSwitch.getToggleState();c.automatic=automatic.getToggleState();c.preservesHeld=preserves.getToggleState();c.switchingVerified=verified.getToggleState();c.leadMs=int(lead.getValue());c.pulseMs=int(pulse.getValue());c.velocity=int(velocity.getValue());
  for(int i=0;i<7;++i)c.keys[i]=keys[i].getSelectedId()-2;
  next.names[role]=doc.names[role];
  if(!processor.articulations.replace(next)){status.setText(tr("Ungültige oder doppelte Tastenzuordnung"),juce::dontSendNotification);return false;}
  doc=next;populateProfiles();status.setText(tr("Im Projekt gespeichert. C-2 (MIDI 0) ist eine gültige Taste."),juce::dontSendNotification);return true;
 }
 void adopt(const stromscore::articulation::Config& config,const juce::String& name){
  auto next=processor.articulations.document();next.settings[role]=config;next.names[role]=name;
  if(!processor.articulations.replace(next))return;
  const int learning=processor.articulationLearn.load();if(learning>=0&&learning/7==role){processor.articulationLearn.store(-1);processor.articulationLearned.store(-1);}
  doc=next;refresh();
 }
 void chooseProfile(){const int id=profileChoice.getSelectedId();
  if(id>=1&&id<=3){adopt(ArticulationProfiles::factoryConfig(),ArticulationProfiles::factoryName(id-1));status.setText(tr("Tasten C-2 bis F♯-2 bestätigt. Auto AUS; Umschaltverhalten ungeprüft."),juce::dontSendNotification);}
  else if(id==7){adopt(doc.settings[role],tr("Benutzerdefiniert"));status.setText(tr("Aktuelle Zuordnung bleibt erhalten und ist frei editierbar."),juce::dontSendNotification);}
  else if(id>=100&&size_t(id-100)<ownProfiles.size()){
   ArticulationProfiles::Entry fresh;juce::String error;
   if(!ArticulationProfiles::read(ownProfiles[size_t(id-100)].file,fresh,error)){reloadProfiles();status.setText(error,juce::dontSendNotification);return;}
   adopt(fresh.config,fresh.name);status.setText(tr("Eigenes Profil geladen; vollständiger Snapshot im Projekt."),juce::dontSendNotification);
  }else populateProfiles(); // Unconfirmed entries can never apply an invented mapping.
 }
 void file(bool writing){if(!apply())return;chooser=std::make_unique<juce::FileChooser>(writing?"Instrumentenprofil exportieren":"Instrumentenprofil importieren",library.folder(),"*.strominstrument");juce::Component::SafePointer<ArticulationPanel> safe(this);
  chooser->launchAsync(writing?juce::FileBrowserComponent::saveMode|juce::FileBrowserComponent::canSelectFiles|juce::FileBrowserComponent::warnAboutOverwriting:juce::FileBrowserComponent::openMode|juce::FileBrowserComponent::canSelectFiles,[safe,writing](const juce::FileChooser& f){if(!safe)return;auto target=f.getResult();if(target==juce::File{})return;juce::String error;
   if(writing){target=target.withFileExtension("strominstrument");const bool ok=ArticulationProfiles::write(target,safe->doc.settings[safe->role],safe->doc.names[safe->role],error);safe->status.setText(ok?"Profildatei exportiert":error,juce::dontSendNotification);safe->reloadProfiles();}
   else{ArticulationProfiles::Entry entry;if(!ArticulationProfiles::read(target,entry,error)){safe->status.setText(error,juce::dontSendNotification);return;}
    safe->adopt(entry.config,entry.name);safe->status.setText(tr("Profildatei importiert. Für die zentrale Auswahl als eigenes Profil speichern."),juce::dontSendNotification);}});
 }
 void askProfileName(){if(!apply())return;
  namePrompt=std::make_unique<juce::AlertWindow>("Eigenes Instrumentenprofil",tr("Neue Kopie im lokalen Profilordner speichern. Vorhandene Profile bleiben erhalten."),juce::MessageBoxIconType::NoIcon,this);
  namePrompt->setLookAndFeel(&getLookAndFeel());namePrompt->setColour(juce::AlertWindow::backgroundColourId,panel);namePrompt->setColour(juce::AlertWindow::textColourId,text);namePrompt->setColour(juce::AlertWindow::outlineColourId,accent.withAlpha(.5f));
  namePrompt->addTextEditor("name",doc.names[role],"Profilname");auto* name=namePrompt->getTextEditor("name");name->setInputRestrictions(128);name->setColour(juce::TextEditor::backgroundColourId,panel.contrasting(.05f));name->setColour(juce::TextEditor::textColourId,text);
  name->applyColourToAllText(text);name->setColour(juce::TextEditor::highlightColourId,accent.withAlpha(.25f));name->setColour(juce::TextEditor::highlightedTextColourId,text);name->setColour(juce::CaretComponent::caretColourId,text);
  namePrompt->addButton("Speichern",1,juce::KeyPress(juce::KeyPress::returnKey));namePrompt->addButton("Abbrechen",0,juce::KeyPress(juce::KeyPress::escapeKey));
  juce::Component::SafePointer<ArticulationPanel> safe(this);namePrompt->enterModalState(true,juce::ModalCallbackFunction::create([safe](int result){if(!safe)return;
   if(result==1)safe->saveOwnProfile(safe->namePrompt->getTextEditorContents("name"));safe->namePrompt.reset();}),false);
 }
 void timerCallback()override{const auto latest=processor.articulations.document();if(latest.settings!=doc.settings||latest.names!=doc.names){doc=latest;refresh();}const int request=processor.articulationLearn.load(),value=processor.articulationLearned.exchange(-1);if(request>=role*7&&request<role*7+7&&value>=0){processor.articulationLearn.store(-1);keys[request%7].setSelectedId(value+2,juce::dontSendNotification);verified.setToggleState(false,juce::dontSendNotification);apply();}
  execution.setText(tr(stromscore::articulation::statusNames[std::clamp(processor.articulationStatus[role].load(),0,6)]),juce::dontSendNotification);
  for(int i=0;i<7;++i)learn[i].setToggleState(processor.articulationLearn.load()==role*7+i,juce::dontSendNotification);
 }
public:
 void reloadProfiles(){int invalid=0;ownProfiles=library.scan(&invalid);populateProfiles();if(invalid)status.setText(juce::String(invalid)+tr(" ungültige Profildatei(en) im Ordner nicht angeboten"),juce::dontSendNotification);}
 bool saveOwnProfile(const juce::String& requestedName){if(!apply())return false;ArticulationProfiles::Entry entry;juce::String error;
  if(!library.save(doc.settings[role],requestedName,entry,error)){status.setText(error,juce::dontSendNotification);return false;}
  adopt(entry.config,entry.name);reloadProfiles();status.setText(tr("Eigenes Profil im lokalen Profilordner gespeichert."),juce::dontSendNotification);return true;
 }
 ArticulationPanel(StromscoreProcessor& p,int r,juce::Colour bg,juce::Colour fg,juce::Colour ac,juce::File folder=ArticulationProfiles::defaultDirectory()):processor(p),role(r),doc(p.articulations.document()),library(std::move(folder)),panel(bg),text(fg),accent(ac){
  setComponentID("articulation-panel");automatic.setComponentID("articulation-auto");reset.setComponentID("articulation-reset");profileChoice.setComponentID("articulation-profile");load.setComponentID("articulation-import");exportFile.setComponentID("articulation-export");save.setComponentID("articulation-save");setSize(660,526);
  title.setText(juce::String(r==0?"HORNS":r==1?"TRUMPETS":"LOW BRASS")+tr(" – ARTIKULATIONEN"),juce::dontSendNotification);title.setFont(juce::Font(18.f));
  info.setText(tr("Foundations: C-2 bis F♯-2 bestätigt; eigene Änderungen prüfen.\nUnveränderte gehaltene Noten und 0 ms Vorlauf: Arbeitshypothesen.\nThematic/Grand Brass ungeprüft; Swells ohne automatische Verwendung."),juce::dontSendNotification);
  for(auto* c:std::initializer_list<juce::Component*>{&title,&info,&status,&execution,&holdSwitch,&automatic,&profileChoice,&preserves,&verified,&leadLabel,&pulseLabel,&velocityLabel,&lead,&pulse,&velocity,&reset,&load,&exportFile,&save})addAndMakeVisible(c);
  for(int i=0;i<7;++i){keys[i].setComponentID("articulation-key-"+juce::String(i));learn[i].setComponentID("articulation-learn-"+juce::String(i));labels[i].setText(tr(stromscore::articulation::names[i]),juce::dontSendNotification);learn[i].setButtonText("Lernen");addAndMakeVisible(labels[i]);addAndMakeVisible(keys[i]);addAndMakeVisible(learn[i]);keys[i].addItem(tr("—"),1);for(int note=0;note<128;++note)keys[i].addItem(StromscoreProcessor::noteName(note),note+2);keys[i].onChange=[this,i]{verified.setToggleState(false,juce::dontSendNotification);const int n=keys[i].getSelectedId()-2;keys[i].setTooltip(n<0?tr("Keine Zuordnung"):StromscoreProcessor::noteName(n)+" (MIDI "+juce::String(n)+")");apply();};
   learn[i].onClick=[this,i]{processor.learnLayer.store(-1);processor.learnTone.store(false);processor.articulationLearned.store(-1);processor.articulationLearn.store(role*7+i);status.setText(tr("Eine Taste spielen: absolute MIDI-Note wird gelernt"),juce::dontSendNotification);};}
  auto configure=[&](juce::Slider& slider,juce::Label& label,const char* name,int min,int max){slider.setSliderStyle(juce::Slider::LinearHorizontal);slider.setTextBoxStyle(juce::Slider::TextBoxRight,false,60,24);slider.setRange(min,max,1);label.setText(name,juce::dontSendNotification);slider.onValueChange=[this]{verified.setToggleState(false,juce::dontSendNotification);apply();};};
  configure(lead,leadLabel,"Vorlauf ms",0,500);configure(pulse,pulseLabel,"KS-Dauer ms",1,500);configure(velocity,velocityLabel,"KS-Velocity",1,127);
  automatic.onClick=[this]{apply();};holdSwitch.onClick=[this]{verified.setToggleState(false,juce::dontSendNotification);apply();};preserves.onClick=[this]{verified.setToggleState(false,juce::dontSendNotification);apply();};verified.onClick=[this]{apply();};
  profileChoice.onChange=[this]{chooseProfile();};profileChoice.opening=[this]{reloadProfiles();};
  reset.onClick=[this]{adopt(ArticulationProfiles::factoryConfig(),ArticulationProfiles::factoryName(role));status.setText(tr("Originalvorlage wiederhergestellt; Auto AUS, Umschaltverhalten ungeprüft."),juce::dontSendNotification);};
  load.onClick=[this]{file(false);};exportFile.onClick=[this]{file(true);};save.onClick=[this]{askProfileName();};refresh();reloadProfiles();startTimerHz(15);
 }
 ~ArticulationPanel()override{if(processor.articulationLearn.load()>=0&&processor.articulationLearn.load()/7==role)processor.articulationLearn.store(-1);}
 void paint(juce::Graphics& g)override{g.fillAll(panel);g.setColour(accent);g.drawRoundedRectangle(getLocalBounds().toFloat().reduced(.5f),6,1);}
 void resized()override{title.setBounds(12,8,630,26);automatic.setBounds(12,39,300,25);profileChoice.setBounds(12,68,630,25);info.setBounds(12,98,630,58);
  for(int i=0;i<7;++i){const int y=164+i*28;labels[i].setBounds(12,y,170,24);keys[i].setBounds(190,y,90,24);learn[i].setBounds(290,y,80,24);}leadLabel.setBounds(390,164,120,24);lead.setBounds(390,190,250,25);pulseLabel.setBounds(390,223,120,24);pulse.setBounds(390,249,250,25);velocityLabel.setBounds(390,282,120,24);velocity.setBounds(390,308,250,25);
  holdSwitch.setBounds(390,338,258,23);preserves.setBounds(12,365,630,25);verified.setBounds(12,392,630,25);reset.setBounds(12,427,165,27);load.setBounds(185,427,111,27);exportFile.setBounds(304,427,111,27);save.setBounds(423,427,219,27);status.setBounds(12,463,630,27);execution.setBounds(12,494,630,23);
  for(auto* b:{&automatic,&verified,&preserves,&holdSwitch}){b->setColour(juce::ToggleButton::textColourId,text);b->setColour(juce::ToggleButton::tickColourId,accent);b->setColour(juce::ToggleButton::tickDisabledColourId,text.withAlpha(.5f));}
  for(auto* slider:{&lead,&pulse,&velocity}){slider->setColour(juce::Slider::textBoxTextColourId,text);slider->setColour(juce::Slider::textBoxBackgroundColourId,panel);}
  auto colourBox=[this](juce::ComboBox& box){box.setColour(juce::ComboBox::textColourId,text);box.setColour(juce::ComboBox::backgroundColourId,panel.contrasting(.05f));box.setColour(juce::ComboBox::outlineColourId,accent.withAlpha(.5f));};colourBox(profileChoice);for(auto& key:keys)colourBox(key);
  for(auto* label:std::initializer_list<juce::Label*>{&title,&info,&status,&execution,&leadLabel,&pulseLabel,&velocityLabel})label->setColour(juce::Label::textColourId,text);for(auto& label:labels)label.setColour(juce::Label::textColourId,text);
 }
};
