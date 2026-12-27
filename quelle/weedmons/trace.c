// Orthographic path tracer for the model scripts. stdin: header + tris. stdout: linear RGBA floats.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{float x,y,z;}V;
static inline V v(float a,float b,float c){V r={a,b,c};return r;}
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}
static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);}
static inline V had(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V cross(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline V norm(V a){return mul(a,1/sqrtf(dot(a,a)+1e-30f));}
typedef struct{V a,e1,e2,n,na,nb,nc,ca,cb,cc;int k;}T;
typedef struct{V lo,hi;int l,n;}N;
static T*t;static N*nd;static int nn,*id;static V*ce;
static unsigned long long s;
static inline float R(){s^=s<<13;s^=s>>7;s^=s<<17;return (s>>40)*(1.f/16777216.f);}
static inline V mn(V a,V b){return v(fminf(a.x,b.x),fminf(a.y,b.y),fminf(a.z,b.z));}
static inline V mx(V a,V b){return v(fmaxf(a.x,b.x),fmaxf(a.y,b.y),fmaxf(a.z,b.z));}
static float ax(V a,int k){return k==0?a.x:k==1?a.y:a.z;}
static int K;static int cmp(const void*a,const void*b){float p=ax(ce[*(int*)a],K),q=ax(ce[*(int*)b],K);return p<q?-1:p>q;}
static void build(int i,int l,int n){
 V lo=v(1e9,1e9,1e9),hi=v(-1e9,-1e9,-1e9),cl=lo,ch=hi;
 for(int j=l;j<l+n;j++){T*q=t+id[j];V b=add(q->a,q->e1),c=add(q->a,q->e2);lo=mn(lo,mn(q->a,mn(b,c)));hi=mx(hi,mx(q->a,mx(b,c)));cl=mn(cl,ce[id[j]]);ch=mx(ch,ce[id[j]]);}
 nd[i].lo=lo;nd[i].hi=hi;nd[i].l=l;nd[i].n=n;if(n<=4)return;
 V d=sub(ch,cl);K=d.x>d.y?(d.x>d.z?0:2):(d.y>d.z?1:2);qsort(id+l,n,4,cmp);
 int c=nn;nn+=2;nd[i].l=c;nd[i].n=0;build(c,l,n/2);build(c+1,l+n/2,n-n/2);
}
static inline int bx(N*q,V o,V i,float m){float a=(q->lo.x-o.x)*i.x,b=(q->hi.x-o.x)*i.x,c=(q->lo.y-o.y)*i.y,d=(q->hi.y-o.y)*i.y,e=(q->lo.z-o.z)*i.z,f=(q->hi.z-o.z)*i.z;
 float x=fmaxf(fmaxf(fminf(a,b),fminf(c,d)),fminf(e,f)),y=fminf(fminf(fmaxf(a,b),fmaxf(c,d)),fmaxf(e,f));return y>=fmaxf(x,0)&&x<m;}
static int hit(V o,V d,int any,float*tt,float*uu,float*vv){
 int st[64],sp=0,h=-1;float m=1e9;V i=v(1/(d.x+1e-12f),1/(d.y+1e-12f),1/(d.z+1e-12f));st[sp++]=0;
 while(sp){N*q=nd+st[--sp];if(!bx(q,o,i,m))continue;
  if(!q->n){st[sp++]=q->l;st[sp++]=q->l+1;continue;}
  for(int j=q->l;j<q->l+q->n;j++){T*z=t+id[j];V p=cross(d,z->e2);float e=dot(z->e1,p);if(fabsf(e)<1e-12f)continue;float f=1/e;V w=sub(o,z->a);float u=dot(w,p)*f;if(u<0||u>1)continue;V r=cross(w,z->e1);float g=dot(d,r)*f;if(g<0||u+g>1)continue;float k=dot(z->e2,r)*f;if(k>1e-4f&&k<m){m=k;h=id[j];*uu=u;*vv=g;if(any)return h;}}}
 *tt=m;return h;}
static V sund,suncol,sky;
static void frame(V n,V*a,V*b){*a=norm(fabsf(n.x)>.6f?cross(n,v(0,1,0)):cross(n,v(1,0,0)));*b=cross(n,*a);}
static V trace(V o,V d,int depth,float*al){
 float q,u,w;int h=hit(o,d,0,&q,&u,&w);if(h<0){if(depth==0){*al=0;return v(0,0,0);}return sky;}
 if(!depth)*al=1;T*z=t+h;V p=add(o,mul(d,q)),g=z->n,n=norm(add(mul(z->na,1-u-w),add(mul(z->nb,u),mul(z->nc,w))));
 if(dot(g,d)>0)g=mul(g,-1);if(dot(n,g)<0)n=mul(n,-1);if(dot(n,d)>-.02f)n=norm(add(n,mul(d,-(dot(n,d)+.02f))));
 V col=add(mul(z->ca,1-u-w),add(mul(z->cb,u),mul(z->cc,w)));int kk=z->k;float rough=kk==2?.18f:kk==3?.30f:kk==4?.34f:.6f,met=kk==2?.25f:0,a=rough*rough;V F0=add(v(.034f*(1-met),.034f*(1-met),.034f*(1-met)),mul(col,met)),df=mul(col,(1-met)*.955f);
 if(kk==1)return mul(col,depth?1.6f:1.9f);
 if(kk==5){ // fire: bright where it is thick, red along its outline
  float q=fabsf(dot(n,d)),r=q<.18f?0:q>.80f?1:(q-.18f)/.62f;r=r*r*(3-2*r);V rim=v(.78f,.055f,.004f);return mul(add(mul(rim,1-r),mul(col,r)),depth?1.3f:1.75f);}V c=v(0,0,0);V po=add(p,mul(g,2e-4f));V e=mul(d,-1);
 // sun with small angular radius
 V ta,tb;frame(sund,&ta,&tb);float r=.055f*sqrtf(R()),ph=6.2831853f*R();V l=norm(add(sund,add(mul(ta,r*cosf(ph)),mul(tb,r*sinf(ph)))));
 float nl=dot(n,l);if(nl>0&&dot(g,l)>0&&hit(po,l,1,&q,&u,&w)<0){V hh=norm(add(l,e));float nh=dot(n,hh),nv=fmaxf(.02f,dot(n,e)),lh=dot(l,hh);float dd=nh*nh*(a*a-1)+1,D=a*a/(3.14159f*dd*dd);float k=a/2,G=1/((nl*(1-k)+k)*(nv*(1-k)+k)*4);float fr=powf(1-lh,5);V F=add(F0,mul(sub(v(1,1,1),F0),fr));
  c=add(c,had(suncol,mul(add(mul(df,1/3.14159f),mul(F,D*G)),nl)));}
 if(depth>=2)return c;
 float nv=fmaxf(.02f,dot(n,e)),fr=powf(1-nv,5)*(1-rough)*.8f;V F=add(F0,mul(sub(v(1,1,1),F0),fr));float ps=fminf(.8f,fmaxf(.08f,(F.x+F.y+F.z)/3));V nd2,wt;float al2;
 frame(n,&ta,&tb);float r1=R(),r2=6.2831853f*R();
 if(R()<ps){float ct=sqrtf((1-r1)/(1+(a*a-1)*r1)),sn=sqrtf(1-ct*ct);V hh=norm(add(mul(n,ct),add(mul(ta,sn*cosf(r2)),mul(tb,sn*sinf(r2)))));nd2=sub(mul(hh,2*dot(e,hh)),e);wt=mul(F,1/ps);}
 else{if(depth>=1){return c;}float sn=sqrtf(r1);nd2=norm(add(mul(n,sqrtf(1-r1)),add(mul(ta,sn*cosf(r2)),mul(tb,sn*sinf(r2)))));wt=mul(df,1/(1-ps));}
 if(dot(nd2,g)<=0)return c;
 return add(c,had(wt,trace(po,nd2,depth+1,&al2)));
}
int main(){int nt,nm,W,H,spp;float hd[12];
 if(fread(&nt,4,1,stdin)!=1)return 1;fread(&nm,4,1,stdin);fread(&W,4,1,stdin);fread(&H,4,1,stdin);fread(&spp,4,1,stdin);fread(hd,4,12,stdin);
 (void)nm;
 t=malloc(nt*sizeof(T));id=malloc(nt*4);ce=malloc(nt*sizeof(V));nd=malloc(sizeof(N)*(2*nt+2));
 for(int i=0;i<nt;i++){float q[28];fread(q,4,28,stdin);V a=v(q[0],q[1],q[2]),b=v(q[3],q[4],q[5]),c=v(q[6],q[7],q[8]);t[i].a=a;t[i].e1=sub(b,a);t[i].e2=sub(c,a);t[i].n=norm(cross(t[i].e1,t[i].e2));t[i].na=v(q[9],q[10],q[11]);t[i].nb=v(q[12],q[13],q[14]);t[i].nc=v(q[15],q[16],q[17]);t[i].ca=v(q[18],q[19],q[20]);t[i].cb=v(q[21],q[22],q[23]);t[i].cc=v(q[24],q[25],q[26]);t[i].k=q[27];id[i]=i;ce[i]=mul(add(a,add(b,c)),1/3.f);}
 nn=1;build(0,0,nt);
 float ppm=hd[0],cy=hd[1];sky=v(hd[2],hd[3],hd[4]);suncol=v(hd[5],hd[6],hd[7]);sund=norm(v(-.65f,-.5f,1));
 float ca=.77f,sa=sqrtf(1-.77f*.77f);V dir=v(0,sa,-ca),up=v(0,ca,sa);
 float*o=calloc(W*H*4,4);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){s=(y*7919ull+x*104729ull+1)*0x9E3779B97F4A7C15ull|1;V c=v(0,0,0);float al=0;
  for(int k=0;k<spp;k++){float px=x+.5f+(R()+R()-1)*.75f,py=y+.5f+(R()+R()-1)*.75f;V p=add(v((px-W*.5f)/ppm,0,0),mul(up,(H*.5f-py)/ppm+cy));p=add(p,mul(dir,-60));float a=0;V q=trace(p,dir,0,&a);float m=fmaxf(q.x,fmaxf(q.y,q.z));if(m>12)q=mul(q,12/m);c=add(c,q);al+=a;}
  float*q=o+(y*W+x)*4;q[0]=c.x/spp;q[1]=c.y/spp;q[2]=c.z/spp;q[3]=al/spp;}
 fwrite(o,4,W*H*4,stdout);return 0;}
