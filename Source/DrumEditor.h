#pragma once
#include "PluginProcessor.h"
class DrumEditor final:public juce::Component,private juce::Timer {
public:
 explicit DrumEditor(StromscoreProcessor&);
 void setPalette(juce::Colour bg,juce::Colour panel,juce::Colour line,juce::Colour accent,juce::Colour text,juce::Colour dim);
 void paint(juce::Graphics&)override;void resized()override;
 void refresh();
 std::function<void()> onChange;
private:
 using Edit=std::function<void(DrumState::Document&)>;
 void change(Edit);void request(Edit,juce::String,bool occupied);void cancel();
 void timerCallback()override{if(isShowing())refresh();}
 struct Grid final:juce::Component,juce::SettableTooltipClient {
  explicit Grid(DrumEditor& e):editor(e){setWantsKeyboardFocus(true);setComponentID("drum-grid");setTitle("Drum Steps");setTooltip("Klick: Ein/Aus. Rechtsklick: Akzent. Pfeile und Leertaste; Shift+Leertaste: Akzent.");}
  DrumEditor& editor;int row=0,column=0;
  juce::Rectangle<float> cell(int r,int c)const;
  void paint(juce::Graphics&)override;void mouseDown(const juce::MouseEvent&)override;bool keyPressed(const juce::KeyPress&)override;
  void edit(bool accent);
 } grid;
 struct Row {juce::TextEditor name;juce::Slider note,velocity;juce::TextButton mute,clear;};
 StromscoreProcessor& processor;DrumState::Document document;uint32_t revision=0;bool updating=false;
 std::array<Row,12> rows;
 juce::TextButton enabled,clear,confirm,discard;juce::ComboBox channel,length,presets;
 Edit pending;juce::String question,routing;
 juce::Colour background,panelColour,lineColour,accentColour,textColour,dimColour;
};
