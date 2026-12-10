#pragma once
// Private diagnostics only. Timers/counters never enter the product binary.
#include <array>
#include <fstream>
#include <time.h>
#include <cstdint>
namespace audit {
inline constexpr int N=40;
inline thread_local bool enabled=false;
inline thread_local std::array<uint64_t,N> calls{},totalCalls{};
inline thread_local std::array<double,N> inclusive{},self{},totalInclusive{},totalSelf{};
inline thread_local std::array<const char*,N> names{};
inline thread_local std::array<double,128> child{};inline thread_local int depth=0;
inline double cpu(){timespec t{};clock_gettime(CLOCK_THREAD_CPUTIME_ID,&t);return t.tv_sec*1e6+t.tv_nsec*.001;}
struct Hit {int id=-1,level=0;double start=0;Hit(int i,const char* name){if(enabled){id=i;names[id]=name;++calls[id];level=depth++;child[level]=0;start=cpu();}}~Hit(){if(id>=0){double used=cpu()-start;--depth;inclusive[id]+=used;self[id]+=used-child[level];if(depth)child[depth-1]+=used;}}};
inline void begin(){calls={};inclusive={};self={};depth=0;enabled=true;}
inline void write(std::ostream& f,int64_t sample,double q,double c,double w){
 bool capture=sample==0||sample==29504||c>5000||sample%28800==0;
 for(int i=0;i<N;++i){totalCalls[i]+=calls[i];totalInclusive[i]+=inclusive[i];totalSelf[i]+=self[i];}
 if(!capture)return;f<<"{\"sample\":"<<sample<<",\"q\":"<<q<<",\"instrumented_cpu_us\":"<<c<<",\"instrumented_wall_us\":"<<w<<",\"counts\":[";bool first=true;
 for(int i=0;i<N;++i)if(calls[i]){if(!first)f<<',';first=false;f<<"{\"name\":\""<<names[i]<<"\",\"calls\":"<<calls[i]<<",\"inclusive_us\":"<<inclusive[i]<<",\"self_us\":"<<self[i]<<'}';}f<<"]}\n";
}
inline void finish(const std::string& path){std::ofstream f(path);f<<"{\"diagnostic_only_not_deadline_times\":true,\"functions\":[";bool first=true;for(int i=0;i<N;++i)if(totalCalls[i]){if(!first)f<<',';first=false;f<<"{\"name\":\""<<names[i]<<"\",\"calls\":"<<totalCalls[i]<<",\"inclusive_us\":"<<totalInclusive[i]<<",\"self_us\":"<<totalSelf[i]<<'}';}f<<"]}\n";}
}
