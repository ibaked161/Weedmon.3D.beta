#include <cstdio>
#include <cmath>
#include <algorithm>
#include <vector>
int main(int argc,char**argv){
 int w=3968,h=1792;std::vector<unsigned char> in(w*h*3),out(in.size());if(fread(in.data(),1,in.size(),stdin)!=in.size())return 2;
 float range[766];float sigma=atof(argv[1]);for(int i=0;i<766;i++)range[i]=exp(-i*i/(sigma*sigma));
 std::vector<float> base(in.size());
 #pragma omp parallel for
 for(int y=0;y<h;y++)for(int x=0;x<w;x++)for(int k=0;k<3;k++){
 int p=(y*w+x)*3+k;float v=0;for(int a=-1;a<=1;a++)for(int b=-1;b<=1;b++)v+=in[3*(std::clamp(y+b,0,h-1)*w+std::clamp(x+a,0,w-1))+k]*(a?1:2)*(b?1:2);
 base[p]=v/16;
 }
 float spatial[60];for(int i=0;i<60;i++)spatial[i]=exp(-i/9.f);
 #pragma omp parallel for
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){
 int p=(y*w+x)*3;float r=0,g=0,b=0,sum=0;
 for(int j=std::max(-4,-y);j<=std::min(4,h-1-y);j++)for(int i=std::max(-4,-x);i<=std::min(4,w-1-x);i++){
 int q=p+(j*w+i)*3;int d=abs(base[p]-base[q])+abs(base[p+1]-base[q+1])+abs(base[p+2]-base[q+2]);
 float weight=spatial[i*i+j*j]*range[d];sum+=weight;r+=weight*in[q];g+=weight*in[q+1];b+=weight*in[q+2];}
 out[p]=r/sum;out[p+1]=g/sum;out[p+2]=b/sum;
 }
 fwrite(out.data(),1,out.size(),stdout);
}
