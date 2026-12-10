int layerStage(const composition::HarmonicLayerBinding& b)const
{const auto phase=std::max(musicaltime::Tick{},nowTime-wendungTime)%(32*musicaltime::quarter);int result=-1;for(int i=0;i<b.stages;++i)if(phase>=b.evolution[i].at)result=i;return result;}
bool layerFused(const composition::HarmonicLayerBinding& b,const Settings&)const
{const int stage=layerStage(b);return stage>=0?b.evolution[stage].fused:b.fused;}
int layerUpper(const composition::HarmonicLayerBinding& b,int index,const Settings& s)const
{const int stage=layerStage(b);return b.upperNotes[index]+(stage>=0?b.evolution[stage].shift:0)+s.key;}
bool layerStrategy(const Settings& s)const
{return s.policy.layers.enabled&&s.policy.layers.figures&&s.genre==GenreScore&&!s.custom&&s.meterNum==4&&s.meterDen==4;}
const composition::HarmonicLayerBinding* layerBinding(const Settings& s)const
{
 if(!layerStrategy(s)||current<0)return nullptr;
 const auto indexed=composition::indexedLayerBinding(s.policy.layers,static_cast<int>(W().id));if(indexed.indexed)return indexed.value;
 for(int i=0;i<s.policy.layers.harmonyCount;++i)if(s.policy.layers.harmonies[i].harmonyId==static_cast<int>(W().id))return &s.policy.layers.harmonies[i];return nullptr;
}
// The immutable authored timeline is the bass reference for extended catalogs.
// Keep the established eight-slot binding representation and its CUSTOM hashes.
int layerBass(const composition::HarmonicLayerBinding& b,int slot)const
{
 if(slot>=0&&slot<static_cast<int>(b.bassNotes.size()))return b.bassNotes[static_cast<size_t>(slot)];
 if(const auto* source=findHarmonyTemplate(W().id);source&&slot>=0&&slot<source->count){const auto& v=sourceVoicing(*source,slot,W().ch[slot].type);if(v.count)return 60+v.bass;}
 return 36+bassRoot(W().ch[std::clamp(slot,0,W().n-1)]);
}
bool layerOwns(int output,const Settings& s)const
{
 if(!layerBinding(s))return false;
 if(s.policy.layers.outputs&&!(s.policy.layers.outputs&(1u<<output)))return false;
 if(output==OutPadLong||output==OutPadShort)return s.padPattern==PadAuto&&s.follow[kFlaeche];
 if(output==OutBassLong||output==OutBassShort)return s.bassPattern==BassAuto&&s.follow[kBass]&&bassOverride<0;
 if(output==OutArp)return s.arpFigure==ArpAuto&&s.arpRate==RateAuto&&s.follow[kArp];
 if(output==OutStich){for(int i=0;i<s.policy.layers.count;++i)if(s.policy.layers.figures[i].part==composition::FigurePart::effect)return true;return false;}
 return output==OutTupfer;
}
// Auto arrangement ownership does not reserve a silent short-pad lane.
// Protect only sounding layer claims and the actual complete figure gates;
// physical MIDI ownership remains exclusively in noteOn/removeActive.
bool layerReservesShortPad(musicaltime::Tick begin,musicaltime::Tick end,const Settings& s)const
{
 if(!layerOwns(OutPadShort,s))return false;
 for(int i=0;i<numActive;++i){const auto& a=active[i];
  if(a.out==OutPadShort&&a.layerOwner&&a.endTime>begin)return true;}
 const auto& use=layerUses[OutPadShort];if(!use.source)return false;
 const auto& source=*use.source;
 for(int i=0;i<source.count;++i){const auto& hit=source.attacks[i];
  const auto turn=floorDiv((begin-use.origin-hit.at).value,source.period.value);
  for(auto occurrence:{turn,turn+1}){
   const auto at=use.origin+source.period*occurrence+hit.at;
   if(at<sceneTime||at>=end||at+hit.duration<=begin)continue;
   if(source.sparse&&hashInt(source.id,occurrence)%3==0)continue;
   return true;
  }
 }
 return false;
}
bool layerRoute(int output,const Settings& s)const
{
 for(int other=0;other<kNumOutputs;++other)if(other!=output&&on[kOutputLayer[other]]&&s.channel[other]==s.channel[output]
   &&kOutputLayer[other]!=kOutputLayer[output])return false;return true;
}
unsigned layerChordMask(const Chord& chord,const Settings& s,bool includeBass=false)const
{
 unsigned mask=0;for(int i=0;i<kShapes[chord.type].n;++i)mask|=composition::pitchBit(s.key+chord.root+kShapes[chord.type].iv[i]);
 if(includeBass)mask|=composition::pitchBit(s.key+bassRoot(chord));return mask;
}
int layerPitch(const composition::LayerAttack& hit,const Chord& c,const Settings& s,int output,musicaltime::Tick at)const
{
 using R=composition::PitchReference;const auto& shape=kShapes[c.type];
 if(hit.reference==R::fixed)return hit.pitch+s.key;
 // Authored upper-voice ordinals address the real source voicing, not an
 // arbitrary inversion of a similarly named chord. Shared by any profile.
 if(hit.reference==R::voicingTone){
  const auto* source=findHarmonyTemplate(W().id);const auto pos=locate(at);
  if(source&&sourceVoicing(*source,pos.chordIdx,c.type).count){const auto& v=sourceVoicing(*source,pos.chordIdx,c.type);
   const int index=hit.pitch<0?v.count-1:std::min(hit.pitch,v.count-1);
   return 60+s.key+v.notes[index];}
  const int index=hit.pitch<0?shape.n-1:std::min(hit.pitch,shape.n-1);return 60+s.key+c.root+shape.iv[index];
 }
 if(hit.reference==R::voicingNeighbor){
  auto anchor=hit;anchor.reference=R::voicingTone;anchor.pitch=-1;
  const int base=layerPitch(anchor,c,s,output,at),direction=hit.pitch<0?-1:1;
  const unsigned collection=composition::transposePitchMask(W().collection,s.key);
  for(int step=1;step<=2;++step)if(collection&composition::pitchBit(base+direction*step))return base+direction*step;
  return -1000;
 }
 if(hit.reference==R::bassThird){
  const auto* binding=layerBinding(s);const auto pos=locate(at);
  const int bass=binding?layerBass(*binding,pos.chordIdx):36+bassRoot(c);
  const auto mask=layerChordMask(c,s);for(int d:{4,3,5,2,7})if(mask&composition::pitchBit(s.key+bass+d))return s.key+bass+d+hit.pitch;
  return -1000;
 }
 if(hit.reference==R::bassFifth||hit.reference==R::nearestBassFifth){
  const auto* binding=layerBinding(s);const auto pos=locate(at);
  const int bass=binding?layerBass(*binding,pos.chordIdx):36+bassRoot(c);
  int best=-1,cost=1000;for(int n=0;n<shape.n;++n)for(int octave=-1;octave<=2;++octave){
   const int pitch=36+c.root+shape.iv[n]+12*octave,delta=pitch-(bass+7);
   const bool nearest=hit.reference==R::nearestBassFifth;const int distance=nearest?std::abs(delta):delta;
   if((nearest||delta>=0)&&(distance<cost||(nearest&&distance==cost&&pitch<best))){best=pitch;cost=distance;}}
  return s.key+(best>=0?best:bass);
 }
 if(hit.reference==R::chordThird){
  int tone=shape.iv[std::min(1,shape.n-1)];for(int i=0;i<shape.n;++i)if(shape.iv[i]%12==3||shape.iv[i]%12==4){tone=shape.iv[i];break;}
  return 60+s.key+c.root+tone;
 }
 int root=(output==OutBassLong||output==OutBassShort?36:output==OutTupfer?72:60)+s.key+c.root;
 if(output==OutBassLong||output==OutBassShort)if(const auto* b=layerBinding(s)){const auto pos=locate(at);const int wanted=layerBass(*b,pos.chordIdx)+s.key;while(root-wanted>6)root-=12;while(root-wanted< -6)root+=12;}
 if(hit.reference==R::bass){if(const auto* b=layerBinding(s);b&&(output==OutBassLong||output==OutBassShort))return layerBass(*b,locate(at).chordIdx)+s.key+hit.pitch;return 60+s.key+bassRoot(c)+hit.pitch;}
 if(hit.reference==R::fifth)return root+7;
 if(hit.reference==R::octave)return root+(hit.pitch<0?-12:12);
 if(hit.reference==R::brokenChord)return 60+s.key+c.root+shape.iv[hit.pitch%shape.n]+12*(hit.pitch/shape.n);
 return root+hit.pitch;
}
bool layerPlayable(int output,int pitch,musicaltime::Tick duration,const Settings& s)const
{
 const auto c=outputDescription(s,output).track.instrument;pitch+=12*octaveOf(output);
 return pitch>=c.range.low&&pitch<=c.range.high&&pitch>=0&&pitch<=127&&duration>=c.minDuration&&duration<=c.maxDuration&&layerRoute(output,s);
}
bool layerPolyphony(const composition::LayerFigure& source,musicaltime::Tick begin,const Settings& s,int output)const
{
 if(output!=OutPadLong)return true;const auto* h=findHarmonyTemplate(W().id);if(!h||!h->voicings[0].count)return true;
 const auto cap=outputDescription(s,output).track.instrument;int shift=0;bool available=false;
 for(int oct:{0,-12,12,-24,24}){bool fits=true;for(int i=0;i<h->count;++i)for(int n=0;n<sourceVoicing(*h,i,W().ch[i].type).count;++n){const int pitch=60+s.key+oct+sourceVoicing(*h,i,W().ch[i].type).notes[n]+12*octaveOf(output);fits&=pitch>=cap.range.low&&pitch<=cap.range.high;}
  if(fits){shift=oct;available=true;break;}}
 if(!available)return false;
 for(int i=0;i<source.count;++i){bool heard[128]{};int voices=0;auto add=[&](int pitch){if(pitch>=0&&pitch<128&&!heard[pitch]){heard[pitch]=true;++voices;}};
  const auto at=begin+source.attacks[i].at;const auto now=locate(at);const auto& current=sourceVoicing(*h,now.chordIdx,W().ch[now.chordIdx].type);
  for(int n=0;n<current.heldCount;++n)add(60+s.key+shift+current.held[n]+12*octaveOf(output));
  if(const auto* b=layerBinding(s);b&&b->highPedal>=0)add(layerAdditionalPedal(*b,s)+12*octaveOf(output));
  for(int turn=-1;turn<=0;++turn)for(int j=0;j<source.count;++j){const auto start=begin+source.period*turn+source.attacks[j].at;
   if(start>at||start+source.attacks[j].duration<=at||start<sceneTime)continue;
   const auto p=locate(start);const auto& v=sourceVoicing(*h,p.chordIdx,W().ch[p.chordIdx].type);for(int n=0;n<v.count;++n)add(60+s.key+shift+v.notes[n]+12*octaveOf(output));}
  if(voices>cap.polyphony)return false;
 }
 return true;
}
std::optional<int> layerRangeShift(int output,int low,int high,const Settings& s)const
{
 if(!s.rangeOn[kOutputRange[output]])return 0;
 const auto range=outputDescription(s,output).track.instrument.range;
 for(int oct=0;oct<=10;++oct)for(int sign:{1,-1}){const int shift=sign*oct*12;if(low+shift>=range.low&&high+shift<=range.high)return shift;}
 return std::nullopt;
}
// A single independent pedal is a one-note figure: octave placement preserves
// its pitch class and lifecycle. Legacy bindings retain their exact registers.
int layerAdditionalPedal(const composition::HarmonicLayerBinding& b,const Settings& s)const
{
 const int pitch=b.highPedal+s.key;if(!s.policy.layers.flexibleRegisters||b.highPedal<0)return pitch;
 const int physical=pitch+12*octaveOf(OutPadLong);const auto shift=layerRangeShift(OutPadLong,physical,physical,s);
 return pitch+(shift?*shift:0); // An unavailable class is rejected by layerPlayable, never substituted.
}
std::optional<int> layerBoundBassShift(const composition::HarmonicLayerBinding& b,const Settings& s)const
{
 if(!s.rangeOn[kOutputRange[OutBassLong]])return 0;
 int low=128,high=-1;const int count=b.pedal>=0?1:W().n;
 for(int i=0;i<count;++i){const int pitch=(b.pedal>=0?b.bassRegister+b.pedal:layerBass(b,i))+s.key+12*octaveOf(OutBassLong);low=std::min(low,pitch);high=std::max(high,pitch);}
 return layerRangeShift(OutBassLong,low,high,s);
}
bool layerFits(const composition::LayerFigure& source,musicaltime::Tick begin,const Settings& s,int output,int* placement=nullptr)const
{
 using namespace composition;
 if(!layerRoute(output,s)||!layerPolyphony(source,begin,s,output))return false;
 const auto capability=outputDescription(s,output).track.instrument;
 const auto modal=modalContextFor(s);const int octave=12*octaveOf(output);
 int shift=0;
 if(s.rangeOn[kOutputRange[output]]&&source.attacks[0].reference!=PitchReference::chord&&source.attacks[0].reference!=PitchReference::chordWithoutTop){
  int low=128,high=-1;for(int i=0;i<source.count;++i){const auto& hit=source.attacks[i];const auto at=begin+hit.at;const auto c=chordFor(locate(at),kOutputLayer[output],s);const int note=layerPitch(hit,c,s,output,at)+octave;low=std::min(low,note);high=std::max(high,note);}
  // A moving authored bass lane is one register contract across consumers:
  // even a shorter figure must not pick a conflicting octave before handover.
  if(output==OutBassLong||output==OutBassShort)if(const auto* b=layerBinding(s);b&&b->pedal<0){
   bool moving=false;for(int slot=1;slot<W().n;++slot)moving|=layerBass(*b,slot)!=layerBass(*b,0);
   if(moving)for(int slot=0;slot<W().n;++slot){const int pitch=layerBass(*b,slot)+s.key+octave;low=std::min(low,pitch);high=std::max(high,pitch);}
  }
  const auto registerShift=layerRangeShift(output,low,high,s);if(!registerShift)return false;shift=*registerShift;
 }
 if(placement)*placement=shift;
 for(int i=0;i<source.count;++i){const auto& hit=source.attacks[i];const auto at=begin+hit.at;auto cursor=at;const auto until=at+hit.duration;
  const auto reference=chordFor(locate(at),kOutputLayer[output],s);const int note=layerPitch(hit,reference,s,output,at)+shift;
  if(hit.reference==PitchReference::chord||hit.reference==PitchReference::chordWithoutTop){
   const auto cap=outputDescription(s,output).track.instrument;if(hit.duration<cap.minDuration||hit.duration>cap.maxDuration)return false;
   auto cursor=at;unsigned required=layerChordMask(reference,s);if(hit.reference==PitchReference::chordWithoutTop){const auto v=layerBoundVoicing(locate(at),s,output);if(!v||v->n<2)return false;required=0;for(int n=0;n<v->n-1;++n)required|=pitchBit(v->notes[n]);}
   while(cursor<until){const auto pos=locate(cursor);const auto c=chordFor(pos,kOutputLayer[output],s);if(required&~layerChordMask(c,s))return false;if(pos.chordEndTime<=cursor)return false;cursor=std::min(until,pos.chordEndTime);}continue;
  }
  if(note+octave<capability.range.low||note+octave>capability.range.high||note+octave<0||note+octave>127
   ||hit.duration<capability.minDuration||hit.duration>capability.maxDuration)return false;
  while(cursor<until){const auto pos=locate(cursor);const auto c=chordFor(pos,kOutputLayer[output],s);const unsigned mask=layerChordMask(c,s,output==OutBassLong||output==OutBassShort);
   unsigned authorized=0;for(unsigned context:source.context)if(context&&transposePitchMask(context,s.key)==layerChordMask(c,s))authorized|=pitchBit(note);
   bool target=false;if(hit.intent.function=='V'&&hit.intent.targetEvent>=0&&hit.intent.targetEvent<source.count){
    const auto& goal=source.attacks[hit.intent.targetEvent];const auto when=begin+goal.at+(goal.at<=hit.at?source.period:musicaltime::Tick{});
    const auto cGoal=chordFor(locate(when),kOutputLayer[output],s);const int pitch=layerPitch(goal,cGoal,s,output,when)+shift;
    target=when>at&&when<=until+musicaltime::quarter&&std::abs(pitch-note)>=1&&std::abs(pitch-note)<=2&&(layerChordMask(cGoal,s,true)&pitchBit(pitch));
    if(target&&hit.reference==PitchReference::voicingNeighbor&&(transposePitchMask(W().collection,s.key)&pitchBit(note)))authorized|=pitchBit(note);
   }
   if(hit.intent.function=='V'&&hit.intent.targetEvent<0)for(int j=i+1;j<source.count;++j)if(source.attacks[j].pitch==hit.intent.resolution){const auto targetChord=chordFor(locate(begin+source.attacks[j].at),kOutputLayer[output],s);target=(layerChordMask(targetChord,s,true)&pitchBit(hit.intent.resolution+s.key))!=0;break;}
   if((output==OutBassLong||output==OutBassShort)&&c.bass>=0&&(note%12+12)%12!=(s.key+c.bass)%12){
    bool explicitVariant=source.bassDegrees;for(int id:source.harmonicReferences)explicitVariant|=id==static_cast<int>(W().id);if(!explicitVariant)return false;
   }
   if(!permittedTone(hit.intent,note,mask,modal.mask,authorized,target))return false;
   if(pos.chordEndTime<=cursor)return false;cursor=std::min(until,pos.chordEndTime);
  }
 }
 return true;
}
bool coherentLayerSources(const Settings& s)const
{return s.policy.layers.coherentSources&&!s.customField;}
int layerFigureGroup(const composition::LayerFigure& source,const Settings& s)const
{return s.policy.layers.coherentSources&&(!s.customField||s.favorite.idea.group)?source.bundle:source.group;}
float layerColourDistance(const composition::LayerFigure& source,const Settings& s)const
{const float dx=coherentLayerSources(s)?s.x-source.x:0.f;return dx*dx;}
bool layerGroupAllows(const composition::LayerFigure& source,int group,int output,const Settings& s)const
{
 if(!layerFigureGroup(source,s)||layerFigureGroup(source,s)==group)return true;
 if(output!=OutArp)return false;
 // A bass-only module does not reserve movement. Only autonomous AR figures
 // may accompany it; never detach one member of a coordinated source group.
 for(int i=0;i<s.policy.layers.count;++i){const auto& part=s.policy.layers.figures[i];
  if(layerFigureGroup(part,s)==group&&part.part==composition::FigurePart::movement)return false;
  if(layerFigureGroup(part,s)==layerFigureGroup(source,s)&&part.part!=composition::FigurePart::movement)return false;
 }
 return true;
}
std::optional<int> layerUpperShift(const composition::HarmonicLayerBinding& b,const Settings& s)const
{
 int low=128,high=-1;
 auto include=[&](int shift){for(int i=0;i<3;++i){const int pitch=b.upperNotes[i]+shift+s.key+12*octaveOf(OutArp);low=std::min(low,pitch);high=std::max(high,pitch);}};
 include(0);for(int i=0;i<b.stages;++i)if(!b.evolution[i].fused)include(b.evolution[i].shift);
 // One placement for the component and its complete authored register development.
 return layerRangeShift(OutArp,low,high,s);
}
unsigned prepareLayers(musicaltime::Tick time,const Settings& s,int offset,EventList& out)
{
 // Passing eligibility reads only W, locked/harmonyLock, the supplied Settings
 // and immutable source contracts. None changes in this bounded preparation.
 // Claim/group updates below are not dependencies; no authored selector is
 // reached here. Restore the previous scratch before any later dispatch.
 PlanningQueryScope lookup(*this,s);
 const auto* binding=layerBinding(s);const int id=binding?binding->harmonyId:0;
 const auto previous=layerUses;
 const bool requested=musicalMorph.layerDirty!=0;musicalMorph.layerDirty=0;
 const auto* morph=morphLayerStyle(s);
 // A declared bundle is preflighted as a unit. Failure delegates to native
 // figures; it never silences another role or licenses new pitch intentions.
 if(morph&&binding)for(int output=0;output<kNumOutputs;++output)if(morph->sources[output]&&on[kOutputLayer[output]]&&layerOwns(output,s)){
  const composition::LayerFigure* source=nullptr;for(int i=0;i<s.policy.layers.count;++i)if(composition::layerSourceFamily(s.policy.layers.figures[i])==morph->sources[output]&&composition::layerUnrestAllows(s.policy.layers.figures[i],s.z))source=&s.policy.layers.figures[i];
  const auto origin=source&&previous[output].source&&composition::layerSourceFamily(*previous[output].source)==composition::layerSourceFamily(*source)?previous[output].origin:time;
  if(!source||!composition::layerUnrestAllows(*source,s.z)||s.x<source->xLow||s.x>source->xHigh||!layerFits(*source,origin+source->period*std::max<int64_t>(0,(time-origin)/source->period),s,output)){morph=nullptr;break;}
 }

 // Clear old owned claims on handover, but keep identical harmonic notes until
 // the new complete voicing is reconciled below. No unknown-history replay.
 for(int i=0;i<numActive;){auto& a=active[i];if(a.layerOwner&&(!binding||!layerOwns(a.out,s)||!layerRoute(a.out,s)))removeActive(i,offset,out);else ++i;}
 if(!binding){layerUses={};layerHarmony=0;layerGroup=0;layerGroupEnd={};return 0;}
 if(layerHarmony!=id){layerUses={};layerHarmony=id;layerGroup=0;layerGroupEnd={};
  for(int i=0;i<numActive;)if(active[i].layerOwner&&active[i].out!=OutPadLong&&active[i].out!=OutBassLong)removeActive(i,offset,out);else ++i;}
 int group=layerGroup,preferredGroup=0;float groupBest=-1;
 if(coherentLayerSources(s)&&morph)for(int o=0;o<kNumOutputs;++o)if(morph->sources[o])for(int i=0;i<s.policy.layers.count;++i)if(composition::layerSourceFamily(s.policy.layers.figures[i])==morph->sources[o]&&composition::layerUnrestAllows(s.policy.layers.figures[i],s.z)){preferredGroup=layerFigureGroup(s.policy.layers.figures[i],s);break;}
 if(requested||!layerGroup||time>=layerGroupEnd)for(int i=0;i<s.policy.layers.count;++i){const auto& candidate=s.policy.layers.figures[i];if(s.customField&&s.favorite.idea.group&&layerFigureGroup(candidate,s)!=s.favorite.idea.group)continue;if(!layerFigureGroup(candidate,s)||(i>0&&layerFigureGroup(s.policy.layers.figures[i-1],s)==layerFigureGroup(candidate,s)))continue;
  const float dy=s.y-candidate.y,dz=s.z-candidate.z;float rank=std::exp(-(dy*dy+s.policy.layers.unrestAffinity*dz*dz+layerColourDistance(candidate,s))/.06f);
  bool fits=composition::layerUnrestAllows(candidate,s.z)&&s.x>=candidate.xLow&&s.x<=candidate.xHigh;
  // Complete member checks are read-only; a failed group cannot become valid
  // through another member. Do not preflight the rest of an already rejected group.
  for(int j=0;fits&&j<s.policy.layers.count;++j){const auto& part=s.policy.layers.figures[j];if(layerFigureGroup(part,s)!=layerFigureGroup(candidate,s)||!composition::layerUnrestAllows(part,s.z))continue;
   const int output=static_cast<int>(part.part);if(!on[kOutputLayer[output]]||!layerOwns(output,s))continue;
   const auto begin=sceneTime+part.period*std::max<int64_t>(0,(time-sceneTime)/part.period);fits&=layerFits(part,begin,s,output);}
  const auto content=s.automaticDevelopment?composition::musicalContent(candidate):0;
  const auto draw=s.automaticDevelopment?composition::MaterialExperience::draw(s.seed,content,(time-sceneTime)/candidate.period/4,1901u):static_cast<uint32_t>(hashInt(layerFigureGroup(candidate,s),(time-sceneTime)/candidate.period/4));
  rank*=1.f+.2f*(draw%100)/100.f;
  if(interpretation.valid&&interpretation.group==layerFigureGroup(candidate,s))rank*=10000.f;
  if(morph&&(morph->group==layerFigureGroup(candidate,s)||(coherentLayerSources(s)&&preferredGroup==layerFigureGroup(candidate,s))))rank+=100.f;
  if(fits&&rank>groupBest){groupBest=rank;group=layerFigureGroup(candidate,s);}
 }
 if(!requested&&layerGroup&&time<layerGroupEnd)group=layerGroup;
 else{const bool newGroup=group!=layerGroup;layerGroup=group;for(int i=0;i<s.policy.layers.count;++i)if(layerFigureGroup(s.policy.layers.figures[i],s)==group){auto period=s.policy.layers.figures[i].period;auto origin=sceneTime;
   if(morph&&group==morph->group){origin=newGroup?time:sceneTime;for(const auto& use:previous)if(use.source&&layerFigureGroup(*use.source,s)==group){origin=use.origin;break;}}
   layerGroupEnd=origin+period*((time-origin)/period+1);break;}}
 for(int output=0;output<kNumOutputs;++output){auto& use=layerUses[output];if(binding->sustainedOnly&&(output==OutPadLong||output==OutPadShort)){use={};continue;}if((output==OutBassLong&&(binding->pedal>=0||binding->bassMode!=0))||(output==OutBassShort&&binding->bassMode!=0)){use={};continue;}if(!layerOwns(output,s)||!on[kOutputLayer[output]]||!layerRoute(output,s)||sceneEnded){use={};continue;}
  if(use.source&&!requested){const auto begin=use.origin+use.source->period*std::max<int64_t>(0,(time-use.origin)/use.source->period);
   int placement=0;
   if(layerGroupAllows(*use.source,group,output,s)&&layerFits(*use.source,begin,s,output,&placement)&&placement==use.placement&&composition::layerUnrestAllows(*use.source,s.z)&&s.x>=use.source->xLow&&s.x<=use.source->xHigh){if((time-use.origin)%use.source->period!=musicaltime::Tick{}||hashInt(1901+output,(time-sceneTime)/use.source->period)%4!=0)continue;}}
  float best=s.policy.layers.minimumAffinity;composition::LayerUse chosen;
  for(int i=0;i<s.policy.layers.count;++i){const auto& source=s.policy.layers.figures[i];
   if(s.customField&&s.favorite.idea.layers[output]&&source.id!=s.favorite.idea.layers[output])continue;if(static_cast<int>(source.part)!=output||!layerGroupAllows(source,group,output,s)||!composition::layerUnrestAllows(source,s.z)||s.x<source.xLow||s.x>source.xHigh)continue;
   const bool preferred=morph&&(morph->sources[output]==composition::layerSourceFamily(source)||(morph->group&&layerFigureGroup(source,s)==morph->group));
   auto origin=sceneTime;
   if(morph||requested||coherentLayerSources(s)){if(previous[output].source&&composition::layerSourceFamily(*previous[output].source)==composition::layerSourceFamily(source))origin=previous[output].origin;else if(preferred)origin=time;}
   const auto begin=origin+source.period*std::max<int64_t>(0,(time-origin)/source.period);
   int placement=0;if(!layerFits(source,begin,s,output,&placement))continue;
   const float dy=layerY(s,kOutputLayer[output])-source.y,dz=s.z-source.z;const float distance=dy*dy+s.policy.layers.unrestAffinity*dz*dz+layerColourDistance(source,s);
   const auto cycle=(time-sceneTime)/source.period;
   const auto materialDraw=s.automaticDevelopment?composition::MaterialExperience::draw(s.seed,composition::musicalContent(source),cycle/4,static_cast<uint32_t>(output)):static_cast<uint32_t>(hashInt(source.id+output,cycle/4));
   float rank=std::exp(-distance/.06f)*(1.f+.25f*(materialDraw%100)/100.f);
   const auto content=s.automaticDevelopment?composition::musicalContent(source):0;
   const float preference=(interpretation.valid&&interpretation.layers[output]==source.id?10000.f:1.f)
       *developmentPreference(composition::MaterialKind::layer,source.id,content,kOutputLayer[output],s);
   if(preferred)rank+=100.f*(1.f-s.z);
   if(rank*preference>best){best=rank*preference;chosen={&source,origin,id,placement};}
  }
  if(use.source!=chosen.source||use.placement!=chosen.placement)for(int a=0;a<numActive;)if(active[a].layerOwner&&!active[a].layerAnchor&&active[a].out==output)removeActive(a,offset,out);else ++a;
  if(previous[output].source==chosen.source&&previous[output].origin==chosen.origin&&previous[output].placement==chosen.placement&&previous[output].harmony==chosen.harmony)chosen.admitted=previous[output].admitted;
  use=chosen;
 }
 // The long and short bass are alternative figure contracts. A short figure can
 // coexist with a separately authorized held pedal, not a second moving LB line.
 if(binding->upperRoot>=0){layerUses[OutArp]={};if(layerFused(*binding,s)){layerUses[OutPadLong]={};layerUses[OutPadShort]={};}}
 // One shared bass patch is one monophonic performer. An independent pedal
 // retains priority; a moving short figure otherwise replaces the held fallback.
 if(s.channel[OutBassLong]==s.channel[OutBassShort]&&binding->pedal>=0)layerUses[OutBassShort]={};
 if(layerUses[OutBassLong].source&&layerUses[OutBassShort].source)
  {const bool shortPreferred=morph&&binding->pedal<0&&morph->sources[OutBassShort]&&layerUses[OutBassShort].source->id==morph->sources[OutBassShort];if(shortPreferred||(s.z>.55f&&s.y>.4f))layerUses[OutBassLong]={};else layerUses[OutBassShort]={};}
 if(s.channel[OutBassLong]==s.channel[OutBassShort]&&!layerUses[OutBassShort].source)
  for(int a=0;a<numActive;)if(active[a].layerOwner&&active[a].out==OutBassShort)removeActive(a,offset,out);else ++a;
 for(int a=0;a<numActive;){const auto& n=active[a];
  const bool obsolete=n.layerOwner&&n.out==OutBassLong&&((n.layerAnchor&&layerUses[OutBassLong].source&&!layerUses[OutBassLong].source->heldCycle)
    ||(s.channel[OutBassLong]==s.channel[OutBassShort]&&layerUses[OutBassShort].source));
  if(obsolete)removeActive(a,offset,out);else ++a;}

 unsigned changed=0;for(int o=0;o<kNumOutputs;++o)if(layerUses[o].source&&(previous[o].source!=layerUses[o].source||previous[o].origin!=layerUses[o].origin||previous[o].placement!=layerUses[o].placement||previous[o].harmony!=layerUses[o].harmony))changed|=1u<<o;
 return changed;
}
bool morphShortLayerBass(const Settings& s)const
{
 const auto* style=morphLayerStyle(s);const auto* b=layerBinding(s);const auto& use=layerUses[OutBassShort];
 return style&&b&&b->pedal<0&&style->sources[OutBassShort]&&use.source&&use.source->id==style->sources[OutBassShort];
}
int layerPlacedBass(int output,int pitch,const Settings& s)const
{if((output==OutBassLong||output==OutBassShort)&&s.rangeOn[kOutputRange[output]])return fitRange(output,pitch+12*octaveOf(output))-12*octaveOf(output);return pitch;}
std::optional<voiceleading::ChordVoicing> layerBoundVoicing(const Pos& p,const Settings& s,int output)const
{
 const auto* h=findHarmonyTemplate(W().id);if(!h||!h->voicings[0].count)return std::nullopt;
 const auto cap=outputDescription(s,output).track.instrument;const int octave=12*octaveOf(output);
 std::optional<voiceleading::ChordVoicing> best;int bestCost=std::numeric_limits<int>::max();
 const auto* entry=coherentLayerSources(s)?harmonicEntryAt(p,s):nullptr;
 for(int shift:composition::figureOctaves){bool fits=true;
  for(int slot=0;slot<h->count;++slot){const auto& v=sourceVoicing(*h,slot,W().ch[slot].type);fits&=v.count<=cap.polyphony;
   for(int n=0;n<v.count;++n){const int physical=60+s.key+shift+v.notes[n]+octave;fits&=physical>=0&&physical<=127&&physical>=cap.range.low&&physical<=cap.range.high;}}
  if(fits){voiceleading::ChordVoicing v;const auto& source=sourceVoicing(*h,p.chordIdx,W().ch[p.chordIdx].type);v.n=source.count;
   for(int n=0;n<v.n;++n)v.notes[n]=60+s.key+shift+source.notes[n];
   if(!entry||!entry->heard.pad.n)return v;
   auto previous=entry->heard.pad;for(int n=0;n<previous.n;++n)previous.notes[n]-=octave;
   const auto& entrySource=sourceVoicing(*h,std::max(0,entry->chord),W().ch[std::max(0,entry->chord)].type);
   voiceleading::ChordVoicing anchor;anchor.n=entrySource.count;for(int n=0;n<anchor.n;++n)anchor.notes[n]=60+s.key+shift+entrySource.notes[n];
   const int cost=voiceleading::distance(anchor,previous);
   if(cost<bestCost){bestCost=cost;best=v;}}
 }return best;
}
void layerEmit(int output,int pitch,int velocity,musicaltime::Tick end,int offset,const Settings& s,EventList& out,bool tie=false)
{
 if(sceneEndTime)end=std::min(end,*sceneEndTime);
 pitch=layerPlacedBass(output,pitch,s);
 if(!layerPlayable(output,pitch,end-nowTime,s))return;
 const bool saved=layerEmission,held=extendOnly;layerEmission=true;extendOnly=tie;
 noteOn(output,pitch,velocity,end,offset,out,false,tie);layerEmission=saved;extendOnly=held;
 bool admitted=false;for(int i=0;i<numActive;++i)admitted|=active[i].out==output&&active[i].layerOwner&&active[i].note==pitch+12*octaveOf(output)&&active[i].attack==dispatchIdentity&&active[i].endTime>=end;
 if(admitted){layerUses[output].admitted=true;
  if(output==OutBassShort&&morphShortLayerBass(s))for(int i=0;i<numActive;)if(active[i].out==OutBassLong&&active[i].layerOwner&&!active[i].pedalOwner)removeActive(i,offset,out);else ++i;
 }
}
void rememberLayerHarmony(const Pos& p,const Settings& s)
{
 if(!coherentLayerSources(s)||!on[kFlaeche])return;
 voiceleading::ChordVoicing played;
 for(int i=0;i<numActive&&played.n<6;++i)if(active[i].out==OutPadLong)played.notes[played.n++]=active[i].note;
 if(played.n){voiceleading::sort(played);heardHarmony.pad=played;const auto chord=chordFor(p,kFlaeche,s);heardHarmony.root=(s.key+chord.root)%12;heardHarmony.type=chord.type;}
}
void renderLayerHarmony(musicaltime::Tick time,const Pos& p,const Settings& s,int offset,EventList& out)
{
 const auto* b=layerBinding(s);if(!b||sceneEnded)return;
 if(layerOwns(OutPadLong,s)&&on[kFlaeche]){
  voiceleading::ChordVoicing v;bool sourceRegister=s.policy.layers.protectVoicingHolds;
  if(sourceRegister){const auto bound=layerBoundVoicing(p,s,OutPadLong);sourceRegister=bool(bound);
   v=bound?*bound:s.policy.layers.flexibleRegisters?padVoicing(p,s,OutPadLong):voiceleading::ChordVoicing{};}
  else v=padVoicing(p,s,OutPadLong);
  if(layerUses[OutPadLong].source){auto required=v;required.n=0;
   if(const auto* h=findHarmonyTemplate(W().id)){const auto& authored=sourceVoicing(*h,p.chordIdx,W().ch[p.chordIdx].type);
    const auto& next=sourceVoicing(*h,(p.chordIdx+1)%h->count,W().ch[(p.chordIdx+1)%h->count].type);
    if(!sourceRegister){for(int i=0;i<v.n;++i)for(int n=0;n<authored.heldCount;++n)
     if((v.notes[i]%12+12)%12==(s.key+authored.held[n]+120)%12)required.notes[required.n++]=v.notes[i];}
    else for(int i=0;i<v.n;++i){bool keep=false;const int shift=v.notes[0]-(60+s.key+authored.notes[0]);
     for(int n=0;n<authored.heldCount;++n)keep|=v.notes[i]==60+s.key+shift+authored.held[n];
     for(int n=0;n<next.heldCount;++n)keep|=v.notes[i]==60+s.key+shift+next.held[n];
     if(keep)required.notes[required.n++]=v.notes[i];}}
   v=required;}
if(layerFused(*b,s))for(int i=0;i<3;++i)if(v.n<6)v.notes[v.n++]=layerUpper(*b,i,s);
  if(b->highPedal>=0&&v.n<6)v.notes[v.n++]=layerAdditionalPedal(*b,s);
  bool fits=true;for(int i=0;i<v.n;++i){auto duration=p.chordEndTime-time;
   if(s.policy.layers.protectVoicingHolds)for(int a=0;a<numActive;++a)if(active[a].layerOwner&&active[a].out==OutPadLong&&active[a].note==v.notes[i]+12*octaveOf(OutPadLong))duration=std::max(duration,outputDescription(s,OutPadLong).track.instrument.minDuration);
   fits&=layerPlayable(OutPadLong,v.notes[i],duration,s);}
  if(fits){for(int i=0;i<numActive;){auto& a=active[i];bool wanted=false;for(int n=0;n<v.n;++n)wanted|=a.note==v.notes[n]+12*octaveOf(OutPadLong);
    const bool foreign=coherentLayerSources(s)&&a.out==OutPadLong&&!a.pedalOwner
        &&(!a.layerOwner||!(layerChordMask(chordFor(p,kFlaeche,s),s)&composition::pitchBit(a.note)));
    if(a.out==OutPadLong&&!wanted&&((a.layerOwner&&(!layerUses[OutPadLong].source||a.layerAnchor))||foreign))removeActive(i,offset,out);else ++i;}
   for(int i=0;i<v.n;++i)layerEmit(OutPadLong,v.notes[i],static_cast<int>(40+45*layerY(s,kFlaeche)),p.chordEndTime,offset,s,out,true);}
  else for(int i=0;i<numActive;)if(active[i].layerOwner&&active[i].out==OutPadLong)removeActive(i,offset,out);else ++i;
 }
 rememberLayerHarmony(p,s);
 if(layerOwns(OutPadLong,s)&&on[kFlaeche]&&b->highPedal>=0)
  layerEmit(OutPadLong,layerAdditionalPedal(*b,s),56,time+32*musicaltime::quarter,offset,s,out,true);
 if(layerOwns(OutBassLong,s)&&on[kBass]&&b->bassMode==0&&!layerUses[OutBassLong].source
   &&!(morphShortLayerBass(s)&&layerUses[OutBassShort].admitted)
   &&(s.channel[OutBassLong]!=s.channel[OutBassShort]||!layerUses[OutBassShort].source)){
  const auto placement=layerBoundBassShift(*b,s);
  if(!placement){for(int i=0;i<numActive;)if(active[i].layerOwner&&active[i].out==OutBassLong)removeActive(i,offset,out);else ++i;return;}
  const int pitch=(b->pedal>=0?b->bassRegister+b->pedal:layerBass(*b,p.chordIdx))+s.key+*placement;
  // Every independent pedal must be explicitly licensed by this source context.
  const auto end=(b->pedal>=0)?time+32*musicaltime::quarter:p.chordEndTime;
  for(int i=0;i<numActive;)if(active[i].layerOwner&&active[i].out==OutBassLong&&active[i].note!=pitch+12*octaveOf(OutBassLong))removeActive(i,offset,out);else ++i;
  layerEmit(OutBassLong,pitch,static_cast<int>(48+35*layerY(s,kBass)),sceneEndTime?std::min(end,*sceneEndTime):end,offset,s,out,true);
 }
}
bool layerPhraseAllows(const composition::LayerUse& use,musicaltime::Tick time,const Settings& s)
{
 if(!coherentLayerSources(s)||!s.policy.arpeggioPhrase.enabled||!use.source)return true;
 const auto& source=*use.source;
 auto duration=musicaltime::Tick{};for(int slot=0;slot<W().n;++slot)duration+=chordDuration(W().ch[slot],musicaltime::sixteenth*meter.len);
 // Long independent cells remain whole. Short repeated cells can breathe as
 // complete cycles inside the same existing harmonic thought, never note thinning.
 if(source.period>=duration/2)return true;
 const bool companion=(layerUses[OutBassLong].source&&layerUses[OutBassLong].source->count>1)
     ||layerUses[OutBassShort].source||layerUses[OutPadShort].source;
 const auto begin=wendungTime+duration*std::max<int64_t>(0,(time-wendungTime)/duration);
 if(arpPhrase.count==0||arpPhrase.begin!=begin||arpPhrase.end!=begin+duration)
  arpPhrase=composition::planArpeggioPhrase(s.policy.arpeggioPhrase,begin,begin+duration,
     musicaltime::sixteenth*meter.len,layerY(s,kArp),s.z,companion,static_cast<uint32_t>(hashInt(1873u,begin.value)));
 const auto cycle=use.origin+source.period*((time-use.origin)/source.period);
 for(int i=0;i<arpPhrase.count;++i)if(cycle>=arpPhrase.figures[i].begin&&cycle+source.period<=arpPhrase.figures[i].end)return true;
 return false;
}
void renderLayerFigures(musicaltime::Tick time,const Pos& p,const Settings& s,int offset,EventList& out,bool join=false,unsigned mask=0x1ffu)
{
 for(int output=0;output<kNumOutputs;++output){const auto& use=layerUses[output];if(!(mask&(1u<<output))||!use.source||(bassRest&&(output==OutBassLong||output==OutBassShort))||!on[kOutputLayer[output]]||!layerOwns(output,s))continue;
  const auto& source=*use.source;const auto rel=(time-use.origin)%source.period;
  const auto turn=(time-use.origin)/source.period;
  if(source.sparse&&hashInt(source.id,turn)%3==0)continue; // rest is a whole source figure
  if(output==OutArp&&(motifWindow(p,s).contains(time)||!layerPhraseAllows(use,time,s)))continue;
  for(int i=0;i<source.count;++i){const auto& hit=source.attacks[i];if(join?!(hit.at<rel&&rel<hit.at+hit.duration):hit.at!=rel)continue;const auto c=chordFor(p,kOutputLayer[output],s);
   const auto end=source.heldCycle?time+source.period+32*musicaltime::quarter:join?use.origin+source.period*turn+hit.at+hit.duration:time+hit.duration;
   if(hit.reference==composition::PitchReference::chord||hit.reference==composition::PitchReference::chordWithoutTop){voiceleading::ChordVoicing v;
    if(s.policy.layers.protectVoicingHolds){const auto bound=layerBoundVoicing(p,s,output);if(bound)v=*bound;else if(s.policy.layers.flexibleRegisters)v=padVoicing(p,s,output);else continue;}else v=padVoicing(p,s,output);
    for(int a=0;a<numActive;)if(active[a].layerOwner&&!active[a].layerAnchor&&active[a].out==output&&active[a].endTime<=time)removeActive(a,offset,out);else ++a;
    for(int n=0;n<v.n-(hit.reference==composition::PitchReference::chordWithoutTop?1:0);++n)layerEmit(output,v.notes[n],hit.velocity,end,offset,s,out);}
   else layerEmit(output,layerPitch(hit,c,s,output,time)+use.placement,hit.velocity,end,offset,s,out,source.heldCycle);
  }
 }
 rememberLayerHarmony(p,s);
}
void renderLayers(musicaltime::Tick time,const Pos& p,const Settings& s,int offset,EventList& out,bool structural)
{
 // The harmonic carrier is one role even when one endpoint uses the generic
 // voicer and the other a source layer. Reconcile its actual old claims before
 // either backend articulates; physical common keys and licensed pedals survive.
 if(structural&&coherentLayerSources(s)&&s.padPattern==PadAuto&&s.follow[kFlaeche]){
  auto allowed=layerChordMask(chordFor(p,kFlaeche,s),s);
  if(const auto* binding=layerBinding(s);binding&&binding->highPedal>=0)allowed|=composition::pitchBit(layerAdditionalPedal(*binding,s));
  for(int i=0;i<numActive;)if(active[i].out==OutPadLong&&!active[i].pedalOwner&&!(allowed&composition::pitchBit(active[i].note)))removeActive(i,offset,out);else ++i;
 }
 const auto* b=layerBinding(s);if(!b)return;
 if(structural||layerStage(*b)!=lastLayerStage){
  const bool entering=layerHarmony!=b->harmonyId,changing=layerStage(*b)!=lastLayerStage;
  if((entering||changing)&&layerFused(*b,s))for(int i=0;i<numActive;)if(active[i].layerOwner&&active[i].out==OutPadLong&&active[i].note!=layerAdditionalPedal(*b,s)+12*octaveOf(OutPadLong))removeActive(i,offset,out);else ++i;
  lastLayerStage=layerStage(*b);const auto entered=prepareLayers(time,s,offset,out);
  // Admit the newly entered preferred bass BEFORE inventing its held fallback.
  // Only an actually due, unswung attack (or an already sounding authored gate)
  // is performed here. The regular onset pass shares the same dispatch identity.
  const unsigned earlyBass=morphShortLayerBass(s)?entered&(1u<<OutBassShort):0u;
  if(earlyBass){const auto saved=currentTiming;currentTiming=execution::Timing::groove;
   if(execution::coincides(performed(time,currentTiming),currentPerformanceQuarter))renderLayerFigures(time,p,s,offset,out,false,earlyBass);
   renderLayerFigures(time,p,s,offset,out,true,earlyBass);currentTiming=saved;}
  renderLayerHarmony(time,p,s,offset,out);
  if(b->bassMode==1||b->bassMode==2)for(int i=0;i<numActive;)if(active[i].layerOwner&&active[i].out==OutBassLong)removeActive(i,offset,out);else ++i;
  if(b->bassMode==2&&on[kBass]&&layerOwns(OutBassShort,s)&&(entering||changing))layerEmit(OutBassShort,b->bassRegister+s.key+bassRoot(chordFor(p,kBass,s)),68,time+musicaltime::sixteenth,offset,s,out);
  if(const auto* source=layerUses[OutBassLong].source;source&&source->heldCycle&&on[kBass]){const auto& hit=source->attacks[0];const auto c=chordFor(p,kBass,s);const int wanted=layerPlacedBass(OutBassLong,layerPitch(hit,c,s,OutBassLong,time)+layerUses[OutBassLong].placement,s)+12*octaveOf(OutBassLong);
   for(int i=0;i<numActive;)if(active[i].layerOwner&&active[i].out==OutBassLong&&active[i].note!=wanted)removeActive(i,offset,out);else ++i;
   layerEmit(OutBassLong,layerPitch(hit,c,s,OutBassLong,time)+layerUses[OutBassLong].placement,hit.velocity,time+source->period+32*musicaltime::quarter,offset,s,out,true);}
  // Join only an already notated sounding gate. A rest remains a rest; its
  // original end/next onset and complete cycle are never shifted or lengthened.
  const auto saved=currentTiming;currentTiming=execution::Timing::groove;
  renderLayerFigures(time,p,s,offset,out,true,entered&~earlyBass);currentTiming=saved;return;}
 if(sceneEnded)return;
 renderLayerFigures(time,p,s,offset,out);
 if(b->upperRoot>=0&&!layerFused(*b,s)&&layerOwns(OutArp,s)&&on[kArp]&&!motifWindow(p,s).contains(time)){
  const auto shift=layerUpperShift(*b,s);if(!shift)return;
  bool fits=true;for(int i=0;i<3;++i)fits&=layerPlayable(OutArp,layerUpper(*b,i,s)+*shift,musicaltime::quarter,s);if(!fits)return;
  const auto local=(time-sceneTime)%(8*musicaltime::quarter);for(int i=0;i<3;++i)if(local==(i+1)*musicaltime::quarter)
   layerEmit(OutArp,layerUpper(*b,i,s)+*shift,66,time+musicaltime::quarter,offset,s,out);
 }
}
