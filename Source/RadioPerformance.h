#pragma once
#include <array>
#include <vector>
#include <atomic>
#include <algorithm>
#include <cmath>
#include <cstdint>

namespace stromscore::radio {
struct Configuration {float speed=.30f,dwell=.65f,maxY=.80f,maxZ=.25f;bool rotate=false;float styleFrequency=.50f;};
struct Point {float x=0,y=0,z=0;};
struct Anchor {float x=0,y=0;int material=-1,connection=-1;};
// Message-thread performer only. No generator, harmony mutation or audio access.
class Performance {
public:
 std::atomic<bool> active{false};
 std::atomic<float> speed{.30f},dwell{.65f},maxY{.80f},maxZ{.25f};std::atomic<bool> rotate{false};std::atomic<float> styleFrequency{.50f};
 std::atomic<double> quarters{0};
 Configuration config()const{return {speed.load(),dwell.load(),maxY.load(),maxZ.load(),rotate.load(),styleFrequency.load()};}
 void configure(Configuration c){auto unit=[](float v,float fallback){return std::isfinite(v)?std::clamp(v,0.f,1.f):fallback;};speed=unit(c.speed,.3f);dwell=unit(c.dwell,.65f);maxY=unit(c.maxY,.8f);maxZ=unit(c.maxZ,.25f);rotate=c.rotate;styleFrequency=unit(c.styleFrequency,.5f);}
 void start(Point p,int style,uint64_t seed){rng=seed?seed:1;position=origin=target=p;controlX=p.x;controlY=p.y;elapsed=zElapsed=0;duration=2;target.y=std::min(p.y,maxY.load());controlY=(p.y+target.y)*.5f;zDuration=2;zHolding=false;zFrom=p.z;zTarget=std::min(p.z,maxZ.load());lastQuarter=quarters.load();styleTime=0;rotationUnit=double((seed*2685821657736338717ULL)>>11)*(1.0/9007199254740992.0);lastFrequency=styleFrequency.load();rotationAfter=styleInterval(lastFrequency);time=0;currentStyle=style;historyCount=0;visits={};lastVisits={};heard={};styleVisits={};styleVisits[size_t(style)]=1;lastMaterial=-1;lastMaxY=maxY;lastMaxZ=maxZ;active=true;}
 void stop(){active=false;}
 void setAnchors(std::vector<Anchor> values){anchors=std::move(values);}
 Point point()const{return position;}
 int style()const{return currentStyle;}
 int observedMaterials()const{int n=0;for(auto& s:heard)for(bool b:s)n+=b;return n;}
 int regions(int s)const{int n=0;for(double v:visits[size_t(s)])n+=v>0;return n;}
 static double minimumStyleBars(float frequency){return 128.*std::exp2(-4.*frequency);}
 int mode=0; // 0 dwell, 1 nearby, 2 connection, 3 journey, 4 return
 bool advance(double bars,int observedMaterial,bool phraseBoundary){
  if(!active.load()||!std::isfinite(bars)||bars<=0)return false;bars=std::min(bars,64.);time+=bars;styleTime+=bars;
  const auto c=config();if(c.styleFrequency!=lastFrequency){lastFrequency=c.styleFrequency;rotationAfter=styleInterval(lastFrequency);}auto& grid=visits[size_t(currentStyle)];grid[bin(position.x,position.y,c.maxY)]+=bars;lastVisits[size_t(currentStyle)][bin(position.x,position.y,c.maxY)]=time;
  if(observedMaterial>=0&&observedMaterial<2048){heard[size_t(currentStyle)][size_t(observedMaterial)]=true;lastMaterial=observedMaterial;}
  if(c.rotate&&styleTime>=rotationAfter&&phraseBoundary){
   int best=-1;double weight=-1;for(int s=0;s<12;++s)if(s!=10&&s!=currentStyle){const double w=(.6+random())/(1+styleVisits[size_t(s)]);if(w>weight){weight=w;best=s;}}
   if(best>=0){currentStyle=best;++styleVisits[size_t(best)];styleTime=0;rotationUnit=random();rotationAfter=styleInterval(c.styleFrequency);elapsed=duration=0;return true;}
  }
  if(c.maxY!=lastMaxY){origin=position;target=position;target.y=std::min(target.y,c.maxY);elapsed=0;duration=2;controlX=origin.x;controlY=(origin.y+target.y)*.5f;lastMaxY=c.maxY;}
  if(c.maxZ!=lastMaxZ){zFrom=position.z;zTarget=std::min(position.z,c.maxZ);zElapsed=0;zDuration=2;zHolding=false;lastMaxZ=c.maxZ;}
  if(duration==0||elapsed>=duration){choose(c);}
  elapsed=std::min(duration,elapsed+bars);const float t=float(elapsed/duration),u=t*t*(3-2*t);
  position.x=std::clamp((1-u)*(1-u)*origin.x+2*(1-u)*u*controlX+u*u*target.x,0.f,1.f);
  position.y=std::clamp((1-u)*(1-u)*origin.y+2*(1-u)*u*controlY+u*u*target.y,0.f,std::max(origin.y,c.maxY));
  if(mode==0&&origin.x==target.x&&origin.y==target.y){position.x=origin.x;position.y=origin.y;}
  zElapsed=std::min(zDuration,zElapsed+bars);
  const float zt=float(zElapsed/zDuration),zu=zt*zt*(3-2*zt);position.z=std::clamp(zFrom+(zTarget-zFrom)*zu,0.f,std::max(zFrom,c.maxZ));
  if(zElapsed>=zDuration){position.z=zTarget;zFrom=position.z;zElapsed=0;if(!zHolding){zHolding=true;zDuration=4+random()*24;}else{zHolding=false;zTarget=random()<.3?0.f:float(random()*c.maxZ);zDuration=8+random()*48;}}
  return false;
 }
 double lastQuarter=0;
private:
 std::vector<Anchor> anchors;
 std::array<std::array<double,25>,12> visits{},lastVisits{};
 std::array<std::array<bool,2048>,12> heard{};
 std::array<unsigned,12> styleVisits{};
 std::array<Point,32> history{};int historyCount=0,currentStyle=0,lastMaterial=-1;
 bool zHolding=false;
 uint64_t rng=1;Point position,origin,target;float controlX=0,controlY=0,zFrom=0,zTarget=0,lastMaxY=.8f,lastMaxZ=.25f;
 double time=0,elapsed=0,duration=0,zElapsed=0,zDuration=1,styleTime=0,rotationAfter=64,rotationUnit=.5;float lastFrequency=.5f;
 // Prefer the existing eight-bar phrase grid without collapsing 8–16 bars
 // to always sixteen. Retain the same sampled fraction on live edits.
 double styleInterval(float f)const{const double low=minimumStyleBars(f);return std::clamp(std::round(low*(1+rotationUnit)/8.)*8.,std::ceil(low/8.)*8.,std::floor(low*2/8.)*8.);}
 double random(){rng^=rng>>12;rng^=rng<<25;rng^=rng>>27;return ((rng*2685821657736338717ULL)>>11)*(1.0/9007199254740992.0);}
 static size_t bin(float x,float y,float max){const int a=std::clamp(int(x*5),0,4),b=std::clamp(int(y/std::max(.01f,max)*5),0,4);return size_t(b*5+a);}
 void choose(Configuration c){
  history[size_t(historyCount++%32)]=position;origin=position;target=position;mode=int(random()*5);if(historyCount<3&&mode==4)mode=1;
  if(mode==0){duration=(4+32*c.dwell)*(.35+random()*1.05);}
  else {
   if(mode==4){target=history[size_t(unsigned(random()*std::min(32,historyCount-1))%32)];}
   else {double best=-1;for(const auto& a:anchors){const float y=std::min(a.y,c.maxY);const double d=std::hypot(a.x-position.x,y-position.y);double w=(.25+random())/(1+visits[size_t(currentStyle)][bin(a.x,y,c.maxY)]*.04);
     w*=1+std::min(8.,(time-lastVisits[size_t(currentStyle)][bin(a.x,y,c.maxY)])/64.);
     if(a.material>=0&&a.material<2048&&!heard[size_t(currentStyle)][size_t(a.material)])w*=1.8;
     if(mode==1)w*=d<.28?5.:.2;if(mode==3)w*=d>.45?7.:.15;if(mode==2)w*=a.connection>=0?5.:.5;
     if(d<.025)w*=.05;if(w>best){best=w;target={a.x,y,position.z};}}
   }
   target.y=std::min(target.y,c.maxY);const auto distance=std::hypot(target.x-origin.x,target.y-origin.y);duration=1+distance*(2+28*(1-c.speed)*(1-c.speed))*(.6+random());
  }
  target.y=std::min(target.y,c.maxY);controlX=std::clamp((origin.x+target.x)*.5f+float((random()-.5)*.24),0.f,1.f);controlY=std::clamp((origin.y+target.y)*.5f+float((random()-.5)*.24),0.f,std::max(origin.y,c.maxY));
  if(mode==0){target=origin;controlX=origin.x;controlY=origin.y;}
  elapsed=0;
 }
};
}
