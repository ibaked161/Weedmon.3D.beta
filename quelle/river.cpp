#include <cstdio>
#include <cmath>
#include <algorithm>
#include <vector>
using namespace std;
int main(int argc,char**argv){
 const int w=3968,h=1792;vector<unsigned char> in(w*h*3),depth(1984*896);
 FILE*f=fopen("/tmp/heights.gray","rb");fread(depth.data(),1,depth.size(),f);fclose(f);
 if(fread(in.data(),1,in.size(),stdin)!=in.size())return 2;
 bool dark=argc>1;
 for(int y=0;y<h;y++)for(int x=2380;x<3800;x++){
 double X=93+(x+.5)/64.,Y=127+((y+.5)/64.-14-.083)/.77;
 int j=floor(Y),r=144+round(9*sin(j*.045)+4*sin(j*.11));
 double a=X-r-.5,d=3.5-abs(a);
 if(d<0||(j>=125&&j<=129)||depth[(y/2)*1984+x/2]>3)continue;
 int i=(y*w+x)*3;
 if(!dark && in[i+1]<in[i]) continue;
 double luma=clamp((in[i]+in[i+1]+in[i+2])/(dark?182.:419.),.29,1.25);
 double v=sin(.028*x+.051*y+cos(.038*y)*3)+sin(.057*x+.17*y+sin(.034*x)*2)+.55*cos(.139*x+sin(.122*y)*3);
 double trace=pow(max(0.,1-abs(v)*1.75),3);
 double edge=exp(-d*1.14),caustic=trace*(.42+.5*edge),wave=sin(y*.45+cos(.031*x)*3+sin(y*.081)*2);
 double glimmer=pow(max(0.,wave),9)*(.45+.44*sin(x*.047+y*.077));
 double foam=clamp(1-d*9+v*.39,0.,1.);
 double q=glimmer*30+caustic*48+foam*79+v*3;
 double rgb[3]={12+edge*68+q,139+edge*83+q,172+edge*56+q};
 for(int k=0;k<3;k++)in[i+k]=clamp(rgb[k]*luma*(dark?(k==2?.61:k==1?.44:.36):1.),0.,255.);
 }
 fwrite(in.data(),1,in.size(),stdout);
}
