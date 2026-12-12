#include "PluginProcessor.h"
#include "InterpretationState.h"
#include "HarmonyLockState.h"
#include "PluginEditor.h"

namespace
{
thread_local const StromscoreProcessor* publishingMidiAxes = nullptr;
thread_local const StromscoreProcessor* publishingRadio = nullptr;
juce::String u8 (const char* s) { return juce::String (juce::CharPointer_UTF8 (s)); }

void mergeDrumEvents(stromscore::drums::MidiMerge& owners,const juce::MidiBuffer& music,
                     const stromscore::EventList& drums,juce::MidiBuffer& result)
{
    result.clear();auto it=music.cbegin();int d=0;
    auto emit=[&](int offset,int ch,int note,int velocity){result.addEvent(velocity>0?juce::MidiMessage::noteOn(ch,note,static_cast<juce::uint8>(velocity)):juce::MidiMessage::noteOff(ch,note),offset);};
    // Existing musical ordering is retained; at equal samples music precedes drums.
    while(it!=music.cend()||d<drums.size){
        if(it!=music.cend()&&(d>=drums.size||(*it).samplePosition<=drums.events[d].offset)){
            const auto e=*it++;const auto m=e.getMessage();
            if(m.isNoteOnOrOff())owners.note(false,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0,e.samplePosition,emit);
            else if((m.isAllNotesOff()||m.isAllSoundOff())&&!owners.panic(m.getChannel(),e.samplePosition,emit)){}
            else result.addEvent(e.data,e.numBytes,e.samplePosition);
        }else{const auto& e=drums.events[d++];owners.note(true,e.channel,e.note,e.velocity,e.offset,emit);}
    }
}

// Physical MIDI ownership at the processor boundary. Reuse the same claim
// reconciliation as music/drums; keyboard and audition remain distinct owners.
void mergeAdditionalEvents(stromscore::drums::MidiMerge& owners,const juce::MidiBuffer& music,
                           const juce::MidiBuffer& extra,juce::MidiBuffer& result)
{
    result.clear();auto a=music.cbegin(),b=extra.cbegin();
    auto emit=[&](int offset,int ch,int note,int velocity){result.addEvent(velocity>0?juce::MidiMessage::noteOn(ch,note,static_cast<juce::uint8>(velocity)):juce::MidiMessage::noteOff(ch,note),offset);};
    while(a!=music.cend()||b!=extra.cend()){
        const bool secondary=!(a!=music.cend()&&(b==extra.cend()||(*a).samplePosition<=(*b).samplePosition));
        const auto e=secondary?*b++:*a++;const auto m=e.getMessage();
        if(m.isNoteOnOrOff())owners.note(secondary,m.getChannel(),m.getNoteNumber(),m.isNoteOn()?m.getVelocity():0,e.samplePosition,emit);
        else if((m.isAllNotesOff()||m.isAllSoundOff())&&!owners.panic(m.getChannel(),e.samplePosition,emit)){}
        else result.addEvent(e.data,e.numBytes,e.samplePosition);
    }
}

juce::AudioParameterFloatAttributes percent()
{
    return juce::AudioParameterFloatAttributes()
        .withStringFromValueFunction ([] (float v, int) { return juce::String (juce::roundToInt (v * 100.0f)) + " %"; })
        .withValueFromStringFunction ([] (const juce::String& t) { return juce::jlimit (0.0f, 1.0f, t.retainCharacters ("0123456789.,").replaceCharacter (',', '.').getFloatValue() / 100.0f); });
}
}

juce::StringArray StromscoreProcessor::profileNames()
{
    juce::StringArray names;
    for(int id=0;id<stromscore::composition::styleChoiceCount;++id){const auto* p=stromscore::composition::findProfile(static_cast<stromscore::composition::ProfileId>(id));names.add(id==stromscore::composition::customStyleIndex?"CUSTOM":p?p->name:"Neutral");}
    return names;
}

juce::StringArray StromscoreProcessor::keyNames()
{
    return { "C", u8 ("C♯ / D♭"), "D", u8 ("D♯ / E♭"), "E", "F", u8 ("F♯ / G♭"), "G", u8 ("G♯ / A♭"), "A", u8 ("A♯ / B♭"), "B" };
}
juce::StringArray StromscoreProcessor::meterNames()  { return { "Vom Projekt", "4/4", "3/4", "6/8", "5/4", "7/8", "5/8", "12/8" }; }
juce::StringArray StromscoreProcessor::layerNames()  { return { u8 ("Fläche"), "Bass", "Arp", "Akzent", "Gegenstimme", "Melodie" }; }
juce::StringArray StromscoreProcessor::outputNames() { return { u8 ("Fläche lang"), u8 ("Fläche kurz"), "Bass lang", "Bass kurz", "Arp", "Akzent Tupfer", "Akzent Stich", "Gegenstimme", "Melodie" }; }
juce::String StromscoreProcessor::rangeName (int r) { return r == 6 ? juce::String("Melodie") : r == 3 ? juce::String ("Akzent Tupfer") : r == 5 ? juce::String ("Akzent Stich") : layerNames()[juce::jlimit (0, 4, r)]; }
juce::StringArray StromscoreProcessor::channelNames() { juce::StringArray a; for (int i = 1; i <= 16; ++i) a.add ("Kanal " + juce::String (i)); return a; }
juce::StringArray StromscoreProcessor::padPatternNames()  { return { "Auto", "Gehalten", u8 ("Schläge"), "Puls", "Staccato", "Gated" }; }
juce::StringArray StromscoreProcessor::genreNames()       { return { "Score", "80er Pop-Rock" }; }
juce::StringArray StromscoreProcessor::bassPatternNames() { return { "Auto", "Gehalten", "Halbe", "Viertel", "Achtel", "Puls", "Funk", "Pendel",
                                                                     "Walking", "Wechselbass", "Herzschlag", "Arpeggio", "Orgelpunkt", "Hi-NRG", "Galopp" }; }
juce::StringArray StromscoreProcessor::arpFigureNames()   { return { "Auto", u8 ("Aufwärts"), u8 ("Abwärts"), "Kreisend", "Zelle", "Riff", "Glitzern", u8 ("Sprünge"), "Kaskade", "Oktatonisch", "Quarten", "SID" }; }
juce::StringArray StromscoreProcessor::changeNames()      { return { u8 ("Nächster Schlag"), u8 ("Nächster Takt"), "Alle 2 Takte", "Alle 4 Takte" }; }
juce::StringArray StromscoreProcessor::octaveNames()      { return { u8 ("−2 Okt."), u8 ("−1 Okt."), "Normal", "+1 Okt.", "+2 Okt." }; }
juce::StringArray StromscoreProcessor::slotRootNames()    { return { "C", u8 ("C♯"), "D", u8 ("E♭"), "E", "F", u8 ("F♯"), "G", u8 ("A♭"), "A", u8 ("B♭"), "B" }; }
juce::StringArray StromscoreProcessor::slotTypeNames()    { return { "Dur", "Moll", "maj7", "m7", "7", "sus4", "sus2", "add9", "m6", "m(maj7)", "m7b5", "dim7", "+", "m(maj9)", "Quarten", "m9", "7b9", "5" }; }
juce::StringArray StromscoreProcessor::slotBarNames()     { return { u8 ("–"), "1 Takt", "2 Takte", "3 Takte", "4 Takte" }; }
juce::StringArray StromscoreProcessor::arpRateNames()     { return { "Auto", "Viertel", "Achtel", "16tel" }; }
juce::StringArray StromscoreProcessor::entryNames()       { return { "Auto", u8 ("Fläche, schüchtern"), "Bass-Schlag", "Puls", "Arpeggio", "Akzent", "Gegenstimme", "Alles zugleich" }; }
juce::StringArray StromscoreProcessor::buildNames()       { return { "4 Takte", "8 Takte", "16 Takte" }; }
juce::StringArray StromscoreProcessor::sceneLengthNames() { return { "unbegrenzt", "8 Takte", "16 Takte", "24 Takte", "32 Takte", "48 Takte", "64 Takte" }; }
juce::StringArray StromscoreProcessor::endingNames()      { return { "Hart", "Ausklingend", "Offen" }; }
juce::StringArray StromscoreProcessor::driveStartNames()  { return { "sofort", "ab Takt 5", "ab Takt 9", "ab Takt 17", "ab Takt 33" }; }
juce::StringArray StromscoreProcessor::driveBarsNames()   { return { "4 Takte", "8 Takte", "16 Takte", "32 Takte" }; }
juce::StringArray StromscoreProcessor::stichModeNames()   { return { "Fest", "Akkord" }; }
juce::StringArray StromscoreProcessor::curveNames()       { return { u8 ("Gleichmäßig"), "Erst langsam", "In Stufen", u8 ("Hin und zurück") }; }

juce::String StromscoreProcessor::noteName (int n)
{
    static const char* names[12] = { "C", "C♯", "D", "D♯", "E", "F", "F♯", "G", "G♯", "A", "A♯", "B" };
    n = juce::jlimit (0, 127, n);
    return juce::String (juce::CharPointer_UTF8 (names[n % 12])) + juce::String (n / 12 - 2);
}

// Richtwerte fuer den klingenden Tonumfang (MIDI-Nummern); genauer geht es mit "Anlernen" am eigenen Patch
const std::vector<StromscoreProcessor::RangeTemplate>& StromscoreProcessor::rangeTemplates()
{
    static const std::vector<RangeTemplate> t = {
        { "Violine", 55, 100 },          { "Viola", 48, 88 },             { "Cello", 36, 81 },
        { "Kontrabass", 28, 62 },        { "Streicher-Ensemble", 28, 100 },
        { "Fl\xc3\xb6te", 60, 96 },
        { "Piccolo", 74, 105 },          { "Oboe", 58, 91 },              { "Klarinette", 50, 91 },
        { "Fagott", 34, 75 },            { "Horn", 41, 77 },              { "Trompete", 54, 82 },
        { "Posaune", 40, 72 },           { "Tuba", 28, 58 },              { "Harfe", 24, 103 },
        { "Celesta", 60, 108 },          { "Glockenspiel", 79, 108 },     { "Klavier", 21, 108 } };
    return t;
}

juce::AudioProcessorValueTreeState::ParameterLayout StromscoreProcessor::createLayout()
{
    using namespace juce;
    AudioProcessorValueTreeState::ParameterLayout layout;
    layout.add (std::make_unique<AudioParameterChoice> (ParameterID { "key", 1 }, "Tonart", keyNames(), 9));
    layout.add (std::make_unique<AudioParameterFloat> (ParameterID { "faerbung", 1 }, u8 ("Färbung"), NormalisableRange<float> (0.0f, 1.0f), 0.5f, percent()));
    layout.add (std::make_unique<AudioParameterFloat> (ParameterID { "intensitaet", 1 }, u8 ("Intensität"), NormalisableRange<float> (0.0f, 1.0f), 0.1f, percent()));
    layout.add (std::make_unique<AudioParameterFloat> (ParameterID { "unruhe", 1 }, "Unruhe", NormalisableRange<float> (0.0f, 1.0f), 0.0f, percent()));
    layout.add (std::make_unique<AudioParameterChoice> (ParameterID { "takt", 1 }, "Takt", meterNames(), 0));
    layout.add (std::make_unique<AudioParameterFloat> (ParameterID { "swing", 1 }, "Swing", NormalisableRange<float> (0.0f, 1.0f), 0.0f, percent()));
    layout.add(std::make_unique<AudioParameterFloat>(ParameterID{"dichte",1},"Dichte",NormalisableRange<float>(0.f,1.f),1.f,percent()));
    layout.add(std::make_unique<AudioParameterFloat>(ParameterID{"customUnruhe",1},"Custom Unruhe",NormalisableRange<float>(0.f,1.f),0.f,
        AudioParameterFloatAttributes{}.withStringFromValueFunction([](float v,int){const auto d=stromscore::customUnrestDisplay(v);return std::abs(d-juce::roundToInt(d))<.001f?String(juce::roundToInt(d)):String(d,1);})
        .withValueFromStringFunction([](const String& v){return stromscore::customUnrestValue(v.replaceCharacter(',','.').getFloatValue());})));
    layout.add(std::make_unique<AudioParameterBool>(ParameterID{"harmonyLock",1},"Harmonie halten",false));
    const auto signedPercent = AudioParameterFloatAttributes()
        .withStringFromValueFunction ([] (float v, int) { const int p = roundToInt (v * 100.0f); return (p > 0 ? "+" : p < 0 ? String (CharPointer_UTF8 ("\xe2\x88\x92")) : String (CharPointer_UTF8 ("\xc2\xb1"))) + String (std::abs (p)) + " %"; })
        .withValueFromStringFunction ([] (const String& t) { const auto c = t.replace (CharPointer_UTF8 ("\xe2\x88\x92"), "-").retainCharacters ("-0123456789.,").replaceCharacter (',', '.'); return jlimit (-1.0f, 1.0f, c.getFloatValue() / 100.0f); });
    for (int i = 0; i < stromscore::kNumLayers; ++i)
    {
        const String n (i + 1);
        layout.add (std::make_unique<AudioParameterBool> (ParameterID { "mute" + n, 1 }, layerNames()[i] + " Mute", false));
        layout.add (std::make_unique<AudioParameterBool> (ParameterID { "solo" + n, 1 }, layerNames()[i] + " Solo", false));
        layout.add (std::make_unique<AudioParameterFloat> (ParameterID { "intensitaet" + n, 1 }, layerNames()[i] + u8 (" Intensität"),
            NormalisableRange<float> (-1.0f, 1.0f), 0.0f, signedPercent));
    }
    layout.add (std::make_unique<AudioParameterChoice> (ParameterID { "genre", 1 }, "Genre (3.0 Import, ohne Funktion)", genreNames(), 0, juce::AudioParameterChoiceAttributes().withAutomatable(false).withMeta(true)));
    layout.add (std::make_unique<AudioParameterBool> (ParameterID { "drumMute", 1 }, "Drums Mute", false));
    layout.add (std::make_unique<AudioParameterBool> (ParameterID { "drumSolo", 1 }, "Drums Solo", false));
    layout.add (std::make_unique<AudioParameterBool> (ParameterID { "dynamikCc", 1 }, "Dynamik per CC", false));
    for (int i = 0; i < 3; ++i)
        layout.add (std::make_unique<AudioParameterBool> (ParameterID { "follow" + String (i + 1), 1 },
            layerNames()[i] + " folgt den Akkorden", true));
    layout.add (std::make_unique<AudioParameterChoice> (ParameterID { "padPattern", 1 }, u8 ("Fläche Muster"), padPatternNames(), 0));
    layout.add (std::make_unique<AudioParameterChoice> (ParameterID { "bassPattern", 1 }, "Bass Muster", bassPatternNames(), 0));
    layout.add (std::make_unique<AudioParameterChoice> (ParameterID { "arpFigure", 1 }, "Arp Figur", arpFigureNames(), 0));
    layout.add (std::make_unique<AudioParameterChoice> (ParameterID { "arpRate", 1 }, "Arp Tempo", arpRateNames(), 0));
    layout.add (std::make_unique<AudioParameterBool> (ParameterID { "preview", 1 }, u8 ("Vorhören"), false));
    layout.add (std::make_unique<AudioParameterChoice> (ParameterID { "wechsel", 1 }, "Wechsel", changeNames(), 0));
    for (int i = 0; i < stromscore::kNumLayers; ++i)
        layout.add (std::make_unique<AudioParameterChoice> (ParameterID { "oct" + String (i + 1), 1 },
            layerNames()[i] + " Oktave", octaveNames(), 2));
    const auto noteAttr = AudioParameterIntAttributes()
        .withStringFromValueFunction ([] (int v, int) { return noteName (v); })
        .withValueFromStringFunction ([] (const String& text)
        {
            auto t = text.trim().replace (CharPointer_UTF8 ("♯"), "#").replace (CharPointer_UTF8 ("♭"), "b");
            if (t.isEmpty()) return 0;
            const auto letter = CharacterFunctions::toUpperCase (t[0]);
            const String letters ("C D EF G A B");
            int pc = letter == 'H' ? 11 : letters.indexOfChar (letter);
            if (pc < 0 || letter == ' ') return jlimit (0, 127, t.getIntValue());
            int at = 1;
            if (t.length() > at && (t[at] == '#' || t[at] == 'b')) { pc += t[at] == '#' ? 1 : -1; ++at; }
            return jlimit (0, 127, (t.substring (at).getIntValue() + 2) * 12 + pc);
        });
    for (int i = 0; i < stromscore::kNumRanges; ++i)
    {
        const String n (i + 1);
        layout.add (std::make_unique<AudioParameterBool> (ParameterID { "umfang" + n, 1 }, rangeName (i) + " Tonumfang", i==6));
        layout.add (std::make_unique<AudioParameterInt> (ParameterID { "tief" + n, 1 }, rangeName (i) + u8 (" tiefster Ton"), 0, 127, i==6?60:0, noteAttr));
        layout.add (std::make_unique<AudioParameterInt> (ParameterID { "hoch" + n, 1 }, rangeName (i) + u8 (" höchster Ton"), 0, 127, i==6?84:127, noteAttr));
    }
    // Per-channel ranges: sharing a MIDI channel necessarily shares its controllers.
    for (int ch = 1; ch <= 16; ++ch)
        for (int kind = 0; kind < 2; ++kind)
            for (int edge = 0; edge < 2; ++edge)
            {
                const String id = "cc" + String (kind) + (edge == 0 ? "Lo" : "Hi") + String (ch);
                layout.add (std::make_unique<AudioParameterInt> (ParameterID { id, 1 },
                    "Kanal " + String (ch) + (kind == 0 ? " Dynamik " : " Ausdruck ") + (edge == 0 ? "von" : "bis"),
                    0, 127, edge == 0 ? 60 : 127));
            }
    // MIDI-Kanal je Ausgang; Vorgabe 1 ... 8, mehrere Ausgaenge duerfen sich einen Kanal teilen
    for (int i = 0; i < stromscore::kNumOutputs; ++i)
        layout.add (std::make_unique<AudioParameterChoice> (ParameterID { "kanal" + String (i + 1), 1 }, outputNames()[i] + " MIDI-Kanal", channelNames(), i));
    layout.add (std::make_unique<AudioParameterBool> (ParameterID { "legato", 1 }, "Gegenstimme Legato", true));
    layout.add (std::make_unique<AudioParameterBool> (ParameterID { "eigeneFolge", 1 }, "Eigene Folge", false));
    // Szene (ab 1.3): Einstieg und Aufbau ab Wiedergabebeginn, Ende, Fahrt von A nach B, Motiv
    layout.add (std::make_unique<AudioParameterBool> (ParameterID { "aufbau", 1 }, "Aufbau", true));
    layout.add (std::make_unique<AudioParameterChoice> (ParameterID { "einstieg", 1 }, "Einstieg", entryNames(), 0));
    layout.add (std::make_unique<AudioParameterInt> (ParameterID { "wurf", 1 }, "Wurf", 0, 9999, 0));
    layout.add (std::make_unique<AudioParameterInt> (ParameterID { "aufbauTakte", 1 }, u8("Aufbau Länge"), 1, 4096, 8));
    layout.add (std::make_unique<AudioParameterFloat> (ParameterID { "haerte", 1 }, u8 ("Härte"), NormalisableRange<float> (0.0f, 1.0f), 0.5f, percent()));
    layout.add (std::make_unique<AudioParameterInt> (ParameterID { "szenenLaenge", 1 }, u8("Szenenlänge"), 0, 4096, 0));
    layout.add (std::make_unique<AudioParameterChoice> (ParameterID { "ende", 1 }, "Ende", endingNames(), 1));
    layout.add(std::make_unique<AudioParameterBool>(ParameterID{"melodieLegato",1},"Melodie Legato",true));
    layout.add(std::make_unique<AudioParameterBool>(ParameterID{"melodieMotiv",1},"Melodie Motiv",true));
    layout.add(std::make_unique<AudioParameterBool>(ParameterID{"melodie",1},"Melodie aktiv",false));
    layout.add (std::make_unique<AudioParameterBool> (ParameterID { "motiv", 1 }, "Gegenstimme Motiv", true));
    layout.add (std::make_unique<AudioParameterBool> (ParameterID { "fahrt", 1 }, "Fahrt", false));
    layout.add (std::make_unique<AudioParameterFloat> (ParameterID { "fahrtX", 1 }, u8 ("Fahrt Ziel Färbung"), NormalisableRange<float> (0.0f, 1.0f), 0.8f, percent()));
    layout.add (std::make_unique<AudioParameterFloat> (ParameterID { "fahrtY", 1 }, u8 ("Fahrt Ziel Intensität"), NormalisableRange<float> (0.0f, 1.0f), 0.85f, percent()));
    layout.add (std::make_unique<AudioParameterInt> (ParameterID { "fahrtStart", 1 }, u8("Fahrt Start"), 1, 4096, 1));
    layout.add (std::make_unique<AudioParameterInt> (ParameterID { "fahrtTakte", 1 }, u8("Fahrt Dauer"), 1, 4096, 8));
    layout.add (std::make_unique<AudioParameterChoice> (ParameterID { "fahrtKurve", 1 }, "Fahrt Kurve", curveNames(), 0));
    // Stich (ab 1.4): ein einzelner Ton, fest auf einer Taste (Vorgabe, fuer perkussive Samples) oder Grundton des Akkords
    layout.add (std::make_unique<AudioParameterChoice> (ParameterID { "stichModus", 1 }, "Stich Ton", stichModeNames(), 0));
    layout.add (std::make_unique<AudioParameterInt> (ParameterID { "stichTon", 1 }, "Stich Taste", 0, 127, 36, noteAttr));
    static constexpr int defRoot[stromscore::kMaxChords] = { 5, 0, 10, 7, 9, 2, 4, 0 };   // F - C - B - G
    for (int i = 0; i < stromscore::kMaxChords; ++i)
    {
        const String n (i + 1);
        layout.add (std::make_unique<AudioParameterChoice> (ParameterID { "slotRoot" + n, 1 }, "Akkord " + n + " Grundton", slotRootNames(), defRoot[i]));
        layout.add (std::make_unique<AudioParameterChoice> (ParameterID { "slotType" + n, 1 }, "Akkord " + n + " Art", slotTypeNames(), 0));
        layout.add (std::make_unique<AudioParameterChoice> (ParameterID { "slotBars" + n, 1 }, "Akkord " + n + u8 (" Länge"), slotBarNames(), i < 4 ? 2 : 0));
    }
    layout.add (std::make_unique<AudioParameterBool> (ParameterID { "szeneBeenden", 1 }, "Szene beenden", false));
    layout.add (std::make_unique<AudioParameterInt> (ParameterID { "wegpunkte", 1 }, "Wegpunkte", 0, 4, 0));
    for (int i=0;i<4;++i) for (auto axis : { "X", "Y" })
        layout.add (std::make_unique<AudioParameterFloat> (ParameterID { "weg"+String(i)+axis, 1 }, "Wegpunkt "+String(i+1)+axis, NormalisableRange<float>(0,1), .5f));
    for (int i=0;i<5;++i) for (auto axis : { "X", "Y" })
        layout.add (std::make_unique<AudioParameterFloat> (ParameterID { "bogen"+String(i)+axis, 1 }, "Bogen "+String(i+1)+axis, NormalisableRange<float>(-1,1), 0));
    layout.add(std::make_unique<AudioParameterChoice>(ParameterID{"komponist",1},"Stil",profileNames(),0));
    return layout;
}

StromscoreProcessor::StromscoreProcessor()
    : AudioProcessor (BusesProperties().withOutput ("Output", juce::AudioChannelSet::stereo(), true)),
      apvts (*this, nullptr, "STROMSCORE", createLayout())
{
    apvts.addParameterListener("komponist",this);apvts.addParameterListener("customUnruhe",this);
    apvts.addParameterListener ("fahrt", this);
    apvts.addParameterListener ("fahrtX", this); apvts.addParameterListener ("fahrtY", this);
    for (int kind = 0; kind < 2; ++kind)
        for (int edge = 0; edge < 2; ++edge)
            for (int ch = 0; ch < 16; ++ch)
                pCcRange[kind][edge][ch] = apvts.getRawParameterValue ("cc" + juce::String (kind) + (edge == 0 ? "Lo" : "Hi") + juce::String (ch + 1));
    pProfile = apvts.getRawParameterValue ("komponist");
    pKey = apvts.getRawParameterValue ("key");
    for (int i = 0; i < 3; ++i)
    {
        pAxis[i] = apvts.getRawParameterValue (kAxisIds[i]); axisParam[i] = apvts.getParameter (kAxisIds[i]);
        axisLive[i].store (pAxis[i]->load()); apvts.addParameterListener (kAxisIds[i], this);
    }
    pMeter = apvts.getRawParameterValue ("takt");
    pSwing = apvts.getRawParameterValue ("swing");
    pDensity=apvts.getRawParameterValue("dichte");
    pCustomUnrest=apvts.getRawParameterValue("customUnruhe");
    pHarmonyLock=apvts.getRawParameterValue("harmonyLock");
    pPreview = apvts.getRawParameterValue ("preview");
    pDrumMute=apvts.getRawParameterValue("drumMute");pDrumSolo=apvts.getRawParameterValue("drumSolo");
    for (int i = 0; i < stromscore::kNumLayers; ++i)
    {
        const juce::String n (i + 1);
        pMute[i] = apvts.getRawParameterValue ("mute" + n);
        pSolo[i] = apvts.getRawParameterValue ("solo" + n);
        pLayerIntensity[i] = apvts.getRawParameterValue ("intensitaet" + n);
    }
    pDynamics = apvts.getRawParameterValue ("dynamikCc");
    for (int i = 0; i < 3; ++i) pFollow[i] = apvts.getRawParameterValue ("follow" + juce::String (i + 1));
    pPad = apvts.getRawParameterValue ("padPattern");
    pBass = apvts.getRawParameterValue ("bassPattern");
    pArp = apvts.getRawParameterValue ("arpFigure");
    pRate = apvts.getRawParameterValue ("arpRate");
    pChange = apvts.getRawParameterValue ("wechsel");
    for (int i = 0; i < stromscore::kNumLayers; ++i)
        pOctave[i] = apvts.getRawParameterValue ("oct" + juce::String (i + 1));
    for (int i = 0; i < stromscore::kNumRanges; ++i)
    {
        const juce::String n (i + 1);
        pRangeOn[i] = apvts.getRawParameterValue ("umfang" + n);
        pRangeLo[i] = apvts.getRawParameterValue ("tief" + n);
        pRangeHi[i] = apvts.getRawParameterValue ("hoch" + n);
    }
    for (int i = 0; i < stromscore::kNumOutputs; ++i) pChannel[i] = apvts.getRawParameterValue ("kanal" + juce::String (i + 1));
    pLegato = apvts.getRawParameterValue ("legato");
    pCustom = apvts.getRawParameterValue ("eigeneFolge");
    pScene = apvts.getRawParameterValue ("aufbau");
    pEntry = apvts.getRawParameterValue ("einstieg");
    pSeed = apvts.getRawParameterValue ("wurf");
    pBuild = apvts.getRawParameterValue ("aufbauTakte");
    pHardness = apvts.getRawParameterValue ("haerte");
    pSceneLen = apvts.getRawParameterValue ("szenenLaenge");
    pEnding = apvts.getRawParameterValue ("ende");
    pMotif = apvts.getRawParameterValue ("motiv");
    pMelody=apvts.getRawParameterValue("melodie");
    pMelodyLegato=apvts.getRawParameterValue("melodieLegato");pMelodyMotif=apvts.getRawParameterValue("melodieMotiv");
    pDrive = apvts.getRawParameterValue ("fahrt");
    pDriveX = apvts.getRawParameterValue ("fahrtX");
    pDriveY = apvts.getRawParameterValue ("fahrtY");
    pDriveFrom = apvts.getRawParameterValue ("fahrtStart");
    pDriveBars = apvts.getRawParameterValue ("fahrtTakte");
    pCurve = apvts.getRawParameterValue ("fahrtKurve");
    pEndRequest=apvts.getRawParameterValue("szeneBeenden");pRouteCount=apvts.getRawParameterValue("wegpunkte");
    for(int i=0;i<4;++i) {pWay[2*i]=apvts.getRawParameterValue("weg"+juce::String(i)+"X");pWay[2*i+1]=apvts.getRawParameterValue("weg"+juce::String(i)+"Y");}
    for(int i=0;i<5;++i) {pBend[2*i]=apvts.getRawParameterValue("bogen"+juce::String(i)+"X");pBend[2*i+1]=apvts.getRawParameterValue("bogen"+juce::String(i)+"Y");}

    pStichMode = apvts.getRawParameterValue ("stichModus");
    pStichNote = apvts.getRawParameterValue ("stichTon");
    for (int i = 0; i < stromscore::kMaxChords; ++i)
    {
        const juce::String n (i + 1);
        pSlotRoot[i] = apvts.getRawParameterValue ("slotRoot" + n);
        pSlotType[i] = apvts.getRawParameterValue ("slotType" + n);
        pSlotBars[i] = apvts.getRawParameterValue ("slotBars" + n);
    }
    startTimerHz (20);
}

bool StromscoreProcessor::isBusesLayoutSupported (const BusesLayout& layouts) const
{
    const auto out = layouts.getMainOutputChannelSet();
    return out == juce::AudioChannelSet::stereo() || out == juce::AudioChannelSet::mono();
}

void StromscoreProcessor::prepareToPlay (double sampleRate, int)
{
    currentRate = sampleRate;customInUse.store(0,std::memory_order_release);
    replayRelease.ensureSize(262144);
    inputBuffer.ensureSize (65536); sliceBuffer.ensureSize (65536); thruBuffer.ensureSize (65536);
    drumMerged.ensureSize (131072);
    auditionBuffer.ensureSize(65536);additionalMerged.ensureSize(131072);
    flushPending = true;
    generator.reset();alternatives.reset();
    previewGenerator.reset(); previewRunning = false;
    preview.prepare (sampleRate);
}

void StromscoreProcessor::reset()
{
    // Host/GUI request only: the audio thread owns the generators and preview state.
    flushPending.store (true);
}

stromscore::Settings StromscoreProcessor::currentSettings(int* fieldIndex,uint64_t* pointIdentity,uint64_t* fieldRevision) const
{
    stromscore::Settings s;if(fieldIndex)*fieldIndex=-1;if(pointIdentity)*pointIdentity=0;if(fieldRevision)*fieldRevision=0;
    const float overrideProfile=radioOverrides[4].load();
    const int requestedProfile=juce::roundToInt(overrideProfile>=0?overrideProfile:pProfile->load());
    const auto* profile=stromscore::composition::findProfile(static_cast<stromscore::composition::ProfileId>(requestedProfile));
    stromscore::selectStyle(s,profile?profile->id:requestedProfile==stromscore::composition::customStyleIndex?stromscore::composition::ProfileId::xmas:stromscore::composition::ProfileId::neutral);
    s.customField=requestedProfile==stromscore::composition::customStyleIndex;
    if(s.customField&&!customStateUnavailable.load(std::memory_order_acquire)){auto document=customStore.read();if(document.value){const auto& field=document.value->fields[document.value->active];if(fieldIndex)*fieldIndex=document.value->active;if(fieldRevision)*fieldRevision=document.revision;
        const bool driven=pDrive->load()>=.5f&&customInUse.load()&&sceneBar.load()>=0&&(hostPlaying.load()||pPreview->load()>=.5f);
        const float fieldX=driven?pointX.load():axisLive[0].load(),fieldY=driven?pointY.load():axisLive[1].load();
        const int point=stromscore::customstyle::nearest(field,fieldX,fieldY);
        if(point>=0){if(pointIdentity)*pointIdentity=field.points[point].material.id;s.favorite=field.points[point].material;s.customMorph=stromscore::composition::queryCustomMorph(field.points,field.morph,point,fieldX,fieldY);stromscore::selectStyle(s,s.favorite.idea.profile);}}else s.customSelectionAvailable=false;}
    if(s.customField&&(hostPlaying.load()||pPreview->load()>=.5f)){const auto actual=customMaterialInUse();if(actual.valid())stromscore::selectStyle(s,actual.idea.profile);}
    s.key = juce::roundToInt (pKey->load());
    s.x = axisLive[0].load(); s.y = axisLive[1].load(); s.z = axisLive[2].load();
    static constexpr int nums[] = { 0, 4, 3, 6, 5, 7, 5, 12 };
    static constexpr int dens[] = { 0, 4, 4, 8, 4, 8, 8, 8 };
    const int m = juce::jlimit (0, 7, juce::roundToInt (pMeter->load()));
    const auto signature = hostMeter.load();
    s.meterNum = m == 0 ? (int) (signature >> 16) : nums[m];
    s.meterDen = m == 0 ? (int) (signature & 0xffff) : dens[m];
    if (s.meterDen != 1 && s.meterDen != 2 && s.meterDen != 4 && s.meterDen != 8 && s.meterDen != 16) s.meterDen = 4;
    s.swing = pSwing->load();
    s.density=pDensity->load();
    const float overrideUnrest=radioOverrides[3].load();s.customUnrest=overrideUnrest>=0?overrideUnrest:pCustomUnrest->load();
    s.automaticDevelopment=automaticMaterial.load(std::memory_order_relaxed);
    for (int i = 0; i < stromscore::kNumLayers; ++i)
    {
        s.mute[i] = pMute[i]->load() >= 0.5f;
        s.solo[i] = pSolo[i]->load() >= 0.5f;
        s.layerIntensity[i] = pLayerIntensity[i]->load();
    }
    s.harmonyLock=pHarmonyLock->load()>=.5f;
    if(s.customField&&s.harmonyLock){const auto held=customMaterialInUse();if(held.valid()){s.favorite=held;stromscore::selectStyle(s,held.idea.profile);}}
    if(!s.automaticDevelopment){s.variation=diagnosticVariation.load();s.variety=diagnosticVariety.load();s.passing=diagnosticPassing.load();}
    s.dynamics = pDynamics->load() >= 0.5f;
    s.ccDynamics = ccOut[0].load();
    if (s.ccDynamics < 0 || s.ccDynamics > 119) s.ccDynamics = 0;
    s.ccExpression = ccOut[1].load();
    if (s.ccExpression < 0 || s.ccExpression > 119) s.ccExpression = 0;
    if (s.ccDynamics == s.ccExpression) s.ccDynamics = 0; // expression owns a shared controller number
    s.ccRange = true;
    for (int kind = 0; kind < 2; ++kind)
        for (int ch = 0; ch < 16; ++ch)
        { s.ccLo[kind][ch] = (int) pCcRange[kind][0][ch]->load(); s.ccHi[kind][ch] = (int) pCcRange[kind][1][ch]->load(); }
    if (handOverPending.load() && pDrive->load() < 0.5f) { s.x = stopX.load(); s.y = stopY.load(); }
    for (int i = 0; i < 3; ++i) s.follow[i] = pFollow[i]->load() >= 0.5f;
    s.padPattern = juce::roundToInt (pPad->load());
    s.bassPattern = juce::roundToInt (pBass->load());
    s.arpFigure = juce::roundToInt (pArp->load());
    s.arpRate = juce::roundToInt (pRate->load());
    s.change = juce::roundToInt (pChange->load());
    for (int i = 0; i < stromscore::kNumLayers; ++i)
        s.octave[i] = juce::roundToInt (pOctave[i]->load()) - 2;
    for (int i = 0; i < stromscore::kNumOutputs; ++i)
        s.channel[i] = juce::jlimit (1, 16, juce::roundToInt (pChannel[i]->load()) + 1);
    s.melody=pMelody->load()>=.5f;
    s.melodyLegato=pMelodyLegato->load()>=.5f;s.melodyMotif=pMelodyMotif->load()>=.5f;
    s.legato = pLegato->load() >= 0.5f;
    for (int i = 0; i < stromscore::kNumRanges; ++i)
    {
        s.rangeOn[i] = pRangeOn[i]->load() >= 0.5f;
        s.rangeLo[i] = juce::roundToInt (pRangeLo[i]->load());
        s.rangeHi[i] = juce::roundToInt (pRangeHi[i]->load());
    }
    s.custom = pCustom->load() >= 0.5f;
    for (int i = 0; i < stromscore::kMaxChords; ++i)
    {
        s.customChords[i].rootAbs = juce::roundToInt (pSlotRoot[i]->load());
        s.customChords[i].type = stromscore::kCustomTypes[juce::jlimit (0, stromscore::kNumCustomTypes - 1, juce::roundToInt (pSlotType[i]->load()))];
        s.customChords[i].bars = juce::roundToInt (pSlotBars[i]->load());
    }
    s.scene = pScene->load() >= 0.5f;
    s.entry = juce::jlimit (0, stromscore::kNumEntries - 1, juce::roundToInt (pEntry->load()));
    s.seed = juce::roundToInt (pSeed->load());
    s.buildBars = juce::roundToInt(pBuild->load());
    s.hardness = pHardness->load();
    s.sceneBars = juce::roundToInt(pSceneLen->load());
    s.ending = juce::jlimit (0, stromscore::kNumEndings - 1, juce::roundToInt (pEnding->load()));
    s.motif = pMotif->load() >= 0.5f;
    s.inertia = true;   // Traegheit ist im Plugin immer an
    s.drive = pDrive->load() >= 0.5f;
    s.driveGeneration = driveGeneration.load();
    s.driveX = pDriveX->load(); s.driveY = pDriveY->load();
    s.driveFrom = juce::roundToInt(pDriveFrom->load())-1;
    s.driveBars = juce::roundToInt(pDriveBars->load());
    s.driveCurve = juce::jlimit (0, stromscore::kNumCurves - 1, juce::roundToInt (pCurve->load()));
    s.endRequested=pEndRequest->load()>=.5f;
    s.route.count=juce::roundToInt(pRouteCount->load());
    for(int i=0;i<4;++i) s.route.points[(size_t)i]={pWay[2*i]->load(),pWay[2*i+1]->load()};
    for(int i=0;i<5;++i) s.route.bends[(size_t)i]={pBend[2*i]->load(),pBend[2*i+1]->load()};
    s.stichFixed = juce::roundToInt (pStichMode->load()) == 0;
    s.stichNote = juce::jlimit (0, 127, juce::roundToInt (pStichNote->load()));
    // Listening mask only: never write the stored musical activation/mute parameters.
    // Like an unavailable melody, a disabled drum module does not join the solo group.
    if(drums.outputEnabled()&&pDrumSolo->load()>=.5f&&!stromscore::hasSolo(s))
        for(auto& mute:s.mute)mute=true;
    if(s.harmonyLock){
        if(restoreRevision.load(std::memory_order_acquire)!=restoredRevision.load(std::memory_order_acquire))harmonyLockRestore.read(s.lockedHarmony);
        else harmonyLockView.read(s.lockedHarmony);
    }
    if(s.harmonyLock||s.custom||s.meterNum!=4||s.meterDen!=4)s.customMorph={};
    return s;
}

bool StromscoreProcessor::drumOutputAudible() const
{
    if(!drums.outputEnabled())return false;
    const bool solo=pDrumSolo->load()>=.5f;
    return stromscore::hasSolo(currentSettings())||solo ? solo : pDrumMute->load()<.5f;
}

// Controller am MIDI-Eingang (z. B. Nuances-Fader) bewegen Faerbung, Intensitaet und Unruhe
void StromscoreProcessor::handleControllers (const juce::MidiBuffer& incoming)
{
    float last[3] = { -1.0f, -1.0f, -1.0f };
    for (const auto meta : incoming)
    {
        if (meta.numBytes > 3) continue;
        const auto msg = meta.getMessage();
        if (msg.isNoteOn() && learnLayer.load() >= 0)   // Anlernen: erste und zweite gedrueckte Taste
        {
            if (learnFirst.load() < 0) learnFirst.store (msg.getNoteNumber());
            else if (learnSecond.load() < 0 && msg.getNoteNumber() != learnFirst.load()) learnSecond.store (msg.getNoteNumber());
        }
        if (msg.isNoteOn() && learnTone.load() && learnToneNote.load() < 0) learnToneNote.store (msg.getNoteNumber());
        if (! msg.isController()) continue;
        for (int a = 0; a < 3; ++a)
        {
            const int cc = ccNumber[a].load();
            if (cc > 0 && msg.getControllerNumber() == cc)
                last[a] = (float) msg.getControllerValue() / 127.0f;
        }
    }
    for (int a = 0; a < 3; ++a)
        if (last[a] >= 0.0f)
        {
            if(radio.active.load(std::memory_order_relaxed))radio.stop();
            axisLive[a].store (last[a]);
            pendingMidiAxis[a].store (last[a]); // GUI/host publication is deferred; no listener locks in audio processing.
        }
}

// Keyboard/audition can use channels outside the generator routing. Reset/bypass must stop them too.
void StromscoreProcessor::flushAdditionalVoices (juce::MidiBuffer& midi, juce::MidiBuffer& auditionMidi)
{
    for (int ch = 0; ch < 16; ++ch)
    {
        for (int note = 0; note < 128; ++note)
            if (thruSounding[ch].test ((size_t) note))
                midi.addEvent (juce::MidiMessage::noteOff (ch + 1, note), 0);
        if (auditionNote >= 0 && ((auditionMask >> ch) & 1))
            auditionMidi.addEvent (juce::MidiMessage::noteOff (ch + 1, auditionNote), 0);
        thruSounding[ch].reset();
    }
    thruActiveMask = 0; auditionNote = -1; auditionMask = 0; auditionLeft = 0;
}

// Beendet alles, was noch klingt, und schickt zur Sicherheit "Alle Noten aus" (CC 123) auf den benutzten Kanaelen
void StromscoreProcessor::flushSounding (juce::MidiBuffer& midi, bool forceAllNotesOff)
{
    uint32_t configured = 0;
    for (auto* c : pChannel) configured |= 1u << juce::jlimit (0, 15, juce::roundToInt (c->load()));
    for (int ch = 0; ch < 16; ++ch)
    {
        bool any = forceAllNotesOff && ((configured >> ch) & 1u) != 0;
        for (int note = 0; note < 128; ++note)
            if (sounding[ch].test ((size_t) note))
            {
                midi.addEvent (juce::MidiMessage::noteOff (ch + 1, note), 0);
                any = true;
            }
        sounding[ch].reset();
        if (any) midi.addEvent (juce::MidiMessage::allNotesOff (ch + 1), 0);
    }
}

void StromscoreProcessor::emit (const stromscore::EventList& list, juce::MidiBuffer& midi, juce::AudioBuffer<float>& audio, bool withPreview, bool toMidi)
{
    const int n = audio.getNumSamples();
    withPreview = withPreview && audio.getNumChannels() > 1;   // Vorhoeren nur in Stereo
    float* l = audio.getWritePointer (0);
    float* r = audio.getNumChannels() > 1 ? audio.getWritePointer (1) : nullptr;
    int rendered = 0;
    for (int i = 0; i < list.size; ++i)
    {
        const auto& e = list.events[(size_t) i];
        if (e.type == 1)   // Dynamik-Controller: nur an die Spuren, nicht in den Testklang
        {
            if (toMidi) {midi.addEvent (juce::MidiMessage::controllerEvent (e.channel, e.note, e.velocity), e.offset);lastOutputCc[e.channel-1][e.note]=uint8_t(e.velocity);knownOutputCc[e.channel-1].set(size_t(e.note));}
            continue;
        }
        if (! toMidi)
        {
            if (e.velocity > 0) activity[e.out % stromscore::kNumOutputs].store (1.0f);
        }
        else if (e.velocity > 0)
        {
            midi.addEvent (juce::MidiMessage::noteOn (e.channel, e.note, (juce::uint8) e.velocity), e.offset);
            lastVelocity[(e.channel-1)&15][e.note]=uint8_t(e.velocity);
            sounding[(e.channel - 1) & 15].set ((size_t) e.note);
            activity[e.out % stromscore::kNumOutputs].store (1.0f);
        }
        else
        {
            midi.addEvent (juce::MidiMessage::noteOff (e.channel, e.note), e.offset);
            sounding[(e.channel - 1) & 15].reset ((size_t) e.note);
        }

        if (withPreview)
        {
            const int upTo = juce::jlimit (rendered, n, e.offset);
            if (upTo > rendered) preview.render (l + rendered, r + rendered, upTo - rendered);
            rendered = upTo;
            preview.handle (e);
        }
    }
    if (withPreview && rendered < n)
        preview.render (l + rendered, r + rendered, n - rendered);
}

void StromscoreProcessor::restorePlaybackControllers(juce::MidiBuffer& midi,int offset)
{
    for(int ch=0;ch<16;++ch){auto& changed=capturePlayback.changedControllers[ch];
        for(int cc=0;cc<128;++cc)if(changed.test(size_t(cc))&&knownOutputCc[ch].test(size_t(cc)))
            midi.addEvent(juce::MidiMessage::controllerEvent(ch+1,cc,lastOutputCc[ch][cc]),offset);
        changed.reset();
    }
}

void StromscoreProcessor::processBlock (juce::AudioBuffer<float>& audio, juce::MidiBuffer& midi)
{
    juce::ScopedNoDenormals noDenormals;
    stromscore::Transport t;
    t.sampleRate = currentRate > 0.0 ? currentRate : 48000.0;
    t.bpm = hostBpm.load();
    if (auto* head = getPlayHead())
        if (auto pos = head->getPosition())
        {
            t.playing = pos->getIsPlaying();
            if (auto ppq = pos->getPpqPosition()) t.ppq = *ppq; else t.playing = false;
            if (auto bpm = pos->getBpm()) { t.bpm = *bpm; hostBpm = *bpm; }
            if (auto sig = pos->getTimeSignature()) { hostMeter.store (((unsigned) juce::jlimit (1, 16, sig->numerator) << 16) | (unsigned) sig->denominator); }
        }
    if(radio.active.load(std::memory_order_relaxed)&&t.playing)radio.quarters.store(radio.quarters.load(std::memory_order_relaxed)+audio.getNumSamples()*t.bpm/(60.*t.sampleRate),std::memory_order_release);
    replayRelease.clear();
    if(capturePlayback.active()){
        if(t.playing){capturePlayback.stop(replayRelease);restorePlaybackControllers(replayRelease,0);}
        else{audio.clear();midi.clear();capturePlayback.render(midi,audio.getNumSamples(),t.sampleRate);if(!capturePlayback.engaged.load())restorePlaybackControllers(midi,capturePlayback.endOffset);return;}
    }
    if(t.playing&&capturePlayback.pending())capturePlayback.stop(replayRelease);
    midiCapture.before(t.playing,t.bpm,meterNum.load(),meterDen.load(),[&](auto emit){
        for(int ch=0;ch<16;++ch){
            for(int cc=0;cc<128;++cc)if(knownOutputCc[ch].test(size_t(cc))){uint8_t d[]={uint8_t(0xb0+ch),uint8_t(cc),lastOutputCc[ch][cc]};emit(d,3);}
            auto held=sounding[ch]|thruSounding[ch];if(drumMixActive)held|=drumMixer.held(ch);
            if(auditionNote>=0&&((auditionMask>>ch)&1))held.set(size_t(auditionNote));
            for(int n=0;n<128;++n)if(held.test(size_t(n))){const int v=drumMixActive?drumMixer.velocity(ch,n):0;uint8_t d[]={uint8_t(0x90+ch),uint8_t(n),uint8_t(v?v:lastVelocity[ch][n]?lastVelocity[ch][n]:100)};emit(d,3);}
        }
    });
    inputBuffer.clear();
    for (const auto meta : midi) if (meta.numBytes <= 3) inputBuffer.addEvent (meta.data, meta.numBytes, meta.samplePosition);
    midi.clear();
    auto it = inputBuffer.cbegin();
    const auto end = inputBuffer.cend();
    const int total = audio.getNumSamples();
    int start = 0;
    // Bounded chunks protect the fixed engine event list; every incoming event retains its exact sample position.
    while (start < total)
    {
        sliceBuffer.clear();
        while (it != end && (*it).samplePosition <= start)
        {
            const auto meta = *it;
            sliceBuffer.addEvent (meta.data, meta.numBytes, 0); ++it;
        }
        int finish = std::min (total, start + 512);
        if (it != end && (*it).samplePosition > start) finish = std::min (finish, (*it).samplePosition);
        auto sliceTransport = t;
        sliceTransport.ppq += (double) start * t.bpm / (60.0 * t.sampleRate);
        juce::AudioBuffer<float> view (audio.getArrayOfWritePointers(), audio.getNumChannels(), start, finish - start);
        processSlice (view, sliceBuffer, sliceTransport);
        midi.addEvents (sliceBuffer, 0, finish - start, start);
        start = finish;
    }
    midiCapture.output(midi,t.playing,total,t.sampleRate,t.bpm,meterNum.load(),meterDen.load());
    if(!replayRelease.isEmpty()){replayRelease.addEvents(midi,0,-1,0);midi.swapWith(replayRelease);}
    if(!t.playing&&capturePlayback.pending()){
        audio.clear();flushSounding(midi,false);thruBuffer.clear();auditionBuffer.clear();flushAdditionalVoices(thruBuffer,auditionBuffer);additionalMixActive=false;
        midi.addEvents(thruBuffer,0,-1,0);midi.addEvents(auditionBuffer,0,-1,0);
        capturePlayback.render(midi,total,t.sampleRate);if(!capturePlayback.engaged.load())restorePlaybackControllers(midi,capturePlayback.endOffset);
    }

}

void StromscoreProcessor::processSlice (juce::AudioBuffer<float>& audio, juce::MidiBuffer& midi, const stromscore::Transport& t)
{
    audio.clear();
    events.clear();
    const bool resumedBypass=wasBypassed;
    if (wasBypassed) { generator.reset();alternatives.reset(); wasBypassed = false; }
    const bool shouldFlush = flushPending.exchange (false);
    drums.tryRead(drumSettings,drumRevision);
    drumEvents.clear();
    if(!drumMixActive&&((drumSettings.enabled&&t.playing)||drumSequencer.active())){
        drumMixer.prime([this](int ch){auto notes=sounding[ch]|thruSounding[ch];
            if(auditionNote>=0&&(auditionMask&(1<<ch)))notes.set(static_cast<size_t>(auditionNote));return notes;});
        drumMixActive=true;
    }
    if(shouldFlush&&drumMixActive)drumSequencer.stop(drumEvents);
    thruBuffer.clear();auditionBuffer.clear();
    if (shouldFlush)
    {
        customInUse.store(0,std::memory_order_release);
        flushAdditionalVoices (thruBuffer,auditionBuffer);
        generator.reset();alternatives.reset(); previewGenerator.reset(); previewRunning = false; preview.reset();
    }
    handleControllers (midi);
    passThrough (midi, thruBuffer, audio.getNumSamples());
    if(!additionalMixActive&&(!thruBuffer.isEmpty()||!auditionBuffer.isEmpty())){
        keyboardClaims.prime([this](int ch){return sounding[ch];});
        auditionClaims.prime([this](int ch){return sounding[ch];});
        additionalMixActive=true;
    }
    midi.clear();
    if (shouldFlush) flushSounding (midi, false);
    hostPlaying.store (t.playing);
    int liveField=-1;uint64_t livePoint=0,liveFieldRevision=0;
    const auto settings = currentSettings(&liveField,&livePoint,&liveFieldRevision);
    const auto restore=restoreRevision.load(std::memory_order_acquire);
    if((shouldFlush||resumedBypass)&&restore==restoredRevision.load(std::memory_order_relaxed)){
        InterpretationView retained;
        if(interpretationView.read(retained)&&retained.automatic==settings.automaticDevelopment&&generator.interpretationAllowed(retained.idea,settings,true))generator.useInterpretationAtStart(retained.idea);
    }
    if(shouldFlush&&restore!=restoredRevision.load(std::memory_order_relaxed)){
        InterpretationView view;
        if(interpretationRestore.read(view)){
            if(view.automatic==settings.automaticDevelopment&&generator.interpretationAllowed(view.idea,settings,true))generator.useInterpretationAtStart(view.idea);
            else if(view.idea.valid)alternatives.status=stromscore::composition::AlternativeStatus::unavailable;
            restoredRevision.store(restore,std::memory_order_release);
        }
    }
    const bool drumSolo=pDrumSolo->load()>=.5f;
    drumAudible=drumSettings.enabled&&((stromscore::hasSolo(settings)||drumSolo)?drumSolo:pDrumMute->load()<.5f);
    if(!drumAudible)drumActivity.store(0.0f,std::memory_order_relaxed);
    if(ccOutputWasEnabled&&!settings.dynamics){
        // Own only the assignments enabled by this instance, including mappings
        // changed earlier in the session. Ranges never restrict this neutral reset.
        for(int channel=1;channel<=16;++channel){
            auto& owned=expressionControllers[channel-1];
            for(int controller=1;controller<120;++controller)if(owned.test(controller)){
                midi.addEvent(juce::MidiMessage::controllerEvent(channel,controller,127),0);
                lastOutputCc[channel-1][controller]=127;knownOutputCc[channel-1].set(size_t(controller));
            }
            owned.reset();
        }
    }
    ccOutputWasEnabled=settings.dynamics;
    if(settings.dynamics)for(int channel:settings.channel){
        if(settings.ccDynamics>0)expressionControllers[channel-1].set(settings.ccDynamics);
        if(settings.ccExpression>0)expressionControllers[channel-1].set(settings.ccExpression);
    }
    meterNum.store (settings.meterNum); meterDen.store (settings.meterDen);
    const bool withPreview = pPreview->load() >= 0.5f && !capturePlayback.engaged.load(std::memory_order_relaxed);
    if(previewRunning&&(t.playing||!withPreview)){InterpretationView view;
        if(interpretationView.read(view)&&view.automatic==settings.automaticDevelopment){
            auto idea=view.idea;if(!idea.valid&&previewGenerator.wendung()>=0&&previewGenerator.profileInUse()==settings.profile)idea=previewGenerator.captureInterpretation(settings);
            if(generator.interpretationAllowed(idea,settings,true))generator.useInterpretationAtStart(idea);}}
    auto requestTransport=t;
    if(withPreview&&!t.playing){requestTransport.playing=true;requestTransport.ppq=previewPpq;requestTransport.bpm=hostBpm.load()>1.?hostBpm.load():120.;}
    const bool ready=t.playing?generator.interpretationContextReady(settings,t):withPreview?previewGenerator.interpretationContextReady(settings,requestTransport):true;
    const auto requested=alternativeRequest.load(std::memory_order_acquire);
    const auto command=ready&&requested!=alternativeConsumed?static_cast<stromscore::composition::AlternativeCommand>(requested&3):stromscore::composition::AlternativeCommand::none;
    if(ready)alternativeConsumed=requested;
    const auto musicalSettings=generator.customPlanningSettings(settings);
    if(t.playing||!withPreview)alternatives.before(generator,t,musicalSettings,audio.getNumSamples(),command);
    generator.process (t, settings, audio.getNumSamples(), events);
    if(t.playing||!withPreview)observeCustom(generator,settings);
    customInUse.store(generator.customIdentityInUse(),std::memory_order_release);
    if(t.playing||!withPreview)alternatives.after(generator,t,audio.getNumSamples());
    if(t.playing||!withPreview){
        alternativeStatus.store(static_cast<int>(alternatives.status));alternativeHistory.store(alternatives.historySize);
        interpretationView.publish({generator.activeInterpretation(),settings.automaticDevelopment});
        harmonyLockView.publish(generator.harmonyLockMaterial());
    }
    if (events.overflow)
    {
        // Never forward a partial list with potentially missing note-offs.
        events.clear(); generator.reset();alternatives.reset(); flushSounding (midi, true); preview.reset();
    }
    publish (generator, t.playing);
    wendung.store (t.playing ? generator.wendung() : -1);
    styleIndex.store (generator.styleWendung());
    genreInUse.store (generator.genreInUse());profileInUse.store(static_cast<int>(generator.profileInUse()));
    nextRoot.store (generator.nextRoot()); nextType.store (generator.nextType()); chordProgress.store (generator.chordProgress());
    chordIndex.store (t.playing ? generator.chordInWendung() : -1);
    chordRoot.store (generator.chordRoot());
    chordType.store (generator.chordType());

    if (! withPreview) preview.reset();

    // Vorhoeren ohne Wiedergabe: eigene Uhr im Projekttempo, nur der Testklang, kein MIDI an die Spuren
    if (withPreview && ! t.playing)
    {
        if (! previewRunning) { previewGenerator.reset();if(generator.interpretationAllowed(generator.activeInterpretation(),settings))previewGenerator.useInterpretationAtStart(generator.activeInterpretation()); preview.reset(); previewPpq = 0.0; previewRunning = true; }
        stromscore::Transport own;
        own.playing = true; own.ppq = previewPpq; own.sampleRate = t.sampleRate;
        own.bpm = hostBpm.load() > 1.0 ? hostBpm.load() : 120.0;
        previewEvents.clear();
        alternatives.before(previewGenerator,own,previewGenerator.customPlanningSettings(settings),audio.getNumSamples(),command);
        previewGenerator.process (own, settings, audio.getNumSamples(), previewEvents);
        observeCustom(previewGenerator,settings);
        customInUse.store(previewGenerator.customIdentityInUse(),std::memory_order_release);
        alternatives.after(previewGenerator,own,audio.getNumSamples());
        alternativeStatus.store(static_cast<int>(alternatives.status));alternativeHistory.store(alternatives.historySize);
        interpretationView.publish({previewGenerator.activeInterpretation(),settings.automaticDevelopment});
        harmonyLockView.publish(previewGenerator.harmonyLockMaterial());
        previewPpq += (double) audio.getNumSamples() / (own.sampleRate * 60.0 / own.bpm);
        publish (previewGenerator, true);
        wendung.store (previewGenerator.wendung());
        styleIndex.store (previewGenerator.styleWendung());
        genreInUse.store (previewGenerator.genreInUse());profileInUse.store(static_cast<int>(previewGenerator.profileInUse()));
        nextRoot.store (previewGenerator.nextRoot()); nextType.store (previewGenerator.nextType()); chordProgress.store (previewGenerator.chordProgress());
        chordIndex.store (previewGenerator.chordInWendung());
        chordRoot.store (previewGenerator.chordRoot());
        chordType.store (previewGenerator.chordType());
        emit (previewEvents, midi, audio, true, false);
    }
    else
    {
        if (previewRunning) { previewGenerator.reset(); preview.reset(); previewRunning = false; }   // DAW startet: ihr Takt uebernimmt
        emit (events, midi, audio, withPreview);
    }

    // Stopp: was noch klingt (z. B. weil der Host zwischendurch zurueckgesetzt hat) sicher beenden
    if (! t.playing)
        flushSounding (midi, wasPlaying);
    wasPlaying = t.playing;
    finishAdditionalSlice(midi);
    finishDrumSlice(t,audio.getNumSamples(),midi);
    if(liveCapture.load(std::memory_order_relaxed))publishLive(previewRunning?previewGenerator:generator,settings,previewRunning,liveField,livePoint,liveFieldRevision);
}

void StromscoreProcessor::finishAdditionalSlice(juce::MidiBuffer& midi)
{
    if(additionalMixActive){
        mergeAdditionalEvents(keyboardClaims,midi,thruBuffer,additionalMerged);
        mergeAdditionalEvents(auditionClaims,additionalMerged,auditionBuffer,midi);
        bool held=auditionNote>=0;for(const auto& notes:thruSounding)held|=notes.any();
        if(!held)additionalMixActive=false;
    }else{midi.addEvents(thruBuffer,0,-1,0);midi.addEvents(auditionBuffer,0,-1,0);}
}

void StromscoreProcessor::finishDrumSlice(const stromscore::Transport& t,int samples,juce::MidiBuffer& midi,bool forceStop)
{
    if(!drumMixActive)return; // Disabled: preserve the complete existing MIDI bytes and ordering.
    if(forceStop)drumSequencer.stop(drumEvents);else drumSequencer.process(t,drumSettings,samples,drumEvents,drumAudible);
    if(forceStop)drumActivity.store(0.0f,std::memory_order_relaxed);
    else for(int i=0;i<drumEvents.size;++i)if(drumEvents.events[i].velocity>0)drumActivity.store(1.0f,std::memory_order_relaxed);
    mergeDrumEvents(drumMixer,midi,drumEvents,drumMerged);midi.swapWith(drumMerged);
    drumPlayhead.store(drumSequencer.playhead,std::memory_order_relaxed);
    if((!drumSettings.enabled||!t.playing)&&!drumSequencer.active())drumMixActive=false;
}

int StromscoreProcessor::channelMaskForRange (int r) const
{
    int mask = 0;
    for (int o = 0; o < stromscore::kNumOutputs; ++o)
        if (stromscore::kOutputRange[o] == r)
            mask |= 1 << juce::jlimit (0, 15, juce::roundToInt (pChannel[o]->load()));
    return mask;
}

// Durchleiten und Vorhoeren: eigene Buchfuehrung, getrennt von den Noten der Engine
void StromscoreProcessor::passThrough (const juce::MidiBuffer& incoming, juce::MidiBuffer& out, int numSamples)
{
    auto releaseChannels = [this, &out] (int mask)
    {
        for (int ch = 0; ch < 16; ++ch)
        {
            if (((mask >> ch) & 1) == 0) continue;
            for (int n = 0; n < 128; ++n)
                if (thruSounding[ch].test ((size_t) n)) out.addEvent (juce::MidiMessage::noteOff (ch + 1, n), 0);
            thruSounding[ch].reset();
        }
    };
    const int mask = thruMask.load() & 0xffff;
    if (mask != thruActiveMask)   // Fenster zu oder Kanal gewechselt: was noch klingt, endet
    {
        releaseChannels (thruActiveMask & ~mask);
        thruActiveMask = mask;
    }
    if (mask != 0)
        for (const auto meta : incoming)
        {
            if (meta.numBytes > 3) continue;
        const auto msg = meta.getMessage();
            if (! msg.isNoteOnOrOff()) continue;
            const int n = msg.getNoteNumber();
            for (int ch = 0; ch < 16; ++ch)
            {
                if (((mask >> ch) & 1) == 0) continue;
                if (msg.isNoteOn())
                {
                    if (thruSounding[ch].test ((size_t) n)) out.addEvent (juce::MidiMessage::noteOff (ch + 1, n), meta.samplePosition);
                    out.addEvent (juce::MidiMessage::noteOn (ch + 1, n, msg.getVelocity()), meta.samplePosition);
                    lastVelocity[ch][n]=msg.getVelocity();
                    thruSounding[ch].set ((size_t) n);
                }
                else if (thruSounding[ch].test ((size_t) n))
                {
                    out.addEvent (juce::MidiMessage::noteOff (ch + 1, n), meta.samplePosition);
                    thruSounding[ch].reset ((size_t) n);
                }
            }
        }

    // Vorhoeren: ein Ton, nach etwa 0,4 Sekunden wieder aus
    auto stopAudition = [this, &out] (int at)
    {
        for (int ch = 0; ch < 16; ++ch)
            if ((auditionMask >> ch) & 1) auditionBuffer.addEvent (juce::MidiMessage::noteOff (ch + 1, auditionNote), at);
        auditionNote = -1; auditionMask = 0; auditionLeft = 0;
    };
    const int req = auditionNoteReq.exchange (-1);
    if (req >= 0)
    {
        if (auditionNote >= 0) stopAudition (0);
        auditionNote = juce::jlimit (0, 127, req);
        auditionMask = auditionMaskReq.load() & 0xffff;
        auditionLeft = juce::roundToInt (0.4 * (currentRate > 0.0 ? currentRate : 48000.0));
        for (int ch = 0; ch < 16; ++ch)
            if ((auditionMask >> ch) & 1) auditionBuffer.addEvent (juce::MidiMessage::noteOn (ch + 1, auditionNote, (juce::uint8) 100), 0);
    }
    if (auditionNote >= 0)
    {
        if (auditionLeft < numSamples) stopAudition (juce::jlimit (0, juce::jmax (0, numSamples - 1), auditionLeft));
        else auditionLeft -= numSamples;
    }
}

StromscoreProcessor::~StromscoreProcessor()
{
    stopTimer();setLiveEnabled(false);
    apvts.removeParameterListener("komponist",this);apvts.removeParameterListener("customUnruhe",this);
    apvts.removeParameterListener ("fahrt", this);
    apvts.removeParameterListener ("fahrtX", this); apvts.removeParameterListener ("fahrtY", this);
    for (auto* id : kAxisIds) apvts.removeParameterListener (id, this);
}

// Fahrt aus (Knopf oder Automation) waehrend die Musik faehrt: die Position des klingenden Punkts wird zu A
void StromscoreProcessor::parameterChanged (const juce::String& id, float value)
{
    const bool own=publishingRadio==this;
    if(own&&!radio.active.load(std::memory_order_acquire))return;
    if(!own&&(radio.active.load(std::memory_order_relaxed)||radioPublishing.load())){
        const char* ids[]={"faerbung","intensitaet","unruhe","customUnruhe","komponist"};for(int i=0;i<5;++i)if(id==ids[i])radioOverrides[i].store(value,std::memory_order_release);
        radio.stop();
    }
    if(id=="komponist"||id=="customUnruhe")return;
    for (int a = 0; a < 3; ++a)
        if (id == kAxisIds[a])
        {
            if (publishingMidiAxes != this) { axisLive[a].store (value); pendingMidiAxis[a].store (-1.0f); }
            return;
        }
    if (id == "fahrtX" || id == "fahrtY") { targetSet.store (true); return; }
    if (inHandOver) return;
    if (value >= 0.5f)
    {
        driveGeneration.fetch_add (1); driveArrived.store (false); handOverPending.store (false);
        driveOutcome.store (0); targetSet.store (true); return;
    }
    if (sceneBar.load() < 0) return;
    driveOutcome.store (4);
    stopX.store (pointX.load()); stopY.store (pointY.load());
    handOverPending.store (true);
    if (juce::MessageManager::getInstance()->isThisTheMessageThread()) serviceDrive();
}

void StromscoreProcessor::serviceDrive()
{
    const char* radioIds[]={"faerbung","intensitaet","unruhe","customUnruhe","komponist"};
    for(int i=0;i<5;++i){const float v=radioOverrides[i].load(std::memory_order_acquire);if(v<0)continue;const auto* old=publishingRadio;publishingRadio=this;auto* p=apvts.getParameter(radioIds[i]);p->setValueNotifyingHost(p->convertTo0to1(v));publishingRadio=old;float expected=v;radioOverrides[i].compare_exchange_strong(expected,-1.f);}

    for (int a = 0; a < 3; ++a)
    {
        const float value = pendingMidiAxis[a].exchange (-1.0f);
        if (value < 0.0f || axisLive[a].load() != value) continue;
        const auto* previous = publishingMidiAxes; publishingMidiAxes = this;
        axisParam[a]->setValueNotifyingHost (value);
        publishingMidiAxes = previous;
    }
    // Ankunft bei B: B wird zu A, die Fahrt schaltet sich aus
    if (driveArrived.load() && publishedDriveGeneration.load() == driveGeneration.load() && pDrive->load() >= 0.5f)
    {
        driveOutcome.store (juce::roundToInt (pCurve->load()) == stromscore::CurveWave ? 2 : 1);
        stopX.store (pointX.load()); stopY.store (pointY.load()); handOverPending.store (true);
    }
    if (handOverPending.load()) { handOver(); handOverPending.store (false); }
}

void StromscoreProcessor::markTargetSet (bool visible)
{
    targetSet.store (visible);
    updateHostDisplay (juce::AudioProcessorListener::ChangeDetails{}.withNonParameterStateChanged (true));
}

void StromscoreProcessor::beginManualPosition()
{
    radio.stop();
    inHandOver.store (true);
    if (pDrive->load() >= 0.5f)
    {
        auto* p = apvts.getParameter ("fahrt");
        p->beginChangeGesture(); p->setValueNotifyingHost (0); p->endChangeGesture();
        driveOutcome.store (3);
    }
    handOverPending.store (false); driveArrived.store (false);
    inHandOver.store (false);
}

juce::String StromscoreProcessor::ccChannelDescription (int channel) const
{
    juce::StringArray roles;
    const auto names = outputNames();
    for (int i = 0; i < stromscore::kNumOutputs; ++i)
        if (juce::roundToInt (pChannel[i]->load()) + 1 == channel) roles.add (names[i]);
    return "Kanal " + juce::String (channel) + u8 (" – ") + (roles.isEmpty() ? u8 ("nicht zugeordnet") : roles.joinIntoString (", "));
}

void StromscoreProcessor::handOver()
{
    if (inHandOver) return;
    inHandOver = true;
    const float x = stopX.load(), y = stopY.load();
    auto set = [this] (const char* id, float v)
    {
        if (auto* prm = apvts.getParameter (id))
        {
            prm->beginChangeGesture();
            prm->setValueNotifyingHost (prm->convertTo0to1 (v));
            prm->endChangeGesture();
        }
    };
    set ("faerbung", x);
    set ("intensitaet", y);
    if (pDrive->load() >= 0.5f) set ("fahrt", 0.0f);
    inHandOver = false;
}

void StromscoreProcessor::publish (const stromscore::Generator& g, bool playing)
{
    sceneBar.store (playing ? g.sceneBar() : -1);
    sceneEntry.store (g.sceneEntry());
    activeSceneSeed.store(g.activeSeed());
    sceneOver.store (playing && g.sceneOver());
    if (playing) { pointX.store (g.pointX()); pointY.store (g.pointY()); }
    publishedDriveGeneration.store (g.driveGenerationNow());
    driveArrived.store (playing && g.driveArrived());
    driveProgress.store (g.driveProgress());
    driveFromLive.store (playing ? g.driveFromNow() : -1);
}

void StromscoreProcessor::processBlockBypassed (juce::AudioBuffer<float>& audio, juce::MidiBuffer& midi)
{
    audio.clear();
    midi.clear();
    if (! wasBypassed)
    {
        generator.reset();alternatives.reset();
        previewGenerator.reset(); previewRunning = false;
        auto& output = drumMixActive ? sliceBuffer : midi;
        output.clear();
        thruBuffer.clear();auditionBuffer.clear();
        flushAdditionalVoices (thruBuffer,auditionBuffer);
        flushSounding (output, true);
        for (auto& b : thruSounding) b.reset();
        thruActiveMask = 0;
        preview.reset();
        wasPlaying = false;
        wasBypassed = true;
        finishAdditionalSlice(output);
        drumEvents.clear();stromscore::Transport stopped;
        finishDrumSlice(stopped,audio.getNumSamples(),output,true);
        if (&output != &midi) midi.addEvents(output,0,-1,0);
    }
    replayRelease.clear();capturePlayback.stop(replayRelease);restorePlaybackControllers(replayRelease,0);midi.addEvents(replayRelease,0,-1,0);
    midiCapture.output(midi,false,0,currentRate>0?currentRate:48000,hostBpm.load()>1?hostBpm.load():120,meterNum.load(),meterDen.load());

    if(liveCapture.load(std::memory_order_relaxed)){auto stopped=liveAudio;stopped.playing=stopped.preview=false;stopped.bypassed=true;stopped.sequence=++liveSequence;for(auto& r:stopped.roles)r.claims=0;liveView.publish(stopped);}
}

void StromscoreProcessor::getStateInformation (juce::MemoryBlock& destData)
{
    auto state = apvts.copyState();
    const auto rc=radio.config();juce::ValueTree rt("RADIO");rt.setProperty("speed",rc.speed,nullptr);rt.setProperty("dwell",rc.dwell,nullptr);rt.setProperty("maxY",rc.maxY,nullptr);rt.setProperty("maxZ",rc.maxZ,nullptr);rt.setProperty("rotate",rc.rotate,nullptr);rt.setProperty("styleFrequency",rc.styleFrequency,nullptr);auto oldRadio=state.getChildWithName("RADIO");if(oldRadio.isValid())state.removeChild(oldRadio,nullptr);state.addChild(rt,-1,nullptr);
    state.setProperty("styleSchema",6,nullptr);
    state.setProperty("customJam",customJam.load(),nullptr);
    auto oldCustom=state.getChildWithName("CUSTOM_LIBRARY");if(oldCustom.isValid())state.removeChild(oldCustom,nullptr);
    state.addChild(stromscore::customstyle::libraryState(customLibrary()),-1,nullptr);
    state.removeProperty("automaticMaterial",nullptr);
    for(const char* obsolete:{"variation","abwechslung","durchgaenge"}){auto old=state.getChildWithProperty("id",obsolete);if(old.isValid())state.removeChild(old,nullptr);}
    auto oldLock=state.getChildWithName("HARMONY_LOCK");if(oldLock.isValid())state.removeChild(oldLock,nullptr);
    const auto locked=currentSettings().lockedHarmony;
    if(locked.valid)state.addChild(harmonyLockState(locked),-1,nullptr);
    auto oldHeld=state.getChildWithName("CUSTOM_HELD");if(oldHeld.isValid())state.removeChild(oldHeld,nullptr);
    if(juce::roundToInt(pProfile->load())==stromscore::composition::customStyleIndex&&pHarmonyLock->load()>=.5f){const auto held=customMaterialInUse();if(held.valid()){juce::ValueTree value("CUSTOM_HELD");value.addChild(stromscore::customstyle::materialState(held),-1,nullptr);state.addChild(value,-1,nullptr);}}
    auto oldIdea=state.getChildWithName("INTERPRETATION");if(oldIdea.isValid())state.removeChild(oldIdea,nullptr);
    stromscore::composition::Interpretation idea;
    if(currentInterpretation(idea)&&idea.valid)state.addChild(interpretationState(idea),-1,nullptr);
    for (auto child : state)
        for (int a = 0; a < 3; ++a)
            if (child.getProperty ("id").toString() == kAxisIds[a]) child.setProperty ("value", axisLive[a].load(), nullptr);
    state.setProperty ("theme", uiTheme.load(), nullptr);
    state.setProperty ("uiW", uiWidth.load(), nullptr);
    state.setProperty ("ccFaerbung", ccNumber[0].load(), nullptr);
    state.setProperty ("ccIntensitaet", ccNumber[1].load(), nullptr);
    state.setProperty ("ccUnruhe", ccNumber[2].load(), nullptr);
    state.setProperty ("ccDynamik", ccOut[0].load(), nullptr);
    state.setProperty ("ccAusdruck", ccOut[1].load(), nullptr);
    state.setProperty ("exportTakte", exportBars.load(), nullptr);
    state.setProperty ("targetSet", targetSet.load(), nullptr);
    auto oldDrums=state.getChildWithName("DRUMS");if(oldDrums.isValid())state.removeChild(oldDrums,nullptr);
    const auto d=drums.document();juce::ValueTree drumTree("DRUMS");
    drumTree.setProperty("enabled",d.settings.enabled,nullptr);drumTree.setProperty("channel",d.settings.channel,nullptr);drumTree.setProperty("length",d.settings.length,nullptr);
    for(int i=0;i<stromscore::drums::tracks;++i){juce::ValueTree row("LANE");const auto& lane=d.settings.lanes[i];
        row.setProperty("name",d.names[i],nullptr);row.setProperty("note",lane.note,nullptr);row.setProperty("velocity",lane.velocity,nullptr);row.setProperty("mute",lane.mute,nullptr);
        row.setProperty("steps",juce::String::toHexString(static_cast<juce::int64>(lane.steps)),nullptr);bool customVelocity=false;juce::String values;for(auto v:lane.stepVelocity){customVelocity|=v!=0;values+=juce::String::toHexString(int(v)).paddedLeft('0',2);}if(customVelocity)row.setProperty("stepVelocity",values,nullptr);drumTree.addChild(row,-1,nullptr);}
    state.addChild(drumTree,-1,nullptr);
    if (auto xml = state.createXml())
        copyXmlToBinary (*xml, destData);
}

void StromscoreProcessor::setStateInformation (const void* data, int sizeInBytes)
{
    radio.stop();for(auto& value:radioOverrides)value.store(-1.f);
    if (auto xml = getXmlFromBinary (data, sizeInBytes))
    {
        auto state = juce::ValueTree::fromXml (*xml);
        if (state.isValid() && state.hasType (apvts.state.getType()))
        {
            const auto rt=state.getChildWithName("RADIO");radio.configure({float(rt.getProperty("speed",.3f)),float(rt.getProperty("dwell",.65f)),float(rt.getProperty("maxY",.8f)),float(rt.getProperty("maxZ",.25f)),bool(rt.getProperty("rotate",false)),float(rt.getProperty("styleFrequency",.5f))});
            const auto customTree=state.getChildWithName("CUSTOM_LIBRARY");
            stromscore::customstyle::Library library;juce::String customError;
            if(customTree.isValid()&&!stromscore::customstyle::libraryFromState(customTree,library,customError)){
                library={};
            }
            stromscore::composition::CustomIdentity held;const auto heldTree=state.getChildWithName("CUSTOM_HELD");
            const bool heldValid=!heldTree.isValid()||stromscore::customstyle::materialFromState(heldTree.getChildWithName("MATERIAL"),held,customError);
            customHeldRestore.publish(held);
            const bool published=customStore.replace(std::move(library));customStateUnavailable.store(!published||!heldValid,std::memory_order_release);
            if(!published)customError="Projektfeld konnte nicht uebernommen werden. Projektzustand erneut laden.";
            {const juce::ScopedLock lock(customErrorLock);customErrorText=customError;}
            customRevision.fetch_add(1);
            automaticMaterial.store(true);
            for(const char* obsolete:{"variation","abwechslung","durchgaenge"}){auto old=state.getChildWithProperty("id",obsolete);if(old.isValid())state.removeChild(old,nullptr);}
            state.removeProperty("automaticMaterial",nullptr);
            // 3.0 had two independent controls. Import their actual musical context once.
            if(static_cast<int>(state.getProperty("styleSchema",0))<4)
            {
                auto genre=state.getChildWithProperty("id","genre");
                if(genre.isValid()&&static_cast<float>(genre.getProperty("value",0.f))>=.5f)
                {
                    auto profile=state.getChildWithProperty("id","komponist");
                    if(!profile.isValid()){profile=juce::ValueTree("PARAM");profile.setProperty("id","komponist",nullptr);state.addChild(profile,-1,nullptr);}
                    profile.setProperty("value",7.f,nullptr);
                }
                state.setProperty("styleSchema",4,nullptr);
            }
            // The former CUSTOM selector was 8, not the new Shore profile ID.
            if(static_cast<int>(state.getProperty("styleSchema",0))<5){
                auto style=state.getChildWithProperty("id","komponist");
                if(style.isValid()&&static_cast<int>(style.getProperty("value",0))==8)
                    style.setProperty("value",stromscore::composition::customStyleIndex,nullptr);
                state.setProperty("styleSchema",5,nullptr);
            }
            // Schema 5 had CUSTOM at 9. X-MAS takes that stable profile ID.
            if(static_cast<int>(state.getProperty("styleSchema",0))<6){
                auto style=state.getChildWithProperty("id","komponist");
                if(style.isValid()&&static_cast<int>(style.getProperty("value",0))==9)
                    style.setProperty("value",stromscore::composition::customStyleIndex,nullptr);
                state.setProperty("styleSchema",6,nullptr);
            }
            // A V1 project without the newly introduced listening switches starts unmuted.
            for(const char* id:{"drumMute","drumSolo"})if(!state.getChildWithProperty("id",id).isValid()){
                juce::ValueTree parameter("PARAM");parameter.setProperty("id",id,nullptr);parameter.setProperty("value",0.f,nullptr);state.addChild(parameter,-1,nullptr);
            }
            DrumState::Document d;const auto tree=state.getChildWithName("DRUMS");
            if(tree.isValid()){
                d.settings.enabled=static_cast<bool>(tree.getProperty("enabled",false));d.settings.channel=static_cast<int>(tree.getProperty("channel",10));d.settings.length=static_cast<int>(tree.getProperty("length",16));
                for(int i=0;i<std::min(stromscore::drums::tracks,tree.getNumChildren());++i){const auto row=tree.getChild(i);auto& lane=d.settings.lanes[i];
                    d.names[i]=row.getProperty("name",d.names[i]).toString();lane.note=static_cast<int>(row.getProperty("note",lane.note));lane.velocity=static_cast<int>(row.getProperty("velocity",100));
                    lane.mute=static_cast<bool>(row.getProperty("mute",false));lane.steps=static_cast<uint64_t>(row.getProperty("steps","0").toString().getHexValue64());const auto values=row.getProperty("stepVelocity","").toString();if(values.length()==64&&values.containsOnly("0123456789abcdefABCDEF"))for(int j=0;j<32;++j)lane.stepVelocity[j]=uint8_t(std::clamp(values.substring(j*2,j*2+2).getHexValue32(),0,127));}
            }
            drums.replace(d);
            uiTheme.store ((int) state.getProperty ("theme", 0) == 1 ? 1 : 0);
            uiWidth.store (juce::jlimit (kUiWidth / 2, kUiWidth * 3, (int) state.getProperty ("uiW", kUiWidth)));
            ccNumber[0].store (juce::jlimit (0, 127, (int) state.getProperty ("ccFaerbung", 11)));
            ccNumber[1].store (juce::jlimit (0, 127, (int) state.getProperty ("ccIntensitaet", 1)));
            ccNumber[2].store (juce::jlimit (0, 127, (int) state.getProperty ("ccUnruhe", 74)));
            ccOut[0].store (juce::jlimit (0, 127, (int) state.getProperty ("ccDynamik", 1)));
            ccOut[1].store (juce::jlimit (0, 127, (int) state.getProperty ("ccAusdruck", 11)));
            exportBars.store (juce::jlimit (1, 4096, (int) state.getProperty ("exportTakte", 8)));
            const auto lockTree=state.getChildWithName("HARMONY_LOCK");
            const auto restoredLock=harmonyLockFromState(lockTree);
            if(lockTree.isValid()&&!restoredLock.valid){auto parameter=state.getChildWithProperty("id","harmonyLock");if(parameter.isValid())parameter.setProperty("value",0.f,nullptr);}
            if(!state.getChildWithProperty("id","dichte").isValid()){
                juce::ValueTree parameter("PARAM");parameter.setProperty("id","dichte",nullptr);parameter.setProperty("value",1.f,nullptr);state.addChild(parameter,-1,nullptr);
            }
            if(!state.getChildWithProperty("id","customUnruhe").isValid()){
                juce::ValueTree parameter("PARAM");parameter.setProperty("id","customUnruhe",nullptr);parameter.setProperty("value",0.f,nullptr);state.addChild(parameter,-1,nullptr);
            }
            customJam.store((bool)state.getProperty("customJam",false));
            inHandOver.store (true);
            apvts.replaceState (state);
            for (int a = 0; a < 3; ++a) { axisLive[a].store (pAxis[a]->load()); pendingMidiAxis[a].store (-1.0f); }
            targetSet.store ((bool) state.getProperty ("targetSet", pDrive->load() >= 0.5f || pDriveX->load() != 0.8f || pDriveY->load() != 0.85f));
            driveGeneration.fetch_add (1); driveArrived.store (false); driveOutcome.store (0);
            handOverPending.store (false);
            inHandOver.store (false);
            harmonyLockRestore.publish(restoredLock);
            interpretationRestore.publish({interpretationFromState(state.getChildWithName("INTERPRETATION")),automaticMaterial.load()});
            restoreRevision.fetch_add(1,std::memory_order_release);
            flushPending.store (true);
        }
    }
}

juce::AudioProcessorEditor* StromscoreProcessor::createEditor() { return new StromscoreEditor (*this); }

juce::AudioProcessor* JUCE_CALLTYPE createPluginFilter() { return new StromscoreProcessor(); }

// ---------------------------------------------------------------- MIDI-Datei zum Herausziehen
StromscoreProcessor::MidiExportSnapshot StromscoreProcessor::midiExportSnapshot() const
{
    MidiExportSnapshot snapshot;
    auto& settings=snapshot.settings;settings=currentSettings();
    if(settings.customField&&(hostPlaying.load()||pPreview->load()>=.5f)){const auto heard=customMaterialInUse();if(heard.valid()){settings.favorite=heard;stromscore::selectStyle(settings,heard.idea.profile);}}
    snapshot.customDocument=settings.customField?customLibrary():stromscore::customstyle::Library{};
    const auto& customDocument=snapshot.customDocument;
    if(settings.customField&&settings.drive&&!settings.harmonyLock){const auto& field=customDocument.fields[customDocument.active];const int point=stromscore::customstyle::nearest(field,settings.x,settings.y);if(point>=0){settings.favorite=field.points[point].material;if(!settings.custom&&settings.meterNum==4&&settings.meterDen==4)settings.customMorph=stromscore::composition::queryCustomMorph(field.points,field.morph,point,settings.x,settings.y);}}
    settings.endRequested=false; // Export starts a fresh scene, not the latched end of live playback.
    snapshot.bpm=hostBpm.load()>1.0?hostBpm.load():120.0;
    snapshot.hasIdea=currentInterpretation(snapshot.idea);
    snapshot.drumConfig=drums.document().settings;snapshot.drumAudition=drumOutputAudible();
    return snapshot;
}

juce::File StromscoreProcessor::renderMidiFile(int bars)const
{return renderMidiSnapshot(midiExportSnapshot(),bars);}

juce::File StromscoreProcessor::renderMidiSnapshot(const MidiExportSnapshot& snapshot,int bars,const std::function<bool(double)>& progress)
{
    auto settings=snapshot.settings;
    const auto& customDocument=snapshot.customDocument;
    const double bpm=snapshot.bpm;
    bars=juce::jlimit(1,4096,bars);
    const double sr = 48000.0;
    const int block = 480;
    const auto meter = stromscore::Meter::from (settings.meterNum, settings.meterDen);
    const double requestedQuarters = (double) juce::jlimit (1, 4096, bars) * meter.len * stromscore::kStep;
    const bool finalHitIncluded = settings.sceneBars > 0 && settings.ending == stromscore::EndHard
        && settings.sceneBars <= bars;
    const double quarters = requestedQuarters + (finalHitIncluded ? stromscore::kStep * 4.0 : 0.0);
    const double samplesPerQuarter = sr * 60.0 / bpm;
    constexpr int tpq = stromscore::musicaltime::ticksPerQuarter;

    stromscore::Generator gen;
    gen.reset();
    if(snapshot.hasIdea&&gen.interpretationAllowed(snapshot.idea,settings))gen.useInterpretationAtStart(snapshot.idea);
    auto events = std::make_unique<stromscore::EventList>();
    const auto& drumConfig=snapshot.drumConfig;
    const bool drumAudition=snapshot.drumAudition;
    stromscore::drums::Sequencer drumGen;stromscore::drums::MidiMerge owners;
    stromscore::EventList drumFileEvents;juce::MidiBuffer musicFileEvents,mergedFileEvents;
    owners.prime([](int){return std::bitset<128>{};});
    juce::MidiMessageSequence tracks[16];   // je MIDI-Kanal
    stromscore::Transport t;
    t.playing = true; t.bpm = bpm; t.sampleRate = sr;
    auto collect = [&] (double blockPpq,int count,bool stopping=false)
    {
        if(drumConfig.enabled){
            musicFileEvents.clear();drumFileEvents.clear();
            for(int i=0;i<events->size;++i){const auto& e=events->events[i];
                musicFileEvents.addEvent(e.type?juce::MidiMessage::controllerEvent(e.channel,e.note,e.velocity):e.velocity?juce::MidiMessage::noteOn(e.channel,e.note,static_cast<juce::uint8>(e.velocity)):juce::MidiMessage::noteOff(e.channel,e.note),e.offset);}
            auto dt=t;dt.ppq=blockPpq;dt.playing=!stopping;drumGen.process(dt,drumConfig,count,drumFileEvents,drumAudition);
            mergeDrumEvents(owners,musicFileEvents,drumFileEvents,mergedFileEvents);
            for(auto e:mergedFileEvents){auto m=e.getMessage();const auto at=stromscore::musicaltime::fromQuarters(std::min(quarters,blockPpq+e.samplePosition/samplesPerQuarter));
                m.setTimeStamp(static_cast<double>(at.value));tracks[m.getChannel()-1].addEvent(m);}
            return;
        }
        for (int i = 0; i < events->size; ++i)
        {
            const auto& e = events->events[(size_t) i];
            const auto tick = stromscore::musicaltime::fromQuarters(std::min (quarters, blockPpq + (double) e.offset / samplesPerQuarter));
            const int ch = juce::jlimit (0, 15, (int) e.channel - 1);
            juce::MidiMessage m = e.type == 1 ? juce::MidiMessage::controllerEvent (e.channel, e.note, e.velocity)
                                : e.velocity > 0 ? juce::MidiMessage::noteOn (e.channel, e.note, (juce::uint8) e.velocity)
                                                 : juce::MidiMessage::noteOff (e.channel, e.note);
            m.setTimeStamp (static_cast<double>(tick.value));
            tracks[ch].addEvent (m);
        }
    };
    const auto totalSamples = static_cast<int64_t>(std::ceil(quarters * samplesPerQuarter));
    for (int64_t at = 0; at < totalSamples; at += block)
    {
        if(progress&&!progress(.95*static_cast<double>(at)/static_cast<double>(totalSamples)))return {};
        t.ppq = static_cast<double>(at) / samplesPerQuarter;
        const int n = static_cast<int>(std::min<int64_t>(block,totalSamples-at));
        events->clear();
        if(settings.customField&&settings.drive&&at>0&&!settings.harmonyLock){const auto& field=customDocument.fields[customDocument.active];const int point=stromscore::customstyle::nearest(field,gen.pointX(),gen.pointY());if(point>=0){settings.favorite=field.points[point].material;if(!settings.custom&&settings.meterNum==4&&settings.meterDen==4)settings.customMorph=stromscore::composition::queryCustomMorph(field.points,field.morph,point,gen.pointX(),gen.pointY());}}
        gen.process (t, settings, std::max (1, n), *events);
        collect (t.ppq,n);
    }
    stromscore::Transport stop;
    events->clear();
    gen.process (stop, settings, block, *events);   // alle Noten am Ende beenden
    collect (quarters,block,true);

    juce::MidiFile file;
    file.setTicksPerQuarterNote (tpq);
    juce::MidiMessageSequence conductor;
    conductor.addEvent (juce::MidiMessage::tempoMetaEvent (juce::roundToInt (60000000.0 / bpm)));
    conductor.addEvent (juce::MidiMessage::timeSignatureMetaEvent (juce::jlimit (1, 16, settings.meterNum), juce::jlimit (1, 16, settings.meterDen)));
    conductor.addEvent(juce::MidiMessage::endOfTrack(),quarters*tpq);
    file.addTrack (conductor);
    // Eine Spur je eingestelltem Kanal, benannt nach den Ausgaengen darauf (z. B. "Fläche lang + Fläche kurz")
    for (int ch = 0; ch < 16; ++ch)
    {
        juce::StringArray names;
        for (int o = 0; o < stromscore::kNumOutputs; ++o)
            if (settings.channel[o] == ch + 1 && (o!=stromscore::OutMelody || stromscore::melodyAvailable(settings))) names.add (outputNames()[o]);
        if(drumConfig.enabled&&drumConfig.channel==ch+1)names.add("Drums");
        if (names.isEmpty()&&tracks[ch].getNumEvents()==0) continue;
        if(names.isEmpty())names.add("MIDI");
        juce::MidiMessageSequence seq;
        seq.addEvent (juce::MidiMessage::textMetaEvent (3, names.joinIntoString (" + ") + " (Kanal " + juce::String (ch + 1) + ")"));
        seq.addSequence (tracks[ch], 0.0);
        seq.sort();
        seq.updateMatchedPairs();
        file.addTrack (seq);
    }
    const auto name = juce::String ("Stromscore ") + (settings.customField?juce::String("CUSTOM"):profileNames()[static_cast<int>(settings.profile)]) + " " + juce::String (bars) + " Takte.mid";
    auto out = juce::File::getSpecialLocation (juce::File::tempDirectory).getChildFile ("Stromscore").getNonexistentChildFile (name.upToLastOccurrenceOf (".mid", false, false), ".mid");
    out.getParentDirectory().createDirectory();
    out.deleteFile();
    if (auto stream = out.createOutputStream())
    {
        if (file.writeTo (*stream)) { stream->flush(); if (stream->getStatus().wasOk()) { stream.reset();if(progress&&!progress(1.0)){out.deleteFile();return {};}return out; } }
    }
    out.deleteFile(); return {};
}


#include "CustomStyleProcessor.inc"

#include "LiveProcessor.inc"

// RADIO only operates existing controls on the message thread. No musical planner.
bool StromscoreProcessor::startRadio(juce::String& error){
 serviceDrive();
 if(pDrive->load()>=.5f){error=u8("RADIO und FAHRT können das Feld nicht gleichzeitig steuern. Bitte FAHRT selbst ausschalten; ihre Einstellungen bleiben erhalten.");return false;}
 if(capturePlayback.engaged.load()){error=u8("Bitte zuerst die Mitschnitt-Wiedergabe beenden.");return false;}
 const auto s=currentSettings();radio.start({s.x,s.y,s.customField?s.customUnrest:s.z},juce::roundToInt(pProfile->load()),uint64_t(juce::Random::getSystemRandom().nextInt64()));radioAnchorStyle=-1;prepareRadioAnchors();return true;
}
void StromscoreProcessor::prepareRadioAnchors(){
 const auto s=currentSettings();std::vector<stromscore::radio::Anchor> points;
 if(s.customField){const auto lib=customLibrary();for(const auto& p:lib.fields[size_t(lib.active)].points)points.push_back({p.x,p.y,-1,-1});}
 else {for(int i=0;i<stromscore::wendungCount(s.genre,s.profile);++i){const auto& w=stromscore::wendungAt(s.genre,i,s.profile);points.push_back({w.x,w.y,i,-1});}
  int connection=0;for(const auto& a:stromscore::composition::morphing::applications){if(a.profile!=s.profile)continue;const auto from=stromscore::wendungIndex(s.genre,a.from,s.profile),to=stromscore::wendungIndex(s.genre,a.to,s.profile);if(from<0||to<0)continue;const auto& x=stromscore::wendungAt(s.genre,from,s.profile);const auto& y=stromscore::wendungAt(s.genre,to,s.profile);for(float t:{0.f,.25f,.5f,.75f,1.f})points.push_back({x.x+(y.x-x.x)*t,x.y+(y.y-x.y)*t,-1,connection});++connection;}
 }
 for(float x:{0.f,.5f,1.f})for(float y:{0.f,.5f,1.f})points.push_back({x,y,-1,-1});
 radio.setAnchors(std::move(points));radioAnchorStyle=juce::roundToInt(pProfile->load());radioFieldRevision=customRevision.load();
}
void StromscoreProcessor::serviceRadio(){
 if(!radio.active.load())return;
 if(pDrive->load()>=.5f){radio.stop();return;}
 if(capturePlayback.engaged.load()||!hostPlaying.load()){radio.lastQuarter=radio.quarters.load();return;}
 const double q=radio.quarters.load(std::memory_order_acquire),delta=q-radio.lastQuarter;radio.lastQuarter=q;if(delta<=0)return;
 if(radioAnchorStyle!=juce::roundToInt(pProfile->load())||radioFieldRevision!=customRevision.load())prepareRadioAnchors();
 const auto s=currentSettings();const double bar=std::max(.25,s.meterNum*4./s.meterDen);
 const bool boundary=(sceneBar.load()>=0&&sceneBar.load()%8==0&&chordProgress.load()<.15f);
 const auto* previous=publishingRadio;publishingRadio=this;radioPublishing=true;
 if(radio.advance(delta/bar,profileInUse.load()==static_cast<int>(s.profile)?wendung.load():-1,boundary)&&radio.active.load()){auto* p=apvts.getParameter("komponist");p->setValueNotifyingHost(p->convertTo0to1(float(radio.style())));prepareRadioAnchors();}
 const auto point=radio.point();const bool custom=juce::roundToInt(pProfile->load())==stromscore::composition::customStyleIndex;
 const char* ids[]={"faerbung","intensitaet",custom?"customUnruhe":"unruhe"};const float values[]={point.x,point.y,point.z};
 for(int i=0;i<3&&radio.active.load();++i){auto* p=apvts.getParameter(ids[i]);const auto v=p->convertTo0to1(values[i]);if(std::abs(v-p->getValue())>1.e-5f)p->setValueNotifyingHost(v);}
 radioPublishing=false;publishingRadio=previous;
}
