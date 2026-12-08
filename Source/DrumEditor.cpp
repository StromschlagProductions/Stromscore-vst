#include "DrumEditor.h"
#include "XmasDrums.generated.h"
#include "AmericanaDrums.generated.h"
DrumEditor::DrumEditor(StromscoreProcessor& p):grid(*this),processor(p){
 setComponentID("drum-editor");
 for(auto* c:std::initializer_list<juce::Component*>{&enabled,&channel,&length,&presets,&clear,&confirm,&discard,&grid})addAndMakeVisible(c);
 enabled.setComponentID("drum-enable");channel.setComponentID("drum-channel");length.setComponentID("drum-length");presets.setComponentID("drum-presets");clear.setComponentID("drum-clear");confirm.setComponentID("drum-confirm");discard.setComponentID("drum-cancel");
 enabled.setClickingTogglesState(true);enabled.onClick=[this]{change([&](auto& d){d.settings.enabled=enabled.getToggleState();});};
 channel.addItemList(StromscoreProcessor::channelNames(),1);channel.onChange=[this]{if(!updating)change([&](auto& d){d.settings.channel=channel.getSelectedId();});};
 length.addItem("16 Steps / 4 Viertel",16);length.addItem("32 Steps / 8 Viertel",32);length.onChange=[this]{if(!updating)change([&](auto& d){d.settings.length=length.getSelectedId();});};
 presets.setTextWhenNothingSelected("BASISPATTERN LADEN");presets.addItemList({"Basic Beat","Four on the Floor","Half Time","Sparse Pulse","Retro Synth"},1);
 for(int i=0;i<int(std::size(stromscore::drums::xmasPresets));++i)presets.addItem(juce::String(stromscore::drums::xmasPresets[i].name)+" – gewaehlte Spur",101+i);
 for(int i=0;i<int(std::size(stromscore::drums::americanaPresets));++i)presets.addItem(juce::String(stromscore::drums::americanaPresets[i].name)+" – gewaehlte Spur",201+i);
 presets.onChange=[this]{const int id=presets.getSelectedId();if(!id)return;presets.setSelectedId(0,juce::dontSendNotification);if(id>=201){const int row=grid.row;const int preset=id-201;if(preset>=int(std::size(stromscore::drums::americanaPresets)))return;const auto& source=stromscore::drums::americanaPresets[preset];if(document.settings.length!=source.length){request([preset,row](auto& d){stromscore::drums::applyAmericanaPreset(d.settings,preset,row);d.settings.length=stromscore::drums::americanaPresets[preset].length;},"Quellpattern in gewaehlte Spur laden und gemeinsame Laenge auf "+juce::String(source.length)+" setzen?",true);}else request([preset,row](auto& d){stromscore::drums::applyAmericanaPreset(d.settings,preset,row);},"Gewaehlte Spur '"+document.names[row]+"' durch Quellpattern ersetzen?",document.settings.lanes[row].steps!=0);return;}if(id>=101){const int row=grid.row;const auto& source=stromscore::drums::xmasPresets[id-101];if(document.settings.length!=source.length){request([id,row](auto& d){stromscore::drums::applyAuthoredPreset(d.settings,id-101,row);d.settings.length=stromscore::drums::xmasPresets[id-101].length;},"Quellpattern in gewaehlte Spur laden und gemeinsame Laenge auf "+juce::String(source.length)+" setzen?",true);}else request([id,row](auto& d){stromscore::drums::applyAuthoredPreset(d.settings,id-101,row);},"Gewaehlte Spur '"+document.names[row]+"' durch Quellpattern ersetzen?",document.settings.lanes[row].steps!=0);return;}bool occupied=false;for(const auto& l:document.settings.lanes)occupied|=l.steps!=0;
  request([id](auto& d){stromscore::drums::startingPattern(d.settings,id);},"Vorhandene Steps durch Basispattern ersetzen?",occupied);};
 clear.setButtonText("CLEAR");clear.onClick=[this]{bool occupied=false;for(const auto& l:document.settings.lanes)occupied|=l.steps!=0;
  request([](auto& d){for(auto& l:d.settings.lanes){l.steps=0;l.stepVelocity={};}},"Alle Steps einschliesslich 17-32 loeschen?",occupied);};
 confirm.setButtonText("ERSETZEN");discard.setButtonText("ABBRECHEN");
 confirm.onClick=[this]{auto action=std::move(pending);cancel();if(action)change(std::move(action));};discard.onClick=[this]{cancel();};
 for(int i=0;i<12;++i){auto& r=rows[i];for(auto* c:std::initializer_list<juce::Component*>{&r.name,&r.note,&r.velocity,&r.mute,&r.clear})addAndMakeVisible(c);
  const juce::String suffix(i);r.name.setComponentID("drum-name-"+suffix);r.note.setComponentID("drum-note-"+suffix);r.velocity.setComponentID("drum-velocity-"+suffix);r.mute.setComponentID("drum-mute-"+suffix);r.clear.setComponentID("drum-row-clear-"+suffix);
  r.name.setMultiLine(false);r.name.setInputRestrictions(32);r.name.setTooltip("Frei editierbarer Instrumentenname (bis 32 Zeichen).");
  r.name.onTextChange=[this,i]{if(!updating)change([&](auto& d){d.names[i]=rows[i].name.getText();});};
  r.note.setSliderStyle(juce::Slider::IncDecButtons);r.note.setTextBoxStyle(juce::Slider::TextBoxLeft,false,65,24);r.note.setRange(0,127,1);
  r.note.textFromValueFunction=[](double v){const int n=juce::roundToInt(v);return juce::String(n)+" "+StromscoreProcessor::noteName(n);};r.note.valueFromTextFunction=[](const juce::String& t){return t.getDoubleValue();};
  r.note.setTooltip("Feste MIDI-Note 0-127. Notennamen wie Studio One: MIDI 60 = C3. Keine Transposition.");
  r.note.onValueChange=[this,i]{if(!updating)change([&](auto& d){d.settings.lanes[i].note=juce::roundToInt(rows[i].note.getValue());});};
  r.velocity.setSliderStyle(juce::Slider::LinearHorizontal);r.velocity.setTextBoxStyle(juce::Slider::TextBoxRight,false,30,24);r.velocity.setRange(1,127,1);
  r.velocity.onValueChange=[this,i]{if(!updating)change([&](auto& d){d.settings.lanes[i].velocity=juce::roundToInt(rows[i].velocity.getValue());});};r.velocity.setTooltip("Grund-Velocity 1-127. Akzent: +20, maximal 127.");
  r.mute.setButtonText("M");r.mute.setClickingTogglesState(true);r.mute.onClick=[this,i]{if(!updating)change([&](auto& d){d.settings.lanes[i].mute=rows[i].mute.getToggleState();});};r.mute.setTooltip("Diese Drum-Spur stummschalten.");
  r.clear.setButtonText("X");r.clear.setTooltip("Alle 32 Steps dieser Spur loeschen.");r.clear.onClick=[this,i]{request([i](auto& d){d.settings.lanes[i].steps=0;d.settings.lanes[i].stepVelocity={};},"Steps der Spur '"+document.names[i]+"' loeschen?",document.settings.lanes[i].steps!=0);};
 }
 cancel();refresh();startTimerHz(20);
}
void DrumEditor::change(Edit action){cancel();processor.drums.edit(std::move(action));processor.updateHostDisplay(juce::AudioProcessor::ChangeDetails{}.withNonParameterStateChanged(true));refresh();if(onChange)onChange();}
void DrumEditor::request(Edit action,juce::String message,bool occupied){if(!occupied){change(std::move(action));return;}pending=std::move(action);question=std::move(message);confirm.setVisible(true);discard.setVisible(true);repaint();}
void DrumEditor::cancel(){pending={};question={};confirm.setVisible(false);discard.setVisible(false);repaint();}
void DrumEditor::refresh(){
 const auto v=processor.drums.revision();if(v!=revision&&!(v&1u)){
  document=processor.drums.document();revision=v;updating=true;
  enabled.setToggleState(document.settings.enabled,juce::dontSendNotification);enabled.setButtonText(document.settings.enabled?"DRUMS EIN":"DRUMS AUS");
  channel.setSelectedId(document.settings.channel,juce::dontSendNotification);length.setSelectedId(document.settings.length,juce::dontSendNotification);
  for(int i=0;i<12;++i){auto& r=rows[i];const auto& l=document.settings.lanes[i];if(r.name.getText()!=document.names[i])r.name.setText(document.names[i],false);
   r.note.setValue(l.note,juce::dontSendNotification);r.velocity.setValue(l.velocity,juce::dontSendNotification);r.mute.setToggleState(l.mute,juce::dontSendNotification);}
  grid.column=std::min(grid.column,document.settings.length-1);
  updating=false;
 }
 const auto music=processor.currentSettings();bool shared=false;for(int ch:music.channel)shared|=ch==document.settings.channel;
 routing=shared?"Hinweis: Drum-Kanal wird auch von Musikrollen genutzt. Gleiche Noten teilen sich einen Klang und Neuanschlaege.":"Eigenstaendige Drum-Ausgabe. Keine XYZ-, Harmonie-, Swing- oder CC1/CC11-Kopplung.";
 grid.repaint();repaint();
}
void DrumEditor::setPalette(juce::Colour bg,juce::Colour panel,juce::Colour line,juce::Colour accent,juce::Colour text,juce::Colour dim){
 background=bg;panelColour=panel;lineColour=line;accentColour=accent;textColour=text;dimColour=dim;
 for(auto& r:rows){r.name.setColour(juce::TextEditor::backgroundColourId,bg);r.name.setColour(juce::TextEditor::textColourId,text);r.name.setColour(juce::TextEditor::outlineColourId,line);r.name.applyColourToAllText(text);}
 repaint();grid.repaint();
}
void DrumEditor::resized(){
 enabled.setBounds(18,44,130,28);channel.setBounds(212,44,82,28);length.setBounds(368,44,180,28);presets.setBounds(680,44,240,28);clear.setBounds(getWidth()-142,44,124,28);
 grid.setBounds(436,108,getWidth()-448,408);
 for(int i=0;i<12;++i){const int y=132+i*32;auto& r=rows[i];r.name.setBounds(18,y+3,126,25);r.note.setBounds(152,y+3,118,25);r.velocity.setBounds(278,y+3,84,25);r.mute.setBounds(370,y+3,24,25);r.clear.setBounds(400,y+3,24,25);}
 discard.setBounds(getWidth()-274,getHeight()-42,120,28);confirm.setBounds(getWidth()-146,getHeight()-42,128,28);
}
void DrumEditor::paint(juce::Graphics& g){
 g.fillAll(background);g.setColour(textColour);g.setFont(juce::FontOptions(18.f,juce::Font::bold));g.drawText("DRUM SEQUENCER",18,8,400,28,juce::Justification::centredLeft);
 g.setColour(dimColour);g.setFont(juce::FontOptions(11.f));g.drawText(juce::String(juce::CharPointer_UTF8("MIDI · 12 SPUREN · FESTES SECHZEHNTELRASTER")),436,12,650,20,juce::Justification::centredRight);
 g.drawText("KANAL",160,46,50,24,juce::Justification::centredLeft);g.drawText("LAENGE",310,46,56,24,juce::Justification::centredLeft);
 g.drawText("INSTRUMENT",18,108,126,20,juce::Justification::centredLeft);g.drawText("MIDI-NOTE",152,108,118,20,juce::Justification::centredLeft);g.drawText("VELOCITY",278,108,84,20,juce::Justification::centredLeft);
 for(int i=0;i<12;++i){g.setColour(i%2?panelColour:background);g.fillRect(12,132+i*32,getWidth()-24,32);g.setColour(lineColour.withAlpha(.45f));g.drawHorizontalLine(163+i*32,12.f,static_cast<float>(getWidth()-12));}
 g.setColour(dimColour);g.setFont(juce::FontOptions(11.f));
 if(pending){g.setColour(accentColour);g.drawText(question,18,getHeight()-44,getWidth()-310,30,juce::Justification::centredLeft);}
 else{g.drawText(juce::String(juce::CharPointer_UTF8("Klick: Ein/Aus   ·   Rechtsklick: Akzent (+20)   ·   16/32 behaelt alle programmierten Steps   ·   C3 = MIDI 60")),18,getHeight()-54,getWidth()-36,20,juce::Justification::centredLeft);
  g.drawText(routing,18,getHeight()-30,getWidth()-36,20,juce::Justification::centredLeft);}
}
juce::Rectangle<float> DrumEditor::Grid::cell(int r,int c)const {const float w=static_cast<float>(getWidth())/editor.document.settings.length;return {c*w+2,24.f+r*32+3,w-4,25};}
void DrumEditor::Grid::paint(juce::Graphics& g){const int length=editor.document.settings.length,now=editor.document.settings.enabled?editor.processor.drumPlayhead.load():-1;
 for(int c=0;c<length;++c){const auto b=cell(0,c);g.setColour(editor.dimColour);g.setFont(juce::FontOptions(10.f,c%4==0?juce::Font::bold:juce::Font::plain));g.drawText(juce::String(c+1),b.withY(0).withHeight(20),juce::Justification::centred);
  if(c%4==0){g.setColour(editor.lineColour);g.drawVerticalLine(juce::roundToInt(b.getX()-2),20.f,static_cast<float>(getHeight()));}
  if(c==16){g.setColour(editor.accentColour);g.drawVerticalLine(juce::roundToInt(b.getX()-2),0.f,static_cast<float>(getHeight()));}
  for(int r=0;r<12;++r){const auto box=cell(r,c);const int value=editor.document.settings.lanes[r].step(c);const bool muted=editor.document.settings.lanes[r].mute;
   auto fill=value?editor.accentColour.withAlpha(muted?.2f:value==2?1.f:.62f):editor.background;
   g.setColour(fill);g.fillRoundedRectangle(box,3);g.setColour(c==now?editor.accentColour:editor.lineColour);g.drawRoundedRectangle(box,3,c==now?2.f:1.f);
   if(value==2){g.setColour(juce::Colours::black.withAlpha(muted?.3f:.8f));g.fillEllipse(box.getCentreX()-2,box.getCentreY()-2,4,4);}
   if(hasKeyboardFocus(true)&&r==row&&c==column){g.setColour(editor.textColour);g.drawRoundedRectangle(box.reduced(2),2,1);}
  }
 }
}
void DrumEditor::Grid::edit(bool accent){const int current=editor.document.settings.lanes[row].step(column);editor.change([this,current,accent](auto& d){d.settings.lanes[row].setStep(column,accent?(current==2?1:2):(current?0:1));});}
void DrumEditor::Grid::mouseDown(const juce::MouseEvent& e){const int r=static_cast<int>((e.position.y-24)/32);if(e.position.y<24||r<0||r>=12)return;row=r;column=std::clamp(static_cast<int>(e.position.x*editor.document.settings.length/getWidth()),0,editor.document.settings.length-1);grabKeyboardFocus();edit(e.mods.isRightButtonDown());}
bool DrumEditor::Grid::keyPressed(const juce::KeyPress& key){const int code=key.getKeyCode();if(code==juce::KeyPress::leftKey)column=std::max(0,column-1);else if(code==juce::KeyPress::rightKey)column=std::min(editor.document.settings.length-1,column+1);else if(code==juce::KeyPress::upKey)row=std::max(0,row-1);else if(code==juce::KeyPress::downKey)row=std::min(11,row+1);else if(code==juce::KeyPress::spaceKey)edit(key.getModifiers().isShiftDown());else return false;repaint();return true;}
