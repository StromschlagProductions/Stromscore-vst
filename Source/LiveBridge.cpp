#if defined(_WIN32)
 #include <winsock2.h>
#else
 #include <fcntl.h>
 #include <sys/stat.h>
 #include <cerrno>
#endif
#include "LiveBridge.h"
namespace stromscore::live {
namespace {
bool nonblocking(juce::StreamingSocket& socket){
 #if JUCE_WINDOWS
 u_long value=1;return ioctlsocket(static_cast<SOCKET>(socket.getRawSocketHandle()),FIONBIO,&value)==0;
 #else
 const int handle=socket.getRawSocketHandle(),flags=fcntl(handle,F_GETFL,0);
 return flags>=0&&fcntl(handle,F_SETFL,flags|O_NONBLOCK)==0;
 #endif
}
bool boundedJson(const std::string& raw){
 int depth=0;bool quoted=false,escaped=false;
 for(char c:raw){if(quoted){if(escaped)escaped=false;else if(c=='\\')escaped=true;else if(c=='"')quoted=false;}
  else if(c=='"')quoted=true;else if(c=='{'||c=='['){if(++depth>16)return false;}else if(c=='}'||c==']'){if(--depth<0)return false;}}
 return depth==0&&!quoted;
}
bool pendingWrite(){
 #if JUCE_WINDOWS
 return WSAGetLastError()==WSAEWOULDBLOCK;
 #else
 return errno==EAGAIN||errno==EWOULDBLOCK;
 #endif
}
}
juce::File Bridge::defaultDirectory(){return juce::File::getSpecialLocation(juce::File::userApplicationDataDirectory).getChildFile("Stromschlag Audio/STROMSCORE/live");}
Bridge::Bridge(juce::File dir):Thread("STROMSCORE LIVE loopback"),directory(dir==juce::File{}?defaultDirectory():dir),file(directory.getChildFile(instance+".json")){}
Bridge::~Bridge(){signalThreadShouldExit();stopThread(2000);file.deleteFile();}
bool Bridge::start(){return startThread();}
juce::String Bridge::envelope(const juce::String& type,const juce::String& session,juce::DynamicObject::Ptr object)const{
 if(!object)object=new juce::DynamicObject;
 object->setProperty("schema",schema);object->setProperty("type",type);object->setProperty("instanceId",instance);object->setProperty("session",session);
 return juce::JSON::toString(object.get(),true)+"\n";
}
void Bridge::setState(juce::String value){const juce::ScopedLock guard(lock);state=std::move(value);}
std::vector<Bridge::Command> Bridge::takeCommands(){const juce::ScopedLock guard(lock);std::vector<Command> result(commands.begin(),commands.end());commands.clear();return result;}
bool Bridge::current(const Command& c)const{return connected.load()&&c.connection==connection.load()&&juce::Time::getMillisecondCounterHiRes()-static_cast<double>(c.received)<=750.;}
void Bridge::reply(const Command& c,const juce::String& status,const juce::String& why){
 const juce::ScopedLock guard(lock);if(c.connection!=connection.load()||!connected.load())return;
 juce::DynamicObject::Ptr r=new juce::DynamicObject;r->setProperty("seq",c.seq);r->setProperty("status",status);if(why.isNotEmpty())r->setProperty("error",why);
 // The connection's session is added in its worker, never retained across reconnects.
 if(replies.size()<64)replies.push_back(juce::JSON::toString(r.get(),true));
}
juce::String Bridge::status()const{const juce::ScopedLock guard(lock);if(error.isNotEmpty())return error;return port.load()>0?(connected.load()?"Verbunden":"Wartet auf LIVE")+juce::String(" · 127.0.0.1:")+juce::String(port.load()):"Wird gestartet";}
void Bridge::run(){
 juce::StreamingSocket listener;
 if(!listener.createListener(0,"127.0.0.1")||!nonblocking(listener)){const juce::ScopedLock g(lock);error="Loopback-Endpunkt konnte nicht gestartet werden";return;}
 if(directory.createDirectory().failed()){const juce::ScopedLock g(lock);error="LIVE-Verzeichnis konnte nicht erstellt werden";return;}
 #if !JUCE_WINDOWS
 if(chmod(directory.getFullPathName().toRawUTF8(),0700)!=0){const juce::ScopedLock g(lock);error="LIVE-Verzeichnis nicht privat";return;}
 #endif
 juce::DynamicObject::Ptr descriptor=new juce::DynamicObject;descriptor->setProperty("schema",schema);descriptor->setProperty("instanceId",instance);descriptor->setProperty("host","127.0.0.1");descriptor->setProperty("port",listener.getBoundPort());descriptor->setProperty("token",token);descriptor->setProperty("version","5.0 DEV");
 // A private temporary file is atomically installed. No partial credentials.
 const auto temp=file.getSiblingFile(instance+".tmp");temp.create();
 #if !JUCE_WINDOWS
 if(chmod(temp.getFullPathName().toRawUTF8(),0600)!=0){const juce::ScopedLock g(lock);error="LIVE-Datei nicht privat";temp.deleteFile();return;}
 #endif
 bool saved=false;
 {juce::FileOutputStream stream(temp);const auto text=juce::JSON::toString(descriptor.get(),true);
  if(stream.openedOk()){stream.setPosition(0);stream.truncate();saved=stream.write(text.toRawUTF8(),text.getNumBytesAsUTF8());stream.flush();saved&=stream.getStatus().wasOk();}}
 if(!saved||!temp.moveFileTo(file)){const juce::ScopedLock g(lock);error="LIVE-Verbindungsdatei konnte nicht geschrieben werden";temp.deleteFile();return;}
 port.store(listener.getBoundPort());
 while(!threadShouldExit()){
  if(listener.waitUntilReady(true,25)<=0)continue;
  std::unique_ptr<juce::StreamingSocket> peer(listener.waitForNextConnection());
  if(peer&&peer->isLocal()&&nonblocking(*peer))serve(*peer);
 }
 connected.store(false);port.store(0);file.deleteFile();
}
void Bridge::serve(juce::StreamingSocket& peer){
 const auto epoch=connection.fetch_add(1)+1;const juce::String session=juce::Uuid().toString();
 const juce::ScopeGuard cleanup{[this]{connected.store(false);connection.fetch_add(1);const juce::ScopedLock g(lock);commands.clear();replies.clear();}};
 {const juce::ScopedLock g(lock);commands.clear();replies.clear();}
 std::string input;juce::String output=envelope("hello",session);size_t written=0;
 bool authenticated=false;juce::int64 lastSeq=0;
 const double start=juce::Time::getMillisecondCounterHiRes();double sent=0,writeStarted=start;
 auto queue=[&](juce::String text){if(output.isEmpty()){output=std::move(text);written=0;writeStarted=juce::Time::getMillisecondCounterHiRes();}};
 while(!threadShouldExit()&&peer.isConnected()){
  const double now=juce::Time::getMillisecondCounterHiRes();if(!authenticated&&now-start>3000)break;
  if(!output.isEmpty()){
   if(now-writeStarted>2000)break;
   if(peer.waitUntilReady(false,0)>0){const auto bytes=output.toRawUTF8();const int length=static_cast<int>(output.getNumBytesAsUTF8());
    const int n=peer.write(bytes+written,std::min(4096,length-static_cast<int>(written)));
    if(n>0){written+=static_cast<size_t>(n);if(written==static_cast<size_t>(length)){output.clear();written=0;}}
    else if(n<0&&!pendingWrite())break;
   }
  }
  const int ready=peer.waitUntilReady(true,5);if(ready<0)break;
  if(ready>0){char bytes[4096];const int n=peer.read(bytes,sizeof(bytes),false);if(n<=0)break;
   input.append(bytes,static_cast<size_t>(n));
   size_t newline=0;
   while((newline=input.find('\n'))!=std::string::npos){
    if(newline>8192)return;
    const auto raw=input.substr(0,newline);input.erase(0,newline+1);
    if(!boundedJson(raw)||raw.find('\0')!=std::string::npos||!juce::CharPointer_UTF8::isValidString(raw.c_str(),static_cast<int>(raw.size())))return;
    const auto line=juce::String::fromUTF8(raw.data(),static_cast<int>(raw.size()));
    const auto m=juce::JSON::parse(line);auto* object=m.getDynamicObject();
    if(!object||m["schema"].toString()!=schema||m["instanceId"].toString()!=instance||m["session"].toString()!=session)return;
    if(!authenticated){if(m["type"].toString()!="auth"||m["token"].toString()!=token)return;
     authenticated=true;connected.store(true);continue;}
    if(m["type"].toString()!="command")return;
    const auto seq=m["seq"];if(!(seq.isInt()||seq.isInt64())||static_cast<juce::int64>(seq)<=lastSeq||static_cast<juce::int64>(seq)>9007199254740991LL)return;
    lastSeq=static_cast<juce::int64>(seq);
    const juce::ScopedLock g(lock);if(commands.size()>=64)return;
    commands.push_back({m,epoch,static_cast<uint64_t>(now),lastSeq});
   }
   if(input.size()>8192)return;
  }
  if(authenticated&&output.isEmpty()){
   juce::String next;
   {const juce::ScopedLock g(lock);
    for(int count=0;count<16&&!replies.empty();++count){auto r=juce::JSON::parse(replies.front());replies.pop_front();next+=envelope("ack",session,r.getDynamicObject());}
    if(now-sent>=100&&state.isNotEmpty()){
     auto value=juce::JSON::parse(state);if(auto* body=value.getDynamicObject()){body->setProperty("connected",true);body->setProperty("simulated",false);next+=envelope("state",session,body);sent=now;}
    }
   }
   if(next.getNumBytesAsUTF8()>4*1024*1024)break; // Never truncate geometry.
   if(next.isNotEmpty())queue(std::move(next));
  }
 }
}
}
