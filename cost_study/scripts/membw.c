// Sequential memory bandwidth: read (sum) and copy, per thread count and buffer size. Best of N passes.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <omp.h>
static double now(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+t.tv_nsec*1e-9;}
int main(int c,char**v){
  size_t per_thread=strtoull(v[1],0,10); int th=atoi(v[2]); omp_set_num_threads(th);
  size_t n=per_thread/8; uint64_t **a=malloc(sizeof(void*)*th), **b=malloc(sizeof(void*)*th);
  #pragma omp parallel
  { int i=omp_get_thread_num(); a[i]=aligned_alloc(4096,per_thread); b[i]=aligned_alloc(4096,per_thread); memset(a[i],1,per_thread); memset(b[i],2,per_thread);}
  size_t want=4ULL<<30; int reps=want/(per_thread*th); if(reps<1)reps=1;
  double best_r=0,best_c=0; volatile uint64_t sink=0;
  for(int p=0;p<5;p++){
    double t0=now();
    #pragma omp parallel
    { uint64_t s=0; uint64_t*x=a[omp_get_thread_num()]; for(int r=0;r<reps;r++) for(size_t i=0;i<n;i++) s+=x[i]; sink+=s; }
    double t1=now(); double g=(double)per_thread*th*reps/(t1-t0)/1e9; if(g>best_r)best_r=g;
    t0=now();
    #pragma omp parallel
    { int k=omp_get_thread_num(); for(int r=0;r<reps;r++) memcpy(b[k],a[k],per_thread); }
    t1=now(); g=(double)per_thread*th*reps/(t1-t0)/1e9; if(g>best_c)best_c=g;
  }
  printf("{\"bytes_per_thread\":%zu,\"threads\":%d,\"read_GBps\":%.3f,\"copy_GBps\":%.3f}\n",per_thread,th,best_r,best_c);
  return 0;
}
