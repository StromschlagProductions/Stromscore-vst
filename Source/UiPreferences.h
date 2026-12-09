#pragma once
#include <juce_gui_basics/juce_gui_basics.h>
#include <juce_data_structures/juce_data_structures.h>

// Personal message-thread preferences, deliberately outside APVTS/project state.
class StromscoreUiPreferences {
public:
    struct Listener {virtual ~Listener()=default;virtual void tooltipPreferenceChanged()=0;};
    static StromscoreUiPreferences& instance(){static StromscoreUiPreferences value;return value;}
    bool tooltipsEnabled()const{return settings.getBoolValue("showTooltips",true);}
    void setTooltipsEnabled(bool enabled){
        if(enabled==tooltipsEnabled())return;
        settings.setValue("showTooltips",enabled);settings.saveIfNeeded();
        listeners.call([](Listener& l){l.tooltipPreferenceChanged();});
    }
    bool sceneExpanded()const{return settings.getBoolValue("sceneExpanded",false);}
    void setSceneExpanded(bool expanded){if(expanded==sceneExpanded())return;settings.setValue("sceneExpanded",expanded);settings.saveIfNeeded();}
    void addListener(Listener* l){listeners.add(l);}
    void removeListener(Listener* l){listeners.remove(l);}
    const juce::File& file()const{return settings.getFile();}
private:
    static juce::PropertiesFile::Options options(){juce::PropertiesFile::Options o;
        o.applicationName="STROMSCORE UI";o.filenameSuffix="settings";o.folderName="Stromschlag Audio";
        o.osxLibrarySubFolder="Application Support";o.millisecondsBeforeSaving=-1;return o;}
    static juce::File settingsFile(){
       #if JUCE_LINUX || JUCE_BSD
        const auto configured=juce::SystemStats::getEnvironmentVariable("XDG_CONFIG_HOME",{});
        const auto directory=juce::File::isAbsolutePath(configured)?juce::File(configured)
            :juce::File::getSpecialLocation(juce::File::userHomeDirectory).getChildFile(".config");
        return directory.getChildFile("Stromschlag Audio").getChildFile("STROMSCORE UI.settings");
       #else
        return options().getDefaultFile();
       #endif
    }
    StromscoreUiPreferences():settings(settingsFile(),options()){}
    juce::PropertiesFile settings;
    juce::ListenerList<Listener> listeners;
};

class StromscoreTooltipWindow final : public juce::TooltipWindow, private StromscoreUiPreferences::Listener {
public:
    explicit StromscoreTooltipWindow(juce::Component* parent):juce::TooltipWindow(parent,400){
        setComponentID("automatic-tooltips");StromscoreUiPreferences::instance().addListener(this);}
    ~StromscoreTooltipWindow()override{StromscoreUiPreferences::instance().removeListener(this);}
    juce::String getTipFor(juce::Component& c)override{
        return StromscoreUiPreferences::instance().tooltipsEnabled()?juce::TooltipWindow::getTipFor(c):juce::String{};}
private:
    void tooltipPreferenceChanged()override{if(!StromscoreUiPreferences::instance().tooltipsEnabled())hideTip();}
};
