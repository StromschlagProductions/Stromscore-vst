#pragma once
#include <juce_audio_utils/juce_audio_utils.h>
#include "ScoreEngine.h"
#include "AlternativeSession.h"
#include "DrumState.h"
#include "DrumMidiMerge.h"
#include "MidiCaptureSession.h"
#include "CapturePlayback.h"
#include "CustomStyleLibrary.h"
#include "LiveBridge.h"
#include "RadioPerformance.h"
#include <bitset>

class StromscoreProcessor : public juce::AudioProcessor, private juce::AudioProcessorValueTreeState::Listener, private juce::Timer
{
public:
    StromscoreProcessor();
    ~StromscoreProcessor() override;
    stromscore::radio::Performance radio;
    bool startRadio(juce::String& error);
    void serviceRadio();
    void serviceDrive();   // Fahrt: Ankunft bei B oder Abbruch -> der klingende Punkt wird zu A (laeuft im Timer, im Test von Hand)

    void prepareToPlay (double sampleRate, int samplesPerBlock) override;
    void releaseResources() override { midiCapture.suspended();flushPending = true; }
    bool isBusesLayoutSupported (const BusesLayout& layouts) const override;
    void processBlock (juce::AudioBuffer<float>&, juce::MidiBuffer&) override;
    void processBlockBypassed (juce::AudioBuffer<float>&, juce::MidiBuffer&) override;
    void reset() override;

    juce::AudioProcessorEditor* createEditor() override;
    bool hasEditor() const override { return true; }

    const juce::String getName() const override { return "Stromscore"; }
    bool acceptsMidi() const override { return true; }
    bool producesMidi() const override { return true; }
    bool isMidiEffect() const override { return false; }
    double getTailLengthSeconds() const override { return 0.3; }

    int getNumPrograms() override { return 1; }
    int getCurrentProgram() override { return 0; }
    void setCurrentProgram (int) override {}
    const juce::String getProgramName (int) override { return {}; }
    void changeProgramName (int, const juce::String&) override {}

    void getStateInformation (juce::MemoryBlock& destData) override;
    void setStateInformation (const void* data, int sizeInBytes) override;

    static constexpr int kUiWidth = 1200, kUiHeight = 656;
    static juce::StringArray profileNames();
    static juce::StringArray keyNames();
    static juce::StringArray meterNames();
    static juce::StringArray layerNames();
    static juce::StringArray outputNames();   // die acht Ausgaenge (Flaeche lang / kurz, ...)
    static juce::String rangeName (int rangeIndex);   // Tonumfang 0 ... 6 (3 = Akzent Tupfer, 5 = Akzent Stich)
    static juce::StringArray channelNames();
    static juce::StringArray padPatternNames();
    static juce::StringArray bassPatternNames();
    static juce::StringArray arpFigureNames();
    static juce::StringArray arpRateNames();
    static juce::StringArray changeNames();
    static juce::StringArray octaveNames();
    static juce::StringArray slotRootNames();
    static juce::StringArray slotTypeNames();
    static juce::StringArray slotBarNames();
    // Szene (ab 1.3)
    static juce::StringArray entryNames();
    static juce::StringArray buildNames();         static constexpr int kBuildBars[3] = { 4, 8, 16 };
    static juce::StringArray sceneLengthNames();   static constexpr int kSceneBars[7] = { 0, 8, 16, 24, 32, 48, 64 };
    static juce::StringArray endingNames();
    static juce::StringArray driveStartNames();    static constexpr int kDriveFrom[5] = { 0, 4, 8, 16, 32 };
    static juce::StringArray driveBarsNames();     static constexpr int kDriveBars[4] = { 4, 8, 16, 32 };
    static juce::StringArray curveNames();
    static juce::StringArray stichModeNames();     // Fest, Akkord (ab 1.4)
    // Tonumfang: Notenname wie in Studio One (mittleres C = C3), deutsche Namen; Vorlagen fuer Orchesterinstrumente
    static juce::String noteName (int midiNote);
    struct RangeTemplate { const char* name; int lo, hi; };
    static const std::vector<RangeTemplate>& rangeTemplates();

    // Die drei Achsen des Stimmungsfeldes: Faerbung, Intensitaet, Unruhe
    static constexpr const char* kAxisIds[3] = { "faerbung", "intensitaet", "unruhe" };

    juce::AudioProcessorValueTreeState apvts;
    // Internal regression inputs only: never an APVTS parameter, GUI mode or project setting.
    std::atomic<bool> automaticMaterial{true};
    std::atomic<int> diagnosticVariation{1};std::atomic<float> diagnosticVariety{.5f};std::atomic<bool> diagnosticPassing{false};
    void requestInterpretation(bool back=false) {
        const auto n=alternativeSerial.fetch_add(1,std::memory_order_relaxed)+1;
        alternativeRequest.store((n<<2)|(back?2u:1u),std::memory_order_release);
    }
    std::atomic<int> alternativeStatus{0},alternativeHistory{0};
    bool currentInterpretation(stromscore::composition::Interpretation& idea)const{
        InterpretationView view;
        const bool available=restoreRevision.load(std::memory_order_acquire)!=restoredRevision.load(std::memory_order_acquire)
            ?interpretationRestore.read(view):interpretationView.read(view);
        const auto settings=currentSettings();
        if(!available||view.automatic!=settings.automaticDevelopment)return false;
        idea=view.idea;return !idea.valid||stromscore::Generator::interpretationAllowed(idea,settings,true);
    }
    bool interpretationSearchFinished()const{return alternatives.searchFinished();}
    // Message-thread document operations. Audio sees immutable published values only.
    stromscore::customstyle::Library customLibrary(uint64_t* revision=nullptr)const;
    bool replaceCustomLibrary(stromscore::customstyle::Library,juce::String& error,std::optional<uint64_t> expectedRevision={});
    // Message-thread-only Builder selection request, independent of document order.
    uint64_t builderRememberedId=0,builderRememberRevision=0;
    bool rememberCurrent(int recentIndex=0);
    bool rememberMaterial(const stromscore::composition::CustomIdentity&);
    stromscore::composition::CustomHistory recentIdeas()const;
    bool saveCustomField(const juce::File&,juce::String& error)const;
    bool loadCustomField(const juce::File&,juce::String& error);
    juce::String customFieldDescription()const;
    juce::String customFieldDescription(const stromscore::customstyle::Library&)const;
    std::atomic<bool> customJam{false}; // UI performance mode; never controls transport.
    std::atomic<uint64_t> customInUse{0},customRevision{0};
    stromscore::composition::CustomIdentity customMaterialInUse()const{stromscore::composition::CustomIdentity f;if(restoreRevision.load(std::memory_order_acquire)!=restoredRevision.load(std::memory_order_acquire))customHeldRestore.read(f);else customPlayedView.read(f);return f;}
    std::atomic<int> customRoleActivity[9]{};
    juce::String customError()const {const juce::ScopedLock lock(customErrorLock);return customErrorText;}
    DrumState drums;
    std::atomic<int> drumPlayhead{-1};
    std::atomic<float> drumActivity{0.0f};
    bool drumOutputAudible() const;
    stromscore::Settings currentSettings(int* fieldIndex=nullptr,uint64_t* pointIdentity=nullptr,uint64_t* fieldRevision=nullptr) const;
    // Message-thread configuration and integration seam; no musical parameter.
    void setLiveEnabled(bool,const juce::File& directory={});
    bool liveEnabled()const{return liveCapture.load();}
    juce::String liveConnectionInfo()const;
    juce::File liveDescriptor()const;
    juce::var liveState();
    void serviceLive();
    std::atomic<int> uiTheme { 0 }, uiWidth { kUiWidth };
    // MIDI-CC-Nummern fuer Faerbung, Intensitaet, Unruhe (0 = aus); Vorgabe: Nuances-Fader 11, 1, 74
    std::atomic<int> ccNumber[3] { { 11 }, { 1 }, { 74 } };

    // Fuer die Anzeige
    std::atomic<float> activity[stromscore::kNumOutputs] {};   // je Ausgang, fuer die Lampen
    std::atomic<int> styleIndex { -1 }, genreInUse { 0 }, profileInUse{0}, nextRoot { 0 }, nextType { 0 };
    std::atomic<float> chordProgress { 0.0f };
    std::atomic<int> ccOut[2] { { 1 }, { 11 } };   // Dynamik, Ausdruck (0 = nicht senden)
    std::atomic<int> exportBars { 8 };
    MidiCaptureSession midiCapture;
    CapturePlayback capturePlayback;
    static juce::StringArray genreNames();
    // Die naechsten Takte als MIDI-Datei (eine Spur je benutztem MIDI-Kanal) fuer Drag & Drop; laeuft auf dem Nachrichten-Thread
    struct MidiExportSnapshot {
        stromscore::Settings settings;
        stromscore::customstyle::Library customDocument;
        stromscore::composition::Interpretation idea;
        stromscore::drums::Settings drumConfig;
        double bpm=120;
        bool drumAudition=false,hasIdea=false;
    };
    MidiExportSnapshot midiExportSnapshot() const;
    static juce::File renderMidiSnapshot(const MidiExportSnapshot&,int bars,
        const std::function<bool(double)>& progress={});
    juce::File renderMidiFile (int bars) const;
    std::atomic<int> wendung { -1 }, chordIndex { -1 }, chordRoot { 0 }, chordType { 0 };
    std::atomic<int> meterNum { 4 }, meterDen { 4 };
    std::atomic<bool> hostPlaying { false };
    // Szene: Takte seit Szenenstart (-1 = steht), aufgeloester Einstieg, Ende erreicht, klingender Punkt im Feld (mit Fahrt)
    std::atomic<int> activeSceneSeed { 0 };
    std::atomic<int> sceneBar { -1 }, sceneEntry { 0 };
    std::atomic<bool> sceneOver { false };
    std::atomic<float> pointX { 0.5f }, pointY { 0.1f };
    // Fahrt: bei der Ankunft wird B zu A (die Fahrt schaltet sich aus), beim Abbruch die aktuelle Position
    std::atomic<bool> driveArrived { false }, targetSet { false };
    std::atomic<uint32_t> driveGeneration { 0 }, publishedDriveGeneration { 0 };
    std::atomic<float> driveProgress { 0.0f };
    std::atomic<int> driveOutcome { 0 }; // 1: B, 2: A (return), 3: manual, 4: stopped
    void beginManualPosition();
    void markTargetSet (bool visible = true);
    juce::String ccChannelDescription (int channel) const;
    std::atomic<int> driveFromLive { -1 };
    // Anlernen des Tonumfangs: die naechsten zwei Tasten am MIDI-Eingang (tiefste und hoechste) werden gemerkt
    std::atomic<int> learnLayer { -1 }, learnFirst { -1 }, learnSecond { -1 };
    // Anlernen des Stich-Tons: die naechste gedrueckte Taste
    std::atomic<bool> learnTone { false };
    std::atomic<int> learnToneNote { -1 };
    // Durchleiten (ab 1.4): solange ein Fenster fuer Tonumfang oder Stich-Ton offen ist, gehen die Tasten vom Keyboard
    // auf diese MIDI-Kanaele (Bitmaske, Bit 0 = Kanal 1); 0 = aus. Beim Ausschalten enden alle durchgeleiteten Toene.
    std::atomic<int> thruMask { 0 };
    std::atomic<bool> thruWanted { false };   // zuletzt gewaehlt (nur fuer die Sitzung)
    // Vorhoeren eines einzelnen Tons auf den Kanaelen der Maske (etwa 0,4 Sekunden)
    void audition (int note, int channelMask) { auditionMaskReq.store (channelMask); auditionNoteReq.store (note); }
    // Kanaele (Bitmaske) eines Tonumfangs: alle Ausgaenge, die diesen Umfang benutzen
    int channelMaskForRange (int rangeIndex) const;

private:
    stromscore::customstyle::Store customStore;
    stromscore::composition::CustomHistory heardHistory;
    stromscore::composition::ValueMailbox<stromscore::composition::CustomHistory> heardView;
    std::atomic<bool> customStateUnavailable{false};
    uint64_t heardSerial=0,playedCustomSerial=UINT64_MAX;
    stromscore::composition::ValueMailbox<stromscore::composition::CustomIdentity> customPlayedView,customHeldRestore;
    mutable juce::CriticalSection customErrorLock;juce::String customErrorText;
    void observeCustom(const stromscore::Generator&,const stromscore::Settings&);
    void parameterChanged (const juce::String& id, float value) override;
    void timerCallback() override { serviceDrive();serviceLive();serviceRadio(); }
    std::unique_ptr<stromscore::live::Bridge> liveBridge;
    std::atomic<bool> liveCapture{false};
    std::atomic<uint64_t> liveGeneration{0};
    stromscore::composition::ValueMailbox<stromscore::live::Observation> liveView;
    stromscore::live::Observation liveAudio;
    uint64_t liveSequence=0,liveStateRevision=0,liveGeometryRevision=UINT64_MAX;
    int liveGeometryField=-1;
    juce::var liveGeometry,livePerformedField;
    uint64_t livePerformedRevision=UINT64_MAX;
    int livePerformedIndex=-1;
    void publishLive(const stromscore::Generator&,const stromscore::Settings&,bool preview,int fieldIndex,uint64_t pointIdentity,uint64_t fieldRevision);
    juce::String applyLiveCommand(const juce::var&);
    void handOver();   // aktuelle Position des klingenden Punkts wird zu A, Fahrt aus
    std::atomic<bool> handOverPending { false };
    std::atomic<bool> inHandOver { false };
    std::atomic<float> stopX { 0.5f }, stopY { 0.1f };
    static juce::AudioProcessorValueTreeState::ParameterLayout createLayout();
    void processSlice (juce::AudioBuffer<float>&, juce::MidiBuffer&, const stromscore::Transport&);
    juce::MidiBuffer inputBuffer, sliceBuffer, thruBuffer, auditionBuffer, additionalMerged;
    stromscore::drums::MidiMerge keyboardClaims, auditionClaims;
    bool additionalMixActive=false;
    void finishAdditionalSlice(juce::MidiBuffer&);
    void handleControllers (const juce::MidiBuffer& incoming);
    void flushAdditionalVoices (juce::MidiBuffer& keyboard, juce::MidiBuffer& audition);
    void flushSounding (juce::MidiBuffer&, bool forceAllNotesOff);
    void emit (const stromscore::EventList&, juce::MidiBuffer&, juce::AudioBuffer<float>&, bool preview, bool toMidi = true);
    void publish (const stromscore::Generator&, bool playing);
    void finishDrumSlice(const stromscore::Transport&,int samples,juce::MidiBuffer&,bool forceStop=false);
    stromscore::drums::Sequencer drumSequencer;
    stromscore::drums::Settings drumSettings;
    uint32_t drumRevision=0;
    bool drumMixActive=false, drumAudible=false;
    std::atomic<float>* pDrumMute=nullptr;
    std::atomic<float>* pDrumSolo=nullptr;
    stromscore::drums::MidiMerge drumMixer;
    stromscore::EventList drumEvents;
    juce::MidiBuffer drumMerged;

    void passThrough (const juce::MidiBuffer& incoming, juce::MidiBuffer& out, int numSamples);

    stromscore::Generator generator;
    stromscore::AlternativeSession alternatives;
    struct InterpretationView {stromscore::composition::Interpretation idea;bool automatic=true;};
    stromscore::composition::ValueMailbox<InterpretationView> interpretationView;
    stromscore::composition::ValueMailbox<InterpretationView> interpretationRestore;
    stromscore::composition::ValueMailbox<stromscore::LockedHarmony> harmonyLockView,harmonyLockRestore;
    std::atomic<uint64_t> restoreRevision{0},restoredRevision{0};
    std::atomic<uint64_t> alternativeRequest{0},alternativeSerial{0};
    uint64_t alternativeConsumed=0;
    std::bitset<128> thruSounding[16];
    int thruActiveMask = 0;
    std::atomic<int> auditionNoteReq { -1 }, auditionMaskReq { 0 };
    int auditionNote = -1, auditionMask = 0, auditionLeft = 0;
    // Vorhoeren bei stehender DAW: eigene Uhr, nur Testklang, kein MIDI
    stromscore::Generator previewGenerator;
    stromscore::EventList previewEvents;
    double previewPpq = 0.0;
    std::atomic<double> hostBpm { 120.0 };
    bool previewRunning = false;
    stromscore::Preview preview;
    stromscore::EventList events;
    bool wasBypassed = false;
    std::atomic<bool> radioPublishing{false};
    std::atomic<float> radioOverrides[5]{{-1},{-1},{-1},{-1},{-1}};
    int radioAnchorStyle=-1;uint64_t radioFieldRevision=0;
    void prepareRadioAnchors();
    double currentRate = 48000.0;
    std::atomic<unsigned> hostMeter { (4u << 16) | 4u };
    // Was gerade klingt (unabhaengig von der Engine): damit nach Stopp, Reset oder Bypass nie eine Note haengen bleibt
    void restorePlaybackControllers(juce::MidiBuffer&,int);
    uint8_t lastVelocity[16][128]{};
    uint8_t lastOutputCc[16][128]{};
    std::bitset<128> knownOutputCc[16];
    juce::MidiBuffer replayRelease;
    std::bitset<128> sounding[16];   // je MIDI-Kanal
    std::atomic<bool> flushPending { false };
    bool wasPlaying = false;
    // Last active output assignment, independent of transport/preview and preset flushes.
    bool ccOutputWasEnabled = false;
    std::array<std::bitset<128>,16> expressionControllers{};

    std::atomic<float> axisLive[3] { { 0.5f }, { 0.1f }, { 0.0f } };
    std::atomic<float> pendingMidiAxis[3] { { -1.0f }, { -1.0f }, { -1.0f } };
    std::atomic<float>* pProfile = nullptr;
    std::atomic<float>* pKey = nullptr; std::atomic<float>* pAxis[3] {}; std::atomic<float>* pMeter = nullptr;
    std::atomic<float>* pDensity=nullptr;
    std::atomic<float>* pCustomUnrest=nullptr;
    std::atomic<float>* pSwing = nullptr; std::atomic<float>* pPreview = nullptr;
    std::atomic<float>* pMute[stromscore::kNumLayers] {}; std::atomic<float>* pSolo[stromscore::kNumLayers] {};
    std::atomic<float>* pLayerIntensity[stromscore::kNumLayers] {}; std::atomic<float>* pHarmonyLock = nullptr; std::atomic<float>* pDynamics = nullptr; std::atomic<float>* pFollow[3] {};
    std::atomic<float>* pPad = nullptr; std::atomic<float>* pBass = nullptr; std::atomic<float>* pArp = nullptr; std::atomic<float>* pRate = nullptr;
    std::atomic<float>* pChange = nullptr; std::atomic<float>* pOctave[stromscore::kNumLayers] {};
    std::atomic<float>* pRangeOn[stromscore::kNumRanges] {}; std::atomic<float>* pRangeLo[stromscore::kNumRanges] {}; std::atomic<float>* pRangeHi[stromscore::kNumRanges] {};
    std::atomic<float>* pChannel[stromscore::kNumOutputs] {}; std::atomic<float>* pLegato = nullptr; std::atomic<float>* pCustom = nullptr;
    std::atomic<float>* pScene = nullptr; std::atomic<float>* pEntry = nullptr; std::atomic<float>* pSeed = nullptr; std::atomic<float>* pBuild = nullptr;
    std::atomic<float>* pHardness = nullptr; std::atomic<float>* pSceneLen = nullptr; std::atomic<float>* pEnding = nullptr; std::atomic<float>* pMotif = nullptr; std::atomic<float>* pMelody = nullptr; std::atomic<float>* pMelodyLegato = nullptr; std::atomic<float>* pMelodyMotif = nullptr;
    std::atomic<float>* pDrive = nullptr; std::atomic<float>* pDriveX = nullptr; std::atomic<float>* pDriveY = nullptr; std::atomic<float>* pDriveFrom = nullptr;
    std::atomic<float>* pEndRequest=nullptr; std::atomic<float>* pRouteCount=nullptr;
    std::atomic<float>* pWay[8] {}; std::atomic<float>* pBend[10] {};
    std::atomic<float>* pDriveBars = nullptr; std::atomic<float>* pCurve = nullptr;
    std::atomic<float>* pStichMode = nullptr; std::atomic<float>* pStichNote = nullptr;
    std::atomic<float>* pSlotRoot[stromscore::kMaxChords] {}; std::atomic<float>* pSlotType[stromscore::kMaxChords] {}; std::atomic<float>* pSlotBars[stromscore::kMaxChords] {};
    std::atomic<float>* pCcRange[2][2][16] {};
    juce::RangedAudioParameter* axisParam[3] {};

    JUCE_DECLARE_NON_COPYABLE_WITH_LEAK_DETECTOR (StromscoreProcessor)
};
