// Non-audio document/UI operations except the explicitly bounded observation.
void StromscoreProcessor::observeCustom(const stromscore::Generator& g,const stromscore::Settings& s)
{
    const auto used=g.customMaterialInUse();if(used.id!=playedCustomSerial){customPlayedView.publish(used);playedCustomSerial=used.id;}
    if(used.valid()){const auto claims=g.customRoleClaims();for(int i=0;i<stromscore::kNumOutputs;++i)customRoleActivity[i].store(claims[i],std::memory_order_relaxed);}
    const auto serial=g.customObservationSerial();if(serial==heardSerial)return;heardSerial=serial;
    const auto material=g.captureCustomIdentity(s);if(!material.valid())return;
    heardHistory.add(material);heardView.publish(heardHistory);
}
stromscore::composition::CustomHistory StromscoreProcessor::recentIdeas()const
{stromscore::composition::CustomHistory result;heardView.read(result);return result;}
stromscore::customstyle::Library StromscoreProcessor::customLibrary(uint64_t* revision)const
{return customStore.copy(revision);}
bool StromscoreProcessor::replaceCustomLibrary(stromscore::customstyle::Library library,juce::String& error,std::optional<uint64_t> expectedRevision)
{
    // Validate off-thread through exactly the same persistent path as import.
    stromscore::customstyle::Library checked;
    if(!stromscore::customstyle::libraryFromState(stromscore::customstyle::libraryState(library),checked,error))return false;
    if(!customStore.replace(std::move(checked),expectedRevision)){error="Feld wird gerade gelesen. Bitte erneut versuchen.";return false;}
    customStateUnavailable.store(false,std::memory_order_release);
    {const juce::ScopedLock lock(customErrorLock);customErrorText.clear();}
    customRevision.fetch_add(1,std::memory_order_release);updateHostDisplay(juce::AudioProcessorListener::ChangeDetails{}.withNonParameterStateChanged(true));return true;
}
bool StromscoreProcessor::rememberCurrent(int recentIndex)
{
    const auto recent=recentIdeas();if(recentIndex<0||recentIndex>=recent.count)return false;
    return rememberMaterial(recent.ideas[recentIndex]);
}
bool StromscoreProcessor::rememberMaterial(const stromscore::composition::CustomIdentity& material)
{
    auto library=customLibrary();
    auto select=[&]{builderRememberedId=material.id;++builderRememberRevision;return true;};
    for(const auto& f:library.favorites)if(f.material.id==material.id)return select();
    library.favorites.push_back({stromscore::customstyle::materialName(material),material});juce::String error;
    if(replaceCustomLibrary(std::move(library),error))return select();
    {const juce::ScopedLock lock(customErrorLock);customErrorText=error;}return false;
}
bool StromscoreProcessor::saveCustomField(const juce::File& file,juce::String& error)const
{
    auto library=customLibrary();const auto active=library.fields[library.active];library.fields={active};library.active=0;
    // A field is self-contained. Unused personal favorites are not exported.
    library.favorites.clear();for(const auto& p:active.points)library.favorites.push_back({p.name,p.material});
    const auto xml=stromscore::customstyle::libraryState(library).createXml();
    if(!xml||!file.replaceWithText(xml->toString())){error="Custom-Feld konnte nicht gespeichert werden";return false;}return true;
}
bool StromscoreProcessor::loadCustomField(const juce::File& file,juce::String& error)
{
    const auto xml=juce::XmlDocument::parse(file);if(!xml){error="Keine lesbare Custom-Felddatei";return false;}
    stromscore::customstyle::Library imported;if(!stromscore::customstyle::libraryFromState(juce::ValueTree::fromXml(*xml),imported,error))return false;
    auto library=customLibrary();for(auto& f:imported.favorites){bool exists=false;for(const auto& old:library.favorites)exists|=old.material.id==f.material.id;if(!exists)library.favorites.push_back(std::move(f));}
    library.active=static_cast<int>(library.fields.size());for(auto& f:imported.fields)library.fields.push_back(std::move(f));
    return replaceCustomLibrary(std::move(library),error);
}
juce::String StromscoreProcessor::customFieldDescription()const{return customFieldDescription(customLibrary());}
juce::String StromscoreProcessor::customFieldDescription(const stromscore::customstyle::Library& library)const
{
    using namespace stromscore::customstyle;
    const auto& field=library.fields[library.active];
    juce::DynamicObject::Ptr root=new juce::DynamicObject;root->setProperty("schema","stromscore.custom-field.live/1");root->setProperty("name",field.name);
    juce::Array<juce::var> points;
    for(int i=0;i<static_cast<int>(field.points.size());++i){const auto& p=field.points[i];juce::DynamicObject::Ptr point=new juce::DynamicObject;
        point->setProperty("name",p.name);point->setProperty("identity",hex(p.material.id));point->setProperty("x",p.x);point->setProperty("y",p.y);
        juce::Array<juce::var> polygon;for(auto v:region(field,i)){juce::Array<juce::var> xy;xy.add(v.x);xy.add(v.y);polygon.add(xy);}point->setProperty("region",polygon);points.add(point.get());}
    root->setProperty("points",points);root->setProperty("selection","nearest-point; ties: field order; adoption: complete cell at nominal bar");
    root->setProperty("activeIdentity",hex(customInUse.load()));root->setProperty("targetIdentity",hex(currentSettings().favorite.id));root->setProperty("playing",hostPlaying.load()||(pPreview->load()>=.5f&&sceneBar.load()>=0));root->setProperty("x",axisLive[0].load());root->setProperty("y",axisLive[1].load());root->setProperty("z",axisLive[2].load());
    root->setProperty("density",pDensity->load());root->setProperty("harmonyLock",pHarmonyLock->load()>=.5f);
    juce::Array<juce::var> roles;const char* codes[]={"LF","KF","LB","KB","AR","TU","ST","GS","HM"};for(int i=0;i<9;++i){juce::DynamicObject::Ptr role=new juce::DynamicObject;role->setProperty("output",codes[i]);role->setProperty("claims",hostPlaying.load()||pPreview->load()>=.5f?customRoleActivity[i].load():0);roles.add(role.get());}root->setProperty("roles",roles);
    return juce::JSON::toString(root.get(),true);
}
