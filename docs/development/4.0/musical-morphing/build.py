"""Compile a controlled one-harmony corridor fixture; never modifies product Source/data."""
from pathlib import Path
import subprocess,sys,json,hashlib
here=Path(__file__).resolve().parent;repo=here.parents[3];work=Path(sys.argv[1]);work.mkdir(exist_ok=True,parents=True)
subprocess.run([sys.executable,str(repo/'Tests/ExecutionFixtures.py'),str(work/'headers')],check=True)
p=work/'headers/ScoreEngine.h';s=p.read_text();assert 'c.point!=point' in s and 'sourceXYMove' not in s
needle='''    bool hasWendung() const''';assert s.count(needle)==1;s=s.replace(needle,(here/'members.inc').read_text()+'\n'+needle)
needle='''        assert(hasWendung());''';assert s.count(needle)==1;s=s.replace(needle,needle+'''
        if(studyMode>0){if(!studyReady)studyInit();return studyView;}''')
needle='''        const auto k=p.k;
        if(locked.valid)return false;''';assert s.count(needle)==1;s=s.replace(needle,'''        const auto k=p.k;
        if(studyMode>0){sourceHarmonicMove=false;return false;} // explicit research palette, not a retention rule
        if(locked.valid)return false;''')
needle='''        ensurePhrase (phrase, s);
        if(favoriteReconciling''';assert s.count(needle)==1;s=s.replace(needle,'''        ensurePhrase (phrase, s);
        const bool studyRestart=studyCommit(time,s,offset,out);
        if(favoriteReconciling''')
needle='''        bool restart = restartAt&&time==*restartAt;''';assert s.count(needle)==1;s=s.replace(needle,'''        bool restart = (restartAt&&time==*restartAt)||studyRestart;''')
needle='''        const auto original=entryVoicingValid&&index==entryVoicingIndex?entryVoicing.pad:harmonicPlan.slots[static_cast<size_t> (index)].pad;''';assert s.count(needle)==1;s=s.replace(needle,needle+'''
        if(studyMode>0)return studyVoicing(original,s,output);''')
needle='''        if (s.bassPattern != BassAuto) return s.bassPattern;''';assert s.count(needle)==1;s=s.replace(needle,needle+'''
        if(studyMode>0)return studyBass?BassAuto:BassHeld;''')
needle='''        if (s.arpFigure != ArpAuto) return s.arpFigure;''';assert s.count(needle)==1;s=s.replace(needle,needle+'''
        if(studyMode>0)return studySource(studyT<.5f?studyA():studyB()).arp[1];''')
# Avoid selecting a second independent authored bass cell over the explicit Half consumer.
needle='''        const auto* source=authoredRhythm(s);if(!source)return {};''';assert s.count(needle)==1;s=s.replace(needle,'''        if(studyMode>0&&bass)return {};
'''+needle)
needle='''        if(structural)return;''';assert s.count(needle)==1;s=s.replace(needle,'''        if(structural){if(studyMode>0&&studyBass&&(time==studyBassEnteredAt||chordStart||restart))studyBassStep(time,p,s,offset,out,true);return;}
        studyBassStep(time,p,s,offset,out);''')
needle='''        const auto p=locate(at);auto best=p.phraseEndTime;
        auto consider=[&](musicaltime::Tick time){if(time>=at&&time<best)best=time;};''';assert s.count(needle)==1;s=s.replace(needle,needle+'''
        if(studyMode>0&&studyBass){const auto step=(studyBass==1?4:2)*musicaltime::quarter;consider(studyBassOrigin+execution::atOrAfter(at-studyBassOrigin,step));}''')
needle='''        if (pedal) return anchor;
        prepareVoicingPlan (p, s);''';assert s.count(needle)==1
s=s.replace(needle,'''        if (pedal) return anchor;
        if(studyMode>0&&!studyBass){const int wanted=(s.key+bassRoot(chordFor(p,kBass,s)))%12;
            const auto cap=outputDescription(s,OutBassLong).track.instrument;
            for(int i=0;i<numActive;++i)if(active[i].out==OutBassLong&&!active[i].pedalOwner&&active[i].note%12==wanted
                &&active[i].note>=cap.range.low&&active[i].note<=cap.range.high)return active[i].note-12*octaveOf(OutBassLong);}
        prepareVoicingPlan (p, s);''')
p.write_text(s)
p=work/'headers/InterpretationAdapter.h';s=p.read_text();needle='''{return interpretation.valid&&interpretationFocus()&&interpretationAllowed(interpretation,s,true)?wendungIndex(s.genre,interpretation.harmony,s.profile):developmentPick(s,salt);}''';assert s.count(needle)==1;s=s.replace(needle,'''{if(studyMode>0)return wendungIndex(s.genre,static_cast<WendungId>(studyA()),s.profile);return interpretation.valid&&interpretationFocus()&&interpretationAllowed(interpretation,s,true)?wendungIndex(s.genre,interpretation.harmony,s.profile):developmentPick(s,salt);}''');p.write_text(s)
subprocess.run(['/usr/bin/c++','-std=c++17','-O2','-I'+str(work/'headers'),str(here/'probe.cpp'),'-o',str(work/'probe')],check=True)
record={'commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=repo,text=True).strip(),'Source':subprocess.check_output(['git','rev-parse','HEAD:Source'],cwd=repo,text=True).strip(),'data':subprocess.check_output(['git','rev-parse','HEAD:data'],cwd=repo,text=True).strip(),'scope':'explicit experimental palette; single Generator, one authoritative shared harmonic view; not automatic production selection proof','files':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [here/'members.inc',here/'probe.cpp',here/'CONTRACTS.json']}}
(work/'provenance.json').write_text(json.dumps(record,indent=2)+'\n');print(work/'probe')
