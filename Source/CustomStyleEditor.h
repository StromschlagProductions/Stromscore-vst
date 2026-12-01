#pragma once
#include "PluginProcessor.h"

class CustomFieldCanvas : public juce::Component {
public:
    stromscore::customstyle::Field field;int selected=-1;
    juce::Colour bg,line,accent,text;
    std::function<void(int)> onSelect;std::function<void(int,float,float)> onMove;
    void paint(juce::Graphics& g)override{
        g.fillAll(bg);const auto area=getLocalBounds().toFloat().reduced(12);
        auto screen=[&](juce::Point<float> p){return juce::Point<float>{area.getX()+area.getWidth()*p.x,area.getBottom()-area.getHeight()*p.y};};
        for(int i=0;i<static_cast<int>(field.points.size());++i){const auto polygon=stromscore::customstyle::region(field,i);juce::Path path;
            for(size_t n=0;n<polygon.size();++n){const auto p=screen(polygon[n]);if(n==0)path.startNewSubPath(p);else path.lineTo(p);}path.closeSubPath();
            g.setColour(accent.withAlpha(i==selected?.16f:.035f));g.fillPath(path);g.setColour(line);g.strokePath(path,juce::PathStrokeType(1));}
        g.setColour(line);g.drawRect(area,1);
        for(int i=0;i<static_cast<int>(field.points.size());++i){const auto& p=field.points[i];const auto at=screen({p.x,p.y});g.setColour(i==selected?accent:text);g.fillEllipse(at.x-4,at.y-4,8,8);
            g.setFont(juce::FontOptions(12));g.drawFittedText(p.name,juce::Rectangle<int>(juce::roundToInt(at.x)-64,juce::jlimit(0,getHeight()-30,juce::roundToInt(at.y)+6),128,28),juce::Justification::centredTop,2);}
        if(field.points.empty()){g.setColour(text);g.drawFittedText("Gemerkte Spielart auswaehlen und HINZUFUEGEN.\nPunkte frei im Feld verschieben.",area.toNearestInt().reduced(32),juce::Justification::centred,4);}
    }
    void mouseDown(const juce::MouseEvent& e)override{
        const auto area=getLocalBounds().toFloat().reduced(12);const float x=juce::jlimit(0.f,1.f,(e.position.x-area.getX())/area.getWidth()),y=juce::jlimit(0.f,1.f,(area.getBottom()-e.position.y)/area.getHeight());
        selected=stromscore::customstyle::nearest(field,x,y);if(selected>=0&&onSelect)onSelect(selected);repaint();
    }
    void mouseDrag(const juce::MouseEvent& e)override{if(selected<0||selected>=static_cast<int>(field.points.size()))return;
        const auto area=getLocalBounds().toFloat().reduced(12);auto& p=field.points[selected];p.x=juce::jlimit(0.f,1.f,(e.position.x-area.getX())/area.getWidth());p.y=juce::jlimit(0.f,1.f,(area.getBottom()-e.position.y)/area.getHeight());p.manual=true;dragged=true;repaint();}
    void mouseUp(const juce::MouseEvent&)override{if(dragged&&selected>=0&&onMove){const auto p=field.points[selected];onMove(selected,p.x,p.y);}dragged=false;}
private:bool dragged=false;
};
class CustomStyleEditor : public juce::Component,private juce::Timer {
public:
    explicit CustomStyleEditor(StromscoreProcessor& p):processor(p){
        setComponentID("custom-builder");
        for(auto* c:std::initializer_list<juce::Component*>{&fields,&fieldName,&newField,&removeField,&save,&load,&close,&favorites,&recent,&rememberRecent,&add,&forget,&pointName,&remove,&distribute,&preserve,&pinned,&status,&canvas,&favoritesLabel,&recentLabel,&pointLabel,&fieldLabel})addAndMakeVisible(c);
        fields.setName("Custom-Feld");fields.setComponentID("custom-fields");favorites.setComponentID("custom-favorites");recent.setComponentID("custom-recent");
        fieldName.setComponentID("custom-field-name");pointName.setComponentID("custom-point-name");canvas.setComponentID("custom-canvas");
        newField.setButtonText("NEUES FELD");newField.setComponentID("custom-new-field");removeField.setButtonText("FELD ENTFERNEN");save.setButtonText("SPEICHERN");load.setButtonText("LADEN");close.setButtonText("ZURUECK");
        forget.setButtonText("VERGESSEN");forget.setTooltip("Aus der Merkliste entfernen. Bereits im Feld platzierte Punkte behalten ihr Material.");
        add.setButtonText("HINZUFUEGEN");add.setComponentID("custom-add");remove.setButtonText("PUNKT ENTFERNEN");remove.setComponentID("custom-remove-point");distribute.setButtonText("AUTOMATISCH VERTEILEN");distribute.setComponentID("custom-distribute");
        rememberRecent.setButtonText("AUSWAHL MERKEN");rememberRecent.setComponentID("custom-remember-recent");preserve.setButtonText("Manuelle Punkte bewahren");preserve.setToggleState(true,juce::dontSendNotification);pinned.setButtonText("Manuell platziert");
        for(auto* l:{&favoritesLabel,&recentLabel,&pointLabel,&fieldLabel})l->setFont(juce::FontOptions(13));
        favoritesLabel.setText("GEMERKTE SPIELARTEN",juce::dontSendNotification);recentLabel.setText("ZULETZT GEHOERT",juce::dontSendNotification);pointLabel.setText("AUSGEWAEHLTER PUNKT",juce::dontSendNotification);fieldLabel.setText("CUSTOM STYLE BUILDER",juce::dontSendNotification);
        fields.onChange=[this]{auto l=processor.customLibrary();if(fields.getSelectedId()>0){l.active=fields.getSelectedId()-1;commit(std::move(l));canvas.selected=-1;}};
        fieldName.onReturnKey=[this]{renameField();};fieldName.onFocusLost=[this]{renameField();};
        newField.onClick=[this]{auto l=processor.customLibrary();l.active=static_cast<int>(l.fields.size());l.fields.push_back({"Mein Feld "+juce::String(l.active+1),{}});commit(std::move(l));canvas.selected=-1;};
        removeField.onClick=[this]{auto l=processor.customLibrary();l.fields.erase(l.fields.begin()+l.active);if(l.fields.empty())l.fields.push_back({});l.active=std::min(l.active,static_cast<int>(l.fields.size())-1);commit(std::move(l));canvas.selected=-1;};
        close.onClick=[this]{if(onClose)onClose();};save.onClick=[this]{chooseFile(false);};load.onClick=[this]{chooseFile(true);};
        add.onClick=[this]{auto l=processor.customLibrary();const int i=favorites.getSelectedId()-1;if(i<0||i>=static_cast<int>(l.favorites.size()))return;const auto& f=l.favorites[i];
            const auto s=processor.currentSettings();l.fields[l.active].points.push_back({f.name,s.x,s.y,false,f.material});canvas.selected=static_cast<int>(l.fields[l.active].points.size())-1;commit(std::move(l));};
        recent.onChange=[this]{const int i=recent.getSelectedId()-1;if(i>=0&&i<displayedRecent.count)selectedRecent=displayedRecent.ideas[i];};
        forget.onClick=[this]{auto l=processor.customLibrary();const int i=favorites.getSelectedId()-1;if(i>=0&&i<static_cast<int>(l.favorites.size())){l.favorites.erase(l.favorites.begin()+i);commit(std::move(l));}};
        rememberRecent.onClick=[this]{if(processor.rememberMaterial(selectedRecent.valid()?selectedRecent:displayedRecent.ideas[0])){refresh();show("Spielart gemerkt");}else show("Noch kein geeignetes gehoertes Material");};
        canvas.onSelect=[this](int i){selectPoint(i);};canvas.onMove=[this](int i,float x,float y){auto l=processor.customLibrary();auto& points=l.fields[l.active].points;if(i>=0&&i<static_cast<int>(points.size())){points[i].x=x;points[i].y=y;points[i].manual=true;commit(std::move(l));}};
        pointName.onReturnKey=[this]{renamePoint();};pointName.onFocusLost=[this]{renamePoint();};
        remove.onClick=[this]{auto l=processor.customLibrary();auto& points=l.fields[l.active].points;if(canvas.selected>=0&&canvas.selected<static_cast<int>(points.size())){points.erase(points.begin()+canvas.selected);canvas.selected=-1;commit(std::move(l));}};
        pinned.onClick=[this]{auto l=processor.customLibrary();auto& points=l.fields[l.active].points;if(canvas.selected>=0&&canvas.selected<static_cast<int>(points.size())){points[canvas.selected].manual=pinned.getToggleState();commit(std::move(l));}};
        distribute.onClick=[this]{auto l=processor.customLibrary();stromscore::customstyle::distribute(l.fields[l.active],preserve.getToggleState());commit(std::move(l));};
        refresh();startTimerHz(2);
    }
    std::function<void()> onClose;
    void refresh(){
        const auto l=processor.customLibrary();const int favorite=favorites.getSelectedId();refreshing=true;
        fields.clear(juce::dontSendNotification);for(size_t i=0;i<l.fields.size();++i)fields.addItem(l.fields[i].name,static_cast<int>(i)+1);fields.setSelectedId(l.active+1,juce::dontSendNotification);
        if(!fieldName.hasKeyboardFocus(true))fieldName.setText(l.fields[l.active].name,false);
        favorites.clear(juce::dontSendNotification);for(size_t i=0;i<l.favorites.size();++i)favorites.addItem(l.favorites[i].name,static_cast<int>(i)+1);favorites.setSelectedId(favorite>0?favorite:1,juce::dontSendNotification);
        recent.clear(juce::dontSendNotification);const auto h=processor.recentIdeas();displayedRecent=h;for(int i=0;i<h.count;++i)recent.addItem(stromscore::customstyle::materialName(h.ideas[i]),i+1);int selectedRecentIndex=0;for(int i=0;i<h.count;++i)if(h.ideas[i].id==selectedRecent.id)selectedRecentIndex=i+1;if(!selectedRecent.valid()&&h.count){selectedRecent=h.ideas[0];selectedRecentIndex=1;}recent.setSelectedId(selectedRecentIndex,juce::dontSendNotification);
        canvas.field=l.fields[l.active];if(canvas.selected>=static_cast<int>(canvas.field.points.size()))canvas.selected=-1;selectPoint(canvas.selected);refreshing=false;canvas.repaint();revision=processor.customRevision.load();const auto error=processor.customError();if(error.isNotEmpty())show(error);
    }
    void setPalette(juce::Colour b,juce::Colour p,juce::Colour ln,juce::Colour a,juce::Colour t,juce::Colour d){
        bg=b;text=t;canvas.bg=p;canvas.line=ln;canvas.accent=a;canvas.text=t;
        for(auto* l:{&favoritesLabel,&recentLabel,&pointLabel,&fieldLabel,&status})l->setColour(juce::Label::textColourId,t);
        for(auto* e:{&fieldName,&pointName}){e->setColour(juce::TextEditor::backgroundColourId,p);e->setColour(juce::TextEditor::textColourId,t);e->setColour(juce::TextEditor::outlineColourId,ln);e->applyColourToAllText(t,true);}
        preserve.setColour(juce::ToggleButton::textColourId,t);pinned.setColour(juce::ToggleButton::textColourId,t);
        repaint();
    }
    void paint(juce::Graphics& g)override{g.fillAll(bg);g.setColour(text.withAlpha(.7f));g.setFont(juce::FontOptions(13));
        g.drawFittedText("XY = Bedienadresse, nicht Klangveraenderung. Ganze Spielarten wechseln an musikalischen Grenzen.\nUNRUHE und DICHTE bleiben live. HARMONIE HALTEN haelt im CUSTOM-Feld die aktuelle Spielart.\nLeeres Feld: keine automatische Musik. Manuelle Spielweisen und Instrumentengrenzen gelten weiterhin.",20,getHeight()-76,getWidth()-40,60,juce::Justification::topLeft,3);}
    void resized()override{
        fieldLabel.setBounds(20,6,240,22);fields.setBounds(20,32,220,26);fieldName.setBounds(250,32,280,26);
        newField.setBounds(540,32,116,26);removeField.setBounds(664,32,146,26);save.setBounds(820,32,106,26);load.setBounds(934,32,90,26);close.setBounds(getWidth()-140,32,120,26);
        const int square=std::min(430,getHeight()-154);canvas.setBounds(350,78,square,square);
        favoritesLabel.setBounds(20,92,310,22);favorites.setBounds(20,120,310,28);add.setBounds(20,158,176,28);forget.setBounds(204,158,126,28);
        recentLabel.setBounds(20,220,310,22);recent.setBounds(20,248,310,28);rememberRecent.setBounds(20,286,180,28);
        status.setBounds(20,340,310,110);const int x=800;pointLabel.setBounds(x,92,370,22);pointName.setBounds(x,122,370,28);
        pinned.setBounds(x,160,360,26);remove.setBounds(x,204,190,28);preserve.setBounds(x,290,370,26);distribute.setBounds(x,330,240,28);
    }
private:
    StromscoreProcessor& processor;CustomFieldCanvas canvas;juce::ComboBox fields,favorites,recent;juce::TextEditor fieldName,pointName;
    juce::TextButton newField,removeField,save,load,close,add,forget,rememberRecent,remove,distribute;juce::ToggleButton preserve,pinned;
    juce::Label status,favoritesLabel,recentLabel,pointLabel,fieldLabel;juce::Colour bg,text;uint64_t revision=0;bool refreshing=false;
    stromscore::composition::CustomHistory displayedRecent;stromscore::composition::CustomIdentity selectedRecent;
    std::unique_ptr<juce::FileChooser> chooser;
    void show(const juce::String& s){status.setText(s,juce::dontSendNotification);}
    void commit(stromscore::customstyle::Library l){juce::String error;if(!processor.replaceCustomLibrary(std::move(l),error))show(error);else show("Feld gespeichert · CUSTOM in der Stilauswahl spielen");refresh();}
    void renameField(){if(refreshing)return;auto l=processor.customLibrary();const auto name=fieldName.getText().trim();if(name.isNotEmpty()&&l.fields[l.active].name!=name){l.fields[l.active].name=name;commit(std::move(l));}}
    void renamePoint(){if(refreshing)return;auto l=processor.customLibrary();auto& points=l.fields[l.active].points;const int i=canvas.selected;const auto name=pointName.getText().trim();if(i>=0&&i<static_cast<int>(points.size())&&name.isNotEmpty()&&points[i].name!=name){points[i].name=name;commit(std::move(l));}}
    void selectPoint(int i){const bool valid=i>=0&&i<static_cast<int>(canvas.field.points.size());pointName.setEnabled(valid);remove.setEnabled(valid);pinned.setEnabled(valid);
        if(valid){if(!pointName.hasKeyboardFocus(true))pointName.setText(canvas.field.points[i].name,false);pinned.setToggleState(canvas.field.points[i].manual,juce::dontSendNotification);}else if(!pointName.hasKeyboardFocus(true))pointName.clear();}
    void timerCallback()override{if(isShowing()&&!fieldName.hasKeyboardFocus(true)&&!pointName.hasKeyboardFocus(true)&&!recent.isPopupActive()&&!favorites.isPopupActive()&&!fields.isPopupActive())refresh();}
    void chooseFile(bool loading){chooser=std::make_unique<juce::FileChooser>(loading?"Custom-Feld laden":"Custom-Feld speichern",juce::File{},"*.stromscore-field");
        chooser->launchAsync(juce::FileBrowserComponent::canSelectFiles|(loading?juce::FileBrowserComponent::openMode:juce::FileBrowserComponent::saveMode|juce::FileBrowserComponent::warnAboutOverwriting),
            [safe=juce::Component::SafePointer<CustomStyleEditor>(this),loading](const juce::FileChooser& c){if(!safe)return;auto file=c.getResult();if(file==juce::File{})return;if(!loading)file=file.withFileExtension("stromscore-field");juce::String error;
                const bool ok=loading?safe->processor.loadCustomField(file,error):safe->processor.saveCustomField(file,error);safe->show(ok?(loading?"Feld geladen":"Feld gespeichert"):error);safe->refresh();});}
};
