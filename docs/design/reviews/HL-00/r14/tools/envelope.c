/* Intersect a radial half-plane with successive measured rings of a closed solid.
   XYZ vectors are millimetres. Increasing angle runs about the local axis. */
#include <math.h>
#include <stdint.h>
static float minf(float x,float y){return x<y?x:y;}
static float maxf(float x,float y){return x>y?x:y;}
static float radius(float *p,int j,int k,float a){return p[4+j]*(1-a)+p[4+k]*a;}
__declspec(dllexport) void loft(float *dst,float *x,float *y,float *z,int *box,float *mat,float *rings,int n,int m,float band,float skin,int op){
 int nx=box[6],ny=box[7],sz=m+4;
 float *last=rings+(n-1)*sz;
 for(int iz=box[4];iz<box[5];iz++)for(int iy=box[2];iy<box[3];iy++){
  float Y=y[iy],Z=z[iz];
  float *row=dst+nx*(iy+ny*iz);
  float A=Y*mat[1]+Z*mat[2], B=Y*mat[4]+Z*mat[5],C=Y*mat[7]+Z*mat[8];
  int l=0;
  for(int ix=box[0];ix<box[1];ix++){
   float X=x[ix],h=X*mat[6]+C;
   float dz=maxf(rings[0]-h,h-last[0]);
   if(dz>band+skin+6)continue;
   while(l>0 && rings[l*sz]>h)l--;
   while(l<n-2 && rings[(l+1)*sz]<h)l++;
   float *a=rings+l*sz,*b=a+sz;
   float u=minf(1,maxf(0,(h-a[0])/(b[0]-a[0])));
   float xx=X*mat[0]+A-(a[1]+(b[1]-a[1])*u),yy=X*mat[3]+B-(a[2]+(b[2]-a[2])*u);
   float d2=xx*xx+yy*yy;
   float bound=maxf(a[3],b[3])+2*band+skin+28;
   if(d2>bound*bound)continue;
   float g=atan2f(yy,xx)*(m*.15915494309f);
   if(g<0)g+=m;
   int j=(int)g;if(j>=m)j=0;
   int k=j+1==m?0:j+1;
   float r0=radius(a,j,k,g-floorf(g)),r1=radius(b,j,k,g-floorf(g));
   float d=sqrtf(d2)-(r0+(r1-r0)*u);
   float e=dz>0?sqrtf(dz*dz+maxf(d,0)*maxf(d,0)):maxf(d,dz);
   // Nearest axial segment of the solid in a radial plane. Include the two cap disks.
   float limit=band+fabsf(skin)+6.f;
   if(dz>-limit*2 || fabsf(d)<limit*2 || d>0){
    float best=limit*limit;
    int start=l;while(start>0 && h-rings[sz*start]<limit)start--;
    float ab=0,hh=0,prev=0,ph=0;
    for(int it=start;it<n;it++){
     float *p=rings+it*sz;
     float dx=X*mat[0]+A-p[1],dy=X*mat[3]+B-p[2];
     float gr=atan2f(dy,dx)*(m*.15915494309f);
     if(gr<0)gr+=m;
     int t=(int)gr;if(t>=m)t=0;
     ab=sqrtf(dx*dx+dy*dy)-radius(p,t,(t+1)%m,gr-floorf(gr));
     hh=p[0]-h;
     if(it==0 || it==n-1)best=minf(best,hh*hh+maxf(ab,0)*maxf(ab,0));
     if(it>start){
      float du=ab-prev,dv=hh-ph;
      float mix=minf(1,maxf(0,-(prev*du+ph*dv)/(du*du+dv*dv)));
      float ra=prev+mix*du,ha=ph+mix*dv;
      best=minf(best,ra*ra+ha*ha);
     }
     prev=ab;ph=hh;
     if(hh>limit)break;
    }
    e=(d<=0 && dz<=0)?-sqrtf(best):sqrtf(best);
   }
   float old=row[ix];
   if(op==1)old=-old;
   e-=skin;
   if(band>0){float t=maxf(band-fabsf(old-e),0);e=minf(e,old)-t*t*.25f/band;}
   else e=minf(old,e);
   row[ix]=op==1?-e:e;
  }
 }
}
