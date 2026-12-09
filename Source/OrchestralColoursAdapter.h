// Included inside Generator. Additional performers of the same harmonic thought.
// Tables are validated offline; all runtime storage, searches and ownership are bounded.
colours::PianoPlan pianoColour;
colours::BrassPlan brassColour;
bool colourEmission=false,colourBassOwned=false;
uint64_t colourPreparedKey=0;
unsigned colourReplacement=0;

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
 if(const auto* source=findHarmonyTemplate(W().id);source&&source->count>p.chordIdx){
  const auto& v=sourceVoicing(*source,p.chordIdx,c.type);h.count=v.count;
  for(int n=0;n<v.count;++n)h.upper[n]=60+s.key+v.notes[n];
  h.bass=60+s.key+v.bass;
  for(int n=0;n<v.heldCount;++n)h.held|=composition::pitchBit(s.key+v.held[n]);
 }
 if(!h.count){prepareVoicingPlan(p,s);const auto& v=harmonicPlan.slots[p.chordIdx*2];
  h.count=v.pad.n;for(int n=0;n<h.count;++n)h.upper[n]=v.pad.notes[n];h.bass=v.bass;}
 if(const auto* b=layerBinding(s))h.bass=s.key+layerBass(*b,p.chordIdx);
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
bool colourSourceSelected(int id)const
{if(!id)return true;for(const auto& use:layerUses)if(use.source&&(use.source->id==id||composition::layerSourceFamily(*use.source)==id))return true;return false;}
uint64_t colourContextKey(musicaltime::Tick time,const Settings& s)const
{
 composition::MaterialHash key;key.add(s.colours);key.add(static_cast<int>(s.profile));key.add(static_cast<int>(W().id));key.add(s.key);key.add(sceneTime.value);key.add(wendungTime.value);key.add(chordBase);
 key.add(s.meterNum);key.add(s.meterDen);key.add(s.seed);key.add(phraseOf(time));
 auto real=[&](float v){uint32_t bits;std::memcpy(&bits,&v,sizeof(bits));key.add(bits);};real(s.x);real(s.y);real(s.z);real(s.density);
 for(int i=0;i<4;++i){const int l=kPiano+i,r=7+i;key.add(s.colourEnabled[i]);key.add(s.mute[l]);key.add(s.solo[l]);key.add(s.channel[OutPiano+i]);key.add(s.octave[l]);key.add(s.rangeOn[r]);key.add(s.rangeLo[r]);key.add(s.rangeHi[r]);real(s.layerIntensity[l]);}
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
 if(route.source&&!colourSourceSelected(route.source))return false;
 if(cell.twin!=(cell.sources[0]>=121500&&s.z>=.425f))return false;
 if(cell.family==2&&cell.name[6]=='a'&&cell.twin!=(s.z>=.425f))return false;
 if(cell.family==4&&cell.twin!=(s.z>=.425f))return false;
 if(cell.sources[0]&&route.source&&!colourSourceSelected(cell.sources[0]))return false;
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
 result.bass=cell.bassMode==1&&s.bassPattern==BassAuto&&s.follow[kBass]&&!independentPedal.contains(p.time);
 if(cell.bassMode==2)result.bass=!on[kBass]&&s.bassPattern==BassAuto&&s.follow[kBass];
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
 // Simultaneous unisons are reconciled by noteOn. Later attacks inherit the
 // remaining hold, so the two hands cannot prematurely release the same key.
 if(!densitySpanAdmits(OutPiano,result.begin,result.end,s))return {};
 result.admitted=true;return result;
}
void prepareColours(musicaltime::Tick time,const Settings& s,int offset,EventList& out)
{
 if(!s.colours){if(pianoColour.cell||brassColour.score){pianoColour={};brassColour={};colourReplacement=0;colourBassOwned=false;colourPreparedKey=0;enterNow[kBass]=on[kBass];enterNow[kFlaeche]=on[kFlaeche];}return;}
 const auto p=locate(time);const auto key=colourContextKey(time,s);
 const bool cycle=pianoColour.cell&&pianoColour.cell->cyclic&&(time<pianoColour.begin||time>=pianoColour.end);
 if(key==colourPreparedKey&&!cycle)return;
 colourPreparedKey=key;const auto previous=pianoColour;const auto previousBrass=brassColour;const auto oldMask=colourReplacement;
 if(on[kPiano]&&!sceneEnded){
  colours::PianoPlan selected;double best=1.e30;
  // Original instrumentation participates as an equal orchestration choice.
  const auto epoch=p.phrase-phraseOf(sceneTime);const auto content=developmentHarmonyContent(W(),s);
  const double original=-std::log(composition::MaterialExperience::unit(s.seed,content,epoch,9011u));best=original;
  for(const auto& cell:colours::pianoCells){bool allowed=false;
   for(const auto& route:colours::pianoRoutes)if(pianoRouteFits(route,cell,p,s)){allowed=true;break;}if(!allowed)continue;
   auto plan=makePiano(cell,p,s);if(!plan.admitted)continue;
   const double rank=-std::log(composition::MaterialExperience::unit(s.seed,content^uint64_t(cell.id),epoch,9012u));
   if(rank<best){best=rank;selected=plan;}}
  if(cycle&&previous.cell&&selected.cell==previous.cell)selected.key=key;
  pianoColour=selected;
 }else pianoColour={};
 // Brass frames are prepared from complete source harmony, exact component and
 // fixed-articulation contracts. Incomplete configured ensembles keep stock roles.
 brassColour={};double best= -std::log(composition::MaterialExperience::unit(s.seed,static_cast<int>(W().id),p.phrase,9021u));
 for(const auto& score:colours::brassScores){if(s.meterNum!=4||s.meterDen!=4)continue;if(score.profile!=static_cast<int>(s.profile)||!colourHarmonyMatches(score.harmony,s))continue;
  bool fit=true;for(int i=1;i<4;++i)if((score.required&(1u<<i))&&!on[kPiano+i])fit=false;
  if(!fit||(score.replaces&3u)&&(s.padPattern!=PadAuto||!s.follow[kFlaeche])||(score.replaces&12u)&&(s.bassPattern!=BassAuto||!s.follow[kBass]||independentPedal.contains(time)))continue;
  if(score.once&&outputSounding(OutMelody))continue;
  const bool reduced=std::string_view(score.form)=="ausgeduennt";
  if(std::string_view(score.name)=="OC-B08"&&reduced!=(leadEvent.ready&&leadEvent.figure.id==95017))continue;
  colours::BrassPlan plan;plan.score=&score;plan.origin=wendungTime;
  const auto* source=findHarmonyTemplate(W().id);if(!source)continue;
  musicaltime::Tick before{};for(int n=0;n<p.chordIdx;++n)before+=chordDuration(W().ch[n],musicaltime::fromGridStep(meter.len));plan.origin=p.chordStartTime-before;
  for(int o=OutHorns;o<=OutLowBrass&&fit;++o){bool used=false;for(int n=0;n<score.count;++n)used|=score.notes[n].output==o;if(!used)continue;
   const auto cap=outputDescription(s,o).track.instrument;bool placed=false;
   for(int shift:{0,-12,12,-24,24}){bool valid=true;
    for(int n=0;n<score.count;++n){const auto& note=score.notes[n];if(note.output!=o)continue;const int physical=note.pitch+s.key+shift+12*s.octave[kOutputLayer[o]];
     valid&=physical>=cap.range.low&&physical<=cap.range.high&&physical>=0&&physical<=127&&note.duration<=cap.maxDuration;
     const auto at=plan.origin+note.at;const auto mask=colourMask(locate(at),s);
     if(note.intent=='A')valid&=bool(mask&composition::pitchBit(physical));
     else valid&=note.target>=0&&std::abs(note.target-note.pitch)<=2&&bool(colourMask(locate(at+note.duration),s)&composition::pitchBit(note.target+s.key));
     int voices=0;for(int j=0;j<score.count;++j){const auto& other=score.notes[j];voices+=other.output==o&&other.at<=note.at&&other.at+other.duration>note.at;}valid&=voices<=cap.polyphony;
    }if(valid){plan.shift[o-OutPiano]=shift;placed=true;break;}}
   fit&=placed;
  }
  if(!fit||!densitySpanAdmits(OutHorns,plan.origin,plan.origin+score.period,s))continue;const auto epoch=p.phrase;const double rank=-std::log(composition::MaterialExperience::unit(s.seed,static_cast<int>(W().id)^score.id,epoch,9022u));
  if(rank<best){best=rank;plan.admitted=true;brassColour=plan;}
 }
 if(pianoColour.cell!=previous.cell||pianoColour.begin!=previous.begin)colourBassOwned=false;
 colourReplacement=0;
 if(pianoColour.cell&&pianoColour.cell==previous.cell)colourReplacement|=oldMask&pianoColour.cell->replaces;
 if(brassColour.score&&brassColour.score==previousBrass.score)colourReplacement|=oldMask&brassColour.score->replaces;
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
musicaltime::Tick nextColourOnset(musicaltime::Tick at)const
{
 using musicaltime::Tick;Tick next{INT64_MAX};
 if(pianoColour.admitted)for(int n=0;n<pianoColour.count;++n)if(pianoColour.notes[n].at>=at)next=std::min(next,pianoColour.notes[n].at);
 if(pianoColour.admitted&&pianoColour.cell->cyclic&&pianoColour.end>=at)next=std::min(next,pianoColour.end);
 if(brassColour.admitted){const auto& score=*brassColour.score;const auto turn=std::max<int64_t>(0,floorDiv((at-brassColour.origin).value,score.period.value));
  if(!score.once||turn==0)for(int n=0;n<score.count;++n){auto time=brassColour.origin+score.period*turn+score.notes[n].at;if(time<at&&!score.once)time+=score.period;if(time>=at)next=std::min(next,time);}}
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
 auto emit=[&](int output,int pitch,int velocity,musicaltime::Tick end,bool tied,int source,bool bass){
  if(end<=time)return;
  const auto admittedBefore=realization[output].admissions;const int transferBegin=out.size;
  const bool oldExtend=extendOnly;extendOnly|=tied;
  MaterialScope scope(*this,output,{{composition::MaterialKind::colour,static_cast<uint32_t>(source),0},pianoColour.admitted&&output==OutPiano?pianoColour.begin:brassColour.origin,W().id});
  int endVelocity=static_cast<int>(std::lround(velocity*(1.f+.5f*s.layerIntensity[kOutputLayer[output]])));
  const int oldDensity=densityEmissionOutput;densityEmissionOutput=output;
  noteOn(output,pitch,endVelocity,end,offset,out);densityEmissionOutput=oldDensity;extendOnly=oldExtend;
  if(realization[output].admissions>admittedBefore){
   unsigned mask=output==OutPiano?pianoColour.cell->replaces:brassColour.score->replaces;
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
  if(!score.once||turn==0)for(int n=0;n<score.count;++n){const auto& note=score.notes[n];const auto at=brassColour.origin+score.period*turn+note.at,end=at+note.duration;
   if(at!=time&&!(reconstruct&&at<time&&end>time))continue;
   const int pitch=note.pitch+s.key+brassColour.shift[note.output-OutPiano];emit(note.output,pitch,note.velocity,colourEnd(at,end,pitch,s),note.tied,510000+score.id,false);}}
 colourEmission=saved;
}
