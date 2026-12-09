// Message-thread bridge operations. The only audio-side method publishes values.
namespace {
juce::var liveObject(std::initializer_list<std::pair<juce::Identifier,juce::var>> values){auto* o=new juce::DynamicObject;for(const auto& v:values)o->setProperty(v.first,v.second);return o;}
bool liveNumber(const juce::var& v){return (v.isInt()||v.isInt64()||v.isDouble())&&std::isfinite(static_cast<double>(v));}
juce::String liveSetError(const juce::var& values){
 auto* object=values.getDynamicObject();if(!object||object->getProperties().size()==0)return "invalid_values";
 for(const auto& value:object->getProperties()){
  const auto key=value.name.toString();const auto& v=value.value;
  if(key=="harmonyLock"){if(!v.isBool())return "invalid_harmony_lock";}
  else if(key=="style"){if(!(v.isInt()||v.isInt64())||juce::int64(v)<0||juce::int64(v)>=stromscore::composition::styleChoiceCount)return "invalid_style";}
  else if(key=="x"||key=="y"||key=="z"||key=="density"||key=="customUnrest"){if(!liveNumber(v)||double(v)<0||double(v)>1)return "invalid_unit_value";}
  else return "unknown_parameter";
 }
 return {};
}
juce::var liveMaterial(stromscore::composition::MaterialReference m){return liveObject({{"kind",int(m.kind)},{"id",int(m.id)},{"content",stromscore::customstyle::hex(m.content)}});}
juce::var liveInterpretation(const stromscore::composition::Interpretation& i){
 if(!i.valid)return {};
 return liveObject({{"sourceStyle",int(i.profile)},{"harmonyId",int(i.harmony)},{"pad",i.pad},{"bass",i.bass},{"arp",i.arp},{"group",i.group},{"piano",i.piano},{"brass",i.brass}});
}
}
void StromscoreProcessor::setLiveEnabled(bool enabled,const juce::File& directory){
 jassert(juce::MessageManager::existsAndIsCurrentThread());
 if(enabled==liveEnabled())return;
 if(!enabled){liveCapture.store(false);liveBridge.reset();return;}
 liveGeometryRevision=UINT64_MAX;liveGeometryField=-1;
 liveBridge=std::make_unique<stromscore::live::Bridge>(directory);
 liveGeneration.fetch_add(1);liveCapture.store(true);liveBridge->setState(juce::JSON::toString(liveState(),true));
 liveBridge->start();
}
juce::String StromscoreProcessor::liveConnectionInfo()const{return liveBridge?liveBridge->id()+"\n"+liveBridge->status()+"\n"+liveBridge->descriptor().getFullPathName():"STROMSCHLAG LIVE ist deaktiviert";}
juce::File StromscoreProcessor::liveDescriptor()const{return liveBridge?liveBridge->descriptor():juce::File{};}
void StromscoreProcessor::publishLive(const stromscore::Generator& g,const stromscore::Settings& s,bool preview,int field,uint64_t pointer,uint64_t fieldRevision){
 auto next=g.liveObservation();next.preview=preview;next.key=s.key;next.z=s.z;next.density=s.density;
 next.requestedField=field;next.fieldRevision=fieldRevision;next.sequence=++liveSequence;next.generation=liveGeneration.load();
 next.performedField=liveAudio.performedField;next.performedFieldRevision=liveAudio.performedFieldRevision;
 if(!next.customIdentity){next.performedField=-1;next.performedFieldRevision=0;}
 else if(next.customIdentity==pointer&&(!s.harmonyLock||next.customIdentity!=liveAudio.customIdentity||next.performedField<0)){
  next.performedField=field;next.performedFieldRevision=next.fieldRevision;
 }
 liveAudio=next;liveView.publish(next);
}
juce::String StromscoreProcessor::applyLiveCommand(const juce::var& m){
 const auto op=m["op"].toString();
 if(op=="set"){
  const auto values=m["values"];const auto error=liveSetError(values);if(error.isNotEmpty())return error;
  bool position=false;for(auto key:{"x","y"})if(values.hasProperty(key))position|=std::abs(double(values[key])-double(axisLive[key[0]=='x'?0:1].load()))>1.e-7;
  if(position)beginManualPosition();
  const std::pair<const char*,const char*> ids[]={{"style","komponist"},{"x","faerbung"},{"y","intensitaet"},{"z","unruhe"},{"density","dichte"},{"customUnrest","customUnruhe"},{"harmonyLock","harmonyLock"}};
  for(const auto& id:ids)if(values.hasProperty(id.first)){
   auto* parameter=apvts.getParameter(id.second);const auto value=parameter->convertTo0to1(static_cast<float>(static_cast<double>(values[id.first])));
   if(std::abs(value-parameter->getValue())>1.e-7f){parameter->beginChangeGesture();parameter->setValueNotifyingHost(value);parameter->endChangeGesture();}
  }
  return {};
 }
 if(op=="selectField"){
  const auto i=m["index"],version=m["libraryRevision"];
  if(!(i.isInt()||i.isInt64())||!(version.isInt()||version.isInt64()))return "invalid_field_reference";
  uint64_t revision=0;auto library=customLibrary(&revision);
  if(static_cast<juce::int64>(version)!=static_cast<juce::int64>(revision))return "stale_library";if(juce::int64(i)<0||juce::int64(i)>=static_cast<juce::int64>(library.fields.size()))return "unknown_field";
  if(library.active==int(i))return {};
  library.active=int(i);juce::String error;return replaceCustomLibrary(std::move(library),error,revision)?juce::String{}:"field_busy_or_stale";
 }
 if(op=="alternative"||op=="back"){requestInterpretation(op=="back");return {};}
 if(op=="snapshot")return {};
 return "unknown_command";
}
void StromscoreProcessor::serviceLive(){
 if(!liveBridge)return;
 const auto commands=liveBridge->takeCommands();size_t i=0;bool action=false;
 while(i<commands.size()){
  const auto& c=commands[i];
  if(!liveBridge->current(c)){liveBridge->reply(c,"expired","expired_or_disconnected");++i;continue;}
  if(c.message["op"].toString()=="set"){
   juce::DynamicObject::Ptr merged=new juce::DynamicObject;std::vector<size_t> accepted;
   while(i<commands.size()&&commands[i].message["op"].toString()=="set"){
    const auto& next=commands[i];const auto error=liveSetError(next.message["values"]);
    if(!liveBridge->current(next))liveBridge->reply(next,"expired","expired_or_disconnected");
    else if(error.isNotEmpty())liveBridge->reply(next,"rejected",error);
    else{for(const auto& v:next.message["values"].getDynamicObject()->getProperties())merged->setProperty(v.name,v.value);accepted.push_back(i);}
    ++i;
   }
   if(!accepted.empty()){
    // Last value per parameter, one APVTS gesture per 50 ms service batch.
    const auto& last=commands[accepted.back()];
    if(liveBridge->current(last)){
     const auto error=applyLiveCommand(liveObject({{"op","set"},{"values",merged.get()}}));
     for(auto index:accepted)liveBridge->reply(commands[index],error.isEmpty()?"accepted":"rejected",error);
    }
   }
  }else{
   const bool trigger=c.message["op"].toString()=="alternative"||c.message["op"].toString()=="back";
   const auto error=trigger&&action?juce::String("action_busy"):applyLiveCommand(c.message);
   if(trigger&&error.isEmpty())action=true;
   liveBridge->reply(c,error.isEmpty()?"accepted":"rejected",error);++i;
  }
 }
 liveBridge->setState(juce::JSON::toString(liveState(),true));
}
juce::var StromscoreProcessor::liveState(){
 jassert(juce::MessageManager::existsAndIsCurrentThread());
 stromscore::live::Observation observed;liveView.read(observed);if(observed.generation!=liveGeneration.load())observed={};
 const auto settings=currentSettings();const int style=juce::roundToInt(pProfile->load());
 const auto controls=liveObject({{"x",settings.x},{"y",settings.y},{"z",settings.z},{"customUnrest",settings.customUnrest},{"density",settings.density},{"style",style},{"harmonyLock",settings.harmonyLock}});
 uint64_t revision=0;const auto library=customLibrary(&revision);
 if(liveGeometryRevision!=revision||liveGeometryField!=library.active){liveGeometry=juce::JSON::parse(customFieldDescription(library));liveGeometryRevision=revision;liveGeometryField=library.active;}
 auto* geometry=liveGeometry.getDynamicObject();auto field=geometry?juce::var(geometry->clone().release()):juce::var{};
 uint64_t requestedIdentity=0;
 if(style==stromscore::composition::customStyleIndex){
  if(settings.harmonyLock&&observed.customIdentity)requestedIdentity=observed.customIdentity;
  else{const bool drive=settings.drive&&observed.playing;const auto& active=library.fields[library.active];
   const int point=stromscore::customstyle::nearest(active,drive?observed.x:settings.x,drive?observed.y:settings.y);
   if(point>=0)requestedIdentity=active.points[point].material.id;}
 }
 juce::Array<juce::var> styles;const auto names=profileNames();for(int index=0;index<names.size();++index)styles.add(liveObject({{"id",index},{"name",names[index]}}));
 juce::Array<juce::var> fields;for(int f=0;f<int(library.fields.size());++f)fields.add(liveObject({{"index",f},{"name",library.fields[f].name}}));
 const auto roleNames=outputNames();
 juce::Array<juce::var> roles;const char* codes[]={"LF","KF","LB","KB","AR","TU","ST","GS","HM"};
 for(int o=0;o<9;++o){const auto& r=observed.roles[o];roles.add(liveObject({{"output",codes[o]},{"name",roleNames[o]},{"channel",settings.channel[o]},{"activeChannelMask",int(r.channels)},{"claims",r.claims},{"active",r.claims>0},{"attacks",juce::int64(r.attacks)},{"lastAttackTick",juce::int64(r.lastAttack.value)},{"planned",liveMaterial(r.planned)},{"heard",liveMaterial(r.heard)}}));}
 juce::Array<juce::var> colourRoles;const char* colourCodes[]={"PIANO","HORNS","TRUMPETS","LOW_BRASS"};
 for(int i=0;i<4;++i){const int o=stromscore::OutPiano+i;const auto& r=observed.roles[o];colourRoles.add(liveObject({{"output",colourCodes[i]},{"name",roleNames[o]},{"channel",settings.channel[o]},{"articulationStatus",i?observed.articulationStatus[i-1]:0},{"articulationFunction",i?observed.articulationFunction[i-1]:-1},{"enabled",settings.colours&&settings.colourEnabled[i]},{"active",r.claims>0},{"claims",r.claims},{"attacks",juce::int64(r.attacks)},{"planned",liveMaterial(r.planned)},{"heard",liveMaterial(r.heard)}}));}
 if(auto* f=field.getDynamicObject()){
  f->setProperty("index",library.active);f->setProperty("revision",juce::int64(revision));
  f->setProperty("activeIdentity",stromscore::customstyle::hex(observed.customIdentity));f->setProperty("targetIdentity",stromscore::customstyle::hex(requestedIdentity));
  f->setProperty("playing",observed.playing);f->setProperty("x",settings.x);f->setProperty("y",settings.y);f->setProperty("z",settings.z);f->setProperty("density",settings.density);f->setProperty("harmonyLock",settings.harmonyLock);f->setProperty("roles",roles);f->setProperty("colours",colourRoles);
 }
 // A field index is meaningful only in its observed library revision.
 // Retain a proven historical description while held; never infer provenance
 // merely because another field happens to contain the same favorite.
 if(observed.customIdentity&&observed.performedFieldRevision==revision&&observed.performedField>=0&&observed.performedField<int(library.fields.size())){
  const auto& source=library.fields[observed.performedField];bool contains=false;
  juce::Array<juce::var> points;
  for(const auto& point:source.points){contains|=point.material.id==observed.customIdentity;points.add(liveObject({{"name",point.name},{"identity",stromscore::customstyle::hex(point.material.id)}}));}
  if(contains){livePerformedIndex=observed.performedField;livePerformedRevision=revision;
   livePerformedField=liveObject({{"index",observed.performedField},{"name",source.name},{"selectionRevision",juce::int64(revision)},{"points",points}});}
 }
 juce::var actualField;
 if(observed.customIdentity&&livePerformedIndex==observed.performedField&&livePerformedRevision==observed.performedFieldRevision)actualField=livePerformedField;
 juce::String chordName;
 if(observed.harmonicValid&&observed.chord>=0&&observed.type>=0&&observed.type<stromscore::kNumChordTypes)
  chordName=keyNames()[(observed.key+observed.root+12)%12]+juce::String(stromscore::kShapes[observed.type].suffix);
 juce::String harmonyName;
 if(observed.harmonicValid){if(const auto* source=stromscore::findHarmonyTemplate(static_cast<stromscore::WendungId>(observed.harmony)))harmonyName=juce::String::fromUTF8(source->name);else if(observed.harmony==int(stromscore::WendungId::custom))harmonyName="Eigene Akkordfolge";}
 juce::String performedLabel=harmonyName;
 if(auto* f=actualField.getDynamicObject())if(const auto* points=f->getProperty("points").getArray()){
  juce::String label;int matches=0;for(const auto& point:*points)if(point["identity"].toString()==stromscore::customstyle::hex(observed.customIdentity)){label=point["name"].toString();++matches;}
  if(matches==1)performedLabel=label; // Identical aliases do not prove a unique point name.
 }
 const char* statuses[]={"ready","searching","waiting","applied","unavailable","back_unavailable","cancelled","stopped","expired"};
 const int status=juce::jlimit(0,8,alternativeStatus.load());
 return liveObject({{"stateRevision",juce::int64(++liveStateRevision)},{"styles",styles},{"version",PLUGIN_VERSION_TEXT},{"enabled",liveEnabled()},{"simulated",false},{"parameters",controls},{"capabilities",liveObject({{"customUnrest",true}})},
  {"library",liveObject({{"revision",juce::int64(revision)},{"activeIndex",library.active},{"fields",fields}})},
  {"customField",field},{"performedCustomField",actualField},
  {"requested",liveObject({{"style",style},{"customIdentity",stromscore::customstyle::hex(requestedIdentity)},{"resolved",observed.requested.valid||(style==stromscore::composition::customStyleIndex&&requestedIdentity!=0)},{"interpretation",liveInterpretation(observed.requested)}})},
  {"performed",liveObject({{"observed",observed.observed},{"sequence",juce::int64(observed.sequence)},{"atTick",juce::int64(observed.at.value)},{"sourceStyle",observed.style},{"label",performedLabel},{"customIdentity",stromscore::customstyle::hex(observed.customIdentity)},{"x",observed.x},{"y",observed.y},{"z",observed.z},{"density",observed.density},{"key",observed.key},{"harmonyLocked",observed.locked},{"interpretation",liveInterpretation(observed.adopted)}})},
  {"transition",liveObject({{"customPending",observed.customPending},{"customAtTick",juce::int64(observed.customAt.value)},{"alternativePending",observed.alternativePending},{"alternativeAtTick",juce::int64(observed.alternativeAt.value)}})},
  {"harmony",liveObject({{"valid",observed.harmonicValid&&observed.chord>=0},{"templateId",observed.harmony},{"templateName",harmonyName},{"chordIndex",observed.chord},{"rootRelative",observed.root},{"type",observed.type},{"name",chordName},{"key",observed.key}})},
  {"roles",roles},{"colours",colourRoles},{"alternative",liveObject({{"status",statuses[status]},{"history",alternativeHistory.load()},{"backAvailable",alternativeHistory.load()>0}})},
  {"transport",liveObject({{"observed",observed.observed},{"playing",observed.playing},{"hostPlaying",observed.playing&&!observed.preview},{"preview",observed.preview},{"bypassed",observed.bypassed}})}});
}
