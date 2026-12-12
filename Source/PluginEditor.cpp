#include "PluginEditor.h"
#include <BinaryData.h>
#include "CaptureMidiFile.h"

struct StromscoreEditor::MidiExportJob : juce::Thread,private juce::Timer {
    struct Window : juce::DialogWindow {
        std::function<void()> cancel;
        Window():DialogWindow("MIDI-Export",juce::Colours::darkgrey,true){setUsingNativeTitleBar(true);}
        void closeButtonPressed()override{if(cancel)cancel();}
    };
    struct Panel : juce::Component {
        juce::ProgressBar bar;juce::TextButton cancel{"Abbrechen"};
        Panel(double& value):bar(value){addAndMakeVisible(bar);addAndMakeVisible(cancel);setSize(320,80);}
        void resized()override{bar.setBounds(12,10,getWidth()-24,24);cancel.setBounds(100,43,120,26);}
    };
    StromscoreProcessor::MidiExportSnapshot snapshot;
    int bars;
    uint64_t generation=0;
    std::shared_ptr<const stromscore::capture::Buffer> take;
    juce::Component::SafePointer<MidiDragBox> destination;
    juce::File file;
    std::atomic<double> progress{0};double displayProgress=0;
    std::unique_ptr<Window> window;
    MidiExportJob(StromscoreProcessor::MidiExportSnapshot s,int n,MidiDragBox& d)
      :Thread("MIDI-Export"),snapshot(std::move(s)),bars(n),generation(d.generation),destination(&d){}
    MidiExportJob(std::shared_ptr<const stromscore::capture::Buffer> t,MidiDragBox& d)
      :Thread("MIDI-Mitschnitt"),bars(0),generation(d.generation),take(std::move(t)),destination(&d){}
    ~MidiExportJob()override{signalThreadShouldExit();stopThread(-1);stopTimer();}
    void launchThread(){
        window=std::make_unique<Window>();if(destination)window->setLookAndFeel(&destination->getLookAndFeel());auto panel=std::make_unique<Panel>(displayProgress);
        panel->cancel.onClick=[this]{signalThreadShouldExit();};window->cancel=[this]{signalThreadShouldExit();};
        window->setContentOwned(panel.release(),true);window->centreAroundComponent(destination.getComponent(),320,110);window->setVisible(true);
        startThread(juce::Thread::Priority::low);startTimerHz(20);
    }
    void run() override {
        auto status=[this](double p){progress.store(p);return !threadShouldExit();};
        try{file=take?stromscore::capture::write(*take,status):StromscoreProcessor::renderMidiSnapshot(snapshot,bars,status);}catch(const std::exception&){file=juce::File{};}
    }
    void timerCallback()override{
        displayProgress=progress.load();if(isThreadRunning())return;stopTimer();window.reset();
        if(threadShouldExit()){file.deleteFile();return;}
        if(!file.existsAsFile()){juce::AlertWindow::showMessageBoxAsync(juce::MessageBoxIconType::WarningIcon,"MIDI-Export",juce::String::fromUTF8("Die MIDI-Datei konnte nicht erstellt werden. Bitte freien Speicher und Schreibrechte prüfen. Der Mitschnitt bleibt erhalten."));return;}
        if(destination&&destination->generation==generation&&file.existsAsFile()){destination->readyFile=file;destination->label+=juce::String::fromUTF8(" ✓");destination->repaint();}
    }
};

namespace {
class RadioPanel final:public juce::Component {
 StromscoreProcessor& processor;juce::Slider controls[5];juce::Label labels[5],rare,frequent;juce::ToggleButton rotate;juce::TextButton action;std::function<void()> done;
public:
 RadioPanel(StromscoreProcessor& p,std::function<void()> close):processor(p),done(std::move(close)){
  const auto cfg=p.radio.config();const float values[]={cfg.speed,cfg.dwell,cfg.maxY,cfg.maxZ,cfg.styleFrequency};const char* names[]={"Geschwindigkeit","Verweildauer","Maximale Intensität","Maximale UNRUHE","Stilwechselhäufigkeit"};
  for(int n=0;n<5;++n){labels[n].setText(juce::String::fromUTF8(names[n]),juce::dontSendNotification);addAndMakeVisible(labels[n]);auto& c=controls[n];c.setRange(0,100,1);c.setSliderStyle(juce::Slider::LinearHorizontal);c.setTextBoxStyle(juce::Slider::TextBoxRight,false,60,24);c.setTextValueSuffix(" %");c.setValue(values[n]*100,juce::dontSendNotification);c.setComponentID("radio-control-"+juce::String(n));addAndMakeVisible(c);c.onValueChange=[this]{auto cfg=processor.radio.config();cfg.speed=float(controls[0].getValue()/100);cfg.dwell=float(controls[1].getValue()/100);cfg.maxY=float(controls[2].getValue()/100);cfg.maxZ=float(controls[3].getValue()/100);cfg.styleFrequency=float(controls[4].getValue()/100);processor.radio.configure(cfg);processor.updateHostDisplay(juce::AudioProcessorListener::ChangeDetails{}.withNonParameterStateChanged(true));};}
  rotate.setComponentID("radio-rotate");rotate.setButtonText(juce::String::fromUTF8("Automatische Stilwechsel erlauben"));rotate.setToggleState(cfg.rotate,juce::dontSendNotification);rotate.onClick=[this]{processor.radio.rotate=rotate.getToggleState();updateFrequencyEnabled();processor.updateHostDisplay(juce::AudioProcessorListener::ChangeDetails{}.withNonParameterStateChanged(true));};addAndMakeVisible(rotate);rare.setText("Selten",juce::dontSendNotification);frequent.setText(juce::String::fromUTF8("Häufig"),juce::dontSendNotification);frequent.setJustificationType(juce::Justification::centredRight);addAndMakeVisible(rare);addAndMakeVisible(frequent);updateFrequencyEnabled();
  action.setButtonText(p.radio.active.load()?"RADIO STOPPEN":"RADIO STARTEN");action.setComponentID("radio-action");action.onClick=[this]{if(processor.radio.active.load())processor.radio.stop();else{juce::String error;if(!processor.startRadio(error)){juce::AlertWindow::showMessageBoxAsync(juce::MessageBoxIconType::InfoIcon,"RADIO",error);return;}}if(done)done();};addAndMakeVisible(action);setSize(330,395);
 }
 void updateFrequencyEnabled(){const bool on=rotate.getToggleState();controls[4].setEnabled(on);controls[4].setAlpha(on?1.f:.35f);labels[4].setEnabled(on);rare.setEnabled(on);frequent.setEnabled(on);}
 void paint(juce::Graphics& g)override{if(rotate.findColour(juce::ToggleButton::textColourId)!=getLookAndFeel().findColour(juce::PopupMenu::textColourId))lookAndFeelChanged();g.fillAll(getLookAndFeel().findColour(juce::PopupMenu::backgroundColourId));}
 void lookAndFeelChanged()override{const auto text=getLookAndFeel().findColour(juce::PopupMenu::textColourId);rotate.setColour(juce::ToggleButton::textColourId,text);rotate.setColour(juce::ToggleButton::tickColourId,text);rotate.setColour(juce::ToggleButton::tickDisabledColourId,text.withAlpha(.6f));}
 void resized()override{for(int i=0;i<4;++i){labels[i].setBounds(10,8+i*55,310,22);controls[i].setBounds(10,30+i*55,310,26);}rotate.setBounds(10,232,310,26);labels[4].setBounds(10,263,310,22);controls[4].setBounds(10,285,310,26);rare.setBounds(10,310,90,20);frequent.setBounds(230,310,90,20);action.setBounds(55,356,220,28);}
};
}

namespace
{
juce::String u8 (const char* s) { return juce::String (juce::CharPointer_UTF8 (s)); }

const char* kLayerTitle[stromscore::kNumLayers] = { "FLÄCHE", "BASS", "ARP", "AKZENTE", "GEGENSTIMME", "MELODIE" };
const char* kLayerTip[stromscore::kNumLayers] = {
    "Fläche: Akkorde, gehalten oder als kurze Schläge, Puls, Staccato und Gated. Gehaltene Akkorde gehen auf den Kanal für lang, alle kurzen Muster auf den für kurz. Stellst du beide auf denselben Kanal, spielt alles auf einem Instrument.",
    "Bass: Grundton der Akkorde in verschiedenen Mustern. Gehalten, Halbe und Orgelpunkt gehen auf den Kanal für lang, alle anderen Muster auf den für kurz. Stellst du beide auf denselben Kanal, spielt alles auf einem Instrument.",
    "Arp: gebrochene Akkorde und Figuren, auch als Ostinato.",
    "Akzent: gelegentliche kurze Einwürfe, nie ein stehender Ton. Der Tupfer spielt einzelne hohe Töne auf Zwischenzeiten, etwa für Celesta, Glocken oder Pizzicato. Der Stich ist ein einzelner kurzer Schlag an Akkordwechseln und am Ende der Phrase: fest auf einer Taste, etwa für eine Pauke oder große Trommel, oder auf dem Grundton des Akkords, etwa für Klavier oder einen Synth-Stab. Bei wenig Intensität spielt nur der Tupfer, mit mehr kommt der Stich dazu und antwortet. Bei Unruhe kommt ein fremder, reibender Ton in der Mitte des Akkords hinzu.",
    "Gegenstimme: eine begleitende melodische Linie, in mittlerer Lage. Sie geht schrittweise von Akkord zu Akkord, bewegter mit mehr Intensität, bei Unruhe mit Vorhalten. Gedacht für Horn, Cello, Oboe oder ein Lead-Instrument.",
    "Optionale Vordergrundmelodie. Standardmaessig aus; Dialog pausiert beim Fuehren." };
}

// ---------------------------------------------------------------- Stimmungsfeld

static juce::Point<float> routeScreen(const MoodPad& pad, stromscore::DrivePoint p)
{
    auto a=pad.getLocalBounds().toFloat().reduced(10.f);
    return {a.getX()+p.x*a.getWidth(),a.getBottom()-p.y*a.getHeight()};
}
static juce::Point<float> routeHandle(const MoodPad& pad,int i)
{
    auto a=stromscore::DrivePoint{pad.x,pad.y},b=stromscore::DrivePoint{pad.bx,pad.by};
    auto c=routeScreen(pad,pad.route.control(i,a,b));
    auto visible=[&pad](juce::Point<float> p){p.x=juce::jlimit(4.f,std::max(4.f,(float)pad.getWidth()-4),p.x);p.y=juce::jlimit(4.f,std::max(4.f,(float)pad.getHeight()-4),p.y);return p;};
    if(pad.selectedBend==i)return visible(c+pad.handleDragOffset);
    float distance=10000.f;
    for(int k=0;k<=32;++k)distance=std::min(distance,c.getDistanceFrom(routeScreen(pad,pad.route.segment(i,k/32.f,a,b))));
    if(distance<10.f){auto p=routeScreen(pad,pad.route.anchor(i,a,b)),q=routeScreen(pad,pad.route.anchor(i+1,a,b));auto v=q-p;if(v.getDistanceFromOrigin()<1.f)v={1.f,0.f};float len=std::max(1.f,v.getDistanceFromOrigin());auto offset=juce::Point<float>(-v.y/len*16.f,v.x/len*16.f);if(!pad.getLocalBounds().toFloat().contains(c+offset))offset=-offset;c+=offset;}
    return visible(c);
}
bool MoodPad::routeMouseDown(const juce::MouseEvent& e)
{
    altHeld=true;
    if(!routeEditable || (mayEditRoute&&!mayEditRoute()) || !(showB||targetPending))return true;
    for(int i=0;i<route.count;++i)if(e.position.getDistanceFrom(routeScreen(*this,route.points[(size_t)i]))<10.f)
    {
        if(e.mods.isRightButtonDown())
        {
            juce::PopupMenu menu;menu.addItem(1,u8("Wegpunkt entfernen"));
            menu.showMenuAsync(juce::PopupMenu::Options().withTargetComponent(this),[safe=juce::Component::SafePointer<MoodPad>(this),i](int result){
                if(!safe || result!=1 || !safe->routeEditable)return;
                auto& p=*safe;if(i<0||i>=p.route.count||(p.mayEditRoute&&!p.mayEditRoute()))return;for(int j=i;j<p.route.count-1;++j)p.route.points[(size_t)j]=p.route.points[(size_t)j+1];
                for(int j=i+1;j<p.route.count;++j)p.route.bends[(size_t)j]=p.route.bends[(size_t)j+1];
                p.route.bends[(size_t)i]={};--p.route.count;if(p.onRoute)p.onRoute(p.route);p.repaint();});
        }
        else{routeDrag=i;bendDrag=false;routeMouseDrag(e);}return true;
    }
    if(e.mods.isRightButtonDown())return true;
    stromscore::DrivePoint a{x,y},b{bx,by};
    for(int i=0;i<=route.count;++i)if(e.position.getDistanceFrom(routeHandle(*this,i))<8.f)
    {routeDrag=i;bendDrag=true;routeDown=e.position;controlDown=route.control(i,a,b);handleDragOffset=routeHandle(*this,i)-routeScreen(*this,controlDown);selectedBend=i;return true;}
    int seg=-1;float best=8.f,tBest=0;
    for(int i=0;i<=route.count;++i)for(int k=1;k<64;++k){float t=k/64.f;float d=e.position.getDistanceFrom(routeScreen(*this,route.segment(i,t,a,b)));if(d<best){best=d;seg=i;tBest=t;}}
    if(seg<0 || route.count>=4)return true;
    auto p=route.anchor(seg,a,b),q=route.anchor(seg+1,a,b),c=route.control(seg,a,b),n=route.segment(seg,tBest,a,b);
    for(int j=route.count;j>seg;--j)route.points[(size_t)j]=route.points[(size_t)j-1];
    for(int j=route.count+1;j>seg+1;--j)route.bends[(size_t)j]=route.bends[(size_t)j-1];
    route.points[(size_t)seg]=n;
    route.bends[(size_t)seg]={p.x+(c.x-p.x)*tBest-(p.x+n.x)*.5f,p.y+(c.y-p.y)*tBest-(p.y+n.y)*.5f};
    route.bends[(size_t)seg+1]={c.x+(q.x-c.x)*tBest-(n.x+q.x)*.5f,c.y+(q.y-c.y)*tBest-(n.y+q.y)*.5f};
    ++route.count;if(onRoute)onRoute(route);repaint();return true;
}
void MoodPad::routeMouseDrag(const juce::MouseEvent& e)
{
    if(!routeEditable || (mayEditRoute&&!mayEditRoute()))return;
    auto a=area();
    if(bendDrag){auto p=route.anchor(routeDrag,{x,y},{bx,by}),q=route.anchor(routeDrag+1,{x,y},{bx,by});
        route.bends[(size_t)routeDrag]={juce::jlimit(0.f,1.f,controlDown.x+(e.position.x-routeDown.x)/a.getWidth())-(p.x+q.x)*.5f,juce::jlimit(0.f,1.f,controlDown.y-(e.position.y-routeDown.y)/a.getHeight())-(p.y+q.y)*.5f};}
    else route.points[(size_t)routeDrag]={juce::jlimit(0.f,1.f,(e.position.x-a.getX())/a.getWidth()),juce::jlimit(0.f,1.f,(a.getBottom()-e.position.y)/a.getHeight())};
    if(onRoute)onRoute(route);repaint();
}

void MoodPad::paint (juce::Graphics& g)
{
    auto r = getLocalBounds().toFloat();
    g.setColour (panel);
    g.fillRoundedRectangle (r, 8.0f);

    const auto a = r.reduced (10.0f);
    g.setColour (line);
    g.drawRoundedRectangle (r.reduced (0.5f), 8.0f, 1.0f);

    g.setColour (line.withAlpha (0.6f));
    for (int i = 1; i < 4; ++i)
    {
        g.fillRect (a.getX() + a.getWidth() * (float) i / 4.0f - 0.5f, a.getY(), 1.0f, a.getHeight());
        g.fillRect (a.getX(), a.getY() + a.getHeight() * (float) i / 4.0f - 0.5f, a.getWidth(), 1.0f);
    }

    if(customField){
        auto screen=[&](juce::Point<float> p){return juce::Point<float>{a.getX()+a.getWidth()*p.x,a.getBottom()-a.getHeight()*p.y};};
        for(int i=0;i<static_cast<int>(customPoints.points.size());++i){juce::Path path;const auto polygon=stromscore::customstyle::region(customPoints,i);
            for(size_t n=0;n<polygon.size();++n){auto p=screen(polygon[n]);if(n==0)path.startNewSubPath(p);else path.lineTo(p);}path.closeSubPath();g.setColour(line);g.strokePath(path,juce::PathStrokeType(1));
            const auto& point=customPoints.points[i];auto p=screen({point.x,point.y});g.setColour(text);g.fillEllipse(p.x-3,p.y-3,6,6);g.setFont(juce::FontOptions(10));g.drawFittedText(point.name,juce::Rectangle<int>(juce::roundToInt(p.x)-48,juce::jlimit(10,getHeight()-30,juce::roundToInt(p.y)+5),96,24),juce::Justification::centredTop,2);}
    }
    // Ecken: die vier Grundstimmungen
    g.setColour (dim);
    g.setFont (juce::FontOptions (11.0f));
    const int pad = 6;
    const auto ai = a.toNearestInt().reduced (pad);
    if(!customField){g.drawText (u8 ("Angst"), ai, juce::Justification::topLeft);
    g.drawText (u8 ("Triumph"), ai, juce::Justification::topRight);
    g.drawText (u8 ("Lauern"), ai, juce::Justification::bottomLeft);
    g.drawText (u8 ("Ruhe"), ai, juce::Justification::centredBottom);
    g.drawText (u8 ("Wärme"), ai, juce::Justification::bottomRight);}

    auto toScreen = [&a] (float fx, float fy) { return juce::Point<float> (a.getX() + fx * a.getWidth(), a.getBottom() - fy * a.getHeight()); };

    const auto pa = toScreen (x, y);
    const float px = pa.x, py = pa.y;
    // Fahrt: gestrichelter Weg von A nach B, B als Ring (auch schon, wenn das Ziel nur gesetzt ist)
    if (showB || targetPending)
    {
        const auto pb = toScreen (bx, by);
        juce::Path path, dashed;
        path.startNewSubPath (px, py);
        for(int i=0;i<=route.count;++i){auto c=toScreen(route.control(i,{x,y},{bx,by}).x,route.control(i,{x,y},{bx,by}).y);auto q=route.anchor(i+1,{x,y},{bx,by});path.quadraticTo(c,toScreen(q.x,q.y));}
        const float dashes[] = { 4.0f, 4.0f };
        juce::PathStrokeType (1.3f).createDashedStroke (dashed, path, dashes, 2);
        g.setColour (accent.withAlpha (0.65f));
        g.fillPath (dashed);
        for(int i=0;i<route.count;++i){auto p=routeScreen(*this,route.points[(size_t)i]);g.setColour(accent);g.fillEllipse(p.x-7,p.y-7,14,14);g.setColour(panel);g.drawText(juce::String(i+1),juce::Rectangle<float>(p.x-7,p.y-7,14,14),juce::Justification::centred);}
        if(altHeld && routeEditable)for(int i=0;i<=route.count;++i){auto h=routeHandle(*this,i);auto mouse=getMouseXYRelative().toFloat();float near=h.getDistanceFrom(mouse);for(int k=0;k<=16;++k)near=std::min(near,routeScreen(*this,route.segment(i,k/16.f,{x,y},{bx,by})).getDistanceFrom(mouse));if(near<32.f){g.setColour(h.getDistanceFrom(mouse)<8.f?accent:text);g.drawRect(juce::Rectangle<float>(h.x-4,h.y-4,8,8),1.5f);}}

        g.setColour (panel);
        g.fillEllipse (pb.x - 8.0f, pb.y - 8.0f, 16.0f, 16.0f);
        g.setColour (accent);
        g.drawEllipse (pb.x - 8.0f, pb.y - 8.0f, 16.0f, 16.0f, 2.0f);
        g.setFont (juce::FontOptions (10.5f, juce::Font::bold));
        g.drawText ("B", juce::Rectangle<float> (pb.x - 8.0f, pb.y - 8.0f, 16.0f, 16.0f), juce::Justification::centred);
    }

    // Die Unruhe zappelt dort, wo die Musik gerade ist: waehrend einer Fahrt am klingenden Punkt, sonst an A
    const auto live = showNow ? toScreen (nowX, nowY) : pa;
    const float radius = 9.0f + z * 24.0f;
    const bool riss = z >= stromscore::kRissStart;
    const float amp = z * 0.22f + (riss ? 0.12f * (z - stromscore::kRissStart) / (1.0f - stromscore::kRissStart) : 0.0f);
    const float phase = (float) (juce::Time::getMillisecondCounter() % 100000) * 0.004f * (0.3f + z) * (riss ? 1.8f : 1.0f);
    const auto ringColour = riss ? juce::Colour (0xffe04848) : accent;
    auto wobble = [&] (float rad, float am, float f1, float f2, float ph)
    {
        juce::Path ring;
        for (int i = 0; i <= 72; ++i)
        {
            const float t = juce::MathConstants<float>::twoPi * (float) i / 72.0f;
            const float rr = rad * (1.0f + am * std::sin (f1 * t + ph) + am * 0.5f * std::sin (f2 * t - 1.7f * ph));
            const juce::Point<float> p (live.x + rr * std::cos (t), live.y + rr * std::sin (t));
            if (i == 0) ring.startNewSubPath (p); else ring.lineTo (p);
        }
        ring.closeSubPath();
        return ring;
    };
    const auto ring = wobble (radius, amp, 7.0f, 13.0f, phase);
    g.setColour (ringColour.withAlpha (0.12f + 0.18f * z));
    g.fillPath (ring);
    g.setColour (ringColour.withAlpha (0.85f));
    g.strokePath (ring, juce::PathStrokeType (1.5f));
    // Punkt A
    g.setColour (accent);
    g.fillEllipse (px - 6.0f, py - 6.0f, 12.0f, 12.0f);
    if (showB || targetPending)   // mit Fahrt oder gesetztem Ziel ist der Punkt A beschriftet
    {
        g.setColour (juce::Colours::black);
        g.setFont (juce::FontOptions (9.5f, juce::Font::bold));
        g.drawText ("A", juce::Rectangle<float> (px - 6.0f, py - 6.0f, 12.0f, 12.0f), juce::Justification::centred);
    }
    // Wo die Musik gerade ist (waehrend einer Fahrt)
    if (showNow)
    {
        g.setColour (text);
        g.fillEllipse (live.x - 4.5f, live.y - 4.5f, 9.0f, 9.0f);
        g.setColour (panel);
        g.drawEllipse (live.x - 4.5f, live.y - 4.5f, 9.0f, 9.0f, 1.5f);
    }

    if ((showB || targetPending) && pa.getDistanceFrom (toScreen (bx, by)) <= 14.0f)
    {
        const juce::Rectangle<float> badge (px - 15.0f, py - 9.0f, 30.0f, 18.0f);
        g.setColour (accent); g.fillRoundedRectangle (badge, 5.0f);
        g.setColour (juce::Colours::black); g.setFont (juce::FontOptions (11.0f, juce::Font::bold));
        g.drawText ("A/B", badge, juce::Justification::centred);
    }

    // Feld-Karte: beim Ueberfahren die naechstgelegenen Wendungen, klein und blass
    if (numHover > 0 && ! dragging)
    {
        g.setFont (juce::FontOptions (10.0f));
        for (int i = 0; i < numHover; ++i)
        {
            const float hx = a.getX() + hover[i].x * a.getWidth(), hy = a.getY() + (1.0f - hover[i].y) * a.getHeight();
            g.setColour (text.withAlpha (i == 0 ? 0.75f : 0.45f));
            g.fillEllipse (hx - 2.0f, hy - 2.0f, 4.0f, 4.0f);
            const float tw = 96.0f;
            const float tx = juce::jlimit (a.getX(), a.getRight() - tw, hx - tw * 0.5f);
            g.drawText (hover[i].name, juce::Rectangle<float> (tx, hy + 3.0f, tw, 12.0f), juce::Justification::centred);
        }
    }
}

// ---------------------------------------------------------------- Akkord-Anzeige

void ChordDisplay::paint (juce::Graphics& g)
{
    auto r = getLocalBounds().toFloat();
    g.setColour (panel);
    g.fillRoundedRectangle (r, 6.0f);
    g.setColour (line);
    g.drawRoundedRectangle (r.reduced (0.5f), 6.0f, 1.0f);

    const int w = getWidth();
    g.setColour (playing ? text : dim);
    g.setFont (juce::FontOptions (30.0f, juce::Font::bold));
    g.drawText (playing ? chord : u8 ("–"), 14, 8, w - 28, 38, juce::Justification::centredLeft);
    g.setColour (dim);
    g.setFont (juce::FontOptions (11.0f));
    g.drawText (meter, 14, 12, w - 28, 16, juce::Justification::centredRight);
    if (playing && nextChord.isNotEmpty())
    {
        g.setFont (juce::FontOptions (13.0f));
        g.drawText (u8 ("dann ") + nextChord, 14, 28, w - 28, 16, juce::Justification::centredRight);
        g.setColour (line);
        g.fillRoundedRectangle (14.0f, 46.0f, (float) w - 28.0f, 2.0f, 1.0f);
        g.setColour (accent.withAlpha (0.8f));
        g.fillRoundedRectangle (14.0f, 46.0f, ((float) w - 28.0f) * juce::jlimit (0.0f, 1.0f, progress), 2.0f, 1.0f);
    }
    g.setColour (accent);
    g.setFont (juce::FontOptions (13.0f, juce::Font::bold));
    g.drawText (playing ? (custom ? wendung : u8 ("Wendung: ") + wendung) : u8 ("Wiedergabe starten oder VORHÖREN einschalten"), 14, 52, w - 28, 18, juce::Justification::centredLeft);

    // Passende musikalische Nachbarn an dieser Stelle
    if (candidates.isNotEmpty())
    {
        g.setColour (dim);
        g.setFont (juce::FontOptions (11.0f));
        g.drawFittedText (u8 ("Hier: ") + candidates, 14, getHeight() - 80, w - 28, 16, juce::Justification::centredLeft, 1, 0.85f);
    }

    // Stimmung live: Faerbung, Intensitaet, Unruhe in Prozent; die Balken lassen sich ziehen
    {
        const char* names[3] = { "Färbung", "Intensität", "Unruhe" };
        for (int i = 0; i < 3; ++i)
        {
            const auto bar = this->bar (i);
            const float yy = bar.getY() - 5.0f;
            g.setColour (dim);
            g.setFont (juce::FontOptions (11.0f));
            g.drawText (u8 (names[i]), juce::Rectangle<float> (14.0f, yy, kBarLabelW, 16.0f), juce::Justification::centredLeft);
            const float v = juce::jlimit (0.0f, 1.0f, mood[i]);
            g.setColour (line);
            g.fillRoundedRectangle (bar, 3.0f);
            const auto filled = bar.withWidth (juce::jmax (6.0f, bar.getWidth() * v));
            g.setColour (accent);
            g.fillRoundedRectangle (filled, 3.0f);
            if (i == 2 && v > stromscore::kRissStart)   // ab 80 % reisst die Unruhe: dieser Teil des Balkens ist rot
            {
                juce::Graphics::ScopedSaveState save (g);
                g.reduceClipRegion (juce::Rectangle<float> (bar.getX() + bar.getWidth() * stromscore::kRissStart, bar.getY(), bar.getWidth(), bar.getHeight()).toNearestInt());
                g.setColour (juce::Colour (0xffe04848));
                g.fillRoundedRectangle (filled, 3.0f);
            }
            const juce::Point<float> knob (bar.getX() + bar.getWidth() * v, bar.getCentreY());
            g.setColour (accent);
            g.fillEllipse (juce::Rectangle<float> (11.0f, 11.0f).withCentre (knob));
            g.setColour (panel);
            g.drawEllipse (juce::Rectangle<float> (11.0f, 11.0f).withCentre (knob), 1.5f);
            g.setColour (text);
            g.drawText (juce::String (juce::roundToInt (i==2&&customUnrest?stromscore::customUnrestDisplay(v):v * 100.0f)) + " %", juce::Rectangle<float> ((float) w - 14.0f - kBarValueW, yy, kBarValueW, 16.0f),
                        juce::Justification::centredRight);
        }
    }

    // Akkorde der Wendung als Chips
    if (playing && numChips > 0)
    {
        const float gap = 6.0f;
        const int columns=std::max(4,(numChips+1)/2);
        const float cw = ((float) w - 28.0f - gap * float(columns-1)) / float(columns);
        for (int i = 0; i < numChips; ++i)
        {
            const juce::Rectangle<float> c (14.0f + (float) (i % columns) * (cw + gap), 76.0f + (float) (i / columns) * 28.0f, cw, 24.0f);
            const bool on = i == current;
            g.setColour (on ? accent : line);
            if (on) g.fillRoundedRectangle (c, 5.0f); else g.drawRoundedRectangle (c.reduced (0.5f), 5.0f, 1.0f);
            g.setColour (on ? juce::Colours::black : text);
            g.setFont (juce::FontOptions (12.0f, juce::Font::bold));
            g.drawFittedText (chips[i], c.toNearestInt().reduced (2, 0), juce::Justification::centred, 1, 0.8f);
        }
    }
}

// ---------------------------------------------------------------- Ebene

void LayerView::paint (juce::Graphics& g)
{
    auto r = getLocalBounds().toFloat();
    g.setColour (panel);
    g.fillRoundedRectangle (r, 8.0f);
    g.setColour (line);
    g.drawRoundedRectangle (r.reduced (0.5f), 8.0f, 1.0f);

    g.setColour (active ? accent : dim);
    g.setFont (juce::FontOptions (12.0f, juce::Font::bold));
    g.drawFittedText (title, 12, 8, (int) r.getWidth() - 100, 16, juce::Justification::centredLeft, 1, 0.75f);

    // Lampe(n) rechts neben Solo: ein Punkt je Ausgang
    for (int i = 0; i < numLamps; ++i)
    {
        const float d = numLamps == 1 ? 12.0f : 9.0f;
        const juce::Rectangle<float> lamp (numLamps == 1 ? r.getWidth() - 26.0f : r.getWidth() - 31.0f + (float) i * 11.0f, 16.0f - d * 0.5f, d, d);
        g.setColour (line);
        g.fillEllipse (lamp);
        if (activity[i] > 0.02f)
        {
            g.setColour (accent.withAlpha (juce::jlimit (0.0f, 1.0f, activity[i])));
            g.fillEllipse (lamp);
        }
    }

    g.setColour (active ? text : dim);
    g.setFont (juce::FontOptions (11.5f));
    for (int i = 0; i < 4; ++i)
        if (rowLabel[i].isNotEmpty())
            g.drawFittedText (rowLabel[i], 12, 34 + i * 28, kLabelW, 24, juce::Justification::centredLeft, 1, 0.8f);
}

// ---------------------------------------------------------------- Tonumfang

RangePanel::RangePanel (StromscoreProcessor& p, int rangeIndex, juce::Colour panel, juce::Colour accent, juce::Colour text, juce::Colour dim)
    : processor (p), layer (rangeIndex), panelColour (panel), accentColour (accent), textColour (text), dimColour (dim)
{
    const juce::String n (layer + 1);
    onButton.setClickingTogglesState (true);
    onButton.setButtonText (u8 ("Tonumfang begrenzen"));
    onButton.setTooltip (u8 ("Aus: die Ebene spielt in jeder Lage (für Synths). Ein: alle Töne bleiben im eingestellten Bereich."));
    onAttachment = std::make_unique<juce::AudioProcessorValueTreeState::ButtonAttachment> (processor.apvts, "umfang" + n, onButton);
    addAndMakeVisible (onButton);

    templateBox.setTextWhenNothingSelected (u8 ("Vorlage für ein Instrument …"));
    int id = 1;
    for (const auto& t : StromscoreProcessor::rangeTemplates())
        templateBox.addItem (juce::String (juce::CharPointer_UTF8 (t.name)) + "   " + StromscoreProcessor::noteName (t.lo) + u8 ("–") + StromscoreProcessor::noteName (t.hi), id++);
    templateBox.onChange = [this]
    {
        const int i = templateBox.getSelectedId() - 1;
        const auto& list = StromscoreProcessor::rangeTemplates();
        if (i >= 0 && i < (int) list.size()) applyRange (list[(size_t) i].lo, list[(size_t) i].hi);
    };
    templateBox.setTooltip (u8 ("Übliche Tonumfänge als Richtwert. Genauer: „Anlernen“ mit dem eigenen Patch."));
    addAndMakeVisible (templateBox);

    for (int note = 0; note < 128; ++note)
    {
        const auto label = StromscoreProcessor::noteName (note) + "  (" + juce::String (note) + ")";
        loBox.addItem (label, note + 1);
        hiBox.addItem (label, note + 1);
        toneBox.addItem (label, note + 1);
    }
    loAttachment = std::make_unique<juce::AudioProcessorValueTreeState::ComboBoxAttachment> (processor.apvts, "tief" + n, loBox);
    hiAttachment = std::make_unique<juce::AudioProcessorValueTreeState::ComboBoxAttachment> (processor.apvts, "hoch" + n, hiBox);
    loBox.setTooltip (u8 ("Tiefster Ton, den das Instrument spielen kann (mittleres C = C3)."));
    hiBox.setTooltip (u8 ("Höchster Ton, den das Instrument spielen kann (mittleres C = C3)."));
    addAndMakeVisible (loBox);
    addAndMakeVisible (hiBox);

    learnButton.setButtonText ("Anlernen");
    learnButton.setTooltip (u8 ("Danach die tiefste und die höchste spielbare Taste des Instruments auf dem Keyboard drücken (die Reihenfolge ist egal). Das Keyboard muss auf die Spur mit Stromscore geleitet sein. Mit „Keyboard durchleiten“ hörst du dabei dein Instrument."));
    learnButton.onClick = [this]
    {
        if (processor.learnLayer.load() == layer)
        {
            processor.learnLayer.store (-1);
            status = {};
        }
        else
        {
            processor.learnFirst.store (-1); processor.learnSecond.store (-1);
            processor.learnLayer.store (layer);
            status = u8 ("Tiefste und höchste spielbare Taste drücken …");
        }
        repaint();
    };
    addAndMakeVisible (learnButton);

    // Durchleiten: nur solange dieses Fenster offen ist
    thruButton.setClickingTogglesState (true);
    thruButton.setButtonText ("Keyboard durchleiten");
    thruButton.setToggleState (processor.thruWanted.load(), juce::dontSendNotification);
    thruButton.setTooltip (u8 ("Solange dieses Fenster offen ist, gehen die Tasten deines Keyboards auf den MIDI-Kanal dieser Ebene. So hörst du dein eigenes Instrument und findest den spielbaren Bereich oder die Taste des Samples. Beim Schließen des Fensters hört das Durchleiten auf, und alle gehaltenen Töne enden."));
    thruButton.onClick = [this] { processor.thruWanted.store (thruButton.getToggleState()); updateThru(); };
    addAndMakeVisible (thruButton);

    if (isStich())
    {
        modeFixed.setButtonText ("Fest");
        modeChord.setButtonText ("Akkord");
        modeFixed.setTooltip (u8 ("Fest: Der Stich spielt immer dieselbe Taste, unabhängig von Akkord, Oktave und Tonumfang. Für ein perkussives Sample, etwa Pauke oder große Trommel, das in deiner Library auf genau einer Taste liegt."));
        modeChord.setTooltip (u8 ("Akkord: Der Stich spielt den Grundton des aktuellen Akkords, ein einzelner Ton in tiefer Mittellage. Für Klavier, Synth-Stab oder Pizzicato-Bass."));
        for (auto* b : { &modeFixed, &modeChord }) { b->setRadioGroupId (91); addAndMakeVisible (b); }
        modeAttachment = std::make_unique<juce::ParameterAttachment> (*processor.apvts.getParameter ("stichModus"),
            [this] (float v)
            {
                const bool fixed = juce::roundToInt (v) == 0;
                modeFixed.setToggleState (fixed, juce::dontSendNotification);
                modeChord.setToggleState (! fixed, juce::dontSendNotification);
                updateMode (fixed);
            }, nullptr);
        modeFixed.onClick = [this] { modeAttachment->setValueAsCompleteGesture (0.0f); };
        modeChord.onClick = [this] { modeAttachment->setValueAsCompleteGesture (1.0f); };

        toneAttachment = std::make_unique<juce::AudioProcessorValueTreeState::ComboBoxAttachment> (processor.apvts, "stichTon", toneBox);
        toneBox.setTooltip (u8 ("Die Taste, auf der das Sample liegt (mittleres C = C3)."));
        addAndMakeVisible (toneBox);
        tonePlay.setButtonText (u8 ("Hören"));
        tonePlay.setTooltip (u8 ("Schlägt die Taste einmal auf dem Kanal des Stichs an."));
        tonePlay.onClick = [this]
        {
            processor.audition (juce::roundToInt (processor.apvts.getRawParameterValue ("stichTon")->load()), processor.channelMaskForRange (5));
        };
        addAndMakeVisible (tonePlay);
        toneLearn.setButtonText ("Taste anlernen");
        toneLearn.setTooltip (u8 ("Danach die Taste auf dem Keyboard drücken, auf der das Sample liegt. Mit „Keyboard durchleiten“ hörst du dabei dein Instrument und kannst erst suchen."));
        toneLearn.onClick = [this]
        {
            if (processor.learnTone.load()) { processor.learnTone.store (false); status = {}; }
            else
            {
                processor.learnToneNote.store (-1);
                processor.learnTone.store (true);
                status = u8 ("Die Taste des Samples drücken …");
            }
            repaint();
        };
        addAndMakeVisible (toneLearn);
        modeAttachment->sendInitialUpdate();
    }
    if (! isStich()) updateMode (false);
    updateThru();
    startTimerHz (15);
}

RangePanel::~RangePanel()
{
    if (processor.learnLayer.load() == layer) processor.learnLayer.store (-1);
    processor.learnTone.store (false);
    processor.thruMask.store (0);   // Fenster zu: Durchleiten aus, gehaltene Toene enden im naechsten Block
}

bool RangePanel::fixedMode() const
{
    return isStich() && shownFixed;   // der Wert kommt aus dem Klick selbst, nicht aus dem (noch alten) Parameter
}

void RangePanel::updateMode (bool fixed)
{
    shownFixed = isStich() && fixed;
    fixed = shownFixed;
    for (auto* c : std::initializer_list<juce::Component*> { &onButton, &templateBox, &loBox, &hiBox, &learnButton }) c->setVisible (! fixed);
    for (auto* c : std::initializer_list<juce::Component*> { &toneBox, &tonePlay, &toneLearn }) c->setVisible (fixed);
    if (! fixed && processor.learnTone.load()) { processor.learnTone.store (false); status = {}; }
    if (fixed && processor.learnLayer.load() == layer) { processor.learnLayer.store (-1); status = {}; }
    setSize (300, fixed ? 226 : 246 + offset());
    resized();
    repaint();
}

void RangePanel::updateThru()
{
    processor.thruMask.store (thruButton.getToggleState() ? processor.channelMaskForRange (layer) : 0);
}

void RangePanel::setParam (const juce::String& id, float v)
{
    if (auto* prm = processor.apvts.getParameter (id))
    {
        prm->beginChangeGesture();
        prm->setValueNotifyingHost (prm->convertTo0to1 (v));
        prm->endChangeGesture();
    }
}

void RangePanel::applyRange (int lo, int hi)
{
    const juce::String n (layer + 1);
    if (lo > hi) std::swap (lo, hi);
    setParam ("tief" + n, (float) lo);
    setParam ("hoch" + n, (float) hi);
    setParam ("umfang" + n, 1.0f);
    repaint();
}

void RangePanel::timerCallback()
{
    updateThru();   // falls der Kanal der Ebene inzwischen gewechselt hat
    if (isStich())
    {
        toneLearn.setToggleState (processor.learnTone.load(), juce::dontSendNotification);
        const int t = processor.learnToneNote.load();
        if (processor.learnTone.load() && t >= 0)
        {
            processor.learnTone.store (false);
            setParam ("stichTon", (float) t);
            status = u8 ("Angelernt: ") + StromscoreProcessor::noteName (t);
            repaint();
        }
    }
    if (processor.learnLayer.load() != layer) { learnButton.setToggleState (false, juce::dontSendNotification); return; }
    learnButton.setToggleState (true, juce::dontSendNotification);
    const int a = processor.learnFirst.load(), b = processor.learnSecond.load();
    if (a >= 0 && b >= 0)
    {
        processor.learnLayer.store (-1);
        applyRange (a, b);
        status = u8 ("Angelernt: ") + StromscoreProcessor::noteName (std::min (a, b)) + u8 (" bis ") + StromscoreProcessor::noteName (std::max (a, b));
        repaint();
    }
    else if (a >= 0)
    {
        const auto t = StromscoreProcessor::noteName (a) + u8 (" gemerkt, jetzt die zweite Taste …");
        if (status != t) { status = t; repaint(); }
    }
}

void RangePanel::paint (juce::Graphics& g)
{
    g.fillAll (panelColour);
    g.setColour (accentColour);
    g.setFont (juce::FontOptions (12.0f, juce::Font::bold));
    g.drawText ((isStich() ? u8 ("STICH · TON UND UMFANG") : u8 ("TONUMFANG · ") + StromscoreProcessor::rangeName (layer).toUpperCase()),
                10, 6, getWidth() - 20, 16, juce::Justification::centredLeft);
    g.setColour (dimColour);
    g.setFont (juce::FontOptions (11.0f));
    juce::String hint = status;
    int hintY = 0;
    if (fixedMode())
    {
        g.drawText (u8 ("Taste des Samples"), 10, 64, 200, 14, juce::Justification::centredLeft);
        if (hint.isEmpty()) hint = u8 ("Der Stich spielt immer diese Taste, unabhängig von Akkord, Oktave und Tonumfang.");
        hintY = 186;
    }
    else
    {
        const int o = offset();
        g.drawText (u8 ("Tiefster Ton"), 10, 88 + o, 120, 14, juce::Justification::centredLeft);
        g.drawText (u8 ("Höchster Ton"), 155, 88 + o, 120, 14, juce::Justification::centredLeft);
        const juce::String n (layer + 1);
        const int lo = juce::roundToInt (processor.apvts.getRawParameterValue ("tief" + n)->load());
        const int hi = juce::roundToInt (processor.apvts.getRawParameterValue ("hoch" + n)->load());
        if (hint.isEmpty())
            hint = std::abs (hi - lo) < 12 ? u8 ("Enger als eine Oktave: Töne, die nicht hineinpassen, werden durch Akkordtöne im Bereich ersetzt.")
                                           : u8 ("Töne außerhalb wandern um ganze Oktaven nach innen. Kein Ton fällt weg.");
        hintY = 204 + o;
    }
    g.setColour (status.isNotEmpty() ? accentColour : dimColour);
    g.drawFittedText (hint, 10, hintY, getWidth() - 20, 34, juce::Justification::topLeft, 2, 0.9f);
}

void RangePanel::resized()
{
    const int w = getWidth();
    if (isStich())
    {
        modeFixed.setBounds (10, 28, (w - 26) / 2, 24);
        modeChord.setBounds (16 + (w - 26) / 2, 28, w - 26 - (w - 26) / 2, 24);
    }
    if (fixedMode())
    {
        toneBox.setBounds (10, 82, w - 20 - 84, 26);
        tonePlay.setBounds (w - 10 - 78, 82, 78, 26);
        toneLearn.setBounds (10, 116, w - 20, 26);
        thruButton.setBounds (10, 150, w - 20, 26);
        return;
    }
    const int o = offset();
    onButton.setBounds (10, 28 + o, w - 20, 24);
    templateBox.setBounds (10, 58 + o, w - 20, 24);
    loBox.setBounds (10, 104 + o, 135, 24);
    hiBox.setBounds (155, 104 + o, w - 165, 24);
    learnButton.setBounds (10, 138 + o, w - 20, 26);
    thruButton.setBounds (10, 170 + o, w - 20, 26);
}

// ---------------------------------------------------------------- Eigene Akkordfolge

void SlotPanel::paint (juce::Graphics& g)
{
    auto r = getLocalBounds().toFloat();
    g.setColour (panel);
    g.fillRoundedRectangle (r, 8.0f);
    g.setColour (accent);
    g.drawRoundedRectangle (r.reduced (0.5f), 8.0f, 1.5f);

    g.setColour (accent);
    g.setFont (juce::FontOptions (13.0f, juce::Font::bold));
    g.drawText (u8 ("EIGENE AKKORDFOLGE"), 16, 12, 300, 18, juce::Justification::centredLeft);
    g.setColour (dim);
    g.setFont (juce::FontOptions (12.0f));
    g.drawText (u8 ("Bis zu acht Akkorde mit Grundton, Art und Länge. Plätze mit „–“ werden übersprungen, danach beginnt die Folge von vorn."),
                16, 32, getWidth() - 32, 18, juce::Justification::centredLeft);
    const int cw = (getWidth() - 32 - 7 * 8) / stromscore::kMaxChords;
    g.setFont (juce::FontOptions (11.0f, juce::Font::bold));
    for (int i = 0; i < stromscore::kMaxChords; ++i)
        g.drawText (juce::String (i + 1), 16 + i * (cw + 8), 66, cw, 16, juce::Justification::centred);
    g.setColour (text);
    g.setFont (juce::FontOptions (12.0f));
    g.drawText (totalText, 16, getHeight() - 42, getWidth() - 170, 28, juce::Justification::centredLeft);
}

// ---------------------------------------------------------------- Farben

StromscoreEditor::Theme StromscoreEditor::darkTheme()
{
    return { juce::Colour (0xff182326), juce::Colour (0xff233539), juce::Colour (0xfff5781a),
             juce::Colour (0xffe8ecec), juce::Colour (0xff8fa1a5), juce::Colour (0xff35494e), true };
}
StromscoreEditor::Theme StromscoreEditor::lightTheme()
{
    return { juce::Colour (0xffd5dbda), juce::Colour (0xffe8eae9), juce::Colour (0xfff5781a),
             juce::Colour (0xff233539), juce::Colour (0xff5d6e72), juce::Colour (0xffb5bfbe), false };
}

// ---------------------------------------------------------------- Hilfe

// Compact channel settings; all outputs on one channel share the same physical CC stream.
class CcRangePanel final : public juce::Component
{
public:
    CcRangePanel (StromscoreProcessor& p, int initial) : processor (p)
    {
        setComponentID("cc-range-panel"); channel.setComponentID("cc-range-channel");
        setSize (500, 286);
        addAndMakeVisible (channel); for (int ch = 1; ch <= 16; ++ch) channel.addItem (p.ccChannelDescription (ch), ch);
        addAndMakeVisible (enabled); enabled.setButtonText (u8 ("CC-Ausgabe für alle Kanäle"));
        enabled.setClickingTogglesState (true);
        enabledAttachment = std::make_unique<juce::AudioProcessorValueTreeState::ButtonAttachment> (p.apvts, "dynamikCc", enabled);
        addAndMakeVisible (hint); hint.setText (u8 ("Bereiche gelten gemeinsam für alle Ausgänge auf diesem Kanal. Ausdruck blendet bei weichem Aufbau/Ende bis 0 aus. Die CC-Zuordnung muss zu deinem Instrument passen."), juce::dontSendNotification);
        hint.setJustificationType (juce::Justification::topLeft); hint.setFont (juce::FontOptions (12.0f));
        for (int i = 0; i < 4; ++i)
        {
            addAndMakeVisible (labels[i]); addAndMakeVisible (values[i]);
            labels[i].setText (i == 0 ? "Dynamik von" : i == 1 ? "bis" : i == 2 ? "Ausdruck von" : "bis", juce::dontSendNotification);
            values[i].setSliderStyle (juce::Slider::LinearHorizontal); values[i].setTextBoxStyle (juce::Slider::TextBoxRight, false, 44, 24);
            values[i].setRange (0, 127, 1);values[i].setComponentID("cc-range-value-"+juce::String(i));
        }
        channel.onChange = [this] { attach(); };
        channel.setSelectedId (juce::jlimit (1, 16, initial), juce::dontSendNotification); attach();
    }
    void paint (juce::Graphics& g) override { g.fillAll (getLookAndFeel().findColour (juce::PopupMenu::backgroundColourId)); }
    void resized() override
    {
        channel.setBounds (14, 12, 472, 26); enabled.setBounds (14, 46, 472, 24);
        for (int i = 0; i < 4; ++i) { labels[i].setBounds (14, 78 + i * 30, 96, 26); values[i].setBounds (110, 78 + i * 30, 376, 26); }
        hint.setBounds (14, 204, 472, 74);
    }
private:
    void attach()
    {
        for (auto& a : attachments) a.reset();
        for (int i = 0; i < 4; ++i)
            attachments[i] = std::make_unique<juce::AudioProcessorValueTreeState::SliderAttachment> (processor.apvts,
                "cc" + juce::String (i / 2) + (i % 2 == 0 ? "Lo" : "Hi") + juce::String (channel.getSelectedId()), values[i]);
    }
    StromscoreProcessor& processor;
    juce::ComboBox channel;
    juce::TextButton enabled;
    juce::Label labels[4], hint;
    juce::Slider values[4];
    std::unique_ptr<juce::AudioProcessorValueTreeState::SliderAttachment> attachments[4];
    std::unique_ptr<juce::AudioProcessorValueTreeState::ButtonAttachment> enabledAttachment;
};

#include "WendungInfo.h"
class WendungInfoPanel final : public juce::Component
{
public:
    WendungInfoPanel (int genre, int selected, int key, stromscore::composition::ProfileId profile) : tonic (key), genre(genre), profile(profile)
    {
        setSize (650, 410); addAndMakeVisible (choices); addAndMakeVisible (details);
        details.setMultiLine (true); details.setReadOnly (true); details.setScrollbarsShown (true); details.setCaretVisible (false);
        details.setFont (juce::FontOptions (14.0f));
        for (int i = 0; i < stromscore::wendungCount (genre,profile); ++i)
            choices.addItem (u8 (stromscore::wendungAt (genre,i,profile).name),i+1);
        choices.onChange = [this] { update(); };
        choices.setSelectedId (1 + juce::jlimit (0, stromscore::wendungCount (genre,profile) - 1, selected), juce::dontSendNotification);
        update();
    }
    void paint (juce::Graphics& g) override { g.fillAll (getLookAndFeel().findColour (juce::PopupMenu::backgroundColourId)); }
    void resized() override { choices.setBounds (14, 12, getWidth() - 28, 28); details.setBounds (14, 50, getWidth() - 28, getHeight() - 64); }
private:
    void update()
    {
        const int index = choices.getSelectedId() - 1;
        const auto& w = stromscore::wendungAt (genre, index,profile);
        const auto& info = genre == 0 ? scoreProfileInfo(profile,index) : kPopInfo[index];
        juce::String t = u8 (w.name) + "\n\nHarmonik (aktuelle Tonart):\n";
        char chord[96];
        for (int c = 0; c < w.n; ++c)
        {
            stromscore::chordName (tonic, w.ch[c].root, w.ch[c].type, chord, 96);
            t << (c > 0 ? " → " : "") << u8 (chord);
            if (w.ch[c].bass >= 0) t << " / Bass " << StromscoreProcessor::keyNames()[(tonic + w.ch[c].bass) % 12];
            t << " (" << juce::String(static_cast<double>(w.ch[c].bars)/w.ch[c].barDivisor,w.ch[c].barDivisor==1?0:1) << (w.ch[c].bars == w.ch[c].barDivisor ? " Takt)" : " Takte)");
        }
        t << "\n\nIdee und Bezug:\n" << u8 (info.idea) << "\n\nInstrumentierung:\n" << u8 (info.instruments);
        t << "\n\nAuto-Muster:\nFläche: " << StromscoreProcessor::padPatternNames()[w.pad]
          << "; Bass: " << StromscoreProcessor::bassPatternNames()[w.bass[0]] << " / " << StromscoreProcessor::bassPatternNames()[w.bass[1]]
          << "; Arp: " << StromscoreProcessor::arpFigureNames()[w.arp[0]] << " / " << StromscoreProcessor::arpFigureNames()[w.arp[1]];
        t << "\n\nQuelle / Einordnung:\n" << u8 (info.source);
        t << "\n\nEigene regelbasierte Wendung, keine Transkription eines bestimmten Titels. Instrumente und Artikulationen kommen aus deinen eigenen Patches. Taktart und Tempo folgen deiner Auswahl bzw. dem Projekt; Walzer bitte in 3/4 einrichten. Leise Intensität erhält die Akkordfarben; Tonumfang und Mute/Solo können die tatsächlich spielbare Besetzung begrenzen.";
        details.setText (t, false);
    }
    int tonic,genre;
    stromscore::composition::ProfileId profile;
    juce::ComboBox choices;
    juce::TextEditor details;
};

static juce::AttributedString buildHelp (juce::Colour text, juce::Colour accent, juce::Colour dim)
{
    juce::AttributedString s;
    s.setWordWrap (juce::AttributedString::byWord);
    s.setJustification (juce::Justification::topLeft);

    auto head = [&] (const char* t) { s.append (u8 (t) + "\n", juce::Font (juce::FontOptions (14.0f, juce::Font::bold)), accent); };
    auto body = [&] (const char* t) { s.append (u8 (t) + "\n\n", juce::Font (juce::FontOptions (13.0f)), text); };
    auto bold = [&] (const char* t) { s.append (u8 (t), juce::Font (juce::FontOptions (13.0f, juce::Font::bold)), text); };
    auto note = [&] (const char* t) { s.append (u8 (t) + "\n\n", juce::Font (juce::FontOptions (12.0f)), dim); };

    s.append (u8 ("Hilfe · v") + juce::String (PLUGIN_VERSION_TEXT) + "\n\n", juce::Font (juce::FontOptions (17.0f, juce::Font::bold)), accent);

    head ("Was das Plugin macht");
    body ("Es erzeugt Musik für Untermalung in fünf Ebenen und gibt sie als MIDI aus: Fläche, Bass, Arp, Akzent und Gegenstimme, auf bis zu acht frei wählbaren MIDI-Kanälen. Die Ebenen sind für tongebende Instrumente gedacht; nur der Stich kann auf Wunsch fest auf einer Taste ein perkussives Sample spielen, etwa eine Pauke. Die Klänge kommen aus deinen eigenen Instrumenten. Die Noten sind als Ausgangspunkt gedacht, den du weiter bearbeitest. Es läuft im Takt des Projekts: Wiedergabe starten, springen oder loopen, und es spielt an der richtigen Stelle weiter. Ein musikalischer Neubeginn startet eine Szene mit Einstieg, Aufbau und auf Wunsch einem Ende; einfaches Anhalten und Fortsetzen behält die gültige Szene. Gleicher Szenenstart, Wurf, Einstellungen und Steuerungsverlauf ergeben dieselben Noten. Für eine feste Fassung die MIDI-Ausgabe aufnehmen.");

    head ("Woher die Musik kommt");
    bold ("Es verwendet keine KI. ");
    body ("STROMSCORE arbeitet mit festen Regeln, nicht mit trainierten Modellen und nicht mit fremdem Material. Die Grundlage ist der Stil, den Lars Eickstädt über Jahre für seine Hörspiele entwickelt hat, geprägt von großen Filmkomponisten und der Musik klassischer Hörspiele. Daraus ist ein Vorrat an Wendungen entstanden: Akkordfolgen, Figuren und Rhythmen. Je nach Stimmung zieht das Plugin daraus. Melodien bekannter Stücke werden nicht nachgebaut.");

    head ("Neu in 2.1: Routen und Szenenabschluss");
    body ("Bis zu vier Wegpunkte: Bei ausgeschalteter Fahrt Alt-Klick auf die Bahn zum Einfügen, Alt-Ziehen am Punkt zum Verschieben, Alt-Rechtsklick am Punkt zum Entfernen. Alt nahe der Bahn zeigt versetzte Kurvengriffe; Ziehen biegt den Abschnitt. Links bleibt A, rechts B. Die Gesamtfahrtdauer verteilt sich nach Weglänge. Routenbearbeitung erfolgt bei ausgeschalteter Fahrt.");
    body ("Aufbau, Länge, Fahrtstart und Dauer erlauben jetzt direkte Eingabe ganzer Takte bis 4096. Länge 0 ist unbegrenzt, Start 1 der erste Takt. Szene beenden ist automatisierbar: hart mit Schlussakzent, offen ohne Akzent, ausklingend mit zwei Takten Schlussphase. Der Befehl wirkt am nächsten Sechzehntelraster. Schalter zurücksetzen allein startet keine neue Szene. Vor erneutem Wiedergabestart ausschalten. Neu würfeln wird erst beim nächsten Szenenstart übernommen; die Statuszeile zeigt den vorgemerkten Wurf. MIDI-Export beginnt eine frische Szene und übernimmt keine bereits ausgelöste Live-Beendigung oder vergangene DAW-Automation.");
    head ("Neu: Wendungsinfo und CC-Bereiche");
    body ("WENDUNGSINFO neben der Akkordanzeige erklärt die Wendungen des gewählten Stils: Akkorde in deiner Tonart, Muster und musikalische Bezüge. Die Instrumentierung bestimmst du in der DAW. Bekannte Melodien werden nicht kopiert.");
    body ("Oben im Menü MIDI / CC unter „Ausgang: CC-Bereiche …“ stehen die Dynamik- und Ausdrucksbereiche je MIDI-Kanal. Die Kanalnamen zeigen alle zugeordneten Ausgänge, auch Fläche kurz und Akzent Stich. „CC-Ausgabe für alle Kanäle“ schaltet die gesamte Ausgabe ein; die Bereiche gelten jeweils nur für den gewählten Kanal. Beispiel: Dynamik von 100 bis 127, Ausdruck von 60 bis 127. Die ganze Kurve wird relativ in diesen Bereich übersetzt; gleiche Grenzen ergeben einen festen Wert. Geteilte Kanäle teilen immer denselben Bereich und dieselben Controller. Bei vertauschten Grenzen zählt der kleinere Wert als Minimum. Die Grundeinstellung neuer Bereiche ist 60–127. Die Ausgabe bleibt zunächst aus und wird im CC-Menü oder im Bereichsfenster eingeschaltet.");
    body ("Dynamik (normal CC1) wählt bei vielen Orchesterbibliotheken die Klangstärke, Ausdruck (normal CC11) regelt die Lautstärke. Das ist patchabhängig: CC1 kann auch Vibrato oder Modulation sein. Prüfe die Zuordnung in deinem Instrument. Weiche Ein-/Ausblendungen laufen über Ausdruck bis 0, bewusst auch unterhalb des eingestellten Arbeitsbereichs. Hohe Dynamikbereiche bleiben davon unberührt. Ohne passenden Ausdrucks-CC kann eine bereits gehaltene Note nicht weich einblenden; Velocity allein wirkt nur beim Anschlag.");
    body ("Bei geringer Intensität bleiben Septimen, Nonen und andere Akkordfarben vollständig erhalten, auch beim schüchternen Flächeneinstieg. Er wird über Lautstärke und Einsatz weich, nicht durch das Weglassen der Harmonik. Enge Tonumfänge können mehrere Akkordtöne auf dieselbe Note falten. Für alle Farben mindestens eine Oktave, bei komplexen Akkorden besser mehr zulassen.");
    body ("MIDI-Export beginnt eine neue Szene ab Takt 1 mit den aktuellen Einstellungen. Frühere oder zukünftige DAW-Automation wird nicht rekonstruiert. Endet die gewählte Länge genau am harten Szenenende, enthält die Datei zusätzlich den Schlussakkord und seinen kurzen Ausklang (eine Viertelnote Reserve). Der klingende Schluss wird nicht mehr abgeschnitten.");

    head ("Einrichten in Studio One");
    body ("1. Lege eine Instrumentenspur mit Stromscore an. 2. Lege für jede Ebene, die du hören willst, eine Instrumentenspur mit deinem Instrument an. 3. Stelle bei jeder dieser Spuren als Eingang Stromscore ein und wähle den MIDI-Kanal. Vorgabe: Fläche lang 1, Fläche kurz 2, Bass lang 3, Bass kurz 4, Arp 5, Akzent Tupfer 6, Akzent Stich 7, Gegenstimme 8. Die Kanäle stellst du in jedem Ebenen-Kasten selbst ein. 4. Schalte die Spuren auf Monitor. Zum Weiterarbeiten nimmst du die Ausgabe einfach auf diesen Spuren auf.");
    note ("Ohne eigene Instrumente hörst du mit VORHÖREN einen einfachen Testklang direkt aus dem Plugin.");

    head ("Das Stimmungsfeld");
    body ("Ziehe den Punkt durch das Feld. Waagerecht ist die FÄRBUNG: links dunkel (Bedrohung, Trauer, Lauern), rechts hell (Wärme, Staunen, Triumph). Senkrecht ist die INTENSITÄT: unten ruhig und dünn, oben aufgewühlt und dicht. Unten in der Mitte liegt RUHE, der neutrale Ausgangspunkt. Färbung, Intensität und Unruhe stehen rechts in der Akkord-Anzeige laufend in Prozent.");
    body ("Mit dem Mausrad über dem Feld (oder per Controller) änderst du die dritte Achse, die UNRUHE. Sie zeigt sich als Ring um den Punkt: Je größer und zittriger, desto mehr Reibung, Dissonanz, Halbtöne und verschobene Betonungen. Ab mittlerer Unruhe vibriert ein zweiter, äußerer Ring. Bei wenig Intensität sind es einzelne fremde Töne, bei viel Intensität kratzt der ganze Satz.");
    body ("Ab 80 % Unruhe kommt der RISS dazu, wie die kreischenden Streicher in Herrmanns „Psycho“: kurze, harte Stöße aus zwei Tönen im Halbtonabstand hoch über dem Satz, auf dem Kanal der kurzen Fläche. Dort liegen am besten Staccato- oder Spiccato-Streicher. Bei 80 % kommt er selten und leiser, bis 100 % immer häufiger, lauter und doppelt, ganz oben mit einem dritten Reibungston. Er hängt nur an der Unruhe, so kann auch eine leise Szene einmal wehtun. Im Feld flackert der äußere Ring dann rot. Ist die Fläche stumm, schweigt auch der Riss.");
    body ("Auch bei geringer Intensität bleibt die harmonische Entwicklung aktiv. Färbung und Unruhe wirken über das ganze Feld; nur HARMONIE HALTEN bindet die gewählte Harmonie ausdrücklich. Die Balken für Färbung, Intensität und Unruhe in der Akkord-Anzeige lassen sich ebenfalls ziehen, der Punkt im Feld folgt. Ab 80 % Unruhe, wo der Riss beginnt, wird der Unruhe-Ring um den Punkt rot und zappelt wilder; auch der Balken ist ab dort rot.");
    body ("Alle drei Achsen lassen sich automatisieren. So fährst du durch eine Szene: langsam vom Lauern in die Panik und am Ende in die Erlösung.");

    head ("Szene: Einstieg, Aufbau und Ende");
    body ("Eine Szene beginnt mit dem Start der Wiedergabe. Springst du während der Wiedergabe nach vorn oder läuft ein Loop, der nicht vor den Start zurückspringt, geht dieselbe Szene weiter. Stoppen und neu starten beginnt eine neue Szene, ebenso ein Sprung vor den Start. Die herausgezogene MIDI-Datei beginnt immer mit einer Szene.");
    body ("Mit AUFBAU spielt am Anfang nur die Ebene des EINSTIEGS. Die anderen folgen nacheinander auf Taktgrenzen, bis nach 4, 8 oder 16 Takten alles da ist; dabei wird die Musik von dünn zu dicht. Einstiege: Fläche, schüchtern (ein leiser, vollständig gefärbter Akkord), Bass-Schlag (ein tiefer Ton, kräftig gesetzt), Puls (kurze Viertel auf dem Grundton, wie ein Ticken, den ganzen Aufbau lang), Arpeggio, Akzent (ein Stich oder Tupfer in der Stille), Gegenstimme oder alles zugleich. Danach kommen die verwandten Ebenen: Beginnt der Bass, folgt das Arpeggio, dann die Fläche, zuletzt Akzent und Gegenstimme. Gewählt hat immer Vorrang. Auf AUTO würfelt Stromscore den Einstieg, passend zu Genre und Stimmung und nur aus Ebenen, die gerade spielen können. NEU WÜRFELN ergibt einen anderen Einstieg und ein anderes Motiv; derselbe Wurf ergibt immer dasselbe. Die Ebene des Einstiegs spielt im Aufbau auch dann, wenn die Intensität für sie eigentlich zu niedrig ist; danach gelten wieder die normalen Schwellen. Aus: alle Ebenen setzen gleich ein, wie vor Version 1.3.");
    body ("HÄRTE bestimmt, wie eine Ebene einsetzt: unter 50 % weich eingeblendet (ganz links über zwei Takte), über 50 % mit einem kräftigen ersten Anschlag. Das gilt im Aufbau und immer, wenn eine Ebene mit steigender Intensität dazukommt. Ist die Dynamik per CC eingeschaltet, folgt sie mit.");
    body ("Mit LÄNGE endet die Szene nach 8 bis 64 Takten. ENDE wählt, wie: HART spielt bis zum Schluss mit allen Ebenen; im letzten Takt zieht sich der Bass zurück und ein Stich kündigt an, dann kommt ein kurzer, kräftiger Schlag auf dem Grundakkord und danach Stille. AUSKLINGEND lässt die Ebenen nacheinander gehen, was zuletzt kam, zuerst, und die Ebene des Einstiegs klingt bis zum Ende. OFFEN wird zum Schluss noch dichter und bricht dann ohne Schlussschlag ab, die Spannung bleibt stehen. Unbegrenzt: Die Musik läuft weiter.");
    note ("Rechts in der Leiste FAHRT steht während der Wiedergabe der Stand der Szene: Takt, Einstieg, Aufbau, Fahrt und wie viele Takte bis zum Ende bleiben. Ganze Taktzahlen lassen sich direkt eingeben.");

    head ("Fahrt von A nach B");
    body ("Mit FAHRT wandert die Musik selbst vom Punkt im Feld (A) zu einem Ziel (B). B erscheint als Ring im Stimmungsfeld; Links setzt und zieht immer A, rechts immer B. Eine linke Geste oder ein Zug an Färbung/Intensität übernimmt sofort manuell und beendet die Fahrt. Das Mausrad steuert nur Unruhe. B bleibt auch bei ausgeschalteter Fahrt und nach dem Wiederöffnen des Projekts sichtbar. Ein Rechts-Doppelklick irgendwo im Feld blendet B bei ausgeschalteter Fahrt aus und behält das vorherige Ziel; ein einzelner Rechtsklick setzt es wieder, Fahrt einschalten zeigt es wieder an; liegen A und B zusammen, steht dort A/B. Mit der rechten Maustaste setzt du das Ziel B, ohne dass die Fahrt startet: Der Ring erscheint dort, die Musik bleibt bei A, und mit FAHRT geht es los. Während der Hinfahrt lässt sich B rechts ändern: Die aktuelle Position bleibt erhalten, der restliche Weg wird auf die verbleibende Dauer verteilt. Auf der Rückfahrt bleibt das ursprüngliche A das Ziel; ein geändertes B gilt für die nächste Fahrt. Ein DAW-Sprung rekonstruiert die Kurve aus den aktuellen Einstellungen, ohne vorherige manuelle Zieländerungen. Solche Änderungen für wiederholbare Exporte als DAW-Automation aufnehmen. START legt den Starttakt fest (frei eingebbar ab Takt 1), DAUER, wie lange sie braucht, KURVE den Verlauf: gleichmäßig, erst langsam und dann schnell, in vier Stufen oder hin und zurück (zur Mitte der Dauer bei B, am Ende wieder bei A). Kommt die Fahrt bei B an, wird B zum neuen A, und die Fahrt schaltet sich aus: Du bleibst dort und kannst von Hand weiterziehen. Schaltest du sie unterwegs aus, wird die Stelle, an der die Musik gerade ist, zu A; nichts springt zurück. Schaltest du FAHRT während der Wiedergabe wieder ein, geht es mit dem nächsten Takt vom Punkt aus los. START gilt nur, wenn die Wiedergabe mit eingeschalteter Fahrt beginnt. Während der Wiedergabe zeigt ein kleiner Punkt, wo die Musik gerade ist; der Unruhe-Ring und die Werte in der Akkord-Anzeige wandern mit ihm.");
    body ("Weil Stromscore das Ziel kennt, bereitet es eine Fahrt nach oben vor: Im Takt vor dem Ziel zieht sich der Bass in der zweiten Hälfte zurück und ein Stich kündigt an, am Ziel setzen Fläche und Bass kräftig neu ein. Von Hand fahren und Automation gehen weiterhin; die Fahrt geht dann vom aktuellen Punkt A aus.");

    head ("Trägheit");
    body ("Damit eine Ebene nicht an- und ausgeht, wenn der Punkt an ihrer Schwelle wackelt, schalten die Ebenen nur auf Taktanfängen. Eine Ebene geht erst wieder aus, wenn die Intensität einige Prozent unter ihre Schwelle fällt, und frühestens nach zwei Takten. Mute und Solo wirken sofort.");

    head ("Stil: eine musikalische Auswahl");
    body ("Wähle die gesamte musikalische Arbeitsweise im Menü STIL: Neutral, John Williams, John Barry, Jerry Goldsmith, Bernard Herrmann, Ennio Morricone, Howard Shore, Cinematic Americana, X-MAS, Dark Synth oder 80s Pop-Rock. Die Künstlerstile behalten ihre eigenen Kataloge und Strategien; 80s Pop-Rock übernimmt sämtliche bisherigen Begleit-, Bass-, Arpeggio- und Hook-Verfahren. Das XYZ-Feld bleibt in allen Stilen wirksam. Die Instrumentierung bestimmst du unabhängig davon in der DAW.");
    body ("80s Pop-Rock behält seine eigenständigen Bassfiguren, Begleitmuster und Hooks. Groovebildende Ostinati und phrasenbezogene Hooks besitzen unterschiedliche Wiederkehrstrategien; Melodie und Dialog bleiben koordiniert und die Hauptmelodie optional.");

    head ("WECHSEL");
    body ("Bewegst du den Punkt deutlich, wechselt die Wendung am nächsten Wechselpunkt: am nächsten Schlag (Vorgabe), am nächsten Takt, alle 2 oder alle 4 Takte. Die neue Wendung beginnt dort mit ihrem ersten Akkord. Gehaltene Töne der alten Stimmung enden genau am Wechselpunkt, der Arp läuft im Takt weiter und spielt gleich die neuen Akkordtöne. Kleine Bewegungen lösen keinen Wechsel aus, solange die laufende Wendung noch gut zur Lage passt; die Ebenen reagieren trotzdem sofort auf Intensität und Unruhe.");

    head ("Controller (CC)");
    body ("Stromscore hört auf seinem MIDI-Eingang auf drei Controller: CC 11 für die Färbung, CC 1 für die Intensität und CC 74 für die Unruhe. Das passt zu einem Fader-Controller, wie er für Orchester-Instrumente üblich ist. Gib der Stromscore-Spur den Controller als Eingang und nimm die Fader-Bewegungen als MIDI-Part auf. Über den Knopf mit den CC-Nummern kannst du die Zuordnung ändern oder einzelne Achsen abschalten.");

    head ("Anhalten, Fortsetzen und neu beginnen");
    body ("STOP beendet klingende Noten. PLAY an derselben Position setzt eine gültige Szene mit ihren Motiven fort. Im Stillstand zum Projektanfang zurückkehren und PLAY drücken spielt die passende aktuelle Idee wieder ab ihrem ersten Akkord, ohne neuen Wurf. Ein Stil- oder Tonartwechsel im Stillstand beginnt beim nächsten PLAY neu. Positionssprünge und Loops rekonstruieren die bekannte Aufführung; bei fehlender Vorgeschichte ist nur ein kalter Einstieg möglich. Ein zweiter STOP ohne Positionsänderung ist kein eigener Plugin-Befehl. ALTERNATIVE und ZURÜCK wählen Material, sie spulen nicht zurück.");

    head ("Wendungen und Akkorde");
    body ("Rechts oben steht der klingende Akkord, darunter die Wendung und ihre Akkorde. Eine Wendung dauert acht Takte. Welche Wendung kommt, hängt vom Punkt im Feld ab: An jeder Stelle kommen die Wendungen in Frage, die dort gut passen. Sie stehen in der Akkord-Anzeige unter „Hier“, die passendste zuerst. Die Akkorde stehen mit deutschen Notennamen (H statt B); ein Schrägstrich zeigt einen eigenen Basston, etwa D/C.");
    body ("Stromscore wählt passende musikalische Möglichkeiten selbstständig nach Stil, Stimmung und bisheriger tatsächlicher Verwendung. Laufende Figuren und Motive behalten ihre musikalischen Bindungen. ALTERNATIVE fordert freiwillig eine andere passende Interpretation an; ZURÜCK greift eine frühere weiterhin zulässige Idee auf. SPIELART zeigt Prüfung, geplante Übernahme und Ergebnis.");
    body ("Die verfügbaren Wendungen folgen dem gewählten Stil. Neutral und die Künstlerprofile besitzen ihre bisherigen Kataloge; 80s Pop-Rock übernimmt sämtliche 39 bisherigen Pop/Rock-Wendungen einschließlich der später importierten Vorlagen. Das Infofenster zeigt die Akkorde und Muster des aktuellen Stilkatalogs.");

    head ("Eigene Folge");
    body ("Mit EIGENE FOLGE spielt Stromscore deine Akkorde statt der Wendungen. Über „Bearbeiten“ legst du bis zu acht Akkorde fest, jeweils mit Grundton, Art (Dur, Moll, maj7, m7, 7, sus4, sus2, add9, m6, m(maj7), m7b5, dim7, +) und Länge in Takten. Die Grundtöne gelten unabhängig von TONART. Vorgabe ist F – C – B – G mit je 2 Takten. Die Akkorde bleiben fest, alles andere bestimmt weiter das Stimmungsfeld: Die Färbung leiht den Stil der Wendung, die am Punkt im Feld liegt, also ihre Figuren, Bass-Muster und den Rhythmus der Fläche. So spielt deine Folge zum Beispiel mit Funk-Bass und Riff oder mit Walking Bass, je nachdem, wohin du den Punkt ziehst. Welcher Stil gerade gilt, steht in der Akkord-Anzeige. Intensität und Unruhe wirken wie sonst. Die Lage und Besetzung der Fläche werden passend zur Harmonik und den Instrumenten automatisch gewählt.");

    head ("TONART, TAKT, SWING");
    body ("TONART legt den Grundton fest. TAKT übernimmt die Taktart aus dem Projekt oder legt sie fest (4/4, 3/4, 6/8, 5/4, 7/8, 5/8, 12/8); ungerade Takte bekommen eigene Betonungsgruppen, etwa 3+3+2+2 im 5/4. SWING verschiebt die Zwischen-Achtel nach hinten, bis zum Triolen-Gefühl.");

    head ("Die sechs Rollengruppen");
    body ("Oben in jedem Kasten stehen der Name, M (Mute), S (Solo) wie in Studio One und die Lampe, die bei jedem Ton leuchtet. Bei Fläche, Bass und Akzent sind es zwei Lampen, eine je Kanal. Mute lässt die Ebene schweigen, Solo lässt nur die Solo-Ebenen spielen, auch mehrere gleichzeitig. So kannst du zum Beispiel nur mit dem Bass oder nur mit einer Fläche beginnen. Die Beschreibung jeder Ebene steht im Tooltip über ihrem Kasten.");
    body ("Die tatsächlichen Einsätze hängen von Stil, Intensität, Unruhe, musikalischer Planung und Instrumentenspielbarkeit ab. Auch Fläche und Bass dürfen in passenden Klangfeldern pausieren. Ab wann eine Ebene gerade einsetzt, steht im Regler INTENSITÄT hinter dem Wert, etwa „ab 25 %“ oder „immer“. Gemeint ist die Intensität im Stimmungsfeld: Darunter schweigt die Ebene. Beim Akzent stehen zwei Werte, erst der Tupfer, dann der Stich, etwa „ab 25 / 50 %“. Der Regler der Ebene verschiebt diese Schwellen. Der Regler INTENSITÄT unten in jedem Kasten verschiebt die Intensität nur für diese Ebene. In der Mitte folgt sie dem Feld. Weniger macht sie dünner, beim Bass bis zu langen Tönen. Mehr macht sie dichter, beim Bass bis zu durchgehenden Achteln auf einem Ton; die Ebene setzt dann auch bei ruhiger Stimmung ein. Die übrigen Ebenen bleiben dabei, wie das Feld sie vorgibt. Doppelklick setzt den Regler auf die Mitte. Mit AUFBAU kommen die Ebenen am Anfang einer Szene nacheinander dazu (siehe „Szene“).");

    head ("MIDI-Kanäle, lang und kurz");
    body ("Jede Ebene hat ein Auswahlfeld für ihren MIDI-Kanal (1 bis 16). Mehrere Ebenen dürfen sich einen Kanal teilen: Stellst du überall Kanal 1 ein, spielt alles auf einem einzigen Instrument, zum Beispiel einem Klavier. Treffen dabei zwei Ebenen denselben Ton, schneidet keine die andere ab.");
    body ("Fläche und Bass haben zwei Kanäle, LANG und KURZ, denn Orchester-Instrumente brauchen für gehaltene und für kurze Töne verschiedene Patches. Bei der Fläche gehen gehaltene Akkorde auf „Lang“, Schläge, Puls, Staccato und Gated auf „Kurz“. Beim Bass gehen Gehalten, Halbe und Orgelpunkt auf „Lang“, alle anderen Muster auf „Kurz“. Stellst du bei beiden denselben Kanal ein, spielt alles auf einem Instrument.");

    head ("Akzente");
    body ("Der Akzent wirft nur ab und zu etwas ein und bleibt nie stehen. Er hat zwei Stimmen mit eigenem Kanal. Der TUPFER spielt einzelne kurze, hohe Töne auf Zwischenzeiten, für Celesta, Glocken, Harfe oder Pizzicato. Der STICH ist ein einzelner kurzer Schlag an Akkordwechseln, am Ende einer Phrase und als Antwort kurz nach einem Tupfer; er kündigt auch das harte Ende und das Ziel einer Fahrt an und setzt den Schlussschlag. Bei wenig Intensität spielt nur der Tupfer, ab 50 % kommt der Stich dazu, bei viel Intensität schlagen am Phrasenende beide zugleich. Im Stil 80s Pop-Rock setzt der Stich zusätzlich Stabs auf die Zwischenzeit. Bei Unruhe kommt in der Mitte jedes Akkords ein fremder, reibender Ton hinzu. Gibst du beiden Akzenten denselben Kanal, spielen sie auf einem Instrument.");
    body ("Der Knopf unter dem Kanal des Stichs öffnet ein Fenster mit zwei Arten. FEST (Vorgabe): Der Stich spielt immer dieselbe Taste, unabhängig von Akkord, Oktave und Tonumfang. Das passt für ein perkussives Sample, etwa eine Pauke oder große Trommel, das in deiner Library auf genau einer Taste liegt. Die Taste wählst du aus der Liste oder lernst sie an: „Taste anlernen“ klicken und die Taste auf dem Keyboard drücken. „Hören“ schlägt sie einmal an. AKKORD: Der Stich spielt den Grundton des aktuellen Akkords in tiefer Mittellage, für Klavier, Synth-Stab oder Pizzicato-Bass; dafür gibt es dort auch den Tonumfang. Im Knopf steht, was gilt, etwa „Fest: C1“.");

    head ("Muster");
    body ("Fläche: Gehalten, Schläge (kurze Akkorde auf der Zwischenzeit), Puls (auf jedem Schlag), Staccato (kurz auf jedem Schlag) oder Gated (gehackte Achtel). Bass: Gehalten, Halbe, Viertel, Achtel, Puls (durchgehende Sechzehntel auf einem Ton), Funk (synkopiert, mit kurzem Sprung nach oben am Taktende), Pendel (Grundton und kleine Terz, bei Unruhe Halbton), Walking (Akkordtöne in Vierteln, chromatisch zum nächsten Grundton), Wechselbass (Grundton und Quinte im Wechsel), Herzschlag (doppelter Schlag, wie ein Puls), Arpeggio (Akkordtöne in Achteln), Orgelpunkt (liegt auf dem Grundton der Wendung, während die Akkorde darüber wandern), Hi-NRG (Grundton und Oberoktave im Wechsel) oder Galopp (Achtel und zwei Sechzehntel). Arp: Aufwärts, Abwärts, Kreisend (auf und ab), Zelle (kurze, obsessive Figur), Riff, Glitzern (schnell und hoch), Sprünge (weite Dreiklangs-Sprünge), Kaskade (Harfen-Wellen in Dreiergruppen), Oktatonisch (Läufe auf der Halbton-Ganzton-Leiter), Quarten (gestapelte Quarten als Ostinato) oder SID (Dreiklang in Sechzehnteln wie auf dem C64); das Tempo wählst du darunter. Auf Auto folgt das Muster der Wendung.");

    head ("Nächster Akkord und Feld-Karte");
    body ("Rechts oben in der Akkord-Anzeige steht der nächste Akkord, darunter läuft eine dünne Leiste bis zum Wechsel. Fährst du mit der Maus über das Stimmungsfeld, ohne zu klicken, erscheinen klein die Wendungen, die dort am nächsten liegen.");

    head ("MIDI herausziehen");
    body ("Das Feld MIDI ziehst du auf deine DAW: Es entsteht eine MIDI-Datei mit den nächsten Takten, eine Spur je eingestelltem MIDI-Kanal, benannt nach den Ebenen darauf, mit allen aktuellen Einstellungen. Stumme Ebenen bleiben leer, mit Solo ziehst du also auch einzelne Ebenen heraus. Ein Klick öffnet die Taktzahl von 1 bis 4096. Der Export wird mit Fortschritt und Abbruch im Hintergrund vorbereitet; nach dem Häkchen das Feld erneut in die DAW ziehen. REC zeichnet dagegen die tatsächlich gespielte Ausgabe auf: vor PLAY scharfstellen oder während PLAY beginnen, mit REC oder DAW-STOP beenden. Den fertigen Take genauso vorbereiten und ziehen. ▶ spielt den Take ohne Neuberechnung über die MIDI-Ausgänge, soweit der Host im Stillstand Audio/MIDI verarbeitet. Der interne Testklang ist im MIDI-/CC-Menü erreichbar. Ist die Dynamik eingeschaltet, sind die Dynamikkurven mit in der Datei.");

    head ("Dynamik per CC");
    body ("Im Menü des CC-Knopfs schaltest du unter „Ausgabe an die Spuren“ die Dynamik ein. Dann bekommt jeder benutzte Kanal CC 1 (Dynamik) und CC 11 (Ausdruck), wie es Orchester-Libraries erwarten; beide Nummern lassen sich dort ändern oder abschalten. Der Grundwert folgt der Intensität, darauf liegen atmende Bögen von einem bis vier Vierteln, im Score weiter und bei Unruhe mit einem Akzent beim Akkordwechsel, im Stil 80s Pop-Rock fast flach. Das ist getrennt von den Controllern am Eingang: Dein Controller bewegt das Stimmungsfeld, die Ausgabe geht an deine Instrumente. Für Synth-Klänge lässt du die Dynamik besser aus, weil CC 1 dort oft ein Vibrato steuert.");

    head ("Gegenstimme und Motivgedächtnis");
    body ("Die Gegenstimme übernimmt je nach Stil freie melodische Linien, wiedererkennbare Motivfiguren, Dialogantworten oder eine eigenständige Sequencerfigur. Ihr Einsatz wird mit tatsächlichen Vordergrundfenstern der Hauptmelodie koordiniert. Eine aktivierte Hauptmelodie sperrt sie nicht pauschal. Tonumfang, Artikulation, Mute/Solo und manuelle Einstellungen bleiben maßgeblich.");
    body ("Mit MOTIV verwendet die Stimme tatsächlich ausgegebenes gespeichertes Material. Wiederkehr und Varianten bleiben an Harmonie, Rhythmus, Rollenplan und Spielbarkeit gebunden; eine Wiederholung wird nicht um jeden Preis erzwungen. 80s Pop-Rock unterscheidet durchgehende groovebildende Ostinati von phrasenbezogenen Hooks. Hauptmelodie und Gegenstimme besitzen unabhängige Verwendungszustände. Ein neuer Szenenstart beginnt eine neue Motivgeschichte; kaltes Seek kennt die nicht zuvor gespielte Geschichte nicht.");
    head ("Optionale Hauptmelodie");
    body ("Die Hauptmelodie ist standardmäßig ausgeschaltet. AKTIV ermöglicht in allen acht Stilen eine eigene monophone Vordergrundstimme auf dem neunten Standardziel. LEGATO und MOTIV sind unabhängig von der Gegenstimme. Ohne MOTIV entstehen freie harmonisch passende Linien statt gezielter gespeicherter Wiederkehr. LEGATO gestaltet die Phrasierung innerhalb der Instrumentenfähigkeiten; musikalische Pausen bleiben erhalten. Die Hauptmelodie ist kein dauerhafter Lead-Zwang.");

    head ("Dichte");
    body ("DICHTE bestimmt den Umfang der musikalischen Ausgestaltung, unabhängig von dramaturgischer Intensität und Lautstärke. 100 % entfaltet die bisherige vollständige Spielart. Bei geringer Dichte lässt die Engine vollständige Figuren und Rollen seltener zusammentreffen; Harmonik, notwendige Klangkomponenten und prägende musikalische Gedanken bleiben erhalten. 0 % ist eine sparsame Begleitung, kein Stummschalter. Laufende Figuren dürfen zu Ende spielen. Manuelle Spielweisen, Solo und ausdrücklich angehobene Rollen behalten Vorrang. Die Einstellung wird mit dem Projekt gespeichert und beim MIDI-Export verwendet.");

    head ("Harmonie halten");
    body ("HARMONIE HALTEN bindet die gewählte Akkordfolge samt Farben und harmonischen Komponenten. Die Folge läuft weiter; das XYZ-Feld verändert Rhythmus, Textur und Ausdruck. ALTERNATIVE respektiert die gebundene Harmonik. TONART transponiert gebundene Katalogfolgen; bei eigenen Folgen bleiben die eingegebenen absoluten Grundtöne erhalten. Ein Stilwechsel bindet die erste passende Folge des neuen Stils; Bearbeiten einer eigenen Folge übernimmt deren ausdrückliche Änderungen. Ohne Sperre werden harmonische Durchgänge nur an passenden funktionalen Übergängen eingesetzt, nicht pauschal in Farbakkorde eingefügt.");

    head ("Satz der Fläche");
    body ("Die Fläche ist weit gesetzt wie im Orchester: Grundton und Quinte unten, Terz und Farbtöne eine Oktave höher, bei viel Intensität mit Verdopplung oben.");

    head ("Oktave");
    body ("Jede Ebene hat ihre eigene Oktavlage: Normal, eine oder zwei Oktaven höher oder tiefer. So passt du die Lage an deine Instrumente an, ohne die Noten zu verändern.");

    head ("Tonumfang");
    body ("Orchesterinstrumente können nur einen bestimmten Bereich spielen, ein Synth spielt alles. Unten in jedem Ebenen-Kasten steht deshalb neben der Oktave „Umfang“, beim Akzent je eine eigene Zeile für Tupfer und Stich. Ein Klick öffnet ein kleines Fenster: Dort schaltest du die Begrenzung ein und legst den tiefsten und den höchsten Ton fest. Das mittlere C heißt hier wie in Studio One C3, in Klammern steht die MIDI-Nummer.");
    body ("Für den Anfang gibt es Vorlagen für übliche Instrumente, von Violine bis Klavier. Genauer geht es mit ANLERNEN: Klicken, dann auf dem Keyboard die tiefste und die höchste Taste drücken, die dein Patch spielen kann. Die Reihenfolge ist egal. Dein Keyboard muss dafür auf die Spur mit Stromscore geleitet sein. Danach steht der Bereich im Knopf, zum Beispiel C3–C6.");
    body ("Damit du dabei dein Instrument hörst, gibt es im Fenster KEYBOARD DURCHLEITEN. Solange das Fenster offen ist, gehen deine Tasten auf den MIDI-Kanal dieser Ebene (bei Fläche und Bass auf beide Kanäle). So suchst du am eigenen Patch, wo der spielbare Bereich beginnt und endet oder auf welcher Taste ein Sample liegt, und lernst es gleich an. Schließt du das Fenster, hört das Durchleiten auf, und alle gehaltenen Töne enden. Außerhalb des Fensters werden eingehende Noten nie weitergereicht.");
    body ("Es fällt kein Ton weg. Ein Akkord rückt als Ganzes in den Bereich, einzelne Töne außerhalb wandern um ganze Oktaven nach innen. Ein Arpeggio kehrt an den Grenzen um und spielt jeden Schritt weiter. Die Gegenstimme sucht ihre Linie von vornherein im Bereich. Die Oktav-Einstellung wirkt zuerst, der Tonumfang ist die feste Grenze. Ist der Bereich enger als eine Oktave, ersetzen Akkordtöne im Bereich die Töne, die nicht hineinpassen. Auch die herausgezogene MIDI-Datei hält sich an den Tonumfang.");

    head ("Folgt den Akkorden / bleibt");
    body ("Bei Fläche, Bass und Arp bestimmt dieser Schalter, ob die Ebene den Akkordwechseln folgt oder auf dem Grundakkord der Tonart bleibt. Ein Arp, der bleibt, läuft unverändert durch, während sich Fläche und Bass bewegen. Ein Bass, der bleibt, hält den Grundton unter wechselnden Akkorden.");

    head ("VORHÖREN");
    body ("Ein einfacher Testklang im Plugin, damit du ohne eigene Instrumente hörst, was entsteht. Das geht auch bei stehender DAW: Ist VORHÖREN an und die Wiedergabe gestoppt, läuft Stromscore mit eigener Uhr im Projekttempo. Dabei klingt nur der Testklang, an deine Instrumentenspuren geht kein MIDI. Startest du die Wiedergabe, übernimmt der Takt des Projekts. Für die fertige Musik schaltest du VORHÖREN aus.");

    head ("Allgemein");
    body ("Doppelklick auf einen Drehregler oder Strg-Klick setzt ihn auf den Standardwert zurück. Look: Dunkel / Hell umschalten, die Wahl wird mit dem Projekt gespeichert. Das Fenster ist am rechten unteren Rand skalierbar (50–300 %).");
    note ("Bei Stopp, Sprung, Reset oder Bypass werden alle klingenden Noten beendet, zusätzlich geht auf jedem Kanal ein „Alle Noten aus“ hinaus. Das Ergebnis hängt nur vom Start der Szene, der Projektposition und den Einstellungen ab, nicht von der Puffergröße.");

    head ("Idee und Konzept");
    body ("Lars Eickstädt, Stromschlag Audio");
    note ("Gebaut mit JUCE.");
    return s;
}

// ---------------------------------------------------------------- Editor

StromscoreEditor::StromscoreEditor (StromscoreProcessor& p) : AudioProcessorEditor (&p), processor (p), customView(p), drumsView(p)
{
    addAndMakeVisible (content);
    setResizable (true, true);
    sceneExpanded=StromscoreUiPreferences::instance().sceneExpanded();
    setResizeLimits (kBaseW / 2, logicalHeight() / 2, kBaseW * 3, logicalHeight() * 3);
    if (auto* c = getConstrainer())
        c->setFixedAspectRatio ((double) kBaseW / (double) logicalHeight());

    logo = juce::ImageCache::getFromMemory (BinaryData::logo_png, BinaryData::logo_pngSize);
    theme = processor.uiTheme.load() == 1 ? lightTheme() : darkTheme();
    setLookAndFeel (&look);

    auto label = [this] (juce::Label& l, const juce::String& t, juce::Justification j)
    {
        l.setText (t, juce::dontSendNotification);
        l.setJustificationType (j);
        content.addAndMakeVisible (l);
    };
    label (padLabel, u8 ("STIMMUNG"), juce::Justification::centredLeft);
    label (profileLabel, "STIL", juce::Justification::centredLeft);
    label (keyLabel, "TONART", juce::Justification::centredLeft);
    label (meterLabel, "TAKT", juce::Justification::centredLeft);
    label (variationLabel, "SPIELART", juce::Justification::centredLeft);
    variationLabel.setComponentID("interpretation-status");
    label(densityLabel,"DICHTE",juce::Justification::centredLeft);
    densityLabel.setComponentID("density-label");
    label (swingLabel, "SWING", juce::Justification::centredLeft);
    label (chordLabel, "AKKORD", juce::Justification::centredLeft);
    label (changeLabel, "WECHSEL", juce::Justification::centredLeft);
    label (customLabel, "AKKORDE", juce::Justification::centredLeft);

    // Stimmungsfeld: Faerbung und Intensitaet als ein Zug, Unruhe per Mausrad
    for (int a = 0; a < 3; ++a)
        axisAttachment[a] = std::make_unique<juce::ParameterAttachment> (*processor.apvts.getParameter (StromscoreProcessor::kAxisIds[a]),
            [this, a] (float v)
            {
                if(a!=2||!processor.currentSettings().customField)(a == 0 ? pad.x : a == 1 ? pad.y : pad.z) = v;
                pad.repaint();
            }, nullptr);
    customUnrestAttachment=std::make_unique<juce::ParameterAttachment>(*processor.apvts.getParameter("customUnruhe"),[this](float v){if(processor.currentSettings().customField){pad.z=v;pad.repaint();}},nullptr);
    pad.onDragStart = [this] { processor.beginManualPosition(); axisAttachment[0]->beginGesture(); axisAttachment[1]->beginGesture(); };
    pad.onDrag = [this] (float nx, float ny) { axisAttachment[0]->setValueAsPartOfGesture (nx); axisAttachment[1]->setValueAsPartOfGesture (ny); };
    pad.onDragEnd = [this] { axisAttachment[0]->endGesture(); axisAttachment[1]->endGesture(); };
    pad.onWheel = [this] (float dz) { expressionAxis(2)->setValueAsCompleteGesture (juce::jlimit (0.0f, 1.0f, pad.z + dz*(processor.currentSettings().customField?stromscore::customUnrestWheelScale:1.f))); };
    pad.onHover = [this] (float hx, float hy)
    {
        auto st = processor.currentSettings();
        if(st.customField){const auto l=processor.customLibrary();const auto& field=l.fields[l.active];const int i=stromscore::customstyle::nearest(field,hx,hy);pad.numHover=i>=0?1:0;if(i>=0)pad.hover[0]={field.points[i].name,field.points[i].x,field.points[i].y};pad.repaint();return;}
        st.x = hx; st.y = hy;
        int c[3];
        const int n = stromscore::Generator::candidates (st, c, 3);
        pad.numHover = n;
        for (int i = 0; i < n; ++i)
        {
            const auto& wd = stromscore::wendungAt (st.genre, c[i],st.profile);
            pad.hover[i] = { juce::String (juce::CharPointer_UTF8 (wd.name)), wd.x, wd.y };
        }
        pad.repaint();
    };

    content.addAndMakeVisible(radioButton);radioButton.setComponentID("radio-button");radioButton.setColour(juce::TextButton::buttonOnColourId,juce::Colours::forestgreen);
    radioButton.setTooltip(u8("RADIO: vorhandenes Instrument automatisch erkunden. XY oder UNRUHE manuell bewegen: sofort übernehmen. Einstellungen öffnen/Start/Stop."));
    radioButton.onClick=[this]{juce::Component::SafePointer<StromscoreEditor> safe(this);showOwnedCallout(std::make_unique<RadioPanel>(processor,[safe]{juce::MessageManager::callAsync([safe]{if(safe)safe->closeOwnedCallout();});}),radioButton.getBounds());};
    // MIDI herausziehen
    midiDrag.setComponentID("midi-export");
    midiDrag.startRender=[this]{
        if(midiExportJob&&midiExportJob->isThreadRunning())return;
        midiExportJob=std::make_unique<MidiExportJob>(processor.midiExportSnapshot(),processor.exportBars.load(),midiDrag);
        midiExportJob->launchThread();
    };
    midiDrag.onClick=[this]{
        ++midiDrag.generation;midiDrag.readyFile=juce::File{};updateMidiLabel();
        auto value=std::make_unique<juce::TextEditor>();
        value->setInputRestrictions(4,"0123456789");
        value->setText(juce::String(processor.exportBars.load()));value->setSize(100,30);
        auto* field=value.get();
        field->onReturnKey=[this,field]{const int n=field->getText().getIntValue();if(n<1||n>4096)return;
            midiDrag.readyFile=juce::File{};processor.exportBars.store(n);processor.updateHostDisplay(juce::AudioProcessorListener::ChangeDetails{}.withNonParameterStateChanged(true));updateMidiLabel();juce::Component::SafePointer<StromscoreEditor> safe(this);juce::MessageManager::callAsync([safe]{if(safe)safe->closeOwnedCallout();});};
        showOwnedCallout(std::move(value),midiDrag.getBounds());field->grabKeyboardFocus();field->selectAll();
    };
    captureDrag.setComponentID("capture-rec");capturePlay.setComponentID("capture-play");
    captureDrag.label="REC";capturePlay.setButtonText(u8("▶"));
    captureDrag.onClick=[this]{
        if(processor.capturePlayback.engaged.load())return;
        const juce::Component::SafePointer<StromscoreEditor> safe(this);
        auto begin=[safe]{if(safe&&!safe->processor.midiCapture.toggle())juce::AlertWindow::showMessageBoxAsync(juce::MessageBoxIconType::WarningIcon,"MIDI REC",u8("Der Aufnahmespeicher konnte nicht vorbereitet werden. Der bisherige Take bleibt erhalten."));};
        const auto mode=processor.midiCapture.mode.load();if(mode!=MidiCaptureSession::armed&&mode!=MidiCaptureSession::recording&&processor.midiCapture.take()){
            juce::AlertWindow::showAsync(juce::MessageBoxOptions{}.withIconType(juce::MessageBoxIconType::QuestionIcon).withTitle("MIDI REC").withMessage(u8("Eine neue Aufnahme vorbereiten? Der vorhandene Mitschnitt bleibt bis zum tatsächlichen Aufnahmebeginn erhalten.")).withButton("Neue Aufnahme").withButton("Abbrechen"),[begin](int result){if(result==1)begin();});
        }else begin();
    };
    captureDrag.startRender=[this]{
        if(midiExportJob&&midiExportJob->isThreadRunning())return;
        auto take=processor.midiCapture.take();if(!take)return;
        midiExportJob=std::make_unique<MidiExportJob>(std::move(take),captureDrag);midiExportJob->launchThread();
    };
    capturePlay.onClick=[this]{if(!processor.hostPlaying.load())processor.capturePlayback.toggle(processor.midiCapture.take());};
    captureDrag.setTooltip(u8("Klick: REC vorbereiten/starten oder Aufnahme beenden. Im Stillstand beginnt die Aufnahme beim nächsten PLAY. Fertiger Take: ziehen zum Vorbereiten, nach dem Häkchen erneut in die DAW ziehen. Ein neuer Take ersetzt den alten erst bei tatsächlichem Beginn."));
    capturePlay.setTooltip(u8("Mitschnitt über die MIDI-Ausgänge anhören/stoppen, ohne Neuberechnung. DAW vorher stoppen. Benötigt laufende Audioverarbeitung und aktive nachgeschaltete Instrumentenspuren; manche Hosts geben im Stillstand kein MIDI weiter."));
    content.addAndMakeVisible(captureDrag);content.addAndMakeVisible(capturePlay);
    content.addAndMakeVisible (midiDrag);
    updateMidiLabel();
    for (auto& a : axisAttachment) a->sendInitialUpdate();
    content.addAndMakeVisible (pad);


    alternativeButton.setComponentID("alternative");backButton.setComponentID("alternative-back");
    alternativeButton.setButtonText("ALTERNATIVE");backButton.setButtonText(u8("ZURÜCK"));
    content.addAndMakeVisible(alternativeButton);content.addAndMakeVisible(backButton);
    alternativeButton.onClick=[this]{processor.requestInterpretation();};backButton.onClick=[this]{processor.requestInterpretation(true);};
    alternativeButton.setTooltip(u8("Eine andere passende Interpretation derselben Stimmung. Bei gehaltener Harmonie bleibt deren Akkordfolge erhalten."));
    backButton.setTooltip(u8("Die vorherige weiterhin zulässige Idee aufgreifen, ohne zurückzuspulen."));

    density.setSliderStyle(juce::Slider::LinearHorizontal);
    density.setTextBoxStyle(juce::Slider::TextBoxRight,false,50,20);
    density.setComponentID("density");density.setName("Dichte");
    density.setTooltip(u8("Umfang der musikalischen Ausgestaltung: vollständige Figuren und passende Freiräume. 100 % entspricht der vollständigen Spielart, 0 % einer sparsamen Begleitung. Intensität und Lautstärke bleiben unabhängig. Begonnene Gedanken dürfen ausklingen; manuelle Spielweisen und Solo haben Vorrang."));
    content.addAndMakeVisible(density);
    densityAttachment=std::make_unique<APVTS::SliderAttachment>(processor.apvts,"dichte",density);

    swing.setSliderStyle (juce::Slider::LinearHorizontal);
    swing.setTextBoxStyle (juce::Slider::TextBoxRight, false, 50, 20);
    content.addAndMakeVisible (swing);
    swingAttachment = std::make_unique<APVTS::SliderAttachment> (processor.apvts, "swing", swing);

    // Menu order is presentation only. Item IDs retain the parameter's stable identities.
    const auto profileNames=StromscoreProcessor::profileNames();
    profileBox.addItem(profileNames[0],1);profileBox.addSeparator();
    profileBox.addSectionHeading("FILMMUSIK");
    for(int id:{1,6,2,4,8,3})profileBox.addItem(profileNames[id],id+1);
    profileBox.addSeparator();profileBox.addSectionHeading("MUSIKALISCHE STILE");
    for(int id:{11,9,5,7})profileBox.addItem(id==7?"80s Pop/Rock":profileNames[id],id+1);
    profileBox.addSeparator();profileBox.addItem(profileNames[stromscore::composition::customStyleIndex],stromscore::composition::customStyleIndex+1);
    profileBox.setName("Stil");profileBox.setComponentID("komponist");
    profileLabel.setComponentID("komponistLabel");
    profileBox.setTooltip(u8("Die Stilauswahl bestimmt die gesamte musikalische Arbeitsweise: Neutral, Williams, Barry, Goldsmith, Herrmann, Morricone, Howard Shore, Cinematic Americana, X-MAS, Dark Synth oder 80s Pop-Rock. Alle Stile nutzen denselben Kompositionskern. Manuelle Spielweisen, eigene Akkorde und die optionale Hauptmelodie bleiben verfügbar. Ein Stilwechsel beginnt eine neue Planung. CUSTOM spielt eigene gemerkte Spielarten; deren XY-Adressen veraendern nicht ihr Material."));
    content.addAndMakeVisible(profileBox);
    profileAttachment=std::make_unique<juce::ParameterAttachment>(*processor.apvts.getParameter("komponist"),
        [this](float value){profileBox.setSelectedId(juce::roundToInt(value)+1,juce::dontSendNotification);});
    profileBox.onChange=[this]{if(profileBox.getSelectedId()>0)profileAttachment->setValueAsCompleteGesture(static_cast<float>(profileBox.getSelectedId()-1));};
    profileAttachment->sendInitialUpdate();
    keyBox.addItemList (StromscoreProcessor::keyNames(), 1);
    meterBox.addItemList (StromscoreProcessor::meterNames(), 1);
    content.addAndMakeVisible (keyBox);
    content.addAndMakeVisible (meterBox);
    keyAttachment = std::make_unique<APVTS::ComboBoxAttachment> (processor.apvts, "key", keyBox);
    meterAttachment = std::make_unique<APVTS::ComboBoxAttachment> (processor.apvts, "takt", meterBox);



    changeBox.addItemList (StromscoreProcessor::changeNames(), 1);
    content.addAndMakeVisible (changeBox);
    changeAttachment = std::make_unique<APVTS::ComboBoxAttachment> (processor.apvts, "wechsel", changeBox);

    // Eigene Akkordfolge
    customButton.setClickingTogglesState (true);
    customButton.setButtonText ("Eigene Folge");
    content.addAndMakeVisible (customButton);
    customAttachment = std::make_unique<APVTS::ButtonAttachment> (processor.apvts, "eigeneFolge", customButton);
    infoButton.setButtonText ("Wendungsinfo"); infoButton.setName ("Wendungsinfo");
    infoButton.setTooltip (u8 ("Harmonische Wendungen des gewählten Stils: Akkorde, Muster und musikalische Bezüge."));
    infoButton.onClick = [this] { showWendungInfo(); }; content.addAndMakeVisible (infoButton);
    editButton.setButtonText (u8 ("…"));
    editButton.setName ("Bearbeiten");
    harmonyLockButton.setButtonText (u8 ("HARMONIE HALTEN"));
    harmonyLockButton.setComponentID("harmony-lock");
    harmonyLockButton.setClickingTogglesState (true);
    content.addAndMakeVisible (harmonyLockButton);
    harmonyLockAttachment = std::make_unique<APVTS::ButtonAttachment> (processor.apvts, "harmonyLock", harmonyLockButton);
    harmonyLockButton.setTooltip(u8("Die aktuelle Akkordfolge samt Farben und harmonischen Komponenten halten. Die Folge läuft weiter; XYZ verändert ihre Ausgestaltung. Tonart transponiert gebundene Katalogfolgen; eigene Grundtöne bleiben absolut; Stilwechsel oder Bearbeitung einer eigenen Folge bindet deren neues Material."));
    editButton.onClick = [this] { slots.setVisible (! slots.isVisible()); if (slots.isVisible()) slots.toFront (false); };
    content.addAndMakeVisible (editButton);
    for (int i = 0; i < stromscore::kMaxChords; ++i)
    {
        const juce::String n (i + 1);
        slots.root[i].addItemList (StromscoreProcessor::slotRootNames(), 1);
        slots.type[i].addItemList (StromscoreProcessor::slotTypeNames(), 1);
        slots.bars[i].addItemList (StromscoreProcessor::slotBarNames(), 1);
        slotAttachment[3 * i] = std::make_unique<APVTS::ComboBoxAttachment> (processor.apvts, "slotRoot" + n, slots.root[i]);
        slotAttachment[3 * i + 1] = std::make_unique<APVTS::ComboBoxAttachment> (processor.apvts, "slotType" + n, slots.type[i]);
        slotAttachment[3 * i + 2] = std::make_unique<APVTS::ComboBoxAttachment> (processor.apvts, "slotBars" + n, slots.bars[i]);
        slots.root[i].setTooltip (u8 ("Grundton des Akkords (unabhängig von TONART)."));
        slots.type[i].setTooltip (u8 ("Art des Akkords."));
        slots.bars[i].setTooltip (u8 ("Länge in Takten. „–“ lässt den Platz aus."));
    }
    slots.doneButton.setButtonText ("Fertig");
    slots.doneButton.onClick = [this] { slots.setVisible (false); };
    slots.setVisible (false);
    content.addChildComponent (slots);

    ccButton.onClick = [this] { showCcMenu(); };
    content.addAndMakeVisible (ccButton);
    updateCcButton();

    previewButton.setButtonText (u8 ("Vorhören"));
    previewButton.setClickingTogglesState (true);
    content.addAndMakeVisible (previewButton);
    previewAttachment = std::make_unique<APVTS::ButtonAttachment> (processor.apvts, "preview", previewButton);
    previewButton.setVisible(false);
    content.addAndMakeVisible (chordDisplay);
    // Balken in der Akkord-Anzeige: ziehen wie im Stimmungsfeld
    chordDisplay.onBarStart = [this] (int axis) { if (axis < 2) processor.beginManualPosition(); barAxisGesture=expressionAxis(axis);barAxisGesture->beginGesture(); };
    chordDisplay.onBar = [this] (int axis, float v) { (barAxisGesture?barAxisGesture:expressionAxis(axis))->setValueAsPartOfGesture (v); };
    chordDisplay.onBarEnd = [this] (int axis) { if(barAxisGesture){barAxisGesture->endGesture();barAxisGesture=nullptr;} };

    // Ebenen
    static const int firstOut[stromscore::kNumLayers] = { stromscore::OutPadLong, stromscore::OutBassLong, stromscore::OutArp, stromscore::OutTupfer, stromscore::OutCounter, stromscore::OutMelody };
    for (int i = 0; i < stromscore::kNumLayers; ++i)
    {
        auto& lv = layers[i];
        const juce::String n (i + 1);
        lv.title = u8 (kLayerTitle[i]);
        lv.index = i;
        const bool two = i == stromscore::kFlaeche || i == stromscore::kBass || i == stromscore::kAkzent;
        lv.numLamps = two ? 2 : 1;
        lv.setTooltip (u8 (kLayerTip[i]));

        // MIDI-Kanaele
        for (int c = 0; c < (two ? 2 : 1); ++c)
        {
            const int o = firstOut[i] + c;
            lv.chanBox[c].addItemList (StromscoreProcessor::channelNames(), 1);
            lv.chanBox[c].setVisible (true);
            channelAttachment[o] = std::make_unique<APVTS::ComboBoxAttachment> (processor.apvts, "kanal" + juce::String (o + 1), lv.chanBox[c]);
        }
        if (i == stromscore::kFlaeche || i == stromscore::kBass)
        {
            lv.rowLabel[0] = "Lang"; lv.rowLabel[1] = "Kurz";
            const auto what = i == stromscore::kFlaeche ? u8 ("gehaltene Akkorde") : u8 ("Gehalten, Halbe und Orgelpunkt");
            lv.chanBox[0].setTooltip (u8 ("MIDI-Kanal für die langen Töne: ") + what + u8 (". Zum Beispiel ein Sustain-Patch."));
            lv.chanBox[1].setTooltip (u8 ("MIDI-Kanal für die kurzen Töne: alle übrigen Muster. Zum Beispiel ein Staccato- oder Spiccato-Patch. Derselbe Kanal wie bei „Lang“: alles auf einem Instrument."));
        }
        else if (i == stromscore::kAkzent)
        {
            lv.rowLabel[0] = "Tupfer"; lv.rowLabel[2] = "Stich";
            lv.chanBox[0].setTooltip (u8 ("MIDI-Kanal für den Tupfer: einzelne kurze hohe Töne, etwa Celesta, Glocken oder Pizzicato."));
            lv.chanBox[1].setTooltip (u8 ("MIDI-Kanal für den Stich: ein einzelner kurzer Schlag, etwa Pauke, große Trommel, Klavier oder Synth-Stab. Derselbe Kanal wie beim Tupfer: beide Akzente auf einem Instrument."));
        }
        else
        {
            lv.rowLabel[0] = "Kanal";
            lv.chanBox[0].setTooltip (u8 ("MIDI-Kanal dieser Ebene. Mehrere Ebenen dürfen sich einen Kanal teilen, etwa alles auf Kanal 1 für ein einziges Klavier."));
        }

        lv.octBox.addItemList (StromscoreProcessor::octaveNames(), 1);
        lv.octBox.setTooltip (u8 ("Oktavlage dieser Ebene."));
        octaveAttachment[i] = std::make_unique<APVTS::ComboBoxAttachment> (processor.apvts, "oct" + n, lv.octBox);

        // Tonumfang: je Ebene, beim Akzent getrennt fuer Tupfer und Stich
        const int r0 = i==stromscore::kMelodie?6:i;
        lv.rangeButton.setVisible (true);
        lv.rangeButton.setName ("Umfang" + juce::String (r0 + 1));
        lv.rangeButton.onClick = [this, r0] { showRangePanel (r0); };
        lv.rangeButton.setTooltip (u8 ("Tonumfang: auf den spielbaren Bereich des Instruments begrenzen, mit Vorlagen und Anlernen per Keyboard."));
        if (i == stromscore::kAkzent)
        {
            lv.rangeButton.setTooltip (u8 ("Tonumfang des Tupfers: auf den spielbaren Bereich des Instruments begrenzen, mit Vorlagen und Anlernen per Keyboard."));
            lv.rangeButton2.setTooltip (u8 ("Ton des Stichs: Fest auf einer Taste (Vorgabe, für ein perkussives Sample) oder Grundton des Akkords mit eigenem Tonumfang. Im Fenster lässt sich die Taste anlernen und anhören."));
            lv.rangeButton2.setVisible (true);
            lv.rangeButton2.setName ("Umfang6");
            lv.rangeButton2.onClick = [this] { showRangePanel (5); };
        }

        lv.muteButton.setButtonText ("M");
        lv.soloButton.setButtonText ("S");
        lv.soloButton.setClickingTogglesState (true);
        lv.muteButton.setClickingTogglesState (true);
        lv.soloButton.setTooltip (u8 ("Solo: nur diese Ebene spielt (mehrere Ebenen können gleichzeitig solo sein)."));
        lv.muteButton.setTooltip (u8 ("Mute: diese Ebene schweigt."));
        soloAttachment[i] = std::make_unique<APVTS::ButtonAttachment> (processor.apvts, "solo" + n, lv.soloButton);
        muteAttachment[i] = std::make_unique<APVTS::ButtonAttachment> (processor.apvts, "mute" + n, lv.muteButton);
        lv.intensity.setSliderStyle (juce::Slider::LinearBar);
        lv.intensity.setTextValueSuffix ("");
        intensityAttachment[i] = std::make_unique<APVTS::SliderAttachment> (processor.apvts, "intensitaet" + n, lv.intensity);
        lv.intensity.textFromValueFunction = [this, i] (double v)
        {
            const int p = juce::roundToInt (v * 100.0);
            auto t = u8 ("Intensität ") + (p > 0 ? juce::String ("+") : p < 0 ? u8 ("−") : u8 ("±")) + juce::String (std::abs (p)) + " %";
            if (layers[i].entry.isNotEmpty()) t << u8 (" · ") << layers[i].entry;
            return t;
        };
        lv.intensity.updateText();
        lv.intensity.setDoubleClickReturnValue (true, 0.0);
        lv.intensity.setTooltip (u8 ("Intensität nur für diese Ebene, zusätzlich zum Stimmungsfeld. Mitte: wie das Feld. Weniger: dünner, bis zu langen Tönen. Mehr: dichter, bis zu durchgehenden Achteln; die Ebene setzt dann auch bei ruhiger Stimmung ein. Hinter dem Wert steht, ab wann die Ebene gerade einsetzt. Doppelklick: Mitte."));
        if (i < 3)
        {
            lv.followButton.setVisible (true);
            lv.followButton.setClickingTogglesState (true);
            lv.followButton.onStateChange = [this, i]
            { layers[i].followButton.setButtonText (layers[i].followButton.getToggleState() ? u8 ("folgt den Akkorden") : u8 ("bleibt auf Grundakkord")); };
            lv.followButton.setTooltip (u8 ("Ein: die Ebene folgt den Akkordwechseln. Aus: sie bleibt auf dem Grundakkord der Tonart, zum Beispiel ein durchlaufender Arp oder ein Bass auf dem Grundton."));
            followAttachment[i] = std::make_unique<APVTS::ButtonAttachment> (processor.apvts, "follow" + juce::String (i + 1), lv.followButton);
            lv.combo1.setVisible (true);
            lv.rowLabel[2] = "Muster";
        }
        content.addAndMakeVisible (lv);
    }
    layers[2].rowLabel[1] = "Tempo";
    layers[4].legatoButton.setVisible (true);
    layers[4].legatoButton.setClickingTogglesState (true);
    layers[4].legatoButton.setTooltip (u8 ("An: jeder Ton klingt bis zum nächsten und überlappt ihn um eine Sechzehntelnote, so spielen Legato-Patches gebunden. Aus: die Töne setzen kurz vor dem nächsten ab."));
    legatoAttachment = std::make_unique<APVTS::ButtonAttachment> (processor.apvts, "legato", layers[4].legatoButton);
    layers[4].rowLabel[1] = "Linie";
    layers[4].legatoButton.setButtonText ("Legato");
    layers[4].motifButton.setVisible (true);
    layers[4].motifButton.setClickingTogglesState (true);
    layers[4].motifButton.setButtonText ("Motiv");
    layers[4].motifButton.setTooltip (u8 ("Gespieltes Motiv merken und im passenden harmonischen und rhythmischen Kontext wieder aufnehmen. 80s Pop-Rock verwendet sein vorhandenes Hook-Verfahren. Ein musikalischer Neubeginn leert die Motivgeschichte; einfaches Anhalten und Fortsetzen erhält gültige Motive."));
    motifAttachment = std::make_unique<APVTS::ButtonAttachment> (processor.apvts, "motiv", layers[4].motifButton);
    auto& melody=layers[stromscore::kMelodie];
    melody.rowLabel[1]="Linie";
    melody.legatoButton.setVisible(true);melody.legatoButton.setClickingTogglesState(true);melody.legatoButton.setButtonText("Legato");
    melody.motifButton.setVisible(true);melody.motifButton.setClickingTogglesState(true);melody.motifButton.setButtonText("Motiv");
    melody.legatoButton.setComponentID("melodieLegato");melody.motifButton.setComponentID("melodieMotiv");
    melody.legatoButton.setTooltip(u8("Eigene Melodie-Phrasierung: gebundene Gates bei Legato, sonst kurze Abstaende. Monophones Ziel: keine zusaetzlichen Notenueberlappungen."));
    melody.motifButton.setTooltip(u8("An: gespeichertes Motiv mit Wiederkehr und Variation. Aus: harmonische Linie ohne gezielte Motivwiederkehr."));
    melodyEnabledButton.setComponentID("melodie");
    melodyEnabledButton.setButtonText("Aktiv");melodyEnabledButton.setClickingTogglesState(true);melody.addAndMakeVisible(melodyEnabledButton);
    melodyAttachment=std::make_unique<APVTS::ButtonAttachment>(processor.apvts,"melodie",melodyEnabledButton);
    melodyLegatoAttachment=std::make_unique<APVTS::ButtonAttachment>(processor.apvts,"melodieLegato",melody.legatoButton);
    melodyMotifAttachment=std::make_unique<APVTS::ButtonAttachment>(processor.apvts,"melodieMotiv",melody.motifButton);

    // Szene: Aufbau, Einstieg, Wurf, Haerte, Laenge, Ende
    auto small = [this] (juce::Label& l, const juce::String& t)
    {
        l.setText (t, juce::dontSendNotification);
        l.setJustificationType (juce::Justification::centredLeft);
        l.setFont (juce::FontOptions (11.5f));
        content.addAndMakeVisible (l);
    };
    small (sceneLabel, "SZENE"); small (driveLabel, "FAHRT");
    small (entryLabel, "Einstieg"); small (lengthLabel, u8 ("Länge")); small (endLabel, "Ende");
    small (startLabel, "Start"); small (durLabel, "Dauer"); small (curveLabel, "Kurve");
    small (sceneStatus, {});
    sceneStatus.setFont (juce::FontOptions (12.0f));
    sceneStatus.setMinimumHorizontalScale (0.75f);
    for (auto* b : { &sceneButton, &driveButton }) { b->setClickingTogglesState (true); content.addAndMakeVisible (b); }
    sceneButton.setButtonText ("Aufbau");
    driveButton.setButtonText ("Fahrt");
    sceneAttachment = std::make_unique<APVTS::ButtonAttachment> (processor.apvts, "aufbau", sceneButton);
    driveAttachment = std::make_unique<APVTS::ButtonAttachment> (processor.apvts, "fahrt", driveButton);
    diceButton.setButtonText (u8 ("Neu würfeln"));
    diceButton.onClick = [this]
    {
        if (auto* prm = processor.apvts.getParameter ("wurf"))
        {
            const int now = juce::roundToInt (processor.apvts.getRawParameterValue ("wurf")->load());
            prm->beginChangeGesture();
            prm->setValueNotifyingHost (prm->convertTo0to1 ((float) ((now + 1) % 10000)));
            prm->endChangeGesture();
        }
    };
    content.addAndMakeVisible (diceButton);
    auto box = [this] (juce::ComboBox& b, const juce::StringArray& items, std::unique_ptr<APVTS::ComboBoxAttachment>& att, const char* id)
    {
        b.addItemList (items, 1);
        content.addAndMakeVisible (b);
        att = std::make_unique<APVTS::ComboBoxAttachment> (processor.apvts, id, b);
    };

    box (entryBox, StromscoreProcessor::entryNames(), entryAttachment, "einstieg");

    box (endBox, StromscoreProcessor::endingNames(), endAttachment, "ende");


    box (curveBox, StromscoreProcessor::curveNames(), curveAttachment, "fahrtKurve");
    auto number = [this](int i, juce::ComboBox& b, const char* id, bool unlimited, std::initializer_list<int> choices)
    {
        content.addAndMakeVisible(b); b.setEditableText(true); b.setComponentID(id);
        if(unlimited)b.addItem("unbegrenzt",1);
        for(int n:choices)b.addItem(juce::String(n)+(n==1?" Takt":" Takte"),n+1);
        numberAttachment[i]=std::make_unique<juce::ParameterAttachment>(*processor.apvts.getParameter(id),[&b,unlimited](float f){int n=juce::roundToInt(f);b.setText(unlimited&&n==0?juce::String("unbegrenzt"):juce::String(n),juce::dontSendNotification);},nullptr);
        b.onChange=[this,i,&b,unlimited]{auto t=b.getText().trim().replace(" Takte","").replace(" Takt","");
            if(unlimited&&t=="unbegrenzt"){numberAttachment[i]->setValueAsCompleteGesture(0);return;}
            if(t.isEmpty()||t.length()>4||!t.containsOnly("0123456789")){numberAttachment[i]->sendInitialUpdate();return;}
            int n=t.getIntValue();if(n<(unlimited?0:1)||n>4096){numberAttachment[i]->sendInitialUpdate();return;}
            numberAttachment[i]->setValueAsCompleteGesture((float)n);};
        b.setTooltip(u8("Ganze Takte direkt eingeben (1–4096) oder Vorgabe wählen. Länge 0 = unbegrenzt; Fahrtstart 1 = erster Takt."));
        numberAttachment[i]->sendInitialUpdate();
    };
    number(0,buildBox,"aufbauTakte",false,{4,8,16});
    number(1,lengthBox,"szenenLaenge",true,{8,16,24,32,48,64});
    number(2,startBox,"fahrtStart",false,{1,5,9,17,33});
    number(3,durBox,"fahrtTakte",false,{4,8,16,32});
    content.addAndMakeVisible(finishButton);finishButton.setButtonText("Szene beenden");finishButton.setClickingTogglesState(true);
    finishButton.setTooltip(u8("Automatisierbarer Endauslöser. Hart: Schlussschlag; offen: Abbruch; ausklingend: zwei Takte Schlussphase. Zurücksetzen allein startet nicht neu. Vor einem neuen Szenenstart ausschalten."));
    finishAttachment=std::make_unique<APVTS::ButtonAttachment>(processor.apvts,"szeneBeenden",finishButton);
    hardness.setSliderStyle (juce::Slider::LinearBar);
    content.addAndMakeVisible (hardness);
    hardnessAttachment = std::make_unique<APVTS::SliderAttachment> (processor.apvts, "haerte", hardness);
    hardness.textFromValueFunction = [] (double v)
    {
        const int p = juce::roundToInt (v * 100.0);
        return u8 ("Härte ") + juce::String (p) + " %" + (p < 40 ? u8 (" · weich") : p > 60 ? u8 (" · hart") : juce::String());
    };
    hardness.updateText();
    hardness.setDoubleClickReturnValue (true, 0.5);

    sceneButton.setTooltip (u8 ("Aufbau: Eine neue musikalische Aufführung beginnt mit dem Einstieg; einfaches Anhalten und Fortsetzen behält den bisherigen Aufbau. Zuerst spielt nur die Ebene des Einstiegs, die anderen folgen nacheinander auf Taktgrenzen, bis nach der eingestellten Zahl von Takten alles da ist. Dabei wird die Musik dichter. Aus: alle Ebenen setzen gleich ein."));
    buildBox.setTooltip (u8 ("Wie lange der Aufbau dauert: 4, 8 oder 16 Takte bis alle Ebenen spielen."));
    entryBox.setTooltip (u8 ("Womit die Szene beginnt: ein leiser Akkord der Fläche, ein Bass-Schlag, ein Puls in Vierteln, das Arpeggio, ein Akzent in der Stille, die Gegenstimme oder alles zugleich. Danach folgen die verwandten Ebenen. Auto würfelt passend zu Genre und Stimmung, nur aus Ebenen, die gerade spielen können."));
    diceButton.setTooltip (u8 ("Neuer Wurf für den nächsten Szenenstart: Einstieg bei Auto und Motiv der Gegenstimme. Die laufende Szene behält ihren Wurf. Vorhören aus/ein oder DAW neu starten. Gleicher Wurf, gleiches Ergebnis; mit Projekt gespeichert."));
    hardness.setTooltip (u8 ("Wie die Ebenen einsetzen. Unter 50 % weich eingeblendet (ganz links über zwei Takte), über 50 % mit einem kräftigen ersten Anschlag. Gilt auch, wenn eine Ebene mit steigender Intensität dazukommt. Doppelklick: Mitte."));
    lengthBox.setTooltip (u8 ("Länge der Szene ab dem Start der Wiedergabe. Unbegrenzt: die Musik läuft weiter. Mit Länge endet sie nach dieser Zahl von Takten, wie unter „Ende“ eingestellt."));
    endBox.setTooltip (u8 ("Hart: Bis zum Schluss spielen alle Ebenen, im letzten Takt zieht sich der Bass zurück und ein Stich kündigt an, dann ein kurzer, kräftiger Schlag und Stille. Ausklingend: Die Ebenen gehen nacheinander, was zuletzt kam, zuerst; die erste Ebene klingt bis zum Ende. Offen: Die Musik wird zum Schluss noch dichter und bricht dann ohne Schlussschlag ab."));
    driveButton.setTooltip (u8 ("Fahrt von A nach B: Die Musik wandert selbst vom Punkt im Feld (A) zum Ziel (B). Links setzt/zieht immer A und übernimmt manuell, rechts setzt/zieht immer B, ohne die Fahrt zu starten. B wird im Projekt gespeichert. Rechts-Doppelklick ins Feld blendet B bei ausgeschalteter Fahrt aus; Rechtsklick oder Fahrt einschalten zeigt es wieder. Während der Hinfahrt führt ein geändertes B ohne Positionssprung zum neuen Ziel. Führt die Fahrt nach oben, bereitet die Musik das Ziel vor: Der Bass zieht sich zurück, ein Stich kündigt an, am Ziel setzen alle Ebenen kräftig ein. Am Ziel wird B zum neuen A und die Fahrt schaltet sich aus; unterwegs ausgeschaltet bleibt die Musik, wo sie gerade ist."));
    startBox.setTooltip (u8 ("Wann die Fahrt beginnt, gezählt ab dem Start der Wiedergabe."));
    durBox.setTooltip (u8 ("Wie lange die Fahrt von A nach B dauert."));
    curveBox.setTooltip (u8 ("Gleichmäßig; erst langsam, dann schnell; in vier Stufen; oder hin und zurück (zur Mitte der Dauer bei B, am Ende wieder bei A)."));
    sceneStatus.setTooltip (u8 ("Stand der Szene: Takt seit dem Start der Wiedergabe, Einstieg, Aufbau, Fahrt und wie viele Takte bis zum Ende bleiben. Ganze Taktzahlen lassen sich direkt eingeben."));

    for (int a = 0; a < 2; ++a)
        targetAttachment[a] = std::make_unique<juce::ParameterAttachment> (*processor.apvts.getParameter (a == 0 ? "fahrtX" : "fahrtY"),
            [this, a] (float v) { (a == 0 ? pad.bx : pad.by) = v; pad.repaint(); }, nullptr);
    for (auto& t : targetAttachment) t->sendInitialUpdate();
    pad.route=processor.currentSettings().route;
    pad.mayEditRoute=[this]{return !processor.currentSettings().drive;};
    pad.onRoute=[this](const stromscore::DrivePath& p){
        auto set=[this](const juce::String& id,float value){auto* a=processor.apvts.getParameter(id);if(std::abs(a->convertFrom0to1(a->getValue())-value)<1e-6f)return;a->beginChangeGesture();a->setValueNotifyingHost(a->convertTo0to1(value));a->endChangeGesture();};
        for(int i=0;i<4;++i){set("weg"+juce::String(i)+"X",p.points[(size_t)i].x);set("weg"+juce::String(i)+"Y",p.points[(size_t)i].y);}
        for(int i=0;i<5;++i){set("bogen"+juce::String(i)+"X",p.bends[(size_t)i].x);set("bogen"+juce::String(i)+"Y",p.bends[(size_t)i].y);}
        set("wegpunkte",(float)p.count);
    };
    pad.targetPending = processor.targetSet.load();
    pad.onSetTarget = [this] { processor.markTargetSet(); pad.targetPending = true; pad.repaint(); };
    pad.onHideTarget = [this] (float previousX, float previousY)
    {
        if (processor.currentSettings().drive) return false;
        // Undo the first click's target move; a double click only changes visibility.
        targetAttachment[0]->setValueAsCompleteGesture (previousX);
        targetAttachment[1]->setValueAsCompleteGesture (previousY);
        processor.markTargetSet (false);
        return true;
    };
    pad.onDragStartB = [this] { targetAttachment[0]->beginGesture(); targetAttachment[1]->beginGesture(); };
    pad.onDragB = [this] (float nx, float ny) { targetAttachment[0]->setValueAsPartOfGesture (nx); targetAttachment[1]->setValueAsPartOfGesture (ny); };
    pad.onDragEndB = [this] { targetAttachment[0]->endGesture(); targetAttachment[1]->endGesture(); };
    layers[0].combo1.addItemList (StromscoreProcessor::padPatternNames(), 1);
    layers[1].combo1.addItemList (StromscoreProcessor::bassPatternNames(), 1);
    layers[2].combo1.addItemList (StromscoreProcessor::arpFigureNames(), 1);
    layers[2].combo2.addItemList (StromscoreProcessor::arpRateNames(), 1);
    layers[2].combo2.setVisible (true);
    patternAttachment[0] = std::make_unique<APVTS::ComboBoxAttachment> (processor.apvts, "padPattern", layers[0].combo1);
    patternAttachment[1] = std::make_unique<APVTS::ComboBoxAttachment> (processor.apvts, "bassPattern", layers[1].combo1);
    patternAttachment[2] = std::make_unique<APVTS::ComboBoxAttachment> (processor.apvts, "arpFigure", layers[2].combo1);
    patternAttachment[3] = std::make_unique<APVTS::ComboBoxAttachment> (processor.apvts, "arpRate", layers[2].combo2);
    layers[0].combo1.setTooltip (u8 ("Muster der Fläche. Auto: wie es zur Wendung passt."));
    layers[1].combo1.setTooltip (u8 ("Muster des Basses. Auto: wie es zur Wendung passt, sehr ruhig gehalten, sehr aufgewühlt mindestens Achtel."));
    layers[2].combo1.setTooltip (u8 ("Figur des Arps. Auto: wie es zur Wendung passt."));
    layers[2].combo2.setTooltip (u8 ("Tempo des Arps. Auto: ruhig Viertel, mittel Achtel, aufgewühlt Sechzehntel."));
    for (auto& lv : layers) lv.resized();

    themeButton.onClick = [this]
    {
        theme = theme.dark ? lightTheme() : darkTheme();
        processor.uiTheme.store (theme.dark ? 0 : 1);
        processor.updateHostDisplay (juce::AudioProcessorListener::ChangeDetails{}.withNonParameterStateChanged (true));
        applyTheme();
    };
    content.addAndMakeVisible (themeButton);

    helpButton.setButtonText ("?");
    helpButton.setComponentID("help-button");
    helpButton.setTooltip (u8 ("Hilfe: Einrichten und was machen die Regler?"));
    helpButton.onClick = [this] { setDrumView(false);helpScroll.setVisible (! helpScroll.isVisible()); };
    content.addAndMakeVisible (helpButton);

    helpText.tooltips.setToggleState(StromscoreUiPreferences::instance().tooltipsEnabled(),juce::dontSendNotification);
    helpText.tooltips.onClick=[this]{StromscoreUiPreferences::instance().setTooltipsEnabled(helpText.tooltips.getToggleState());};
    helpScroll.setViewedComponent (&helpText, false);
    helpScroll.setScrollBarsShown (true, false);
    helpScroll.setVisible (false);
    content.addChildComponent (helpScroll);

    pad.setTooltip (u8 ("Stimmungsfeld: waagerecht die Färbung (dunkel bis hell), senkrecht die Intensität (ruhig bis aufgewühlt), Mausrad: Unruhe (Ring um den Punkt). Rechtsklick setzt B; Rechts-Doppelklick blendet B ohne laufende Fahrt aus. Die fünf kleinen Lichter am Punkt zeigen, welche Ebenen gerade spielen. Automatisierbar, auch per CC."));
    changeBox.setTooltip (u8 ("Wann eine neue Wendung einsetzt, wenn du den Punkt deutlich bewegst: am nächsten Schlag, am nächsten Takt, alle 2 oder alle 4 Takte."));
    customButton.setTooltip (u8 ("An: deine eigene Akkordfolge statt der Wendungen. Die Akkorde bleiben fest, Figuren und Muster kommen von der Wendung, die am Punkt im Feld liegt."));
    editButton.setTooltip (u8 ("Eigene Akkordfolge bearbeiten: bis zu acht Akkorde mit Grundton, Art und Länge."));
    keyBox.setTooltip (u8 ("Grundton der Tonart."));
    meterBox.setTooltip (u8 ("Taktart: vom Projekt übernehmen oder fest einstellen. Ungerade Takte bekommen eigene Betonungen."));
    swing.setTooltip (u8 ("Verschiebt die Zwischen-Achtel nach hinten, bis zum Triolen-Gefühl."));
    previewButton.setTooltip (u8 ("Einfacher Testklang im Plugin. Spielt auch ohne Wiedergabe mit eigener Uhr (nur der Testklang, kein MIDI)."));
    chordDisplay.setTooltip (u8 ("Der klingende Akkord, darunter die Wendung (acht Takte) oder deine eigene Folge und ihre Akkorde. Unten Färbung, Intensität und Unruhe: Die Balken lassen sich mit der Maus ziehen. Ab 80 % Unruhe, wo der Riss einsetzt, wird der Balken rot."));

    for(auto* c:std::initializer_list<juce::Component*>{&drumsLabel,&drumMuteButton,&drumSoloButton,&drumLamp})content.addAndMakeVisible(c);
    drumsLabel.setComponentID("drum-monitor-label");drumsLabel.setBorderSize(juce::BorderSize<int>(0));drumsLabel.setText("DRUMS",juce::dontSendNotification);drumsLabel.setFont(juce::FontOptions(12.f,juce::Font::bold));
    drumMuteButton.setButtonText("M");drumSoloButton.setButtonText("S");
    drumMuteButton.setClickingTogglesState(true);drumSoloButton.setClickingTogglesState(true);
    drumMuteButton.setComponentID("drum-global-mute");drumSoloButton.setComponentID("drum-global-solo");drumLamp.setComponentID("drum-midi-activity");
    sceneStatus.setComponentID("scene-status");curveBox.setComponentID("fahrtKurve");driveButton.setComponentID("fahrt-button");
    drumMuteButton.setTooltip(u8("Drums vorübergehend stumm. Pattern und Host-Phase bleiben erhalten; Solo hat wie bisher Vorrang vor Gruppen-Mute."));
    drumSoloButton.setTooltip(u8("Drums gemeinsam mit anderen Solo-Rollen abhören. Aktiviert kein ausgeschaltetes Drum-Modul. Einzelspur-Mutes bleiben erhalten."));
    drumMuteAttachment=std::make_unique<APVTS::ButtonAttachment>(processor.apvts,"drumMute",drumMuteButton);
    drumSoloAttachment=std::make_unique<APVTS::ButtonAttachment>(processor.apvts,"drumSolo",drumSoloButton);

    content.addAndMakeVisible(sceneFoldButton);sceneFoldButton.setComponentID("scene-fold");
    sceneFoldButton.setTooltip(u8("SZENE / FAHRT ein- oder ausklappen. Nur Ansicht; laufende Szene und Fahrt bleiben unverändert. Persönliche Einstellung für alle Instanzen."));
    sceneFoldButton.onClick=[this]{setSceneExpanded(!sceneExpanded);};
    finishButton.setComponentID("scene-finish");
    // Reparent the existing body without changing any control's coordinates.
    std::vector<juce::Component*> body;
    for(int i=0;i<content.getNumChildComponents();++i){auto* c=content.getChildComponent(i);if(c!=&ccButton&&c!=&themeButton&&c!=&helpButton&&c!=&helpScroll)body.push_back(c);}
    content.addAndMakeVisible(musicBody);musicBody.setComponentID("music-body");musicBody.toBack();
    for(auto* c:body){const bool visible=c->isVisible();musicBody.addChildComponent(c);c->setVisible(visible);}
    content.addChildComponent(drumsView);content.addAndMakeVisible(drumButton);drumButton.setComponentID("drum-view-button");
    drumButton.onClick=[this]{setDrumView(!drumsView.isVisible());};
    drumButton.setTooltip("Drum-Editor oeffnen/schliessen. Orange: Drum-Ausgabe aktiv. EDIT: Editor sichtbar.");
    drumsView.onChange=[this]{drumButton.setToggleState(processor.drums.outputEnabled(),juce::dontSendNotification);};
    musicBody.addAndMakeVisible(rememberButton);musicBody.addAndMakeVisible(builderButton);
    rememberButton.setButtonText("MERKEN");rememberButton.setComponentID("remember-idea");builderButton.setButtonText("CUSTOM-FELD");builderButton.setComponentID("custom-view-button");
    rememberButton.setTooltip(u8("Die zuletzt tatsächlich gehörte Spielart sichern. Frühere Spielarten können im Custom Builder gewählt werden."));
    rememberButton.onClick=[this]{const bool ok=processor.rememberCurrent();rememberButton.setToggleState(ok,juce::dontSendNotification);rememberFeedback=45;rememberButton.setTooltip(ok?u8("Spielart gemerkt. Im Custom Builder platzieren."):u8("Noch keine gehörte Spielart verfügbar. Wiedergabe oder Vorhören starten."));};
    content.addChildComponent(customView);customView.onClose=[this]{customView.setVisible(false);setDrumView(false);};
    builderButton.onClick=[this]{helpScroll.setVisible(false);drumsView.setVisible(false);musicBody.setVisible(false);customView.refresh();customView.setVisible(true);customView.toFront(false);resizeForLayout();};
    setSceneExpanded(sceneExpanded,false);
    setDrumView(false);
    updateInterpretationStatus();
    applyTheme();
    const int savedW = processor.uiWidth.load();
    const int restoredW = juce::jlimit (kBaseW / 2, kBaseW * 3, savedW);
    setSize (restoredW, juce::roundToInt ((float) restoredW * (float) logicalHeight() / (float) kBaseW));
    sizeReady = true;
    startTimerHz (30);
}

int StromscoreEditor::logicalHeight()const
{return drumsView.isVisible()||customView.isVisible()?std::max(656,kBaseH+(sceneExpanded?60:0)):kBaseH+(sceneExpanded?60:0);}
void StromscoreEditor::resizeForLayout()
{
    const int height=logicalHeight();setResizeLimits(kBaseW/2,height/2,kBaseW*3,height*3);
    if(auto* c=getConstrainer())c->setFixedAspectRatio(double(kBaseW)/height);
    if(sizeReady){setSize(getWidth(),juce::roundToInt(float(getWidth())*height/kBaseW));resized();}
}
void StromscoreEditor::setSceneExpanded(bool expanded,bool persist)
{
    sceneExpanded=expanded;if(persist)StromscoreUiPreferences::instance().setSceneExpanded(expanded);
    sceneFoldButton.setButtonText(expanded?u8("▾ SZENE / FAHRT"):u8("▸ SZENE / FAHRT"));
    for(auto* c:std::initializer_list<juce::Component*>{&sceneLabel,&driveLabel,&entryLabel,&lengthLabel,&endLabel,&startLabel,&durLabel,&curveLabel,&sceneButton,&driveButton,&diceButton,&buildBox,&entryBox,&lengthBox,&startBox,&durBox,&curveBox,&hardness})c->setVisible(expanded);
    resizeForLayout();
}

void StromscoreEditor::setDrumView(bool visible)
{
    if(visible)helpScroll.setVisible(false);
    customView.setVisible(false);musicBody.setVisible(!visible);drumsView.setVisible(visible);
    drumButton.setButtonText(visible?u8("DRUM SEQ · EDIT"):"DRUM SEQ");
    drumButton.setToggleState(processor.drums.outputEnabled(),juce::dontSendNotification);
    if(visible){drumsView.refresh();drumsView.toFront(false);}
    resizeForLayout();
}

void StromscoreEditor::updateInterpretationStatus()
{
    using AS=stromscore::composition::AlternativeStatus;
    const auto state=static_cast<AS>(processor.alternativeStatus.load());
    const char* status=state==AS::searching?"PRÜFT":state==AS::waiting?"WARTET":state==AS::applied?"OK":state==AS::expired?"ZU SPÄT":state==AS::unavailable?"KEINE":state==AS::backUnavailable?"KEINE":state==AS::cancelled?"ABBRUCH":state==AS::stopped?"STARTEN":"";
    const char* detail=state==AS::searching?"Passende Alternative wird geprüft.":state==AS::waiting?"Die Entscheidung wartet auf ihren musikalischen Einsatz.":state==AS::applied?"Die Entscheidung wurde übernommen.":state==AS::expired?"Das geprüfte Einsatzfenster ist abgelaufen.":state==AS::unavailable?"Keine andere passende Interpretation gefunden.":state==AS::backUnavailable?"Die vorherige Entscheidung ist hier nicht zulässig.":state==AS::cancelled?"Die Auswahl wurde abgebrochen.":state==AS::stopped?"Für die Auswahl die Wiedergabe starten.":"Die musikalische Auswahl folgt Stil, Stimmung und bisheriger Entwicklung.";
    variationLabel.setText(status[0]?u8("SPIELART · ")+u8(status):juce::String("SPIELART"),juce::dontSendNotification);
    variationLabel.setTooltip(u8(detail));
    backButton.setEnabled(processor.alternativeHistory.load()>0);
}

StromscoreEditor::~StromscoreEditor() { if(midiExportJob)midiExportJob->stopThread(-1);midiExportJob.reset(); stopTimer(); closeOwnedCallout(); setLookAndFeel (nullptr); }

void StromscoreEditor::closeOwnedCallout()
{
    calloutWindow.reset();calloutContent.reset();
}

void StromscoreEditor::showOwnedCallout(std::unique_ptr<juce::Component> panel,juce::Rectangle<int> area)
{
    closeOwnedCallout();calloutContent=std::move(panel);
    calloutWindow=std::make_unique<juce::CallOutBox>(*calloutContent,area,&content);
    calloutWindow->enterModalState(true,nullptr,false);
}

void StromscoreEditor::updateCcButton()
{
    ccButton.setToggleState (processor.apvts.getRawParameterValue ("dynamikCc")->load() >= .5f, juce::dontSendNotification);
    ccButton.setButtonText ("MIDI / CC");
    ccButton.setTooltip (u8 ("MIDI-Eingang: Färbung, Intensität, Unruhe. Ausgabe: Controller-Zuordnung und CC-Bereiche je Kanal."));
}

juce::TextButton& StromscoreEditor::rangeButtonFor (int r)
{
    return r == 5 ? layers[stromscore::kAkzent].rangeButton2 : layers[r==6?stromscore::kMelodie:juce::jlimit (0, stromscore::kNumLayers - 1, r)].rangeButton;
}

void StromscoreEditor::showRangePanel (int r)
{
    auto panel = std::make_unique<RangePanel> (processor, r, theme.panel, theme.accent, theme.text, theme.dim);
    panel->setLookAndFeel (&look);
    auto& button = rangeButtonFor (r);
    showOwnedCallout(std::move(panel),content.getLocalArea(&button,button.getLocalBounds()));
}

void StromscoreEditor::updateRangeButtons()
{
    for (int r = 0; r < stromscore::kNumRanges; ++r)
    {
        const juce::String n (r + 1);
        bool on = processor.apvts.getRawParameterValue ("umfang" + n)->load() >= 0.5f;
        int lo = juce::roundToInt (processor.apvts.getRawParameterValue ("tief" + n)->load());
        int hi = juce::roundToInt (processor.apvts.getRawParameterValue ("hoch" + n)->load());
        if (lo > hi) std::swap (lo, hi);
        const auto range = StromscoreProcessor::noteName (lo) + u8 ("–") + StromscoreProcessor::noteName (hi);
        juce::String text = on ? range : juce::String ("Umfang");
        if (r == 5)   // Stich: fest auf einer Taste oder Grundton des Akkords
        {
            const bool fixed = juce::roundToInt (processor.apvts.getRawParameterValue ("stichModus")->load()) == 0;
            if (fixed) { text = "Fest: " + StromscoreProcessor::noteName (juce::roundToInt (processor.apvts.getRawParameterValue ("stichTon")->load())); on = true; }
            else text = on ? "Akkord " + range : u8 ("Akkord · Umfang");
        }
        auto& b = rangeButtonFor (r);
        if (b.getButtonText() != text) b.setButtonText (text);
        if (b.getToggleState() != on) b.setToggleState (on, juce::dontSendNotification);
    }
}

void StromscoreEditor::updateMidiLabel()
{
    const int bars = processor.exportBars.load();displayedExportBars=bars;
    midiDrag.label = "MIDI " + juce::String (bars)+(midiDrag.readyFile.existsAsFile()?u8(" ✓"):juce::String{});
    midiDrag.setTooltip (u8 ("Auf die DAW ziehen: neue Szene ab Takt 1, ") + juce::String (bars) + u8 (" Takte als MIDI-Datei mit den aktuellen Einstellungen, ohne frühere oder zukünftige Host-Automation. Eine Spur je Kanal; stumme Ebenen bleiben leer. Klick: 1 bis 4096 Takte eingeben und mit Enter bestätigen. Ziehen: Export im Hintergrund vorbereiten; nach dem Häkchen erneut in die DAW ziehen. Der vorbereitete Export bleibt ein Snapshot seiner damaligen Einstellungen. Ein neuer Klick bereitet einen neuen Export vor."));
    midiDrag.repaint();
}

void StromscoreEditor::showOutputCcRanges (int channel) { showCcRanges (channel, ccButton); }

void StromscoreEditor::showCcRanges (int channel, juce::Component& anchor)
{
    auto panel = std::make_unique<CcRangePanel> (processor, channel);
    showOwnedCallout(std::move(panel),content.getLocalArea(&anchor,anchor.getLocalBounds()));
}

void StromscoreEditor::showWendungInfo()
{
    const auto settings = processor.currentSettings();
    int genre = settings.genre;
    const auto profile=settings.profile;
    int index = processor.wendung.load();
    if (index < 0 || index >= stromscore::wendungCount (genre,profile)) index = stromscore::Generator::pick (settings, 0);
    auto panel = std::make_unique<WendungInfoPanel> (genre, index, settings.key,settings.profile);
    showOwnedCallout(std::move(panel),infoButton.getBounds());
}

void StromscoreEditor::showCcMenu()
{
    static const int common[] = { 1, 2, 4, 7, 11, 16, 17, 18, 19, 21, 71, 72, 73, 74, 75, 76, 77 };
    const char* axis[3] = { "Färbung", "Intensität", "Unruhe" };
    juce::PopupMenu menu;
    for (int a = 0; a < 3; ++a)
    {
        juce::PopupMenu sub;
        const int now = processor.ccNumber[a].load();
        sub.addItem (1000 * (a + 1), "aus", true, now == 0);
        for (int cc : common)
            sub.addItem (1000 * (a + 1) + cc, "CC " + juce::String (cc), true, now == cc);
        menu.addSubMenu (u8 (axis[a]) + " (" + (now > 0 ? "CC " + juce::String (now) : juce::String ("aus")) + ")", sub);
    }
    menu.addSeparator();
    menu.addItem (9999, u8 ("Vorgabe: 11 · 1 · 74"));
    menu.addSeparator();
    menu.addSectionHeader (u8 ("Ausgabe an die Spuren"));
    const bool dyn = processor.apvts.getRawParameterValue ("dynamikCc")->load() >= 0.5f;
    menu.addItem (8001, u8 ("CC-Ausgabe für alle Kanäle"), true, dyn);
    menu.addItem (8002, u8 ("Ausgang: CC-Bereiche …"));
    const char* outName[2] = { "Dynamik", "Ausdruck" };
    static const int outCommon[] = { 1, 2, 7, 11, 21 };
    for (int o = 0; o < 2; ++o)
    {
        juce::PopupMenu sub;
        const int now = processor.ccOut[o].load();
        sub.addItem (5000 + 1000 * o, "aus", true, now == 0);
        for (int cc : outCommon) sub.addItem (5000 + 1000 * o + cc, "CC " + juce::String (cc), true, now == cc);
        menu.addSubMenu (u8 (outName[o]) + " (" + (now > 0 ? "CC " + juce::String (now) : juce::String ("aus")) + ")", sub, dyn);
    }
    menu.addSeparator();
    menu.addItem(8200,u8("Vorhören · interner Testklang"),true,processor.apvts.getRawParameterValue("preview")->load()>=.5f);
    menu.addItem(8100,u8("STROMSCHLAG LIVE zulassen"),true,processor.liveEnabled());
    menu.addItem(8101,u8("LIVE-Verbindungsdaten …"));
    menu.showMenuAsync (juce::PopupMenu::Options().withTargetComponent (&ccButton), [safe = juce::Component::SafePointer<StromscoreEditor> (this)] (int r)
    {
        if (safe == nullptr) return;
        auto& processor = safe->processor;
        if (r == 0) return;
        if(r==8200){auto* p=processor.apvts.getParameter("preview");p->setValueNotifyingHost(p->getValue()>=.5f?0.f:1.f);return;}
        if (r == 9999) { processor.ccNumber[0].store (11); processor.ccNumber[1].store (1); processor.ccNumber[2].store (74); }
        else if(r==8100){processor.setLiveEnabled(!processor.liveEnabled());return;}
        else if(r==8101){juce::AlertWindow::showMessageBoxAsync(juce::MessageBoxIconType::InfoIcon,"STROMSCHLAG LIVE",processor.liveConnectionInfo());return;}
        else if (r == 8002) { safe->showOutputCcRanges(); return; }
        else if (r == 8001)
        {
            auto* p = processor.apvts.getParameter ("dynamikCc");
            p->beginChangeGesture(); p->setValueNotifyingHost (p->getValue() >= 0.5f ? 0.0f : 1.0f); p->endChangeGesture();
        }
        else if (r >= 5000 && r < 7000) processor.ccOut[(r - 5000) / 1000].store ((r - 5000) % 1000);
        else { const int a = r / 1000 - 1; if (a >= 0 && a < 3) processor.ccNumber[a].store (r % 1000); }
        processor.updateHostDisplay (juce::AudioProcessorListener::ChangeDetails{}.withNonParameterStateChanged (true));
        safe->updateCcButton();
    });
}

void StromscoreEditor::timerCallback()
{
    radioButton.setToggleState(processor.radio.active.load(),juce::dontSendNotification);
    if(displayedExportBars!=processor.exportBars.load()){++midiDrag.generation;midiDrag.readyFile=juce::File{};updateMidiLabel();}
    const auto captureMode=processor.midiCapture.mode.load(std::memory_order_acquire);
    auto take=processor.midiCapture.take();
    if(lastCapture!=take.get()){lastCapture=take.get();captureDrag.readyFile=juce::File{};++captureDrag.generation;}
    captureDrag.accent=captureMode==MidiCaptureSession::armed||captureMode==MidiCaptureSession::recording?theme.accent:take?juce::Colours::forestgreen:theme.accent;
    if(captureMode==MidiCaptureSession::armed)captureDrag.label=u8("● REC");
    else if(captureMode==MidiCaptureSession::recording)captureDrag.label=u8("■ REC");
    else if(take){const int seconds=int(take->seconds);captureDrag.label=(captureMode==MidiCaptureSession::full?"!":"")+juce::String(seconds/60)+":"+juce::String(seconds%60).paddedLeft('0',2);}
    else captureDrag.label="REC";
    if(take)captureDrag.setTooltip(u8("Mitschnitt: ")+juce::String(take->seconds,3)+u8(" Sekunden. Ziehen: MIDI vorbereiten; nach dem Häkchen erneut in die DAW ziehen. Klick: neue Aufnahme vorbereiten."));
    if(captureMode==MidiCaptureSession::full&&take&&warnedFullCapture!=take.get()){
        warnedFullCapture=take.get();juce::AlertWindow::showMessageBoxAsync(juce::MessageBoxIconType::WarningIcon,"MIDI REC",u8("Die begrenzte Aufnahmekapazität ist erreicht. Der bis hierhin vollständige Mitschnitt wurde mit sicheren Notenenden abgeschlossen und kann exportiert werden. Die Live-Musik läuft unverändert weiter."));
    }
    if(captureDrag.readyFile.existsAsFile())captureDrag.label+=u8(" ✓");
    captureDrag.repaint();
    capturePlay.waiting=processor.capturePlayback.engaged.load()&&!processor.capturePlayback.rendering.load();
    capturePlay.repaint();
    capturePlay.setButtonText(processor.capturePlayback.engaged.load()?u8("■"):u8("▶"));
    capturePlay.setEnabled(!processor.hostPlaying.load()&&(processor.capturePlayback.engaged.load()||(take&&captureMode!=MidiCaptureSession::armed&&captureMode!=MidiCaptureSession::recording)));

    helpText.tooltips.setToggleState(StromscoreUiPreferences::instance().tooltipsEnabled(),juce::dontSendNotification);
    if(rememberFeedback>0&&--rememberFeedback==0)rememberButton.setToggleState(false,juce::dontSendNotification);
    const bool isCustom=juce::roundToInt(processor.apvts.getRawParameterValue("komponist")->load())==stromscore::composition::customStyleIndex;
    const float displayedUnrest=processor.apvts.getRawParameterValue(isCustom?"customUnruhe":"unruhe")->load();if(pad.z!=displayedUnrest){pad.z=displayedUnrest;pad.repaint();}
    if(pad.customField!=isCustom||customUiRevision!=processor.customRevision.load()){
        pad.customField=isCustom;const auto l=processor.customLibrary();pad.customPoints=l.fields[l.active];customUiRevision=processor.customRevision.load();pad.repaint();
    }
    // A child ComboBox popup temporarily owns the foreground modal slot.
    // Keep our owned parent alive until it actually leaves the modal stack.
    if(calloutWindow&&!calloutWindow->isCurrentlyModal(false))closeOwnedCallout();
    updateInterpretationStatus();
    drumButton.setToggleState(processor.drums.outputEnabled(),juce::dontSendNotification);
    const float drumPulse=processor.drumActivity.exchange(0.0f);
    drumLamp.activity=processor.drumOutputAudible()?std::max(drumPulse,drumLamp.activity*.88f):0.f;drumLamp.repaint();
    const bool ccEnabled = processor.apvts.getRawParameterValue ("dynamikCc")->load() >= .5f;
    if (ccButton.getToggleState() != ccEnabled) ccButton.setToggleState (ccEnabled, juce::dontSendNotification);
    const bool wantsDark = processor.uiTheme.load() != 1;
    if (theme.dark != wantsDark) { theme = wantsDark ? darkTheme() : lightTheme(); applyTheme(); }
    const int width = processor.uiWidth.load();
    if(sceneExpanded!=StromscoreUiPreferences::instance().sceneExpanded())setSceneExpanded(StromscoreUiPreferences::instance().sceneExpanded(),false);
    const int wantedHeight=juce::roundToInt(float(width)*logicalHeight()/kBaseW);
    if(getWidth()!=width||getHeight()!=wantedHeight)setSize(width,wantedHeight);

    // Akkord-Anzeige
    const int w = processor.wendung.load();
    const int key = juce::roundToInt (processor.apvts.getRawParameterValue ("key")->load());
    auto settings = processor.currentSettings();
    if(settings.customField){stromscore::selectStyle(settings,static_cast<stromscore::composition::ProfileId>(processor.profileInUse.load()));const auto played=processor.customMaterialInUse();if(played.valid()){stromscore::selectStyle(settings,played.idea.profile);settings.favorite=played;settings.x=played.x;settings.y=played.y;settings.harmonyLock=true;settings.lockedHarmony=played.harmony;
        if(played.harmony.custom&&!settings.custom){settings.custom=true;for(int i=0;i<stromscore::kMaxChords;++i)if(i<played.harmony.count){const auto& c=played.harmony.chords[i];settings.customChords[i]={(c.root+settings.key)%12,c.type,c.bars};}else settings.customChords[i].bars=0;
            for(int i=0;i<settings.lockedHarmony.count;++i){auto& c=settings.lockedHarmony.chords[i];c.root=(c.root+settings.key)%12;if(c.bass>=0)c.bass=(c.bass+settings.key)%12;}}
        }}
    const int gen = processor.genreInUse.load();
    chordDisplay.playing = w >= 0 && (w == stromscore::kCustomWendung || w < stromscore::wendungCount (gen,settings.profile));
    chordDisplay.meter = u8 ("Takt ") + juce::String (processor.meterNum.load()) + "/" + juce::String (processor.meterDen.load());
    {
        int total = 0;
        for (const auto& c : settings.customChords) total += c.bars;
        slots.totalText = total > 0 ? u8 ("Länge der Folge: ") + juce::String (total) + (total == 1 ? " Takt" : " Takte")
                                    : u8 ("Alle Plätze leer: es spielt der Grundakkord der Tonart.");
        if (slots.isVisible()) slots.repaint();
    }
    if (chordDisplay.playing)
    {
        const auto custom = stromscore::customWendung (settings);
        auto wd = w == stromscore::kCustomWendung ? custom : stromscore::wendungAt (gen, w,settings.profile);
        wd=stromscore::preparedColour(wd,settings.z);
        if(settings.harmonyLock&&settings.lockedHarmony.valid&&settings.lockedHarmony.profile==settings.profile&&settings.lockedHarmony.source==wd.id){wd.n=settings.lockedHarmony.count;for(int i=0;i<wd.n;++i){auto c=settings.lockedHarmony.chords[static_cast<size_t>(i)];if(settings.lockedHarmony.custom){c.root=(c.root-settings.key+12)%12;if(c.bass>=0)c.bass=(c.bass-settings.key+12)%12;}wd.ch[i]=c;}}
        auto withComponents=[&](juce::String primary){
            if(gen==stromscore::GenreScore&&w!=stromscore::kCustomWendung&&settings.policy.layers.enabled)
                for(int i=0;i<settings.policy.layers.harmonyCount;++i){const auto& b=settings.policy.layers.harmonies[i];
                    if(b.harmonyId==static_cast<int>(wd.id)&&b.upperRoot>=0){char upper[32];stromscore::chordName(key,b.upperRoot,b.upperType,upper,32);return juce::String(juce::CharPointer_UTF8(upper))+" | "+primary;}}
            return primary;
        };
        char buf[32];
        stromscore::chordName (key, processor.chordRoot.load(), processor.chordType.load(), buf, (int) sizeof (buf));
        chordDisplay.chord = withComponents(juce::String (juce::CharPointer_UTF8 (buf)));
        chordDisplay.wendung = juce::String (juce::CharPointer_UTF8 (wd.name));
        if(settings.customField){const auto l=processor.customLibrary();for(const auto& p:l.fields[l.active].points)if(p.material.id==processor.customInUse.load()){chordDisplay.wendung=p.name;break;}}
        chordDisplay.custom = w == stromscore::kCustomWendung;
        const int st = processor.styleIndex.load();
        if (chordDisplay.custom && st >= 0 && st < stromscore::wendungCount (gen,settings.profile))
            chordDisplay.wendung << u8 (" · Stil: ") << juce::String (juce::CharPointer_UTF8 (stromscore::wendungAt (gen, st,settings.profile).name));
        stromscore::chordName (key, processor.nextRoot.load(), processor.nextType.load(), buf, (int) sizeof (buf));
        chordDisplay.nextChord = withComponents(juce::String (juce::CharPointer_UTF8 (buf)));
        chordDisplay.progress = processor.chordProgress.load();
        chordDisplay.numChips = wd.n;
        for (int i = 0; i < wd.n; ++i)
        {
            stromscore::chordName (key, wd.ch[i].root, wd.ch[i].type, buf, (int) sizeof (buf));
            chordDisplay.chips[i] = withComponents(juce::String (juce::CharPointer_UTF8 (buf)));
            if (wd.ch[i].bass >= 0)
            {
                stromscore::chordName (key, wd.ch[i].bass, stromscore::Maj, buf, (int) sizeof (buf));
                chordDisplay.chips[i] << "/" << juce::String (juce::CharPointer_UTF8 (buf));
            }
        }
        chordDisplay.current = processor.chordIndex.load();
    }
    {
        const bool drive = settings.drive;
        pad.routeEditable=!drive;
        pad.route=settings.route;
        const bool running = processor.sceneBar.load() >= 0;
        const bool showNow = drive && running;
        pad.targetPending = processor.targetSet.load();
        const bool visible = drive || pad.targetPending;
        if (pad.showB != visible || pad.showNow != showNow) { pad.showB = visible; pad.showNow = showNow; pad.repaint(); }
        if (showNow && (pad.nowX != processor.pointX.load() || pad.nowY != processor.pointY.load()))
        {
            pad.nowX = processor.pointX.load(); pad.nowY = processor.pointY.load();
            pad.repaint();
        }
        chordDisplay.mood[0] = showNow ? pad.nowX : pad.x;
        chordDisplay.mood[1] = showNow ? pad.nowY : pad.y;
    }
    chordDisplay.mood[2] = pad.z;
    chordDisplay.customUnrest=isCustom;
    updateSceneStatus();
    chordDisplay.repaint();

    // Kandidaten an der aktuellen Stelle
    {
        int c[6];
        const int n = stromscore::Generator::candidates (settings, c, 6);
        juce::String t;
        for (int i = 0; i < n; ++i) t << (i > 0 ? u8 (" · ") : juce::String()) << juce::String (juce::CharPointer_UTF8 (stromscore::wendungAt (settings.genre, c[i],settings.profile).name));
        if(settings.customField){const auto l=processor.customLibrary();const auto& field=l.fields[l.active];const int i=stromscore::customstyle::nearest(field,pad.x,pad.y);t=i>=0?field.name+u8(" · ")+field.points[i].name:u8("Custom-Feld ist leer · Spielarten im Builder hinzufügen");if(processor.currentSettings().harmonyLock)t<<u8(" · Spielart gehalten");if(processor.customError().isNotEmpty())t=processor.customError();}
        chordDisplay.candidates = t;
    }

    // Ebenen
    updateRangeButtons();
    const auto& s = settings;
    static const int firstOut[stromscore::kNumLayers] = { stromscore::OutPadLong, stromscore::OutBassLong, stromscore::OutArp, stromscore::OutTupfer, stromscore::OutCounter, stromscore::OutMelody };
    for (int i = 0; i < stromscore::kNumLayers; ++i)
    {
        auto& lv = layers[i];
        for (int c = 0; c < lv.numLamps; ++c)
        {
            const float a = processor.activity[firstOut[i] + c].exchange (0.0f);
            lv.activity[c] = std::max (a, lv.activity[c] * 0.88f);
        }
        lv.active = stromscore::Generator::layerActive (s, i);
        const bool anySolo=stromscore::hasSolo(s);
        juce::String entry;
        if(i==stromscore::kMelodie&&!s.melody)entry="aus";
        else if (anySolo ? ! s.solo[i] : s.mute[i]) entry = "stumm";
        else
        {
            const float t = s.policy.texture.start(static_cast<stromscore::composition::TexturePart>(i)) - s.layerIntensity[i];
            auto pct = [] (float v) { return v <= 0.0f ? juce::String ("immer") : juce::String (juce::roundToInt (v * 100.0f)) + " %"; };
            entry = t <= 0.0f ? juce::String ("immer") : t > 1.0f ? (i == stromscore::kAkzent ? juce::String ("bei Unruhe") : juce::String ("nie"))
                                                                   : "ab " + pct (t);
            if (i == stromscore::kAkzent && t <= 1.0f)   // Akzent: Tupfer und Stich setzen getrennt ein
            {
                const float ts = s.policy.texture.stichStart - s.layerIntensity[i];
                entry = (t <= 0.0f ? juce::String ("immer") : "ab " + juce::String (juce::roundToInt (t * 100.0f)))
                      + " / " + (ts > 1.0f ? juce::String ("nie") : ts <= 0.0f ? juce::String ("immer") : juce::String (juce::roundToInt (ts * 100.0f)) + " %");
            }
        }
        if (lv.entry != entry) { lv.entry = entry; lv.intensity.updateText(); }
        lv.repaint();
    }
    pad.repaint();   // der Unruhe-Ring zappelt
}

void StromscoreEditor::updateSceneStatus()
{
    const auto s = processor.currentSettings();
    const int bar = processor.sceneBar.load();
    const auto names = StromscoreProcessor::entryNames();
    juce::String t;
    if (bar < 0)
    {
        t = u8 ("Die Szene beginnt mit dem Start der Wiedergabe");
        if (s.drive) t << u8 (" · rechts Ziel B setzen");
    }
    else if (processor.sceneOver.load()) t = s.endRequested ? u8 ("Szene beendet · Endschalter zurücksetzen und Wiedergabe neu starten") : u8("Szene beendet · Wiedergabe neu starten");
    else
    {
        t = "Takt " + juce::String (bar + 1);
        const int e = juce::jlimit (1, stromscore::kNumEntries - 1, processor.sceneEntry.load());
        if (s.scene || s.sceneBars > 0) t << u8 (" · ") << names[e] << (s.entry == stromscore::EntryAuto ? " (Auto)" : "");
        if (s.scene && e != stromscore::EntryAll && bar < s.buildBars) t << u8 (" · Aufbau bis Takt ") << s.buildBars;
        if (s.sceneBars > 0) t << u8 (" · noch ") << (s.sceneBars - bar) << ((s.sceneBars - bar) == 1 ? " Takt" : " Takte");
    }
    if (s.drive)
    {
        const float progress = processor.driveProgress.load();
        if (bar < 0) t << u8 (" · Fahrt bereit");
        else if (processor.publishedDriveGeneration.load() != processor.driveGeneration.load() || progress < 0)
        {
            const int from = processor.driveFromLive.load();
            t << u8 (" · Fahrt wartet");
            if (processor.publishedDriveGeneration.load() == processor.driveGeneration.load())
                t << u8 (" auf Takt ") << ((from >= 0 ? from : s.driveFrom) + 1);
            else t << u8 (" auf nächsten Takt");
        }
        else t << (s.driveCurve == stromscore::CurveWave && progress > 0.5f ? u8 (" · Rückfahrt ") : u8 (" · Fahrt läuft "))
               << juce::roundToInt (100.0f * juce::jlimit (0.0f, 1.0f, progress)) << " %";
    }
    else
    {
        switch (processor.driveOutcome.load())
        {
            case 1: t << u8 (" · Fahrt angekommen bei B"); break;
            case 2: t << u8 (" · Fahrt zurück bei A"); break;
            case 3: t << u8 (" · Manuell übernommen"); break;
            case 4: t << u8 (" · Fahrt angehalten"); break;
            default: if (processor.targetSet.load()) t << u8 (" · Ziel B bereit"); break;
        }
    }
    if(bar>=0 && s.seed!=processor.activeSceneSeed.load()) t << u8(" · neuer Wurf für nächsten Start");
    sceneStatus.setTooltip(t);
    juce::String compact;
    if(bar<0)compact="Start mit Wiedergabe";
    else if(processor.sceneOver.load())compact="Szene beendet; Neustart";
    else compact="T " + juce::String(bar+1);
    if(s.sceneBars>0)compact<<u8(" · ")<<s.sceneBars<<" T, Rest "<<std::max(0,s.sceneBars-std::max(0,bar));
    else compact<<u8(" · unbegrenzt");
    if(bar>=0&&s.scene&&bar<s.buildBars)compact<<u8(" · Aufbau bis ")<<s.buildBars;
    if(s.drive){const float progress=processor.driveProgress.load();if(bar<0)compact<<u8(" · Fahrt bereit");
        else if(progress<0||processor.publishedDriveGeneration.load()!=processor.driveGeneration.load())compact<<u8(" · Fahrt ab T ")<<((processor.driveFromLive.load()>=0?processor.driveFromLive.load():s.driveFrom)+1);
        else compact<<(s.driveCurve==stromscore::CurveWave&&progress>.5f?u8(" · nach A "):u8(" · nach B "))<<juce::roundToInt(100.f*juce::jlimit(0.f,1.f,progress))<<"%";}
    else if(processor.driveOutcome.load()==1)compact<<u8(" · B erreicht");
    else if(processor.driveOutcome.load()==2)compact<<u8(" · A erreicht");
    else if(processor.driveOutcome.load()==3)compact<<u8(" · manuell");
    else if(processor.driveOutcome.load()==4)compact<<u8(" · Fahrt halt");
    else if(processor.targetSet.load())compact<<u8(" · B bereit");
    if(sceneStatus.getText()!=compact)sceneStatus.setText(compact,juce::dontSendNotification);
    const bool drive = s.drive;
    for (auto* c : std::initializer_list<juce::Component*> { &startBox, &durBox, &curveBox, &startLabel, &durLabel, &curveLabel }) c->setEnabled (true);
    endBox.setEnabled (true); endLabel.setEnabled (true);
    buildBox.setEnabled (true);
}

void StromscoreEditor::applyTheme()
{
    look.setColour (juce::Slider::thumbColourId, theme.accent);
    look.setColour (juce::Slider::rotarySliderFillColourId, theme.accent);
    look.setColour (juce::Slider::rotarySliderOutlineColourId, theme.line);
    look.setColour (juce::Slider::trackColourId, theme.accent.withAlpha (0.75f));
    look.setColour (juce::Slider::backgroundColourId, theme.line);
    look.setColour (juce::Slider::textBoxTextColourId, theme.text);
    look.setColour (juce::Slider::textBoxOutlineColourId, juce::Colours::transparentBlack);
    look.setColour (juce::ComboBox::backgroundColourId, theme.bg);
    look.setColour (juce::ComboBox::textColourId, theme.text);
    look.setColour (juce::ComboBox::arrowColourId, theme.text);
    look.setColour (juce::ComboBox::outlineColourId, theme.line);
    look.setColour (juce::PopupMenu::backgroundColourId, theme.panel);
    look.setColour (juce::PopupMenu::textColourId, theme.text);
    look.setColour (juce::PopupMenu::highlightedBackgroundColourId, theme.accent);
    look.setColour (juce::PopupMenu::highlightedTextColourId, juce::Colours::black);
    look.setColour (juce::Label::textColourId, theme.text);
    look.setColour (juce::TextButton::buttonColourId, theme.dark ? theme.panel : theme.bg);
    look.setColour (juce::TextButton::buttonOnColourId, theme.accent);
    look.setColour (juce::TextButton::textColourOffId, theme.text);
    look.setColour (juce::TextButton::textColourOnId, juce::Colours::black);
    look.setColour (juce::TooltipWindow::backgroundColourId, theme.dark ? theme.panel.brighter (0.15f) : juce::Colours::white);
    look.setColour (juce::TooltipWindow::textColourId, theme.text);
    look.setColour (juce::TooltipWindow::outlineColourId, theme.accent.withAlpha (0.6f));

    for (auto* l : { &padLabel, &profileLabel, &keyLabel, &meterLabel, &variationLabel, &densityLabel, &swingLabel, &chordLabel, &changeLabel, &customLabel,
                     &sceneLabel, &driveLabel, &entryLabel, &lengthLabel, &endLabel, &startLabel, &durLabel, &curveLabel })
        l->setColour (juce::Label::textColourId, theme.dim);
    sceneStatus.setColour (juce::Label::textColourId, theme.text);
    drumsLabel.setColour(juce::Label::textColourId,theme.dim);drumLamp.line=theme.line;drumLamp.accent=theme.accent;
    sceneLabel.setFont (juce::FontOptions (12.0f, juce::Font::bold)); driveLabel.setFont (juce::FontOptions (12.0f, juce::Font::bold));
    const auto inner = theme.dark ? theme.bg : theme.bg.brighter (0.05f);
    pad.panel = inner; pad.line = theme.line; pad.accent = theme.accent; pad.text = theme.text; pad.dim = theme.dim;
    chordDisplay.panel = inner; chordDisplay.line = theme.line; chordDisplay.accent = theme.accent; chordDisplay.text = theme.text; chordDisplay.dim = theme.dim;
    capturePlay.panel=theme.panel;capturePlay.accent=theme.accent;capturePlay.text=theme.text;
    captureDrag.panel=theme.panel;captureDrag.line=theme.line;captureDrag.accent=theme.accent;captureDrag.text=theme.text;captureDrag.dim=theme.dim;
    midiDrag.panel = theme.panel; midiDrag.line = theme.line; midiDrag.accent = theme.accent; midiDrag.text = theme.text; midiDrag.dim = theme.dim;
    sceneFoldButton.setColour(juce::TextButton::buttonColourId,theme.panel);
    sceneFoldButton.setColour(juce::TextButton::textColourOffId,theme.text);
    slots.panel = theme.panel; slots.line = theme.line; slots.accent = theme.accent; slots.text = theme.text; slots.dim = theme.dim;
    for (auto& l : layers) { l.panel = theme.panel; l.line = theme.line; l.accent = theme.accent; l.text = theme.text; l.dim = theme.dim; }
    drumsView.setPalette(theme.bg,theme.panel,theme.line,theme.accent,theme.text,theme.dim);
    customView.setPalette(theme.bg,theme.panel,theme.line,theme.accent,theme.text,theme.dim);
    themeButton.setButtonText (theme.dark ? "Look: Dunkel" : "Look: Hell");
    helpText.tooltips.setColour(juce::ToggleButton::textColourId,theme.text);
    helpText.tooltips.setColour(juce::ToggleButton::tickColourId,theme.accent);
    helpText.tooltips.setColour(juce::ToggleButton::tickDisabledColourId,theme.dim);
    helpText.setAttributed (buildHelp (theme.text, theme.accent, theme.dim));
    helpScroll.fill = theme.panel;
    helpScroll.edge = theme.line;
    sendLookAndFeelChange();
    repaint();
}

float StromscoreEditor::subtitleEnd() const
{
    juce::GlyphArrangement ga;
    ga.addLineOfText (juce::Font (juce::FontOptions (12.0f, juce::Font::bold)), u8 ("AUDIO DRAMA UNDERSCORE INSPIRATOR"), 0.0f, 0.0f);
    return kSubtitleX + ga.getBoundingBox (0, -1, true).getWidth();
}

void StromscoreEditor::paint (juce::Graphics& g)
{
    g.fillAll (theme.bg);
    g.addTransform (juce::AffineTransform::scale (uiScale));
    const int W = kBaseW;

    g.setColour (theme.panel);
    g.fillRect (0, 0, W, 64);
    g.setColour (theme.line);
    g.fillRect (0, 63, W, 1);
    g.setColour (theme.accent);
    g.fillRect (0, 0, 5, 64);

    if (logo.isValid())
    {
        g.setColour (theme.text);
        g.drawImage (logo, juce::Rectangle<float> (14.0f, 4.0f, 56.0f, 56.0f), juce::RectanglePlacement::centred, true);
    }

    const float subX = kSubtitleX;
    g.setColour (theme.text);
    g.setFont (juce::FontOptions (24.0f, juce::Font::bold));
    g.drawText ("STROMSCORE", 80, 8, 210, 30, juce::Justification::centredLeft);
    g.setColour (theme.accent);
    g.setFont (juce::FontOptions (12.0f, juce::Font::bold));
    const juce::String subtitle = u8 ("AUDIO DRAMA UNDERSCORE INSPIRATOR");
    g.drawText (subtitle, (int) subX, 15, 320, 22, juce::Justification::centredLeft);
    g.setColour (theme.dim);
    g.setFont (juce::FontOptions (11.0f));
    g.drawText (juce::String (juce::CharPointer_UTF8 ("STROMSCHLAG AUDIO  \xc2\xb7  v" PLUGIN_VERSION_TEXT)), 80, 36, 300, 16, juce::Justification::centredLeft);

    // Symbol: Violinschluessel, Notenlinien, drei Noten mit p und f (kompakt direkt hinter dem Untertitel, folgt dem Look)
    {
        const float x0 = subtitleEnd() + 12.0f, x1 = x0 + kSymbolW, y0 = 22.0f, gap = 4.0f;
        g.setColour (theme.panel.interpolatedWith (theme.text, 0.34f));
        for (int i = 0; i < 5; ++i)
            g.fillRect (x0, y0 + (float) i * gap, x1 - x0, 1.0f);

        juce::Path clef;
        clef.startNewSubPath (10.0f, 34.0f);
        clef.cubicTo (10.0f, 38.0f, 16.0f, 38.0f, 16.0f, 34.0f);
        clef.cubicTo (16.0f, 28.0f, 14.0f, 10.0f, 14.0f, 5.0f);
        clef.cubicTo (14.0f, 0.0f, 19.0f, 0.0f, 18.0f, 6.0f);
        clef.cubicTo (17.0f, 14.0f, 9.0f, 17.0f, 9.0f, 22.0f);
        clef.cubicTo (9.0f, 28.0f, 19.0f, 28.0f, 19.0f, 22.0f);
        clef.cubicTo (19.0f, 17.0f, 11.0f, 16.0f, 11.0f, 21.0f);
        g.strokePath (clef, juce::PathStrokeType (1.2f, juce::PathStrokeType::curved, juce::PathStrokeType::rounded),
                      juce::AffineTransform::translation (-9.0f, -1.0f).scaled (0.9f).translated (x0 + 2.0f, y0 - 8.0f));

        const float notes[][2] = { { 28, 1 }, { 40, 4 }, { 52, 3 } };
        for (const auto& n : notes)
        {
            const float cx = x0 + n[0];
            const float cy = y0 + 4.0f * gap - n[1] * gap * 0.5f;
            juce::Path head;
            head.addEllipse (-2.6f, -1.9f, 5.2f, 3.8f);
            g.fillPath (head, juce::AffineTransform::rotation (-0.4f).translated (cx, cy));
            g.fillRect (cx + 2.0f, cy - 10.0f, 1.0f, 10.0f);
        }
        g.setFont (juce::Font (juce::FontOptions ("Times New Roman", 13.0f, juce::Font::bold | juce::Font::italic)));
        g.drawText ("p", (int) (x0 + 21.0f), (int) (y0 + 18.0f), 12, 16, juce::Justification::centred);
        g.drawText ("f", (int) (x0 + 49.0f), (int) (y0 + 18.0f), 12, 16, juce::Justification::centred);
    }

    // Obere Karte
    g.setColour (theme.panel);
    g.fillRoundedRectangle (12.0f, 76.0f, (float) W - 24.0f, 244.0f, 8.0f);
    g.setColour (theme.line);
    g.drawRoundedRectangle (12.5f, 76.5f, (float) W - 25.0f, 243.0f, 8.0f, 1.0f);
    for (float x : { 244.0f, 410.0f, 586.0f })
        g.fillRect (x, 88.0f, 1.0f, 220.0f);

    // Szene und Fahrt
    g.setColour (theme.panel);
    g.fillRoundedRectangle (12.0f, 330.0f, (float) W - 24.0f, float(sceneExpanded?88:28), 8.0f);
    g.setColour (theme.line);
    g.drawRoundedRectangle (12.5f, 330.5f, (float) W - 25.0f, float(sceneExpanded?87:27), 8.0f, 1.0f);
    if(sceneExpanded)g.fillRect (24.0f, 358.5f, (float) W - 48.0f, 1.0f);
}

void StromscoreEditor::resized()
{
    if (sizeReady)
        processor.uiWidth.store (getWidth());
    const int height=logicalHeight();
    uiScale = std::min ((float) getWidth() / kBaseW, (float) getHeight() / height);
    content.setTransform (juce::AffineTransform::scale (uiScale));
    content.setBounds (0, 0, kBaseW, height);
    repaint();

    const int w = kBaseW;
    musicBody.setBounds(0,0,kBaseW,height);
    drumsView.setBounds(0,64,kBaseW,height-64);
    customView.setBounds(0,64,kBaseW,height-64);
    rememberButton.setBounds(24,80,94,20);builderButton.setBounds(124,80,108,20);
    // Kopfzeile: CC-Knopf klein links neben dem Look-Schalter
    helpButton.setBounds (w - 44, 18, 30, 28);
    themeButton.setBounds (w - 150, 18, 100, 28);
    const int ccX = std::max (juce::roundToInt (subtitleEnd() + 12.0f + kSymbolW + 14.0f), w - 150 - 8 - 150);
    ccButton.setBounds (ccX, 18, w - 150 - 8 - ccX, 28);
    drumButton.setBounds(ccX-134,18,126,28);
    radioButton.setBounds(ccX-232,18,90,28);
    helpScroll.setBounds (12, 76, w - 24, height - 88);
    helpText.setWidth (helpScroll.getMaximumVisibleWidth());

    // Stimmungsfeld, darunter Unruhe
    padLabel.setBounds (24, 64, 208, 16);
    pad.setBounds (24, 102, 208, 208);

    // Single style selection; the square mood pad retains its exact bounds.
    profileLabel.setBounds(256,82,142,18);
    profileBox.setBounds(256,102,142,24);
    keyLabel.setBounds(256,128,142,18);
    keyBox.setBounds(256,148,142,24);
    meterLabel.setBounds(256,174,142,18);
    meterBox.setBounds(256,194,142,24);
    variationLabel.setBounds(256,220,142,18);
    alternativeButton.setBounds(256,240,88,24);backButton.setBounds(348,240,50,24);
    swingLabel.setBounds(256,266,142,18);
    swing.setBounds(252,286,150,24);

    // Wechsel, eigene Folge, Vorhoeren
    changeLabel.setBounds (422, 82, 150, 18);
    changeBox.setBounds (422, 102, 152, 26);
    customLabel.setBounds (422, 136, 150, 18);
    customButton.setBounds (422, 156, 116, 26);
    editButton.setBounds (542, 156, 32, 26);
    harmonyLockButton.setBounds (422, 188, 152, 26);
    densityLabel.setBounds(422,222,150,18);
    density.setBounds(418,240,160,24);
    midiDrag.setBounds(422,280,66,26);
    captureDrag.setBounds(490,280,56,26);capturePlay.setBounds(548,280,26,26);

    // Akkord-Anzeige
    chordLabel.setBounds (598, 82, 200, 18);
    infoButton.setBounds (w - 150, 78, 126, 22);
    chordDisplay.setBounds (598, 102, w - 622, 208);
    slots.setBounds (12, 76, w - 24, 244);

    // Szene (obere Zeile) und Fahrt (untere Zeile)
    {
        const int y1 = 362, y2 = 390, h = 24;
        sceneFoldButton.setBounds(22,332,218,24);
        sceneLabel.setBounds (22, y1, 58, h);
        sceneButton.setBounds(80,y1,60,h);buildBox.setBounds(144,y1,64,h);
        entryLabel.setBounds(214,y1,44,h);entryBox.setBounds(256,y1,112,h);
        diceButton.setBounds(372,y1,82,h);hardness.setBounds(462,y1,110,h);
        lengthLabel.setBounds(580,y1,36,h);lengthBox.setBounds(616,y1,98,h);
        finishButton.setBounds(720,sceneExpanded?y1:332,132,h);
        endLabel.setBounds(0,0,0,0);endBox.setBounds(858,sceneExpanded?y1:332,118,h);
        driveLabel.setBounds(22,y2,54,h);driveButton.setBounds(76,y2,60,h);
        startLabel.setBounds(144,y2,36,h);startBox.setBounds(180,y2,68,h);
        durLabel.setBounds(256,y2,40,h);durBox.setBounds(296,y2,68,h);
        curveLabel.setBounds(372,y2,36,h);curveBox.setBounds(408,y2,116,h);
        // Match title, M, S and the single lamp of the melody box below exactly.
        const int melodyX=12+static_cast<int>(stromscore::kMelodie)*197;
        const int drumY=sceneExpanded?y2:332;
        sceneStatus.setBounds(252,332,sceneExpanded?552:462,h);
        drumsLabel.setBounds(melodyX+12,drumY,88,h);drumMuteButton.setBounds(melodyX+106,drumY+2,22,20);
        drumSoloButton.setBounds(melodyX+131,drumY+2,22,20);drumLamp.setBounds(melodyX+159,drumY,18,h);
    }

    // Ebenen
    for (int i = 0; i < stromscore::kNumLayers; ++i)
        layers[i].setBounds (12 + i * 197, 368+(sceneExpanded?60:0), 188, 220);
    melodyEnabledButton.setBounds(12,90,164,24);
    if (slots.isVisible()) slots.toFront (false);
    helpScroll.toFront (false);
}
