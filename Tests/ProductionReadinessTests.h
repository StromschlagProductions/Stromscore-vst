#pragma once

// Reproduce channel/range symptoms in the real processor, without external patches.
static int testProductionReadiness()
{
    using namespace stromscore;
    int cases = 0;
    for (int channel = 1; channel <= 16; ++channel)
    for (bool drumsEnabled : { false, true })
    for (bool ccEnabled : { false, true })
    {
        auto processor = std::make_unique<StromscoreProcessor>();
        auto& p = *processor;
        FakeHost host;
        p.setPlayHead (&host);
        p.prepareToPlay (48000, 512);
        setParam (p, "aufbau", 0);
        setParam (p, "intensitaet", .8f);
        setParam (p, "faerbung", .45f);
        setParam (p, "unruhe", .2f);
        setParam (p, "solo2", 1); // Observe bass itself, not another role on the same channel.
        setParam (p, "dynamikCc", ccEnabled ? 1.f : 0.f);
        for (int o = 1; o <= kNumOutputs; ++o)
            setParam (p, ("kanal" + std::to_string (o)).c_str(), static_cast<float> (channel - 1));
        for (int r = 1; r <= kNumRanges; ++r)
        {
            setParam (p, ("umfang" + std::to_string (r)).c_str(), 1);
            setParam (p, ("tief" + std::to_string (r)).c_str(), 24);
            setParam (p, ("hoch" + std::to_string (r)).c_str(), 84);
        }
        p.drums.edit ([&] (auto& d) {
            d.settings.enabled = drumsEnabled;
            d.settings.channel = channel;
            drums::startingPattern (d.settings, 5);
        });
        juce::AudioBuffer<float> audio (2, 512);
        juce::MidiBuffer midi;
        midi.ensureSize (262144);
        Counts ledger;
        int64_t sample = 0;
        auto process = [&] {
            host.ppq = sample / 24000.;
            midi.clear();
            { NoCHeap heap; NoAllocations allocations; p.processBlock (audio, midi); }
            collect (midi, ledger);
            CHECK (! ledger.broken);
            for (auto e : midi)
                if (e.getMessage().isNoteOn()) CHECK (e.getMessage().getChannel() == channel);
            sample += 512;
        };
        // Dark Synth -> Neutral -> Barry -> Herrmann -> Goldsmith, twice, without restarting.
        for (int repeat = 0; repeat < 2; ++repeat)
        for (int profile : { 5, 0, 1, 2, 6 })
        {
            setParam (p, "komponist", static_cast<float> (profile));
            const int before = ledger.ons;
            for (int block = 0; block < 1500; ++block) process(); // eight bars per phase
            CHECK (ledger.ons > before);
            const auto settings = p.currentSettings();
            for (int r = 0; r < kNumRanges; ++r)
                CHECK (settings.rangeOn[r] && settings.rangeLo[r] == 24 && settings.rangeHi[r] == 84);
        }
        // Project restore and a fresh instance must keep all range switches and routing.
        juce::MemoryBlock state;
        p.getStateInformation (state);
        auto restored = std::make_unique<StromscoreProcessor>();
        restored->setStateInformation (state.getData(), static_cast<int> (state.getSize()));
        auto settings = restored->currentSettings();
        for (int r = 0; r < kNumRanges; ++r)
            CHECK (settings.rangeOn[r] && settings.rangeLo[r] == 24 && settings.rangeHi[r] == 84);
        for (int o = 0; o < kNumOutputs; ++o) CHECK (settings.channel[o] == channel);
        setParam (*restored, "umfang2", 0);
        CHECK (p.currentSettings().rangeOn[1]);
        host.playing = false;
        process();
        CHECK (ledger.ons == ledger.offs);
        for (const auto& note : ledger.open) CHECK (note.second == 0);
        ++cases;
    }
    std::cout << "Production readiness: " << cases
              << " all-channel bass/profile/drum/CC/state cases passed\n";
    return 0;
}
