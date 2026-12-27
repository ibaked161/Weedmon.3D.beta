// Smooth union of tapered capsules (type 0) and rotated ellipsoids (type 1).
#include <math.h>
static float prim(const float*p,float x,float y,float z){
 if(p[0]<.5f){float ax=p[1],ay=p[2],az=p[3],bx=p[4]-ax,by=p[5]-ay,bz=p[6]-az;x-=ax;y-=ay;z-=az;
  float l=bx*bx+by*by+bz*bz+1e-9f,h=(x*bx+y*by+z*bz)/l;h=h<0?0:h>1?1:h;x-=bx*h;y-=by*h;z-=bz*h;return sqrtf(x*x+y*y+z*z)-(p[7]+(p[8]-p[7])*h);}
 x-=p[1];y-=p[2];z-=p[3];float u=p[7]*x+p[8]*y+p[9]*z,v=p[10]*x+p[11]*y+p[12]*z,w=p[13]*x+p[14]*y+p[15]*z;
 float a=u/p[4],b=v/p[5],c=w/p[6],k=sqrtf(a*a+b*b+c*c);a/=p[4];b/=p[5];c/=p[6];float g=sqrtf(a*a+b*b+c*c);return g<1e-6f?-fminf(p[4],fminf(p[5],p[6])):k*(k-1)/g;}
void eval(const float*P,int n,float k,const float*q,long m,float*o){
 for(long i=0;i<m;i++){float s=0,mn=1e9f;float d[256];for(int j=0;j<n;j++){d[j]=prim(P+j*16,q[i*3],q[i*3+1],q[i*3+2]);if(d[j]<mn)mn=d[j];}
  for(int j=0;j<n;j++){float e=(mn-d[j])/k;if(e>-12)s+=expf(e);}o[i]=mn-k*logf(s);}}
void each(const float*P,int n,const float*q,long m,float*o){for(long i=0;i<m;i++)for(int j=0;j<n;j++)o[i*n+j]=prim(P+j*16,q[i*3],q[i*3+1],q[i*3+2]);}
void grid(const float*P,int n,float k,const float*lo,float h,int nx,int ny,int nz,float*o){
 // Coarse blocks far away from the surface are filled with one sample.
 const int B=6;for(int a=0;a<nx;a+=B)for(int b=0;b<ny;b+=B)for(int c=0;c<nz;c+=B){
  float q[3]={lo[0]+(a+B*.5f)*h,lo[1]+(b+B*.5f)*h,lo[2]+(c+B*.5f)*h},f;eval(P,n,k,q,1,&f);int far=fabsf(f)>h*B*1.6f+.12f;
  for(int i=a;i<a+B&&i<nx;i++)for(int j=b;j<b+B&&j<ny;j++)for(int l=c;l<c+B&&l<nz;l++){float g=f;if(!far){float r[3]={lo[0]+i*h,lo[1]+j*h,lo[2]+l*h};eval(P,n,k,r,1,&g);}o[(i*ny+j)*(long)nz+l]=g;}}}
