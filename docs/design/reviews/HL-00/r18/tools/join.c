// Compile with Zig cc 0.13. Local-space sweep of an editable section stack.
#include <math.h>
#include <stdint.h>
static inline float sample(float *r,float a,float b,int n) {
 float t=atan2f(b,a)*n*.15915494309f+n;
 int i=(int)t;
 return r[i%n]+(t-i)*(r[(i+1)%n]-r[i%n]);
}
__declspec(dllexport) void raster(float *f,float *x,float *y,float *z,int *box,float *basis,float *p,int m,int n,float blend,float coat,int cut) {
 int N=n+3;
 for(int k=box[4];k<box[5];++k) for(int j=box[2];j<box[3];++j) {
  int offset=(k*box[7]+j)*box[6];
  for(int i=box[0];i<box[1];++i) {
   float a=basis[0]*x[i]+basis[1]*y[j]+basis[2]*z[k];
   float b=basis[3]*x[i]+basis[4]*y[j]+basis[5]*z[k];
   float h=basis[6]*x[i]+basis[7]*y[j]+basis[8]*z[k];
   float cap=fmaxf(p[0]-h,h-p[N*(m-1)]);
   if(cap>blend+coat+9)continue;
   int l=0,r=m-1;
   while(l+1<r){int t=(l+r)/2;if(p[t*N]>h)r=t;else l=t;}
   float *v=p+l*N,*w=p+r*N;
   float u=fmaxf(0,fminf(1,(h-v[0])/(w[0]-v[0])));
   a-=v[1]+u*(w[1]-v[1]);b-=v[2]+u*(w[2]-v[2]);
   float rr=sample(v+3,a,b,n)*(1-u)+sample(w+3,a,b,n)*u;
   float radial=sqrtf(a*a+b*b)-rr;
   float d=fminf(fmaxf(radial,cap),0)+sqrtf(fmaxf(0,radial)*fmaxf(0,radial)+fmaxf(0,cap)*fmaxf(0,cap))-coat;
   float val=f[offset+i]*(cut?-1:1);
   float ramp=fmaxf(0,blend-fabsf(d-val));
   float g=fminf(val,d)-ramp*ramp/(4*blend+.00001f);
   f[offset+i]=cut?-g:g;
  }
 }
}
