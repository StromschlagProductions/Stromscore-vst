#include "TestSupport.h"
#include "RadioPerformance.h"
#include <set>
int main(){using namespace stromscore::radio;
 Performance p;CHECK(!p.active);auto cfg=p.config();CHECK(cfg.styleFrequency==.5f);CHECK(cfg.speed==.3f&&cfg.maxZ==.25f&&!cfg.rotate);
 std::vector<Anchor> anchors;for(int x=0;x<5;++x)for(int y=0;y<5;++y)anchors.push_back({x*.25f,y*.25f,x+y*5,(x+y)%3});p.setAnchors(anchors);p.start({.5f,.5f,0},9,23);
 std::set<int> modes;double still=0,quietAfterMovement=0;bool hadUnrest=false;int journeys=0;auto previous=p.point();
 for(int i=0;i<48000;++i){p.advance(.25,int(previous.x*4)+int(previous.y*4)*5,i%32==0);auto n=p.point();CHECK(n.x>=0&&n.x<=1&&n.y>=0&&n.y<=cfg.maxY&&n.z>=0&&n.z<=cfg.maxZ);if(n.x==previous.x&&n.y==previous.y)still+=.25;if(std::hypot(n.x-previous.x,n.y-previous.y)>.005)++journeys;modes.insert(p.mode);hadUnrest|=n.z>.05f;if(hadUnrest&&n.z==0)quietAfterMovement+=.25;previous=n;}
 CHECK(p.regions(9)>=20&&modes.size()==5&&still>100&&journeys>100);CHECK(p.observedMaterials()>10);CHECK(quietAfterMovement>100);
 p.stop();auto stopped=p.point();p.advance(10,0,true);CHECK(p.point().x==stopped.x&&p.point().y==stopped.y);
 cfg.rotate=true;p.configure(cfg);p.start({0,0,0},0,23);std::set<int> styles;
 for(int i=0;i<48000;++i){p.advance(.25,i%25,i%32==0);styles.insert(p.style());}CHECK(styles.size()==11&&!styles.count(10));
 cfg.rotate=false;p.configure(cfg);p.start({1,1,1},0,11);previous=p.point();for(int i=0;i<100;++i){p.advance(.05,0,false);auto n=p.point();CHECK(n.y<=previous.y+1.e-6&&n.z<=previous.z+1.e-6);previous=n;}CHECK(p.point().y<=cfg.maxY&&p.point().z<=cfg.maxZ);
 // Continuous exponential range, phase-boundary scheduling and in-flight edits.
 for(float f:{0.f,.25f,.37f,.5f,.75f,.99f,1.f}){
  Performance q;Configuration c;c.rotate=true;c.styleFrequency=f;q.configure(c);q.setAnchors(anchors);q.start({.2f,.2f,0},0,23);double since=0;int changes=0;std::set<int> seen;std::set<double> intervals;
  const double low=128.*std::exp2(-4.*double(f));CHECK(Performance::minimumStyleBars(f)==low);
  for(int n=1;n<=40000;++n){since+=.25;if(q.advance(.25,n%25,n%32==0)){const bool exactAnchor=std::fmod(f*4,1.f)==0;CHECK(since>=low-(exactAnchor?0:4.)&&since<low*2+(exactAnchor?8.:12.));CHECK(n%32==0);intervals.insert(since);since=0;++changes;}CHECK(q.style()!=10);seen.insert(q.style());}
  CHECK(changes>20&&seen.size()==11&&intervals.size()>1);std::cout<<"frequency "<<f<<": "<<changes<<" changes in 10000 bars, all 11 styles\n";
 }
 {Performance q;Configuration c;c.rotate=true;c.styleFrequency=0;q.configure(c);q.setAnchors(anchors);q.start({.1f,.1f,0},0,23);for(int n=1;n<=160;++n)CHECK(!q.advance(.25,n%20,n%32==0));const int heard=q.observedMaterials();const auto point=q.point();c.styleFrequency=1;q.configure(c);CHECK(q.active&&q.observedMaterials()==heard&&q.point().x==point.x);bool changed=false;for(int n=1;n<=32;++n)changed|=q.advance(.25,0,n==32);CHECK(changed&&q.observedMaterials()>=heard);}
 std::cout<<"RADIO: eight-hour coverage, exact dwell, bounds, all 11 styles, no CUSTOM rotation, smooth initial limits passed\n";
}
