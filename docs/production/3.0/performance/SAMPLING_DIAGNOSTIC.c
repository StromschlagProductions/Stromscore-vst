#define _GNU_SOURCE
/* Offline diagnostic for our own single-instance, serial processor probe only.
 * Never linked into the plugin. Instrumented times are not deadline metrics.
 * The probe makes four thread-CPU clock calls per block: batch begin,
 * callback begin, callback end, batch end. Samples record their ordinal so
 * a sampled stack can be related to the probe's measured peak callback.
 */
#include <dlfcn.h>
#include <errno.h>
#include <link.h>
#include <pthread.h>
#include <signal.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/syscall.h>
#include <sys/time.h>
#include <time.h>
#include <unistd.h>
#include <unwind.h>
static int (*real_clock)(clockid_t,struct timespec*);
static pthread_t main_thread;
static volatile sig_atomic_t armed,ordinal,count;
static uintptr_t base,end;
struct sample {int ordinal,n;uint64_t cpu_ns;uintptr_t ip[32];};
static struct sample samples[32768];
int clock_gettime(clockid_t which,struct timespec* result){
 if(armed&&which==CLOCK_THREAD_CPUTIME_ID&&pthread_equal(pthread_self(),main_thread))++ordinal;
 return real_clock?real_clock(which,result):(int)syscall(SYS_clock_gettime,which,result);
}
static int module(struct dl_phdr_info* info,size_t size,void* unused){
 (void)size;(void)unused;if(info->dlpi_name&&*info->dlpi_name)return 0;
 base=info->dlpi_addr;
 for(int i=0;i<info->dlpi_phnum;++i)if(info->dlpi_phdr[i].p_type==PT_LOAD){uintptr_t high=base+info->dlpi_phdr[i].p_vaddr+info->dlpi_phdr[i].p_memsz;if(high>end)end=high;}
 return 1;
}
static _Unwind_Reason_Code frame(struct _Unwind_Context* context,void* raw){
 struct sample* s=raw;uintptr_t ip=_Unwind_GetIP(context);
 if(ip>=base&&ip<end&&s->n<32)s->ip[s->n++]=ip-base;
 return s->n==32?_URC_END_OF_STACK:_URC_NO_REASON;
}
static void capture(int signal){
 (void)signal;if(!armed||!pthread_equal(pthread_self(),main_thread)||count>=32768)return;
 int saved_errno=errno;struct sample* s=&samples[count];s->ordinal=ordinal;s->n=0;struct timespec t;
 syscall(SYS_clock_gettime,CLOCK_THREAD_CPUTIME_ID,&t);s->cpu_ns=(uint64_t)t.tv_sec*1000000000+t.tv_nsec;
 _Unwind_Backtrace(frame,s);++count;errno=saved_errno;
}
__attribute__((constructor)) static void begin(void){
 main_thread=pthread_self();real_clock=dlsym(RTLD_NEXT,"clock_gettime");dl_iterate_phdr(module,0);
 struct sample warm={0};_Unwind_Backtrace(frame,&warm);
 struct sigaction action={0};action.sa_handler=capture;sigemptyset(&action.sa_mask);action.sa_flags=SA_RESTART;sigaction(SIGPROF,&action,0);
 struct itimerval timer={{0,1000},{0,1000}};armed=1;setitimer(ITIMER_PROF,&timer,0);
}
__attribute__((destructor)) static void finish(void){
 armed=0;struct itimerval timer={0};setitimer(ITIMER_PROF,&timer,0);
 const char* path=getenv("STROMSCORE_CALLBACK_SAMPLE");if(!path)return;FILE* out=fopen(path,"w");if(!out)return;
 fprintf(out,"# clock_calls=%d samples=%d base=%lx\n",ordinal,count,(unsigned long)base);
 for(int i=0;i<count;++i){struct sample* s=&samples[i];fprintf(out,"%d,%llu",s->ordinal,(unsigned long long)s->cpu_ns);for(int j=0;j<s->n;++j)fprintf(out,",%lx",(unsigned long)s->ip[j]);fputc('\n',out);}fclose(out);
}
