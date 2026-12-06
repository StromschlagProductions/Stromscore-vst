#pragma once
// Offline instrumentation only. These timings are NOT deadline measurements.
#include <array>
#include <time.h>
#include <iostream>
namespace rtcount {
inline thread_local bool enabled=false;
inline thread_local std::array<unsigned long long,7> calls{};
inline thread_local std::array<double,7> micros{};
inline double cpu(){timespec t{};clock_gettime(CLOCK_THREAD_CPUTIME_ID,&t);return t.tv_sec*1.e6+t.tv_nsec*.001;}
struct Hit {int id;double start;Hit(int i):id(enabled?i:-1),start(id>=0&&id<3?cpu():0){if(id>=0)++calls[id];}~Hit(){if(id>=0&&id<3)micros[id]+=cpu()-start;}};
struct Report {~Report(){const char* names[]={"nextOnset","authoredMotif","authoredMotifUncached","allowsPassingHarmony","allowsPassingHarmonyUncached","locate","layerFits"};std::cerr<<"RT_COUNTS [";for(int i=0;i<7;++i){if(i)std::cerr<<',';std::cerr<<"{\"function\":\""<<names[i]<<"\",\"calls\":"<<calls[i]<<",\"inclusive_cpu_us\":"<<(i<3?std::to_string(micros[i]):"null")<<'}';}std::cerr<<"]\n";}};
inline Report report;
}
