#define _GNU_SOURCE
/* Own offline probe only. Diagnostic hook, never part of the plugin. Its
 * instrumented callback times must not be used as deadline measurements. */
#include <dlfcn.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/resource.h>
#include <sys/syscall.h>
#include <time.h>
#include <unistd.h>
static int (*real_clock)(clockid_t,struct timespec*);
static pthread_t main_thread;
static int armed,calls,count;
static struct timespec begin;
static struct rusage before;
struct record {int block;double cpu,user,system;long minor,major,voluntary,involuntary;};
static struct record records[4096];
static double micros(struct timeval t){return t.tv_sec*1e6+t.tv_usec;}
int clock_gettime(clockid_t which,struct timespec* result){
 int status=real_clock?real_clock(which,result):(int)syscall(SYS_clock_gettime,which,result);
 if(!armed||which!=CLOCK_THREAD_CPUTIME_ID||!pthread_equal(pthread_self(),main_thread))return status;
 ++calls;
 if(calls%2){begin=*result;getrusage(RUSAGE_THREAD,&before);}
 else {struct rusage after;getrusage(RUSAGE_THREAD,&after);
  const double cpu=(result->tv_sec-begin.tv_sec)*1e6+(result->tv_nsec-begin.tv_nsec)*.001;
  if(cpu>2000&&count<4096){records[count++]=(struct record){calls/2-1,cpu,micros(after.ru_utime)-micros(before.ru_utime),micros(after.ru_stime)-micros(before.ru_stime),after.ru_minflt-before.ru_minflt,after.ru_majflt-before.ru_majflt,after.ru_nvcsw-before.ru_nvcsw,after.ru_nivcsw-before.ru_nivcsw};}
 }return status;
}
__attribute__((constructor))static void setup(void){main_thread=pthread_self();real_clock=dlsym(RTLD_NEXT,"clock_gettime");armed=1;}
__attribute__((destructor))static void save(void){armed=0;const char* path=getenv("STROMSCORE_RUSAGE_FILE");if(!path)return;FILE* f=fopen(path,"w");if(!f)return;
 fprintf(f,"{\"cpu_clock_calls\":%d,\"events\":[",calls);
 for(int i=0;i<count;++i){const struct record* r=records+i;fprintf(f,"%s{\"block\":%d,\"cpu_us\":%.3f,\"user_us\":%.3f,\"system_us\":%.3f,\"minor_faults\":%ld,\"major_faults\":%ld,\"voluntary_switches\":%ld,\"involuntary_switches\":%ld}",i?",":"",r->block,r->cpu,r->user,r->system,r->minor,r->major,r->voluntary,r->involuntary);}
 fprintf(f,"]}\n");fclose(f);
}
