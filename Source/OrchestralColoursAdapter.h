// Included inside Generator. Additional performers of the same harmonic thought.
// Tables are validated offline; all runtime storage, searches and ownership are bounded.
colours::PianoPlan pianoColour;
colours::BrassPlan brassColour;
bool colourEmission=false,colourBassOwned=false;
uint64_t colourPreparedKey=0,colourStructureKey=0;
unsigned colourReplacement=0;

std::array<articulation::State,3> articulationStates;
void configureArticulations(const Settings& s,const Transport& t,EventList& out){
 for(int i=0;i<3;++i){const int output=OutHorns+i,channel=s.channel[output];const auto& c=s.articulations[i];
  if(!c.automatic&&!articulationStates[i].enabled&&articulationStates[i].key<0){articulationStates[i].status=articulation::fixed;continue;}
  bool allowed=c.automatic&&c.valid()&&s.colours&&s.colourEnabled[i+1]&&muteSoloOk(s,kHorns+i)&&t.playing;
  int reason=articulation::fixed;
  if(allowed&&c.keys[i==1?articulation::Marcato:articulation::Long]<0){allowed=false;reason=articulation::unmapped;}
  if(allowed){reason=articulation::ready;
   if(s.articulationBlocked&(1u<<(channel-1))){allowed=false;reason=articulation::sharedChannel;}
   for(int o=0;o<kNumOutputs;++o)if(o!=output&&s.channel[o]==channel){allowed=false;reason=articulation::sharedChannel;}}
  articulationStates[i].configure(c,channel,allowed,reason,0,output,out);
 }
}
bool articulationSafe(int i,const Settings& s)const{
 // Complete prepared placement already checks every source note. A cache hit
 // requires the same keys, transposition, octave and user register; no full
 // score scan is repeated in nextOnset/per-block lookahead.
 const int r=kOutputRange[OutHorns+i];return brassColour.admitted&&brassColour.articulationChecked[i]
  &&brassColour.articulationKeys[i]==s.articulations[i].keys&&brassColour.tonic==s.key
  &&brassColour.octave[i]==s.octave[kHorns+i]&&brassColour.rangeOn[i]==s.rangeOn[r]
  &&brassColour.rangeLow[i]==s.rangeLo[r]&&brassColour.rangeHigh[i]==s.rangeHi[r];
}
struct ArticulationDue{double at=std::numeric_limits<double>::infinity(),onset=0;int function=0;};
ArticulationDue upcomingArticulation(int i,double from,const Settings& s,double bpm)const{
 ArticulationDue due;const auto& state=articulationStates[i];if(!state.enabled||state.config.leadMs<=0||!brassColour.admitted||!on[kHorns+i]||!articulationSafe(i,s))return due;
 const auto& score=*brassColour.score;const auto nominal=execution::nominalAt(from,execution::Timing::groove,s.swing);
 const auto turn=std::max<int64_t>(0,floorDiv((nominal-brassColour.origin).value,score.period.value));
 // Only the next actual attack is eligible. Never preselect across an intervening
 // note which still needs the old technique. Existing score/phase is the lookahead.
 for(int pass=0;pass<2;++pass){if(score.once&&turn+pass>0)break;
  const auto origin=brassColour.origin+score.period*(turn+pass);const auto* first=score.harmonicRelative?brassColour.relative.data():score.notes;const auto* last=first+score.count;
  const auto* begin=std::lower_bound(first,last,nominal-origin,[](const auto& n,musicaltime::Tick at){return n.at<at;});
  for(const auto* n=begin;n!=last;++n){const auto& note=*n;if(note.output!=OutHorns+i)continue;
   const auto at=origin+note.at;const double onset=execution::quarters(at,execution::Timing::groove,s.swing);
   if(onset<=from+1.e-12)continue;
   if(note.articulation==state.sent||state.config.keys[note.articulation]<0)return due;
   const double when=musicaltime::toQuarters(musicaltime::fromQuarters(onset-state.config.leadMs*bpm/60000.));
   if(when>=from-1.e-12)due={when,onset,note.articulation};return due;
  }}return due;
}
double nextArticulation(double from,const Settings& s,double bpm)const{
 double next=std::numeric_limits<double>::infinity();for(int i=0;i<3;++i){const auto& state=articulationStates[i];
  if(state.key>=0)next=std::min(next,musicaltime::toQuarters(state.release));
  next=std::min(next,upcomingArticulation(i,from,s,bpm).at);}
 return next;
}
void executeArticulations(double time,const Settings& s,double bpm,int offset,EventList& out){
 for(int i=0;i<3;++i){auto& state=articulationStates[i];state.expire(time,offset,OutHorns+i,out);
  const auto due=upcomingArticulation(i,time-articulationSampleTolerance,s,bpm);
  if(std::abs(due.at-time)<=articulationSampleTolerance+1.e-12)state.select(due.function,i==1?articulation::Marcato:articulation::Long,time,due.onset,bpm,outputSounding(OutHorns+i),offset,OutHorns+i,out);}
}
void articulateAttack(int output,int function,const Settings& s,int offset,EventList& out){
 if(output<OutHorns||output>OutLowBrass)return;const int i=output-OutHorns;auto& state=articulationStates[i];if(!state.enabled)return;
 if(!articulationSafe(i,s)){state.clear(offset,output,out);state.status=articulation::keyConflict;return;}
 state.select(function,i==1?articulation::Marcato:articulation::Long,currentPerformanceQuarter,currentPerformanceQuarter,articulationBpm,outputSounding(output),offset,output,out);
}
double articulationBpm=120,articulationSampleTolerance=1.e-12;

unsigned colourMask(const Pos& p,const Settings& s)const
{
 const auto c=chordFor(p,kFlaeche,s);unsigned mask=layerChordMask(c,s,true);
 if(const auto* b=layerBinding(s)){
  mask|=composition::pitchBit(layerBass(*b,p.chordIdx)+s.key);
  if(b->upperRoot>=0&&!layerFused(*b,s))for(int n=0;n<3;++n)mask|=composition::pitchBit(layerUpper(*b,n,s));
 }
 return mask;
}
struct ColourHarmony {std::array<int,6> upper{};int count=0,bass=-1;unsigned mask=0,held=0;};
ColourHarmony colourHarmony(musicaltime::Tick at,const Settings& s)
{
 const auto p=locate(at);const auto c=chordFor(p,kFlaeche,s);ColourHarmony h;h.mask=colourMask(p,s);
 if(const auto* source=findHarmonyTemplate(W().id);source&&source->count>p.chordIdx&&!s.customField){
  const auto& v=sourceVoicing(*source,p.chordIdx,c.type);h.count=v.count;
  for(int n=0;n<v.count;++n)h.upper[n]=60+s.key+v.notes[n];
  h.bass=60+s.key+v.bass;
  for(int n=0;n<v.heldCount;++n)h.held|=composition::pitchBit(s.key+v.held[n]);
 }
 if(!h.count){prepareVoicingPlan(p,s);const auto& v=harmonicPlan.slots[p.chordIdx*2];
  h.count=v.pad.n;for(int n=0;n<h.count;++n)h.upper[n]=v.pad.notes[n];h.bass=v.bass;
  if(const auto* source=findHarmonyTemplate(W().id);source&&source->count>p.chordIdx){const auto& intent=sourceVoicing(*source,p.chordIdx,c.type);
   for(int n=0;n<intent.heldCount;++n){const auto bit=composition::pitchBit(s.key+intent.held[n]);if(h.mask&bit)h.held|=bit;}}}
 if(const auto* b=layerBinding(s);b&&!s.customField)h.bass=s.key+layerBass(*b,p.chordIdx);
 return h;
}
int colourPitches(const colours::PitchRef& ref,musicaltime::Tick at,const Settings& s,int* notes)
{
 auto h=colourHarmony(at,s);if(!h.count)return 0;int count=1;
 switch(ref.kind){
  case 0:notes[0]=h.bass;break;
  case 1:{int best=-1,distance=10000;for(int p=h.bass+1;p<=h.bass+12;++p)if(h.mask&composition::pitchBit(p)){
   const int d=std::abs(p-(h.bass+7));if(d<distance){best=p;distance=d;}}
   if(best<0)return 0;notes[0]=best;break;}
  case 2:notes[0]=h.upper[h.count-1];break;
  case 3:case 4:count=h.count-(ref.kind==4?1:0);for(int n=0;n<count;++n)notes[n]=h.upper[n];break;
  case 5:{const auto pos=locate(at);const auto next=colourHarmony(pos.chordEndTime,s);notes[0]=next.bass;
   if(next.bass!=h.bass){const int direction=next.bass>h.bass?-1:1;const unsigned collection=composition::transposePitchMask(W().collection,s.key);
    bool found=false;for(int d=1;d<=2;++d)if(collection&composition::pitchBit(next.bass+direction*d)){notes[0]=next.bass+direction*d;found=true;break;}if(!found)return 0;}break;}
  default:if(ref.kind>=6&&ref.kind<=8){const int n=ref.kind-6;if(n>=h.count)return 0;notes[0]=h.upper[n];}
   else return 0;
 }
 for(int n=0;n<count;++n){notes[n]+=12*ref.octave;if(ref.diatonic){
  const unsigned collection=composition::transposePitchMask(W().collection,s.key);if(!(collection&composition::pitchBit(notes[n])))return 0;
  const int direction=ref.diatonic>0?1:-1;for(int step=0;step<std::abs(ref.diatonic);++step){bool found=false;
   for(int d=1;d<=2;++d)if(collection&composition::pitchBit(notes[n]+direction*d)){notes[n]+=direction*d;found=true;break;}if(!found)return 0;}
 }}
 return count;
}
musicaltime::Tick colourEnd(musicaltime::Tick at,musicaltime::Tick end,int pitch,const Settings& s)const
{
 auto p=locate(at);
 for(int n=0;n<2*kCatalogChordSlots&&p.chordEndTime<end;++n){const auto boundary=p.chordEndTime;
  if(!(colourMask(locate(boundary),s)&composition::pitchBit(pitch)))return boundary;
  p=locate(boundary);if(p.chordEndTime<=boundary)return boundary;
 }
 return std::min(end,p.chordEndTime);
}
bool colourHarmonyMatches(int id,const Settings& s)const
{
 if(static_cast<int>(W().id)!=id)return false;
 const auto* original=findHarmonyTemplate(static_cast<WendungId>(id));if(!original||original->count!=W().n)return false;
 // A remembered CUSTOM relation belongs to the actual stored progression.
 // Source IDs alone never license an edited chord, bass, duration or component.
 if(s.customField)for(int i=0;i<W().n;++i){const auto& a=W().ch[i];const auto& b=original->chords[i];
  if(a.root!=b.root||a.bass!=b.bass||!sameChordSpan(a,b))return false;
  const auto& sa=kShapes[a.type];const auto& sb=kShapes[b.type];unsigned ma=0,mb=0;
  for(int n=0;n<sa.n;++n)ma|=composition::pitchBit(sa.iv[n]);for(int n=0;n<sb.n;++n)mb|=composition::pitchBit(sb.iv[n]);if((ma&mb)!=mb)return false;
 }
 return true;
}
bool colourSourceSelected(int id,const Settings& s,bool exactVariant=false)const
{
 if(!id)return true;
 for(const auto& use:layerUses)if(use.source&&(use.source->id==id||(!exactVariant&&composition::layerSourceFamily(*use.source)==id)))return true;
 // A source bundle is a musical thought even when its old physical AR/KB lane
 // is silent or solo-masked. The new performer preflights the COMPLETE cell
 // with its own capabilities; availability of a flute patch cannot bar a piano.
 // No second source/group selection: only the already selected shared bundle.
 if(!layerBinding(s)||!layerGroup)return false;
 for(int i=0;i<s.policy.layers.count;++i){const auto& source=s.policy.layers.figures[i];
  if((source.id==id||(!exactVariant&&composition::layerSourceFamily(source)==id))
   &&layerFigureGroup(source,s)==layerGroup&&composition::layerUnrestAllows(source,s.z))return true;
 }
 return false;
}
uint64_t colourContextKey(musicaltime::Tick time,const Settings& s,bool coordinates=true,bool articulationInputs=true)const
{
 composition::MaterialHash key;key.add(s.colours);key.add(static_cast<int>(s.profile));key.add(static_cast<int>(W().id));key.add(s.key);key.add(sceneTime.value);key.add(wendungTime.value);key.add(chordBase);
 key.add(s.meterNum);key.add(s.meterDen);key.add(s.seed);key.add(phraseOf(time));key.add(layerGroup);key.add(layerGroupEnd.value);key.add(leadEvent.ready?leadEvent.figure.id:0);key.add(outputSounding(OutMelody));
 auto real=[&](float v){uint32_t bits;std::memcpy(&bits,&v,sizeof(bits));key.add(bits);};if(coordinates){real(s.x);real(s.y);real(s.z);real(s.density);}
 const auto current=locate(time);key.add(current.chordIdx);key.add(chordFor(current,kFlaeche,s).type);
 for(int i=0;i<3;++i)if(articulationInputs&&s.articulations[i].automatic){key.add(0x41525400+i);key.add(s.articulations[i].preservesHeld);for(int note:s.articulations[i].keys)key.add(note);}
 for(int i=0;i<4;++i){const int l=kPiano+i,r=7+i;key.add(s.colourEnabled[i]);key.add(s.mute[l]);key.add(s.solo[l]);key.add(s.channel[OutPiano+i]);key.add(s.octave[l]);key.add(s.rangeOn[r]);key.add(s.rangeLo[r]);key.add(s.rangeHi[r]);if(coordinates)real(s.layerIntensity[l]);else key.add(s.layerIntensity[l]>0.f);}
 for(int l=0;l<kNumBaseLayers;++l){key.add(s.mute[l]);key.add(s.solo[l]);key.add(on[l]);}
 for(const auto& use:layerUses){key.add(use.source?use.source->id:0);key.add(use.origin.value);}
 key.add(s.padPattern);key.add(s.bassPattern);key.add(s.arpFigure);key.add(s.arpRate);for(bool b:s.follow)key.add(b);
 for(int i=0;i<W().n;++i){const auto& c=W().ch[i];key.add(c.root);key.add(c.type);key.add(c.bass);key.add(c.bars);key.add(c.barDivisor);}
 return key.value;
}
bool pianoRouteFits(const colours::PianoRoute& route,const colours::PianoCell& cell,const Pos& p,const Settings& s)
{
 if(route.profile!=static_cast<int>(s.profile)||route.family!=cell.family||(cell.family==2&&route.cellB!=(cell.name[6]=='b')))return false;
 if(route.harmony&&!colourHarmonyMatches(route.harmony,s))return false;
 if(route.source&&!colourSourceSelected(route.source,s))return false;
 if(cell.sources[0]&&route.source&&!colourSourceSelected(cell.sources[0],s,true))return false;
 const auto c=chordFor(p,kFlaeche,s);const auto& sh=kShapes[c.type];bool colour=false,add9=false;
 for(int n=0;n<sh.n;++n){const int iv=sh.iv[n]%12;colour|=iv==2||iv==10||iv==11;add9|=iv==2;}
 if((route.context==3&&!colour)||(route.context==5&&!add9))return false;
 if(route.context==4&&!colourHarmony(p.time,s).held)return false;
 if(route.context==6&&(!sequenceStrategy(s)||!figureEvent.ready||figureEvent.figure.count!=1))return false;
 // Answer-cell admission needs a real reserved answer, never a new periodic lead.
 if(route.context==7)return false; // P1 deferred: existing response owns exact motif identity, not this new neighbour cell.
 if(cell.family==8&&p.time!=wendungTime&&p.time!=p.phraseStartTime)return false;
 if((cell.replaces&3u)&&(s.padPattern!=PadAuto||!s.follow[kFlaeche]))return false;
 if((cell.replaces&16u)&&(s.arpFigure!=ArpAuto||s.arpRate!=RateAuto||!s.follow[kArp]))return false;
 return true;
}
colours::PianoPlan makePiano(const colours::PianoCell& cell,const Pos& p,const Settings& s)
{
 using musicaltime::Tick;colours::PianoPlan result;result.cell=&cell;
 result.origin=sceneTime;for(const auto& use:layerUses)if(use.source&&(use.source->id==cell.sources[0]||use.source->id==cell.sources[1]))result.origin=use.origin;
 if(!cell.cyclic)result.origin=p.time;
 const auto turn=cell.cyclic?floorDiv((p.time-result.origin).value,cell.period.value):0;
 result.begin=result.origin+cell.period*turn;result.end=result.begin+cell.period;
 result.bass=cell.bassMode==1&&s.bassPattern==BassAuto&&s.follow[kBass]&&(!independentPedal.contains(p.time)||!muteSoloOk(s,kBass));
 if(cell.bassMode==2)result.bass=!outputSounding(OutBassLong)&&!outputSounding(OutBassShort)&&s.bassPattern==BassAuto&&s.follow[kBass];
 for(int e=0;e<cell.count;++e){const auto& event=cell.attacks[e];
  if(event.hand&&cell.bassMode&&!result.bass)continue;
  const auto at=result.begin+event.at;int notes[6];const int n=colourPitches(event.pitch,at,s,notes);if(!n)return {};
  for(int j=0;j<n;++j){if(result.count==int(result.notes.size()))return {};const int pitch=notes[j];
   if(event.intent=='A'&&!(colourMask(locate(at),s)&composition::pitchBit(pitch)))return {};
   if(event.intent=='V')return {}; // Never authorize an unresolved non-chord tone.
   auto end=colourEnd(at,at+event.duration,pitch,s);if(end<=at)return {};
   result.notes[result.count++]={at,end,pitch,event.velocity,event.hand,false,event.intent};
  }
 }
 if(!result.count)return {};
 const auto cap=outputDescription(s,OutPiano).track.instrument;
 bool fit=false;for(int shift:{0,-12,12,-24,24}){bool fits=true;
  for(int n=0;n<result.count;++n){const auto& note=result.notes[n];const int pitch=note.pitch+shift+12*s.octave[kPiano];fits&=pitch>=cap.range.low&&pitch<=cap.range.high&&pitch>=0&&pitch<=127;
   int voices=0;unsigned keys[4]{};for(int j=0;j<result.count;++j)if(result.notes[j].at<=note.at&&result.notes[j].end>note.at){const int k=result.notes[j].pitch;if(k>=0&&k<128&&!(keys[k/32]&(1u<<(k%32)))){keys[k/32]|=1u<<(k%32);++voices;}}
   fits&=voices<=cap.polyphony;}
  if(fits){result.shift=shift;fit=true;break;}}
 if(!fit)return {};
 colours::assignPianoHands(result);
 // Simultaneous unisons are reconciled by noteOn. Later attacks inherit the
 // remaining hold, so the two hands cannot prematurely release the same key.
 if(!densitySpanAdmits(OutPiano,result.begin,result.end,s))return {};
 result.admitted=true;return result;
}
voiceleading::ChordVoicing colourHornPair(musicaltime::Tick at,const Settings& s)
{
 const auto c=chordFor(locate(at),kFlaeche,s);unsigned intervals=0;for(int n=0;n<kShapes[c.type].n;++n)intervals|=composition::pitchBit(kShapes[c.type].iv[n]);
 int third=-1,colour=-1;for(int iv:{4,3,2,5})if(intervals&(1u<<iv)){third=iv;break;}if(third<0)return {};
 for(int iv:{10,11,2,9,1,6,8,7})if(iv!=third&&(intervals&(1u<<iv))){colour=iv;break;}if(colour<0)return {};
 const auto cap=outputDescription(s,OutHorns).track.instrument;const int octave=12*s.octave[kHorns];
 const int lo=std::max(0,cap.range.low-octave),hi=std::min(127,cap.range.high-octave);
 voiceleading::ChordVoicing anchor,previous;anchor.n=2;
 for(int i=0;i<2;++i){const int pc=(s.key+c.root+(i?colour:third))%12;int chosen=-1,distance=10000;
  for(int pitch=lo;pitch<=hi;++pitch)if(pitch%12==pc&&std::abs(pitch-(i?64:58))<distance){chosen=pitch;distance=std::abs(pitch-(i?64:58));}
  if(chosen<0)return {};anchor.notes[i]=chosen;}
 for(int i=0;i<numActive&&previous.n<2;++i)if(active[i].out==OutHorns)previous.notes[previous.n++]=active[i].note-octave;
 auto result=voiceleading::lead(anchor,previous,lo,hi);voiceleading::sort(result);return result;
}
void prepareColours(musicaltime::Tick time,const Settings& s,int offset,EventList& out)
{
 if(!s.colours){if(pianoColour.cell||brassColour.score){pianoColour={};brassColour={};colourReplacement=0;colourBassOwned=false;colourPreparedKey=colourStructureKey=0;enterNow[kBass]=on[kBass];enterNow[kFlaeche]=on[kFlaeche];}return;}
 const auto p=locate(time);const auto structure=colourContextKey(time,s,false);
 const bool cycle=(pianoColour.cell&&pianoColour.cell->cyclic&&(time<pianoColour.begin||time>=pianoColour.end))||(brassColour.score&&brassColour.score->harmonicRelative&&time>=brassColour.origin+brassColour.score->period);
 if(structure==colourStructureKey&&!cycle&&!isChangePoint(p,s))return;
 const auto key=colourContextKey(time,s);const bool hasArticulation=s.articulations[0].automatic||s.articulations[1].automatic||s.articulations[2].automatic;const auto pianoKey=hasArticulation?colourContextKey(time,s,true,false):key;
 if(key==colourPreparedKey&&!cycle)return;
 colourStructureKey=structure;
 colourPreparedKey=key;const auto previous=pianoColour;const auto previousBrass=brassColour;const auto oldMask=colourReplacement;
 if(pianoColour.key==pianoKey&&!cycle){/* Brass-only configuration must not restart a piano cell. */}
 else if(on[kPiano]&&!sceneEnded){
  colours::PianoPlan selected;double best=1.e30;
  // Original instrumentation participates as an equal orchestration choice.
  const auto epoch=p.phrase-phraseOf(sceneTime);const auto content=developmentHarmonyContent(W(),s);
  const double original=-std::log(composition::MaterialExperience::unit(s.seed,content,epoch,9011u));best=s.solo[kPiano]?1.e30:original;
  for(const auto& cell:colours::pianoCells){if(interpretation.valid&&interpretation.piano&&interpretation.piano!=cell.id)continue;
   if(s.customField&&s.favorite.idea.piano&&s.favorite.idea.piano!=cell.id)continue;bool allowed=false;
   for(const auto& route:colours::pianoRoutes)if(pianoRouteFits(route,cell,p,s)){allowed=true;break;}if(!allowed)continue;
   auto plan=makePiano(cell,p,s);if(!plan.admitted)continue;
   const bool projection=cell.sources[0]&&colourSourceSelected(cell.sources[0],s,true);
   const float dx=s.x-cell.x,dy=layerY(s,kPiano)-cell.y;
   const double affinity=projection?1.:std::exp(-(.4*dx*dx+dy*dy)/.06);
   const double rank=-std::log(composition::MaterialExperience::unit(s.seed,content^uint64_t(cell.id),epoch,9012u))/std::max(.000001,affinity);
   if(rank<best||(interpretation.valid&&interpretation.piano==cell.id)||(s.customField&&s.favorite.idea.piano==cell.id)){best=rank;selected=plan;}}
  selected.key=pianoKey;
  pianoColour=selected;
 }else {pianoColour={};pianoColour.key=pianoKey;}
 // Brass frames are prepared from complete source harmony, exact component and
 // fixed-articulation contracts. Incomplete configured ensembles keep stock roles.
 brassColour={};bool brassSolo=false;for(int i=1;i<4;++i)brassSolo|=s.solo[kPiano+i]&&s.colourEnabled[i];double best=brassSolo?1.e30: -std::log(composition::MaterialExperience::unit(s.seed,static_cast<int>(W().id),p.phrase,9021u));
 for(const auto& score:colours::brassScores){if(interpretation.valid&&interpretation.brass&&interpretation.brass!=score.id)continue;if(s.customField&&s.favorite.idea.brass&&s.favorite.idea.brass!=score.id)continue;if(s.meterNum!=4||s.meterDen!=4)continue;if(score.profile!=static_cast<int>(s.profile)||(!score.harmonicRelative&&!colourHarmonyMatches(score.harmony,s)))continue;
  bool fit=true;for(int i=1;i<4;++i)if((score.required&(1u<<i))&&!s.colourEnabled[i])fit=false;
  bool audible=false;for(int i=1;i<4;++i)audible|=(score.required&(1u<<i))&&on[kPiano+i];if(!audible)continue;
  if(!fit||(score.replaces&3u)&&(s.padPattern!=PadAuto||!s.follow[kFlaeche])||(score.replaces&12u)&&(s.bassPattern!=BassAuto||!s.follow[kBass]||independentPedal.contains(time)))continue;
  if(score.once&&outputSounding(OutMelody))continue;
  if(score.leadCondition){const bool present=on[kMelodie]&&leadEvent.ready&&leadEvent.figure.id==std::abs(score.leadCondition)&&outputSounding(OutMelody);if((score.leadCondition>0)!=present)continue;}
  colours::BrassPlan plan;plan.score=&score;plan.origin=wendungTime;plan.tonic=s.key;
  for(int i=0;i<3;++i){const int r=kOutputRange[OutHorns+i];plan.articulationKeys[i]=s.articulations[i].keys;plan.articulationChecked[i]=s.articulations[i].automatic;plan.octave[i]=s.octave[kHorns+i];plan.rangeOn[i]=s.rangeOn[r];plan.rangeLow[i]=s.rangeLo[r];plan.rangeHigh[i]=s.rangeHi[r];}

  const auto* source=findHarmonyTemplate(W().id);if(!source)continue;
  musicaltime::Tick before{};for(int n=0;n<p.chordIdx;++n)before+=chordDuration(W().ch[n],musicaltime::fromGridStep(meter.len));plan.origin=p.chordStartTime-before;
  if(score.harmonicRelative){
   if(!levelOn(s,kFlaeche)||s.padPattern!=PadAuto||!s.follow[kFlaeche])continue;
   plan.origin=sceneTime+score.period*floorDiv((time-sceneTime).value,score.period.value);
   for(int n=0;n<score.count;++n){auto note=score.notes[n];const auto pair=colourHornPair(plan.origin+note.at,s);if(pair.n!=2){fit=false;break;}note.pitch=pair.notes[n%2]-s.key;plan.relative[n]=note;}
  }
  const auto* scoreNotes=score.harmonicRelative?plan.relative.data():score.notes;
  for(int o=OutHorns;o<=OutLowBrass&&fit;++o){bool used=false;for(int n=0;n<score.count;++n)used|=scoreNotes[n].output==o;if(!used)continue;
   const int articulationIndex=o-OutHorns;
   if(s.articulations[articulationIndex].automatic&&!s.articulations[articulationIndex].preservesHeld&&articulationStates[articulationIndex].enabled&&outputSounding(o)&&articulationStates[articulationIndex].sent!=articulation::Long){
    bool needsLong=false;for(int n=0;n<score.count;++n)needsLong|=scoreNotes[n].output==o&&scoreNotes[n].articulation==articulation::Long;
    if(needsLong){articulationStates[articulationIndex].status=articulation::heldConflict;fit=false;break;}}
   const auto cap=outputDescription(s,o).track.instrument;bool placed=false;if(score.peak[o-OutPiano]>cap.polyphony){fit=false;break;}
   for(int shift:{0,-12,12,-24,24}){bool valid=true;
    for(int n=0;n<score.count;++n){const auto& note=scoreNotes[n];if(note.output!=o)continue;const int physical=note.pitch+s.key+shift+12*s.octave[kOutputLayer[o]];
     valid&=physical>=cap.range.low&&physical<=cap.range.high&&physical>=0&&physical<=127&&note.duration<=cap.maxDuration;
     if(s.articulations[o-OutHorns].automatic)for(int key:s.articulations[o-OutHorns].keys)if(key>=0&&key==physical)valid=false;
     const auto at=plan.origin+note.at;const auto mask=colourMask(locate(at),s);
     if(note.intent=='A')valid&=bool(mask&composition::pitchBit(physical));
     else if(note.intent=='F'){const auto* binding=layerBinding(s);valid&=score.separatedComponents&&binding&&binding->upperRoot>=0&&!layerFused(*binding,s)&&bool(mask&composition::pitchBit(physical));}
     else valid&=note.target>=0&&std::abs(note.target-note.pitch)<=2&&bool(colourMask(locate(at+note.duration),s)&composition::pitchBit(note.target+s.key));

    }if(valid){plan.shift[o-OutPiano]=shift;placed=true;break;}}
   fit&=placed;
  }
  if(fit&&score.separatedComponents){int bottomHigh=-1000,upperLow=1000;
   for(int n=0;n<score.count;++n){const auto& note=scoreNotes[n];const int pitch=note.pitch+s.key+plan.shift[note.output-OutPiano]+12*s.octave[kOutputLayer[note.output]];
    if(note.output==OutLowBrass)bottomHigh=std::max(bottomHigh,pitch);if(note.output==OutTrumpets)upperLow=std::min(upperLow,pitch);}
   fit=upperLow>bottomHigh;
  }
  int densityCarrier=-1;for(int i=1;i<4;++i)if((score.required&(1u<<i))&&on[kPiano+i]){if(densityCarrier<0||s.layerIntensity[kPiano+i]>0.f)densityCarrier=OutPiano+i;}
  if(!fit||densityCarrier<0||!densitySpanAdmits(densityCarrier,plan.origin,plan.origin+score.period,s))continue;const auto epoch=p.phrase;const double rank=-std::log(composition::MaterialExperience::unit(s.seed,static_cast<int>(W().id)^score.id,epoch,9022u));
  if(rank<best||(interpretation.valid&&interpretation.brass==score.id)||(s.customField&&s.favorite.idea.brass==score.id)){best=rank;plan.admitted=true;brassColour=plan;}
 }
 if(colourBassOwned&&!pianoColour.bass){
  for(int i=0;i<numActive;){auto& a=active[i];if(a.out!=OutPiano){++i;continue;}musicaltime::Tick rightEnd{};bool left=false;
   for(int n=0;n<previous.count;++n){const auto& note=previous.notes[n];if(note.pitch+previous.shift+12*a.pedalOctave!=a.note||note.end<=time)continue;if(note.hand)left=true;else rightEnd=std::max(rightEnd,note.end);}
   if(left&&rightEnd<=time){removeActive(i,offset,out);continue;}if(left)limitClaim(a,rightEnd,execution::Timing::groove);++i;
  }
 }
 if(pianoColour.cell!=previous.cell||pianoColour.begin!=previous.begin||!pianoColour.bass)colourBassOwned=false;
 colourReplacement=0;
 if(pianoColour.cell&&pianoColour.cell==previous.cell)colourReplacement|=oldMask&pianoColour.cell->replaces;
 if(brassColour.score&&brassColour.score==previousBrass.score)for(int i=1;i<4;++i)if(on[kPiano+i])colourReplacement|=oldMask&brassColour.score->takeover[i];
 if(colourBassOwned)colourReplacement|=12u;
 if((oldMask&~colourReplacement)&12u)enterNow[kBass]=on[kBass];
 if((oldMask&~colourReplacement)&3u)enterNow[kFlaeche]=on[kFlaeche];
 // At a new context only explicitly still valid notes may finish their gates.
 for(int i=0;i<numActive;){const auto& a=active[i];if(a.out<OutPiano){++i;continue;}
  const bool legal=bool(colourMask(p,s)&composition::pitchBit(a.note));if(!legal){removeActive(i,offset,out);continue;}++i;
 }
 // Adopt only a currently sounding written gate or a due source attack; a newly
 // selected cell's leading rest never pre-emptively silences its old carrier.
 const auto savedTiming=currentTiming;currentTiming=execution::Timing::groove;
 if(execution::coincides(performed(time,currentTiming),currentPerformanceQuarter))renderColours(time,s,offset,out,previous.cell!=pianoColour.cell||previousBrass.score!=brassColour.score);
 currentTiming=savedTiming;
}
bool colourEntryBeforeLayers(musicaltime::Tick at)const
{
 if(!pianoColour.admitted)return false;
 const unsigned takeover=pianoColour.cell->replaces|(pianoColour.bass&&pianoColour.cell->bassMode?12u:0u);
 if(!(takeover&~colourReplacement))return false;
 const auto first=pianoColour.notes.begin(),last=first+pianoColour.count;
 const auto note=std::lower_bound(first,last,at,[](const auto& note,musicaltime::Tick time){return note.at<time;});
 return note!=last&&note->at==at;
}
musicaltime::Tick nextColourOnset(musicaltime::Tick at)const
{
 using musicaltime::Tick;Tick next{INT64_MAX};
 if(pianoColour.admitted){const auto first=pianoColour.notes.begin(),last=first+pianoColour.count;
  const auto found=std::lower_bound(first,last,at,[](const auto& note,Tick at){return note.at<at;});
  if(found!=last)next=found->at;if(pianoColour.cell->cyclic&&pianoColour.end>=at)next=std::min(next,pianoColour.end);}
 if(brassColour.admitted){const auto& score=*brassColour.score;const auto turn=std::max<int64_t>(0,floorDiv((at-brassColour.origin).value,score.period.value));
  if(!score.once||turn==0){const auto origin=brassColour.origin+score.period*turn;
   const auto* first=score.notes;const auto* last=first+score.count;const auto found=std::lower_bound(first,last,at-origin,[](const auto& note,Tick at){return note.at<at;});
   if(found!=last)next=std::min(next,origin+found->at);else if(!score.once)next=std::min(next,origin+score.period+first->at);}}
 return next;
}
bool colourSuppresses(int output)const
{
 if(colourEmission||output>=kNumBaseOutputs||!(colourReplacement&(1u<<output)))return false;
 return true;
}
void renderColours(musicaltime::Tick time,const Settings& s,int offset,EventList& out,bool reconstruct=false)
{
 if(!s.colours)return;const bool saved=colourEmission;colourEmission=true;
 // Resolve finite-polyphony handover at an actual written entry. Valid common
 // keys remain owned; only obsolete tails yield when the new complete voicing
 // would otherwise exceed this one instrument's capacity.
 for(int output=OutPiano;output<kNumOutputs;++output){std::array<bool,128> wanted{};bool due=false;
  if(output==OutPiano&&pianoColour.admitted)for(int n=0;n<pianoColour.count;++n){const auto& note=pianoColour.notes[n];due|=note.at==time||(reconstruct&&note.at<time&&note.end>time);if(note.at<=time&&note.end>time){const int pitch=note.pitch+pianoColour.shift+12*s.octave[kPiano];if(pitch>=0&&pitch<128)wanted[pitch]=true;}}
  if(output!=OutPiano&&brassColour.admitted){const auto& score=*brassColour.score;const auto turn=std::max<int64_t>(0,floorDiv((time-brassColour.origin).value,score.period.value));
   if(!score.once||turn==0)for(int n=0;n<score.count;++n){const auto& note=score.harmonicRelative?brassColour.relative[n]:score.notes[n];if(note.output!=output)continue;const auto at=brassColour.origin+score.period*turn+note.at;
    due|=at==time||(reconstruct&&at<time&&at+note.duration>time);if(at<=time&&at+note.duration>time){const int pitch=note.pitch+s.key+brassColour.shift[output-OutPiano]+12*s.octave[kOutputLayer[output]];if(pitch>=0&&pitch<128)wanted[pitch]=true;}}}
  if(!due)continue;auto occupied=wanted;int voices=0;for(int i=0;i<numActive;++i)if(active[i].out==output)occupied[active[i].note]=true;for(bool key:occupied)voices+=key;
  const int capacity=outputDescription(s,output).track.instrument.polyphony;
  for(int i=0;i<numActive&&voices>capacity;)if(active[i].out==output&&!wanted[active[i].note]){occupied[active[i].note]=false;removeActive(i,offset,out);--voices;}else ++i;
 }
 auto emit=[&](int output,int pitch,int velocity,musicaltime::Tick end,bool tied,int source,bool bass,int function=0){
  if(end<=time)return;
  if(on[kOutputLayer[output]])articulateAttack(output,function,s,offset,out);
  const auto admittedBefore=realization[output].admissions;const int transferBegin=out.size;
  const bool oldExtend=extendOnly;extendOnly|=tied;
  MaterialScope scope(*this,output,{{composition::MaterialKind::colour,static_cast<uint32_t>(source),colours::notationFingerprint^uint64_t(source)},pianoColour.admitted&&output==OutPiano?pianoColour.begin:brassColour.origin,W().id});
  int endVelocity=static_cast<int>(std::lround(velocity*(1.f+.5f*s.layerIntensity[kOutputLayer[output]])));
  const int oldDensity=densityEmissionOutput;densityEmissionOutput=output;
  const bool longExpression=(output==OutHorns||output==OutLowBrass)&&function==articulation::Long&&end-time>=musicaltime::quarter;
  noteOn(output,pitch,endVelocity,end,offset,out,false,false,longExpression);densityEmissionOutput=oldDensity;extendOnly=oldExtend;
  if(realization[output].admissions>admittedBefore){
   unsigned mask=output==OutPiano?pianoColour.cell->replaces:brassColour.score->takeover[output-OutPiano];
   if(output==OutPiano&&bass&&pianoColour.bass){colourBassOwned=true;mask|=12u;}
   colourReplacement|=mask;
   for(int i=0;i<numActive;)if(active[i].out<OutPiano&&(mask&(1u<<active[i].out))&&!active[i].pedalOwner)removeActive(i,offset,out);else ++i;
   for(int i=transferBegin;i<out.size;++i)if(!out.events[i].type&&!out.events[i].velocity){auto off=out.events[i];int j=i;
    while(j>transferBegin&&out.events[j-1].offset==off.offset&&out.events[j-1].velocity){out.events[j]=out.events[j-1];--j;}out.events[j]=off;}
  }
 };
 if(pianoColour.admitted)for(int n=0;n<pianoColour.count;++n){const auto& note=pianoColour.notes[n];if(note.at!=time&&!(reconstruct&&note.at<time&&note.end>time))continue;
  const auto h=colourHarmony(time,s);const bool tied=pianoColour.cell->family==3&&time==locate(time).chordStartTime&&(h.held&composition::pitchBit(note.pitch));
  emit(OutPiano,note.pitch+pianoColour.shift,note.velocity,note.end,tied,500000+pianoColour.cell->id,note.hand&&pianoColour.cell->bassMode);}
 if(brassColour.admitted){const auto& score=*brassColour.score;const auto turn=std::max<int64_t>(0,floorDiv((time-brassColour.origin).value,score.period.value));
  if(!score.once||turn==0)for(int n=0;n<score.count;++n){const auto& note=score.harmonicRelative?brassColour.relative[n]:score.notes[n];const auto at=brassColour.origin+score.period*turn+note.at,end=at+note.duration;
   if(at!=time&&!(reconstruct&&at<time&&end>time))continue;
   const int pitch=note.pitch+s.key+brassColour.shift[note.output-OutPiano];emit(note.output,pitch,note.velocity,colourEnd(at,end,pitch,s),note.tied,510000+score.id,false,note.articulation);}}
 colourEmission=saved;
}
