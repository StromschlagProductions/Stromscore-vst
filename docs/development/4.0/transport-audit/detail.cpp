#define main matrix_main
#include "probe.cpp"
#undef main
static void run(Generator& g,const Settings& s,double begin,double end,const char* tag){
 int64_t total=std::llround((end-begin)*28800.);for(int64_t at=0;at<total;){int n=std::min<int64_t>(480,total-at);EventList e;g.process({true,begin+at/28800.,100.,48000.},s,n,e);if(tag)for(int i=0;i<e.size;++i){auto& x=e.events[i];std::cout<<tag<<','<<at+x.offset<<','<<int(x.type)<<','<<int(x.channel)<<','<<int(x.note)<<','<<int(x.velocity)<<','<<int(x.out)<<'\n';}at+=n;}}
int main(){Run setup(4);auto g=std::make_unique<Generator>();std::cout<<"case,sample,type,channel,note,velocity,output\n";run(*g,setup.s,5.5,5.75,"first");run(*g,setup.s,5.75,21.5,nullptr);EventList e;g->process({false,21.5,100.,48000.},setup.s,480,e);auto control=std::make_unique<Generator>(*g);std::cerr<<"cached next chord type before repeated chase: "<<ExecutionTestAccess::nextType(*g)<<"; default "<<int(Min)<<"\n";run(*g,setup.s,5.5,5.75,"repeat");ExecutionTestAccess::clearNextType(*control);run(*control,setup.s,5.5,5.75,"diagnostic-clear-next-type");}
