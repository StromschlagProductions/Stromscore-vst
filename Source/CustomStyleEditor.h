#pragma once
#include "PluginProcessor.h"

class CustomUnrestSlider : public juce::Slider {
public:
    std::function<void(float)> onUnrestWheel;
    void mouseWheelMove(const juce::MouseEvent&,const juce::MouseWheelDetails& w)override
    {if(isEnabled()&&onUnrestWheel)onUnrestWheel(w.deltaY*.25f);}
};

class CustomFieldCanvas : public juce::Component {
public:
    stromscore::customstyle::Field field;int selected=-1;
    juce::Colour bg,line,accent,text;
    bool jam=false,playing=false;float playX=.3f,playY=.3f,unrest=0.f;uint64_t sounding=0;
    std::function<void()> onPlayStart,onPlayEnd;std::function<void(float,float)> onPlay;std::function<void(float)> onWheel;
    int target()const{return stromscore::customstyle::nearest(field,playX,playY);}
    std::function<void(int)> onSelect;std::function<void(int,float,float)> onMove;
    bool isDragging()const{return pressed;}
    void paint(juce::Graphics& g)override{
        g.fillAll(bg);const auto area=getLocalBounds().toFloat().reduced(12);
        auto screen=[&](juce::Point<float> p){return juce::Point<float>{area.getX()+area.getWidth()*p.x,area.getBottom()-area.getHeight()*p.y};};
        for(int i=0;i<static_cast<int>(field.points.size());++i){const auto polygon=stromscore::customstyle::region(field,i);juce::Path path;
            for(size_t n=0;n<polygon.size();++n){const auto p=screen(polygon[n]);if(n==0)path.startNewSubPath(p);else path.lineTo(p);}path.closeSubPath();
            g.setColour(accent.withAlpha(i==(jam?target():selected)?.16f:.035f));g.fillPath(path);g.setColour(line);g.strokePath(path,juce::PathStrokeType(1));}
        for(int i=1;i<4;++i){g.setColour(line.withAlpha(i==2?.65f:.35f));
            g.drawVerticalLine(juce::roundToInt(area.getX()+area.getWidth()*i/4.f),area.getY(),area.getBottom());
            g.drawHorizontalLine(juce::roundToInt(area.getY()+area.getHeight()*i/4.f),area.getX(),area.getRight());}
        g.setColour(line);g.drawRect(area,1);
        for(int i=0;i<static_cast<int>(field.points.size());++i){const auto& p=field.points[i];const auto at=screen({p.x,p.y});g.setColour(!jam&&i==selected?accent:text);g.fillEllipse(at.x-4,at.y-4,8,8);
            if(jam&&playing&&p.material.id==sounding){g.setColour(text);g.drawEllipse(at.x-9,at.y-9,18,18,2);}
            if(jam&&i==target()){g.setColour(accent);g.drawRect(at.x-7,at.y-7,14.f,14.f,1.f);}
            g.setFont(juce::FontOptions(12));g.drawFittedText(p.name,juce::Rectangle<int>(juce::roundToInt(at.x)-64,juce::jlimit(0,getHeight()-30,juce::roundToInt(at.y)+6),128,28),juce::Justification::centredTop,2);}
        if(jam){const auto at=screen({playX,playY});const auto colour=accent.interpolatedWith(juce::Colour(0xffe04848),unrest);
            g.setColour(colour.withAlpha(.22f));g.fillEllipse(at.x-13-unrest*4,at.y-13-unrest*4,26+unrest*8,26+unrest*8);
            g.setColour(colour);g.drawEllipse(at.x-10,at.y-10,20,20,2.f);g.fillEllipse(at.x-4.5f,at.y-4.5f,9,9);
            g.drawVerticalLine(juce::roundToInt(at.x),at.y-16,at.y-11);g.drawHorizontalLine(juce::roundToInt(at.y),at.x+11,at.x+16);
        }
        if(field.points.empty()){g.setColour(text);g.drawFittedText(juce::String::fromUTF8("Gemerkte Spielart auswählen und HINZUFÜGEN.\nPunkte frei im Feld verschieben."),area.toNearestInt().reduced(32),juce::Justification::centred,4);}
    }
    void mouseDown(const juce::MouseEvent& e)override{
        const auto area=getLocalBounds().toFloat().reduced(12);const float x=juce::jlimit(0.f,1.f,(e.position.x-area.getX())/area.getWidth()),y=juce::jlimit(0.f,1.f,(area.getBottom()-e.position.y)/area.getHeight());
        if(jam){pressed=true;if(onPlayStart)onPlayStart();playX=x;playY=y;if(onPlay)onPlay(x,y);repaint();return;}
        pressed=true;dragged=false;selected=stromscore::customstyle::nearest(field,x,y);if(selected>=0&&onSelect)onSelect(selected);repaint();
    }
    void mouseDrag(const juce::MouseEvent& e)override{
        if(jam){if(!pressed)return;const auto a=getLocalBounds().toFloat().reduced(12);playX=juce::jlimit(0.f,1.f,(e.position.x-a.getX())/a.getWidth());playY=juce::jlimit(0.f,1.f,(a.getBottom()-e.position.y)/a.getHeight());if(onPlay)onPlay(playX,playY);repaint();return;}
        if(!pressed||selected<0||selected>=static_cast<int>(field.points.size()))return;
        const auto area=getLocalBounds().toFloat().reduced(12);auto& p=field.points[selected];p.x=juce::jlimit(0.f,1.f,(e.position.x-area.getX())/area.getWidth());p.y=juce::jlimit(0.f,1.f,(area.getBottom()-e.position.y)/area.getHeight());p.manual=true;dragged=true;repaint();}
    void mouseUp(const juce::MouseEvent&)override{if(jam){if(pressed&&onPlayEnd)onPlayEnd();pressed=false;return;}pressed=false;const bool moved=dragged;dragged=false;if(moved&&selected>=0&&onMove){const auto p=field.points[selected];onMove(selected,p.x,p.y);}}
    void mouseWheelMove(const juce::MouseEvent&,const juce::MouseWheelDetails& w)override{if(jam&&onWheel)onWheel(w.deltaY*.25f);}
    void finishPlay(){if(pressed&&jam&&onPlayEnd)onPlayEnd();pressed=dragged=false;}
private:bool pressed=false,dragged=false;
};
class CustomStyleEditor : public juce::Component,private juce::Timer,private juce::ListBoxModel {
    static juce::String utf(const char* s){return juce::String::fromUTF8(s);}
public:
    explicit CustomStyleEditor(StromscoreProcessor& p):processor(p),favorites("Gemerkte Spielarten",this){
        setComponentID("custom-builder");status.setComponentID("custom-status");
        for(auto* c:std::initializer_list<juce::Component*>{&fields,&fieldName,&newField,&removeField,&save,&load,&close,&favorites,&recent,&rememberRecent,&add,&forget,&pointName,&origin,&remove,&distribute,&preserve,&pinned,&status,&canvas,&favoritesLabel,&recentLabel,&pointLabel,&fieldLabel,&editMode,&jamMode,&unrest,&unrestLabel,&morph})addAndMakeVisible(c);
        fields.setName("Custom-Feld");fields.setComponentID("custom-fields");favorites.setComponentID("custom-favorites");recent.setComponentID("custom-recent");
        favorites.setRowHeight(34);favorites.setMultipleSelectionEnabled(false);favorites.setOutlineThickness(1);
        fieldName.setComponentID("custom-field-name");pointName.setComponentID("custom-point-name");canvas.setComponentID("custom-canvas");origin.setComponentID("custom-point-origin");
        pointName.setMultiLine(true,true);pointName.setReturnKeyStartsNewLine(false);origin.setJustificationType(juce::Justification::topLeft);origin.setFont(juce::FontOptions(13));
        newField.setButtonText("NEUES FELD");newField.setComponentID("custom-new-field");removeField.setButtonText("FELD ENTFERNEN");save.setButtonText("SPEICHERN");load.setButtonText("LADEN");close.setButtonText(utf("ZURÜCK"));close.setComponentID("custom-close");
        forget.setButtonText("VERGESSEN");forget.setComponentID("custom-forget");forget.setTooltip("Aus der Merkliste entfernen. Bereits im Feld platzierte Punkte behalten ihr Material.");
        add.setButtonText(utf("HINZUFÜGEN"));add.setComponentID("custom-add");remove.setButtonText("PUNKT ENTFERNEN");remove.setComponentID("custom-remove-point");distribute.setButtonText("AUTOMATISCH VERTEILEN");distribute.setComponentID("custom-distribute");
        rememberRecent.setButtonText("AUSWAHL MERKEN");rememberRecent.setComponentID("custom-remember-recent");preserve.setButtonText("Manuelle Punkte bewahren");preserve.setToggleState(true,juce::dontSendNotification);pinned.setButtonText("Manuell platziert");
        for(auto* l:{&favoritesLabel,&recentLabel,&pointLabel,&fieldLabel})l->setFont(juce::FontOptions(13));
        favoritesLabel.setText("GEMERKTE SPIELARTEN",juce::dontSendNotification);recentLabel.setText(utf("ZULETZT GEHÖRT"),juce::dontSendNotification);pointLabel.setText(utf("AUSGEWÄHLTER PUNKT"),juce::dontSendNotification);fieldLabel.setText("CUSTOM STYLE BUILDER",juce::dontSendNotification);
        editMode.setButtonText("EDIT");jamMode.setButtonText("JAM");editMode.setComponentID("custom-edit");jamMode.setComponentID("custom-jam");
        editMode.setClickingTogglesState(false);jamMode.setClickingTogglesState(false);
        editMode.onClick=[this]{setJam(false);};jamMode.onClick=[this]{setJam(true);};
        unrest.setComponentID("custom-unrest");unrest.setSliderStyle(juce::Slider::RotaryHorizontalVerticalDrag);unrest.setTextBoxStyle(juce::Slider::TextBoxBelow,false,78,20);
        unrest.setMouseDragSensitivity(50);
        unrest.textFromValueFunction=[](double v){const auto d=stromscore::customUnrestDisplay(static_cast<float>(v));return std::abs(d-juce::roundToInt(d))<.001f?juce::String(juce::roundToInt(d)):juce::String(d,1);};
        unrest.valueFromTextFunction=[](const juce::String& v){return stromscore::customUnrestValue(v.replaceCharacter(',','.').getFloatValue());};
        unrestLabel.setText("UNRUHE",juce::dontSendNotification);unrestLabel.setJustificationType(juce::Justification::centred);
        unrest.setTooltip(utf("Custom-Unruhe 80–100: 80 erhält die gespeicherte Spielart, 100 bedeutet maximale Zusatzspannung. Kein normaler Z-Wert."));
        unrestAttachment=std::make_unique<juce::AudioProcessorValueTreeState::SliderAttachment>(processor.apvts,"customUnruhe",unrest);
        for(int a=0;a<2;++a)position[a]=std::make_unique<juce::ParameterAttachment>(*processor.apvts.getParameter(a?"intensitaet":"faerbung"),[this,a](float v){(a?canvas.playY:canvas.playX)=v;canvas.repaint();},nullptr);
        canvas.onPlayStart=[this]{processor.beginManualPosition();for(auto& a:position)a->beginGesture();};
        canvas.onPlay=[this](float x,float y){position[0]->setValueAsPartOfGesture(x);position[1]->setValueAsPartOfGesture(y);};
        canvas.onPlayEnd=[this]{for(auto& a:position)a->endGesture();};
        canvas.onWheel=[this](float delta){auto* p=processor.apvts.getParameter("customUnruhe");p->beginChangeGesture();p->setValueNotifyingHost(juce::jlimit(0.f,1.f,p->getValue()+delta*stromscore::customUnrestWheelScale));p->endChangeGesture();};
        unrest.onUnrestWheel=canvas.onWheel;
        for(auto& a:position)a->sendInitialUpdate();
        fields.onChange=[this]{auto l=processor.customLibrary();if(fields.getSelectedId()>0){l.active=fields.getSelectedId()-1;canvas.selected=-1;commit(std::move(l));}};
        fieldName.onReturnKey=[this]{renameField();};fieldName.onFocusLost=[this]{renameField();};
        newField.onClick=[this]{auto l=processor.customLibrary();l.active=static_cast<int>(l.fields.size());l.fields.push_back({"Mein Feld "+juce::String(l.active+1),{}});canvas.selected=-1;commit(std::move(l));};
        removeField.onClick=[this]{auto l=processor.customLibrary();l.fields.erase(l.fields.begin()+l.active);if(l.fields.empty())l.fields.push_back({});l.active=std::min(l.active,static_cast<int>(l.fields.size())-1);canvas.selected=-1;commit(std::move(l));};
        close.onClick=[this]{if(onClose)onClose();};save.onClick=[this]{chooseFile(false);};load.onClick=[this]{chooseFile(true);};
        add.onClick=[this]{auto l=processor.customLibrary();auto it=std::find_if(l.favorites.begin(),l.favorites.end(),[this](const auto& f){return f.material.id==selectedFavorite;});if(it==l.favorites.end())return;
            const auto s=processor.currentSettings();l.fields[l.active].points.push_back({it->name,s.x,s.y,false,it->material});canvas.selected=static_cast<int>(l.fields[l.active].points.size())-1;commit(std::move(l));};
        recent.onChange=[this]{const int i=recent.getSelectedId()-1;if(i>=0&&i<displayedRecent.count)selectedRecent=displayedRecent.ideas[i];};
        forget.onClick=[this]{auto l=processor.customLibrary();auto it=std::find_if(l.favorites.begin(),l.favorites.end(),[this](const auto& f){return f.material.id==selectedFavorite;});if(it!=l.favorites.end()){l.favorites.erase(it);selectedFavorite=0;commit(std::move(l));}};
        rememberRecent.onClick=[this]{const auto material=selectedRecent.valid()?selectedRecent:displayedRecent.ideas[0];if(processor.rememberMaterial(material)){selectedFavorite=material.id;refresh();favorites.scrollToEnsureRowIsOnscreen(favorites.getSelectedRow());show("Spielart gemerkt");}else show(utf("Noch kein geeignetes gehörtes Material"));};
        canvas.onSelect=[this](int i){selectPoint(i);};
        canvas.onMove=[this](int i,float x,float y){uint64_t version=0;auto l=processor.customLibrary(&version);
            if(l.active!=displayedActive||i<0||i>=static_cast<int>(displayedField.points.size())||i>=static_cast<int>(l.fields[l.active].points.size())||!samePoint(displayedField.points[i],l.fields[l.active].points[i])){refresh();show(utf("Feld wurde inzwischen geändert. Bitte Punkt erneut platzieren."));return;}
            auto& point=l.fields[l.active].points[i];point.x=x;point.y=y;point.manual=true;commit(std::move(l),version);};
        pointName.onReturnKey=[this]{renamePoint();};pointName.onFocusLost=[this]{renamePoint();};
        remove.onClick=[this]{auto l=processor.customLibrary();auto& points=l.fields[l.active].points;if(canvas.selected>=0&&canvas.selected<static_cast<int>(points.size())){points.erase(points.begin()+canvas.selected);canvas.selected=-1;commit(std::move(l));}};
        pinned.onClick=[this]{auto l=processor.customLibrary();auto& points=l.fields[l.active].points;if(canvas.selected>=0&&canvas.selected<static_cast<int>(points.size())){points[canvas.selected].manual=pinned.getToggleState();commit(std::move(l));}};
        distribute.onClick=[this]{auto l=processor.customLibrary();stromscore::customstyle::distribute(l.fields[l.active],preserve.getToggleState());commit(std::move(l));};
        morph.setButtonText("MORPHING BERECHNEN");morph.setComponentID("custom-morph-prepare");
        morph.onClick=[this]{uint64_t revision=0;auto l=processor.customLibrary(&revision);auto& field=l.fields[l.active];field.morph=stromscore::composition::prepareCustomMorph(field.points);const int count=static_cast<int>(field.morph.edges.size());juce::String error;
            if(!processor.replaceCustomLibrary(std::move(l),error,revision))show(error);else show(juce::String(count)+utf(" geeignete Morphing-Beziehungen vorbereitet"));refresh();};
        refresh();startTimerHz(20);
    }
    ~CustomStyleEditor()override{canvas.finishPlay();}
    void setJam(bool enabled){
        canvas.finishPlay();processor.customJam.store(enabled);
        if(enabled){auto* style=processor.apvts.getParameter("komponist");style->beginChangeGesture();style->setValueNotifyingHost(style->convertTo0to1(static_cast<float>(stromscore::composition::customStyleIndex)));style->endChangeGesture();}
        processor.updateHostDisplay(juce::AudioProcessorListener::ChangeDetails{}.withNonParameterStateChanged(true));refresh();
    }
    std::function<void()> onClose;
    void refresh(){
        // Never replace a live drag draft with the timer's stored document.
        if(canvas.isDragging())return;
        const bool jam=processor.customJam.load();canvas.jam=jam;editMode.setToggleState(!jam,juce::dontSendNotification);jamMode.setToggleState(jam,juce::dontSendNotification);
        const auto settings=processor.currentSettings();if(jam&&!settings.customField){processor.customJam.store(false);refresh();return;}canvas.unrest=settings.customUnrest;canvas.playing=(processor.hostPlaying.load()||processor.apvts.getRawParameterValue("preview")->load()>=.5f)&&settings.customField;
        canvas.sounding=canvas.playing?processor.customInUse.load():0;
        const auto l=processor.customLibrary();refreshing=true;
        const auto& prepared=l.fields[l.active].morph;morph.setToggleState(prepared.fingerprint!=0,juce::dontSendNotification);morph.setEnabled(!jam);morph.setTooltip(prepared.fingerprint?juce::String(prepared.edges.size())+" vorbereitete Beziehungen. Reguläre Übergänge bleiben gültig.":"Geeignete Übergänge zwischen gespeicherten Spielarten vorbereiten. Nach Feldänderungen erneut berechnen.");
        fields.clear(juce::dontSendNotification);for(size_t i=0;i<l.fields.size();++i)fields.addItem(l.fields[i].name,static_cast<int>(i)+1);fields.setSelectedId(l.active+1,juce::dontSendNotification);
        if(!fieldName.hasKeyboardFocus(true))fieldName.setText(l.fields[l.active].name,false);
        if(seenRememberRevision!=processor.builderRememberRevision){
            seenRememberRevision=processor.builderRememberRevision;
            if(processor.builderRememberedId)selectedFavorite=processor.builderRememberedId;
        }
        displayedFavorites.assign(l.favorites.rbegin(),l.favorites.rend());
        int row=-1;for(int i=0;i<static_cast<int>(displayedFavorites.size());++i)if(displayedFavorites[i].material.id==selectedFavorite)row=i;
        if(row<0&&!displayedFavorites.empty()){row=0;selectedFavorite=displayedFavorites[0].material.id;}
        if(displayedFavorites.empty())selectedFavorite=0;
        favorites.updateContent();favorites.selectRow(row,true,true);favorites.repaint();add.setEnabled(row>=0);forget.setEnabled(row>=0);
        recent.clear(juce::dontSendNotification);const auto h=processor.recentIdeas();displayedRecent=h;for(int i=0;i<h.count;++i)recent.addItem(stromscore::customstyle::materialName(h.ideas[i]),i+1);int selectedRecentIndex=0;for(int i=0;i<h.count;++i)if(h.ideas[i].id==selectedRecent.id)selectedRecentIndex=i+1;if(!selectedRecent.valid()&&h.count){selectedRecent=h.ideas[0];selectedRecentIndex=1;}recent.setSelectedId(selectedRecentIndex,juce::dontSendNotification);
        displayedActive=l.active;displayedField=l.fields[l.active];canvas.field=displayedField;
        if(canvas.selected>=static_cast<int>(canvas.field.points.size()))canvas.selected=-1;selectPoint(canvas.selected);refreshing=false;
        for(auto* c:std::initializer_list<juce::Component*>{&fieldName,&newField,&removeField,&load,&add,&forget,&rememberRecent,&pointName,&remove,&distribute,&preserve,&pinned})if(jam)c->setEnabled(false);else if(c!=&pointName&&c!=&remove&&c!=&pinned&&c!=&add&&c!=&forget)c->setEnabled(true);
        if(jam){const int target=canvas.target();juce::String targetName=target>=0?canvas.field.points[target].name:"Leeres Feld";juce::String heard=canvas.playing&&processor.customMaterialInUse().valid()?stromscore::customstyle::materialName(processor.customMaterialInUse()):juce::String("keine");
            for(const auto& point:canvas.field.points)if(canvas.playing&&point.material.id==canvas.sounding){heard=point.name;break;}
            status.setText("Ziel: "+targetName+"\n"+juce::String(canvas.playing?"Klingt: ":"Transport gestoppt: ")+heard,juce::dontSendNotification);
        }
        canvas.repaint();const auto error=processor.customError();if(error.isNotEmpty())show(error);
    }
    void setPalette(juce::Colour b,juce::Colour p,juce::Colour ln,juce::Colour a,juce::Colour t,juce::Colour){
        bg=b;text=t;unrestLabel.setColour(juce::Label::textColourId,t);unrest.setColour(juce::Slider::rotarySliderFillColourId,a);unrest.setColour(juce::Slider::rotarySliderOutlineColourId,ln);
        for(auto* button:{&editMode,&jamMode,&morph}){button->setColour(juce::TextButton::buttonOnColourId,a);button->setColour(juce::TextButton::textColourOnId,b);}
        close.setColour(juce::TextButton::textColourOffId,a);close.setColour(juce::TextButton::textColourOnId,a);close.setColour(juce::TextButton::buttonColourId,p);close.setColour(juce::TextButton::buttonOnColourId,p);canvas.bg=p;canvas.line=ln;canvas.accent=a;canvas.text=t;
        favorites.setColour(juce::ListBox::backgroundColourId,p);favorites.setColour(juce::ListBox::outlineColourId,ln);
        for(auto* l:{&favoritesLabel,&recentLabel,&pointLabel,&fieldLabel,&status,&origin})l->setColour(juce::Label::textColourId,t);
        for(auto* e:{&fieldName,&pointName}){e->setColour(juce::TextEditor::backgroundColourId,p);e->setColour(juce::TextEditor::textColourId,t);e->setColour(juce::TextEditor::outlineColourId,ln);e->applyColourToAllText(t,true);}
        for(auto* toggle:{&preserve,&pinned}){toggle->setColour(juce::ToggleButton::textColourId,t);toggle->setColour(juce::ToggleButton::tickColourId,t);toggle->setColour(juce::ToggleButton::tickDisabledColourId,t.withAlpha(.4f));}repaint();
    }
    void paint(juce::Graphics& g)override{g.fillAll(bg);g.setColour(text.withAlpha(.7f));g.setFont(juce::FontOptions(13));
        g.drawFittedText(utf("EDIT: Materialpunkte bearbeiten. JAM: Spielpunkt ziehen, Mausrad = zusätzliche UNRUHE.\nZiel = orange Markierung, klingendes Material = heller Ring. Ganze Spielarten wechseln an musikalischen Grenzen. HARMONIE HALTEN hält im CUSTOM-Feld die aktuelle Spielart.\nLeeres Feld: keine automatische Musik. Manuelle Spielweisen und Instrumentengrenzen gelten weiterhin."),20,getHeight()-76,getWidth()-40,60,juce::Justification::topLeft,3);}
    void resized()override{
        fieldLabel.setBounds(20,6,350,24);close.setBounds(getWidth()-160,44,140,26);editMode.setBounds(550,6,76,26);jamMode.setBounds(632,6,76,26);
        fields.setBounds(20,44,220,26);fieldName.setBounds(250,44,280,26);
        newField.setBounds(540,44,116,26);removeField.setBounds(664,44,146,26);save.setBounds(820,44,106,26);load.setBounds(934,44,90,26);
        const int square=std::min(430,getHeight()-178);canvas.setBounds(350,88,square,square);
        favoritesLabel.setBounds(20,90,310,22);favorites.setBounds(20,118,310,204);add.setBounds(20,332,176,30);forget.setBounds(204,332,126,30);
        recentLabel.setBounds(20,378,310,22);recent.setBounds(20,406,310,28);rememberRecent.setBounds(20,444,180,30);
        status.setBounds(20,480,310,32);const int x=800;pointLabel.setBounds(x,92,370,22);pointName.setBounds(x,122,370,56);origin.setBounds(x,184,370,70);
        pinned.setBounds(x,266,360,26);remove.setBounds(x,300,190,28);preserve.setBounds(x,370,370,26);distribute.setBounds(x,410,240,28);morph.setBounds(x,448,240,28);unrestLabel.setBounds(x+262,350,108,24);unrest.setBounds(x+270,374,92,98);
    }
private:
    StromscoreProcessor& processor;CustomFieldCanvas canvas;juce::ComboBox fields,recent;juce::ListBox favorites;juce::TextEditor fieldName,pointName;
    juce::TextButton editMode,jamMode;CustomUnrestSlider unrest;juce::Label unrestLabel;
    std::unique_ptr<juce::AudioProcessorValueTreeState::SliderAttachment> unrestAttachment;std::unique_ptr<juce::ParameterAttachment> position[2];
    juce::TextButton newField,removeField,save,load,close,add,forget,rememberRecent,remove,distribute,morph;juce::ToggleButton preserve,pinned;
    juce::Label status,favoritesLabel,recentLabel,pointLabel,fieldLabel,origin;juce::Colour bg,text;bool refreshing=false;
    int refreshTicks=0;
    int displayedActive=-1;uint64_t selectedFavorite=0,seenRememberRevision=UINT64_MAX;stromscore::customstyle::Field displayedField;
    std::vector<stromscore::customstyle::Favorite> displayedFavorites;
    stromscore::composition::CustomHistory displayedRecent;stromscore::composition::CustomIdentity selectedRecent;
    std::unique_ptr<juce::FileChooser> chooser;
    static bool samePoint(const stromscore::customstyle::Point& a,const stromscore::customstyle::Point& b){return a.material.id==b.material.id&&a.name==b.name&&a.x==b.x&&a.y==b.y&&a.manual==b.manual;}
    int getNumRows()override{return static_cast<int>(displayedFavorites.size());}
    void paintListBoxItem(int row,juce::Graphics& g,int width,int height,bool selected)override{if(row<0||row>=getNumRows())return;
        if(selected){g.setColour(canvas.accent.withAlpha(.22f));g.fillRect(0,0,width,height);}g.setColour(selected?canvas.accent:text);g.setFont(juce::FontOptions(13));g.drawFittedText(displayedFavorites[row].name,7,2,width-14,height-4,juce::Justification::centredLeft,2);}
    void selectedRowsChanged(int row)override{if(refreshing)return;if(row>=0&&row<getNumRows())selectedFavorite=displayedFavorites[row].material.id;add.setEnabled(row>=0);forget.setEnabled(row>=0);}
    juce::String getTooltipForRow(int row)override{return row>=0&&row<getNumRows()?displayedFavorites[row].name+"\n"+stromscore::customstyle::materialName(displayedFavorites[row].material):juce::String{};}
    void show(const juce::String& s){status.setText(s,juce::dontSendNotification);}
    void commit(stromscore::customstyle::Library l,std::optional<uint64_t> expected={}){juce::String error;if(!processor.replaceCustomLibrary(std::move(l),error,expected))show(error);else show(utf("Feld gespeichert · CUSTOM in der Stilauswahl spielen"));refresh();}
    void renameField(){if(refreshing||canvas.isDragging()||canvas.jam)return;auto l=processor.customLibrary();const auto name=fieldName.getText().trim();if(name.isNotEmpty()&&l.fields[l.active].name!=name){l.fields[l.active].name=name;commit(std::move(l));}}
    void renamePoint(){if(refreshing||canvas.isDragging()||canvas.jam)return;auto l=processor.customLibrary();auto& points=l.fields[l.active].points;const int i=canvas.selected;const auto name=pointName.getText().trim();if(i>=0&&i<static_cast<int>(points.size())&&name.isNotEmpty()&&points[i].name!=name){points[i].name=name;commit(std::move(l));}}
    void selectPoint(int i){const bool valid=i>=0&&i<static_cast<int>(canvas.field.points.size());pointName.setEnabled(valid);remove.setEnabled(valid);pinned.setEnabled(valid);
        if(valid){const auto& p=canvas.field.points[i];if(!pointName.hasKeyboardFocus(true)){pointName.setText(p.name,false);pointName.setCaretPosition(0);}const auto source=stromscore::customstyle::materialName(p.material).replace("Spruenge",utf("Sprünge")).replace(" Toene",utf(" Töne"));pointName.setTooltip(p.name+"\n"+source);origin.setText(source,juce::dontSendNotification);origin.setTooltip(source);pinned.setToggleState(p.manual,juce::dontSendNotification);}else{if(!pointName.hasKeyboardFocus(true))pointName.clear();origin.setText({},juce::dontSendNotification);pointName.setTooltip({});}}
    void timerCallback()override{
        if(isShowing()){
            canvas.unrest=processor.apvts.getRawParameterValue("customUnruhe")->load();canvas.playing=(processor.hostPlaying.load()||processor.apvts.getRawParameterValue("preview")->load()>=.5f)&&processor.currentSettings().customField;
            canvas.sounding=canvas.playing?processor.customInUse.load():0;
            if(canvas.jam){const int i=canvas.target();juce::String heard=canvas.playing&&processor.customMaterialInUse().valid()?stromscore::customstyle::materialName(processor.customMaterialInUse()):juce::String("keine");for(const auto& p:canvas.field.points)if(canvas.playing&&p.material.id==canvas.sounding){heard=p.name;break;}
                show("Ziel: "+(i>=0?canvas.field.points[i].name:juce::String("Leeres Feld"))+"\n"+(canvas.playing?"Klingt: ":"Transport gestoppt: ")+heard);canvas.repaint();}
        }
        if(++refreshTicks%10)return;
        if(isShowing()&&!canvas.isDragging()&&!fieldName.hasKeyboardFocus(true)&&!pointName.hasKeyboardFocus(true)&&!recent.isPopupActive()&&!fields.isPopupActive())refresh();}
    void chooseFile(bool loading){chooser=std::make_unique<juce::FileChooser>(loading?"Custom-Feld laden":"Custom-Feld speichern",juce::File{},"*.stromscore-field");
        chooser->launchAsync(juce::FileBrowserComponent::canSelectFiles|(loading?juce::FileBrowserComponent::openMode:juce::FileBrowserComponent::saveMode|juce::FileBrowserComponent::warnAboutOverwriting),
            [safe=juce::Component::SafePointer<CustomStyleEditor>(this),loading](const juce::FileChooser& c){if(!safe)return;auto file=c.getResult();if(file==juce::File{})return;if(!loading)file=file.withFileExtension("stromscore-field");juce::String error;
                const bool ok=loading?safe->processor.loadCustomField(file,error):safe->processor.saveCustomField(file,error);safe->show(ok?(loading?"Feld geladen":"Feld gespeichert"):error);safe->refresh();});}
};
