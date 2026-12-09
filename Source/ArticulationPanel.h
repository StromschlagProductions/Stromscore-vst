#pragma once
#include "PluginProcessor.h"
// Message-thread instrument configuration. No new creative/automatable control.
class ArticulationPanel:public juce::Component,private juce::Timer {
 static juce::String tr(const char* value){return juce::String::fromUTF8(value);}
 StromscoreProcessor& processor;int role;ArticulationState::Document doc;
 juce::Colour panel,text,accent;juce::Label title,info,status,execution;
 juce::ToggleButton automatic{"Automatische Artikulationen"},verified{tr("Umschaltverhalten praktisch geprüft")},preserves{tr("Gehaltene Noten bleiben unverändert")},holdSwitch{tr("KS bis zum nächsten Wechsel halten")};
 juce::TextEditor profileName;std::array<juce::Label,7> labels;std::array<juce::ComboBox,7> keys;std::array<juce::TextButton,7> learn;
 juce::Label leadLabel,pulseLabel,velocityLabel;juce::Slider lead,pulse,velocity;
 juce::TextButton reset{"Vorlage wiederherstellen"},load{"Profil laden"},save{"Als eigenes Profil speichern"};std::unique_ptr<juce::FileChooser> chooser;
 void refresh(){const auto& c=doc.settings[role];automatic.setToggleState(c.automatic,juce::dontSendNotification);preserves.setToggleState(c.preservesHeld,juce::dontSendNotification);verified.setToggleState(c.switchingVerified,juce::dontSendNotification);
  holdSwitch.setToggleState(c.holdSwitch,juce::dontSendNotification);profileName.setText(doc.names[role],false);for(int i=0;i<7;++i){keys[i].setSelectedId(c.keys[i]+2,juce::dontSendNotification);keys[i].setTooltip(c.keys[i]<0?tr("Keine Zuordnung"):StromscoreProcessor::noteName(c.keys[i])+" (MIDI "+juce::String(c.keys[i])+")");}
  lead.setValue(c.leadMs,juce::dontSendNotification);pulse.setValue(c.pulseMs,juce::dontSendNotification);velocity.setValue(c.velocity,juce::dontSendNotification);}
 bool apply(){auto next=processor.articulations.document();auto& c=next.settings[role];c.holdSwitch=holdSwitch.getToggleState();c.automatic=automatic.getToggleState();c.preservesHeld=preserves.getToggleState();c.switchingVerified=verified.getToggleState();c.leadMs=int(lead.getValue());c.pulseMs=int(pulse.getValue());c.velocity=int(velocity.getValue());
  for(int i=0;i<7;++i)c.keys[i]=keys[i].getSelectedId()-2;
  next.names[role]=profileName.getText().substring(0,128);
  if(!processor.articulations.replace(next)){status.setText(tr("Ungültige oder doppelte Tastenzuordnung"),juce::dontSendNotification);return false;}doc=next;status.setText(tr("Gespeichert im Projekt. C-2 (MIDI 0) ist eine gültige Taste."),juce::dontSendNotification);return true;}
 void file(bool writing){if(!apply())return;chooser=std::make_unique<juce::FileChooser>(writing?"Instrumentenprofil speichern":"Instrumentenprofil laden",juce::File{},"*.strominstrument");juce::Component::SafePointer<ArticulationPanel> safe(this);
  chooser->launchAsync(writing?juce::FileBrowserComponent::saveMode|juce::FileBrowserComponent::canSelectFiles|juce::FileBrowserComponent::warnAboutOverwriting:juce::FileBrowserComponent::openMode|juce::FileBrowserComponent::canSelectFiles,[safe,writing](const juce::FileChooser& f){if(!safe)return;auto target=f.getResult();if(target==juce::File{})return;
   if(writing){target=target.withFileExtension("strominstrument");const auto tree=ArticulationState::profile(safe->doc.settings[safe->role],safe->doc.names[safe->role]);const bool ok=tree.createXml()->writeTo(target);safe->status.setText(ok?"Eigenes Profil gespeichert":"Profil konnte nicht gespeichert werden",juce::dontSendNotification);}
   else{if(target.getSize()>65536){safe->status.setText(tr("Profildatei ist zu groß"),juce::dontSendNotification);return;}auto xml=juce::XmlDocument::parse(target);stromscore::articulation::Config c;juce::String name;
    if(!xml||!ArticulationState::parse(juce::ValueTree::fromXml(*xml),c,name)){safe->status.setText(tr("Ungültiges Instrumentenprofil"),juce::dontSendNotification);return;}
    safe->doc=safe->processor.articulations.document();safe->doc.settings[safe->role]=c;safe->doc.names[safe->role]=name;safe->processor.articulations.replace(safe->doc);safe->refresh();safe->status.setText(tr("Eigenes Profil geladen; tatsächlichen Patch prüfen"),juce::dontSendNotification);}});
 }
 void timerCallback()override{const auto latest=processor.articulations.document();if(latest.settings!=doc.settings||latest.names!=doc.names){doc=latest;refresh();}const int request=processor.articulationLearn.load(),value=processor.articulationLearned.exchange(-1);if(request>=role*7&&request<role*7+7&&value>=0){processor.articulationLearn.store(-1);keys[request%7].setSelectedId(value+2,juce::dontSendNotification);verified.setToggleState(false,juce::dontSendNotification);apply();}
  execution.setText(tr(stromscore::articulation::statusNames[std::clamp(processor.articulationStatus[role].load(),0,6)]),juce::dontSendNotification);
  for(int i=0;i<7;++i)learn[i].setToggleState(processor.articulationLearn.load()==role*7+i,juce::dontSendNotification);}
public:
 ArticulationPanel(StromscoreProcessor& p,int r,juce::Colour bg,juce::Colour fg,juce::Colour ac):processor(p),role(r),doc(p.articulations.document()),panel(bg),text(fg),accent(ac){
  setComponentID("articulation-panel");automatic.setComponentID("articulation-auto");reset.setComponentID("articulation-reset");setSize(660,526);title.setText(juce::String(r==0?"HORNS":r==1?"TRUMPETS":"LOW BRASS")+tr(" – ARTIKULATIONEN"),juce::dontSendNotification);title.setFont(juce::Font(18.f));
  info.setText(tr("ARO-Vorlage: C-2 bis F♯-2 bestätigt; eigene Änderungen prüfen.\nWechsel ohne Vorlauf und unveränderte gehaltene Noten: Arbeitshypothesen.\nSwells erst automatisch nach geprüftem Dauervertrag."),juce::dontSendNotification);
  for(auto* c:std::initializer_list<juce::Component*>{&title,&info,&status,&execution,&holdSwitch,&automatic,&profileName,&preserves,&verified,&leadLabel,&pulseLabel,&velocityLabel,&lead,&pulse,&velocity,&reset,&load,&save})addAndMakeVisible(c);
  for(int i=0;i<7;++i){keys[i].setComponentID("articulation-key-"+juce::String(i));learn[i].setComponentID("articulation-learn-"+juce::String(i));labels[i].setText(tr(stromscore::articulation::names[i]),juce::dontSendNotification);learn[i].setButtonText("Lernen");addAndMakeVisible(labels[i]);addAndMakeVisible(keys[i]);addAndMakeVisible(learn[i]);keys[i].addItem(tr("—"),1);for(int note=0;note<128;++note)keys[i].addItem(StromscoreProcessor::noteName(note),note+2);keys[i].onChange=[this,i]{verified.setToggleState(false,juce::dontSendNotification);const int n=keys[i].getSelectedId()-2;keys[i].setTooltip(n<0?tr("Keine Zuordnung"):StromscoreProcessor::noteName(n)+" (MIDI "+juce::String(n)+")");apply();};
   learn[i].onClick=[this,i]{processor.learnLayer.store(-1);processor.learnTone.store(false);processor.articulationLearned.store(-1);processor.articulationLearn.store(role*7+i);status.setText("Eine Taste spielen: absolute MIDI-Nummer wird gelernt",juce::dontSendNotification);};}
  auto configure=[&](juce::Slider& slider,juce::Label& label,const char* name,int min,int max){slider.setSliderStyle(juce::Slider::LinearHorizontal);slider.setTextBoxStyle(juce::Slider::TextBoxRight,false,60,24);slider.setRange(min,max,1);label.setText(name,juce::dontSendNotification);slider.onValueChange=[this]{verified.setToggleState(false,juce::dontSendNotification);apply();};};
  configure(lead,leadLabel,"Vorlauf ms",0,500);configure(pulse,pulseLabel,"KS-Dauer ms",1,500);configure(velocity,velocityLabel,"KS-Velocity",1,127);
  automatic.onClick=[this]{if(!automatic.getToggleState()){doc.settings[role].automatic=false;processor.articulations.replace(doc);}apply();};holdSwitch.onClick=[this]{verified.setToggleState(false,juce::dontSendNotification);apply();};preserves.onClick=[this]{verified.setToggleState(false,juce::dontSendNotification);apply();};verified.onClick=[this]{apply();};profileName.onFocusLost=[this]{apply();};
  reset.onClick=[this]{const ArticulationState::Document factory;doc=processor.articulations.document();doc.settings[role]=factory.settings[role];doc.names[role]=factory.names[role];processor.articulations.replace(doc);refresh();status.setText(tr("Vorlage geladen; Auto AUS, Umschalteigenschaften ungeprüft"),juce::dontSendNotification);};load.onClick=[this]{file(false);};save.onClick=[this]{file(true);};refresh();startTimerHz(15);
 }
 ~ArticulationPanel()override{if(processor.articulationLearn.load()>=0&&processor.articulationLearn.load()/7==role)processor.articulationLearn.store(-1);}
 void paint(juce::Graphics& g)override{g.fillAll(panel);g.setColour(accent);g.drawRoundedRectangle(getLocalBounds().toFloat().reduced(.5f),6,1);}
 void resized()override{title.setBounds(12,8,630,26);automatic.setBounds(12,39,300,25);profileName.setBounds(12,68,630,25);info.setBounds(12,98,630,58);
  for(int i=0;i<7;++i){const int y=164+i*28;labels[i].setBounds(12,y,170,24);keys[i].setBounds(190,y,90,24);learn[i].setBounds(290,y,80,24);}leadLabel.setBounds(390,164,120,24);lead.setBounds(390,190,250,25);pulseLabel.setBounds(390,223,120,24);pulse.setBounds(390,249,250,25);velocityLabel.setBounds(390,282,120,24);velocity.setBounds(390,308,250,25);
  holdSwitch.setBounds(390,338,258,23);preserves.setBounds(12,365,630,25);verified.setBounds(12,392,630,25);reset.setBounds(12,427,205,27);load.setBounds(225,427,125,27);save.setBounds(358,427,283,27);status.setBounds(12,463,630,27);execution.setBounds(12,494,630,23);
  for(auto* b:{&automatic,&verified,&preserves,&holdSwitch}){b->setColour(juce::ToggleButton::textColourId,text);b->setColour(juce::ToggleButton::tickColourId,accent);}
  for(auto* slider:{&lead,&pulse,&velocity}){slider->setColour(juce::Slider::textBoxTextColourId,text);slider->setColour(juce::Slider::textBoxBackgroundColourId,panel);}
  profileName.setColour(juce::TextEditor::textColourId,text);profileName.setColour(juce::TextEditor::backgroundColourId,panel.contrasting(.05f));
  for(auto& key:keys){key.setColour(juce::ComboBox::textColourId,text);key.setColour(juce::ComboBox::backgroundColourId,panel.contrasting(.05f));key.setColour(juce::ComboBox::outlineColourId,accent.withAlpha(.5f));}
  for(auto* label:std::initializer_list<juce::Label*>{&title,&info,&status,&execution,&leadLabel,&pulseLabel,&velocityLabel})label->setColour(juce::Label::textColourId,text);for(auto& label:labels)label.setColour(juce::Label::textColourId,text);
 }
};
